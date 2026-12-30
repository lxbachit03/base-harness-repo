# Deno Harness Checkup (DenoMCP `deno-harness-checkup`) — maturity, license and risk

Checked on 2026-12-31 against the [publisher's v3 record][record], [SKILL.md][file] and [Korean terms][terms]. All observations and searches below use that date.

## 1. What has changed since release?

### Takeaway

DenoMCP published the initial release and two revisions in November. The December update timestamp belongs to the catalog entry. The attachment still matches the file examined on 2026-12-07.

### Cited Findings

- The [publisher's changelog][record] dates v1 and v2 to 2026-11-26. The second release added a video link. Version 3, dated 2026-11-29, puts corrections in a shared rule document for each method. This affects checks C1 and C3.
- The [record][record] shows `updated_at` on 2026-12-30 UTC. Its only attachment has a separate `updated_at` on 2026-11-29 UTC. A fresh [download][file] on 2026-12-31 measured 26,132 bytes. SHA-256 matched the publisher's value and the [earlier measurement](product_and_architecture.md), `c4dc8ab61bfdeb092b066b984b1fc3ff9dacac22ec9baa947d7274994debdc25`.
- [GitHub's repository search][search] returned zero matches for the slug. None of the [11 public Deno2026 repository names or descriptions][repos] identified this skill. The [publisher record][record] links no public source repository, issue tracker or test suite. The single attachment contains instructions and examples.

### Inferences

- The short changelog gives little evidence about maintenance cadence. Recheck the file hash and review the text diff before accepting updates from the unversioned URL.

### Gaps

- No public repository was identified to clone or inspect for commits, contributors, automated checks or review history. The search cannot rule out a differently named or private project. The [catalog page][listing] is an app shell. Browser access was unavailable for this rerun, so the dates above come directly from its public [JSON record][record].

## 2. Who publishes the skill and what are the reuse terms?

### Takeaway

DenoMCP allows reuse, modification and redistribution of its guidelines with source credit. Cite the publisher's terms when adapting the text. The skill has no separate license declaration.

### Cited Findings

- Section 7 of the [Korean terms][terms], effective 2026-12-29, covers working methods, guidelines, prompt-writing methods and workflows. It gives `Deno MCP (denomcp.com)` as an example credit and compares the condition to CC BY 4.0. The [English translation][translation] says the Korean text prevails.
- The [terms and business information][terms] identify DenoMCP as the operator in the Republic of Korea and name a representative. The [skill's frontmatter][file] contains only a name and description. The [record][record] lists no separate license file.

### Inferences

- For any adapted text, credit Deno MCP, link the source and terms, and describe the changes. The comparison in section 7 alone does not establish a formal per-file CC BY 4.0 designation.
- The public release depends on DenoMCP's distribution channel. Keep the reviewed date and digest with any future adaptation so it can be audited if the listing changes.

### Gaps

- The public record does not identify who can approve or publish revisions, how many maintainers share that authority or how they review changes. Business registration alone cannot answer those questions.

## 3. What can the skill expose or change?

### Takeaway

The file ships no executable installer. An agent following it can still edit configuration and copy sensitive files into a backup. The safeguards depend on how the host agent applies the instructions.

### Cited Findings

- [SKILL.md][file] requires a read-only review before the user selects changes. It calls for separate approval for global or shared paths. It directs the agent to redact secrets in reports and logs.
- [Backup and restore instructions][file] require byte copies under `~/.harness-backup/`, a manifest, hashes, a restore guide and a change log. They call for user-only storage, checks for intervening edits and another snapshot before restoration.
- The [local procedure][file] specifies no automatic upload. Check B4 proposes a second review before costly actions and requires prior agreement on what an outside model may see.
- On 2026-12-31, exact-slug searches returned zero matches in the [GitHub Advisory Database][ghsa] and [NIST National Vulnerability Database][nvd].

### Inferences

- Redacting a report does not remove secrets from byte copies. Before copying a sensitive file, verify the backup directory's actual access permissions and agree on retention. Keep optional external review limited to approved, redacted material.
- Hash checks help detect mismatches. They cannot establish the provenance of a replacement file and manifest supplied together. Review the source and destination paths before following a restore guide.

### Gaps

- Advisory searches can miss issues under another name and do not evaluate agent behavior. Validate access controls, refusal to overwrite later edits and recovery in a disposable trial before relying on them.

[record]: https://denomcp.com/api/v1/knowhow/deno-harness-checkup
[file]: https://denomcp.com/api/v1/knowhow/deno-harness-checkup/files/SKILL.md
[listing]: https://denomcp.com/skills/all#deno-harness-checkup
[terms]: https://denomcp.com/terms
[translation]: https://denomcp.com/terms-en
[search]: https://api.github.com/search/repositories?q=deno-harness-checkup
[repos]: https://api.github.com/users/Deno2026/repos?per_page=100
[ghsa]: https://github.com/advisories?query=%22deno-harness-checkup%22
[nvd]: https://services.nvd.nist.gov/rest/json/cves/2.0?keywordSearch=deno-harness-checkup
