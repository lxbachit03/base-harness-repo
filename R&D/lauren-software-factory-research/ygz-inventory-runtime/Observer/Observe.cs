using System.Reflection;
using System.Text.Json;
using Microsoft.Extensions.DependencyInjection;
using Microsoft.Extensions.Logging.Abstractions;
using Microsoft.Extensions.Options;
using MongoDB.Driver;
using YGZ.BuildingBlocks.Messaging.IntegrationEvents.CatalogService;
using YGZ.BuildingBlocks.Shared.Abstractions.Result;
using YGZ.BuildingBlocks.Shared.Enums;
using YGZ.Catalog.Application.Abstractions.Caching;
using YGZ.Catalog.Application.Abstractions.Data;
using YGZ.Catalog.Application.Inventory.Commands.UpdateSkuCommand;
using YGZ.Catalog.Domain.Categories;
using YGZ.Catalog.Domain.Categories.ValueObjects;
using YGZ.Catalog.Domain.Core.Primitives;
using YGZ.Catalog.Domain.Products.Common.ValueObjects;
using YGZ.Catalog.Domain.Products.ProductModels;
using YGZ.Catalog.Domain.Tenants.Entities;
using YGZ.Catalog.Domain.Tenants.ValueObjects;
using YGZ.Catalog.Infrastructure.Persistence.Configurations;
using YGZ.Catalog.Infrastructure.Persistence.Context;
using YGZ.Catalog.Infrastructure.Persistence.Repositories;
using YGZ.Catalog.Infrastructure.Settings;

var json = new JsonSerializerOptions(JsonSerializerDefaults.Web);
var input = JsonSerializer.Deserialize<Fixture>(File.ReadAllText("scenarios.json"), json)!;
new ServiceCollection().AddMongoDbConfigurations();
string password = Console.ReadLine()!;
var uri = $"mongodb://observer:{password}@127.0.0.1:{int.Parse(args[0])}/?directConnection=true&authSource=admin&serverSelectionTimeoutMS=12000";
using var client = new MongoClient(uri);
var database = client.GetDatabase("inventory_lab");
var options = Options.Create(new MongoDbSettings { ConnectionString = uri, DatabaseName = "inventory_lab" });
var stock = database.GetCollection<SKU>("SKUs");
var models = database.GetCollection<ProductModel>("ProductModels");
var tenant = TenantId.Create();
var branch = BranchId.Create();
var phone = Model.Create("IPHONE_15", 1);
var colors = new[] { Color.Create("BLUE", "#0000ff", "blue", 1), Color.Create("TEAL", "#008080", "teal", 2) };
var memory = Storage.Create("128GB", 128, 1);
var category = Category.Create(CategoryId.Create(), "Phones", null, 1, null, null);
var reports = new List<object>();

// Default ID lookups skip the tenant filter. Regular sales emit no domain events.
// Fail if this path tries to use HTTP context or dispatch a domain event.
MongoRepository<T, K> Repository<T, K>() where T : Entity<K> where K : ValueObject =>
    new(options, NullLogger<MongoRepository<T, K>>.Instance, null!, null!, null!, new TransactionContext());

