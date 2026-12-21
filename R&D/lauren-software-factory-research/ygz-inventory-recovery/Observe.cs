using System.Diagnostics;
using System.Text.Json;
using Microsoft.Extensions.DependencyInjection;
using MongoDB.Driver;
using YGZ.BuildingBlocks.Shared.Enums;
using YGZ.Catalog.Domain.Categories;
using YGZ.Catalog.Domain.Categories.ValueObjects;
using YGZ.Catalog.Domain.Products.Common.ValueObjects;
using YGZ.Catalog.Domain.Products.ProductModels;
using YGZ.Catalog.Domain.Tenants.Entities;
using YGZ.Catalog.Domain.Tenants.ValueObjects;
using YGZ.Catalog.Infrastructure.Persistence.Configurations;

new ServiceCollection().AddMongoDbConfigurations();
string password = Console.ReadLine()!;
var uri = $"mongodb://observer:{password}@127.0.0.1:{int.Parse(args[0])}/?directConnection=true&replicaSet=rs0&authSource=admin&serverSelectionTimeoutMS=10000";
if (args.Length > 1) { await Worker.Run(uri); return; }
var fixture = JsonSerializer.Deserialize<Scenario[]>(File.ReadAllText("scenarios.json"))!;
using var client = new MongoClient(uri);
using var limit = new SemaphoreSlim(3);
var result = await Task.WhenAll(fixture.Select(RunScenario));
Console.WriteLine(JsonSerializer.Serialize(result));

async Task<object> RunScenario(Scenario example)
{
    await limit.WaitAsync();
    try
    {
        string name = "inventory_" + Guid.NewGuid().ToString("N");
        var db = client.GetDatabase(name);
        var stock = db.GetCollection<SKU>("SKUs");
        var models = db.GetCollection<ProductModel>("ProductModels");
        var tenant = TenantId.Create();
        var branch = BranchId.Create();
        var phone = Model.Create("IPHONE_15", 1);
        var colors = new[] { Color.Create("BLUE", "#0000ff", "blue", 1), Color.Create("TEAL", "#008080", "teal", 2) };
        var memory = Storage.Create("128GB", 128, 1);
        var mid = ModelId.Create();
        var model = new ProductModel(mid) {
            Category = Category.Create(CategoryId.Create(), "Phones", null, 1, null, null),
            Name = "Phone", NormalizedModel = phone.NormalizedName, ProductClassification = EProductClassification.IPHONE.Name,
            Models = [phone], Colors = [..colors], Storages = [memory],
            Description = "sample", OverallSold = 17, Slug = Slug.Create("phone")
        };
        var entries = example.Stock.Select((count,i) => {
            var code = SkuCode.Create("IPHONE", "IPHONE_15", colors[i].Name, "128GB");
            var sku = SKU.Create(SkuId.Create(), mid, tenant, branch, code, EProductClassification.IPHONE,
                phone, colors[i], memory, 100m, count);
            sku.TotalSold = i+2;
            return sku;
        }).ToArray();
        await models.InsertOneAsync(model);
        await stock.InsertManyAsync(entries);
        async Task<object> Snapshot()
        {
            var items = new List<SKU>();
            foreach (var e in entries) items.Add(await stock.Find(x => x.Id == e.Id).SingleAsync());
            var savedModel = await models.Find(x => x.Id == mid).SingleAsync();
            return new { stock = items.Select(x => x.AvailableInStock).ToArray(),
                         sold = items.Select(x => x.TotalSold).ToArray(), modelSold = savedModel.OverallSold };
        }
        var before = await Snapshot();
        var steps = new List<object>();
        foreach (var batch in example.Steps)
        {
            var children = new List<Process>();
            try
            {
                foreach (var d in batch)
                {
                    var info = new ProcessStartInfo("dotnet") {
                        RedirectStandardInput=true, RedirectStandardOutput=true,
                        UseShellExecute=false, CreateNoWindow=true
                    };
                    foreach (var arg in new[] { "--roll-forward", "Major", "bin/Release/net8.0/Observer.dll", args[0], "worker" })
                        info.ArgumentList.Add(arg);
                    var p = Process.Start(info)!;
                    children.Add(p);
                    p.StandardInput.WriteLine(password);
                    p.StandardInput.WriteLine(JsonSerializer.Serialize(new Job(name, entries[d.Sku].Id.Value!, mid.Value!, d)));
                }
                foreach (var p in children)
                    if (await p.StandardOutput.ReadLineAsync().WaitAsync(TimeSpan.FromSeconds(30)) != "ready")
                        throw new InvalidOperationException("worker startup");
                foreach (var p in children) p.StandardInput.WriteLine("go");
                var responses = await Task.WhenAll(children.Select(async p => {
                    var text = await p.StandardOutput.ReadToEndAsync().WaitAsync(TimeSpan.FromSeconds(55));
                    await p.WaitForExitAsync();
                    var r = JsonSerializer.Deserialize<JsonElement>(text);
                    if (p.ExitCode != (r.TryGetProperty("interrupted", out _) ? 86 : 0))
                        throw new InvalidOperationException("unexpected worker exit");
                    return r;
                }));
                steps.Add(new { responses, after = await Snapshot() });
            }
            finally
            {
                foreach (var p in children)
                {
                    if (!p.HasExited) p.Kill();
                    p.Dispose();
                }
            }
        }
        return new { name = example.Name, before, steps };
    }
    finally { limit.Release(); }
}
