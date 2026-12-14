# Formal verification registry

Use the [model catalog](registry.json) to find a check and the
[evidence snapshots](evidence.json) to see which inputs its last recorded
result covered. The [formal-verification skill](../../.agents/skills/formal-verification/SKILL.md)
coordinates new checks. The registry runs on demand.

## Inspect the working tree

From the repository root, use Python 3.9 or later. The [checker](../../.agents/skills/formal-verification/scripts/registry.py)
reads local text files. It needs no solver, Git history or network access.
It writes nothing and never executes commands from the catalog.

```text
python -I .agents/skills/formal-verification/scripts/registry.py
python -I .agents/skills/formal-verification/scripts/registry.py --model worker-authority
python -I .agents/skills/formal-verification/scripts/registry.py --model harness-permissions --json
```

The default root is the checkout containing the skill. Use `--root PATH`
to inspect another local copy with its own catalog and snapshots.
The default scan covers all registered checks. A model filter limits file
comparisons to one group. Both JSON documents must be well formed.

| Freshness | Exit | What to do |
| --- | --- | --- |
| `CURRENT` | 0 | Read the **recorded** verdict and its limits. No inputs changed. A recorded failure is still a failure. |
| `STALE` | 1 | Review the changed or missing files, definition or prerequisite. Repeat the relevant verification before reuse. |
| `INCONCLUSIVE` | 2 | Resolve a missing snapshot, invalid catalog, unknown model or unreadable input. Do not claim success. |

The highest exit code wins. A source edit invalidates reuse of the
evidence for that source. It does not refute the theorem. Restoring
the original inputs restores their match. A status request stops at
this report. Check unaffected rows even when another input is unreadable.

## Registered scope

| Model ID | Evidence and rerun path |
| --- | --- |
| `worker-authority` | [Permission Epoch](<../../R&D/formal-methods-skills-research/research_notes/Formal%20methods%20skills%20need%20a%20Harness%20pilot%20before%20adoption/epoch-alignment.md>) covers the cooperative receiver. The TLC, Z3, Lean and Rocq checks feed `replay`. See [#174](../../harness-improvements/1214-permission-epoch-alignment.md) and [#175](../../harness-improvements/1214-formal-verification.md). |
| `harness-permissions` | The [Z3 policy guide](../../.agents/skills/z3-constraints/references/checking.md) covers modeled parts of #009, #058, #074 and #075. [#171](../../harness-improvements/1214-z3-constraints.md) records both conflict and coverage results. |

A change to `epoch.py` affects the whole worker model. A change to
`PermissionEpoch.lean` affects Lean and the combined replay. A change
to #058 affects only the policy model. The catalog lists active
verification inputs. Historical prototypes, new files, undeclared
imports, host tool versions and unmodeled behavior need separate review.
The canonical skill paths use `.agents`. Check the Claude mirror with
[harness-check](../../.agents/skills/harness-check/SKILL.md).

The base repository stores pilot files under `R&D/` and historical
records under `harness-improvements/`. A checkout lacking those files
cannot reuse those results. Use a local model and local evidence for
consumer claims.

## Register or reverify a check

1. In `registry.json`, add a model under a stable lowercase ID with
   `name`, common `sources` and named `checks`. Give each check a
   `skill`, a scoped `claim`, `inputs` and a `record` path to the evidence.
   Include configuration, adapters, runners and other files that can
   change the result. Use repository-relative paths with forward slashes.
   Optional `requires` lists prerequisite check IDs in the same model.
   Keep dependencies acyclic.
2. Review the changed sources and their translation. Respect each
   specialist's own checks, including Z3 source fingerprints. Run the
   affected checks in prerequisite order. Record the command, versions,
   assumptions, limits, result and controls in the authorized evidence
   record. A new check without evidence stays `INCONCLUSIVE`.
3. Only when recording evidence is in scope, use `--json` on the verified
   inputs. Confirm they still match the run and the cited record.
   Set that check's entry in `evidence.json` under `model-id.check-id`.
   Use the full 40-character Git revision identifying the verified source,
   the actual `verdict` (`PASS`, `FAIL` or `INCONCLUSIVE`) and the complete
   `observed_sha256` map as `sha256`. Preserve other snapshots. Never
   promote an unavailable input or copy hashes just to clear a warning.
4. Rerun the registry. Verify downstream comparisons against the new
   prerequisite evidence before recording their own results. Remove
   a retired check and its snapshot together after reviewing dependents.

Files use SHA-256 of UTF-8 text without a leading BOM, with CRLF and CR
normalized to LF. Other whitespace and comments count. `@definition`
covers the check ID, sources and check definition. An `@model.check` key
binds a comparison to a particular prerequisite snapshot. Refreshing one
result cannot silently refresh a comparison. Treat snapshots as reviewed
repository data. Hashes cannot establish the truth of a recorded verdict.
