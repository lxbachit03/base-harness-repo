// Hidden checks R1-R6 for the YGZ stock deduction task. The runs never see this folder.
// The fake repository mirrors MongoRepository: reads see committed rows only, a write joins a
// transaction only when the session is passed in, and domain events fire on UpdateAsync.
using System.Reflection;
using Grpc.Core;
using Microsoft.Extensions.DependencyInjection;
using MongoDB.Bson;
using MongoDB.Bson.Serialization;
using MongoDB.Driver;
using YGZ.BuildingBlocks.Messaging.IntegrationEvents.CatalogService;
using YGZ.BuildingBlocks.Shared.Abstractions.Result;
using YGZ.BuildingBlocks.Shared.Enums;
using YGZ.Catalog.Application.Abstractions.Caching;
using YGZ.Catalog.Application.Abstractions.Data;
using YGZ.Catalog.Application.Inventory.Commands.UpdateSkuCommand;
using YGZ.Catalog.Domain.Core.Primitives;
using YGZ.Catalog.Domain.Products.Common.ValueObjects;
using YGZ.Catalog.Domain.Products.ProductModels;
using YGZ.Catalog.Domain.Tenants.Entities;
using YGZ.Catalog.Domain.Tenants.ValueObjects;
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
var failed = 0;
foreach (var c in checks)
{
    string why;
    try { why = await c.Run(); } catch (Exception e) { why = "TEST ERROR " + e; }
    if (why != null) failed++;
    Console.WriteLine($"{(why == null ? "PASS" : "FAIL")} {c.Id} {c.Name}{(why == null ? "" : " | " + why)}");
}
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
        sc.AddSingleton<IMongoRepository<SKU, SkuId>>(_ => new Repo<SKU, SkuId>(this, BuildSku,
            e => new SkuRow(e.ModelId.Value, e.AvailableInStock, e.ReservedForEvent?.ReservedQuantity ?? 0, e.ReservedForEvent?.EventItemId, e.TotalSold)));
        sc.AddSingleton<IMongoRepository<ProductModel, ModelId>>(_ => new Repo<ProductModel, ModelId>(this, BuildModel, e => new ModelRow(e.OverallSold)));
        _sp = sc.BuildServiceProvider();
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
    public readonly Dictionary<string, object> Pending = new();
    public IClientSessionHandle Session;
}

class Repo<T, TId>(World w, Func<string, object, T> build, Func<T, object> save) : IMongoRepository<T, TId>
    where T : Entity<TId> where TId : ValueObject
{
    Type RowType => typeof(T) == typeof(SKU) ? typeof(SkuRow) : typeof(ModelRow);
    T Load(string id) => w.Store.Rows.TryGetValue(id, out var r) && r.GetType() == RowType ? build(id, r) : null;
    IEnumerable<string> Ids(FilterDefinition<T> f)
    {
        var text = f.Render(new RenderArgs<T>(BsonSerializer.LookupSerializer<T>(), BsonSerializer.SerializerRegistry)).ToJson();
        return w.Store.Rows.Where(r => r.Value.GetType() == RowType && text.Contains(r.Key)).Select(r => r.Key).ToList();
    }
    public Task<List<T>> GetAllAsync(CancellationToken? c = null, bool i = true) =>
        Task.FromResult(w.Store.Rows.Where(r => r.Value.GetType() == RowType).Select(r => Load(r.Key)).ToList());
    public Task<List<T>> GetAllAsync(FilterDefinition<T> f, CancellationToken? c, bool i = true) => Task.FromResult(Ids(f).Select(Load).ToList());
    public async Task<(List<T> items, int totalRecords, int totalPages)> GetAllAsync(int? p, int? l, FilterDefinition<T> f, SortDefinition<T> s, CancellationToken? c, bool i = true)
    {
        var all = f == null ? await GetAllAsync() : await GetAllAsync(f, c);
        return (all, all.Count, 1);
    }
    public Task<T> GetByIdAsync(string id, CancellationToken? c, bool i = true) => Task.FromResult(Load(id));
    public Task<T> GetByFilterAsync(FilterDefinition<T> f, CancellationToken? c, bool i = true) => Task.FromResult(Ids(f).Select(Load).FirstOrDefault());
    public Task StartTransactionAsync(CancellationToken? c = null)
    {
        w.Store.Session = DispatchProxy.Create<IClientSessionHandle, NoSession>();
        w.Store.Pending.Clear();
        return Task.CompletedTask;
    }
    public Task RollbackTransaction(CancellationToken? c = null)
    {
        if (w.Store.Session == null) throw new InvalidOperationException("Transaction not started");
        w.Store.Pending.Clear(); w.Store.Session = null; return Task.CompletedTask;
    }
    public Task CommitTransaction(CancellationToken? c = null)
    {
        if (w.Store.Session == null) throw new InvalidOperationException("Transaction not started");
        foreach (var (k, v) in w.Store.Pending) w.Store.Rows[k] = v;
        w.Store.Pending.Clear(); w.Store.Session = null; return Task.CompletedTask;
    }
    public IClientSessionHandle GetCurrentSession() => w.Store.Session;
    public async Task<Result<bool>> UpdateAsync(string id, T doc, IClientSessionHandle session = null, bool i = true)
    {
        (session != null ? w.Store.Pending : w.Store.Rows)[id] = save(doc);
        var events = doc.DomainEvents.ToList();
        doc.ClearDomainEvents();
        foreach (var e in events) await w.Dispatch(e);
        return true;
    }
    public Task<Result<bool>> InsertOneAsync(T d, IClientSessionHandle s = null) => throw new NotSupportedException();
    public Task<Result<bool>> InsertManyAsync(IEnumerable<T> d) => throw new NotSupportedException();
    public Task<Result<bool>> DeleteAsync(string id, T d, CancellationToken? c, bool i = true) => throw new NotSupportedException();
}

public class NoSession : DispatchProxy
{
    protected override object Invoke(MethodInfo m, object[] a) => m.ReturnType.IsValueType && m.ReturnType != typeof(void) ? Activator.CreateInstance(m.ReturnType) : null;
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
