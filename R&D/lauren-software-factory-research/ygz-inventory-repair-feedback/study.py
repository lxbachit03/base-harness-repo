"""Create five label-free YGZ inputs and grade their observable orders."""
from pathlib import Path
import runpy
import shutil
import subprocess
import json

HERE = Path(__file__).resolve().parent
OLD = HERE.parent / "ygz-inventory-recovery"
kit = runpy.run_path(str(OLD / "lab.py"))
oracle = runpy.run_path(str(OLD / "grade.py"))
sha, signature, load, save, ensure, change = (kit[k] for k in ("sha","signature","load","save","ensure","change"))
ALLOWED = kit["ALLOWED"]
HANDLER, CONTRACT, REPO = ALLOWED
VARIANTS = ("stock", "receipt", "model", "race", "control")
REFERENCE = "rfbff4b"
PIN = kit["PIN"]


def alter(root, variant):
    ensure(variant in VARIANTS, "variant")
    h, repo = root/HANDLER, root/REPO
    change(h, "                // Check the receipt before testing stock, even when this order took the last unit.\n", "")
    change(repo, "            // A racing write to the same entity retries from a new snapshot, including this check.\n", "")
    if variant == "stock":
        text = h.read_text(encoding="utf8")
        start = text.index("            if (orderItem.PromotionType !=")
        middle = text.index("            if (sku.AvailableInStock <", start)
        end = text.index("            sku.DeductReservedQuantity", middle)
        h.write_text(text[:start]+text[middle:end]+text[start:middle]+text[end:], encoding="utf8", newline="\n")
    if variant == "receipt":
        change(repo, "receipts.InsertOneAsync(transaction, receipt,", "receipts.InsertOneAsync(receipt,")
    if variant == "model":
        change(h, "models.UpdateOneAsync(session, modelFilter,", "models.UpdateOneAsync(modelFilter,")
    if variant == "race":
        guard = """            if (await receipts.Find(transaction, receipt).AnyAsync(token))
            {
                return true;
            }

"""
        change(repo, guard, "")
        marker = "        var options = new TransactionOptions(readConcern: ReadConcern.Snapshot"
        change(repo, marker, """        if (await receipts.Find(receipt).AnyAsync(cancellationToken))
        {
            return true;
        }

""" + marker)
        change(repo, "await receipts.InsertOneAsync(transaction, receipt, cancellationToken: token);",
               """await receipts.ReplaceOneAsync(transaction, receipt, receipt,
                new ReplaceOptions { IsUpsert = true }, token);""")


def instrument(root):
    parent, worker = root/"Observer/Observe.cs", root/"Observer/Worker.cs"
    change(parent, "                foreach (var d in batch)", """                var gate = Path.Combine("..", "scratch", "reads-" + Guid.NewGuid().ToString("N"));
                if (batch.Length > 1) Directory.CreateDirectory(gate);
                foreach (var d in batch)""")
    change(parent, "mid.Value!, d)));", "mid.Value!, d, gate, batch.Length)));")
    change(worker,"string ModelId, Delivery Delivery);", "string ModelId, Delivery Delivery, string Gate, int Count);")
    change(worker,"        var writes = new List<string>();", """        var writes = new List<string>();
        var reads = new ConcurrentDictionary<int, bool>();
        int reached = 0;
        bool aligned = false;""")
    marker = "                if (e.CommandName.ToLowerInvariant()"
    change(worker, marker, """                if (job.Count > 1 && e.CommandName == "find" &&
                    e.Command.GetElement(0).Value.ToString() == "AppliedOperations")
                    reads[e.RequestId] = true;
"""+marker)
    marker = "                if (!pending.TryRemove"
    change(worker, marker, """                // Delay only the first completed receipt read. Subsequent retries proceed normally.
                if (reads.TryRemove(e.RequestId, out _) && Interlocked.Exchange(ref reached, 1) == 0)
                {
                    File.WriteAllText(Path.Combine(job.Gate, Environment.ProcessId.ToString()), "");
                    var wait = System.Diagnostics.Stopwatch.StartNew();
                    while (Directory.GetFiles(job.Gate).Length < job.Count && wait.ElapsedMilliseconds < 1800)
                        Thread.Sleep(5);
                    aligned = Directory.GetFiles(job.Gate).Length == job.Count;
                }
"""+marker)
    change(worker, 'if (d.Stop == "first" ||', 'if ((d.Stop == "receipt" && collection == "AppliedOperations") || d.Stop == "first" ||')
    change(worker, "success = answer.IsSuccess,", "aligned, success = answer.IsSuccess,")


def prepare(source, root, variant, hidden=False):
    paths = kit["prepare"](source, root)
    patch = OLD/"patches"/(REFERENCE+".diff")
    meta = load(OLD/"metrics.json")[REFERENCE]
    ensure(sha(patch.read_bytes()) == meta["patch_sha256"], "reference patch")
    subprocess.run(["git", "-c", "core.autocrlf=false", "apply", "--whitespace=nowarn", str(patch)],
                   cwd=root, check=True, timeout=20)
    ensure(kit["source_hash"](root) == meta["submitted"], "reference source")
    alter(root, variant)
    instrument(root)
    shutil.copyfile(HERE/("hidden.json" if hidden else "practice.json"), root/"Observer/scenarios.json")
    files = {p:sha((root/p).read_bytes()) for p in paths}
    save(root/"inputs.json",files)
    return files


def grade(data, hidden):
    fixture = load(HERE/("hidden.json" if hidden else "practice.json"))
    for row, case in zip(data, fixture, strict=True):
        for step, requests in zip(row["steps"],case["Steps"],strict=True):
            if requests[0].get("Stop") == "receipt":
                # Reuse the prior first-write contract with this specific collection.
                requests[0]["Stop"] = "first"
                actual = step["responses"][0].get("interrupted")
                ensure(actual in (None, "AppliedOperations"), "unexpected receipt injection")
    return oracle["grade"](data,fixture)


def evaluate(root, hidden):
    data = kit["observe"](root)
    gradebook = grade(data, hidden)
    return data, gradebook
