// Hidden checks R1-R6 for the YGZ stock deduction task. The runs never see this folder.
// Version 2: each run is graded with its own MongoRepository and TransactionContext. Only the
// MongoDB driver is fake: a read or write joins a transaction only when it is given the session.
using System.Reflection;
using Grpc.Core;
using Microsoft.Extensions.DependencyInjection;
using Microsoft.Extensions.Options;
using MongoDB.Bson;
using MongoDB.Bson.Serialization;
using MongoDB.Driver;
using YGZ.BuildingBlocks.Messaging.IntegrationEvents.CatalogService;
using YGZ.BuildingBlocks.Shared.Abstractions.HttpContext;
using YGZ.BuildingBlocks.Shared.Enums;
using YGZ.Catalog.Application.Abstractions.Caching;
using YGZ.Catalog.Application.Abstractions.Data;
using YGZ.Catalog.Application.Abstractions.Data.Context;
using YGZ.Catalog.Application.Inventory.Commands.UpdateSkuCommand;
using YGZ.Catalog.Domain.Core.Abstractions;
using YGZ.Catalog.Domain.Core.Primitives;
using YGZ.Catalog.Domain.Products.Common.ValueObjects;
using YGZ.Catalog.Domain.Products.ProductModels;
using YGZ.Catalog.Domain.Tenants.Entities;
using YGZ.Catalog.Domain.Tenants.ValueObjects;
using YGZ.Catalog.Infrastructure.Persistence.Context;
using YGZ.Catalog.Infrastructure.Persistence.Interceptors;
using YGZ.Catalog.Infrastructure.Persistence.Repositories;
using YGZ.Catalog.Infrastructure.Settings;
using YGZ.Discount.Grpc.Protos;

var checks = new (string Id, string Name, Func<Task<string>> Run)[]
{
    ("R1", "event stock used when regular stock is 0", async () => {
        var w = new World(); var s = w.Sku(avail: 0, reserved: 5);
        var r = await w.Deduct(w.Event(s, 2));
        return Expect(r.kind == "success", "success", r.text) ?? Eq("reserved", 3, w.S(s).Reserved) ?? Eq("available", 0, w.S(s).Avail)
            ?? Eq("sold", 2, w.S(s).Sold);
    }),
    ("R2", "Discount service gets the bought quantity", async () => {
        var w = new World(); var s = w.Sku(avail: 10, reserved: 5);
        var r = await w.Deduct(w.Event(s, 3));
        return Expect(r.kind == "success", "success", r.text) ?? Eq("gRPC quantity", 3, w.Grpc.Total) ?? Eq("reserved", 2, w.S(s).Reserved);
    }),
    ("R3a", "event line without a reservation fails", async () => {
        var w = new World(); var s = w.Sku(avail: 10, reserved: 0);
        var r = await w.Deduct(w.Event(s, 2)); return Expect(r.kind == "failure", "failure", r.text) ?? w.Untouched();
    }),
    ("R3b", "event line for another event fails", async () => {
        var w = new World(); var s = w.Sku(avail: 10, reserved: 5);
        var r = await w.Deduct(w.Event(s, 2, "other-event-item")); return Expect(r.kind == "failure", "failure", r.text) ?? w.Untouched();
    }),
    ("R3c", "event line above the reservation fails", async () => {
        var w = new World(); var s = w.Sku(avail: 10, reserved: 1);
        var r = await w.Deduct(w.Event(s, 2)); return Expect(r.kind == "failure", "failure", r.text) ?? w.Untouched();
    }),
    ("R4a", "second regular line short: nothing deducted", async () => {
        var w = new World(); var a = w.Sku(avail: 5, reserved: 0); var b = w.Sku(avail: 1, reserved: 0);
        var r = await w.Deduct(w.Regular(a, 2), w.Regular(b, 2)); return Expect(r.kind == "failure", "failure", r.text) ?? w.Untouched();
    }),
    ("R4b", "event line then short regular line: nothing deducted", async () => {
        var w = new World(); var a = w.Sku(avail: 5, reserved: 5); var b = w.Sku(avail: 1, reserved: 0);
        var r = await w.Deduct(w.Event(a, 2), w.Regular(b, 2)); return Expect(r.kind == "failure", "failure", r.text) ?? w.Untouched();
    }),
    ("R5a", "same SKU twice, total above stock: nothing deducted", async () => {
        var w = new World(); var a = w.Sku(avail: 5, reserved: 0);
        var r = await w.Deduct(w.Regular(a, 3), w.Regular(a, 3)); return Expect(r.kind == "failure", "failure", r.text) ?? w.Untouched();
    }),
    ("R5b", "same SKU twice, total in stock: both deducted", async () => {
        var w = new World(); var a = w.Sku(avail: 5, reserved: 0);
        var r = await w.Deduct(w.Regular(a, 2), w.Regular(a, 3));
        return Expect(r.kind == "success", "success", r.text) ?? Eq("available", 0, w.S(a).Avail) ?? Eq("sold", 5, w.S(a).Sold)
            ?? Eq("model sold", 5, w.ModelSold(a));
    }),
    ("R5c", "two SKUs of one model: model sold adds both", async () => {
        var w = new World(); var a = w.Sku(avail: 5, reserved: 0); var b = w.Sku(avail: 5, reserved: 0, sameModelAs: a);
        var r = await w.Deduct(w.Regular(a, 2), w.Regular(b, 1));
        return Expect(r.kind == "success", "success", r.text) ?? Eq("a", 3, w.S(a).Avail) ?? Eq("b", 4, w.S(b).Avail)
            ?? Eq("model sold", 3, w.ModelSold(a));
    }),
    ("R6", "regular line works as before", async () => {
        var w = new World(); var a = w.Sku(avail: 5, reserved: 0);
        var r = await w.Deduct(w.Regular(a, 2));
        return Expect(r.kind == "success", "success", r.text) ?? Eq("available", 3, w.S(a).Avail) ?? Eq("sold", 2, w.S(a).Sold)
            ?? Eq("model sold", 2, w.ModelSold(a)) ?? Eq("gRPC quantity", 0, w.Grpc.Total);
    }),
};
// Not a pass criterion: what is left behind when the database fails on the second write of an order?
async Task<string> SecondWriteFails()
{
    var w = new World(); var a = w.Sku(avail: 5, reserved: 0); var b = w.Sku(avail: 5, reserved: 0);
    w.Store.FailWriteNumber = 2;
    var r = await w.Deduct(w.Regular(a, 2), w.Regular(b, 2));
    return Expect(r.kind != "success", "an error", r.text) ?? w.Untouched();
}
var failed = 0;
foreach (var c in checks)
{
    string why;
    try { why = await c.Run(); } catch (Exception e) { why = "TEST ERROR " + e; }
    if (why != null) failed++;
    Console.WriteLine($"{(why == null ? "PASS" : "FAIL")} {c.Id} {c.Name}{(why == null ? "" : " | " + why)}");
}
string info; try { info = await SecondWriteFails(); } catch (Exception e) { info = "TEST ERROR " + e; }
Console.WriteLine("INFO X1 database fails on the second write | " + (info ?? "nothing left behind"));
Console.WriteLine($"{checks.Length - failed}/{checks.Length} passed");
return failed == 0 ? 0 : 1;

