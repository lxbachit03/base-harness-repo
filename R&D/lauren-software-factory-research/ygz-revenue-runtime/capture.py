"""Prepare two isolated YGZ revenue collectors from the pinned Git tree."""
import hashlib
import io
import json
from pathlib import Path
import runpy
import shutil
import subprocess
import tarfile

HERE = Path(__file__).resolve().parent
NOTES = HERE.parents[1] / "formal-methods-skills-research/research_notes"
HOST = runpy.run_path(str(NOTES / "ygz-checkout-recovery/capture.py"))
PIN = HOST["PG"]["PIN"]
ORDER = "Services/Ordering/YGZ.Ordering."
TARGET = ORDER + "Application/Orders/Queries/GetRevenues/GetRevenuesHandler.cs"
PATHS = [
    "Services/BuildingBlocks/YGZ.BuildingBlocks.Shared",
    "Services/BuildingBlocks/YGZ.BuildingBlocks.Messaging",
    "Services/Catalog/YGZ.Catalog.Api/Protos/catalog.proto",
    "Services/Discount/YGZ.Discount.Grpc/Protos/discount.proto",
    ORDER + "Application", ORDER + "Domain",
    ORDER + "Infrastructure/Persistence/OrderDbContext.cs",
    ORDER + "Infrastructure/Persistence/Repositories/GenericRepository.cs",
    ORDER + "Infrastructure/Persistence/Configurations",
    ORDER + "Api/Controllers/ApiController.cs",
    ORDER + "Api/Controllers/DashboardController.cs",
    *(ORDER + "Api/Contracts/Revenues" + s + "Request.cs" for s in ("", "ByYears", "ByTenants")),
]
ORIGINAL = "new DateTime(2025, 12, 31, 23, 59, 59, DateTimeKind.Utc).AddDays(1)"
ADJUSTED = "new DateTime(2025, 12, 31, 0, 0, 0, DateTimeKind.Utc).AddDays(1)"


def sha(data):
    return hashlib.sha256(data).hexdigest()


def signature(obj):
    return sha(json.dumps(obj, sort_keys=True, separators=(",", ":")).encode())


def load(path):
    return json.loads(path.read_bytes())


def save(path, obj):
    path.write_text(json.dumps(obj, indent=2, ensure_ascii=False) + "\n", encoding="utf8", newline="\n")


def prepare(ygz, out, version):
    if version not in {"pinned", "adjusted"}:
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
    handler = out / TARGET
    text = handler.read_text(encoding="utf8")
    if text.count(ORIGINAL) != 1:
        raise ValueError("unexpected revenue source")
    if version == "adjusted":
        handler.write_text(text.replace(ORIGINAL, ADJUSTED), encoding="utf8", newline="\n")
    shutil.copytree(HERE / "Observer", out / "Observer")
    (out / "NuGet.Config").write_text("<configuration><packageSources><clear/></packageSources></configuration>")
    files = {p.relative_to(out).as_posix(): sha(p.read_bytes()) for p in sorted(out.rglob("*")) if p.is_file()}
    save(out / "inputs.json", files)
    return files


def build(out, feeds):
    HOST["build"](out, feeds)
    info = load(out / "Observer/obj/project.assets.json")["libraries"]
    return signature({k: v["sha512"] for k, v in info.items() if v.get("type") == "package"})


def observe(out):
    result = HOST["PG"]["observe"](out)
    save(out / "trace.json", result)
    return result


# An independent calendar-day calculation in integer cents. Do not model
# the application's conversion of an inclusive end to an exclusive instant.
def compare(trace, fixture):
    if trace["stored"] != len(fixture["orders"]) or trace["details"] != sum(
            len(order["lines"]) for order in fixture["orders"]):
        raise ValueError("unexpected fixture size")
    if [r["id"] for r in trace["reports"]] != [q["id"] for q in fixture["queries"]]:
        raise ValueError("incomplete or reordered requests")
    evidence = {}
    for query, report in zip(fixture["queries"], trace["reports"], strict=True):
        first = (query["start"] or "2025-01-01")[:10]
        last = (query["end"] or "2025-12-31")[:10]
        rows = []
        for order in fixture["orders"]:
            if (order["deleted"] or order["tenant"] != query["tenant"]
                    or not first <= order["at"][:10] <= last):
                continue
            lines = [[unit, qty, unit * qty] for unit, qty in sorted(order["lines"])]
            rows.append(dict(code=order["code"], tenant=order["tenant"], at=order["at"],
                             deleted=False, cents=sum(line[2] for line in lines), lines=lines))
        rows.sort(key=lambda row: row["at"], reverse=True)
        expected = dict(id=query["id"], status=200, rows=rows, sumCents=sum(r["cents"] for r in rows))
        before = {row["code"] for row in rows}
        after = {row["code"] for row in report["rows"]}
        evidence[query["id"]] = dict(matches=report == expected,
                                    expectedCents=expected["sumCents"], observedCents=report["sumCents"],
                                    expectedRows=len(rows), observedRows=len(report["rows"]),
                                    extra=sorted(after - before), missing=sorted(before - after))
    return evidence
