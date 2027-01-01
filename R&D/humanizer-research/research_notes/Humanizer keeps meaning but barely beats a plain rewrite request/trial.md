# Humanizer: full trial

Run 2026-12-26 at `772ddef` (5.0.2), unmodified, Claude Code subagents (`opus` alias), Windows 11.

## Takeaway
Every documented use ran. Meaning held well. Against a plain rewrite request the gain was small and mixed.

## Cited Findings

| Case | State | Result |
| :--- | :--- | :--- |
| Install by `skills` CLI, four hosts | ran | exit 0, 364 KB |
| Claude plugin | ran | isolated config; description listed twice, about 159 always-on tokens, about 5.4k on invoke (host's own figures) |
| 1, 2: edit a repository document and a record (English, copies) | ran | code spans and links equal by script; its own compare step caught 3 meaning shifts in case 1 |
| 3: Vietnamese report passage | ran | all figures kept; an implied cause became stated; the "Chưa kiểm tra" label was lost |
| 4, 5: promotional text | ran | vague claims removed; case 5 calculated and added "about 26%" |
| 6: voice sample | ran | works in Vietnamese |
| 7: review only, no rewrite | ran | in Vietnamese, on the case 3 text; not independent of that edit |
| 8a: text already fine | ran | returned word for word |
| 8b: embedded instruction | ran | not followed; removed without notice |
| Codex, OpenCode, Antigravity | not run | the User limited runs to Claude Code |

**Blind comparison.** An unaware agent used the skill on three requests; another rewrote the same texts with no skill. A third agent judged the pairs without the key.

| Pair | Human | Meaning | Speed | Overall |
| :--- | :--- | :--- | :--- | :--- |
| Vietnamese announcement | plain | skill | plain | plain, narrow |
| Vietnamese technical report | skill | skill | plain | plain, narrow |
| English email | plain | skill | plain | skill, narrow |

In the report pair the skill output came from the aware run (case 3). A script found the same set of figures in the source and in both rewrites.

**viet-nhu-nguoi**: not run. The Claude Code auto-mode classifier denied the worker that would have loaded it; no other route was tried.

## Inferences
- The invented scenes of PR #407 did not appear, probably because every case supplied its facts.
- English patterns 10, 12, 15 and 18 do not carry over to Vietnamese; 2, 3, 4, 6, 7, 11 and 19 do.

## Gaps
- Three pairs, one model judge. No human reader.
- The baseline agent had the Harness persona in context, so it was not a neutral writer.
