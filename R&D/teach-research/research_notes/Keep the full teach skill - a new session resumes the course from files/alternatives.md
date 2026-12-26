# teach (mattpocock/skills): alternatives and learning-method evidence

Read 2026-12-26; teach at 688f28b. "Upkeep" is commit count and newest commit from each repo page on 2026-12-26. Star counts were not read.

[t]: https://github.com/mattpocock/skills/blob/688f28b/skills/productivity/teach/SKILL.md
[td]: https://github.com/mattpocock/skills/blob/688f28b/docs/productivity/teach.md
[at]: https://github.com/Mohamed-El-Sharqawy/agent-tutor
[ls]: https://github.com/pvpanov/learn-skill
[ss]: https://github.com/mordor-forge/study-skill
[bh]: https://github.com/bhala-srinivash/agent-tutor-skill
[dt]: https://github.com/HKUDS/DeepTutor
[cg]: https://help.openai.com/en/articles/11780217-chatgpt-study-mode
[gm]: https://blog.google/innovation-and-ai/products/gemini-app/gemini-study-notebooks/
[cl]: https://www.engadget.com/ai/anthropic-brings-claudes-learning-mode-to-regular-users-and-devs-170018471/
[ak]: https://github.com/ankimcp/anki-mcp-server
[ed]: https://github.com/GarethManning/education-agent-skills

## 1. Closest alternatives

### Takeaway
teach is strongest at a mission, source grounding and reusable HTML lessons. Several small skills add what it lacks: a real review scheduler. The vendor modes are easy but keep state inside the vendor account.

### Cited Findings

| Tool | State between sessions | Retrieval and spacing | Citations | Interactive lesson pages | Hosts | License | Upkeep | Source |
|---|---|---|---|---|---|---|---|---|
| teach | Files: mission, records, lessons, notes | Quizzes; spacing only as design advice, no schedule | Required; only URLs opened | HTML, built by the agent; no shipped component | Agent Skills hosts | MIT | pushed 2026-12-23 | [skill][t], [docs][td] |
| agent-tutor | Markdown vault | Quizzes, 70% pass mark, FSRS-inspired review | Claims cited sections of the User's sources | Markdown notes | README lists Claude Code, Codex, OpenCode, Antigravity | MIT | 80 commits, 2026-08-31 | [repo][at] |
| learn-skill | Stdlib script owns state | FSRS-6 schedule, gates | Factual block audits (claimed) | HTML pages with submit, hint, inline verdict; local server | Claude Code, Codex, Antigravity CLI, pi | MIT | 6 commits, 2026-12-17 | [repo][ls] |
| study-skill | Restart-safe session state | FSRS-6 via Go 1.22+ binary | PDF sources; citation rule not confirmed | Notes and exercises | Claude Code, Codex, OpenCode, others | no LICENSE file at root | 40 commits, 2026-10-12 | [repo][ss] |
| agent-tutor-skill (bhala) | Knowledge-base files | FSRS, 4-question quizzes | "source-aware" only | None stated | Claude Code | MIT | 2 commits, 2026-03-01 | [repo][bh] |
| DeepTutor (an app, not a skill) | Own app, notebooks, memory not checked | Quizzes, cards; scheduling not checked | Cited PDF reading | Web app | Web and CLI; connects Antigravity CLI, Codex | Apache-2.0 | 5,132 commits, 2026-12-20; v1.7.7 2026-12-12 | [repo][dt] |
| ChatGPT Study mode | Saved memory and past chats if on | Quizzes on request; no schedule stated | Not stated | Chat | ChatGPT web, iOS, Android | Closed | help page "updated 21 days ago" | [help][cg] |
| Gemini study notebooks (2026-06-25) | Progress dashboard, past chats | Diagnostic and practice quizzes; no spacing stated | Not described | In-app lessons | Gemini app; all languages | Closed | rolling out 2026 | [Google][gm] |
| Claude Learning mode | Projects (third-party description) | Socratic questions; no schedule found | Not stated | Chat | claude.ai, Claude Code learning style | Closed | launched 2025 | [Engadget][cl] |
| Anki + MCP server | Anki deck | Real FSRS spacing; no teaching | None | Cards with HTML | MCP hosts incl. OpenCode | MIT | 266 commits, 2026-12-18 | [repo][ak] |
| education-agent-skills | Not checked | Pedagogy skills for teachers | Cites learning science | Printable HTML | Claude, Antigravity, Codex | CC BY-SA 4.0 | 156 commits | [repo][ed] |

