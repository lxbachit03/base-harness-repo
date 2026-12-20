global using Microsoft.Extensions.Logging;
using System.Globalization;
using System.Text.Json;
using MediatR;
using Microsoft.AspNetCore.Mvc;
using Microsoft.EntityFrameworkCore;
using Microsoft.Extensions.DependencyInjection;
using Microsoft.Extensions.Logging.Abstractions;
using Npgsql;
using YGZ.BuildingBlocks.Shared.Abstractions.HttpContext;
using YGZ.BuildingBlocks.Shared.Contracts.Ordering;
using YGZ.BuildingBlocks.Shared.Enums;
using YGZ.BuildingBlocks.Shared.ValueObjects;
using YGZ.Ordering.Api.Contracts;
using YGZ.Ordering.Api.Controllers;
using YGZ.Ordering.Application.Abstractions.Data;
using YGZ.Ordering.Application.Orders;
using YGZ.Ordering.Application.Orders.Queries.GetRevenues;
using YGZ.Ordering.Domain.Orders.Entities;
using YGZ.Ordering.Domain.Orders.ValueObjects;
using YGZ.Ordering.Infrastructure.Persistence;
using YGZ.Ordering.Infrastructure.Persistence.Repositories;

CultureInfo.CurrentCulture = CultureInfo.InvariantCulture;
var input = JsonSerializer.Deserialize<Fixture>(File.ReadAllText("scenarios.json"),
    new JsonSerializerOptions(JsonSerializerDefaults.Web))!;
var connection = new NpgsqlConnectionStringBuilder {
    Host = "127.0.0.1", Port = int.Parse(args[0]), Database = "coupon_lab",
    Username = "postgres", Password = Console.ReadLine()!, Timeout = 5, CommandTimeout = 15
};
var services = new ServiceCollection();
services.AddLogging();
services.AddDbContext<OrderDbContext>(o => o.UseNpgsql(connection.ConnectionString));
services.AddScoped<ITenantHttpContext, Tenant>();
services.AddScoped<IGenericRepository<Order, OrderId>, GenericRepository<Order, OrderId>>();
services.AddMediatR(c => c.RegisterServicesFromAssemblyContaining<GetRevenuesHandler>());
await using var root = services.BuildServiceProvider();

static DateTime? Instant(string? s) => s == null ? null :
    DateTime.Parse(s, CultureInfo.InvariantCulture, DateTimeStyles.RoundtripKind);
static string Time(DateTime time) => time.ToString("yyyy-MM-dd'T'HH:mm:ss.ffffff'Z'");
static int Cents(decimal amount) => checked((int)(amount * 100m));

int stored;
int details;
await using (var scope = root.CreateAsyncScope())
{
    var db = scope.ServiceProvider.GetRequiredService<OrderDbContext>();
    await db.Database.EnsureCreatedAsync();
    foreach (var sale in input.Orders)
    {
        var at = Instant(sale.At)!.Value;
        var tenant = TenantId.Of(sale.Tenant);
        var orderId = OrderId.Create();
        var address = ShippingAddress.Create("Demo", "demo@example.invalid", "000", "Road", "Zone", "City", "Lab");
        var order = Order.Create(orderId, UserId.Create(Guid.NewGuid()), null, null,
            Code.Of(sale.Code), EPaymentMethod.COD, EOrderStatus.DELIVERED,
            address, null, null, null, null, tenant, null, at);
        order.IsDeleted = sale.Deleted;
        foreach (var line in sale.Lines)
        {
            var sku = $"{sale.Code}-{line[0]}";
            order.AddOrderItem(OrderItem.Create(OrderItemId.Create(), tenant, null,
                orderId, sku, "demo", "item", "blue", "64", line[0] / 100m, "image",
                "item", line[1], null, null, null, null, false, at));
        }
        db.Orders.Add(order);
    }
    await db.SaveChangesAsync();
    stored = await db.Orders.IgnoreQueryFilters().CountAsync();
    details = await db.OrderItems.IgnoreQueryFilters().CountAsync();
}

var reports = new List<object>();
foreach (var query in input.Queries)
{
    await using var scope = root.CreateAsyncScope();
    var sp = scope.ServiceProvider;
    ((Tenant)sp.GetRequiredService<ITenantHttpContext>()).Id = query.Tenant;
    var controller = new DashboardController(NullLogger<DashboardController>.Instance,
        sp.GetRequiredService<ISender>(), null!);
    var response = await controller.GetRevenues(new RevenuesRequest {
        _startDate = Instant(query.Start), _endDate = Instant(query.End)
    }, CancellationToken.None);
    if (response is not OkObjectResult ok || ok.Value is not List<OrderDetailsResponse> rows)
        throw new InvalidOperationException($"Unexpected response for {query.Id}");
    reports.Add(new {
        id = query.Id, status = ok.StatusCode,
        rows = rows.Select(r => new {
            code = r.OrderCode, tenant = r.TenantId, at = Time(r.CreatedAt),
            deleted = r.IsDeleted, cents = Cents(r.TotalAmount),
            lines = r.OrderItems.OrderBy(i => i.UnitPrice)
                .Select(i => new[] { Cents(i.UnitPrice), i.Quantity, Cents(i.SubTotalAmount) })
        }),
        sumCents = rows.Sum(r => Cents(r.TotalAmount))
    });
}
Console.WriteLine(JsonSerializer.Serialize(new { stored, details, reports }));

sealed class Tenant : ITenantHttpContext
{
    public string? Id { get; set; }
    public string? GetTenantId() => Id;
    public string? GetSubDomain() => null;
    public string? GetBranchId() => null;
}
sealed record Sale(string Code, string Tenant, string At, bool Deleted, int[][] Lines);
sealed record Query(string Id, string Tenant, string? Start, string? End);
sealed record Fixture(Sale[] Orders, Query[] Queries);
