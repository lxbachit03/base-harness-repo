"""A positive control only. This code and its results stay outside all repair workspaces."""
from pathlib import Path
import runpy

kit = runpy.run_path(str(Path(__file__).resolve().with_name("lab.py")))
HANDLER, CONTRACT, REPO = kit["ALLOWED"]
SIGNATURE = """Task<bool> ProcessSaleAsync(string order, string sku, string model, int units, CancellationToken token)"""
IMPLEMENTATION = """
    {
        var database = _mongoClient.GetDatabase(_mongoDbSettings.DatabaseName);
        var sales = database.GetCollection<BsonDocument>("ControlSales");
        using var session = await _mongoClient.StartSessionAsync(cancellationToken: token);
        return await session.WithTransactionAsync(async (tx, ct) =>
        {
            var receipt = new BsonDocument("_id", order);
            if (await sales.Find(tx, receipt).AnyAsync(ct)) return true;
            var item = new BsonDocument {
                { "_id", new ObjectId(sku) },
                { "available_in_stock", new BsonDocument("$gte", units) }
            };
            var change = new BsonDocument("$inc", new BsonDocument {
                { "available_in_stock", -units }, { "total_sold", units }
            });
            var updated = await database.GetCollection<BsonDocument>("SKUs")
                .UpdateOneAsync(tx, item, change, cancellationToken: ct);
            if (updated.MatchedCount == 0) return false;
            var counted = await database.GetCollection<BsonDocument>("ProductModels").UpdateOneAsync(tx,
                new BsonDocument("_id", new ObjectId(model)),
                new BsonDocument("$inc", new BsonDocument("overall_sold", units)), cancellationToken: ct);
            if (counted.MatchedCount != 1) throw new InvalidOperationException("missing model");
            await sales.InsertOneAsync(tx, receipt, cancellationToken: ct);
            return true;
        }, cancellationToken: token);
    }

"""
REGULAR = """            if (orderItem.PromotionType != EPromotionType.EVENT_ITEM.Name)
            {
                if (!await _skuRepository.ProcessSaleAsync(request.Order.OrderId, orderItem.SkuId,
                        sku.ModelId.Value!, orderItem.Quantity, cancellationToken))
                    return Errors.Inventory.QuantityIsLessThanTheQuantityToDeduct;
                continue;
            }

"""


def install(root):
    def prepend(name, marker, prefix):
        kit["change"](root / name, marker, prefix + marker)
    prepend(CONTRACT, "    Task<bool> TryUpdateOneAsync(", "    " + SIGNATURE + ";\n")
    prepend(REPO, "    public async Task<bool> TryUpdateOneAsync(", "    public async " + SIGNATURE + IMPLEMENTATION)
    prepend(HANDLER, "            if (sku.AvailableInStock < orderItem.Quantity)", REGULAR)
    # The ordinary handler is left reachable only for event stock.
    path = root / HANDLER
    src = path.read_text(encoding="utf8")
    start = src.index("            if (orderItem.PromotionType != EPromotionType.EVENT_ITEM.Name)", src.index(REGULAR)+len(REGULAR))
    stop = src.index("            sku.DeductReservedQuantity(", start)
    path.write_text(src[:start]+src[stop:], encoding="utf8", newline="\n")
