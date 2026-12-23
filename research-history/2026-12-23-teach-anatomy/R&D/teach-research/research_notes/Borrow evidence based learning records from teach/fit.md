# AI Hero /teach (mattpocock/skills) — Alternatives and adoption fit

Read 2026-12-23. Compared [AI Hero](https://www.aihero.dev/skills-teach), [teach at 6634aff](https://github.com/mattpocock/skills/blob/6634aff3416b6cd9cc6ac825ab68349096ff35eb/skills/productivity/teach/SKILL.md), [BaleSBH at 4355a6a](https://github.com/lxbachit03/bale-sb-harness/blob/4355a6a6b49945fa31765501ec8d4357e3c94d05/.agents/skills/lesson-path/SKILL.md) and [SDH at 6d3a287](https://github.com/lxbachit03/self-development-harness/blob/6d3a2878787bf73a90ce5ce2c5757b0617c439bc/docs-harness/INDEX.md). Dates apply to all observations below.

## 1. What would /teach add to saved lessons?

### Takeaway

Borrow the rule for choosing the next question from evidence of learning. The existing path already has goals, attempts, corrections and an application plan. A new conversation lacks an explicit way to distinguish prior exposure from a demonstrated skill.

### Cited Findings

- **Measured baseline.** On 2026-12-23, `git ls-files` returned 1,171 tracked entries with 42 direct `.agents/skills/*/SKILL.md` entries in [BaleSBH](https://github.com/lxbachit03/bale-sb-harness/tree/4355a6a6b49945fa31765501ec8d4357e3c94d05). [SDH](https://github.com/lxbachit03/self-development-harness/tree/6d3a2878787bf73a90ce5ce2c5757b0617c439bc) had 1,056 and 41 respectively. The skill counts exclude host mirrors.
- **Local practice.** [Lesson design](https://github.com/lxbachit03/bale-sb-harness/blob/4355a6a6b49945fa31765501ec8d4357e3c94d05/.agents/skills/lesson-path/references/lesson-design.md) covers six lenses, open scenarios, gap questions and a seven-day plan. [BaleSBH](https://github.com/lxbachit03/bale-sb-harness/blob/4355a6a6b49945fa31765501ec8d4357e3c94d05/.agents/skills/lesson-path/assets/lesson-page.html#L215-L223) and [SDH](https://github.com/lxbachit03/self-development-harness/blob/6d3a2878787bf73a90ce5ce2c5757b0617c439bc/.agents/skills/lesson-path/assets/lesson-page.html#L215-L223) try to save state in browser storage keyed by slug and revision. The [page](https://github.com/lxbachit03/bale-sb-harness/blob/4355a6a6b49945fa31765501ec8d4357e3c94d05/.agents/skills/lesson-path/assets/lesson-page.html#L482-L511) can use results, goal, time and prior knowledge to tailor the plan through Claude. [Offline answers](https://github.com/lxbachit03/bale-sb-harness/blob/4355a6a6b49945fa31765501ec8d4357e3c94d05/.agents/skills/lesson-path/assets/lesson-page.html#L261-L268) receive a self-check prompt.
- **The extra decision.** The [record format](https://github.com/mattpocock/skills/blob/6634aff3416b6cd9cc6ac825ab68349096ff35eb/skills/productivity/teach/LEARNING-RECORD-FORMAT.md) separates prior claims, demonstrated skill, corrected errors and revised goals. It excludes mere coverage. Evidence is optional and a later record can supersede an old one. The [skill](https://github.com/mattpocock/skills/blob/6634aff3416b6cd9cc6ac825ab68349096ff35eb/skills/productivity/teach/SKILL.md#L74-L99) consults these records and the mission to pick the next topic when the learner leaves it open.
- **Short alternatives.** [AI Hero](https://www.aihero.dev/skills-teach) recommends ordinary chat for a passing question. [wait-what](https://github.com/mattpocock/skills/blob/6634aff3416b6cd9cc6ac825ab68349096ff35eb/skills/productivity/wait-what/SKILL.md) rephrases the last response. [SDH English practice](https://github.com/lxbachit03/self-development-harness/blob/6d3a2878787bf73a90ce5ce2c5757b0617c439bc/docs-harness/BALE.json) requires one exercise with a visible rubric at the stated level and topic, then waits before grading.

### Inferences

- **Inference.** Retain the existing short practice and study routes. Ask for the learner’s goal only when it changes exercise choice. Distinguish a claimed prerequisite from a correct application when deciding whether to skip practice.

### Gaps

- Browser state does not establish that a new mentor session can read it. No retention benefit or cross-session transfer was measured.

## 2. Where would direct installation or use conflict?

### Takeaway

The major conflict is the workspace. A teaching directory owned by one mission would compete with the existing course hierarchy and source restrictions.

### Cited Findings

- **Files and data.** [AI Hero](https://www.aihero.dev/skills-teach) recommends a separate workspace. The [skill](https://github.com/mattpocock/skills/blob/6634aff3416b6cd9cc6ac825ab68349096ff35eb/skills/productivity/teach/SKILL.md) writes mission, preferences, sources, records, references, numbered HTML lessons and shared assets under the invocation directory. It encourages source discovery and community recommendations. Its [resource format](https://github.com/mattpocock/skills/blob/6634aff3416b6cd9cc6ac825ab68349096ff35eb/skills/productivity/teach/RESOURCES-FORMAT.md) also records gaps.
- **Local boundary.** [BaleSBH](https://github.com/lxbachit03/bale-sb-harness/blob/4355a6a6b49945fa31765501ec8d4357e3c94d05/.agents/skills/lesson-path/SKILL.md#L8-L57) treats the selected source as evidence, reads the mentor and chapter before tutoring, and leaves study files alone. [SDH INDEX](https://github.com/lxbachit03/self-development-harness/blob/6d3a2878787bf73a90ce5ce2c5757b0617c439bc/docs-harness/INDEX.md) owns the mentor lookup there. Its [skill](https://github.com/lxbachit03/self-development-harness/blob/6d3a2878787bf73a90ce5ce2c5757b0617c439bc/.agents/skills/lesson-path/SKILL.md) requires generated HTML from JSON and linked glossaries. The [domain contract](https://github.com/lxbachit03/self-development-harness/blob/6d3a2878787bf73a90ce5ce2c5757b0617c439bc/docs-harness/BALE.json) keeps private inputs local and excludes health and personal history from handoffs.
- **Activation and overhead.** The [skill header](https://github.com/mattpocock/skills/blob/6634aff3416b6cd9cc6ac825ab68349096ff35eb/skills/productivity/teach/SKILL.md#L1-L6) requests explicit invocation and contains a 61-character description measured on 2026-12-23. [Codex metadata](https://github.com/mattpocock/skills/blob/6634aff3416b6cd9cc6ac825ab68349096ff35eb/skills/productivity/teach/agents/openai.yaml) disables implicit invocation. The [repository](https://github.com/mattpocock/skills/blob/6634aff3416b6cd9cc6ac825ab68349096ff35eb/README.md#L25-L54) documents Claude Code and Codex plugins with automatic updates. The [AI Hero command](https://www.aihero.dev/skills-teach) uses a floating CLI version. [MIT terms](https://github.com/mattpocock/skills/blob/6634aff3416b6cd9cc6ac825ab68349096ff35eb/LICENSE) require notices in copies or substantial portions.
- **Startup.** The [teach directory](https://github.com/mattpocock/skills/tree/6634aff3416b6cd9cc6ac825ab68349096ff35eb/skills/productivity/teach) contains instructions, formats and host metadata. No startup hook, read interception, or instruction to rewrite agent rules or MCP settings appeared there. [Local authority](https://github.com/lxbachit03/bale-sb-harness/blob/4355a6a6b49945fa31765501ec8d4357e3c94d05/docs-harness/harness-constraints/0822-user-authority-operation-gate.md) governs any install or shared guidance change.

### Inferences

- **Inference.** On a case-insensitive Windows filesystem, `lessons/` could resolve to `Lessons/` at the Harness root. Direct use could mix files even without a name collision. Do not install or create a parallel teaching workspace for routine tutoring.
- **Inference.** Keep personal preferences and responses out of tracked materials. Avoid external searches based on private learner context. Keep any future review tied to the pinned version.

### Gaps

- OpenCode and Antigravity enforcement of manual invocation, Windows directory behavior here, installer side effects and startup token counts remain unverified. No installation or target execution occurred.

## 3. What would make the borrowed idea useful?

### Takeaway

Use a short, optional recap within the existing mentor conversation. The learner can supply it next time. No file, profile, service or background scheduler is needed.

### Cited Findings

- **Teaching order.** The [networking mentor](https://github.com/lxbachit03/self-development-harness/blob/6d3a2878787bf73a90ce5ce2c5757b0617c439bc/Lessons/computer-networking/MENTOR.md) starts from the endpoints, requests an explanation, then gives a hint and a transfer exercise. The [five-layer lesson](https://github.com/lxbachit03/self-development-harness/blob/6d3a2878787bf73a90ce5ce2c5757b0617c439bc/Lessons/computer-networking/01-network-fundamentals/05-five-layer-model/lesson-data.json#L78-L135) contrasts correct delivery with link-layer rejection after a changed bit.
- **Reveal timing.** [BaleSBH’s saved mentor](https://github.com/lxbachit03/bale-sb-harness/blob/4355a6a6b49945fa31765501ec8d4357e3c94d05/Lessons/visual-explainer/MENTOR.md) and the [page](https://github.com/lxbachit03/bale-sb-harness/blob/4355a6a6b49945fa31765501ec8d4357e3c94d05/.agents/skills/lesson-path/assets/lesson-page.html#L392-L426) allow the reveal on success or after two attempts. A new generic practice rule must preserve the chosen mentor’s timing.

### Inferences

- **Proposal.** If later authorized, add a study example to [Lesson Path](https://github.com/lxbachit03/bale-sb-harness/blob/4355a6a6b49945fa31765501ec8d4357e3c94d05/.agents/skills/lesson-path/SKILL.md#L23-L43). A learner predicts that IP handles a corrupted frame, then correctly explains the earlier link-layer discard. Summarize the observed correction and suggest an unseen variation. Omit raw answers and personal history.
- **Proposed check.** Compare current tutoring and the recap on the same chapter. With the recap, ask what a valid frame proves about application delivery. With only a claim of prior knowledge, request a demonstration first. Pass if the next prompt changes appropriately, the learner explains the transfer unaided, and no premature reveal, file write or external action occurs. Retain the current method if the recap adds no useful distinction.

### Gaps

- This is a proposed comparison. A delayed attempt would be needed to assess retention. No learner trial ran.
