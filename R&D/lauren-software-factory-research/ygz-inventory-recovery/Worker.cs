using System.Collections.Concurrent;
using System.Text.Json;
using Microsoft.Extensions.DependencyInjection;
using Microsoft.Extensions.Logging.Abstractions;
using Microsoft.Extensions.Options;
using MongoDB.Bson;
using MongoDB.Driver;
using MongoDB.Driver.Core.Events;
using YGZ.BuildingBlocks.Messaging.IntegrationEvents.CatalogService;
using YGZ.Catalog.Application.Abstractions.Caching;
using YGZ.Catalog.Application.Inventory.Commands.UpdateSkuCommand;
using YGZ.Catalog.Domain.Core.Primitives;
using YGZ.Catalog.Domain.Products.Common.ValueObjects;
using YGZ.Catalog.Domain.Products.ProductModels;
using YGZ.Catalog.Domain.Tenants.Entities;
using YGZ.Catalog.Domain.Tenants.ValueObjects;
using YGZ.Catalog.Infrastructure.Persistence.Context;
using YGZ.Catalog.Infrastructure.Persistence.Repositories;
using YGZ.Catalog.Infrastructure.Settings;

record Job(string Database, string SkuId, string ModelId, Delivery Delivery);
record Delivery(int Id, int Sku, int Qty, string Stop = "none");
record Scenario(string Name, int[] Stock, Delivery[][] Steps);

static class Worker
{
    public static async Task Run(string uri)
    {
        var job = JsonSerializer.Deserialize<Job>(Console.ReadLine()!)!;
        var d = job.Delivery;
        var pending = new ConcurrentDictionary<int, string>();
        var writes = new List<string>();
        void Stop(string point)
        {
            Console.WriteLine(JsonSerializer.Serialize(new { interrupted = point, writes }));
            Console.Out.Flush();
            Environment.Exit(86);
        }
        var settings = MongoClientSettings.FromConnectionString(uri);
        settings.ClusterConfigurator = c => {
            c.Subscribe<CommandStartedEvent>(e => {
                if (e.CommandName.ToLowerInvariant() is "update" or "findandmodify" or "insert" or "delete")
                    pending[e.RequestId] = e.Command.GetElement(0).Value.ToString()!;
            });
            c.Subscribe<CommandSucceededEvent>(e => {
                if (!pending.TryRemove(e.RequestId, out var collection) || e.Reply.Contains("writeErrors")) return;
                if (e.Reply.GetValue("n", 1).ToInt32() == 0) return;
                lock (writes)
                {
                    writes.Add(collection);
                    if (d.Stop == "first" || (d.Stop == "sku" && collection == "SKUs") ||
                        (d.Stop == "model" && collection == "ProductModels")) Stop(collection);
                }
            });
        };
        using var client = new MongoClient(settings);
        var options = Options.Create(new MongoDbSettings {
            ConnectionString = uri, DatabaseName = job.Database, ObserverClient = client
        });
        MongoRepository<T, K> Repo<T, K>() where T : Entity<K> where K : ValueObject =>
            new(options, NullLogger<MongoRepository<T, K>>.Instance, null!, null!, null!, new TransactionContext());
        var handler = new DeductQuantityHandler(NullLogger<DeductQuantityHandler>.Instance,
            Repo<SKU, SkuId>(), Repo<ProductModel, ModelId>(), new Cache());
        var command = new DeductQuantityCommand { Order = new OrderIntegrationEvent {
            OrderId = new Guid(d.Id, 1, 1, new byte[8]).ToString(),
            OrderItems = [new OrderItemIntegrationEvent {
                SkuId = job.SkuId, ModelId = job.ModelId, NormalizedModel = "IPHONE_15",
                NormalizedColor = d.Sku == 0 ? "BLUE" : "TEAL", NormalizedStorage = "128GB", Quantity = d.Qty
            }]
        }};
        await client.GetDatabase(job.Database).RunCommandAsync<BsonDocument>(new BsonDocument("ping", 1));
        Console.WriteLine("ready");
        if (Console.ReadLine() != "go") throw new InvalidOperationException("missing start");
        try
        {
            using var timeout = new CancellationTokenSource(TimeSpan.FromSeconds(35));
            var answer = await handler.Handle(command, timeout.Token);
            if (d.Stop == "reply" && answer.IsSuccess && answer.Response) Stop("reply");
            Console.WriteLine(JsonSerializer.Serialize(new {
                success = answer.IsSuccess, response = answer.Response, error = answer.IsFailure ? answer.Error.Code : null, writes
            }));
        }
        catch (Exception ex)
        {
            Console.WriteLine(JsonSerializer.Serialize(new { fault = ex.GetType().Name, writes }));
        }
    }
}

sealed class Cache : IProductCatalogCacheService
{
    public Task<string?> GetProductCatalogSummaryAsync(CancellationToken cancellationToken) => throw new NotSupportedException();
    public Task SetProductCatalogSummaryAsync(CancellationToken cancellationToken) => Task.CompletedTask;
}
