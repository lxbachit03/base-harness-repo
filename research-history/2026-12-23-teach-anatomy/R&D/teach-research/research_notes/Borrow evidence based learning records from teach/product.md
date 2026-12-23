# Teach (mattpocock/skills): Product and architecture

Read 2026-12-23. All measurements use Git blobs at [6634aff](https://github.com/mattpocock/skills/tree/6634aff3416b6cd9cc6ac825ab68349096ff35eb/skills/productivity/teach). Compared [AI Hero](https://www.aihero.dev/skills-teach) with the [guide](https://github.com/mattpocock/skills/blob/6634aff3416b6cd9cc6ac825ab68349096ff35eb/docs/productivity/teach.md#L1-L20) and [instructions](https://github.com/mattpocock/skills/blob/6634aff3416b6cd9cc6ac825ab68349096ff35eb/skills/productivity/teach/SKILL.md#L1-L20). Static review only.

## 1. What survives between teaching sessions?

### Takeaway

Teach gives a coding agent a file-based teaching routine. Each invocation works in the active directory. The learner's objective and selected learning records guide the next lesson.

### Cited Findings

- **First session.** The [mission template](https://github.com/mattpocock/skills/blob/6634aff3416b6cd9cc6ac825ab68349096ff35eb/skills/productivity/teach/MISSION-FORMAT.md#L9-L31) asks for a practical outcome, observable success, constraints and exclusions. Each workspace has one mission. The [instructions](https://github.com/mattpocock/skills/blob/6634aff3416b6cd9cc6ac825ab68349096ff35eb/skills/productivity/teach/SKILL.md#L71-L89) require an interview if the goal is missing or unclear. Changes require confirmation and a learning record.
- **Sources.** The [resource template](https://github.com/mattpocock/skills/blob/6634aff3416b6cd9cc6ac825ab68349096ff35eb/skills/productivity/teach/RESOURCES-FORMAT.md#L25-L32) separates factual references from communities. Each entry explains its use. It tracks missing evidence, pruning and opt-outs. The [lesson rules](https://github.com/mattpocock/skills/blob/6634aff3416b6cd9cc6ac825ab68349096ff35eb/skills/productivity/teach/SKILL.md#L91-L99) restrict citations to URLs opened in the current session. A prior listing alone is insufficient.
- **Lesson.** The agent teaches prerequisites, then uses practice and rapid feedback. It can use a quiz, an in-browser task or a real-world action. It recommends a primary source. Judgment questions can lead to a community referral, subject to preference. [Lesson design](https://github.com/mattpocock/skills/blob/6634aff3416b6cd9cc6ac825ab68349096ff35eb/skills/productivity/teach/SKILL.md#L47-L61) and [practice](https://github.com/mattpocock/skills/blob/6634aff3416b6cd9cc6ac825ab68349096ff35eb/skills/productivity/teach/SKILL.md#L101-L122).
- **Return session.** A specific learner request takes precedence. Otherwise the agent reads records and chooses the next challenge against the mission. [Selection rule](https://github.com/mattpocock/skills/blob/6634aff3416b6cd9cc6ac825ab68349096ff35eb/skills/productivity/teach/SKILL.md#L81-L89). The [record format](https://github.com/mattpocock/skills/blob/6634aff3416b6cd9cc6ac825ab68349096ff35eb/skills/productivity/teach/LEARNING-RECORD-FORMAT.md#L17-L45) accepts demonstrated understanding, stated prior knowledge with depth, corrections and mission shifts. It excludes mere coverage and session logs. Evidence is optional. Contradictions link older records to replacements.

### Inferences

- **Inference.** A statement of prior knowledge can help choose an exercise. Before granting credit, distinguish a self-report from demonstrated performance and retain the evidence for later review.
- **Inference.** The current-session rule requires renewed source access. A private or offline course needs a way to identify locally checked passages and flag claims that still need checking.

### Gaps

- The selection rule specifies no scoring formula or required diagnostic. A fresh session depends on the agent retrieving the right records. No course was generated or resumed during this review.

## 2. Where does the guide differ from the shipped behavior?

### Takeaway

The guide describes teaching aims and user experiences. The shipped skill expresses them as instructions. Several attractive outcomes have no enforcement mechanism in the package.

### Cited Findings

- **Quiz behavior.** The [AI Hero page](https://www.aihero.dev/skills-teach), updated 2026-08-24, and [pinned FAQ](https://github.com/mattpocock/skills/blob/6634aff3416b6cd9cc6ac825ab68349096ff35eb/docs/productivity/teach.md#L65-L74) describe an answer-position bias and say the prompt omits position. As of 2026-12-23 the [shipped rule](https://github.com/mattpocock/skills/blob/6634aff3416b6cd9cc6ac825ab68349096ff35eb/skills/productivity/teach/SKILL.md#L105-L112) explicitly varies the correct slot and equalizes answer lengths. The [skill directory](https://github.com/mattpocock/skills/tree/6634aff3416b6cd9cc6ac825ab68349096ff35eb/skills/productivity/teach) contains no shuffler or quiz implementation.
- **Completion.** The [guide](https://github.com/mattpocock/skills/blob/6634aff3416b6cd9cc6ac825ab68349096ff35eb/docs/productivity/teach.md#L42-L46) reports a learner being pressed to finish a quiz. The [practice section](https://github.com/mattpocock/skills/blob/6634aff3416b6cd9cc6ac825ab68349096ff35eb/skills/productivity/teach/SKILL.md#L101-L112) permits multiple exercise types and supplies no mandatory pass condition.
- **Retention.** The [instructions](https://github.com/mattpocock/skills/blob/6634aff3416b6cd9cc6ac825ab68349096ff35eb/skills/productivity/teach/SKILL.md#L34-L45) recommend recall, spacing and interleaving in skills practice. The [FAQ](https://github.com/mattpocock/skills/blob/6634aff3416b6cd9cc6ac825ab68349096ff35eb/docs/productivity/teach.md#L70-L74) acknowledges missing placement assessment, scheduled reviews and reliable stopping criteria.
- **Portability.** A [lesson](https://github.com/mattpocock/skills/blob/6634aff3416b6cd9cc6ac825ab68349096ff35eb/skills/productivity/teach/SKILL.md#L47-L69) is described as a single HTML file. It must link a common stylesheet, reuse assets and link adjacent material. The [reference section](https://github.com/mattpocock/skills/blob/6634aff3416b6cd9cc6ac825ab68349096ff35eb/skills/productivity/teach/SKILL.md#L124-L142) asks for concise reusable pages and consistent terminology.

### Inferences

- **Inference.** Preserve exercises that require explanations or transfer. If using multiple choice, inspect actual answer distribution and scoring after any reordering.
- **Inference.** Treat a course directory as the portable unit. Copying a lesson alone may lose formatting, scripts and references. A first exercise and a delayed review would make the learning claims easier to check.

### Gaps

- The guide's user reports do not measure the current revision. No answer distribution, factual accuracy or delayed learning outcome was independently measured.

## 3. What does adopting the standalone skill load, install and write?

### Takeaway

The standalone directory supplies text and host metadata. Its execution depends on the agent's file and source access. Installing the complete plugin brings other skills into scope.

### Cited Findings

- **Scope and license.** The [article](https://www.aihero.dev/skills-teach) offers a targeted skills CLI command. The [repository](https://github.com/mattpocock/skills/blob/6634aff3416b6cd9cc6ac825ab68349096ff35eb/README.md#L25-L52) also describes updating Claude Code and Codex plugins. The [manifest](https://github.com/mattpocock/skills/blob/6634aff3416b6cd9cc6ac825ab68349096ff35eb/.claude-plugin/plugin.json#L21-L49) includes unrelated skills. The [editable installation guide](https://github.com/mattpocock/skills/blob/6634aff3416b6cd9cc6ac825ab68349096ff35eb/README.md#L89-L104) describes installer and commit pinning plus `skills-lock.json`. [MIT license](https://github.com/mattpocock/skills/blob/6634aff3416b6cd9cc6ac825ab68349096ff35eb/LICENSE#L1-L13).
- **Hosts.** [Skill frontmatter](https://github.com/mattpocock/skills/blob/6634aff3416b6cd9cc6ac825ab68349096ff35eb/skills/productivity/teach/SKILL.md#L1-L6) disables model invocation. [Codex policy](https://github.com/mattpocock/skills/blob/6634aff3416b6cd9cc6ac825ab68349096ff35eb/skills/productivity/teach/agents/openai.yaml#L1-L5) disables implicit use. OpenCode appears in the [README](https://github.com/mattpocock/skills/blob/6634aff3416b6cd9cc6ac825ab68349096ff35eb/README.md#L87-L95). The [installer matrix](https://github.com/vercel-labs/skills/blob/248fea646fa7fdc2ebee05b7c083550047bc884b/docs/agents.md#L9-L15) also lists Antigravity. Installer support alone gives no assurance of equivalent trigger behavior.
- **Context as of 2026-12-23.** The [standalone tree](https://github.com/mattpocock/skills/tree/6634aff3416b6cd9cc6ac825ab68349096ff35eb/skills/productivity/teach) contains 5 files totaling 16,035 bytes. [SKILL.md](https://github.com/mattpocock/skills/blob/6634aff3416b6cd9cc6ac825ab68349096ff35eb/skills/productivity/teach/SKILL.md#L1-L6) is 9,779 bytes, including a 61-character description. Counts use `git ls-tree -rl` and UTF-8 Git blob contents. The formats are linked resources. Reading existing [assets](https://github.com/mattpocock/skills/blob/6634aff3416b6cd9cc6ac825ab68349096ff35eb/skills/productivity/teach/SKILL.md#L63-L69) and [records](https://github.com/mattpocock/skills/blob/6634aff3416b6cd9cc6ac825ab68349096ff35eb/skills/productivity/teach/SKILL.md#L81-L89) adds variable cost.
- **Writes and data.** [Workspace paths](https://github.com/mattpocock/skills/blob/6634aff3416b6cd9cc6ac825ab68349096ff35eb/skills/productivity/teach/SKILL.md#L10-L20) include `MISSION.md`, `RESOURCES.md`, `NOTES.md`, `learning-records/*.md`, `lessons/*.html`, `reference/*.html` and `assets/*`. Format links alone resolve under the installed skill. [Opening a lesson by CLI](https://github.com/mattpocock/skills/blob/6634aff3416b6cd9cc6ac825ab68349096ff35eb/skills/productivity/teach/SKILL.md#L49-L59) is conditional. Source visits use the host. No bundled runtime, startup hook, Read/Grep interception, MCP configuration, instruction-file rewrite or automatic community submission appears in the standalone package.

### Inferences

- **Inference.** Running Teach at a shared repository root can mix private learning state with project files. Keep the useful decisions inside the established course boundary. Verify course-specific destinations before recording personal details.

### Gaps

- No host, installer or Windows file opener was exercised. Exact token costs, host discovery text, installer side effects and generated HTML network behavior remain unmeasured.
