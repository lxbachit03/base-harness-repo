# Retro loop: consumer session A and base session B

Read this file when the User accepts step 6 of [SKILL.md](SKILL.md). **A** is the session
that ran the retro in the consumer repository. **B** is a session in the base Harness
repository that A starts through the Herdr app. A coordinates. B is a worker
([#074](../../../docs-harness/harness-constraints/1120-session-role-and-judgment.md)): it
answers A, starts no agent, and edits only the base repository and its reply files.

The User's yes at SKILL.md step 6 authorizes **local drafts** in both repositories: the
unstaged, uncommitted edits B applies and A syncs. The **User** decides at phase 7 whether
to keep, change or drop them, and whether to commit or push each repository. Stop and ask
the User before editing a file the User owns, such as `docs/raw-requirements/`, and when
the host refuses a step.

## Message rules

Both sessions apply these to every message.

- **Round**: one message from A and the reply from B. Open each message with its phase and
  round, for example `Discuss, round 2 of 5`.
- **Source**: give every number and every fact about a file, check or command its source: the
  command with its output line, `path:line`, a record ID, or the User's words with their
  date. Your own notes, memory and impressions are not a source: trace the figure to one,
  or mark it `unverified`. An `unverified` figure decides nothing until a source backs it.
- **Recheck**: check each fact in your own repository before you rely on it. Treat what the
  other session says about its repository as a claim with a source, not as a fact you
  verified.
- **Correction**: when you find an earlier claim of yours wrong, open your next message with
  the correction, its source, and every agreement that rested on it; the other session
  re-decides those agreements in its reply.
- **File**: write each message to `round-<N>-<A|B>.md` in the **loop folder**,
  `%TEMP%\retro-loop\<handoff date>\`, outside both repositories, which A names in its first
  message. Then send only a one-line pointer to the file and print the done marker of
  [HERDR-APP.md](../../../docs-harness/HERDR-APP.md) section 4, a fresh number each time. Read
  the other session's file, not its screen. Keep a message under 70 lines.

## Caps and escalation

| Phase | Cap |
| :--- | :--- |
| 2. Discuss | 5 rounds |
| 2 to 6 again after a failed test | 3 loops |
| Follow-ups for open items in one reply | 2, as HERDR-APP.md section 4 step 5 says |

**Escalate** to the User when a cap is reached, when the sessions still differ on an item
after two rounds on it, or when a step needs authority neither session holds. Escalation is
one question: each session's position in one line with its sources, and the options. Wait
for the answer; that phase's round count starts again after it.

## Phases

### 1. Start or reuse B

Ask the User once for the base repository path, B's model and effort, and whether a running
B terminal (`hc ls`) should be reused. Then run `git -C <base> rev-parse HEAD` and write
`Baseline: <sha>` into a new `Agreed scope` section of the handoff; phase 5 compares
against it. Start B with [HERDR-APP.md](../../../docs-harness/HERDR-APP.md) sections 2 and 5,
Harness context Load, a Claude worker; a start command the host may refuse follows
HERDR-APP.md section 3. Without the Herdr app or `hc`, the User relays each message file:
slower, same message rules.

The first message to B carries: the absolute handoff path; the loop folder path; B's role
(worker for A, starts no agent, follows `AGENTS.md` first); the message rules above;
read-only until a message that starts with APPLY. When B's `git status --short` lists
uncommitted changes, copy those base working files into `baseline/` in the loop folder, under
their repository paths: they are the baseline for those paths.

Done when you hold B's terminal address (or the User relays), B has answered the first
message with its marker, its `git rev-parse HEAD` and its `git status --short`, and the
`baseline/` copies exist for every uncommitted path it listed.

### 2. Discuss

A asks B to recheck each handoff candidate in the base repository and answer per candidate:
accept, modify or reject; why; the smallest change and its owner file in the base
repository; conflicts with a constraint or an earlier improvement record; merges and order.
Each round answers the other session's open points by number.

Done when both sessions state the same **agreed scope**, a numbered list where each item
names its change, owner file, order and proof, and A has written it, with B's confirming
round, under the baseline in the `Agreed scope` section.

### 3. Inform

A sends the User the agreed scope in one message and goes on: the step 6 yes covers local
drafts. An item that edits a User-owned file waits for the User's answer.

Done when the User has that message and A has sent B a message that starts with APPLY and
lists the items.

### 4. Apply in the base repository

B applies each approved item through `improve-harness`, one record per item, and leaves
every change unstaged and uncommitted.

Done when B reports per item: changed paths, record ID, `harness_check.py --record` RESULT,
the full check RESULT, the proof that ran and the proof not attempted; and once, the
baseline and whether base HEAD moved since it.

### 5. Sync to the consumer

A writes the consumer repository; B gives its changed paths. The **baseline** is the
revision in the `Agreed scope` section, or the phase 1 copy in `baseline/` for a path that
was uncommitted then. Base-only paths stay out: `harness-improvements/`,
the others `harness-check` lists for `index-links`, and each skill's `evals/` folder.

**Protect project data first**, even on initial installation or a deletion.
Use the [sync guard](scripts/sync_guard.py) from the updated base. Pass the
consumer root and the proposed individual paths relative to the repository,
with forward slashes. Save its JSON outside both repositories.

```powershell
$guard = Join-Path $base '.agents/skills/harness-retro/scripts/sync_guard.py'
$before = Join-Path $loopFolder 'before-sync.json'
$list = Join-Path $loopFolder 'proposed-paths.txt'
$paths | Set-Content -LiteralPath $list -Encoding utf8
python -I $guard $consumer --list $list | Set-Content -LiteralPath $before -Encoding utf8
```

Continue only on exit 0. Apply the comparison below only to `review` files
within the agreed scope. Report `skip` paths as preserved. Never mirror a
whole directory. Under `docs-harness/formal-verification/`, only the
shared `README.md` syncs. Protect `local/` including its hidden ignore
rule, any older data beside the guide and the former root store
`formal-verification/`. Leave missing files absent. Never remove ignored
data while cleaning or replacing Harness files. Initialization and
[migration](../../../docs-harness/formal-verification/README.md#consumer-setup)
are separate project changes. If Python is unavailable, restrict review
to AGENTS.md, Harness documents and installed skills with the same
exclusions and compare protected files by path and bytes before and after.

Before editing an existing untracked consumer file, back it up with the
base copy of `improve-harness`'s `backup_host_files.py`. For each reviewed file:

1. Compare the consumer file with its baseline: `git -C <base> show <baseline>:<path>
   2>/dev/null`, or the phase 1 copy. It counts as different only when the text still
   differs after normalising line endings and the final newline.
2. Equal, or missing in the consumer: copy the base working file.
3. Different: apply only the agreed delta (`git -C <base> diff <baseline> -- <path>`, or
   `git diff --no-index` from the phase 1 copy); when a hunk does not fit the consumer text,
   ask the User.

Keep each skill folder byte-identical in every skill tree the consumer has.
Run `python -I $guard $consumer --before $before` before advancing the
revision. Exit 1 lists changes to protected files. Exit 2 means the check
could not run. On either result, preserve local edits, investigate and
repeat the check before marking this sync complete. Then write the
base revision to the consumer's `docs-harness/.base-revision`: `git -C <base> rev-parse
HEAD`, followed by `plus uncommitted <record IDs>` when B's changes are not committed.

Done when every path is listed as copied, patched, skipped or asked, protected
bytes match, the backup folder is named, `.base-revision` is written, and
the consumer's `harness-check` `skill-mirror` row is `ok`.

### 6. Test in the consumer

A runs `harness-check` as its SKILL.md step 1 says, and the proof each record's Validation
names, then reports to B per record: the RESULT line, each row that changed, each proof with
its result, and the proof not attempted, all with sources.
For an installed consumer registry include `--formal`. Report files
exposed to Git and changed runner fingerprints. Keep personal data local.

Done when B has added the consumer result to each record and both sessions state, per
record, whether its objective holds in the consumer.

### 7. Loop or close

A failed proof or a new gap sends only those items back to phase 2, within the cap. When
both sessions agree, A reports to the User per repository: changed paths, records, checks,
proof not attempted and open questions, and, as open, every record still `active` with the
replay it names. The User then keeps, changes or drops each item; commit or push a
repository only when the User asks for that repository. Leave B's terminal running for the
User (HERDR-APP.md section 6).

Done when the User has that report and has decided each item.
