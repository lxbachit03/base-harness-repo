"""Extract the same YGZ source and apply the first submitted A repair from #217."""
from pathlib import Path
import runpy
import shutil
import subprocess

HERE = Path(__file__).resolve().parent
PRIOR = HERE.parent / "ygz-inventory-repair"
prev = runpy.run_path(str(PRIOR / "assess.py"))
api = prev["api"]
app = api["app"]
load, save, ensure, sha, signature = (api[n] for n in ("load", "save", "ensure", "sha", "signature"))
PIN, ALLOWED, build = app["PIN"], api["ALLOWED"], app["build"]
BASE = "pa6aa99"
SETTINGS = app["CAT"] + "Infrastructure/Settings/MongoDbSettings.cs"
CLIENT = "_mongoClient = options.Value.ObserverClient ?? new MongoClient(_mongoDbSettings.ConnectionString);"


def change(path, old, new):
    text = path.read_text(encoding="utf8")
    ensure(text.count(old) == 1, str(path))
    path.write_text(text.replace(old, new), encoding="utf8", newline="\n")


def prepare(source, out, hidden=False):
    files = app["prepare"](source, out, "pinned")
    info = load(PRIOR / "metrics.json")[BASE]
    diff = PRIOR / "patches" / (BASE + ".diff")
    ensure(sha(diff.read_bytes()) == info["patch_sha256"], "previous repair")
    subprocess.run(["git", "-c", "core.autocrlf=false", "apply", "--whitespace=nowarn",
                    str(diff)], cwd=out, check=True, timeout=30)
    ensure(source_hash(out) == info["submitted"], "starting YGZ files")
    change(out / SETTINGS, "    public const string SettingKey",
           "    public MongoDB.Driver.IMongoClient? ObserverClient { get; init; }\n    public const string SettingKey")
    change(out / app["REPO"], "_mongoClient = new MongoClient(_mongoDbSettings.ConnectionString);", CLIENT)
    for name in ("Worker.cs", "Observe.cs"):
        path = "Observer/" + name
        shutil.copyfile(HERE / name, out / path)
        files[path] = ""
    shutil.copyfile(HERE / ("hidden.json" if hidden else "practice.json"), out / "Observer/scenarios.json")
    files = {p: sha((out/p).read_bytes()) for p in files}
    save(out/"inputs.json", files)
    return files


def source_hash(root):
    return {f:sha((root / f).read_bytes().replace(b"\r\n", b"\n")) for f in ALLOWED}


def observe(root):
    return runpy.run_path(str(HERE / "database.py"))["observe"](root)
