# Graphify 0.9.139 on the Base Harness documentation and checker

Measured on Windows on 2026-12-31. Source was [Graphify at 5e47ba75](https://github.com/Graphify-Labs/graphify/tree/5e47ba759087462481ac1903a94134d394b83c48). Base HEAD was `7e4bd6865a966debf98235a2e164157fc1d4f098`. The source worktree was clean. This is a local feature trial. Times include process startup, exclude the shared installation and represent single observations.

## Takeaway

The offline update found every tracked Markdown page in the documentation folder. It returned two requested sections verbatim with the resolver's double-colon syntax. The syntax shown in CLI help failed. Keep the original graph and source files for section reads. Keep the Harness startup checks in place. A file-level reference cannot identify which rule applies.

## Setup and method

`git clone --no-hardlinks <Base> extra` took 2.607 s. The scratch checkout matched HEAD. The shared virtual environment used Python 3.14.7. `graphify --version` returned 0.9.139 in 0.213 s. Child processes received an allowlist of environment variables. Home, profile, application data, temporary files and caches pointed to a disposable directory. Git used only local file transport. The run used `GRAPHIFY_BACKEND=none`, `GRAPHIFY_NO_AUTO_REFRESH=1`, `GRAPHIFY_MAX_WORKERS=2` (1 for watch), `PYTHONHASHSEED=0` and UTF-8. No API credentials were passed.

Commands below omit `graphify` unless identified otherwise. Run them from `docs-harness` (D), `.agents/skills/harness-check/scripts` (S) or the clone root (R). G denotes `graphify-out/graph.json` under that directory. All times are seconds. The command output and direct file checks are the evidence for these observations.

## Markdown and code

| Command | Seconds | Observed result |
| --- | ---: | --- |
| D `update . --history` | 5.141 | 113 AST inputs, 1,083 nodes, 1,226 edges, 125 communities. The command skipped the CFG and TLA files as unclassified. |
| D repeat | 1.170 | No relevant changes. History counted 2,309 unchanged facts. |
| S `update . --history` | 1.873 | One checker file, 200 nodes, 475 edges, 13 communities. |
| D `cluster-only . --no-label --timing` | 0.932 | Regenerated JSON, HTML and Markdown report with 125 communities. |
| D `diagnose multigraph --json` | 0.762 | 1,226 valid candidates and no dangling endpoints in the saved graph. |
| D/project-constraints `update . --no-cluster` | 1.162 | Two Markdown files, 11 nodes, 9 edges. No HTML or report. |
| D `path "Session retrieval" "Unit test authority"` | 0.731 | Three hops through Harness Index and INDEX.md to 1115-unit-test-authority.md. |

Compared `git ls-files '*.md'` from D with graph node source paths. The two sets matched exactly. There were 108 page nodes and 946 heading nodes. The graph had 217 Markdown references. They started at pages, including 213 page-to-page references. For INDEX.md, 48 inline links reduced to 36 distinct in-scope files and 4 outside D after removing anchors and duplicates. All 36 were undirected neighbors. Only 27 edges named INDEX.md as the source. The other 9 cited the linked file. Edge direction alone cannot establish the original link list.

### Section retrieval

- D `section --help` (0.243) shows `path/file.md#<heading>`. D `section "INDEX.md#Session retrieval"` failed twice, before and after clustering (0.805, 0.904, exit 4). A hyphenated heading failed too (0.819). The same pattern failed for `harness-constraints/0822-user-authority-operation-gate.md#Constraint` (0.841).
- D `section "INDEX.md::Session retrieval"` (0.745), `section "Session retrieval"` (0.755) and `section index_session_retrieval` (0.740) returned lines 5–49. D `section Constraint` (0.894) reported 7 candidates and exited 3. `section harness-constraints/0822-user-authority-operation-gate.md::Constraint` (0.803) selected lines 14–47. Both qualified bodies matched the corresponding 45 and 34 source lines after newline normalization.
- Compare the [help string](https://github.com/Graphify-Labs/graphify/blob/5e47ba759087462481ac1903a94134d394b83c48/graphify/cli.py#L3487) and [resolver](https://github.com/Graphify-Labs/graphify/blob/5e47ba759087462481ac1903a94134d394b83c48/graphify/sections.py#L190).

## File exports

| Command | Seconds | File check |
| --- | ---: | --- |
| D `export html` | 0.644 | 1,028,168 bytes. Contains Session retrieval and a vis-network 9.1.6 script URL at unpkg.com. |
| D `tree` | 0.561 | 99,252 bytes. Contains Session retrieval and a D3 v7 script URL at d3js.org. |
| S `export callflow-html --lang en` | 0.533 | 131,482 bytes. CLI reported 13 sections, 12 Mermaid diagrams and 11 call tables. Includes checker symbols and a Mermaid 11 script URL at cdn.jsdelivr.net. |
| D `export wiki` | 0.733 | 135 articles plus index.md. |
| D `export obsidian` | 2.555 | 1,208 Markdown notes. Parsed graph.canvas with 1,208 nodes and 200 edges. |
| D `export graphml` | 0.822 | Parsed XML with 1,083 nodes and 1,226 edges. |
| D `export svg` | 20.572 | Parsed SVG XML, 3,786,517 bytes. Includes Session retrieval. |
| D `export neo4j`, `export falkordb`, then Neo4j again | 0.647, 0.542, 0.492 | Both formats use cypher.txt. The latter two files matched byte for byte. Each had 1,083 MERGE and 1,226 MATCH lines. |

The file checks did not load the external scripts, exercise the viewers or import Cypher into a database. For an offline review, use the Markdown, SVG or GraphML artifacts. Verify approved script hosting before relying on interactive HTML.

## History

Use D, H = the full Base SHA above, N = `index_session_retrieval`, T = `2026-12-31T00:01:00Z`, DB = `graphify-out/view.db`.

- `history stats` (0.289) showed 1,083 live nodes, 1,226 live edges and two commit records. Both records had the same SHA after the unchanged repeat.
- `history timeline N` (0.299) listed the node and containment edge. `history cite N --at-commit H --context 2` (0.308) returned INDEX.md lines 3–7 around the correct heading at line 5.
- `history export-sqlite DB` (0.381) wrote 2,309 versions. `history at-commit H`, `history as-of T` and `history neighbors N --at-commit H` took 0.294, 0.297 and 0.282. Repeating with `--store DB` took 0.300, 0.320 and 0.250. The four graph views matched after sorting the node and edge records. Both neighbor queries returned one containment edge.
- `history ingest G --partial --history graphify-out/isolated.json` (0.298) added 2,309 facts in a separate log. This trial covered one distinct commit.

## Combining graphs

- R `merge-graphs D/G S/G --out G` (0.606) unified four external nodes, giving 1,279 nodes and 1,701 edges. Repeating with `--previous G --out graphify-out/remerged.json` (0.699) restored 1,279 community IDs. R `cluster-only . --no-label --no-viz` (1.342) yielded 130 communities. R `section "Session retrieval"` refused merged provenance (0.854, exit 1) [by design](https://github.com/Graphify-Labs/graphify/blob/5e47ba759087462481ac1903a94134d394b83c48/graphify/sections.py#L130). The same query worked in D.
- R `merge-driver before.json current.json other.json` (0.783) ran on disposable copies under graphify-out. The first two were D/G and the third was S/G. The rewritten current file had 1,279 nodes and 1,701 edges.
- `global path` (0.493) confirmed the store was inside the fake home. `global add G --as docs` from D and `global add G --as scripts` from S took 0.572 and 0.665. Repeating docs (0.618) skipped an unchanged graph. `global list` (0.555) showed both tags. `global remove docs`, `global remove scripts` and `global list` (0.537, 0.494, 0.468) emptied the manifest. The JSON retained 15 isolated external module nodes.
- Repeat with tags docs-harness and scripts (add 0.590, 0.762, remove 0.667, 0.523). Both runs produced 1,279 nodes and 1,700 edges. Compared with merge-graphs, the only missing edge was the recursive call in `harness_check.py:695`. [Global add filters self-loops](https://github.com/Graphify-Labs/graphify/blob/5e47ba759087462481ac1903a94134d394b83c48/graphify/global_graph.py#L169). Use the per-project graph for recursive call analysis.
- D `cache-check graphify-out/input-list.txt --root .` (0.217) and `--deep` (0.191) both returned 0 hits, 2 misses for INDEX.md and the unit-test authority file. D `merge-chunks graphify-out/chunk-0.json graphify-out/chunk-1.json --out graphify-out/chunks-joined.json` (0.465) joined two structural subsets from those same pages into 16 nodes and 14 edges. This simulated the fragment format only.

## Git and file changes

- R `hook status`, `hook install`, `hook status`, `hook install` (0.312, 0.328, 0.358, 0.312) installed post-commit, post-checkout, post-merge and post-rewrite plus a merge driver in local Git config and .gitattributes. Repeat install detected the existing hooks.
- A disposable `graphify-out/.graphify_root` marker targeted docs-harness. R `git hook run post-checkout -- <HEAD~1 SHA> <HEAD SHA> 1` simulated a branch switch. It returned in 0.392 and finished a background rebuild within 2.915. The fake-home log showed 113/113 cache hits and 1,083 nodes. The graph timestamp advanced. No branch change, commit, rewrite or merge took place. R `hook uninstall` and `hook status` (0.244, 0.253) restored the original hook file list, local config and attributes. Both files matched the original bytes.
- S `watch .` ran for 20.041 with a three-second debounce. Adding a temporary copy of search_worker_gate.py rebuilt 200 nodes / 475 edges to 215 / 517 within 5.749. Copies of INDEX.md and a text note set the pending flag in 3.626 and 3.724. Neither triggered an immediate graph rebuild. Removing all three restored 200 / 475 in 4.760. The trial stopped its own watcher process tree.
- S `check-update .` before, after and after deletion took 0.238, 0.228 and 0.263. Each exited 0. Only the first was silent. `update . --force` (1.340) left the pending semantic flag set (check 0.216).
- Adding the same INDEX.md copy as trial_watch.md and running S `update .` (1.365) re-extracted one of two inputs and produced 209 nodes / 483 edges. `section "trial_watch.md::Session retrieval"` (0.580) returned lines 5–49. Removing the copy and repeating `update .` (1.402) restored 200 / 475. Both `check-update .` calls (0.239, 0.238) still reported pending semantic extraction. For Markdown changes run a structural update explicitly. The pending flag tracks a separate semantic step.
- D `add <file URI for INDEX.md> --dir graphify-out/raw` (0.241) and `add INDEX.md --dir graphify-out/raw` (0.266) exited 1. [Validation permits only HTTP and HTTPS](https://github.com/Graphify-Labs/graphify/blob/5e47ba759087462481ac1903a94134d394b83c48/graphify/security.py#L114). No remote ingestion, network service, database push or credential-backed step ran in this trial.

Final scratch `git status --short` showed only untracked graphify-out directories under R, D, S and D/project-constraints. The source checkout remained clean.
