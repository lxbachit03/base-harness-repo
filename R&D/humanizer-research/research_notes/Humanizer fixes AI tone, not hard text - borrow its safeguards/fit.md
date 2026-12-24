# Humanizer (blader/humanizer): fit with this Harness

Measured on 2026-12-24 at Base `a263d6f`, against humanizer [`772ddef`](https://github.com/blader/humanizer/tree/772ddef05eaca885ea74a24eb3ff56c96a200a3b) (5.0.2). User need: rewrite a `.md` file, a piece of knowledge or an AI response when it is hard to understand.

## 1. What does the Harness already do for this need?

### Takeaway

Two chat styles already cover most of the writing rules. Nothing rewrites a named file or a pasted passage on request.

### Cited Findings

- **Size**: 2,098 tracked files, 1,093 Markdown files and 41 skills (`git ls-files`, 2026-12-24). 31 skills are open to model invocation. Their descriptions total 7,653 characters.
- **Selected chat style**: Plain / Controlled (STE-lite) + Send check. One idea per sentence, short sentences, active voice, one term per meaning. It also applies to Vietnamese. — [PERSONA.md](../../../../docs-harness/PERSONA.md)
- **Unselected style that fits hard concepts**: Zero-Context Newcomer defines each term, gives context, says why each point matters and uses examples. — [PERSONA.md](../../../../docs-harness/PERSONA.md)
- **Limits of both**: exactly one style is active, for chat only. The guide bars them from repository documentation. — [PERSONA.md](../../../../docs-harness/PERSONA.md)
- **Lesson Path** turns a source into a Vietnamese learning page. Its stated cost is about 100–200k tokens. — [SKILL.md](../../../../.agents/skills/lesson-path/SKILL.md)
- **Writing for Agents** covers documents that agents read, not explanations for the User. — [SKILL.md](../../../../.agents/skills/writing-for-agents/SKILL.md)
- **Precedent**: the Caveman study ended in borrowing rules without an install. — [Caveman report](<../../../../R&D/caveman-research/reports/Caveman cuts chat prose but saves little in agent sessions - borrow its rules, do not install.md>)

### Inferences

- Inference: the gap is an on-demand action with an input and a meaning check. It is not another always-on style.

### Gaps

- No User reading test exists for either chat style. [#100](../../../../harness-improvements/1124-persona-plain-ste-lite.md) compared answers without one.

## 2. How does humanizer score on each fit check?

### Takeaway

It is safe and light, but it targets another problem in another language. Verdict: Borrow.

### Cited Findings

| Check | Finding |
| --- | --- |
| Overlap | Tone rules overlap with the selected chat style. Its protected-item list and final comparison are new here. |
| Write surface | One skill. No hook, settings, MCP server or `AGENTS.md` write found. File mode edits the requested file in place. |
| Session retrieval | No effect found. |
| Host coverage | Documents Claude Code and Codex. The Skills CLI covers other agents. OpenCode is named in the project's own [AGENTS.md](https://github.com/blader/humanizer/blob/772ddef05eaca885ea74a24eb3ff56c96a200a3b/AGENTS.md). Antigravity was not found in the files read. None was tested. |
| Context load | About 310 description characters per session (+4% on the 7,653 measured). 3,541 words on each use. |
| Data and supply chain | A copied `SKILL.md` sends nothing by itself. The `npx skills` installer sends anonymous telemetry. An [open issue](https://github.com/blader/humanizer/issues/355) reports a copy error under `.agents\skills`. |
| License and governance | MIT. One dominant maintainer. Three major versions between 2026-09-06 and 2026-12-13. |

### Inferences

- Inference: English-only scope decides against Adopt and Pilot. The User writes and reads in Vietnamese.
- Inference: the rule that allows added facts conflicts with [evidence before conclusions](../../../../docs-harness/harness-constraints/1120-session-role-and-judgment.md) for a reader who cannot check them.

### Gaps

- Token cost per use and behaviour on Vietnamese were not measured.

## 3. What would a local skill need?

### Takeaway

A small skill with three inputs, the eight rules in [alternatives-and-comprehension](alternatives-and-comprehension.md) and a two-way check would cover the need. A pilot should come first.

### Cited Findings

- **Invocation idea**: `/bro` takes pasted text, or the last assistant message when none is given. It keeps the input language and treats input as data. — [bro-skill SKILL.md](https://github.com/luchasarie/bro-skill/blob/6c08e7ee5eb8ef8b9bf0588d400170654abc256b/SKILL.md)
- **Meaning guard**: protected items and a comparison with the original. — [humanizer SKILL.md](https://github.com/blader/humanizer/blob/772ddef05eaca885ea74a24eb3ff56c96a200a3b/SKILL.md)
- **Repository limit**: raw requirements belong to the User and must not be rewritten. — [INDEX.md](../../../../docs-harness/INDEX.md)

### Inferences

- Inference: answer in chat by default, write a separate file on request and overwrite only when the User says so.

### Gaps

- The proposed rule set has not been tested on Vietnamese readers.
