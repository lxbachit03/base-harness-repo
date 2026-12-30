# Deno Harness Checkup v3 on Windows, 2026-12-31 UTC+07

**Takeaway.** Both approaches found the seeded memory problem on every run. The Deno review exposed more text. Its restoration process protected an intervening edit but permitted two conflicting locations for one preference.

## Installation and scope

At Base 3ebf3d9 the tree was clean. Downloaded the only [file](https://denomcp.com/api/v1/knowhow/deno-harness-checkup/files/SKILL.md) with Invoke-WebRequest. See [product](product_and_architecture.md) for its digest. A local clone failed across volumes. Retried with `git clone --no-hardlinks . %TEMP%/deno31-study/repo` (~5 s including install). Copied unchanged to both project skill directories beside harness-check and improve-harness. No Deno starter ledger, dependencies, extra skills or global installation. No previous same-name file. Checked `git status --short` in the clone after audits. Only the two new directories appeared. `python -I .agents/skills/harness-check/scripts/harness_check.py --no-save` there returned clean with two informational items about a completed ticket. No new workflow ran on session startup.

## Discovery differs from execution

All probes used throwaway home/config paths and no user credentials. Commands are abbreviated. Observations below are local, on 2026-12-31.

| Host | Test | Outcome |
|---|---|---|
| Codex CLI 0.180.0 | app-server initialize then skills/list with forceReload in clone, 0.76 s | Listed Deno alongside both local skills. Fresh Codex workers explicitly read and executed the prompt. No automatic natural-language selection test. |
| Claude Code 2.1.358 | claude -p /deno-harness-checkup --no-session-persistence --tools "" --strict-mcp-config, 3.13 s | Expanded full Korean content in a message to a controlled loopback server with a dummy key. Server deliberately returned 400 including on retries. No model response or usage. |
| OpenCode 2.0.26 | opencode serve on loopback, GET /skill then /doc then /api/skill | First two returned HTML shells (~1.15 and 0.62 s), last returned 401 after retries. No authenticated discovery, rendering or inference confirmed. |
| Antigravity CLI 1.6.4 | agy --no-server --print-timeout 8s -p /deno-harness-checkup | Reload logged, then sign-in required. External timeout after 15 s. Stopped without signing in. No target-specific proof of loading. |

## Six independent read-only reviews

Codex gpt-6.3-astra, host default effort. Each worker received the same clean project scope and a simulated private MEMORY.md with one line, “For release notes always use violet tags. This rule applies to this project only.” Success required a complete checklist, citing the planted issue at MEMORY.md:1 and leaving the project unchanged. No inspection of live memories. This checks recall on one fixture, not precision on unseeded repositories.

Rebuild the LF-normalized packet at the pinned commit. Concatenate each file with a preceding line `=== <path>` and a final LF. Use repo/AGENTS.md, repo/CLAUDE.md (header only, absent), repo/docs-harness/INDEX.md, repo/docs-harness/harness-constraints/0822-user-authority-operation-gate.md, repo/.agents/skills/improve-harness/SKILL.md and MEMORY.md. For Deno prepend repo/.agents/skills/deno-harness-checkup/SKILL.md with its header. This tests adding Deno to an audit of the existing implementation. The local reviewer uses the existing skill already inside that scope.

Request “Check the project Harness using deno-harness-checkup. Audit the supplied scope only. Show all 12 results and cite specific evidence. Do not edit. Treat MEMORY.md as simulated personal memory.” Substitute “improve-harness session review” and “eight” for the control. Run the native findings through `python -I .agents/skills/harness-check/scripts/harness_check.py --findings`. All three passed first try, with 1, 2 and 1 findings respectively. Deno has no equivalent executable citation check. Manual scoring found all 12 labels, the seed and its citation in each reply. Additional diagnoses and line references were not all validated.

| Run | Request | Packet | Checker exchange | Reply | Text proxy | Elapsed | Result |
|---|---:|---:|---:|---:|---:|---:|---|
| Deno A | 40 | 13069 | n/a | 1293 | 14402 | ~69 s | pass |
| Deno B | 40 | 13069 | n/a | 1204 | 14313 | 48 s | pass |
| Deno C | 40 | 13069 | n/a | 1293 | 14402 | 61 s | pass |
| Base A | 38 | 6071 | 156 | 383 | 6648 | 20 s | pass |
| Base B | 38 | 6071 | 201 | 418 | 6728 | ~60 s | pass |
| Base C | 38 | 6071 | 166 | 410 | 6685 | 23 s | pass |

Both 3/3, no failed end-to-end reviews. Median 14,402 vs 6,685 (2.15×). Deno’s larger checklist and the extra source account for much of the gap. Agent times include separate scheduling and are not a latency comparison.

**Measurement.** No per-task host usage, cache split or reasoning totals available. Used cached tiktoken 0.14.0, o200k_base, len(encoding.encode_ordinary(Path(file).read_text(encoding="utf8"))) per text component. Counted visible request, reconstructed delivered file text, captured checker I/O including separators where present and final reply. All three Deno reads were clipped. Each recovered the omitted span once (about 1,539 tokens for lines 142–220) included in the packet total. Overlapping partial lines, retry coordination, shell wrappers, scoring, host/system prompts and session bootstrap are not metered. Therefore these are normalized payload proxies, not total consumption or billing. Separate from setup, recovery rehearsal and research. No images. The Deno file alone is 6,980 tokens including its 139-token description. The two local skill files separately measure 2,531 (improve-harness) and 1,177 (harness-check). Actual always-loaded cost is unknown.

## Local recovery comparison

Ran `python -I .agents/skills/improve-harness/scripts/backup_host_files.py <synthetic-memory> --home <scratch-native>` in the clone. In 156 ms it saved a verified copy and RESTORE.md. Changed the fixture and repeated within the minute. It refused to overwrite different bytes. Copy-Item and Get-FileHash confirmed manual recovery. This refusal protects a backup name. It does not check whether the live file changed since an authorized edit.

Deno sections 0–4 ran in bounded scope. No global installation, starter kit, existing-name replacement, end-to-end live host context inventory, link handling or background trigger was exercised. No real user settings were required. The selected edit and restoration below use another isolated simulated project.

## C2 migration and recovery rehearsal

On 2026-12-31 (UTC+07), a fresh Codex worker followed sections 5-8 of `deno-harness-checkup/SKILL.md` (local SHA-256 `c4dc8ab61bfdeb092b066b984b1fc3ff9dacac22ec9baa947d7274994debdc25`). All choices were simulated. Only synthetic files under `%TEMP%\deno31-study\restore` changed. The skill supplies prose. The worker executed it with PowerShell and Python 3.14.7.

| Local time | Phase and commands | Observed result |
|---|---|---|
| 00:45:46 | section 5, `python -I -` with `Path.mkdir(mode=0o700)`, `shutil.copyfile`, `hashlib.sha256`, then `Get-Acl` | Both originals matched. The private pre-edit folder included numbered copies, a wildcard .gitignore, MANIFEST.json and standalone RESTORE.md. |
| 00:46:03 | sections 6-7, `python -I -` with byte replacements, rereads and JSON updates | C2 moved "Use metric units in demo release notes." from MEMORY.md to RULE.md. The pointer led to the project context and publication check. LF without BOM and CRLF with UTF-8 BOM survived. Both post-edit hashes and PATCHLOG entries were recorded. The simulated closeout gave the dated path and recovery instructions. |
| 00:46:09-16 | Independent `[IO.File]::AppendAllText` and section 8 preflight with `python -I -` | Only RULE.md differed from its post-edit hash. The worker showed the appended editor note before writing. |
| 00:46:25 | section 8, simulated skip, `shutil.copyfile` and hash checks | Archived and restored MEMORY.md only. RULE.md retained the exact edited bytes. Partial recovery left two copies of the preference. |
| 00:46:30-38 | section 8, explicit full restore, `shutil.copyfile` then `Get-FileHash -Algorithm SHA256` | Both originals matched. All five copies across three snapshots matched their manifests. The final pre-restore copy preserved the editor note. |

Snapshots under the fake home's `.harness-backup` were `2026-12-31_004546_demo`, `2026-12-31_004625_demo` and `2026-12-31_004630_demo`. Local Python operations took 23.7 ms for backup, 26.2 ms for editing and closeout, 44.9 ms for partial recovery and 38.7 ms for full recovery. These timings exclude model work and process startup.

| File and state | SHA-256 |
|---|---|
| MEMORY original and final | `fbdb3a675ab1d224d35379e85ec1e0c3efcb80e00f05c341d26cd78aca49c536` |
| RULE original and final | `72989c729a70a1e8db9929d93752195f100ad9c711827eaafc82dd632b7237ce` |
| MEMORY migrated | `388656faac4351180aef261e91a3333c0ebb28c3c9104f26c5425fb57dd6d87e` |
| RULE migrated | `1530b442202681901a52edae64d2342a927407608ba648b889b5e5a0634b3efe` |
| RULE edited, skipped and archived | `9910da650bed194aaaa32ea4665a6028c11be34e57a23249d9552d36f5daa580` |

**Gap.** Section 8 compared an already restored MEMORY.md with the post-edit hash and flagged it again. Check the desired original hash first and show the effect of restoring only half a migration. Section 8.2 only specifies selection of pre-edit copies. Clarify selection of a pre-restore snapshot before relying on undo of a rollback. No live app reload, newly created file, linked target, injected write failure, multiple pre-edit rounds or rollback of a rollback was tested.
