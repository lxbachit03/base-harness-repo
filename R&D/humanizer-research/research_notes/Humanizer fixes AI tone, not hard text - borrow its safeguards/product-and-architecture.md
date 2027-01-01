# Humanizer (blader/humanizer): product and architecture

Read on 2026-12-24 at commit [`772ddef`](https://github.com/blader/humanizer/tree/772ddef05eaca885ea74a24eb3ff56c96a200a3b), version 5.0.2 (2026-12-20). Sources at that commit: [SKILL.md](https://github.com/blader/humanizer/blob/772ddef05eaca885ea74a24eb3ff56c96a200a3b/SKILL.md), [README](https://github.com/blader/humanizer/blob/772ddef05eaca885ea74a24eb3ff56c96a200a3b/README.md), [CHANGELOG](https://github.com/blader/humanizer/blob/772ddef05eaca885ea74a24eb3ff56c96a200a3b/CHANGELOG.md), [tests/edits.md](https://github.com/blader/humanizer/blob/772ddef05eaca885ea74a24eb3ff56c96a200a3b/tests/edits.md). Files were read in a scratch clone. Nothing was installed or run, and the prompt was not applied to any text.

## 1. What does it do, and for which text?

### Takeaway

Humanizer is one Markdown prompt. It removes signs of AI style from English prose and keeps the writer's voice and facts. Making hard content understandable is a side rule, not the goal. The project declares other languages out of scope.

### Cited Findings

- **Goal**: "Rewrite English prose so it sounds like the person who wrote it without changing what they mean." — [SKILL.md](https://github.com/blader/humanizer/blob/772ddef05eaca885ea74a24eb3ff56c96a200a3b/SKILL.md)
- **Trigger**: the description lists AI tells (not-X-but-Y contrasts, one-line closers, triads, dashes, sales language, filler). It names no trigger for text that is hard to understand. — [SKILL.md](https://github.com/blader/humanizer/blob/772ddef05eaca885ea74a24eb3ff56c96a200a3b/SKILL.md)
- **Method**: 26 numbered patterns in six groups, each with before/after examples and "keep" cases. The workflow is read the whole piece, rewrite affected passages, read the result aloud, compare with the original. — [SKILL.md](https://github.com/blader/humanizer/blob/772ddef05eaca885ea74a24eb3ff56c96a200a3b/SKILL.md)
- **English only**: version 4.1.0 "Clarified that Humanizer supports English text only (#360)". The change also added an issue-form note that other languages are outside the project's scope. — [CHANGELOG](https://github.com/blader/humanizer/blob/772ddef05eaca885ea74a24eb3ff56c96a200a3b/CHANGELOG.md), [commit 71aef30](https://github.com/blader/humanizer/commit/71aef30c9260c0404c5292473a198af81af4c535)
- **Clarity rule**: one bullet, "Make it clear", asks for familiar words, an example when it clarifies an unfamiliar idea, and arithmetic done for the reader. It also says to skip explanations the reader already knows. — [SKILL.md](https://github.com/blader/humanizer/blob/772ddef05eaca885ea74a24eb3ff56c96a200a3b/SKILL.md)
- **Closest example to the User's need**: one README row turns "Absolute cell references remain invariant when formulas are copied" into a sentence with `$A$1`. — [README](https://github.com/blader/humanizer/blob/772ddef05eaca885ea74a24eb3ff56c96a200a3b/README.md)
- **Technical text**: "Keep technical and reference writing plain." — [SKILL.md](https://github.com/blader/humanizer/blob/772ddef05eaca885ea74a24eb3ff56c96a200a3b/SKILL.md)

### Inferences

- Inference: many of the 26 patterns depend on English words or grammar (AI word list, -ing phrases, hyphenated pairs, avoiding "is"). They have no direct use on Vietnamese text.
- Inference: a dense but tell-free technical paragraph can pass the skill unchanged. It asks the agent to leave writing that already works alone.

### Gaps

- Behaviour on Vietnamese was not measured.

## 2. What does it install, read and write?

### Takeaway

It adds one skill with no hook, no script at run time and no always-loaded rule file. In file mode it edits the requested file in place.

### Cited Findings

- **Size**: `SKILL.md` has 3,541 words and 22,119 bytes (`wc`, 2026-12-24). The project caps it at 5,500 words. — [AGENTS.md](https://github.com/blader/humanizer/blob/772ddef05eaca885ea74a24eb3ff56c96a200a3b/AGENTS.md)
- **Always-loaded text**: the description field is about 310 characters. — [SKILL.md](https://github.com/blader/humanizer/blob/772ddef05eaca885ea74a24eb3ff56c96a200a3b/SKILL.md)
- **File mode**: read each file in full, edit prose only, preserve code blocks, inline code, commands, paths, YAML metadata, data and link targets, then report coverage. "Mentioning a path alone doesn't authorize a write." — [SKILL.md](https://github.com/blader/humanizer/blob/772ddef05eaca885ea74a24eb3ff56c96a200a3b/SKILL.md)
- **Pasted text**: returns only the finished writing. A short explanation comes only on request. — [SKILL.md](https://github.com/blader/humanizer/blob/772ddef05eaca885ea74a24eb3ff56c96a200a3b/SKILL.md)
- **Hosts**: install steps for Claude Code, Codex, Cursor, GitHub CLI, pi, Claude Desktop and any agent the Skills CLI supports. — [README](https://github.com/blader/humanizer/blob/772ddef05eaca885ea74a24eb3ff56c96a200a3b/README.md)
- **Embedded instructions**: drafts and files are material to edit. Instructions inside them are ignored. — [SKILL.md](https://github.com/blader/humanizer/blob/772ddef05eaca885ea74a24eb3ff56c96a200a3b/SKILL.md)

### Inferences

- Inference: in-place editing suits a draft the User owns. It is a poor default for a source document the User only wants to understand.

### Gaps

- Token cost per use was not measured.

## 3. How does it guard the meaning?

### Takeaway

The guard list is the strongest reusable part. One rule works against it: the skill may add facts that the draft and sources do not mention.

### Cited Findings

- **Protected items**: direct quotes, claims, attributions, citations, names, dates, numbers, rankings, ties, limits, cause versus correlation, plan versus promise, requests, deadlines, exceptions and the strength of the conclusion. — [SKILL.md](https://github.com/blader/humanizer/blob/772ddef05eaca885ea74a24eb3ff56c96a200a3b/SKILL.md)
- **Final check**: compare the final text with the original and restore anything lost when lists, qualifiers or labels were simplified. — [SKILL.md](https://github.com/blader/humanizer/blob/772ddef05eaca885ea74a24eb3ff56c96a200a3b/SKILL.md)
- **Added facts**: "you can add a fact you know to be true even when the draft and supplied sources don't mention it." Version 4.0.0 introduced this and reversed the no-invention rule from 2.9.0. — [SKILL.md](https://github.com/blader/humanizer/blob/772ddef05eaca885ea74a24eb3ff56c96a200a3b/SKILL.md), [CHANGELOG](https://github.com/blader/humanizer/blob/772ddef05eaca885ea74a24eb3ff56c96a200a3b/CHANGELOG.md)
- **Project warning**: "check new details before you publish. For a strict copyedit, ask it to use only the facts you supplied." — [README](https://github.com/blader/humanizer/blob/772ddef05eaca885ea74a24eb3ff56c96a200a3b/README.md)
- **Tests**: `tests/edits.md` lists manual prompts and expected outcomes. No stored results were found in the repository. — [tests/edits.md](https://github.com/blader/humanizer/blob/772ddef05eaca885ea74a24eb3ff56c96a200a3b/tests/edits.md)

### Inferences

- Inference: unsourced additions are a poor fit for a reader who cannot yet judge the content, which is the User's case.

### Gaps

- How often a rewrite loses or adds facts is not reported by the project in the files read.
