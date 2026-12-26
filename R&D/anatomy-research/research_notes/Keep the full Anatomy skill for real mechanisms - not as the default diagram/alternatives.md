# Anatomy (wheresryan22/anatomy): alternatives and learning evidence

Read 2026-12-26, target commit `1482e84`. Sources: repo READMEs and SKILL.md files from shallow clones (last-commit dates below), GitHub pages for stars, Anthropic's blog, and research search results. Several research figures come from abstracts or secondary summaries; each says so.

## 1. Closest alternatives

### Takeaway
No alternative matches Anatomy's look plus its geometry audit. Visual Explainer (already vendored in this Harness) covers most explanation needs with a render check. `iso-explainer` and `iso-diagrams` are the closest isometric skills but have almost no adoption.

### Cited Findings

| Option | Figure type | Interactivity | Self-check | Dependencies | Hosts | License | Upkeep (last commit; stars, 2026-12-26) | Cost per figure |
|---|---|---|---|---|---|---|---|---|
| [Anatomy](https://github.com/wheresryan22/anatomy) | Isometric "machine" in SVG, WebGL, beta 3D | Pointer, keyboard, idle tour | Geometry audit, line check, headless Chrome shots | Node 20.10+, Chrome | Claude Code, Codex, OpenCode, Antigravity, MiniMax | MIT | 2026-10-18; 33,131 | Median 360k tokens, 29.5 min (self-reported, n=13/16) |
| [Visual Explainer](https://github.com/nicobailon/visual-explainer) | HTML page: diagrams, charts, reviews, slides, MP4 | Animation, comments on figure parts | Render then browser check with a contact sheet; eval method in repo | Node; playwright-core and Chrome for checks; ffmpeg for video | Claude Code, Codex, OpenCode, Antigravity, Pi, Cursor, MCP | MIT | 2026-11-25; 11.9k | not documented |
| [iso-explainer](https://github.com/actus7/iso-explainer) | Step-by-step isometric lesson from JSON, offline HTML of 420 to 530 KB; bundles the Anatomy kit for close-ups | Steps, zoom "inside", search | Validator and layout audit over viewports and themes | Node 18.17+; Playwright or Chrome/Edge | Claude Code, Codex, OpenCode, others via skills CLI, claude.ai zip | MIT | 2026-12-03; 4 | not documented |
| [iso-diagrams](https://github.com/danielgwilson/skills) | Isometric system and process maps, inline SVG | Hover evidence, walk player | `iso-check.mjs` for overlaps, hidden objects, crossings, then look | Node, a browser | "any agent that reads SKILL.md" (names Claude Code, Codex) | MIT | 2026-12-09; 1 | not documented |
| [isometric-motion](https://github.com/dzhng/skills/blob/main/skills/graphics/isometric-motion/SKILL.md) | Copy of Anatomy plus an abstract-concept example | As Anatomy | As Anatomy | As Anatomy | SKILL.md hosts | MIT | 2026-12-24; not read | not documented |
| [Claude inline visuals](https://claude.com/blog/claude-builds-visuals) | HTML charts and diagrams in chat, beta since 2026-03-12 | Yes | none documented | none | claude.ai, Cowork (2026-04-22); not a skill for the four hosts | Proprietary service | product feature | not documented; plan usage |
| [FossFLOW](https://www.npmjs.com/package/fossflow) / Isoflow | Isometric network diagrams, hand-edited React app | Editor | none (not an agent tool) | React | Browser | MIT per npm; one README says Unlicense | not checked | manual work |
| [three.js](https://github.com/mrdoob/three.js) | Any 3D scene | Full | none built in | three, a bundler or CDN | any agent that writes code | MIT | 2026-12-24; not read | not documented |
| [tldraw](https://github.com/tldraw/tldraw) | Canvas diagrams SDK | Editor | not checked | React | app library | tldraw license, not OSI | 2026-12-11; not read | not documented |

- **Claude inline visuals are temporary**; Artifacts are the form meant to be shared or downloaded. — [Anthropic](https://claude.com/blog/claude-builds-visuals) (2026-03-12)
- **Harness baseline**: a Visual Explainer snapshot (commit `916b212`, MIT) is already in `.agents/skills/visual-explainer`, without MCP, video or PPTX. — local file `D:/repos/harness-repos/base-harness-repo/.agents/skills/visual-explainer/SKILL.md`
- **This Harness also has** HyperFrames skills for video and `asset-design-3d-object` for Three.js models (session skill list, 2026-12-26).

### Inferences
- Inference: adopt Anatomy only for "show this mechanism as a physical object" requests. Keep Visual Explainer as the default.
- Inference: for architecture and flow, iso-explainer or iso-diagrams fit the content better than a machine metaphor, but their 1 to 4 stars mean we would maintain them ourselves.

### Gaps
- No head-to-head run on the same prompt. Token cost of the alternatives is not published.
- iso-diagrams and iso-explainer were read at SKILL.md head only; their checks were not run.

## 2. Do detailed or decorative figures help learning?

### Takeaway
Irrelevant interesting material hurts a little on average, and newer pooled estimates are smaller than older ones. Motion and interaction help modestly. No solid evidence shows that isometric drawing beats 2D for explaining software ideas.

### Cited Findings
- **Seductive details, 2020**: Sundararajan and Adesope, overall g = -0.33, 68 effect sizes (study count reported as 42 or 58 in secondary sources; 7,500+ students). — [article, not opened (503)](https://link.springer.com/article/10.1007/s10648-020-09522-4), [WSU news](https://news.wsu.edu/press-release/2020/03/19/seductive-details-inhibit-learning/) (2020-03-19); g read from secondary summaries such as [ECER abstract](https://eera-ecer.de/ecer-programmes/conference/31/contribution/65030)
- **Pictures alone**: a 2024 paper reports that the same meta-analysis found no significant overall effect from the mere presence of a pictorial seductive detail; the harm showed for audio or text-plus-picture formats. — [Frontiers 2024](https://www.frontiersin.org/journals/psychology/articles/10.3389/fpsyg.2024.1393113/full)
- **Rey 2012 (secondary, unverified)**: d = -0.30 recall, d = -0.48 transfer. — [ECER abstract](https://eera-ecer.de/ecer-programmes/conference/31/contribution/65030)
- **2026 multilevel meta-analysis**: 50 studies, 20,883 students; small significant negative effect (p = .018), Educ. Psychol. Rev., 2026-03-05, doi 10.1007/s10648-025-10099-z. — [EurekAlert](https://www.eurekalert.org/news-releases/1127304) (2026-05-07). The conference version gives g = -0.16 (177 effects; recall -0.17, comprehension -0.19, transfer -0.12). — [ResearchGate](https://www.researchgate.net/publication/401582464_Seductive_Details_Cognitive_Load_and_Learning_Outcomes_A_Multi-level_Meta-analysis_and_MASEM)
- **Animation vs static**: Berney and Bétrancourt 2016, g = 0.23 (95% CI 0.12 to 0.33), 61 studies; many comparisons showed no significant gain. — [ScienceDirect](https://www.sciencedirect.com/science/article/abs/pii/S0360131516301336)
- **Animation, older**: Höffler and Leutner 2007, d = 0.37; representational d = 0.40, larger than decorative. — [ScienceDirect](https://www.sciencedirect.com/science/article/abs/pii/S0959475207001077)
- **Learner control**: a meta-analysis found about g = 0.05 overall. — [J. Business and Psychology](https://doi.org/10.1007/s10869-016-9452-y) (2016; secondary summary)
- **Interactive video**: Ploetzner 2024, g = 0.52 for enhanced interaction features (cited secondhand, original not read; no primary link). — [search hit that surfaced it, source page not confirmed](https://link.springer.com/article/10.1007/s11251-024-09693-5)
- **3D vs other methods (anatomy teaching)**: Yammine and Violato 2015, factual d = 0.30 (CI 0.02 to 0.62), spatial d = 0.50 (CI 0.20 to 0.80), 2,226 participants. This is for spatial content. — [Anat. Sci. Educ.](https://anatomypubs.onlinelibrary.wiley.com/doi/10.1002/ase.1510)
- **Realism vs schematic**: mixed. A 2023 study found no overall superiority either way; shape distinctness and segmentation mattered, dimensionality and perspective played a minor role. — [ScienceDirect](https://www.sciencedirect.com/science/article/pii/S2949678023000090)
- **Isometric vs orthographic**: one small study (15 per group) found near-equal reconstruction accuracy, 47.16% vs 47.08%, p = .98. Drafting task, not concept learning. — [DLSU 2026](https://animorepository.dlsu.edu.ph/conf_shsrescon/2026/BoA_CLI/3/)

### Inferences
- Inference: Anatomy's screws, feet and label plates are detail that does not carry the concept. The coherence principle predicts a small cost, mainly in attention. The skill's rule "every creation is highly detailed" goes against it.
- Inference: its strengths (one model driving parts and readout, user-controlled state) match the better-supported features: representational motion.
- Inference: mapping an abstract software idea to an invented machine adds a translation step. No study of this was found.

### Gaps
- No study compares isometric and 2D figures for software or systems concepts.
- No study of this kind of generated figure.
- Springer and PMC pages answered 503 or a browser check, so several effect sizes are from secondary summaries. Verify them before quoting outside this study.
- No direct pooled estimate for interactive vs static diagrams.
