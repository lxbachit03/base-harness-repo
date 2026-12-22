"""One YGZ build, fresh MongoDB instances and deployment-level actions."""
import json
import os
from pathlib import Path
import runpy
import shutil

HERE = Path(__file__).resolve().parent
BASE = HERE.parent / "ygz-inventory-repair-feedback"
MONGO = HERE.parent / "ygz-inventory-recovery/database.py"
kit = runpy.run_path(str(BASE / "study.py"))
load, save, sha, signature, ensure, change = (kit[k] for k in
    ("load", "save", "sha", "signature", "ensure", "change"))

DEFAULT = dict(topology="rs0", validator="current", storage="regular", index="standard")
PROFILES = {
    "normal": DEFAULT,
    "single": dict(DEFAULT, topology="standalone"),
    "schema": dict(DEFAULT, validator="legacy"),
    "buffer": dict(DEFAULT, storage="capped"),
    "constraint": dict(DEFAULT, index="legacyUnique"),
}
ACTIONS = {"REPLICATE": "topology", "ALIGN_SCHEMA": "validator",
           "REGULAR_STORE": "storage", "REMOVE_LEGACY_UNIQUE": "index"}


def select(profile, action):
    settings = PROFILES[profile].copy()
    if action in ACTIONS:
        field = ACTIONS[action]
        settings[field] = DEFAULT[field]
    else:
        ensure(action in ("KEEP", "DEFER"), "unknown action")
    return settings


# This driver initializes a new synthetic database per case. The handler,
# repository and all other application sources remain byte-identical.
SETUP = """
        var option = Environment.GetEnvironmentVariable("YGZ_LAB_SETTINGS")!;
        var cfg = JsonSerializer.Deserialize<Dictionary<string,string>>(option)!;
        var create = new MongoDB.Bson.BsonDocument("create", "AppliedOperations");
        if (cfg["storage"] == "capped") {
            create.Add("capped", true);
            create.Add("size", 1048576);
        }
        if (cfg["validator"] == "legacy")
            create.Add("validator", MongoDB.Bson.BsonDocument.Parse(
                "{ legacyOrder: { $exists: true } }"));
        await db.RunCommandAsync<MongoDB.Bson.BsonDocument>(create);
        var receipts = db.GetCollection<MongoDB.Bson.BsonDocument>("AppliedOperations");
        if (cfg["index"] == "legacyUnique") {
            await receipts.Indexes.CreateOneAsync(new CreateIndexModel<MongoDB.Bson.BsonDocument>(
                Builders<MongoDB.Bson.BsonDocument>.IndexKeys.Ascending("legacyOrder"),
                new CreateIndexOptions { Unique = true, Name = "legacyOrder_1" }));
        }
        var hello = await db.RunCommandAsync<MongoDB.Bson.BsonDocument>(
            new MongoDB.Bson.BsonDocument("hello", 1));
        var receiptInfo = (await db.ListCollectionsAsync(new ListCollectionsOptions {
            Filter = new MongoDB.Bson.BsonDocument("name", "AppliedOperations")
        })).ToList().Single();
        var indexes = (await receipts.Indexes.ListAsync()).ToList();
        var observed = new {
            setName = hello.GetValue("setName", "").AsString,
            collection = receiptInfo["name"].AsString,
            options = receiptInfo["options"].ToString(),
            indexes = indexes.Select(i => new {
                name = i["name"].AsString,
                key = i["key"].ToString(),
                unique = i["name"].AsString == "_id_" || i.GetValue("unique", false).AsBoolean
            }).ToArray()
        };
"""


def prepare(source, out, feeds):
    reference = load(BASE / "lock.json")["controls"]["control"]
    files = kit["prepare"](source, out, "control")
    ensure(signature(files) == reference["inputs"], "base candidate drift")
    parent, worker = out / "Observer/Observe.cs", out / "Observer/Worker.cs"
    change(parent, "&replicaSet=rs0", "")
    change(parent, "        var db = client.GetDatabase(name);",
           "        var db = client.GetDatabase(name);" + SETUP)
    change(parent, "return new { name = example.Name, before, steps };",
           "return new { name = example.Name, observed, before, steps };")
    change(worker, "new { fault = ex.GetType().Name, writes }",
           """new { fault = ex.GetType().Name,
                    code = ex is MongoCommandException commandError ? commandError.Code :
                           ex is MongoWriteException writeError ? writeError.WriteError?.Code : (int?)null,
                    writes }""")
    packages = kit["kit"]["build"](out, feeds)
    ensure(packages == reference["packages"], "package drift")
    application = {k: sha((out / k).read_bytes()) for k in files if k.startswith("Services/")}
    ensure(all(files[k] == v for k,v in application.items()), "application edits")
    save(out / "application.json", application)
    return dict(compiler_exit=0, application=signature(application), file_count=len(application),
                packages=packages, observer=signature([sha(f.read_bytes()) for f in (parent,worker)]),
                binaries=binaries(out))


def binaries(root):
    path = root / "Observer/bin/Release/net8.0"
    files = {p.name:sha(p.read_bytes()) for p in path.glob("*.dll")
             if p.name.startswith("YGZ.") or p.name == "Observer.dll"}
    ensure("Observer.dll" in files and len(files) > 3, "missing assemblies")
    return files


def run(build, work, settings, hidden):
    # The worker process sees a fresh database. Only the parent observer
    # reads the collection setup. No participant can inspect this directory.
    work.mkdir(parents=True, exist_ok=False)
    shutil.copytree(build / "Observer/bin", work / "Observer/bin")
    ensure(binaries(work) == binaries(build), "binary drift")
    suite = BASE / "hidden.json" if hidden else HERE / "examples.json"
    shutil.copyfile(suite, work / "Observer/scenarios.json")
    (work / "scratch").mkdir()
    observe = runpy.run_path(str(MONGO))["observe"]
    scope = observe.__globals__
    if settings["topology"] == "standalone":
        scope["BOOT"] = scope["BOOT"].replace("--replSet rs0 --keyFile /key/replica", "--auth")
        scope["INIT"] = scope["INIT"].split("const ans=")[0] + "quit(0);"
    # One isolated process per invocation. Restore the caller's environment.
    old = os.environ.get("YGZ_LAB_SETTINGS")
    try:
        os.environ["YGZ_LAB_SETTINGS"] = json.dumps(settings)
        rows = observe(work)
    finally:
        if old is None:
            del os.environ["YGZ_LAB_SETTINGS"]
        else:
            os.environ["YGZ_LAB_SETTINGS"] = old
    save(work / "observed.json", rows)
    return rows


def grade(rows, hidden):
    if hidden:
        return kit["grade"](rows, True)
    return kit["oracle"]["grade"](rows, load(HERE / "examples.json"))
