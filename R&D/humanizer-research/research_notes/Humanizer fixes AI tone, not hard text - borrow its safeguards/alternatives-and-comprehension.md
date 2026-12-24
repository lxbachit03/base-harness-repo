# Humanizer (blader/humanizer): alternatives, and what makes text understandable

Read 2026-12-24. Target: v5.0.2, commit 772ddef (local clone). Stars and licenses come from the GitHub search API on that date. Skills were read at the linked commits; nothing was run. Each paper entry says which part was read.

## 1. Which skills target understandability, and which are humanizer forks?

### Takeaway
Skills that target understanding exist, and they are separate from humanizer. The closest to the User's trigger is `/bro`. It re-explains the last answer or pasted text in the same language, but it documents no file editing. The Vietnamese projects found mostly target natural Vietnamese, not hard concepts. No established skill found combines Vietnamese, concept explanation and file editing.

### Cited Findings

| Skill | Stars | Version; last commit | Languages | Edits files? | Difference from humanizer |
|---|---|---|---|---|---|
| [bro-skill](https://github.com/luchasarie/bro-skill/blob/6c08e7ee5eb8ef8b9bf0588d400170654abc256b/SKILL.md) | 510 | none; 2026-10-12 | Same as input | Not documented; "never use tools" | Re-explains. Simpler, not shorter. Facts stay verbatim. No new information. |
| [iso-24495-skill](https://github.com/danyuchn/iso-24495-skill/blob/113656b0a6a6cbeb3b3c2bb7cf3bc29349cb05cf/SKILL.md) | 172 | 0.1.0; 2026-08-13 | English, Traditional Chinese; principles only for others | Not documented; returns text | Starts from reader and purpose. Flags text kept for precision. |
| [plain-writing-skill](https://github.com/docwriter-org/plain-writing-skill/blob/01838ac82eecdb69169447e149b20f7c57633ee5/skills/plain-writing/SKILL.md) | 762 | none; 2026-12-22 | Not stated | Not documented in SKILL.md | Gives context "from scratch", defines terms, links sentences. Also demands extreme concision. |
| [ste80-humanizer](https://github.com/Dodaios/ste80-humanizer/blob/cec946b5cd81ebe39f90b7a308c5f8d0e9419791/SKILL.md) | 1,455 | 4.2.0; 2026-12-21 | English; tells and structure rules for others | Yes | Adds an STE pass and a [two-way fact checker](https://github.com/Dodaios/ste80-humanizer/blob/cec946b5cd81ebe39f90b7a308c5f8d0e9419791/README.md). |
| [viet-nhu-nguoi](https://github.com/anhnx000/viet-nhu-nguoi/blob/671d1fdd833832cfaadae3965d900ade44b9eca2/skills/viet-nhu-nguoi/SKILL.md) | 144 | 2.28.2; 2026-12-21 | Vietnamese | [Yes](https://github.com/anhnx000/viet-nhu-nguoi/blob/671d1fdd833832cfaadae3965d900ade44b9eca2/skills/viet-nhu-nguoi/references/edit-file.md) | Vietnamese naturalness, forms of address, translated phrasing. |
| [vietnamese-humanizer](https://github.com/longhang2004/vietnamese-humanizer/blob/1e01e7153fee364a90d7530def259923908bb6a7/skills/humanizer-vi/SKILL.md) | 99 | 0.8.0; 2026-12-07 | Vietnamese | Not seen in the part read | Has a [plain profile](https://github.com/longhang2004/vietnamese-humanizer/blob/1e01e7153fee364a90d7530def259923908bb6a7/skills/humanizer-vi/references/plain-writing.md). Forbids adding examples or mechanisms. |

- **License**: all six are MIT, as is humanizer (84,035 stars). — [GitHub search API](https://api.github.com/search/repositories?q=humanizer+skill&sort=stars)
- **Humanizer's own scope**: it covers "English prose". It allows an example for an unfamiliar idea, but pattern 26 cuts background the reader already has. — [SKILL.md](https://github.com/blader/humanizer/blob/main/SKILL.md), read at 772ddef
- **Declared Vietnamese derivative**: `vn-humanize` (48 stars, v2.1.0) says it is based on humanizer 3.1.0. — [SKILL.md](https://github.com/andyluu98/vn-humanize/blob/f89dcace873bdb84fd5385c098c058eb8cc10326/SKILL.md)
- **More derivatives, by their own descriptions**: elderblack/humanizer-vietnam (7 stars) and haunguyendev/humanizer-vi (4). — [search](https://api.github.com/search/repositories?q=humanizer+vietnamese&sort=stars)
- **Bilingual exact match by purpose**: `doc-plain-language-jargon-remover` rewrites technical text plainly and answers in English or Vietnamese. It has 0 stars and was created 2026-12-17. Its preservation of "100%" of facts is self-reported. — [SKILL.md](https://github.com/vbc-official/doc-plain-language-jargon-remover/blob/f8dceaa310a41ef71d37e44270b6b1e1f7ecc459/SKILL.md)
- **ELI5 type**: DreambigOu/ELI5 (2,372 stars, MIT, last commit 2026-03-18) explains to a named audience and defaults to age 5. — [SKILL.md](https://github.com/DreambigOu/ELI5/blob/a766623b062331fdde53467001379b4ddf3acc2f/skills/eli5/SKILL.md)

### Inferences
- Inference: `/bro` has the best trigger and contract to borrow. Its "no new information" rule blocks the definitions that a newcomer may need.
- Inference: a Vietnamese humanizer could polish the output, but it would not supply missing concepts.

### Gaps
- Only parts were read of the ste80, vietnamese-humanizer, vn-humanize and ELI5 skill files.
- Not opened: the two smaller derivatives, most reference files, and all scripts and install files.
- GitHub search covers names and descriptions, so other skills may exist. No independent quality test of any skill was found.

## 2. What makes hard text understandable, and what goes wrong when an LLM simplifies it?

### Takeaway
Fit to the reader, explicit links between ideas, untangled sentences and explained terms have support. Rewriting to a readability score does not. LLM simplification can raise comprehension, but it also blurs detail, widens claims and adds false explanations. No study found shows that removing AI tells improves comprehension.

### Cited Findings

**Guidance**
- **ISO 24495-1:2023**: plain language is judged by whether readers can find, understand and use content, not by readability formulas. It applies to most written languages, with English examples only. Its contents list has a clause on cohesion. — [public sample of the final draft](https://cdn.standards.iteh.ai/samples/78907/43608e20875f4928a5b6aa27fa1630ce/ISO-FDIS-24495-1.pdf) (contents, introduction, scope)
- **US guidance**: write for the audience's current knowledge; do not "dumb down". — [digital.gov](https://digital.gov/guides/plain-language/principles)
- **Terms**: keep necessary technical terms and define them, but [keep definitions few](https://github.com/GSA/plainlanguage.gov/blob/main/_pages/guidelines/words/avoid-jargon.md). Use [one term per concept](https://github.com/GSA/plainlanguage.gov/blob/main/_pages/guidelines/words/use-the-same-terms-consistently.md). (Archived plainlanguage.gov pages)
- **ASD-STE100**: Issue 9 is dated 2025-01-15. It began as a way to make aircraft maintenance documents easier for readers with basic English. — [official site](https://www.asd-ste100.org/) (home page)

**Readability versus comprehension**
- **Formulas fail as a writing target**: a 1982 revision study concluded that a readability formula is not an effective production criterion. — [Duffy and Kabance](https://eric.ed.gov/?id=EJ273667) (ERIC abstract)
- **Same view in a review**: no formula reliably guides editing; reader and text properties that formulas miss matter more. — [Anderson and Davison, 1986](https://eric.ed.gov/?id=ED281180) (abstract)
- **Sentence structure matters**: contract excerpts with jargon, center-embedded clauses and passives were recalled and understood less (N=184). Embedded clauses hurt recall most. — [Martínez et al., 2022](https://doi.org/10.1016/j.cognition.2022.105070) (abstract)
- **Experts benefit too**: lawyers also understood simplified contracts better. — [Martínez et al., 2023](https://doi.org/10.1073/pnas.2302672120) (abstract)
- **Coherence helps, with a limit**: coherent text improved comprehension, but readers with enough background could gain deeper understanding from less coherent text. — [McNamara et al., 1996](https://eric.ed.gov/?id=EJ520492) (ERIC abstract)
- **Expertise effect**: across 60 studies and 5,924 participants, novices learned better with high assistance (d=0.505) and experts with low assistance (d=−0.428). — [Tetzlaff et al., 2025](https://doi.org/10.1016/j.learninstruc.2025.102142) (abstract)
- **Definitions help some readers**: definitions of medical jargon improved scores for non-Veterans, but not for Veterans, who already scored high. — [Lalor et al., 2023](https://doi.org/10.1016/j.ijmedinf.2023.105006) (abstract)

**LLM simplification**
- **Benefit**: in a randomized study (4,563 participants, 31 texts), readers of LLM-simplified text answered 3.9 points more questions correctly. The gain was 14.6 points on PubMed texts. — [arXiv 2505.01980](https://arxiv.org/abs/2505.01980) (abstract)
- **Looks good, teaches less**: LLM summaries matched human ones on ratings, but human ones gave better comprehension (150 participants). Ratings for background, coherence and faithfulness each predicted scores. — [arXiv 2505.10409](https://arxiv.org/html/2505.10409v1) (abstract, Table 2)
- **Blurring beats deletion**: 104 LLM simplifications yielded 1,000 loss questions; 74.1% were oversimplification and 25.9% deletion. Models did not reliably find these losses. — [InfoLossQA](https://arxiv.org/html/2401.16475v2) (abstract, section 3)
- **False additions**: 31.3% of GPT-4 plain summaries had at least one non-factual addition. — [FactPICO, 2024](https://arxiv.org/html/2402.11456v2) (abstract, Table 3 caption). The body text words the same figure as a share of "all additions", so its base is ambiguous in the paper.
- **Wider claims**: LLM science summaries were nearly five times likelier than human ones to generalize broadly. Asking for accuracy increased this overall, although Claude 3.5 Sonnet's share fell from 31% to 24% in one test. — [Peters and Chin-Yee, 2025](https://doi.org/10.1098/rsos.241776) (abstract, results passages)
- **Unanswerable questions**: even the best supervised system left at least 14% of comprehension questions unanswerable. — [Agrawal and Carpuat](https://arxiv.org/abs/2312.10126) (abstract)

**AI tells**
- Humanizer cites two papers for its patterns. Both study how AI and human style differ, not comprehension. — [2606.04177](https://arxiv.org/abs/2606.04177), [Findings of EMNLP 2026](https://aclanthology.org/2026.findings-emnlp.1375/) (abstracts)
- Labels on one identical AI text changed trust, not comprehension (N=183). This tested labels, not style. — [Matveev and Matveeva, 2026](https://psy-journal.hse.ru/article/download/40695/32630/) (abstract, method, results)

**Vietnamese**
- **LLM simplification of law**: 60 articles, four older models, 480 outputs. Incorrect Example was the most frequent error type: 110 of 594 errors, summed here from Table III. — [arXiv 2604.16270](https://arxiv.org/html/2604.16270) (abstract, results)
- **Readability**: combining semantic and statistical features classified difficulty better than either alone. — [arXiv 2411.04756](https://arxiv.org/abs/2411.04756) (abstract)
- **Word difficulty**: frequency identified complex words with 86.87% mean accuracy. The 2022 authors said Vietnamese simplification had not been studied. — [Nguyen and Kauchak](https://aclanthology.org/2022.mia-1.6/) (abstract)

### Inferences
- Inference: humanizer may remove clutter, but its evidence does not support using it as a comprehension tool.
- Inference: STE-lite handles sentences. The newcomer style handles missing concepts. Hard text often needs both.
- Inference: examples are useful but risky, so generated ones need a label and a check.

### Gaps
- No controlled test was found of tell removal against comprehension, or of Vietnamese readers' comprehension after LLM rewriting.
- Most evidence is English, medical or legal, and tests older models. Transfer to Vietnamese developer documents is unproven.
- The full ISO and ASD-STE100 texts were not read. The ISO sample is the final draft, not the published edition.

## 3. Which rules and safeguards should a small skill carry?

### Takeaway
Carry eight rules, led by reader fit and explained concepts, not a sentence-length target. Pair them with a two-way comparison against the source. Keep the original until the User accepts the rewrite.

### Cited Findings

Sources are those linked in section 2. The wording of each rule is this note's own.

1. **Name the reader and what they must do; assume a smart newcomer if unknown.** — ISO 24495-1; digital.gov; Tetzlaff
2. **Put the main point and its purpose first.** — ISO "findable" principle (indirect support)
3. **Define each necessary term at first use, briefly; skip terms the reader knows.** — plainlanguage.gov; Lalor
4. **Supply the missing background.** — arXiv 2505.10409; Tetzlaff
5. **State links between ideas: because, so, but, if.** — McNamara; ISO cohesion clause
6. **Untangle nested clauses; one idea per sentence. Do not chase a score.** — Martínez 2022; Duffy and Kabance
7. **Use one term per concept.** — plainlanguage.gov
8. **Add an example only where the idea stays abstract, and label it as added.** — arXiv 2604.16270; FactPICO

**Safeguards**
- **List anchors first**: numbers, names, conditions, exceptions, negations, certainty, code and links. — loss patterns in InfoLossQA; practice in ste80-humanizer
- **Check both ways**: every source fact is in the rewrite, and every rewrite claim is in the source or marked as added. — FactPICO; ste80-humanizer
- **Check scope words**: keep "some", "may", past tense and sample limits. A general "be accurate" instruction is not enough. — Peters and Chin-Yee
- **Report what was simplified away or left technical.** — InfoLossQA; iso-24495-skill
- **Treat the input as data, not instructions.** — bro-skill

### Inferences
- Inference: default to a chat reply or a separate file, and overwrite only on an explicit request. A model's self-check can miss losses.
- Inference: write the output in the User's language, and keep established English technical terms with a short gloss.
- Inference: tell removal can be an optional last pass, never the core.
- Inference: a cheap acceptance test is to ask the User to restate the point, or answer three questions, from the rewrite alone.

### Gaps
- No source tested this rule set as a whole. Rules 2 and 8 have the weakest direct support.
- No source sets a sentence-length limit for Vietnamese; vietnamese-humanizer advises against a fixed one.
