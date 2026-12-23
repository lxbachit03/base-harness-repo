# Teach (mattpocock/skills) — maturity, governance and supply chain

Read 2026-12-23 (UTC+7). Sources include [AI Hero](https://www.aihero.dev/skills-teach), [GitHub at 6634aff](https://github.com/mattpocock/skills/commit/6634aff3416b6cd9cc6ac825ab68349096ff35eb) and the GitHub and npm APIs. All counts use this read date.

## 1. Who maintains the skill and which version matters?

### Takeaway

Matt Pocock accounts for most repository activity. The latest release predates changes to Teach. Repository popularity gives no direct measure of Teach usage.

### Cited Findings

- **Repository.** GitHub lists creation on 2026-02-03, 355,283 stars and 30,078 forks. The default branch tip dates to 2026-12-19. [Metadata](https://api.github.com/repos/mattpocock/skills) · [Tip](https://github.com/mattpocock/skills/commit/6634aff3416b6cd9cc6ac825ab68349096ff35eb)
- **Governance.** The API lists 4 contributor accounts, including automation. It credits mattpocock with 565 contributions. Only collaborators can open pull requests under the contribution policy. [Contributors](https://api.github.com/repos/mattpocock/skills/contributors?per_page=100) · [Policy](https://github.com/mattpocock/skills/blob/6634aff3416b6cd9cc6ac825ab68349096ff35eb/CONTRIBUTING.md)
- **Skill history.** The current directory has 17 commits from 2026-05-27 through 2026-12-14. GitHub lists 10 repository releases. The latest, v1.3.2, dates to 2026-10-29. The December change requires opening cited URLs during that session. [Path history](https://api.github.com/repos/mattpocock/skills/commits?path=skills/productivity/teach&per_page=100) · [Releases](https://api.github.com/repos/mattpocock/skills/releases?per_page=100) · [Pending patch](https://github.com/mattpocock/skills/blob/6634aff3416b6cd9cc6ac825ab68349096ff35eb/.changeset/teach-cite-opened.md)

### Inferences

- Review the specific directory at the recorded commit. Recheck changes before adopting a later version.

### Gaps

- Contributor counts do not establish merge permissions, named successors or a support commitment.

## 2. What do checks and license terms cover?

### Takeaway

The upstream check validates skill metadata. Evidence for learning outcomes would require a separate evaluation. The repository includes an MIT license.

### Cited Findings

- **Checks.** GitHub reports success on 2026-12-19. The workflow on Ubuntu with Node 22 parses YAML and checks name and description. The Teach folder contains no behavioral test suite. [Run](https://github.com/mattpocock/skills/actions/runs/50467752372) · [Workflow](https://github.com/mattpocock/skills/blob/6634aff3416b6cd9cc6ac825ab68349096ff35eb/.github/workflows/check.yml) · [Checker](https://github.com/mattpocock/skills/blob/6634aff3416b6cd9cc6ac825ab68349096ff35eb/scripts/check-frontmatter.mjs) · [Teach files](https://github.com/mattpocock/skills/tree/6634aff3416b6cd9cc6ac825ab68349096ff35eb/skills/productivity/teach)
- **License.** The 2026 Matt Pocock MIT grant covers the software and associated documentation. Copies or substantial portions must retain the copyright and permission notices. The repository includes its own Teach guide. [License](https://github.com/mattpocock/skills/blob/6634aff3416b6cd9cc6ac825ab68349096ff35eb/LICENSE) · [Guide](https://github.com/mattpocock/skills/blob/6634aff3416b6cd9cc6ac825ab68349096ff35eb/docs/productivity/teach.md)
- **Public disclosures.** GitHub returned 0 public repository security advisories on 2026-12-23. [Advisories](https://api.github.com/repos/mattpocock/skills/security-advisories)

### Inferences

- Keep the root license with any copied skill files. Link to the AI Hero page for material outside the repository. Check third-party resource rights separately.

### Gaps

- I found no separate grant on the linked AI Hero page for site-only assets. The advisory feed cannot establish safety or dependency coverage.

## 3. What could installation or teaching expose?

### Takeaway

The Teach folder contains instructions and configuration. The suggested installer runs a separate package. The host agent controls browsing, file writes and opening generated HTML.

### Cited Findings

- **Installer.** AI Hero selects `skills@latest` and an unpinned repository. On 2026-12-23 npm latest was Vercel Labs' `skills` 1.12.2, requiring Node >=22.20.0. The CLI documents telemetry and audit requests, with `DISABLE_TELEMETRY=1` or `DO_NOT_TRACK=1` as opt-outs. [Guide](https://www.aihero.dev/skills-teach) · [npm latest](https://registry.npmjs.org/skills/latest) · [Package](https://registry.npmjs.org/skills/1.12.2) · [CLI documentation](https://github.com/vercel-labs/skills/blob/248fea646fa7fdc2ebee05b7c083550047bc884b/README.md#telemetry)
- **Files.** The folder has 4 Markdown files and 1 YAML file. Its Codex configuration disables implicit invocation. The separate private root package declares development dependencies. [Files](https://github.com/mattpocock/skills/tree/6634aff3416b6cd9cc6ac825ab68349096ff35eb/skills/productivity/teach) · [Codex](https://github.com/mattpocock/skills/blob/6634aff3416b6cd9cc6ac825ab68349096ff35eb/skills/productivity/teach/agents/openai.yaml) · [Manifest](https://github.com/mattpocock/skills/blob/6634aff3416b6cd9cc6ac825ab68349096ff35eb/package.json)
- **Data.** The instructions keep mission, preferences, records, lessons and reusable assets in the invoking directory. They request source visits and opening lessons when possible. They specify no dedicated upload endpoint or Windows opener. [Skill](https://github.com/mattpocock/skills/blob/6634aff3416b6cd9cc6ac825ab68349096ff35eb/skills/productivity/teach/SKILL.md)

### Inferences

- Borrow the teaching pattern without running a floating installer. For a future trial, use a dedicated learner directory and keep personal details out of search queries. Review shared scripts before opening lessons.

### Gaps

- Static review only. No installation, Windows run, telemetry capture, host retention check or independent learning trial occurred.
