"""Build source copies for the concurrent inventory study. No change to the YGZ checkout."""
import io
from pathlib import Path
import runpy
import shutil
import subprocess
import tarfile

HERE = Path(__file__).resolve().parent
previous = runpy.run_path(str(HERE.parent / "ygz-revenue-runtime/capture.py"))
PIN, build = previous["PIN"], previous["build"]
sha, signature, load, save = (previous[k] for k in ("sha", "signature", "load", "save"))
CAT = "Services/Catalog/YGZ.Catalog."
TARGET = CAT + "Application/Inventory/Commands/DeductQuantity/DeductQuantityHandler.cs"
INTERFACE = CAT + "Application/Abstractions/Data/IMongoRepository.cs"
REPO = CAT + "Infrastructure/Persistence/Repositories/MongoRepository.cs"
PATHS = [
    "Services/BuildingBlocks/YGZ.BuildingBlocks.Shared",
    "Services/BuildingBlocks/YGZ.BuildingBlocks.Messaging",
    "Services/Ordering/YGZ.Ordering.Api/Protos/order.proto",
    "Services/Discount/YGZ.Discount.Grpc/Protos/discount.proto",
    CAT + "Application", CAT + "Domain", REPO,
    CAT + "Infrastructure/Persistence/Configurations",
    CAT + "Infrastructure/Persistence/Context/TransactionContext.cs",
    CAT + "Infrastructure/Persistence/Interceptors/DispatchDomainEventInterceptor.cs",
    CAT + "Infrastructure/Settings/MongoDbSettings.cs",
]

# Only the regular sale path is of interest. Preserve the event path. The
# bounded experiment assumes an existing model and no write or host failure.
REGULAR = """            if (orderItem.PromotionType != EPromotionType.EVENT_ITEM.Name)
            {
                var model = await _productModelRepository.GetByIdAsync(sku.ModelId.Value!, cancellationToken);
                if (model is null)
                    throw new InvalidOperationException("Missing product model");

                int quantity = orderItem.Quantity;
                var skuFilter = Builders<SKU>.Filter;
                var consumed = await _skuRepository.ApplyAsync(
                    skuFilter.Eq("_id", new ObjectId(sku.Id.Value!)) &
                    skuFilter.Gte(x => x.AvailableInStock, quantity),
                    Builders<SKU>.Update.Inc(x => x.AvailableInStock, -quantity)
                        .Inc(x => x.TotalSold, quantity), cancellationToken);
                if (!consumed)
                    return Errors.Inventory.QuantityIsLessThanTheQuantityToDeduct;

                var counted = await _productModelRepository.ApplyAsync(
                    Builders<ProductModel>.Filter.Eq("_id", new ObjectId(model.Id.Value!)),
                    Builders<ProductModel>.Update.Inc(x => x.OverallSold, quantity), cancellationToken);
                if (!counted)
                    throw new InvalidOperationException("Missing product model");
                continue;
            }

"""
APPLY = """Task<bool> ApplyAsync(FilterDefinition<TEntity> filter, UpdateDefinition<TEntity> update,
                          CancellationToken cancellationToken)"""
BODY = """
    {
        var result = await _collection.UpdateOneAsync(filter, update, cancellationToken: cancellationToken);
        return result.MatchedCount == 1;
    }

"""


def insert(root, name, marker, addition):
    path = root / name
    source = path.read_text(encoding="utf8")
    if source.count(marker) != 1:
        raise ValueError(name)
    path.write_text(source.replace(marker, addition + marker), encoding="utf8", newline="\n")


def prepare(ygz, out, version):
    if version not in {"pinned", "guarded"}:
        raise ValueError(version)
    out.mkdir(parents=True, exist_ok=False)
    data = subprocess.check_output(["git", "--no-optional-locks", "-c", "safe.directory=" + ygz.as_posix(),
                                    "-C", ygz, "archive", "--format=tar", PIN, *PATHS], timeout=90)
    with tarfile.open(fileobj=io.BytesIO(data)) as archive:
        for entry in archive:
            dest = out / entry.name
            if not entry.isfile() or dest.suffix not in {".cs", ".csproj", ".proto", ".resx"}:
                continue
            if not dest.resolve().is_relative_to(out.resolve()):
                raise ValueError(entry.name)
            dest.parent.mkdir(parents=True, exist_ok=True)
            dest.write_bytes(archive.extractfile(entry).read().replace(b"\r\n", b"\n"))
    if version == "guarded":
        insert(out, TARGET, "using Microsoft.Extensions.Logging;", "using MongoDB.Bson;\nusing MongoDB.Driver;\n")
        insert(out, TARGET, "            if (orderItem.PromotionType == EPromotionType.EVENT_ITEM.Name)", REGULAR)
        insert(out, INTERFACE, "    Task<Result<bool>> UpdateAsync(", "    " + APPLY + ";\n")
        insert(out, REPO, "    public async Task<Result<bool>> UpdateAsync(", "    public async " + APPLY + BODY)
    shutil.copytree(HERE / "Observer", out / "Observer")
    (out / "NuGet.Config").write_text("<configuration><packageSources><clear/></packageSources></configuration>")
    files = {p.relative_to(out).as_posix(): sha(p.read_bytes()) for p in sorted(out.rglob("*")) if p.is_file()}
    save(out / "inputs.json", files)
    return files
