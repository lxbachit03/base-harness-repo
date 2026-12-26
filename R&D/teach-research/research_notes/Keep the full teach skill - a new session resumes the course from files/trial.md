# teach: full trial

Run 2026-12-26 at `688f28b`, unmodified, on Windows 11 with Claude Code subagents (`opus` alias). The learner was simulated by the coordinator.

## Takeaway
Both sessions produced working lessons. A fresh agent resumed the course from files alone.

## Cited Findings

| Feature | State | Evidence |
| :--- | :--- | :--- |
| Install, four hosts | ran | `npx skills@1.12.2 add ... -a claude-code -a codex -a opencode -a antigravity -y`, exit 0, 29 KB; `skills-lock.json` pins the commit |
| Claude plugin | ran | isolated config; 27 skills, about 1,169 always-on tokens for the plugin, about 20 for teach (host's own figures) |
| Mission question first | ran | turn 1 wrote no file |
| Lesson 1 | ran | 213 s; 6 quiz items respond, lock, score, reset; 21 cited URLs return 200; simulator matches the price table |
| Reference sheet | ran | prints on 2 A4 pages; the PDF was not viewed |
| Resume by a new agent | ran | 191 s; mission, prior knowledge, billing question and both missed items reconstructed; lesson 2, record 0002, record 0001 superseded |
| Component reuse | ran | `style.css`, `quiz.js`, prices of `cache-sim.js` |
| Community finding | partial | Discord and GitHub issues fetched only as page and description; Reddit answered 403 |
| Codex, OpenCode, Antigravity | not run | the User limited runs to Claude Code |
| Real learning effect | not run | needs the User over several days |

- Correct positions: lesson 1 = 2, 3, 1 times in slots 1, 2, 3. Lesson 2 = 3, 2, 3 times.
- Subagent totals, Harness start-up included: 145,012 tokens (session 1), 154,831 (session 2).

## Inferences
- The skill text asks for retrieval and spacing in general terms. It does not ask for a review of missed items; the second agent chose to do it.
- "Self-contained" lesson conflicts with linking `./assets/`: a lesson moved alone breaks.

## Gaps
- One topic, two lessons, one model. Position bias needs more than 20 items per run to judge.
