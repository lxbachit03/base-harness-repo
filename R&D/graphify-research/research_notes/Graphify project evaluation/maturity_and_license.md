# Graphify (Graphify-Labs/graphify) — Maturity, license and risk

Read 2026-12-31 ICT (UTC+7). The [shallow checkout](https://github.com/Graphify-Labs/graphify/commit/5e47ba759087462481ac1903a94134d394b83c48) declares [0.9.139](https://github.com/Graphify-Labs/graphify/blob/5e47ba759087462481ac1903a94134d394b83c48/pyproject.toml#L5-L13). All observations below use that read date. GitHub and PyPI were first checked on 2026-12-30 at 17:58 UTC. The release follow-up was on 2026-12-31 at 00:27–00:28 UTC. Release dates below use UTC unless the source supplies only a calendar date.

## 1. How active is the project, and who controls releases?

### Takeaway

Graphify has a large audience and a short release history. One GitHub account owns review routing and published every December release observed. The repository has multiple active contributors.

### Cited Findings

- The [GitHub API](https://api.github.com/repos/Graphify-Labs/graphify) reported creation on 2026-04-03, 167,045 stars and 16,134 forks at 17:58 UTC on 2026-12-30. The default branch was `v8`. The [repository page](https://github.com/Graphify-Labs/graphify) rounded the counts to 167k and 16.1k.
- The [contributors endpoint](https://api.github.com/repos/Graphify-Labs/graphify/contributors?per_page=10) credited `safishamsi` with 1,414 contributions, `ayushcodes10` with 240 and `Deepjyoti-Sarmah` with 149 at that snapshot. [CODEOWNERS](https://github.com/Graphify-Labs/graphify/blob/5e47ba759087462481ac1903a94134d394b83c48/.github/CODEOWNERS) and [TEAM_MEMBERS](https://github.com/Graphify-Labs/graphify/blob/5e47ba759087462481ac1903a94134d394b83c48/.github/TEAM_MEMBERS) name only `safishamsi`. The [pinned merge](https://github.com/Graphify-Labs/graphify/commit/5e47ba759087462481ac1903a94134d394b83c48) credits `TPAteeq`.
- The earliest visible [PyPI upload](https://pypi.org/pypi/graphifyy/json) was 0.1.1 on 2026-04-04. Counting each version by first upload gave 14 releases in December through the first snapshot. All 14 initial December [GitHub releases](https://api.github.com/repos/Graphify-Labs/graphify/releases?per_page=50) showed author `safishamsi`. [PyPI](https://pypi.org/project/graphifyy/0.9.138/) listed one maintainer, `captainturbo`.

### Inferences

- Inference. Release responsibility appears concentrated. Pin a reviewed version and keep a rollback copy. Treat star counts as evidence of interest only.

### Gaps

- Public records do not establish whether these accounts belong to the same person, who has backup publishing rights, or whether branch protections enforce owner review. The live counts will change.

## 2. Which artifact can the Harness reproduce?

### Takeaway

The reviewed commit and the later published wheel both declare 0.9.139. The wheel comes from a different commit. Record the commit or wheel hash with any trial result.

### Cited Findings

- The [changelog](https://github.com/Graphify-Labs/graphify/blob/5e47ba759087462481ac1903a94134d394b83c48/CHANGELOG.md#L5-L22) dates 0.9.139 to 2026-12-30 and describes history corrections and deterministic graph differences. At 17:58 UTC both [GitHub latest](https://api.github.com/repos/Graphify-Labs/graphify/releases/latest) and [PyPI](https://pypi.org/pypi/graphifyy/json) showed 0.9.138. The Git ref and PyPI version lookup for 0.9.139 each returned HTTP 404 then. The [tagged release](https://github.com/Graphify-Labs/graphify/releases/tag/v0.9.138) dates to 2026-12-29. Its [comparison with the research pin](https://api.github.com/repos/Graphify-Labs/graphify/compare/978cd21b80b090c1139b202c10f3373ff6ba7ffc...5e47ba759087462481ac1903a94134d394b83c48) includes changes to the CLI, history, analysis and plugin metadata.
- **Follow-up on 2026-12-31 at 00:27 UTC.** [GitHub released 0.9.139](https://github.com/Graphify-Labs/graphify/releases/tag/v0.9.139) on 2026-12-30 at 18:31:54 UTC under `safishamsi`. [PyPI uploaded the wheel](https://pypi.org/pypi/graphifyy/0.9.139/json) at 18:32:24 UTC. The [annotated tag](https://api.github.com/repos/Graphify-Labs/graphify/git/tags/3e9b7e6af5cf79834bac4eeef34e618fe1b79680) and [PyPI provenance display](https://pypi.org/project/graphifyy/0.9.139/#files) point to `ceb04c798b4043608bfa890b1eb2483cd0abc16f`. The [comparison API](https://api.github.com/repos/Graphify-Labs/graphify/compare/5e47ba759087462481ac1903a94134d394b83c48...ceb04c798b4043608bfa890b1eb2483cd0abc16f) shows 19 additional commits affecting extraction, IDs, cache and file handling. The [0.9.139 attestation](https://pypi.org/integrity/graphifyy/0.9.139/graphifyy-0.9.139-py3-none-any.whl/provenance) names the upstream publishing workflow and matches the registry wheel SHA-256, `2a541b79018847b98474f3b9fb4dbdb748a18e84f9f24f14449c9d6abcf09fcf`.
- Upstream identifies [`graphifyy` with two final y characters](https://github.com/Graphify-Labs/graphify/blob/5e47ba759087462481ac1903a94134d394b83c48/README.md#L220) as the official distribution. Its [entry points](https://github.com/Graphify-Labs/graphify/blob/5e47ba759087462481ac1903a94134d394b83c48/pyproject.toml#L152-L156) are `graphify` and `graphify-mcp`. The [manifest](https://github.com/Graphify-Labs/graphify/blob/5e47ba759087462481ac1903a94134d394b83c48/pyproject.toml#L5-L54) allows dependency ranges. Despite the [release process](https://github.com/Graphify-Labs/graphify/blob/5e47ba759087462481ac1903a94134d394b83c48/RELEASING.md), the [pinned lock](https://github.com/Graphify-Labs/graphify/blob/5e47ba759087462481ac1903a94134d394b83c48/uv.lock#L1015-L1019) labels the editable project 0.9.137.
- [PyPI file details](https://pypi.org/project/graphifyy/0.9.138/#files) report Trusted Publishing from commit `978cd21b80b090c1139b202c10f3373ff6ba7ffc`. The [wheel attestation](https://pypi.org/integrity/graphifyy/0.9.138/graphifyy-0.9.138-py3-none-any.whl/provenance) names Graphify-Labs/graphify and `publish.yml`. Its SHA-256 matches the [registry record](https://pypi.org/pypi/graphifyy/0.9.138/json), `33310a5bde55e0439ba207f879025b67c2c6353670a2e963d409441ba8d0423b`.

### Inferences

- Inference. Record the installed CLI version, origin, package hashes and resolved dependencies. Repeat extraction, history and graph-diff checks on the final deployment artifact before transferring results between these builds. Check the lock against the manifest on every upgrade.

### Gaps

- Metadata comparison does not verify a downloaded wheel or its signature independently. No package was installed for this note. Recheck both release channels before adoption.

## 3. What did automated checks demonstrate?

### Takeaway

The pinned commit passed a multi-version Ubuntu workflow. Evidence for native Windows behavior remains incomplete.

### Cited Findings

- Filtering tracked [test paths](https://github.com/Graphify-Labs/graphify/tree/5e47ba759087462481ac1903a94134d394b83c48/tests) from `git ls-files 'tests/*'` for basenames matching `test_*.py` yielded 797 Python files on 2026-12-31 ICT. This count measures files only.
- [CI run 52641243280](https://github.com/Graphify-Labs/graphify/actions/runs/52641243280) and [commit checks](https://api.github.com/repos/Graphify-Labs/graphify/commits/5e47ba759087462481ac1903a94134d394b83c48/check-runs) reported success for Python 3.11–3.14, generated skills, Pi guard and security scan. The [workflow](https://github.com/Graphify-Labs/graphify/blob/5e47ba759087462481ac1903a94134d394b83c48/.github/workflows/ci.yml) uses Ubuntu and frozen all-extras sync for pytest. The security job uses a separate frozen sync and allows Bandit and pip-audit to fail without failing the job. The [separate release commit checks](https://api.github.com/repos/Graphify-Labs/graphify/commits/ceb04c798b4043608bfa890b1eb2483cd0abc16f/check-runs) also showed success for Python 3.11–3.14 at the follow-up.

### Inferences

- Inference. Repeat the required installation, upgrade, uninstall and path checks on Windows. Audit the actual resolved environment, including enabled extras, before deploying it.

### Gaps

- No local suite or dependency audit ran for this note. The job status alone cannot establish a clean security audit or test coverage percentage.

## 4. What security and data boundaries matter?

### Takeaway

The repository published two high-severity advisories. Both the published wheel and the reviewed source are newer than the listed fixes. Untrusted inputs, external model calls and host changes still warrant controls.

### Cited Findings

- The [repository advisory feed](https://api.github.com/repos/Graphify-Labs/graphify/security-advisories) returned two entries at the snapshot. [GHSA-pcc4-rvhr-2pr8](https://github.com/Graphify-Labs/graphify/security/advisories/GHSA-pcc4-rvhr-2pr8), published 2026-09-27, covers local file disclosure during Fortran extraction before 0.9.70. [GHSA-g6c9-j4vm-mwq4](https://github.com/Graphify-Labs/graphify/security/advisories/GHSA-g6c9-j4vm-mwq4), published 2026-11-23, covers unintended outbound SMB authentication on Windows from 0.9.50 up to but excluding 0.9.115. The tree includes [Fortran](https://github.com/Graphify-Labs/graphify/blob/5e47ba759087462481ac1903a94134d394b83c48/tests/test_cpp_preprocess.py) and [UNC](https://github.com/Graphify-Labs/graphify/blob/5e47ba759087462481ac1903a94134d394b83c48/tests/test_unc_probe_guard.py) regression tests.
- The [global reviewed GitHub feed](https://api.github.com/advisories?ecosystem=pip&affects=graphifyy) returned only the Fortran item. The [0.9.138 registry record](https://pypi.org/pypi/graphifyy/0.9.138/json) and the [0.9.139 follow-up](https://pypi.org/pypi/graphifyy/0.9.139/json) listed no affected advisories. Separately, the [0.9.138 changelog](https://github.com/Graphify-Labs/graphify/blob/5e47ba759087462481ac1903a94134d394b83c48/CHANGELOG.md#L17-L22) documents a graph path-confinement fix on 2026-12-29.
- [Upstream security policy](https://github.com/Graphify-Labs/graphify/blob/5e47ba759087462481ac1903a94134d394b83c48/SECURITY.md) supports the latest 0.9.x only. It describes local structural extraction, explicit URL fetches and optional HTTP MCP. Semantic extraction can send [source content](https://github.com/Graphify-Labs/graphify/blob/5e47ba759087462481ac1903a94134d394b83c48/graphify/llm.py#L2312-L2330) to a [configured provider](https://github.com/Graphify-Labs/graphify/blob/5e47ba759087462481ac1903a94134d394b83c48/graphify/llm.py#L142-L188).
- Ordinary [CLI dispatch](https://github.com/Graphify-Labs/graphify/blob/5e47ba759087462481ac1903a94134d394b83c48/graphify/__main__.py#L839-L863) can refresh [older stamped user skills](https://github.com/Graphify-Labs/graphify/blob/5e47ba759087462481ac1903a94134d394b83c48/graphify/__main__.py#L266-L336) and [OpenCode plugins](https://github.com/Graphify-Labs/graphify/blob/5e47ba759087462481ac1903a94134d394b83c48/graphify/__main__.py#L409-L432) after upgrade. Both refresh paths honor `GRAPHIFY_NO_AUTO_REFRESH=1`.

### Inferences

- Inference. Watch the repository feed and changelog together. Review new fixes promptly. Process unfamiliar repositories and shared graphs in an isolated account with outbound traffic restricted. Approve destinations before semantic extraction and prefer local stdio for the MCP server. Use the refresh opt-out when host configuration must stay pinned, then review updates explicitly.

### Gaps

- Public disclosures cannot rule out unpublished issues or dependency risks. This note contains no independent runtime, network or adversarial testing.

## 5. What terms govern reuse?

### Takeaway

The current work uses Apache-2.0. The retained MIT file covers earlier contributions. It does not offer the entire current tree under MIT.

### Cited Findings

- The [changelog](https://github.com/Graphify-Labs/graphify/blob/5e47ba759087462481ac1903a94134d394b83c48/CHANGELOG.md#L1897-L1900) dates the transition to 0.9.25 on 2026-07-22. [NOTICE](https://github.com/Graphify-Labs/graphify/blob/5e47ba759087462481ac1903a94134d394b83c48/NOTICE) credits Safi Shamsi and contributors. [LICENSE-MIT](https://github.com/Graphify-Labs/graphify/blob/5e47ba759087462481ac1903a94134d394b83c48/LICENSE-MIT) requires preserving copyright and permission notices in copies or substantial portions.
- The [repository license](https://github.com/Graphify-Labs/graphify/blob/5e47ba759087462481ac1903a94134d394b83c48/LICENSE) and [Apache terms](https://www.apache.org/licenses/LICENSE-2.0) permit use, modification and redistribution subject to conditions. Sections 2–4 address copyright, a conditional patent grant and redistribution. Section 6 limits trademark rights. The [naming guidance](https://github.com/Graphify-Labs/graphify/blob/5e47ba759087462481ac1903a94134d394b83c48/README.md#L662) asks community projects to clarify affiliation.

### Inferences

- Inference. If redistributing upstream files or adapted skill text, carry the license texts and applicable attribution, preserve relevant notices and mark modified files prominently. Avoid implying endorsement.

### Gaps

- The notice does not map MIT-era material line by line. Check individual dependency licenses and any proposed redistribution separately.