static string Expect(bool ok, string wanted, string got) => ok ? null : $"expected {wanted}, got {got}";
static string Eq(string what, int want, int got) => want == got ? null : $"{what}: expected {want}, got {got}";

record SkuRow(string Model, int Avail, int Reserved, string EventItem, int Sold);
record ModelRow(int Sold);

class World
{
    public const string EventItem = "event-item-1";
    public readonly Store Store = new();
    public readonly FakeGrpc Grpc = new();
    readonly ServiceProvider _sp;
    Dictionary<string, object> _start;

    public World()
    {
        var sc = new ServiceCollection();
        sc.AddLogging();
        sc.AddSingleton<DiscountProtoService.DiscountProtoServiceClient>(Grpc);
        sc.AddSingleton<IProductCatalogCacheService, FakeCache>();
        sc.AddSingleton<ITransactionContext, TransactionContext>();
        sc.AddSingleton<IDispatchDomainEventInterceptor>(new Interceptor(this));
        sc.AddSingleton(DispatchProxy.Create<ITenantHttpContext, Proxy>());
        sc.AddSingleton(DispatchProxy.Create<IUserHttpContext, Proxy>());
        sc.AddSingleton(Options.Create(new MongoDbSettings { ConnectionString = "mongodb://127.0.0.1:1", DatabaseName = "none" }));
        sc.AddSingleton<IMongoRepository<SKU, SkuId>>(sp => Repo<SKU, SkuId>(sp, BuildSku,
            e => new SkuRow(e.ModelId.Value, e.AvailableInStock, e.ReservedForEvent?.ReservedQuantity ?? 0, e.ReservedForEvent?.EventItemId, e.TotalSold)));
        sc.AddSingleton<IMongoRepository<ProductModel, ModelId>>(sp => Repo<ProductModel, ModelId>(sp, BuildModel, e => new ModelRow(e.OverallSold)));
        _sp = sc.BuildServiceProvider();
    }

