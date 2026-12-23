# Anatomy (wheresryan22/anatomy): Product and architecture

Read 2026-12-23. All measurements use Git blobs at [1482e84](https://github.com/wheresryan22/anatomy/tree/1482e8469b0a9e0d8cc18ea2740a01423d29ae80). Compared the [README](https://github.com/wheresryan22/anatomy/blob/1482e8469b0a9e0d8cc18ea2740a01423d29ae80/README.md#L86-L96), [instructions](https://github.com/wheresryan22/anatomy/blob/1482e8469b0a9e0d8cc18ea2740a01423d29ae80/SKILL.md#L54-L77), [examples](https://github.com/wheresryan22/anatomy/tree/1482e8469b0a9e0d8cc18ea2740a01423d29ae80/examples) and implementation. Static review only.

## 1. What is the core workflow and which outputs are optional?

### Takeaway

Anatomy guides an agent through building a physical explanation of a mechanism. It includes drawing code, examples, verification tools and optional publishing tools. The agent still has to design the analogy, specify the model and write the figure.

### Cited Findings

- **Inputs.** The [workflow](https://github.com/wheresryan22/anatomy/blob/1482e8469b0a9e0d8cc18ea2740a01423d29ae80/SKILL.md#L54-L70) asks for real behavior, dimensions, thresholds and a clear mapping from motion to meaning. It favors a small shared model for caption, motion and readout. The agent plans parts and camera, computes geometry, paints in depth order and adds controls. The [limits](https://github.com/wheresryan22/anatomy/blob/1482e8469b0a9e0d8cc18ea2740a01423d29ae80/README.md#L306-L314) exclude general charting and precise maps.
- **Scope.** Even the smallest tier calls for 40–80 parts. The [author's estimates](https://github.com/wheresryan22/anatomy/blob/1482e8469b0a9e0d8cc18ea2740a01423d29ae80/SKILL.md#L58-L65), read 2026-12-23, allocate up to an hour for a Figure, 2–4 hours for a Hero and at least 6 hours for an Epic. Only the Epic requires an explicit choice under the skill's tier rules. These are self-reported budgets.
- **Core output.** The [Node path](https://github.com/wheresryan22/anatomy/blob/1482e8469b0a9e0d8cc18ea2740a01423d29ae80/SKILL.md#L81-L105) uses SVG and can emit either HTML with embedded JavaScript or a static SVG with styles. The React path copies the kit and splits server art from client motion. [WebGL](https://github.com/wheresryan22/anatomy/blob/1482e8469b0a9e0d8cc18ea2740a01423d29ae80/SKILL.md#L125-L143) adds effects between SVG layers. [Optional beta 3D](https://github.com/wheresryan22/anatomy/blob/1482e8469b0a9e0d8cc18ea2740a01423d29ae80/SKILL.md#L145-L160) reprojects moving geometry. Neither enhancement is necessary for the basic figure.
- **Print on request.** The [print workflow](https://github.com/wheresryan22/anatomy/blob/1482e8469b0a9e0d8cc18ea2740a01423d29ae80/SKILL.md#L162-L170) adds a pose and text specification. The [script](https://github.com/wheresryan22/anatomy/blob/1482e8469b0a9e0d8cc18ea2740a01423d29ae80/scripts/print.mjs#L229-L250) imports it as executable code, then writes sheet HTML and PDF, with optional PNG. Poster is the fallback format. [Existing PDFs at the destination are removed before printing](https://github.com/wheresryan22/anatomy/blob/1482e8469b0a9e0d8cc18ea2740a01423d29ae80/scripts/print.mjs#L197-L209).

### Inferences

- **Inference.** Use this pattern when changing an input reveals a meaningful consequence. A short lesson could ask the learner to predict an outcome, change the input and explain the result. Preserve the rigorous mapping without imposing a minimum part count.

### Gaps

- No duration, rendering performance or learning benefit was measured. A drawing audit cannot establish that an analogy or equation faithfully represents its subject.

## 2. What evidence is present in the committed outputs?

### Takeaway

The repository contains inspectable pages with real control logic. Its examples demonstrate how to keep visual and textual feedback consistent. Verification differs by example.

### Cited Findings

- **Inventory.** On 2026-12-23, `git ls-tree -rl` found 9 [example directories](https://github.com/wheresryan22/anatomy/tree/1482e8469b0a9e0d8cc18ea2740a01423d29ae80/examples), 16 HTML files including variants and 9 PDF files. The [main list](https://github.com/wheresryan22/anatomy/blob/1482e8469b0a9e0d8cc18ea2740a01423d29ae80/README.md#L232-L249) describes 8 figures, including 2 React examples without standalone builds. The additional [push-button](https://github.com/wheresryan22/anatomy/blob/1482e8469b0a9e0d8cc18ea2740a01423d29ae80/examples/push-button/build.mjs#L1-L12) appears in the [print instructions](https://github.com/wheresryan22/anatomy/blob/1482e8469b0a9e0d8cc18ea2740a01423d29ae80/SKILL.md#L164-L170).
- **Gauge.** The [build](https://github.com/wheresryan22/anatomy/blob/1482e8469b0a9e0d8cc18ea2740a01423d29ae80/examples/dial-indicator/build.mjs#L260-L275) embeds the kit and behavior. The [committed page](https://github.com/wheresryan22/anatomy/blob/1482e8469b0a9e0d8cc18ea2740a01423d29ae80/examples/dial-indicator/dial-indicator.html#L790-L829) defines blocks of heights 18, 14 and 10 pixels. The same plunger displacement sets needle rotation, displayed value and accessible value. [Keyboard and pointer handlers](https://github.com/wheresryan22/anatomy/blob/1482e8469b0a9e0d8cc18ea2740a01423d29ae80/examples/dial-indicator/dial-indicator.html#L830-L865) steer the carriage. Reduced motion disables the initial tour, while the plunger still has a damped response to input.
- **Wave tank.** The [model](https://github.com/wheresryan22/anatomy/blob/1482e8469b0a9e0d8cc18ea2740a01423d29ae80/examples/ripple-tank/model.mjs#L1-L38) derives wavelength and speed from frequency and fluid constants. The [build](https://github.com/wheresryan22/anatomy/blob/1482e8469b0a9e0d8cc18ea2740a01423d29ae80/examples/ripple-tank/build.mjs#L531-L557) embeds the model and layers canvases among SVG planes. The [committed page](https://github.com/wheresryan22/anatomy/blob/1482e8469b0a9e0d8cc18ea2740a01423d29ae80/examples/ripple-tank/ripple-tank.html#L1603-L1629) draws crest and node paths if effects are unavailable. Its [readout uses the model](https://github.com/wheresryan22/anatomy/blob/1482e8469b0a9e0d8cc18ea2740a01423d29ae80/examples/ripple-tank/ripple-tank.html#L1675-L1684).
- **Verification boundary.** The [review instructions](https://github.com/wheresryan22/anatomy/blob/1482e8469b0a9e0d8cc18ea2740a01423d29ae80/SKILL.md#L71-L77) demand mobile, desktop and motion captures, light and dark inspection, line checks and geometry checks for round parts or pipework. The [gauge has cylinders](https://github.com/wheresryan22/anatomy/blob/1482e8469b0a9e0d8cc18ea2740a01423d29ae80/examples/dial-indicator/build.mjs#L134-L149), yet the [build](https://github.com/wheresryan22/anatomy/blob/1482e8469b0a9e0d8cc18ea2740a01423d29ae80/examples/dial-indicator/build.mjs#L1-L9) handles only the light-theme flag and contains no geometry audit call. The [engine build](https://github.com/wheresryan22/anatomy/blob/1482e8469b0a9e0d8cc18ea2740a01423d29ae80/examples/raptor-engine/build.mjs#L932-L939) explicitly calls the [flag-controlled audit](https://github.com/wheresryan22/anatomy/blob/1482e8469b0a9e0d8cc18ea2740a01423d29ae80/kit/audit.mjs#L1902-L1911).

### Inferences

- **Inference.** Require evidence that the selected check actually ran. A successful build alone cannot establish a clean geometry audit. Compare predicted and observed values separately, including boundary cases, keyboard input and motion preferences.

### Gaps

- No target script ran. HTML was inspected as text and PDFs counted by path. Visual quality, accessibility, actual audit output and correctness of the physics remain unverified.

## 3. What do installation and local verification require?

### Takeaway

The project describes broad host coverage and broad automatic triggering. Its core kit uses Node built-ins. Full verification adds browser processes, file writes and a local debugging port.

### Cited Findings

- **Hosts.** The [README](https://github.com/wheresryan22/anatomy/blob/1482e8469b0a9e0d8cc18ea2740a01423d29ae80/README.md#L191-L199) and [metadata](https://github.com/wheresryan22/anatomy/blob/1482e8469b0a9e0d8cc18ea2740a01423d29ae80/SKILL.md#L1-L8) cover Claude Code, OpenCode, Antigravity, Codex and MiniMax Code. The project documents `$anatomy` in Codex and `/anatomy` elsewhere. It advertises implicit use for ordinary explainer requests. [Codex metadata](https://github.com/wheresryan22/anatomy/blob/1482e8469b0a9e0d8cc18ea2740a01423d29ae80/agents/openai.yaml#L1-L3) supplies display text. No startup hook, Read/Grep replacement, rule-file edit or MCP configuration appears in the [tracked package](https://github.com/wheresryan22/anatomy/tree/1482e8469b0a9e0d8cc18ea2740a01423d29ae80). [MIT license](https://github.com/wheresryan22/anatomy/blob/1482e8469b0a9e0d8cc18ea2740a01423d29ae80/LICENSE#L1-L13).
- **Installation.** The [project's install table](https://github.com/wheresryan22/anatomy/blob/1482e8469b0a9e0d8cc18ea2740a01423d29ae80/README.md#L100-L125) and [installer matrix](https://github.com/vercel-labs/skills/blob/248fea646fa7fdc2ebee05b7c083550047bc884b/docs/agents.md#L9-L15) agree on project folders for the four Harness hosts. Their global paths differ for OpenCode and Antigravity. The installer also distinguishes Antigravity CLI.
- **Size on 2026-12-23.** The [tracked tree](https://github.com/wheresryan22/anatomy/tree/1482e8469b0a9e0d8cc18ea2740a01423d29ae80) has 173 files totaling 27,648,351 uncompressed bytes, measured with `git ls-tree -rl`. Installed size was not measured. The [README estimate](https://github.com/wheresryan22/anatomy/blob/1482e8469b0a9e0d8cc18ea2740a01423d29ae80/README.md#L123-L125) of about 10 MB is self-reported. [SKILL.md](https://github.com/wheresryan22/anatomy/blob/1482e8469b0a9e0d8cc18ea2740a01423d29ae80/SKILL.md#L1-L8) spans 33,589 bytes with a 1,018-character description. The [10 guides](https://github.com/wheresryan22/anatomy/blob/1482e8469b0a9e0d8cc18ea2740a01423d29ae80/SKILL.md#L172-L185) total 310,151 bytes. It calls for [a nearby example](https://github.com/wheresryan22/anatomy/blob/1482e8469b0a9e0d8cc18ea2740a01423d29ae80/SKILL.md#L12-L16) and the craft guide before designing. Additional reads depend on the output.
- **Dependencies.** [Requirements](https://github.com/wheresryan22/anatomy/blob/1482e8469b0a9e0d8cc18ea2740a01423d29ae80/README.md#L297-L304) specify Node.js 20.10+, Chrome or Chromium for checks and React 18+ only for React outputs. The [capture helper](https://github.com/wheresryan22/anatomy/blob/1482e8469b0a9e0d8cc18ea2740a01423d29ae80/scripts/capture.mjs#L1-L13) retries with experimental WebSocket support. It checks [Windows browser paths](https://github.com/wheresryan22/anatomy/blob/1482e8469b0a9e0d8cc18ea2740a01423d29ae80/scripts/capture.mjs#L76-L105), creates a [temporary profile and local debugging port](https://github.com/wheresryan22/anatomy/blob/1482e8469b0a9e0d8cc18ea2740a01423d29ae80/scripts/capture.mjs#L118-L147) and [writes screenshots](https://github.com/wheresryan22/anatomy/blob/1482e8469b0a9e0d8cc18ea2740a01423d29ae80/scripts/capture.mjs#L235-L238). It accepts remote URLs as well as files. The [README](https://github.com/wheresryan22/anatomy/blob/1482e8469b0a9e0d8cc18ea2740a01423d29ae80/README.md#L166-L187) discusses Codex permissions separately.

### Inferences

- **Inference.** Avoid automatic routing of routine lesson diagrams to this workflow. Keep browser checks local and isolated. Preserve host restrictions and report unavailable checks instead of changing global configuration.

### Gaps

- Exact token loads, agent discovery, Windows behavior and browser availability were not tested. File sizes measure source volume only.

## 4. When can data leave the machine?

### Takeaway

The local gauge build writes a file. Gallery publishing is a separate, explicitly requested operation with materially wider effects. Even a submission preview can contact GitHub.

### Cited Findings

- **Local versus gallery.** The [gauge build](https://github.com/wheresryan22/anatomy/blob/1482e8469b0a9e0d8cc18ea2740a01423d29ae80/examples/dial-indicator/build.mjs#L260-L275) writes HTML beside itself. The [gallery guide](https://github.com/wheresryan22/anatomy/blob/1482e8469b0a9e0d8cc18ea2740a01423d29ae80/references/publish.md#L3-L30) asks for explicit consent and accepts standalone HTML figures. It describes preparing source locally without submitting.
- **Preparation.** The [publishing helper](https://github.com/wheresryan22/anatomy/blob/1482e8469b0a9e0d8cc18ea2740a01423d29ae80/scripts/publish.mjs#L185-L235) can create a Windows junction, run figure builds, capture a preview and write metadata. Fields include the prompt, author, model and optional usage data. [Session measurement](https://github.com/wheresryan22/anatomy/blob/1482e8469b0a9e0d8cc18ea2740a01423d29ae80/scripts/session.mjs#L86-L101) uses a Claude session identifier.
- **Submission.** The [dry-run return](https://github.com/wheresryan22/anatomy/blob/1482e8469b0a9e0d8cc18ea2740a01423d29ae80/scripts/publish.mjs#L273-L293) follows GitHub account and permission queries and possible usage measurement. The [actual submission plan](https://github.com/wheresryan22/anatomy/blob/1482e8469b0a9e0d8cc18ea2740a01423d29ae80/scripts/publish.mjs#L245-L260) can fork, configure Git authentication, reset a branch, commit, force-push and open a pull request. The [pull request body](https://github.com/wheresryan22/anatomy/blob/1482e8469b0a9e0d8cc18ea2740a01423d29ae80/scripts/publish.mjs#L300-L310) includes the prompt.

### Inferences

- **Inference.** Exclude the publishing path from any local teaching adaptation. Keep personal prompts, learner state and session metadata out of shared examples.

### Gaps

- No external submission or dry run was attempted. Generated figures can add their own network behavior. The reviewed examples cannot guarantee offline operation of future pages.
