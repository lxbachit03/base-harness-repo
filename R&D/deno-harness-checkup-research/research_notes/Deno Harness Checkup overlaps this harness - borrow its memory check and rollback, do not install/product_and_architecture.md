# Deno Harness Checkup (DenoMCP `deno-harness-checkup`) — product and architecture

Read on 2026-12-31. The [publisher listing][listing] identified v3 dated 2026-11-29 in the original 2026-12-07 browser review. A fresh HTTP download of [SKILL.md][skill] matched both the study copy and the earlier SHA-256, `c4dc8ab61bfdeb092b066b984b1fc3ff9dacac22ec9baa947d7274994debdc25`. All line references and measurements below use this 2026-12-31 snapshot.

## 1. What does the user receive?

### Takeaway

The product is a Korean Markdown procedure for an agent. The agent inspects instructions, settings, skills, hooks and memory. It reports problems in the user's language and waits for the user to select repairs.

### Cited Findings

- The [listing][listing] showed one attachment in the 2026-12-07 review. The [file][skill] contains prose, tables and command examples. It supplies no executable checker, restore program or startup hook.
- On 2026-12-31, the [file][skill] measured 26,132 bytes and 12,234 decoded UTF-8 characters. Python `str.splitlines()` returned 152 lines. Splitting on each newline also counts an empty field after the final newline.
- The [frontmatter, lines 1–4][skill] contains only a name and description. The description value measured 225 characters on 2026-12-31, excluding the YAML key and space. It covers review requests, rollback requests and recovery from `RESTORE.md`. The original 2026-12-07 review reported 267 characters. The same file hash rules out a change to the source bytes.
- A one-off review can use the supplied file directly. Installation is optional. The guide asks for project or user scope. An existing copy requires a diff, a user choice and a backup before replacement. A DenoMCP starter-kit repository also gets an entry in `skills/deno-kit.json`. [Lines 33–37][skill].

### Inferences

- The agent and its tools perform the checks. Whether an installed copy loads automatically, and how much context it uses, depends on the host. Measure discovery and invocation separately.

### Gaps

- The file has no version field or immutable release URL. Compare the byte hash before reusing line numbers. It specifies no dependency installation or required network service for a local review.

## 2. Which hosts and inputs does discovery cover?

### Takeaway

The guide gives examples for Claude Code and Codex. It asks the agent to verify actual loading in the current app and working directory. Anything the agent cannot verify stays unconfirmed.

### Cited Findings

- The publisher dates its examples to November 2026. For Claude Code it names `CLAUDE.md`, rules, imports, memory, settings, hooks, skills and agents. It suggests `/context`, `/memory`, `/status` and `/reload-skills`. The claim that Claude Code falls back to `AGENTS.md` is the publisher's. [Lines 46–52][skill].
- For Codex the guide describes user and project instructions, a default 32 KiB limit for combined project instructions, TOML settings, hooks and `.agents/skills`. It suggests `/skills` and `/hooks`. These are also publisher examples. [Line 53][skill].
- The remaining row mentions Gemini, Cursor and Copilot files. It gives no OpenCode or Antigravity procedure. [Line 54][skill].
- Discovery records displayed and resolved paths, link type, size, load timing, references and scope. It separates conversation text from application settings. The agent traces one representative task from start through delivery. [Lines 56–59][skill].

### Inferences

- A file on disk may go undiscovered. Checking a fresh session for its description and tracing an invocation would establish whether a specific host uses it. The guide itself installs no mechanism that intercepts mandatory session reads.

### Gaps

- The host examples provide no compatibility test results. Verify each installed version's actual instruction sources, supported commands and startup behavior before using these examples to diagnose missing instructions.

## 3. How does the audit reach a recommendation?

### Takeaway

The audit asks whether a representative task reaches the right documents and checks before an action. It can finish without findings. A long document used only when needed is acceptable under the author's criteria.

### Cited Findings

The 12 checks in the [2026-12-31 source, lines 61–85][skill] cover three groups.