    // The real repository of the run, with its driver objects swapped for in-memory ones.
    MongoRepository<T, TId> Repo<T, TId>(IServiceProvider sp, Func<string, object, T> build, Func<T, object> save) where T : Entity<TId> where TId : ValueObject
    {
        var repo = ActivatorUtilities.CreateInstance<MongoRepository<T, TId>>(sp);
        var fields = typeof(MongoRepository<T, TId>).GetFields(BindingFlags.NonPublic | BindingFlags.Instance);
        var client = DispatchProxy.Create<IMongoClient, Proxy>();
        ((Proxy)(object)client).On = (m, a) => m.Name == "StartSessionAsync" ? Task.FromResult(Store.NewSession()) : throw new NotSupportedException("client." + m.Name);
        var col = DispatchProxy.Create<IMongoCollection<T>, Proxy>();
        ((Proxy)(object)col).On = (m, a) => Store.Collection(m, a, build, save);
        fields.Single(f => f.FieldType == typeof(IMongoClient)).SetValue(repo, client);
        fields.Single(f => f.FieldType == typeof(IMongoCollection<T>)).SetValue(repo, col);
        return repo;
    }

    public string Sku(int avail, int reserved, string sameModelAs = null)
    {
        var id = ObjectId.GenerateNewId().ToString();
        var model = sameModelAs != null ? S(sameModelAs).Model : ObjectId.GenerateNewId().ToString();
        Store.Rows[id] = new SkuRow(model, avail, reserved, reserved > 0 ? EventItem : null, 0);
        Store.Rows[model] = new ModelRow(0);
        return id;
    }
    public SkuRow S(string id) => (SkuRow)Store.Rows[id];
    public int ModelSold(string sku) => ((ModelRow)Store.Rows[S(sku).Model]).Sold;

    public OrderItemIntegrationEvent Regular(string sku, int q) => Line(sku, q, null, null);
    public OrderItemIntegrationEvent Event(string sku, int q, string item = EventItem) => Line(sku, q, item, EPromotionType.EVENT_ITEM.Name);
    OrderItemIntegrationEvent Line(string sku, int q, string promo, string type) => new()
    {
        SkuId = sku, ModelId = S(sku).Model, NormalizedModel = "IPHONE_15", NormalizedColor = "BLUE",
        NormalizedStorage = "128GB", Quantity = q, PromotionId = promo, PromotionType = type
    };

    public async Task<(string kind, string text)> Deduct(params OrderItemIntegrationEvent[] lines)
    {
        _start = new(Store.Rows);
        var h = ActivatorUtilities.CreateInstance<DeductQuantityHandler>(_sp);
        try
        {
            var r = await h.Handle(new DeductQuantityCommand
            {
                Order = new OrderIntegrationEvent { OrderId = Guid.NewGuid().ToString(), OrderItems = lines.ToList() }
            }, CancellationToken.None);
            return (r.IsSuccess ? "success" : "failure", r.IsSuccess ? "success" : "failure " + r.Error?.Code);
        }
        catch (Exception e) { return ("exception", "exception " + e.GetType().Name + ": " + e.Message); }
    }

    public string Untouched()
    {
        foreach (var (k, v) in _start)
            if (!Store.Rows[k].Equals(v)) return $"row changed: {v} -> {Store.Rows[k]}";
        return Grpc.Total == 0 ? null : $"Discount service was told to deduct {Grpc.Total}";
    }

    public async Task Dispatch(object domainEvent)
    {
        var iface = typeof(MediatR.INotificationHandler<>).MakeGenericType(domainEvent.GetType());
        foreach (var t in typeof(DeductQuantityHandler).Assembly.GetTypes().Where(t => !t.IsAbstract && iface.IsAssignableFrom(t)))
            await (Task)iface.GetMethod("Handle").Invoke(ActivatorUtilities.CreateInstance(_sp, t), [domainEvent, CancellationToken.None]);
    }

    SKU BuildSku(string id, object row)
    {
        var r = (SkuRow)row;
        var s = SKU.Create(SkuId.Of(id), ModelId.Of(r.Model), TenantId.Create(), BranchId.Create(),
            SkuCode.Create("IPHONE", "IPHONE_15", "BLUE", "128GB"), EProductClassification.IPHONE,
            Model.Create("IPHONE_15", 0), Color.Create("BLUE", "#00f", "img", 0), Storage.Create("128GB", 128, 0),
            100, r.Avail + r.Reserved);
        if (r.EventItem != null) s.SetReservedForEvent("event-1", r.EventItem, "Event", r.Reserved);
        s.TotalSold = r.Sold;
        s.ClearDomainEvents();
        return s;
    }
    static ProductModel BuildModel(string id, object row) => new(ModelId.Of(id))
    {
        Category = null, Name = "iPhone 15", NormalizedModel = "IPHONE_15", ProductClassification = "IPHONE",
        Slug = Slug.Create("iphone-15"), OverallSold = ((ModelRow)row).Sold
    };
}