foreach (var test in input.Cases)
for (int trial = 1; trial <= test.Repeat; trial++)
{
    var mid = ModelId.Create();
    var product = new ProductModel(mid) {
        Category = category, Name = "Phone", NormalizedModel = phone.NormalizedName,
        ProductClassification = EProductClassification.IPHONE.Name,
        Models = [phone], Colors = [..colors], Storages = [memory],
        Description = "sample", OverallSold = input.ModelSold, Slug = Slug.Create("phone")
    };
    var entries = test.Stock.Select((count, i) => {
        var code = SkuCode.Create("IPHONE", "IPHONE_15", colors[i].Name, "128GB");
        var sku = SKU.Create(SkuId.Create(), mid, tenant, branch, code, EProductClassification.IPHONE,
            phone, colors[i], memory, 100m, count);
        sku.TotalSold = input.Sold[i];
        return sku;
    }).ToArray();
    await models.InsertOneAsync(product);
    await stock.InsertManyAsync(entries);

    async Task<object> ReadState()
    {
        var reader = Repository<SKU, SkuId>();
        var rows = new List<SKU>();
        foreach (var sku in entries)
            rows.Add(await reader.GetByIdAsync(sku.Id.Value!, CancellationToken.None));
        var model = await Repository<ProductModel, ModelId>().GetByIdAsync(mid.Value!, CancellationToken.None);
        return new { stock = rows.Select(s => s.AvailableInStock).ToArray(),
                     sold = rows.Select(s => s.TotalSold).ToArray(), modelSold = model.OverallSold };
    }

    var before = await ReadState();
    bool align = test.Schedule == "aligned";
    var start = new Gate(test.Schedule == "serial" ? 1 : test.Orders.Length);
    var skuReads = new Gate(align ? test.Orders.Length : 1);
    var modelReads = new Gate(align ? test.Orders.Length : 1);
    async Task<object> Execute(int index)
    {
        var order = test.Orders[index];
        var observation = new Observation();
        var skuRepo = Tap<SKU, SkuId>.Wrap(Repository<SKU, SkuId>(), skuReads, observation);
        var modelRepo = Tap<ProductModel, ModelId>.Wrap(Repository<ProductModel, ModelId>(), modelReads, observation);
        var handler = new DeductQuantityHandler(NullLogger<DeductQuantityHandler>.Instance, skuRepo, modelRepo, new Cache());
        var command = new DeductQuantityCommand {
            Order = new OrderIntegrationEvent {
                OrderId = $"{test.Id}-{trial}-{index}", OrderItems = [
                    new OrderItemIntegrationEvent {
                        SkuId = entries[order[0]].Id.Value!, ModelId = mid.Value!,
                        NormalizedModel = phone.NormalizedName, NormalizedColor = colors[order[0]].Name,
                        NormalizedStorage = "128GB", Quantity = order[1]
                    }]
            }
        };
        await start.Arrive();
        var result = await handler.Handle(command, CancellationToken.None);
        return new { index, sku = order[0], units = order[1], success = result.IsSuccess, response = result.Response,
                     error = result.IsFailure ? result.Error.Code : null, observation };
    }
    var results = new List<object>();
    var range = Enumerable.Range(0, test.Orders.Length);
    if (test.Schedule == "serial")
        foreach (var i in range) results.Add(await Execute(i));
    else
        results.AddRange(await Task.WhenAll(range.Select(Execute)));
    reports.Add(new { test.Id, trial, test.Schedule, before, results, after = await ReadState() });
}
Console.WriteLine(JsonSerializer.Serialize(reports, json));

sealed record Fixture(int[] Sold, int ModelSold, Case[] Cases);
sealed record Case(string Id, string Schedule, int[] Stock, int[][] Orders, int Repeat);
sealed class Cache : IProductCatalogCacheService
{
    public Task<string?> GetProductCatalogSummaryAsync(CancellationToken cancellationToken) => throw new NotSupportedException();
    public Task SetProductCatalogSummaryAsync(CancellationToken cancellationToken) => Task.CompletedTask;
}

public class Gate(int participants)
{
    private int pending = participants;
    private readonly TaskCompletionSource ready = new(TaskCreationOptions.RunContinuationsAsynchronously);
    public Task Arrive()
    {
        if (Interlocked.Decrement(ref pending) == 0) ready.TrySetResult();
        return ready.Task.WaitAsync(TimeSpan.FromSeconds(20));
    }
}

public class Observation
{
    public int? Available { get; set; }
    public int? Model { get; set; }
    public List<bool> SkuWrites { get; } = [];
    public List<bool> ModelWrites { get; } = [];
}

// Forward the unmodified call to the actual YGZ repository. Only delivery of
// completed reads is gated. Writes and command results pass through unchanged.
public class Tap<T, K> : DispatchProxy where T : Entity<K> where K : ValueObject
{
    private IMongoRepository<T, K> source = null!;
    private Gate gate = null!;
    private Observation observation = null!;

    public static IMongoRepository<T, K> Wrap(IMongoRepository<T, K> source, Gate gate, Observation observation)
    {
        var service = Create<IMongoRepository<T, K>, Tap<T, K>>();
        var tap = (Tap<T, K>)service;
        tap.source = source;
        tap.gate = gate;
        tap.observation = observation;
        return service;
    }

    protected override object? Invoke(MethodInfo? method, object?[]? args)
    {
        var task = method!.Invoke(source, args);
        if (task is Task<T> row) return Read(row);
        var writes = typeof(T) == typeof(SKU) ? observation.SkuWrites : observation.ModelWrites;
        if (task is Task<Result<bool>> r) return Record(r, writes, v => v.Response);
        if (task is Task<bool> b) return Record(b, writes, v => v);
        throw new NotSupportedException(method.Name);
    }

    private async Task<T> Read(Task<T> row)
    {
        T value = await row;
        if (value is SKU sku) observation.Available = sku.AvailableInStock;
        if (value is ProductModel model) observation.Model = model.OverallSold;
        await gate.Arrive();
        return value;
    }

    private static async Task<U> Record<U>(Task<U> task, List<bool> writes, Func<U, bool> flag)
    {
        U result = await task;
        writes.Add(flag(result));
        return result;
    }
}
