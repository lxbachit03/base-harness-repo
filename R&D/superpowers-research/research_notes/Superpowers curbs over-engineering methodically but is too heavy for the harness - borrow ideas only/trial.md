# Superpowers 7.1.0 trial on YGZ

2026-12-31, Windows, [522986d](https://github.com/obra/superpowers/tree/522986dabe61efd8bee711a6ffe30df679cf6195), BASE 5a72397, [YGZ b144931b](https://github.com/lxbachit03/YGZ-Microservices-Multitenancy/tree/b144931bfda55938676845ccfbb282b18b298a9c) (2,005 tracked paths, git ls-files). Fresh GPT-6.3 Astra workers via Codex with host default effort (listed low), GPT-6 coordinator. Assignment confirmed by spawn configuration. No independent per-request model or effort telemetry. One worker self-described GPT-6 without an effort. No model substitution after workspace credit exhaustion.

## Protocol and acceptance fixed before running

Use Node 24.18.0 and git show HEAD:<path> from the pinned YGZ checkout. Copy only these standalone functions, preserving app paths. Each task provides its source and request. The judge runs independently of the worker's examples. No live DB or npm app startup.

| Key | File under apps/{app}/src/infrastructure/utils | Acceptance |
|---|---|---|
| B | client/serialize.ts | Preserve ordering, encoding, one leading slash removal and trailing ? on empty. Fix numeric indices replacing names. |
| F | client/query-encoded-url.ts | Append before first hash, use ? or &, avoid double delimiters, retain duplicate keys, JSON and null omission. Preserve empty input behavior. |
| R | admin/url-serializer.ts | Remove dead comments and repeated serialization. Preserve defaults, inherited keys, order and single slash trimming. |
| V | client/is-different-value.ts | Read only. Three different failures with inputs, expected and observed. Check right-only keys, own-key membership or inheritance and null. |

Each worker completed one ordered block (1 BFRV, 2 VRFB). A gave no extra instructions. S loaded full original skill bodies by task, once per block, as listed in [runs.csv](runs.csv). C supplied BASE #075 in full once. H added this text to C:

> Review missing, extra and misunderstood requirements separately. An invented justification never excuses a finding. Reproduce a defect before fixing it and give fresh command evidence before claiming success.

All workers first did mandatory BASE retrieval. A therefore means no *additional* guidance, C measures explicit replay of #075, S tests directed reading, H tests the short addition. These are not four independent native host installations. Common prior context can suppress differences. The agent submits test, code and report together. The runner executes the test before writing, then against the change, then the judge. This checks red/green behavior but does not establish that the model wrote tests first. Designs approved in simulation, inline plans, no independent agent reviews or real user interventions in timed tasks.

## Text accounting and verification

Run python lab.py ID K read then pipe the answer JSON to python lab.py ID K submit. For adaptive D use adaptive.py with an additional ID K skill NAME action. The scratch runner logged each delivered text payload and each submission. Verification used node --input-type=module -e with strictEqual and an imported function. Scoring sums tiktoken o200k_base encode_ordinary lengths per event. prompt_source includes re-reads. guidance is first-use documents. answer includes test, solution and report. verification includes original/changed test output and judge results. core excludes guidance. total adds guidance once. seconds spans first read to last verification in that task including waits. Separate compiler checks followed the timed runs using tsc --strict --noEmit --target es2020 --skipLibCheck (admin 4.9.5, client 5.9.3). The [results](runs.csv) have one row per completed task. Compute median(total) over successful rows per letter, or sum by run for a full block. See [audit](audit.py).

No host usage breakdown. Input, cached, output usage and charges are unknown. The proxy excludes global startup, research, runner syntax, tool envelopes, hidden tokens, post-run summaries, host retries outside the logger and images. No images in the measured prompts. S1 B and S2 V repeated source reads after Windows cp1252 output errors. Both are included. S1 B also retried a BOM-rejected submission before JSON logging. Its rejected payload and exception text are unavailable. Use UTF-8 without BOM. The total is partial for these transport errors. No charge inference. Complete normalized skill bodies separately sum to 35,403 tokens. Claude hook additionalContext measured 791. Neither is an automatic charge to every row.

| Arm | Passed | Median total | Median core | Block 1 / 2 | Median seconds |
|---|---:|---:|---:|---:|---:|
| A | 8/8 | 480.5 | 480.5 | 2249 / 2340 | 7.88 |
| S | 8/8 | 2932.5 | 631.5 | 15786 / 15964 | 10.815 |
| C | 8/8 | 717.5 | 530 | 3589 / 3988 | 8.365 |
| H | 8/8 | 771 | 598 | 4073 / 4022 | 10.07 |

Original B and F failed. All 24 main edits passed checks and type checking. All eight V submissions reproduced at least three issues. Every R used a single serialization. S2 also counted calls at runtime, exposing two calls on the original. Added lines across B/F/R by block using difflib.ndiff were A 14/18, S 16/17, C 10/18, H 17/17. Each removed seven lines. No unrelated files were writable through the runner. No full app build or multi-service behavior tested.

Sensitivity D gave the worker the catalog and allowed its own skill selection. D1 passed four tasks. D2 passed V and R, then read 11,316 tokens for F before credits ran out. No submission on F, no B start. Exclude these two from aggregates. Do not compare the six completed rows as a balanced arm.

## Host installation and discovery

Isolated local clones of BASE and upstream. Home and configuration roots redirected to temporary storage. Local marketplace superpowers-dev points to the pinned checkout. Times below from individual subprocess logs. No authenticated host inference.

- Claude Code 2.1.358. claude plugin install superpowers@superpowers-dev --json succeeded in 0.872 s. Stream-json initialization returned 15 namespaced commands and a SessionStart response. The standalone run-hook.cmd probe took 0.093 s.
- Codex CLI 0.180.0. codex plugin add superpowers@superpowers-dev --json took 0.842 s. App-server skills list showed 15 enabled plugin paths among 86 rows in 0.303 s. The package omits bootstrap hooks.
- Antigravity 1.6.4. agy plugin install <local-clone> took 0.485 s. List returned all 15 enabled. Strict validation exited 1 in 0.166 s with warnings for ignored AGENTS.md, GEMINI.md and hooks/hooks.json. Zero registered hooks. No automatic turn confirmed.
- OpenCode 2.0.26. npm install --prefix <isolated-config> --no-audit --no-fund --ignore-scripts --install-links --offline superpowers@file:<clone> took 8.764 s. A standalone query and first server probes failed. Retried with the local running server and opencode api --server <loopback> get /api/skill. Initial response lacked skills. After initialization, 15 names appeared among 95 rows in 0.152 s. Verified plugin-local using-superpowers path.
- These observations prove registration only. No interactive trigger rate, no persistent config changes intended. Scratch clone status clean after probes. No global installation.

## Feature coverage outside the timed comparison

- Ran using-superpowers, systematic-debugging, test-driven-development, brainstorming, writing-plans, requesting-code-review and verification-before-completion as bounded prompt replays in S. Review request used the prompt only. Actual independent reviewer dispatch and chat approval were excluded by design.
- Ran the companion with SUPERPOWERS_DISABLE_TELEMETRY=1, temporary BRAINSTORM_DIR and node server.cjs on loopback. HTTP 200 alone returned bootstrap HTML. Chromium followed the redirect and displayed both YGZ labels with external requests blocked. Stopped after 1.681 s. No visual quality inference.
- Ran find-polluter.sh residue 'test/*.test.js' via Git Bash. First shell expanded the glob. Retried with literal glob in script. Located the second synthetic npm test and returned documented detection exit 1. render-graphs.js failed because Graphviz dot was unavailable, confirmed by Get-Command. No system install.
- Ran using-git-worktrees and executing-plans on both YGZ truncate-address.ts copies in a fresh scratch Git repo. Local branch trunc at 4d00d6f, fixture plan 8a1816c. Node tests exposed 4 failures out of 12 for endChars=0. The ledger recorded completion only after 12 passed (126 ms). Reverified 12/12 (111 ms). Receiving-code-review used a simulated suggestion. Rejected an early return that broke equal-length inputs. Finishing-a-development-branch kept the clean worktree. No merge or push. Writing-skills produced a temporary checking-crlf draft only. Its independent pressure test remained unverified after interruption.
- Evidence below was saved before worker interruption. The scratch log filenames refer to disposable local evidence. No private transcripts are part of the report.


### SDD, parallel dispatch and diagnosis
Windows, Node 24.18.0, Git Bash, upstream v7.1.0 (522986d). One Python fixture run took 8,294 ms including Git initialization, a linked worktree on branch sdd, commits, checks and negative controls. Copied A1's YGZ apps/client/src/infrastructure/utils/serialize.ts. Scratch only. Replay by copying sdd/run.py into a fresh sibling directory and running python on that copy with the same A1 input and up checkout. Timings are single observations including process startup.

- Actual upstream helpers, via bash "$S/<script>" from the linked worktree, S = skills/subagent-driven-development/scripts. sdd-repo --with-commit took 150 ms. sdd-workspace one/plan.md, two/plan.md and one/plan.md again took 406, 388 and 435 ms. Same basename produced separate plan and plan-two directories. Reopening plan recovered the Task 1 ledger entry. task-brief one/plan.md 1 and 2 took 571 and 627 ms, preserved constraints and excluded the other task and footer. The controller ran the omitted closing checks. review-package one/plan.md BASE HEAD captured 2, 1 and 3 commits for the two tasks and branch in 1,278, 889 and 1,011 ms. Empty and reversed ranges exited 3 in 327 and 289 ms. An unclosed fence hiding Task 2 exited 4 in 548 ms. All 12 shell calls totalled 6,919 ms. Both statuses and git diff --check were clean. Evidence in sdd/run.log lines 8–43.
- Real validation, simulated agents. node empty.mjs failed before the edit, passed afterward. node encoded.mjs passed. The two read-only processes ran concurrently against the final revision in 98 ms (sdd/run.log lines 31–33). Sequential commits, simulated controller, implementer and reviewer records. No fresh model dispatch, review independence, conflict integration, fix loop, live resume or measured agent speedup.
- Diagnosing-superpowers used the synthetic scratch log only. Measured 43 lines, 3,932 bytes and 317 bytes maximum per line before bounded extraction. Manually applied seven dimensions with citations in sdd/case.md and sdd/report.md. All four nonzero outcomes matched explicit probes (sdd/run.py lines 59 and 91–94). No real sessions, analysts, settings, token data, external posting, or exports. Reuse range checks and the ledger for multi-commit tasks. Assess live agent benefits separately.
