"""Prepare one YGZ repair workspace, replay a submitted diff and assess settled orders."""
from pathlib import Path
import runpy
import shutil
import subprocess
import sys

HERE = Path(__file__).resolve().parent
STOCK = HERE.parent / "ygz-inventory-runtime"
app = runpy.run_path(str(STOCK / "capture.py"))
check = runpy.run_path(str(STOCK / "grade.py"))
load, save, sha, signature = (app[n] for n in ("load", "save", "sha", "signature"))
ALLOWED = [app[k] for k in ("TARGET", "INTERFACE", "REPO")]
PIN = app["PIN"]


def ensure(test, message):
    if not test:
        raise ValueError(message)


def collector(hidden):
    source = (STOCK / "Observer/Observe.cs").read_text(encoding="utf8")
    def edit(old, new):
        nonlocal source
        ensure(source.count(old) == 1, old)
        source = source.replace(old, new)
    # Other return types and read paths can be used by a submitted repair.
    edit("if (task is Task<T> row)", 'if (method.Name == "GetByIdAsync" && task is Task<T> row)')
    edit("throw new NotSupportedException(method.Name);", "return task;")
    if not hidden:
        edit("return ready.Task.WaitAsync(TimeSpan.FromSeconds(20));",
             "return Task.WhenAny(ready.Task, Task.Delay(1200));")
        return source
    edit("var reports = new List<object>();",
         "var reports = new List<object>();\nBridge.Start(args, password);")
    edit("    var mid = ModelId.Create();", """    if (!Bridge.Begin(test.Schedule)) continue;
    var mid = ModelId.Of((100000 + Bridge.Case).ToString("x24"));""")
    edit("SKU.Create(SkuId.Create(),", 'SKU.Create(SkuId.Of((200000 + Bridge.Case * 10 + i).ToString("x24")),')
    edit("""    await models.InsertOneAsync(product);
    await stock.InsertManyAsync(entries);""", """    if (!Bridge.Child)
    {
        await models.InsertOneAsync(product);
        await stock.InsertManyAsync(entries);
    }
    await Bridge.Wait("seed");""")
    source = source[:source.index("    bool align =")] + """    var assigned = Enumerable.Range(0, test.Orders.Length).Where(Bridge.Mine).ToArray();
    var start = new Gate(Bridge.Parallel ? assigned.Length : 1, "start");
    bool align = test.Schedule == "synced";
    var skuReads = new Gate(assigned.Length, "sku");
    var modelReads = new Gate(assigned.Length, "model");
""" + source[source.index("    async Task<object> Execute"):]
    edit("await gate.Arrive();", "if (gate != null) await gate.Arrive();")
    edit("(), skuReads, observation", "(), align ? skuReads : null!, observation")
    edit("(), modelReads, observation", "(), align ? modelReads : null!, observation")
    edit("var range = Enumerable.Range(0, test.Orders.Length);", "var range = assigned;")
    edit("    reports.Add(new", """    await Bridge.Merge(results, json);
    if (Bridge.Child) continue;
    reports.Add(new""")
    edit("Console.WriteLine(JsonSerializer.Serialize(reports, json));",
         "await Bridge.Finish();\nif (!Bridge.Child) Console.WriteLine(JsonSerializer.Serialize(reports, json));")
    source = source[:source.index("public class Gate(")] + source[source.index("public class Observation"):]
    return source


def prepare(ygz, out, version, hidden=True):
    paths = app["prepare"](ygz, out, version)
    obs = out / "Observer"
    (obs / "Observe.cs").write_text(collector(hidden), encoding="utf8", newline="\n")
    shutil.copyfile(HERE / ("hidden.json" if hidden else "practice.json"), obs / "scenarios.json")
    if hidden:
        shutil.copyfile(HERE / "Bridge.cs", obs / "Bridge.cs")
        paths["Observer/Bridge.cs"] = ""
    return {p: sha((out/p).read_bytes()) for p in paths}


def execute(out, feeds):
    deps = app["build"](out, feeds)
    shutil.copyfile(STOCK / "probe.py.txt", out / "probe.py")
    (out / "scratch").mkdir()
    subprocess.run([sys.executable, "-I", "-B", "probe.py"], cwd=out, check=True, timeout=230)
    reports = load(out / "scratch/observed.json")
    fixture = load(out / "Observer/scenarios.json")
    result = check["grade"](reports, fixture)
    return deps, reports, result


def fingerprint(out):
    return {p:sha((out/p).read_bytes()) for p in ALLOWED}


def apply(out, diff, submitted):
    allowed = set(ALLOWED)
    files = {line[6:] for line in diff.read_text(encoding="utf8").splitlines() if line.startswith("+++ b/")}
    ensure(files and files <= allowed, "unexpected patch target")
    subprocess.run(["git", "apply", "--whitespace=nowarn", str(diff.resolve())],
                   cwd=out, check=True, timeout=20)
    ensure(fingerprint(out) == submitted, "submitted files differ from replay")
