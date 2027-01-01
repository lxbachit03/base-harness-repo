# MarkItDown (microsoft/markitdown) — Release, governance and risk review

Read on 2026-12-31 UTC. All counts and comparisons use that date. Sources include [v0.1.10][tag], [the pinned source][tree], [GitHub][repo] and [PyPI][pypi].

## 1. Who maintains the release and what terms apply?

### Takeaway

Microsoft hosts an active project. The core package still carries a Beta classification. The optional OCR plugin adds a separate licensing decision.

### Cited Findings

- Microsoft created the [repository][repo] on 2024-11-13. GitHub attributed 148 contributions to `afourney` and 70 to `gagb` in the [contributors feed](https://api.github.com/repos/microsoft/markitdown/contributors?per_page=5).
- `afourney` published [v0.1.8 on 2026-09-21, v0.1.9 on 2026-10-21 and v0.1.10 on 2026-12-03](https://api.github.com/repos/microsoft/markitdown/releases?per_page=5). The latest [main change on 2026-12-14](https://github.com/microsoft/markitdown/commit/3ad018d01cdd2227f8e0942c18b199df547503b5) updated DOCX XML handling and tests. The native PDF implementation stayed unchanged.
- [PyPI][pypi] names Adam Fourney as author and lists four maintainers, `afourney`, `microsoft`, `willepperson` and `yslin_microsoft`. Microsoft directs security reports to [MSRC][security]. The [support page][support] still contains unfilled instructions.
- The [MIT license][license] permits modification and redistribution. Copies or substantial portions must retain the copyright and permission notices. It disclaims warranty. The [OCR manifest][ocr] requires `PyMuPDF>=1.24.0,<2`. [PyMuPDF 1.28.2](https://pypi.org/pypi/pymupdf/1.28.2/json), a version in that range, carries AGPL v3 or Artifex commercial terms. The [core PDF extra][core] does not declare PyMuPDF.

### Inferences

- **Proposal.** Assign a local owner for upgrades. Preserve notices if copying upstream code. Review the intended OCR deployment against PyMuPDF's terms before redistribution or offering a hosted service.

### Gaps

- The public roles do not establish release approval rights or a support commitment. This review did not determine which license option a future deployment would need.

## 2. Do the published packages match the reviewed tag?

### Takeaway

The core, MCP and OCR wheel package files matched the tag byte for byte. The older sample plugin wheel differs. The OCR documentation and install metadata also disagree.

### Cited Findings

- [PyPI][pypi] reports no Trusted Publishing or provenance attestations for the core release. Its wheel was uploaded on 2026-12-03 at 00:02 UTC, before the [tagged MCP change](https://github.com/microsoft/markitdown/commit/06dd724d5ea980f03a25de87a02f5d25c68addd3) at 04:56 UTC.
- **Independent check on 2026-12-31.** For each wheel below, I verified its SHA-256 against PyPI in memory. I compared paths and bytes under the import package with `git ls-tree` and `git show` at [the pinned commit][tree]. All four wheel hashes matched the registry.

| PyPI package and version | Upload date UTC | Files identical to tag | Difference |
| --- | --- | --- | --- |
| [markitdown 0.1.10](https://pypi.org/pypi/markitdown/0.1.10/json) | 2026-12-03 | 45 of 45 | None |
| [markitdown-mcp 0.0.1a9](https://pypi.org/pypi/markitdown-mcp/0.0.1a9/json) | 2026-12-03 | 4 of 4 | None |
| [markitdown-ocr 0.1.3](https://pypi.org/pypi/markitdown-ocr/0.1.3/json) | 2026-12-03 | 9 of 9 | None |
| [markitdown-sample-plugin 0.1.0a1](https://pypi.org/pypi/markitdown-sample-plugin/0.1.0a1/json) | 2025-03-06 | 3 of 4 | A blank line and a docstring in `_plugin.py` |

- The [published sample plugin](https://pypi.org/pypi/markitdown-sample-plugin/0.1.0a1/json) permits `markitdown>=0.1.0a1`. Its [tagged manifest][sample] requires `>=0.1.10,<2.0`. The [OCR README][ocrreadme] says `>=0.1.10,<0.2.0`. Both its [manifest][ocr] and [PyPI metadata](https://pypi.org/pypi/markitdown-ocr/0.1.3/json) allow `>=0.1.10,<2.0`.

### Inferences

- **Proposal.** Pin the core and each selected companion package separately. Record the source of the sample plugin, locked dependencies and artifact hashes. Repeat the comparison and compatibility checks before changing versions.

### Gaps

- The comparison excluded wheel metadata directories, build steps and dependencies. A matching digest establishes consistency with the registry record. It cannot identify the uploader.

## 3. What did automated tests establish?

### Takeaway

GitHub recorded passing Windows and Ubuntu jobs on the release pull request. They give useful evidence for conversion and transport behavior. They leave the completeness of an extracted functional requirements document (FRD) open.

### Cited Findings

- On 2026-12-03, [all 21 jobs](https://api.github.com/repos/microsoft/markitdown/actions/runs/47038015822/jobs?per_page=100) succeeded for [PR 2958](https://github.com/microsoft/markitdown/pull/2958), which merged as the pinned commit. The [workflow][ci] tests core, MCP and OCR on Ubuntu with Python 3.10–3.14 and on Windows including ARM64 with Python 3.12. It has no separate sample plugin job.
- [PDF tests][pdf] check table placement, complete fixture output, resource limits and fallback behavior. [OCR service tests][ocrtests] use a simulated client for image validation and request checks.

### Inferences

- **Proposal.** Compare the extracted requirements with the original pages after each upgrade. Check IDs, exceptions, negations, row and column associations, and image-only content. Require a reviewer to resolve missing or ambiguous passages before relying on them.

### Gaps

- The CI evidence describes a pull request. This review did not rerun the suite, evaluate live OCR accuracy or measure FRD fidelity.

## 4. Which risks remain for local FRD conversion?

### Takeaway

The public feeds checked returned no advisories for the four MarkItDown packages. The process can still read sensitive data, contact services and exhaust resources. A restricted local converter offers a smaller access scope than an unrestricted URI service.

### Cited Findings

- On 2026-12-31 the [repository feed](https://api.github.com/repos/microsoft/markitdown/security-advisories) and GitHub's reviewed package searches for [core](https://api.github.com/advisories?ecosystem=pip&affects=markitdown), [MCP](https://api.github.com/advisories?ecosystem=pip&affects=markitdown-mcp), [OCR](https://api.github.com/advisories?ecosystem=pip&affects=markitdown-ocr) and [sample plugin](https://api.github.com/advisories?ecosystem=pip&affects=markitdown-sample-plugin) returned empty lists. The linked PyPI package records above also returned empty vulnerability lists.
- [Core PDF][core] and [OCR][ocr] require `pdfminer.six>=20251230` and `pdfplumber>=0.11.9`. The former floor excludes the versions affected by [CVE-2025-64512](https://github.com/advisories/GHSA-wf5f-4jwr-ppcp) and [CVE-2025-70559](https://github.com/advisories/GHSA-f83h-ghpp-7wcc).
- The [PDF defaults][limits] limit input to 128 MiB and output to 10 million characters. They do not bound decompression, CPU time or overall memory. [Microsoft's guidance][guidance] describes process privileges and hosted services. The [OCR service][service] sends encoded images to the configured vision client. Ordinary client failures can return an empty text field with an error.
- The [MCP server][mcp] has no authentication. Its HTTP and SSE transports default to localhost, where other local processes can reach the server. The server can read files and network resources available to its account.

### Inferences

- **Proposal.** For local extraction, use a reviewed file or stream, limited filesystem access, blocked outbound network traffic and process time and memory budgets. Keep the source document. Review empty output and reported errors. Treat extracted instructions as document content.
- **Proposal.** For MCP, use a dedicated restricted process with stdio. For hosted OCR or Azure, confirm document handling approval and the destination before sending any content. Recheck the full resolved dependency set before reuse.

### Gaps

- The feed checks covered named packages and selected PDF dependencies. They cannot rule out undisclosed issues. This review did not audit every transitive dependency or observe runtime traffic.

[tag]: https://github.com/microsoft/markitdown/releases/tag/v0.1.10
[tree]: https://github.com/microsoft/markitdown/tree/06dd724d5ea980f03a25de87a02f5d25c68addd3/packages
[repo]: https://api.github.com/repos/microsoft/markitdown
[pypi]: https://pypi.org/project/markitdown/0.1.10/
[security]: https://github.com/microsoft/markitdown/blob/06dd724d5ea980f03a25de87a02f5d25c68addd3/SECURITY.md
[support]: https://github.com/microsoft/markitdown/blob/06dd724d5ea980f03a25de87a02f5d25c68addd3/SUPPORT.md
[license]: https://github.com/microsoft/markitdown/blob/06dd724d5ea980f03a25de87a02f5d25c68addd3/LICENSE
[core]: https://github.com/microsoft/markitdown/blob/06dd724d5ea980f03a25de87a02f5d25c68addd3/packages/markitdown/pyproject.toml
[ocr]: https://github.com/microsoft/markitdown/blob/06dd724d5ea980f03a25de87a02f5d25c68addd3/packages/markitdown-ocr/pyproject.toml
[ocrreadme]: https://github.com/microsoft/markitdown/blob/06dd724d5ea980f03a25de87a02f5d25c68addd3/packages/markitdown-ocr/README.md
[sample]: https://github.com/microsoft/markitdown/blob/06dd724d5ea980f03a25de87a02f5d25c68addd3/packages/markitdown-sample-plugin/pyproject.toml
[ci]: https://github.com/microsoft/markitdown/blob/06dd724d5ea980f03a25de87a02f5d25c68addd3/.github/workflows/tests.yml
[pdf]: https://github.com/microsoft/markitdown/blob/06dd724d5ea980f03a25de87a02f5d25c68addd3/packages/markitdown/tests/test_pdf.py
[ocrtests]: https://github.com/microsoft/markitdown/blob/06dd724d5ea980f03a25de87a02f5d25c68addd3/packages/markitdown-ocr/tests/test_ocr_service.py
[limits]: https://github.com/microsoft/markitdown/blob/06dd724d5ea980f03a25de87a02f5d25c68addd3/packages/markitdown/src/markitdown/_pdf_limits.py
[guidance]: https://github.com/microsoft/markitdown/blob/06dd724d5ea980f03a25de87a02f5d25c68addd3/README.md#security-considerations
[service]: https://github.com/microsoft/markitdown/blob/06dd724d5ea980f03a25de87a02f5d25c68addd3/packages/markitdown-ocr/src/markitdown_ocr/_ocr_service.py
[mcp]: https://github.com/microsoft/markitdown/blob/06dd724d5ea980f03a25de87a02f5d25c68addd3/packages/markitdown-mcp/README.md#security-considerations
