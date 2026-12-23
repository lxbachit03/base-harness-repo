# Anatomy (wheresryan22/anatomy) — Alternatives and adoption fit

Read 2026-12-23. Compared [Anatomy at 1482e84](https://github.com/wheresryan22/anatomy/blob/1482e8469b0a9e0d8cc18ea2740a01423d29ae80/SKILL.md), [BaleSBH at 4355a6a](https://github.com/lxbachit03/bale-sb-harness/blob/4355a6a6b49945fa31765501ec8d4357e3c94d05/.agents/skills/visual-explainer/SKILL.md) and [SDH at 6d3a287](https://github.com/lxbachit03/self-development-harness/blob/6d3a2878787bf73a90ce5ce2c5757b0617c439bc/.agents/skills/lesson-path/SKILL.md). Dates apply to all observations below.

## 1. Which explanations benefit from a physical mechanism?

### Takeaway

Borrow the model and accessibility checks. Reserve a full isometric illustration for a question about a physical mechanism where shape, movement or occlusion changes what the learner can explain. A protocol trace already has a closer local representation.

### Cited Findings

- **Measured baseline.** On 2026-12-23, `git ls-files` returned 1,171 tracked entries with 42 direct `.agents/skills/*/SKILL.md` entries in [BaleSBH](https://github.com/lxbachit03/bale-sb-harness/tree/4355a6a6b49945fa31765501ec8d4357e3c94d05). [SDH](https://github.com/lxbachit03/self-development-harness/tree/6d3a2878787bf73a90ce5ce2c5757b0617c439bc) had 1,056 and 41 respectively. The skill counts exclude host mirrors.
- **Standalone alternative.** [BaleSBH Visual Explainer](https://github.com/lxbachit03/bale-sb-harness/blob/4355a6a6b49945fa31765501ec8d4357e3c94d05/.agents/skills/visual-explainer/SKILL.md) supports trusted inline SVG and local assets. Its [motion reference](https://github.com/lxbachit03/bale-sb-harness/blob/4355a6a6b49945fa31765501ec8d4357e3c94d05/.agents/skills/visual-explainer/references/motion.md#L5-L18) offers a manual stepper with a caption explaining each event and its cause. Its standalone route excludes external assets and executable models.
- **Teaching alternative.** Both [BaleSBH](https://github.com/lxbachit03/bale-sb-harness/blob/4355a6a6b49945fa31765501ec8d4357e3c94d05/.agents/skills/lesson-path/scripts/build_page.py#L106-L121) and [SDH](https://github.com/lxbachit03/self-development-harness/blob/6d3a2878787bf73a90ce5ce2c5757b0617c439bc/.agents/skills/lesson-path/scripts/build_page.py#L105-L120) validate four kinds of answer visual. Use `flow` for order, `compare` for alternatives, `simulate` for discrete conditions and `packet-journey` for the specified layered example. [Lesson Path](https://github.com/lxbachit03/bale-sb-harness/blob/4355a6a6b49945fa31765501ec8d4357e3c94d05/.agents/skills/lesson-path/SKILL.md#L103-L162) requires citations, a prediction before playback and a controlled retry for a dynamic process.
- **Specialist alternative.** [Anatomy](https://github.com/wheresryan22/anatomy/blob/1482e8469b0a9e0d8cc18ea2740a01423d29ae80/SKILL.md#L28-L70) maps a concept to the workings of a physical object. Even its smallest tier specifies 40–80 parts. Its [motion guide](https://github.com/wheresryan22/anatomy/blob/1482e8469b0a9e0d8cc18ea2740a01423d29ae80/references/motion.md#L5-L24) ties phase and number to the same model instant. It separates visual updates from accessible state announcements. It also prescribes an idle tour.
- **Existing case.** The [SDH networking lesson](https://github.com/lxbachit03/self-development-harness/blob/6d3a2878787bf73a90ce5ce2c5757b0617c439bc/Lessons/computer-networking/01-network-fundamentals/05-five-layer-model/lesson-data.json#L78-L135) asks where a corrupted frame stops. Its [template](https://github.com/lxbachit03/self-development-harness/blob/6d3a2878787bf73a90ce5ce2c5757b0617c439bc/.agents/skills/lesson-path/assets/lesson-page.html#L284-L345) derives the highlighted layer, changed byte and rejection message from the current step and fault selection. Retry sends a fresh intact frame.

### Inferences

- **Inference.** Use a manual sequence for protocol order. For a physical question such as how a dial indicator converts displacement into a reading, [Anatomy’s dial example](https://github.com/wheresryan22/anatomy/tree/1482e8469b0a9e0d8cc18ea2740a01423d29ae80/examples/dial-indicator) is a closer design reference. Complexity alone cannot establish better understanding.
- **Inference.** Keep idle animation off for prediction tasks. An automatic demonstration could give away the answer. Preserve user control even after the answer unlocks.

### Gaps

- The examples and code establish design intent. They provide no local comparison of comprehension, rendering time or accessibility in actual use.

## 2. Can the existing builders accept Anatomy directly?

### Takeaway

The lesson data schema does not accept a free-form Anatomy scene. Installing a skill would still leave two different rendering paths to maintain.

### Cited Findings

- **Different builders.** [BaleSBH’s builder](https://github.com/lxbachit03/bale-sb-harness/blob/4355a6a6b49945fa31765501ec8d4357e3c94d05/.agents/skills/lesson-path/scripts/build_page.py#L164-L180) calls [a Node adapter](https://github.com/lxbachit03/bale-sb-harness/blob/4355a6a6b49945fa31765501ec8d4357e3c94d05/.agents/skills/lesson-path/scripts/render_lesson.mjs) that injects a chart and sets `models: false`. [SDH’s builder](https://github.com/lxbachit03/self-development-harness/blob/6d3a2878787bf73a90ce5ce2c5757b0617c439bc/.agents/skills/lesson-path/scripts/build_page.py#L163-L199) writes the escaped data into the template in Python. Its [catalog](https://github.com/lxbachit03/self-development-harness/tree/6d3a2878787bf73a90ce5ce2c5757b0617c439bc/.agents/skills) lacks a local Visual Explainer skill. The SDH lookup for that name failed.
- **Write surface.** [Anatomy](https://github.com/wheresryan22/anatomy/blob/1482e8469b0a9e0d8cc18ea2740a01423d29ae80/SKILL.md) calls for executable build scripts, generated HTML or SVG, or a copied kit in a React project. Its [checks](https://github.com/wheresryan22/anatomy/blob/1482e8469b0a9e0d8cc18ea2740a01423d29ae80/references/verify.md) create browser captures. The [gallery workflow](https://github.com/wheresryan22/anatomy/blob/1482e8469b0a9e0d8cc18ea2740a01423d29ae80/references/publish.md#L1-L29) is optional. It can use Claude session usage data and, on approval, copy source, commit, push and open a pull request. [SDH privacy](https://github.com/lxbachit03/self-development-harness/blob/6d3a2878787bf73a90ce5ce2c5757b0617c439bc/docs-harness/BALE.json) keeps private inputs local.
- **Host and context.** The [header](https://github.com/wheresryan22/anatomy/blob/1482e8469b0a9e0d8cc18ea2740a01423d29ae80/SKILL.md#L1-L8) has a 1,018-character description measured on 2026-12-23 and specifies Node.js 20.10 or newer. The [README](https://github.com/wheresryan22/anatomy/blob/1482e8469b0a9e0d8cc18ea2740a01423d29ae80/README.md#L151-L199) claims implicit discovery on Claude Code, Antigravity, OpenCode and Codex. Codex uses `$anatomy` while the others use `/anatomy`. The author describes potential Codex sandbox limitations and [Windows Chrome discovery](https://github.com/wheresryan22/anatomy/blob/1482e8469b0a9e0d8cc18ea2740a01423d29ae80/README.md#L298-L305).
- **Routing and governance.** The [tree](https://github.com/wheresryan22/anatomy/tree/1482e8469b0a9e0d8cc18ea2740a01423d29ae80) and [workflow](https://github.com/wheresryan22/anatomy/blob/1482e8469b0a9e0d8cc18ea2740a01423d29ae80/SKILL.md) show no required startup hook, read interception or direct edits to Harness agent rules or MCP settings. The [install options](https://github.com/wheresryan22/anatomy/blob/1482e8469b0a9e0d8cc18ea2740a01423d29ae80/README.md#L101-L143) include project and global skill directories. The [MIT license](https://github.com/wheresryan22/anatomy/blob/1482e8469b0a9e0d8cc18ea2740a01423d29ae80/LICENSE) requires notices when copying substantial portions. [Harness authority](https://github.com/lxbachit03/bale-sb-harness/blob/4355a6a6b49945fa31765501ec8d4357e3c94d05/docs-harness/harness-constraints/0822-user-authority-operation-gate.md) applies independently.

### Inferences

- **Inference.** Broad diagram triggers could compete with local routing. Keep lesson input data-only. Leave the installer, executable kit, browser scripts, gallery and changes to host permissions outside the proposed borrowing.
- **Inference.** The adapter switch limits model execution in the kit. It is insufficient as a general-purpose sandbox for arbitrary HTML or JavaScript. Keep source-provided code outside the renderer.

### Gaps

- Runtime compatibility, actual installer changes, Windows browser behavior, host token overhead and network traffic were not measured. No installation or target execution occurred.

## 3. What would justify an integration?

### Takeaway

Start with the existing packet example as a control. Require an observable gain before adding a renderer or changing the lesson schema.

### Cited Findings

- **Current controls.** [The template](https://github.com/lxbachit03/bale-sb-harness/blob/4355a6a6b49945fa31765501ec8d4357e3c94d05/.agents/skills/lesson-path/assets/lesson-page.html#L284-L345) shows the first changed bit, stops before IP after a failed frame check, and exposes step, pause and retry controls. [The answer gate](https://github.com/lxbachit03/bale-sb-harness/blob/4355a6a6b49945fa31765501ec8d4357e3c94d05/.agents/skills/lesson-path/assets/lesson-page.html#L392-L426) shows the diagram only after a permitted reveal.
- **Transferable checks.** [Anatomy’s motion guide](https://github.com/wheresryan22/anatomy/blob/1482e8469b0a9e0d8cc18ea2740a01423d29ae80/references/motion.md#L5-L24) keeps interaction available under reduced motion and limits screen-reader updates to meaningful changes. Its [verification guide](https://github.com/wheresryan22/anatomy/blob/1482e8469b0a9e0d8cc18ea2740a01423d29ae80/references/verify.md) reviews states beyond the opening pose.

### Inferences

- **Proposal.** If authorized later, add a review example to [Lesson Path’s illustration guidance](https://github.com/lxbachit03/bale-sb-harness/blob/4355a6a6b49945fa31765501ec8d4357e3c94d05/.agents/skills/lesson-path/SKILL.md#L103-L162). Pause on the changed byte. Verify that the text, highlight and accessible description all indicate the same receiving layer. Advance to rejection, rewind, then compare an intact retry. Preserve the current source assumptions and the learner’s control.
- **Proposed check.** Compare against the unmodified diagram with the same prompt. Pass only if the learner can identify where the bit changes, where rejection occurs and why IP receives nothing. Require consistent state after stepping and retrying, usable keyboard controls, offline narrow and desktop layouts, reduced motion and no early reveal. If the control already meets these criteria, keep it. Consider an isolated standalone trial only when a spatial question remains unresolved.

### Gaps

- No replay, accessibility audit, rendering benchmark or learner study ran. The proposal does not claim the current diagram has a defect.
