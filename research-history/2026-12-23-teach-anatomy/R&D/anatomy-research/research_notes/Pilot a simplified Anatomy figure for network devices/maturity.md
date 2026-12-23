# Anatomy (wheresryan22/anatomy) — maturity, governance and supply chain

Read 2026-12-23 (UTC+7). Sources include [GitHub at 1482e84](https://github.com/wheresryan22/anatomy/commit/1482e8469b0a9e0d8cc18ea2740a01423d29ae80) and the GitHub and npm APIs. All counts use this read date.

## 1. How mature is upstream support?

### Takeaway

Anatomy attracted many stars during a short public history. The project supports only the latest main commit. The release tags omit features visible at the reviewed commit.

### Cited Findings

- **Activity.** GitHub lists creation on 2026-10-08, 32,587 stars and 2,796 forks. The latest default branch commit dates to 2026-10-18. [Metadata](https://api.github.com/repos/wheresryan22/anatomy) · [Tip](https://github.com/wheresryan22/anatomy/commit/1482e8469b0a9e0d8cc18ea2740a01423d29ae80)
- **Concentration.** The API lists 12 contributor accounts. It credits wheresryan22 with 91 contributions and rudycelekli with 41. The security policy names private GitHub reporting and a fallback contact with the owner. [Contributors](https://api.github.com/repos/wheresryan22/anatomy/contributors?per_page=100) · [Support policy](https://github.com/wheresryan22/anatomy/blob/1482e8469b0a9e0d8cc18ea2740a01423d29ae80/SECURITY.md)
- **Releases.** GitHub lists 2 releases. The latest is v1.1.0 from 2026-10-12. The changelog lists printing and Antigravity support as unreleased. [Releases](https://api.github.com/repos/wheresryan22/anatomy/releases?per_page=100) · [Changelog](https://github.com/wheresryan22/anatomy/blob/1482e8469b0a9e0d8cc18ea2740a01423d29ae80/CHANGELOG.md)
- **Public disclosures.** GitHub returned 0 public security advisories for this repository on 2026-12-23. [Advisories](https://api.github.com/repos/wheresryan22/anatomy/security-advisories)

### Inferences

- Record the exact commit for reproducibility. Assign someone to review upstream changes before refreshing a pin, because older revisions fall outside upstream support.

### Gaps

- The activity window cannot establish sustained maintenance or abandonment. Contributor counts reveal no merge permissions. Public disclosures cannot prove safety.

## 2. What does upstream verification demonstrate?

### Takeaway

The upstream workflow runs regression tests and rebuilds examples. It provides evidence for macOS. Windows behavior and the quality of newly generated diagrams remain open.

### Cited Findings

- **Coverage.** On 2026-12-23, the pinned tree contained 45 files matching `scripts/*.test.mjs` and 5 entries in `evals/evals.json`. The latter are prompts with expectations. [Scripts](https://github.com/wheresryan22/anatomy/tree/1482e8469b0a9e0d8cc18ea2740a01423d29ae80/scripts) · [Evaluations](https://github.com/wheresryan22/anatomy/blob/1482e8469b0a9e0d8cc18ea2740a01423d29ae80/evals/evals.json)
- **Upstream result.** GitHub reports CI success on 2026-10-18. The workflow uses macOS and Node 22, installs fixed versions of React, React DOM, TypeScript and esbuild with lifecycle scripts disabled, runs tests, rebuilds examples and checks for drift. It does not run the prompt evaluations. [Run](https://github.com/wheresryan22/anatomy/actions/runs/39162856310) · [Workflow](https://github.com/wheresryan22/anatomy/blob/1482e8469b0a9e0d8cc18ea2740a01423d29ae80/.github/workflows/ci.yml)

### Inferences

- Before trusting results on this host, evaluate one non-sensitive example on Windows and compare its geometry and labels with known references.

### Gaps

- I inspected the upstream result and files. I ran no target code, tests, builds or evaluations.

## 3. What would run on a local machine?

### Takeaway

The core drawing kit and installer have separate prerequisites. Browser checks execute local code. Keep any later trial isolated and use trusted inputs.

### Cited Findings

- **Requirements.** Upstream describes the standalone kit as using built-in Node modules on Node >=20.10. Browser checks use Chrome or Chromium. The capture script checks Windows Chrome and Edge paths and accepts `CHROME_PATH`. [Requirements](https://github.com/wheresryan22/anatomy/blob/1482e8469b0a9e0d8cc18ea2740a01423d29ae80/README.md#requirements) · [Capture](https://github.com/wheresryan22/anatomy/blob/1482e8469b0a9e0d8cc18ea2740a01423d29ae80/scripts/capture.mjs#L76-L148)
- **Installer.** The quick start uses an unpinned global `npx skills` installation. On 2026-12-23 npm latest was Vercel Labs' `skills` 1.12.2 requiring Node >=22.20.0. Its documentation lists telemetry and audit requests. Either `DISABLE_TELEMETRY=1` or `DO_NOT_TRACK=1` opts out. [Install](https://github.com/wheresryan22/anatomy/blob/1482e8469b0a9e0d8cc18ea2740a01423d29ae80/README.md#install) · [npm latest](https://registry.npmjs.org/skills/latest) · [Package](https://registry.npmjs.org/skills/1.12.2) · [CLI documentation](https://github.com/vercel-labs/skills/blob/248fea646fa7fdc2ebee05b7c083550047bc884b/README.md#telemetry)
- **Trust boundary.** Upstream warns that browser helpers permit local file access and that the driver executes supplied JavaScript in the page. Its guidance limits use to trusted pages. [Security policy](https://github.com/wheresryan22/anatomy/blob/1482e8469b0a9e0d8cc18ea2740a01423d29ae80/SECURITY.md)

### Inferences

- Avoid the global installer. If later authorized, pin the source and separate the scratch directory from private files. Review generated scripts and HTML before running them.

### Gaps

- Static review cannot establish browser isolation or actual network traffic on Windows.

## 4. Which rights and data accompany a shared figure?

### Takeaway

The project license and gallery submission terms serve different purposes. Gallery submission is optional. Even the submission preview can contact GitHub and inspect local session records.

### Cited Findings

- **License.** Ryan's 2026 MIT license covers software and associated documentation. Copies and substantial portions must retain the copyright and permission notices. Gallery contributors choose MIT by default or CC-BY-4.0 and must confirm ownership and consent. [License](https://github.com/wheresryan22/anatomy/blob/1482e8469b0a9e0d8cc18ea2740a01423d29ae80/LICENSE) · [Gallery guide](https://github.com/wheresryan22/anatomy/blob/1482e8469b0a9e0d8cc18ea2740a01423d29ae80/references/publish.md)
- **Preview.** With `--submit --dry-run`, the script requests GitHub identity and permissions before returning. Unless opted out or supplied with both usage figures, it can derive time and tokens from current Claude session logs. [Submission](https://github.com/wheresryan22/anatomy/blob/1482e8469b0a9e0d8cc18ea2740a01423d29ae80/scripts/publish.mjs#L274-L295) · [Session reader](https://github.com/wheresryan22/anatomy/blob/1482e8469b0a9e0d8cc18ea2740a01423d29ae80/scripts/session.mjs)
- **Submission.** After confirmation or an explicit yes flag, the plan can fork a repository, configure Git authentication, commit figure files, force-push a branch and open a pull request with the prompt. [Publisher](https://github.com/wheresryan22/anatomy/blob/1482e8469b0a9e0d8cc18ea2740a01423d29ae80/scripts/publish.mjs#L245-L314)

### Inferences

- Exclude gallery tooling and session access from a local trial. Preserve MIT notices with reused kit code, including substantial embedded copies. Review the prompt and source separately before authorizing any public submission.

### Gaps

- The tool license alone cannot resolve rights in third-party inputs, marks or gallery content. No authenticated GitHub action or session-log inspection occurred in this study.