- **Claims are self-reported**: every row for a third-party repo comes from its README. Nothing was installed or run. — repo links above
- **education-agent-skills** reports its own blind tests as winning 10/10. Self-reported, judged by models. — [repo][ed]
- **Rough Works** advises asking directly for one-off questions instead of teach. — [trial](https://roughworks.ca/blog/matt-pocock-teach-skill/)

### Inferences
- Inference: agent-tutor and learn-skill are the closest rivals to trial. Both are much less adopted and have one main author as far as their pages show.
- Inference: a cheap route is teach plus a small scheduler script, or teach plus Anki MCP.

### Gaps
- Stars, contributors, security audits of the rival repos not read.
- Vietnamese quality of any option: no evidence found.
- Vendor modes: plan limits and Claude's current official help page not confirmed.

## 2. Independent evidence for the methods

### Takeaway
Retrieval practice and spacing are well supported. Interleaving is moderate and depends on material. No evidence was read for ZPD as a measurable selection rule. None of this evidence tests teach.

### Cited Findings
- **Retrieval practice**: after 5 minutes restudy won; on delayed tests (2 days, 1 week) testing won clearly, though restudy raised confidence (2006). — [Roediger and Karpicke](https://doi.org/10.1111/j.1467-9280.2006.01693.x)
- **Meta-analysis**: practice tests beat restudying and other comparisons; effects vary by test and setting (2017). — [Adesope et al.](https://doi.org/10.3102/0034654316689306)
- **Format**: initial recall tests gave larger benefits than recognition tests (2014). — [Rowland](https://doi.org/10.1037/a0037559)
- **Spacing**: more than 1,350 learners; the best gap depends on how long you need to remember (2008). — [Cepeda et al.](https://doi.org/10.1111/j.1467-9280.2008.02209.x); review of distributed practice [Cepeda et al. 2006](https://doi.org/10.1037/0033-2909.132.3.354)
- **Interleaving**: overall g = 0.42 over 59 studies; paintings 0.67, mathematics 0.34, expository text not significant (2019). — [Brunmair and Richter](https://doi.org/10.1037/bul0000209)
- **Technique review**: Dunlosky et al. 2013 rates these techniques; only its abstract was read. — [monograph](https://doi.org/10.1177/1529100612453266)
- **ZPD**: a standard theoretical treatment is Chaiklin 2003; only the opening was read. — [Chaiklin](https://doi.org/10.1017/CBO9780511840975.004)
- **AI tutoring**: in about 1,000 high-school students, plain GPT-4 access raised practice scores 48% and lowered unassisted exam scores 17%; a hint-giving version largely removed the harm. Read through a search summary. — [Bastani et al. copy](https://nmdprojects.net/teaching_resources/bastani_generative_ai_can_harm_learning.pdf)
- **2026 preprints**: course-integrated tutors report immediate gains; one programming trial (n=275) found no gain on the unassisted knowledge test. Summaries only. — [EdWorkingPaper](https://edworkingpapers.com/sites/default/files/ai26-1598.pdf), [arXiv 2607.08849](https://arxiv.org/pdf/2607.08849)

### Inferences
- Inference: multiple-choice-only quizzes use the weaker recognition format. Typed recall would be better (matches issue #1564).
- Inference: teach names spacing and interleaving but has no mechanism that enforces them.
- Inference: teach limits interleaving to skills practice; the mixed result on text is consistent with that caution.

### Gaps
- Dunlosky's per-technique ratings were not re-read (PubMed showed a cookie page).

## 3. Quiz answers of equal length

### Takeaway
The goal is sound: do not let length reveal the answer. The exact rule "same number of words and characters" is stricter than the testing guideline, and no study read here supports the strict form.

### Cited Findings
- **teach rule**: same word count, and characters if possible; vary the position. — [SKILL.md][t]
- **Guideline**: Haladyna's item-writing guidance says option lengths should be about equal. — [IDEA paper 70](https://ideacontent.blob.core.windows.net/content/sites/2/2020/01/IDEA_Paper_70.pdf)
- **Critique**: a commentator disputes the rule. Opinion, not data. — [AleDev](https://www.aledev.com/blog/2023/10/24/fisking-the-haladyna-rules-24-choice-length-equal)
- **Position**: an instruction did not fix slot-A bias (33/33, not re-run). — [docs][td]

### Inferences
- Inference: shuffle in code. Check length by script. Do not rely on wording.
- Inference: exact word equality may force odd distractors, especially in Vietnamese where words are multi-syllable.

### Gaps
- Original studies on the longest-option cue were not read. No study on LLM-written quiz bias was found.

## 4. What counts as doing better than teach

### Takeaway
Better means measurable fixes to teach's reported failures, with its file-based state and grounding kept.

### Cited Findings
- **Reported gaps to beat**: position bias ([#985](https://github.com/mattpocock/skills/issues/985)), missing script tag ([#1058](https://github.com/mattpocock/skills/issues/1058)), few citations ([#960](https://github.com/mattpocock/skills/issues/960)), no render check ([#1109](https://github.com/mattpocock/skills/issues/1109)), recognition-only quizzes ([#1564](https://github.com/mattpocock/skills/issues/1564)), no schedule, assessment or exit ([docs][td]).

### Inferences
Proposed pass bar (all inference), same topic, same model, 3 sessions on each of the User's 4 hosts:
1. Correct-answer slot is near uniform over 20+ questions.
2. Every quiz responds in a real browser, opened by `file://`.
3. Every teaching section has a link that opens and supports the claim.
4. A script stores due dates; session 2 opens with recall of due items, some typed.
5. Session 1 checks prior knowledge; the course states when it ends.
6. A new session resumes from files without retelling.
7. Lessons are clear Vietnamese, judged by the User.
8. Delayed test: the User recalls more after 7 days than with plain chat.
9. Lower or equal tokens and files per lesson than teach.

### Gaps
- No baseline run of teach exists yet for these measures. Trial needed.
