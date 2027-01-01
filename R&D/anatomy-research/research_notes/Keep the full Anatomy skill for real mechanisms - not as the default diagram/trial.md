# Anatomy: full trial

Run 2026-12-26 at `1482e84`, unmodified, Windows 11, Node 24, installed Chrome. Figure made by a Claude Code subagent (`opus` alias); the coordinator clicked through and viewed it.

## Takeaway
All four output types were produced in about 23 minutes. The checks validate geometry only: the figure carries two facts that do not match Opus 5.6 on a subscription.

## Cited Findings

| Feature | State | Evidence |
| :--- | :--- | :--- |
| Install by `skills` CLI, four hosts | ran | exit 0, 27 MB with built examples |
| Interactive figure, 7-pose audit | ran | crash, then 42 problems, then pass; 0 of 563 line ends float |
| Keyboard, 390 px | ran | no sideways scroll, console clean |
| Reduced motion | partial | capture made, image not opened |
| Stock print | ran | three formats; fixed labels stay English (`lang="en"` hard-coded) |
| Vietnamese print | ran | own `print-vi.mjs`; 1, 1 and 2 pages; correct diacritics |
| Turning object | ran | full audit about 60 s; fidelity, order over 360 poses, pops, lines pass; 1.0 ms per frame, 4.6 ms at 4x throttle |
| React piece | ran | esbuild bundle, click and keyboard work |
| React type check | failed | `@types/react` absent from the approved package list |
| Upstream tests | 286 of 290 pass | three need a `#!/bin/sh` fake Chrome; one navigation test exits 3221226505 instead of 1, varying by run |
| Example rebuild | ran | 7 examples; the slowest 74 s; three built pages differ from the committed ones by 1 line each |
| `publish.mjs` | not run | publishes to a public gallery |
| Codex, OpenCode, Antigravity | not run | the User limited runs to Claude Code |

- **Facts in the figure**: cache read 0.1x and 5-minute lifetime. Docs read 2026-12-26: 0.05x on [Opus 5.6](https://platform.claude.com/docs/en/about-claude/pricing); one hour for the main conversation on a subscription within included usage, five minutes otherwise and for subagents ([Claude Code docs](https://code.claude.com/docs/en/prompt-caching)).
- **Coordinator check**: two turns sent, block 3 edited, blocks 3 to 5 drop; no page error; no external host.
- **Copy in this Harness**: `scripts/lines.mjs` gives the same result; folder is 1.9 MB.
- **Cost**: 125,972 subagent tokens, Harness start-up included.

## Inferences
- A two-lane timeline would explain price and lifetime faster. The machine is better for "a change drops every later block".

## Gaps
- One figure, one model. No reader test.