| Group | What the agent examines |
| --- | --- |
| [A1–A4, lines 66–71][skill] | Unnecessary startup text, blanket rereading, missing routes from tasks to documents, duplicate or conflicting rules. |
| [B1–B4, lines 73–78][skill] | Vague reminders, incident histories embedded in rules, checks disproportionate to the task, lack of independent review before costly or irreversible actions. The user decides what an external reviewer may see. |
| [C1–C4, lines 80–85][skill] | Corrections without a clear scope, project knowledge held only in personal memory or conflicting with project records, recovery after context compaction, and ownership across agents. |

- C2 proposes keeping project rules in project documents and leaving pointers in private memory. C3 proposes reopening the task record and the sources needed for the next action. [Lines 83–84][skill].
- Each finding needs a path, line and excerpt. The table also gives a number, check, reason, proposed change and size. The agent masks sensitive text, recommends at most three items and asks which numbers to fix. No file changes during this audit. [Lines 20–31, 63–64 and 87–96][skill].

### Inferences

- A useful C2 check would compare an authorized memory entry with the corresponding project rule. A private preference alone does not establish a missing project rule. Keep personal information out of any proposed shared text.

### Gaps

- The author labels the model-behavior premise a conjecture and the single-owner proposal an unmeasured observation. A representative trace alone cannot establish that changing ownership improves outcomes. Compare missed rules on equivalent tasks before changing policy. [Lines 13–18 and 85][skill].

## 4. What changes during repair and rollback?

### Takeaway

The user selects repairs. The procedure requires verified copies before edits and another backup before recovery. It gives detailed steps for restoring original bytes, but leaves repeated edits and undoing a rollback partly ambiguous.

### Cited Findings

- **Scope.** The user must separately approve global or shared changes and choose the link or its target. The agent skips items when it cannot preserve links or permissions. The guide forbids deletion and Git reset, checkout, stash and clean. A commit requires a user request. [Lines 26–31, 103 and 111][skill].
- **Before editing.** The agent creates a fresh `~/.harness-backup/<YYYY-MM-DD_HHMMSS>_<project>/` outside the repository. It writes a wildcard `.gitignore`, numbered byte copies in `files/`, a UTF-8 `MANIFEST.json` and self-contained `RESTORE.md`. The manifest records the operation, zoned time, project, displayed and real paths, file type or prior absence, link target, size, permissions, copy name and hashes. Any SHA-256 mismatch between an original and its copy stops the edits. [Lines 98–107][skill].
- **During editing.** The agent shows the change, preserves encoding, BOM and line endings, rereads files, and checks JSON or TOML syntax. It retraces the task after moving or cutting text. It reverses a change that loses essential context or the final check. It records post-edit hashes and a `PATCHLOG.md` entry. Write failures trigger restoration of files already changed. New targets require another backup first. [Lines 109–118][skill].
- **At handoff.** The user gets the actual backup time, path, activation guidance and recovery options. The agent can use `RESTORE.md` without an installed skill. [Lines 120–127][skill].
- **During rollback.** The user chooses a time. For each file the agent selects the earliest pre-edit copy from that point onward. It verifies backup bytes and compares the current file with that round's post-edit hash. Differences require a user decision before writing. The agent snapshots the present state, restores to real paths and checks hashes. It uses the new snapshot if restoration fails. [Lines 129–137][skill].
- **Created files.** An unchanged new file may move into the pre-rollback folder with consent. A file left behind means a partial restore. The final message lists restored files, verification results and remaining changes. [Lines 138–139][skill].

### Inferences

- A file edited in successive approved rounds can differ from the first round's post-edit hash. Show the intervening history before treating the difference as a manual edit. Rehearse this case with a disposable file.
- Redacting reports leaves the original bytes in backups intact. A settings file containing credentials would create another sensitive copy. Verify access restrictions and agree on retention before including such files. [Lines 30 and 102–107][skill].

### Gaps

- The guide lists pre-rollback snapshots as selectable, yet its reconstruction rule gathers only pre-edit rounds. It gives no explicit algorithm for restoring a pre-rollback snapshot directly. Verify a repair, rollback and undo of that rollback against known bytes before relying on this promise. [Lines 22–24 and 133–137][skill].
- No runtime behavior was tested for this source note. A recovery trial should also check interrupted writes, changed link targets and permission preservation. A matching content hash alone cannot verify those properties.

[skill]: https://denomcp.com/api/v1/knowhow/deno-harness-checkup/files/SKILL.md
[listing]: https://denomcp.com/skills/all#deno-harness-checkup
