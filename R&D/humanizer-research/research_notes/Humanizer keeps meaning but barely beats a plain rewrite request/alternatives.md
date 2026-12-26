# Humanizer (blader/humanizer): alternatives and evidence

Read 2026-12-26. Alternatives read from shallow clones (last commit date shown) and repo pages (stars). Nothing was run. The GitHub API answered 403 for repo metadata, so stars come from web pages. Test and benchmark claims are self-reported.

## 1. Vietnamese alternatives

### Takeaway
Several Vietnamese skills exist. `anhnx000/viet-nhu-nguoi` is the strongest on tests, fact checking and upkeep. `longhang2004/vietnamese-humanizer` is the most structured. Both are young and small.

### Cited Findings

| Repo | Stars | Last commit | Meaning safeguards | File editing | Tests | Hosts named in README | License |
|---|---|---|---|---|---|---|---|
| [anhnx000/viet-nhu-nguoi](https://github.com/anhnx000/viet-nhu-nguoi) v2.28.2 | 146 | 2026-12-21 | facts only from user; keep names, numbers, negation, certainty; `check_facts.py` | yes | unit tests on 3 OSes; 89 + 14 eval cases | Claude Code, Codex, Cursor, Gemini CLI, OpenCode | MIT |
| [longhang2004/vietnamese-humanizer](https://github.com/longhang2004/vietnamese-humanizer) | 100 | 2026-12-07 | no invented detail; `must_preserve` / `must_not_add` cases; linter | not checked | CI; 169 to 211 cases (the repo's two counts differ) | Claude Code, Cursor, Antigravity, others via `npx skills` | MIT |
| [andyluu98/vn-humanize](https://github.com/andyluu98/vn-humanize) 2.1.0 | 48 | 2026-11-12 | no added or removed facts; asks; number script | yes, backs up first | pytest CI | Claude | MIT |
| [cuongducle/viet-humanize](https://github.com/cuongducle/viet-humanize) 1.8.0 | 17 | 2026-10-06 | keeps conditions and numbers; `vi_scan.py verify` (not meaning) | not stated | corpus and self-test; no CI | Claude Code, pi | MIT |
| [elderblack/humanizer-vietnam](https://github.com/elderblack/humanizer-vietnam) 1.0.1 | 7 | 2026-11-21 | **allows adding a fact** the model is sure of | yes | package check only | Claude Code, Codex, Cursor | MIT |
| [hoangkimphattai/humanizer-vi](https://github.com/hoangkimphattai/humanizer-vi) 4.3.0-vi (VI + EN) | 2 | 2026-12-21 | forbids facts from memory | not checked | package check; manual edits.md | Claude Code, Codex, Cursor, OpenCode, Antigravity | MIT |
| [frzzyone/humanizer-vi](https://github.com/frzzyone/humanizer-vi) 2.1.1 | 0 | 2026-12-17 | **allows adding a fact** | yes | none | Claude, Codex, Cursor | MIT |
| [ethan88dev/humanizer-vn](https://github.com/ethan88dev/humanizer-vn) 1.0.0 | 0 | 2026-12-19 | no invented data or experiences | not checked | package check | Claude | MIT |
| [pdh372/humanize-vietnamese](https://github.com/pdh372/humanize-vietnamese) | 0 | 2026-10-30 | keep numbers; no invented experiences | not stated | 1 script test, CI | Claude | MIT |

(Stars read 2026-12-26 on each repo page.)

- **viet-nhu-nguoi eval claim**: v2.28.0 with Opus 5.5 in Claude Code passed 85/89 regular and 12/14 held-out cases, one run each. The changelog says this does not show the voice is natural. — [CHANGELOG](https://github.com/anhnx000/viet-nhu-nguoi/blob/main/CHANGELOG.md)
- **viet-nhu-nguoi method**: graders count must-keep phrases, added numbers and stock phrases; a human reads for voice and invention. Runs on Claude Code and Codex CLI. — [evals/README](https://github.com/anhnx000/viet-nhu-nguoi/blob/main/evals/README.md)
- **viet-nhu-nguoi context load**: core SKILL.md is 683 words plus reference files by task. — [SKILL.md](https://github.com/anhnx000/viet-nhu-nguoi/blob/main/skills/viet-nhu-nguoi/SKILL.md)
- **viet-nhu-nguoi churn**: 58 changelog entries; 2.28.2 dated 2026-12-21. — [CHANGELOG](https://github.com/anhnx000/viet-nhu-nguoi/blob/main/CHANGELOG.md)
- **longhang2004 limits**: its corpus is agent-reviewed, not by native speakers; regexes cannot prove meaning equivalence; no independent baseline. — [README](https://github.com/longhang2004/vietnamese-humanizer)
- **Others seen, not inspected**: [Lucyfer7566/vietnamese-academic-humanizer-v2](https://github.com/Lucyfer7566/vietnamese-academic-humanizer-v2) (theses), [nganvu-1202/humanizer-ux-vi](https://github.com/nganvu-1202/humanizer-ux-vi) (UX writing), [ncongngu9407-cpu/SKILL](https://github.com/ncongngu9407-cpu/SKILL).
- **SKILL.md word counts**: longhang 1,462; cuongducle 1,100; pdh372 1,197; andyluu98 3,400; hoangkim 3,723; frzzyone 6,097; elderblack 7,537; ethan88dev 10,260. — clones of the repos above.

### Inferences
- (Inference) Trial viet-nhu-nguoi first for Vietnamese chat and reports, with longhang2004 as the second candidate.
- (Inference) The User's repository documents are English, so blader (or a multilingual tool) still covers a different job.

### Gaps
- No test was run, and no Vietnamese quality comparison between these skills was found.
- "not checked" cells were not read in depth.

## 2. Multilingual and other-language alternatives

### Takeaway
No inspected multilingual skill clearly covers Vietnamese. The larger projects cover Chinese, Korean, Japanese or English.

### Cited Findings

| Repo | Stars | Last commit | Languages | Meaning safeguards / files | Tests | Hosts | License |
|---|---|---|---|---|---|---|---|
| [blader/humanizer](https://github.com/blader/humanizer) 5.0.2 (baseline) | 84,446 | 2026-12-24 push | English | keeps claims but may add facts; edits files on request | manual list; CI packaging | Claude Code, Codex, Cursor, pi, others via skills CLI | MIT |
| [op7418/Humanizer-zh](https://github.com/op7418/Humanizer-zh) | 25,603 | 2026-09-23 | Simplified Chinese | protects files, code, links; writes only when asked | structure check | Claude Code | MIT |
| [Nanako0129/sepia](https://github.com/Nanako0129/sepia) | 4,151 | 2026-12-06 | README in EN, JA, ZH; writing language not checked | rewrites from source facts | behavior eval workflow | Claude Code, Codex, Antigravity, others | MIT |
| [devswha/patina](https://github.com/devswha/patina) | 398 | 2026-12-22 | KO, EN, ZH, JA | no-fabrication and meaning floors | CI | Claude Code, Codex, Cursor, OpenCode | MIT |
| [Aboudjem/humanizer-skill](https://github.com/Aboudjem/humanizer-skill) | 352 | 2026-12-16 | not stated in lines read | `compare --check-facts` for numbers, dates, URLs; file changes only with `--mode edit` | CI | Codex tested; install tested on Claude Code, OpenCode and others | MIT |

(Stars read 2026-12-26.)

- **patina archive flag**: a search summary called it archived; its repo page shows no archive banner. Treat as unconfirmed. — [patina](https://github.com/devswha/patina)

### Inferences
- (Inference) The useful idea to borrow is a deterministic fact-diff (numbers, names, negation) after rewriting.

### Gaps
- sepia's supported writing languages were not determined.

## 3. Does removing AI tells help readers?

### Takeaway
No study was found that removes stylistic tells and measures human trust or comprehension. Nearby work shows that the "AI" label lowers trust, while unlabeled light AI editing may not.

### Cited Findings
- **Disclosure** (261 participants, 990 responses; v2 2026-01-22): revealing AI use generally lowered trust, competence, caring and likability. — [arXiv 2510.24011](https://arxiv.org/abs/2510.24011)
- **Unlabeled AI-altered LinkedIn posts** (2026-11-04; 214 people): no significant effect on trust; detection near chance (about 49%). — [arXiv 2611.06660](https://arxiv.org/html/2611.06660)
- **Fine-tuned vs prompted text** (v5 2026-11-14): after fine-tuning removed AI quirks, readers preferred AI text and detectors rarely flagged it (3% vs 97%). This is fine-tuning, not a rewrite skill. — [arXiv 2510.13939](https://arxiv.org/abs/2510.13939)
- **AI judges** (2026-08-19, self-reported): 16/16 preferred the Humanizer rewrite; judges were models. — [#229](https://github.com/blader/humanizer/issues/229)

### Inferences
- (Inference) "Reads naturally" is the defensible goal. Gains in reader trust or comprehension are unproven.

### Gaps
- Two searches only. No comprehension measure was found.

## 4. Meaning loss when LLMs rewrite

### Takeaway
Independent studies show LLM rewriting shifts meaning, even under light or meaning-preserving instructions. A rewrite needs a comparison step.

### Cited Findings
- **Grammar-only edits still changed meaning** of human essays (v1 2026-03-18, v2 2026-08-26). — [arXiv 2603.18161](https://arxiv.org/abs/2603.18161)
- **Certainty distortion** (EMNLP 2026; v2 2026-09-15): up to 75% of outputs; models raise certainty 1.5 to 2 times more often than they lower it; claude-haiku-4.5 on medical text: 20% after one rewrite, 40% after five. Prompts reduce but do not remove it. — [arXiv 2606.07951](https://arxiv.org/abs/2606.07951)
- **Rewrites hide planted epistemic edits** from judge models (+23.3 to 60.0 points false approval), search summary only. — [arXiv 2611.37726](https://arxiv.org/pdf/2611.37726)

### Inferences
- (Inference) Reports with hedged claims are at risk. The reviewer must compare certainty words, not only numbers.

### Gaps
- None of these studies tests Humanizer. None found on Vietnamese rewriting.

## 5. Vietnamese evidence

### Takeaway
No study of Vietnamese readers reacting to AI style or to its removal was found. The closest one shows no significant preference between AI and human news among Vietnamese journalism students.

### Cited Findings
- **News experiment** (published 2026-09-23; 66 Vietnamese students): AI 5.33 vs human 5.25, p = 0.301. Unlabeled style removal was not tested. — [Frontiers in Psychology](https://www.frontiersin.org/journals/psychology/articles/10.3389/fpsyg.2026.1886638/full)
- **Detection dataset** ViDetect (2024-05-06): 6,800 Vietnamese essays, 3,400 human. Machine detection only. — [arXiv 2405.03206](https://arxiv.org/abs/2405.03206)

### Inferences
- (Inference) The only usable Vietnamese check is the User reading before/after pairs.

### Gaps
- One Vietnamese-language search only.
