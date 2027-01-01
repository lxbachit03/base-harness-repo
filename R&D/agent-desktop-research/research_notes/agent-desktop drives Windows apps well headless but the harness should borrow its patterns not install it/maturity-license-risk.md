# agent-desktop (vercel-labs/agent-desktop): maturity, license and risk

**Update read 2026-12-30 (Bangkok).** All observations and counts below use that date unless stated otherwise. A shallow clone of [v1.4.1](https://github.com/vercel-labs/agent-desktop/releases/tag/v1.4.1) resolved to [`e00ed7ab4b53e5dbbe2a01600783b33ca97fbd29`](https://github.com/vercel-labs/agent-desktop/commit/e00ed7ab4b53e5dbbe2a01600783b33ca97fbd29), the [npm package’s `gitHead`](https://registry.npmjs.org/agent-desktop/1.4.1). This review inspected source, public records and archives. It did not install or run the target. The earlier study follows unchanged.

## 1. Who maintains the release and what can the Harness reuse?

### Takeaway

Vercel Labs publishes an active project with a concentrated contribution history. Apache-2.0 permits reuse under its terms. Pin the package and review license notices before redistributing upstream material.

### Cited Findings

- [GitHub](https://api.github.com/repos/vercel-labs/agent-desktop) dates the repository to 2026-02-19 UTC and reported 29,760 stars on 2026-12-30. The [contributors API](https://api.github.com/repos/vercel-labs/agent-desktop/contributors?per_page=100) credited `lahfir` with 411 of 524 contributions across 10 accounts, including bots. [npm](https://registry.npmjs.org/agent-desktop) listed `lahfir` and `vercel-release-bot` as maintainers.
- The [release list](https://api.github.com/repos/vercel-labs/agent-desktop/releases?per_page=100) contained 53 releases. GitHub published v1.4.1 at 23:20 UTC on 2026-12-09, or 06:20 in Bangkok on 2026-12-10. [npm](https://registry.npmjs.org/agent-desktop) published it two minutes later and still labeled it `latest`. The [observed main revision](https://github.com/vercel-labs/agent-desktop/compare/v1.4.1...433a9ca3624e44ebdd56827e9b5017fb19803a32) was 73 commits ahead.
- The [source license](https://github.com/vercel-labs/agent-desktop/blob/v1.4.1/LICENSE#L89-L129) and [package manifest](https://github.com/vercel-labs/agent-desktop/blob/v1.4.1/npm/package.json) identify Apache-2.0. The [npm archive](https://registry.npmjs.org/agent-desktop/-/agent-desktop-1.4.1.tgz) contained no standalone LICENSE file. [Apache section 4](https://www.apache.org/licenses/LICENSE-2.0) covers distribution of copies and derivative works.

### Inferences

- If redistributing copied code or skills, include the license, retain applicable notices and mark changed files. Track the source revision. Review new releases before changing the pin.

### Gaps

- Commit counts do not establish who holds release permissions or how many people could maintain the project. Third-party redistribution obligations were outside this review.

## 2. What did the Windows checks establish?

### Takeaway

Both upstream Windows jobs passed at the release commit. They establish build and test coverage. A passing fixture build alone says little about real applications under a particular desktop policy.

### Cited Findings

- [Windows x64](https://github.com/vercel-labs/agent-desktop/actions/runs/48423633310/job/148731275532), [ARM64](https://github.com/vercel-labs/agent-desktop/actions/runs/48423633310/job/148731275815) and [library test count parity](https://github.com/vercel-labs/agent-desktop/actions/runs/48423633310/job/148736766741) passed. The [workflow](https://github.com/vercel-labs/agent-desktop/blob/v1.4.1/.github/workflows/ci.yml#L577-L846) runs core and Windows library tests on both. x64 adds CLI and FFI tests, checks the end-to-end test scripts and compiles the fixture. ARM64 runs the npm shim against a binary supplied by the build.
- The [separate Windows probe](https://github.com/vercel-labs/agent-desktop/blob/v1.4.1/.github/workflows/windows-capability-probe.yml#L1-L33) runs manually or for selected pull-request paths. The [workflows at this commit](https://api.github.com/repos/vercel-labs/agent-desktop/actions/runs?head_sha=e00ed7ab4b53e5dbbe2a01600783b33ca97fbd29) included CI, release and supply-chain checks, with no Windows capability probe.
- The [release notes](https://github.com/vercel-labs/agent-desktop/blob/v1.4.1/CHANGELOG.md#L5-L30) report headless typing into native edits, readback and static MSVC runtime linking. The [background Chromium request](https://github.com/vercel-labs/agent-desktop/issues/395) and [related proposal](https://github.com/vercel-labs/agent-desktop/pull/400) remained open.

### Inferences

- Recheck foreground focus and final field contents in each target application before trusting unattended edits. Test native controls and Chromium separately.

### Gaps

- This review did not reproduce the CI runs or measure application reliability. The job results come from upstream GitHub Actions.

## 3. Which security advisories apply to this release?

### Takeaway

The repository and npm package searches returned no public advisory. A separate dependency check found three RustSec denial-of-service records affecting versions in the Linux adapter. The release checks predate those disclosures.

### Cited Findings

- [Repository advisories](https://github.com/vercel-labs/agent-desktop/security/advisories) and the [GitHub advisory query for the exact npm version](https://api.github.com/advisories?ecosystem=npm&affects=agent-desktop%401.4.1) each returned zero. Upstream maintains a [private reporting policy](https://github.com/vercel-labs/agent-desktop/blob/v1.4.1/SECURITY.md). The [release-commit audit](https://github.com/vercel-labs/agent-desktop/actions/runs/48423633255/job/148731275181) passed its [dependency and workflow checks](https://github.com/vercel-labs/agent-desktop/blob/v1.4.1/.github/workflows/supply-chain.yml).
- I compared all 171 registry package/version pairs in [Cargo.lock](https://github.com/vercel-labs/agent-desktop/blob/v1.4.1/Cargo.lock) against the [OSV crates.io export](https://osv-vulnerabilities.storage.googleapis.com/crates.io/all.zip) dated 2026-12-30 13:03 UTC. I excluded withdrawn entries and checked explicit versions and semantic version ranges. Seven records matched. The [OSV export](https://google.github.io/osv.dev/data/#per-ecosystem-downloads) changes over time.
- Four matches are maintenance notices that [upstream explicitly ignores](https://github.com/vercel-labs/agent-desktop/blob/v1.4.1/deny.toml#L1-L9). The Windows adapter uses [`uiautomation 0.25.0`](https://github.com/vercel-labs/agent-desktop/blob/v1.4.1/Cargo.lock#L1311-L1318), which pulls in [`chrono 0.4.45`](https://github.com/vercel-labs/agent-desktop/blob/v1.4.1/Cargo.lock#L384-L386) ([RustSec 0543](https://rustsec.org/advisories/RUSTSEC-2026-0543.html)). The others cover [zvariant](https://rustsec.org/advisories/RUSTSEC-2026-0370.html), [zbus_names](https://rustsec.org/advisories/RUSTSEC-2026-0371.html) and [zvariant_derive](https://rustsec.org/advisories/RUSTSEC-2026-0372.html).
- The [Linux adapter](https://github.com/vercel-labs/agent-desktop/blob/v1.4.1/crates/linux/Cargo.toml#L15) pins `zbus 5.19.0`. [RustSec 0724](https://rustsec.org/advisories/RUSTSEC-2026-0724.html) and [0740](https://rustsec.org/advisories/RUSTSEC-2026-0740.html) cover D-Bus availability failures. [Locked `zvariant 5.15.1`](https://github.com/vercel-labs/agent-desktop/blob/v1.4.1/Cargo.lock#L1719-L1722) falls under [0741](https://rustsec.org/advisories/RUSTSEC-2026-0741.html). RustSec issued these on 2026-12-27 and 2026-12-29. The last two share `GHSA-v9rf-3vmw-55xv`. The [CLI selects different adapters by OS](https://github.com/vercel-labs/agent-desktop/blob/v1.4.1/src/Cargo.toml#L18-L28).

### Inferences

- Defer Linux rollout until an upstream build includes the fixes, then rescan. On the current major versions, check for at least `zbus 5.19.2` and `zvariant 5.15.2` per the advisories above. Track Windows dependency maintenance separately.

### Gaps

- Version matches establish dependency exposure. They do not establish reachability in a running application. The Linux findings provide no evidence of a Windows denial of service.

## 4. Can the Windows artifacts be traced to the release?

### Takeaway

The registry signatures and build attestations verified. The Windows executables matched across distribution channels. Windows application control remains a separate deployment constraint.

### Cited Findings

- I read the [npm archive](https://registry.npmjs.org/agent-desktop/-/agent-desktop-1.4.1.tgz) in memory. SHA-512 matched the [registry integrity field](https://registry.npmjs.org/agent-desktop/1.4.1). Node’s signature verifier validated both registry signatures using the same [published key](https://registry.npmjs.org/-/npm/v1/keys) and [npm’s signed message format](https://docs.npmjs.com/about-registry-signatures/).
- Using npm’s existing [Sigstore 4.1.1 library](https://registry.npmjs.org/sigstore/4.1.1), I verified the signed SLSA provenance for [npm](https://registry.npmjs.org/-/npm/v1/attestations/agent-desktop@1.4.1) and [GitHub](https://api.github.com/repos/vercel-labs/agent-desktop/attestations/sha256%3A6eedf935ad62b73bd8fe2ce029d870694455f9a0b26bc5a548d4e0eebf8a0f7d). I required the GitHub Actions issuer `https://token.actions.githubusercontent.com` and the repository’s [release workflow](https://github.com/vercel-labs/agent-desktop/blob/v1.4.1/.github/workflows/release.yml#L775-L845) identity on `refs/heads/main`. Both statements named the pinned source commit.
- For x64 and ARM64, both CLI archives and both FFI ZIPs matched their signed SHA-256 digests, the [release API](https://api.github.com/repos/vercel-labs/agent-desktop/releases/tags/v1.4.1) and [checksums.txt](https://github.com/vercel-labs/agent-desktop/releases/download/v1.4.1/checksums.txt). Each EXE matched its npm copy byte for byte and its bundled digest. Both EXEs and both DLLs had empty [PE certificate tables](https://learn.microsoft.com/en-us/windows/win32/debug/pe-format#the-attribute-certificate-table-image-only), so none carried an embedded Authenticode signature. [Issue 691](https://github.com/vercel-labs/agent-desktop/issues/691) remains open for a block observed on an earlier version.
- The [postinstall script](https://github.com/vercel-labs/agent-desktop/blob/v1.4.1/npm/scripts/postinstall.js) normally checks bundled digests and can [rewrite matching npm launchers](https://github.com/vercel-labs/agent-desktop/blob/v1.4.1/npm/lib/windows-bin.js). Its fallback fetches the archive and checksum from the same GitHub release. It prints manual attestation guidance on failure.

### Inferences

- Recheck origin and hashes on each upgrade. If Windows blocks the program, retain application control and wait for a signed build or an approved deployment route.

### Gaps

- I did not check external Windows catalog signatures, reproduce Smart App Control behavior or rebuild binaries from source.

## 5. What can leave the machine or change the desktop?

### Takeaway

This release removed the Jev helper. A caller can still send screen-derived content to a model. MCP gives the caller broad authority even in headless mode.

### Cited Findings

- [PR 864](https://github.com/vercel-labs/agent-desktop/pull/864) removed `jev-desktop` on 2026-12-09. The [replacement guide](https://github.com/vercel-labs/agent-desktop/blob/v1.4.1/apps/docs/content/docs/guides/decision-models.mdx) shows caller code posting goals, UI candidates and history to an endpoint chosen by the caller. The [CDP implementation](https://github.com/vercel-labs/agent-desktop/blob/v1.4.1/crates/core/src/system/cdp_endpoint.rs#L67-L80) probes loopback over HTTP. [Linux X11](https://github.com/vercel-labs/agent-desktop/blob/v1.4.1/crates/linux/src/system/x11/bounded.rs#L99-L125) supports TCP.
- [New sessions](https://github.com/vercel-labs/agent-desktop/blob/v1.4.1/apps/docs/content/docs/sessions.mdx#L104-L108) record traces by default. Screenshots are optional. [MCP](https://github.com/vercel-labs/agent-desktop/blob/v1.4.1/apps/docs/content/docs/guides/mcp.mdx) applies `--headed` server-wide and exposes program launch. Proposals for [read-only mode](https://github.com/vercel-labs/agent-desktop/pull/587) and [per-call headed mode](https://github.com/vercel-labs/agent-desktop/pull/746) closed without merging.

### Inferences

- Prefer scoped CLI calls when a task needs only observation. Keep confirmations for actions and launches. Use private state, disable unnecessary traces and omit sensitive UI labels and values from any approved remote request.

### Gaps

- No traffic capture was performed. Source inspection cannot rule out network activity by launched applications or the host agent.

---

## Historical study from 2026-12-06

Read 2026-12-06. Version read: `v1.4.0` (`43d839c`), HEAD `0cb38a8`. Sources: GitHub REST API (unauthenticated, no 403 hit), npm registry and download API, the cloned repo. Contributor e-mails were not copied; handles only.

## Age, activity and maintainers

### Takeaway

The project is ten months old, very popular, and releases fast. One maintainer wrote most of the code.

### Cited Findings

- **Repo**: created 2026-02-19, 28,279 stars, 2,116 forks, 60 watchers, Apache-2.0, not archived (2026-12-06). — [GitHub API](https://api.github.com/repos/vercel-labs/agent-desktop)
- **History**: first commit `a346f242` on 2026-02-19; 420 commits and 54 tags at HEAD; v1.0.0 on 2026-10-27. — [commits](https://github.com/vercel-labs/agent-desktop/commits/main)
- **Releases**: 52 GitHub releases; recent cadence v1.0.2 (10-30), v1.1.0 (11-03), v1.2.0 (11-05), v1.3.0 (11-12), v1.3.1 (11-13), v1.4.0 (12-01). — [releases](https://github.com/vercel-labs/agent-desktop/releases)
- **npm**: package created 2026-02-23, 51 versions, maintainers `vercel-release-bot` and `lahfir`; 62,077 downloads in the week 2026-11-29..12-05 and 226,872 in the last month. — [npm registry](https://registry.npmjs.org/agent-desktop); [npm downloads API](https://api.npmjs.org/downloads/point/last-week/agent-desktop)
- **Contributors**: lahfir 308 commits, github-actions[bot] 43, detail-app[bot] 26, ctate 22, dependabot 14, Railly 3, others 1 each. — [contributors API](https://api.github.com/repos/vercel-labs/agent-desktop/contributors)
- **Issues and PRs**: 161 issues (27 open), 620 PRs; 112 issues match "windows". — [issues](https://github.com/vercel-labs/agent-desktop/issues)

### Inferences

- Bus factor is about one: lahfir wrote about 73% of commits (308 of 420).
- Six releases in five weeks means the behavior the Harness relies on can change within a month (see the headed-table changes in the architecture note).

### Gaps

- Stars and downloads say nothing about Windows success rates; no independent benchmark of Windows reliability was found.

## Tests and Windows CI

### Takeaway

Windows is a tested platform, on x64 and ARM64 runners, and the workflows are hardened.

### Cited Findings

- **CI**: `ci.yml` has a `test-windows` job on `windows-latest` and `windows-11-arm`; release builds run on both; a separate `windows-capability-probe.yml` probes Windows capabilities. — [.github/workflows](https://github.com/vercel-labs/agent-desktop/tree/v1.4.0/.github/workflows)
- **Supply-chain workflow**: actions pinned by SHA, release metadata consistency check, npm package and publish policy check, Cargo dependency policy, secret and privacy scan, and a `zizmor` workflow audit. — [supply-chain.yml](https://github.com/vercel-labs/agent-desktop/blob/v1.4.0/.github/workflows/supply-chain.yml)
- **Windows probes**: `probes/windows/` holds PowerShell probes and captures from a Windows devbox, for example a latency baseline of `snapshot --app notepad.exe -i` at a 155.4 ms median (min of seven runs) [self-reported]. — [cost-baseline-devbox.json](https://github.com/vercel-labs/agent-desktop/blob/v1.4.0/probes/windows/24-fixture-e2e/captures/cost-baseline-devbox.json)
- **Docs caveat**: the Windows docs page says its behavior "was not run for these docs". — [windows.mdx](https://github.com/vercel-labs/agent-desktop/blob/v1.4.0/apps/docs/content/docs/platforms/windows.mdx)

### Gaps

- CI test content for Windows UI (real apps vs mocks) was not read in detail.

## Open Windows issues that bear on this Harness

### Cited Findings

- **#691** (open, 2026-11-15): Smart App Control blocks the unsigned v1.3.1 exe; the Node launcher shows `spawn UNKNOWN`. — [issue #691](https://github.com/vercel-labs/agent-desktop/issues/691)
- **#562** (closed 2026-12-03): EnumWindows fails inside the Codex sandbox (Medium integrity, Session 1) but works in PowerShell. Diagnostics landed in PR #786 after v1.4.0. — [issue #562](https://github.com/vercel-labs/agent-desktop/issues/562)
- **Typing**: [#459](https://github.com/vercel-labs/agent-desktop/issues/459) (closed; headless type refused SetValue-only Notepad edits); PR [#348](https://github.com/vercel-labs/agent-desktop/pull/348) added `type --interval-ms`; [#362](https://github.com/vercel-labs/agent-desktop/issues/362) and [#640](https://github.com/vercel-labs/agent-desktop/issues/640) fixed paced-burst reporting; [#804](https://github.com/vercel-labs/agent-desktop/pull/804) headless type into native edits (unreleased). The jev-desktop skill notes that per-character key presses can drop characters. — [jev-desktop SKILL.md](https://github.com/vercel-labs/agent-desktop/blob/v1.4.0/skills/jev-desktop/SKILL.md)
- **Other**: [#542](https://github.com/vercel-labs/agent-desktop/issues/542) missing VCRUNTIME (closed; static CRT in PR [#782](https://github.com/vercel-labs/agent-desktop/pull/782)); [#567](https://github.com/vercel-labs/agent-desktop/issues/567) AutoSetFocus activated background windows (closed); [#555](https://github.com/vercel-labs/agent-desktop/issues/555) UWP apps have no single `--app` identity (closed); [#817](https://github.com/vercel-labs/agent-desktop/issues/817) UWP launch takes the foreground (open); [#395](https://github.com/vercel-labs/agent-desktop/issues/395), [#400](https://github.com/vercel-labs/agent-desktop/issues/400) background Chromium typing (open).
- **Open PRs relevant here**: [#587](https://github.com/vercel-labs/agent-desktop/pull/587) read-only MCP server mode; [#746](https://github.com/vercel-labs/agent-desktop/pull/746) MCP compact mode + per-call headed opt-in; [#741](https://github.com/vercel-labs/agent-desktop/pull/741) incremental snapshot `--since`.

### Inferences

- #587 and #746 would remove the main risk of a global MCP entry (all-or-nothing `--headed`) and cut per-call tokens. Until they ship, the CLI is the safer way to run it.

## License, advisories, signing, telemetry

### Takeaway

Apache-2.0, no public advisories, Sigstore provenance on release assets, but no Authenticode signature. The binary itself makes no network calls; the network paths are the postinstall fallback and the optional jev-desktop skill.

### Cited Findings

- **License**: Apache-2.0 on GitHub and npm. — [LICENSE](https://github.com/vercel-labs/agent-desktop/blob/v1.4.0/LICENSE); [npm registry](https://registry.npmjs.org/agent-desktop)
- **Advisories**: 0 published security advisories (2026-12-06). — [security advisories](https://github.com/vercel-labs/agent-desktop/security/advisories)
- **Provenance**: `release.yml` uses `actions/attest-build-provenance`; release assets include CLI and FFI tarballs per target plus `checksums.txt`; npm shows attestations. The postinstall fallback message suggests `gh attestation verify`. — [release.yml](https://github.com/vercel-labs/agent-desktop/blob/v1.4.0/.github/workflows/release.yml); [postinstall.js](https://github.com/vercel-labs/agent-desktop/blob/v1.4.0/npm/scripts/postinstall.js)
- **No code signing**: "The binary is unsigned." — [windows.mdx](https://github.com/vercel-labs/agent-desktop/blob/v1.4.0/apps/docs/content/docs/platforms/windows.mdx)
- **No HTTP client in the binary**: `Cargo.lock` has none of reqwest, ureq, hyper, curl, sentry or opentelemetry. "Telemetry" in the Rust code means local status records. — [Cargo.lock](https://github.com/vercel-labs/agent-desktop/blob/v1.4.0/Cargo.lock)
- **jev-desktop sends UI data off the machine**: the optional skill uses the TypeSafe Jev API (`api.typesafe.ai`, `TYPESAFE_API_KEY`). Each turn posts element roles, names, values up to 60 chars, states and the window title. — [jev-desktop SKILL.md](https://github.com/vercel-labs/agent-desktop/blob/v1.4.0/skills/jev-desktop/SKILL.md)

### Inferences

- The unsigned exe is a practical risk on clean Windows 11 machines (Smart App Control) more than a security finding; provenance lets a careful user verify the build.
- jev-desktop must stay off: window values can include private text.

### Gaps

- Release assets were not downloaded, so no checksum or attestation was verified here.