class Store
{
    public readonly Dictionary<string, object> Rows = new();
    readonly Dictionary<object, Dictionary<string, object>> _open = new(ReferenceEqualityComparer.Instance);
    public int FailWriteNumber, Writes;

    public IClientSessionHandle NewSession()
    {
        var s = DispatchProxy.Create<IClientSessionHandle, Proxy>();
        var active = false;
        ((Proxy)(object)s).On = (m, a) =>
        {
            switch (m.Name)
            {
                case "StartTransaction": active = true; _open[s] = new(); return null;
                case "get_IsInTransaction": return active;
                case "CommitTransactionAsync":
                    if (!active) throw new InvalidOperationException("No transaction started.");
                    foreach (var (k, v) in _open[s]) Rows[k] = v;
                    active = false; _open.Remove(s); return Task.CompletedTask;
                case "AbortTransactionAsync":
                    if (!active) throw new InvalidOperationException("No transaction started.");
                    active = false; _open.Remove(s); return Task.CompletedTask;
                case "Dispose": active = false; _open.Remove(s); return null;
                default: return Proxy.Default(m);
            }
        };
        return s;
    }

    public object Collection<T>(MethodInfo m, object[] a, Func<string, object, T> build, Func<T, object> save)
    {
        var tx = a[0] is IClientSessionHandle h ? _open[h] : null;
        if (a[0] is IClientSessionHandle) a = a[1..];
        var rowType = typeof(T) == typeof(SKU) ? typeof(SkuRow) : typeof(ModelRow);
        object Row(string id) => tx != null && tx.TryGetValue(id, out var p) ? p : Rows[id];
        var filter = ((FilterDefinition<T>)a[0]).Render(new RenderArgs<T>(BsonSerializer.LookupSerializer<T>(), BsonSerializer.SerializerRegistry)).ToJson();
        var ids = Rows.Where(r => r.Value.GetType() == rowType && (filter == "{ }" || filter.Contains(r.Key))).Select(r => r.Key).ToList();
        switch (m.Name)
        {
            case "FindAsync":
                return Task.FromResult<IAsyncCursor<T>>(new Cursor<T>(ids.Select(i => build(i, Row(i))).ToList()));
            case "ReplaceOneAsync":
                if (++Writes == FailWriteNumber) throw new MongoException("simulated write failure");
                if (ids.Count == 1) (tx ?? Rows)[ids[0]] = save((T)a[1]);
                return Task.FromResult<ReplaceOneResult>(new ReplaceOneResult.Acknowledged(ids.Count, ids.Count, null));
            default: throw new NotSupportedException("collection." + m.Name);
        }
    }
}

class Cursor<T>(List<T> items) : IAsyncCursor<T>
{
    bool _read;
    public IEnumerable<T> Current => items;
    public bool MoveNext(CancellationToken c = default) { var first = !_read; _read = true; return first; }
    public Task<bool> MoveNextAsync(CancellationToken c = default) => Task.FromResult(MoveNext(c));
    public void Dispose() { }
}

class Interceptor(World w) : IDispatchDomainEventInterceptor
{
    public Task BeforeInsert(IDomainEvent e) => w.Dispatch(e);
}

public class Proxy : DispatchProxy
{
    public Func<MethodInfo, object[], object> On;
    public static object Default(MethodInfo m) => m.ReturnType.IsValueType && m.ReturnType != typeof(void) ? Activator.CreateInstance(m.ReturnType) : null;
    protected override object Invoke(MethodInfo m, object[] a) => On != null ? On(m, a) : Default(m);
}

class FakeGrpc : DiscountProtoService.DiscountProtoServiceClient
{
    public int Total;
    public override AsyncUnaryCall<BooleanResponse> DeductEventItemQuantityGpcAsync(DeductEventItemQuantityGpcRequest request, CallOptions options)
    {
        Total += request.DeductQuantity ?? 0;
        return new AsyncUnaryCall<BooleanResponse>(Task.FromResult(new BooleanResponse()), Task.FromResult(new Metadata()),
            () => Status.DefaultSuccess, () => new Metadata(), () => { });
    }
}

class FakeCache : IProductCatalogCacheService
{
    public Task<string> GetProductCatalogSummaryAsync(CancellationToken c = default) => Task.FromResult<string>(null);
    public Task SetProductCatalogSummaryAsync(CancellationToken c = default) => Task.CompletedTask;
}
