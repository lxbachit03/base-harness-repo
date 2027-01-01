# Creating 3D assets for web pages: approaches other than scripting or hand-modelling in Blender (state: December 2026)

Reading notes for the writer:
- All pages were read on 2026-12-25. "Undated" means that the page showed no date.
- Labels: **[vendor]** = self-reported by a company that sells the thing. **[vendor test]** = a comparison run by an interested party. **[search excerpt]** = seen only in a search-result summary, because the page itself was not opened or refused the fetch. Treat search excerpts as weaker evidence.
- Pages were read through a tool that summarises them, so check exact wording and numbers at the source before quoting.
- Baseline for comparison: Python script in Blender, Cycles bake, `.glb`, Three.js. Hardware: RTX 3060 12 GB class.

## 1. AI image/text-to-3D: which models lead, and what are their faults?

### Takeaway
The commercial leaders in late 2026 are Tripo (3.1 / P2.0), Meshy (7.5), Rodin Gen-2.5 and Tencent Hy3D 3.6; the usable open-weight choices for a 12 GB card are TRELLIS.2 and Pixal3D in quantised ComfyUI form. All give a fast, good-looking shape. The independent evidence says that topology, UVs and part separation are still the weak points, so output is a blockout, a background prop or a bake source, not a finished hero asset.

### Cited Findings

**Comparison table (hosted services)**

| Service, version, date | Mesh and polygons | PBR | Formats | Price | Commercial licence |
|---|---|---|---|---|---|
| Tripo P2.0 (21 Sep 2026) | Native quads up to 25,000 faces, triangles up to 50,000 | Yes: metallic, roughness, normal | GLB (triangles), FBX (quads) | Pro about $20/month, 3,000 credits | Paid plans only |
| Meshy 7.5 (current `latest` in API docs) | Not stated per model; remesh and low-poly add-on exist | Yes, 2K to 8K textures | FBX, OBJ, USDZ, GLB, STL, BLEND, 3MF | 20 credits mesh, 30 textured; Pro 1,000 credits/month | Free = CC BY 4.0; paid = customer owned |
| Rodin Gen-2.5 (Hyper3D, 2026) | Quads 4K to 200K; triangles 2K to 2M | Yes | GLB, USDZ, FBX, OBJ, STL | $0.40 per generation on fal.ai; Creator $30/month | Paid plans have broader rights; read the terms |
| Tencent Hy3D 3.6 (27 Nov 2026) | 1,000 to 2,000,000 faces, default 2M | Optional | OBJ, GLB, STL, USDZ, FBX | $0.50 to $1.50 per generation | API only, Tencent Cloud terms |

Sources for the table:
- Tripo P2.0 launch date and "no independent like-for-like benchmark" for its claims — [search excerpt, RuntimeWire](https://runtimewire.com/article/tripo-ai-p2-native-quad-meshes-3d-generation). Face caps, PBR maps, and quad output returned as FBX rather than GLB — [ComfyUI Tripo P2 docs, undated](https://docs.comfy.org/tutorials/partner-nodes/tripo/tripo-p2)
- Tripo plans: Free $0 / 200 credits, non-commercial; Pro $20 / 3,000 credits; Max $90; Team $110 per user — [CostBench, aggregator, checked Oct to Nov 2026](https://www.costbench.com/software/ai-3d-generation/tripo-ai/). The official pricing page refused the fetch; other trackers give different Pro prices.
- Meshy API credits, model list, retirements (`meshy-7` generation retires 31 Dec 2026, `meshy-6` on 28 Jan 2027). API needs Pro or higher — [Meshy API pricing, undated, vendor](https://docs.meshy.ai/en/api/pricing)
- Meshy plans, formats and licence — [Meshy pricing, undated, shown in VND with a Christmas promo](https://www.meshy.ai/pricing). Pro at $20/month — [StraySpark, 23 Apr 2026](https://www.strayspark.studio/blog/generative-3d-tools-comparison-meshy-rodin-tripo-csm-2026)
- Rodin tiers, formats, $0.40 price (+$0.80 for HighPack) — [fal.ai model page, undated](https://fal.ai/models/fal-ai/hyper3d/rodin/v2.5/llms.txt). Creator $30, Business $120 per month — [Hyper3D pricing, undated, holiday offer shown](https://hyper3d.ai/pricing)
- Hy3D 3.6 date, API-only status, prices, face range, formats, and "no independent benchmark yet" — [i-SCOOP, on the 27 Nov 2026 release](https://www.i-scoop.eu/tencent-hy3d-3-6/)

**Comparison table (open weights, local use)**

| Model | Licence | GPU memory | Output | Notes |
|---|---|---|---|---|
| TRELLIS.2-4B (Microsoft, paper Dec 2025) | MIT (dependencies differ) | Official: 24 GB minimum, Linux | GLB with base colour, roughness, metallic, opacity | Official example decimates to 1,000,000 faces with a 4096 texture |
| Pixal3D (Tsinghua + Tencent ARC, SIGGRAPH 2026) | MIT text in LICENSE file | Low-VRAM mode at 1024 | As TRELLIS.2, on which it is built | Aligns the result to the input image pixels |
| Hunyuan3D-2.1 (13 Jun 2025) | Tencent community licence | 10 GB shape, 21 GB texture, 29 GB both | PBR | Not licensed for EU, UK, South Korea |
| SAM 3D Objects (Meta, 19 Nov 2025) | SAM License | 32 GB minimum, Linux | Gaussian splat PLY in the example | Made for objects in cluttered real photos |
| Stable Fast 3D / SPAR3D (Stability AI, 2024 / Jan 2025) | Free under $1M annual revenue | Not found | Mesh | No newer Stability 3D model found |

Sources for the table:
- [TRELLIS.2 repository](https://github.com/microsoft/TRELLIS.2). nvdiffrast and nvdiffrec carry separate NVIDIA licences, which must be checked for commercial use.
- [Pixal3D LICENSE](https://huggingface.co/TencentARC/Pixal3D/raw/main/LICENSE). Disagreement: the model card metadata labels the licence "other", but the file itself is the standard MIT text — [search excerpt, model card](https://huggingface.co/TencentARC/Pixal3D)
- [Hunyuan3D-2.1 repository](https://github.com/Tencent-Hunyuan/Hunyuan3D-2.1); [Hunyuan3D-2.1 licence](https://huggingface.co/tencent/Hunyuan3D-2.1/raw/main/LICENSE)
- [SAM 3D setup](https://github.com/facebookresearch/sam-3d-objects/blob/main/doc/setup.md); [SAM 3D repository](https://github.com/facebookresearch/sam-3d-objects); [SAM License, 19 Nov 2025](https://github.com/facebookresearch/sam-3d-objects/blob/main/LICENSE): royalty-free, no non-commercial clause seen, bars military and sanctioned use
- [Stable Fast 3D announcement](https://stability.ai/news/introducing-stable-fast-3d) [search excerpt]

**Running locally on 12 GB**
- ComfyUI supports TRELLIS.2 and Pixal3D natively with int8 checkpoints, and then remeshes, decimates, unwraps and bakes base colour, normal and AO — [ComfyUI docs, undated](https://docs.comfy.org/tutorials/3d/trellis2)
- One user workflow reports an RTX 3060 12 GB peak of 10.6 GB for TRELLIS.2 (10.5 GB for Pixal3D) and about 5.5 minutes per model — [search excerpt, Civitai; page refused the fetch](https://civitai.com/models/3050458). This is one user report and it conflicts with Microsoft's 24 GB figure, which is for the unquantised code.
- A third-party guide suggests 1024³ as a starting point on a 3060 12 GB, and states that this is not a measured result — [trellis2.app, updated 20 Dec 2026, not affiliated with Microsoft](https://trellis2.app/blog/trellis-2-low-vram)

**Licence and regional limits**
- Hunyuan3D-2.1: the territory excludes the EU, UK and South Korea, and section 5(c) also bars use or distribution of *outputs* outside the territory. A product with over 1M monthly users needs a separate licence. The use policy asks for machine-generated content to be labelled — [licence text](https://huggingface.co/tencent/Hunyuan3D-2.1/raw/main/LICENSE)
- The same exclusion is reported for 2.0 and Omni; the 3.6 weights were not released, so the paid API is the route for Europe — [i-SCOOP](https://www.i-scoop.eu/tencent-hy3d-3-6/)

**What tests say about faults**
- UFO 3D test (one fabric backpack, four photos, checked in wireframe, clay and UV-checker views): Meshy 7, Tripo 3.1, Hunyuan V3 and Rodin V2 all returned merged geometry with no logical parts and no usable UV layout. Raw output was 1M to 3M polygons. Meshy's 30K version showed shading artefacts. It judged AI output suitable for concepts, background props and blockout, and unsuitable for configurators, AR and exact product matching — [UFO 3D, undated; a modelling service, so it has an interest in this result](https://ufo3d.com/ai-3d-model-generators-tested/)
- Meshy employee's test (Apr to May 2026; Meshy 6, Tripo 3.1, Rodin Gen-2.5; blind votes): Tripo beat Rodin on untextured shape (77.9% single view), Rodin beat Meshy (55.7%), Meshy beat Rodin on textured output (83.9%). Median time 88 to 195 s; cost $0.18 to $0.25 per call. It admits that Meshy 6 had merged parts and holes, and it reports wrong finger counts for Rodin. More faces did not predict better geometry. Retopology effort was not tested — [HackerNoon, 3 Jun 2026, vendor test](https://hackernoon.com/how-i-stress-tested-3-ai-3d-generators-on-the-same-inputs-what-the-numbers-actually-show)
- StraySpark test (Apr 2026, eight prompts; Meshy 5, Rodin Gen-2, Tripo P1): Rodin had the best geometry but dense topology and weaker textures; Meshy had the best PBR textures; Tripo was fastest but soft, and weak on hard surfaces — [StraySpark, 23 Apr 2026, sells Blender tools; versions now old](https://www.strayspark.studio/blog/generative-3d-tools-comparison-meshy-rodin-tripo-csm-2026)
- Tripo P2.0: quad faces alone do not prove good edge flow, the "straight to rigging" claim is unverified, and GLB export may triangulate the quads. The article is a critical overview, not a measured test — [Digital Production, 29 Sep 2026](https://digitalproduction.com/2026/09/29/tripo-p2-0-put-quad-mesh-generation-to-the-test/)
- An academic survey says that retopology, UV layout, material authoring and rigging remain manual work, that many texture methods mix lighting into the albedo, and that current benchmarks "systematically overestimate deployment readiness" — [arXiv 2604.23629v2, 9 May 2026](https://arxiv.org/html/2604.23629v2)
- A practitioner survey (N = 105, Sep 2026) reports that AI meshes routinely fail rigging and deformation stages because of topology — [search excerpt, abstract only; page refused the fetch](https://researchgate.net/publication/414617591_Topology-based_failure_modes_in_AI-generated_3D_assets_for_production_rigging_pipelines_a_practitioner-informed_benchmarking_framework)
- Common defects in raw output: floating shells, non-manifold edges, 400+ tiny UV islands, highlights baked into the base colour, flat roughness — [Mint cleanup guide, undated, vendor](https://docs.mint.gg/guides/meshy-tripo-and-hunyuan-ai-3d-mesh-cleanup-and-retopology-guide)

### Inferences
- For a web page the quad question matters less than for games, because Three.js renders triangles. The faults that hurt here are baked-in lighting, broken UVs, merged parts (no separate materials or animation) and file weight.
- Tripo P2.0's 48 to 50,000-face range is the only listed output that fits a web budget without mandatory reduction. That makes it the first hosted service to trial, but no independent test supports its quality claim.
- For local, private and free generation, TRELLIS.2 or Pixal3D in ComfyUI is the realistic trial on a 12 GB card. Expect tight memory.
- Avoid Hunyuan3D open weights for a public web page: visitors in the EU, UK or South Korea would receive the output, which the 2.1 licence text appears to bar. This is a reading of the text, not legal advice.

### Gaps
- No independent comparison was found that covers the December 2026 versions together (Tripo P2.0, Meshy 7.5, Rodin 2.5, Hy3D 3.6). Every head-to-head found is from an interested party or uses older versions.
- No open-weight image-to-3D release dated October to December 2026 was found. "Trellis 3" sites appear in search, but no Microsoft source for such a model was found.
- Rodin and Tripo licence text was not read directly.

## 2. AI agents driving Blender (MCP servers, Claude/Codex with Blender Python)

### Takeaway
This is the closest relative of the current practice, and the strongest one for hard-surface, parametric and exact work. Benchmarks from late 2026 show large gains when the agent can inspect the 3D result and is given measurements, while matching a reference exactly remains the weak point. Both main MCP servers execute arbitrary Python, so isolation matters.

### Cited Findings

**Servers**

| Server | Version, date | Licence, price | Needs | Notable |
|---|---|---|---|---|
| Blender Lab (official) | v1.0.3, 11 Sep 2026 (first release 27 Apr 2026) | GPL-3.0-or-later, free | Blender 5.1+ | 26 tools; scene analysis, debugging, scripting; no asset generation |
| MCP for Blender (community, was `blender-mcp`) | 2.4.0 or later | GPL-3.0+ from 2.4.0, MIT before | Blender 3.0+ | Poly Haven, Sketchfab, Rodin, Hunyuan3D, Tripo and Meshy links; optional safe mode |

- Versions, tool counts, dates — [StraySpark comparison, 25 Sep 2026, updated 2 Dec 2026; the author sells a competing server and says so](https://www.strayspark.studio/blog/official-blender-mcp-server-comparison-2026)
- Community server features, safe mode, telemetry (minimal usage record on by default, content collection opt-in), licence change — [GitHub README](https://github.com/ahujasid/blender-mcp)
- The official server is the one behind Claude's Blender connector — [Claude connector page, listed April 2026, shows 1.0.1](https://claude.com/connectors/blender)

**Quality**
- 3DHarnessBench (100 objects rebuilt as Blender Python): full 3D inspection gave every agent its best geometry. GPT-6 Astra rose from 0.794 similarity (UNI3D) with a single view to 0.956; Opus 5 reached 0.927. Adding part measurements raised Opus 5 from 0.813 to 0.856. Free screenshot-taking helped some agents and hurt others. Complex characters stayed hard — [arXiv 2609.06535v2, 8 Dec 2026](https://arxiv.org/html/2609.06535)
- BlenderWorld (223 tasks, 13 agents): GPT-6-Astra scored 79.9, Opus-5 73.0. Full passes on every criterion were only 42.2% and 25.6%. Recurring faults: inconsistency between views, small geometric distortions, floating contacts, missing dynamics. More image checks did not reliably help. It does not compare MCP with plain scripting — [arXiv 2610.23986, 14 Oct 2026](https://arxiv.org/html/2610.23986)
- Frontier3DBench (145 tasks, 11 configurations): best overall score 66.02/100. Rebuilding a reference scored lower than text-driven creation for every configuration on object and scene tasks — [arXiv 2611.09017, 6 Nov 2026](https://arxiv.org/abs/2611.09017)
- A practitioner says the first geometry-nodes attempt was mediocre, and that quality improved after the model researched domain terms and built a parametric tool with sensible defaults. He keeps project notes and turns them into a skill — [Hacker News comment, about Nov 2026](https://news.ycombinator.com/item?id=50443618)
- Hands-on reviews report speed but faceted shapes, stiff motion and flat windows; finishing still needs Blender knowledge — [search excerpt, XDA](https://www.xda-developers.com/connected-claude-to-blender-with-free-add-on-and-it-builds-3d-scene-from-one-sentence/)

**Security**
- Blender Lab warns that its server runs LLM-generated code without guards against data removal or transmission. A built-in sandbox blocks some operations, but not file deletion or data transfer — [Classmethod, 30 Apr 2026](https://dev.classmethod.jp/en/articles/claude-blender-connector-desktop-and-code/)
- The community server's socket has no authentication or encryption; keep it on localhost — [GitHub README](https://github.com/ahujasid/blender-mcp)
- CVE-2026-66004: path traversal in the community server's Poly Haven download, fixed in commit 30a3308, merged 20 Jul 2026 — [search excerpt, NVD](https://nvd.nist.gov/vuln/detail/cve-2026-66004). Four medium-severity CVEs in total in 2026. Asset names and metadata can also carry prompt injection, and a "safe mode" inside the same interpreter is not a real boundary — [StraySpark security guide, vendor](https://www.strayspark.studio/blog/is-blender-mcp-safe-security-guide-2026)

### Inferences
- The existing "script builds the model" practice is supported by these results. The cheap improvement is feedback: give the agent real dimensions, several reference views, renders from fixed camera angles, and numeric checks (bounds, contacts, triangle count, non-manifold edges), rather than more screenshots.
- A versioned `.py` file run in background Blender is repeatable and reviewable. An MCP session suits exploration and inspection. If MCP is used, prefer the official server (Blender 5.3 meets its 5.1 minimum), without secrets in the environment and with an isolated account or VM.
- Weak spots for this route: organic forms, characters, cloth and faithful likeness. That is where AI image-to-3D or capture wins.

### Gaps
- Blender.org refused automated fetches, so the official server's documentation was read only through secondary pages.
- No study compares MCP control with plain background scripting, and none measures Opus 5.6 on these benchmarks.

## 3. Capture of real objects: photogrammetry and Gaussian splatting

### Takeaway
Capture wins when the object or place really exists and must be recognised. Photogrammetry gives an editable mesh that ends in the same bake-to-GLB pipeline. Splats look the most real for places and fuzzy detail, but their lighting is fixed, they are hard to edit and they weigh more.

### Cited Findings

**Photogrammetry**
- RealityScan 2.2 (desktop, June 2026) is free for individuals and companies under $1M annual revenue; above that $1,250 per seat per year — [search excerpt, RealityScan](https://www.realityscan.com/); version — [CG Channel, 25 Jun 2026](https://www.cgchannel.com/2026/06/epic-games-releases-realityscan-2-2-with-amd-gpu-support/)
- Polycam: Free exports GLTF only, with 150 images per capture; Basic is $12.50/month billed yearly or $30 monthly, with OBJ, FBX, USDZ, STL and PLY — [Polycam pricing, undated, winter sale shown](https://poly.cam/pricing). Disagreement: this page lists splats on all tiers, while a third-party summary says that splats need a paid plan [search excerpt].
- A few dozen to a few hundred overlapping photos are typical — [CGAxis, 8 Dec 2026, sells meshes](https://cgaxis.com/gaussian-splatting-vs-mesh/). A small-object guide advises 50 to 70% overlap, and cross-polarised light to reduce glare on glossy objects "to a degree" — [search excerpt, Pix-Pro, vendor](https://www.pix-pro.com/blog/small-scale-part2)

**Gaussian splatting: status and tools**
- `KHR_gaussian_splatting` is listed under ratified Khronos extensions — [glTF extension registry, read 25 Dec 2026](https://github.com/KhronosGroup/glTF/blob/main/extensions/README.md). Date given as 3 Sep 2026, with no Khronos press release. The SPZ compression extension (`..._compression_spz_2`) is still a draft — [Radiance Fields, 24 Dec 2026](https://radiancefields.com/platforms/the-khronos-group). Articles from February 2026 that call it a release candidate are out of date.
- In the specification, scene lights generally do not affect splats, similar to an unlit material. Renderers without support should fall back to a point cloud. Compression is left to other extensions — [KHR_gaussian_splatting specification](https://raw.githubusercontent.com/KhronosGroup/glTF/main/extensions/2.0/Khronos/KHR_gaussian_splatting/README.md)
- Three.js: Spark (MIT, 2.4.0, needs Three.js r180+) draws splats and meshes in one scene and reads PLY, SPZ, SPLAT, KSPLAT and SOG — [search excerpt, npm](https://www.npmjs.com/package/@sparkjsdev/spark)
- Blender 5.3 (Nov 2026) imports splats from PLY, SPZ, USD and glTF and renders them in Workbench, EEVEE and Cycles. Relighting is "rudimentary", and there is no splat export — [Radiance Fields](https://radiancefields.com/blender-5-3-ships-with-native-gaussian-splat-support)

**File size, editing, lighting**
- SOG is about 15 to 20 times smaller than PLY and is recommended for web delivery; SPZ is about 10 times smaller. An uncompressed splat GLB is about as large as PLY — [PlayCanvas docs, undated; PlayCanvas created SOG](https://developer.playcanvas.com/user-manual/gaussian-splatting/formats/)
- A full-quality splat takes about 236 bytes uncompressed — [search excerpt, Khronos SIGGRAPH 2026 slides](https://www.khronos.org/developers/linkto/from-splats-to-worlds-slides-sigg26)
- Splats can be cropped and tinted, but a material change is close to a re-capture. Advice: splat for the environment, mesh for anything interactive or editable — [CGAxis, 8 Dec 2026, sells meshes](https://cgaxis.com/gaussian-splatting-vs-mesh/)
- Niantic's relighting (18 Sep 2026) needs an aligned mesh, runs offline, and is a partner-only beta. Glass, flat surfaces and interiors need more validation — [Niantic Spatial, vendor](https://www.nianticspatial.com/blog/introducing-gaussian-splat-relighting)

### Inferences
- Arithmetic from the figures above: 1M full-quality splats is about 236 MB as PLY, about 24 MB as SPZ, and about 12 to 16 MB as SOG. A page hero should therefore use a small cropped capture, or a lower colour degree.
- Because glTF compression for splats is still a draft, ship SOG or SPZ with Spark today, not a splat `.glb`.
- For a product that does not exist yet, capture does not apply. For an existing matte object, photogrammetry then retopology and bake fits the current pipeline. Glossy, transparent or metallic objects are better modelled.

### Gaps
- No measured mobile frame rates for Spark were found, and no controlled size comparison of one object as splat and as baked GLB.
- Polycam commercial terms for exports were not found on the pricing page.

## 4. Design tools, procedural tools, CAD and asset libraries

### Takeaway
Browser design tools save time for designers but add seat cost and lock-in, and they do little for a team that already scripts Blender. The high-value items here are CC0 libraries (Poly Haven) and geometry nodes. CAD conversion pays off only when a CAD file already exists.

### Cited Findings

| Tool | Strength | Export limits | Price | Licence notes |
|---|---|---|---|---|
| Spline | Interactive scenes in the browser | GLTF and code export from Pro; self-hosting on Enterprise only; Free adds a watermark | Hobby $15, Pro $30, Max $70 per seat monthly | - |
| Vectary | Product viewers, CAD import on Team | 3D export from Starter | Not clear from the page | Vendor allows commercial use; third-party assets keep own terms |
| Womp | Soft, blobby forms, easy to learn | 3D export on Starter; formats not named | Free; Pro $9.99/month | Not stated on pricing page |
| Houdini Indie | Strongest procedural tool | Not verified | $269 to $299 a year; revenue cap under $100K | - |
| Cinema 4D | Motion graphics | glTF per a third party | Conflicting figures | - |

- [Spline pricing, undated](https://www.spline.design/pricing); [Vectary pricing, undated](https://app.vectary.com/pricing); [Vectary commercial use](https://www.playground.vectary.com/pricing) [search excerpt]; [Womp pricing, 2026 footer](https://womp.com/pricing)
- Houdini Indie price and cap: $299 — [search excerpt, 2026 cost guide](https://superrendersfarm.com/article/what-3d-software-costs-2026); $269 — [search excerpt, Toolradar, Oct 2026](https://toolradar.com/tools/houdini/pricing). Cinema 4D figures range from $94/month to $999/year, and one guide found only the Maxon One bundle price, so check Maxon directly.

**Blender geometry nodes**
- The glTF exporter converts only node set-ups it recognises (metal/rough PBR and shadeless), so procedural materials must be baked. Curves must become meshes. Instances export only when the `EXT_mesh_gpu_instancing` option is enabled, must share one parent, and do not carry material variation — [search excerpt, Blender 5.3 manual](https://docs.blender.org/manual/en/5.3/addons/scene_gltf2.html)

**CAD to GLB**
- The main difficulty is tessellation, that is, choosing how finely curved surfaces become triangles — [search excerpt, Convert.Guru](https://convert.guru/step-to-glb). An open-source `step2glb` runs in the browser without uploading files; it is small and experimental — [search excerpt, GitHub](https://github.com/vegarringdal/step2glb)

**Asset libraries**
- Poly Haven: models, textures and HDRIs are all CC0; commercial use and redistribution are allowed without credit — [Poly Haven licence, undated](https://polyhaven.com/license)
- Sketchfab: KitBash acquired it and ArtStation from Epic, announced 10 Aug 2026, with no pricing change announced — [Epic Games](https://www.epicgames.com/site/en-US/news/kitbash-acquires-artstation-and-sketchfab) [search excerpt]. Downloads come with glTF, GLB and USDZ versions, under Creative Commons (some NonCommercial) or Standard licences — [search excerpt, guide](https://vi3w.in/guides/download-models-from-sketchfab)
- Fab Standard licence: the Personal tier is for buyers with up to $100,000 gross revenue in the last 12 months; Professional above that — [Epic documentation, undated](https://dev.epicgames.com/documentation/fab/licenses-and-pricing-in-fab). Projects that incorporate assets may be sold, but redistributing the asset "on a standalone basis" is not allowed — [Fab EULA summary, undated, not the binding text](https://www.fab.com/eula)

### Inferences
- A `.glb` served to a browser can be downloaded by any visitor. Whether that counts as standalone redistribution under the Fab licence is not settled by the text read. CC0 assets avoid the question.
- HDRIs and CC0 textures from Poly Haven are the cheapest quality gain for the current pipeline, because they improve the bake without changing the workflow.
- Geometry nodes add variation and quick tuning to the scripted approach, provided the script applies the modifiers and bakes before export.

### Gaps
- Vectary prices, glTF export in Houdini and Cinema 4D, and CAD tools such as FreeCAD, Onshape and build123d were not verified.

## 5. What combined pipeline do professionals recommend, and when does each approach win?

### Takeaway
Sources agree on one order: generate or block out, retopologise, unwrap, bake high to low, export, compress. AI replaces the first step, not the middle ones. Most of the sources that say this sell tools; no independent studio survey was found.

### Cited Findings
- StraySpark pipeline: blockout in Tripo, final pass in Meshy (textures) or Rodin (geometry), retopology in Blender, texture cleanup, final polish. It suggests a specialist tool only for the 10 to 20% of assets that are hero pieces — [StraySpark, 23 Apr 2026](https://www.strayspark.studio/blog/generative-3d-tools-comparison-meshy-rodin-tripo-csm-2026)
- Mint's Blender cleanup steps: remove loose shells; fix scale and origin; decimate static props to about 8 to 15%, or voxel remesh plus QuadriFlow for organic forms; new seams and UVs; re-bake albedo, normal and AO at 2048; remove baked-in lighting — [Mint guide, undated, vendor](https://docs.mint.gg/guides/meshy-tripo-and-hunyuan-ai-3d-mesh-cleanup-and-retopology-guide)
- The same guide's web budget: 5,000 to 25,000 triangles, 1K to 2K WebP or KTX2 textures, under 5 MB. This is one vendor's rule of thumb, not a standard.
- Retopology comes before texture work, because UVs and bakes depend on the final mesh — [search excerpt, AssetHub, vendor](https://assethub.io/blog/web-ready-3d-asset-pipeline)
- Cleanup estimates vary widely: about 40 hours for roughly 300 Meshy assets — [StraySpark](https://www.strayspark.studio/blog/generative-3d-tools-comparison-meshy-rodin-tripo-csm-2026); 1 to 2 hours per hero model — [search excerpt, TechOnPlay](https://techonplay.com/tripo-ai-review/)

### Inferences
Decision table for one developer with coding agents, an RTX 3060 12 GB and Blender 5.3:

| Need | Best choice | Loses when |
|---|---|---|
| Hard-surface, geometric, branded or animated-part object | Current practice: scripted Blender plus Cycles bake, with measured references and numeric checks | The form is organic or must match a likeness |
| Organic form, sculpture, creature, decorative prop | AI image-to-3D as the high-poly source, then retopology, new UVs and bake in Blender | Parts must move or change material separately |
| Background props and mood studies | AI output, decimated and compressed; or Poly Haven CC0 | The camera comes close |
| Real matte object | Photogrammetry, then the same retopology and bake | The object is glossy, transparent or not yet built |
| Real place or atmospheric backdrop | Splat (SOG or SPZ) through Spark, with a mesh hero in front | Lighting must change, or the page must stay very light |
| Exact manufactured product | CAD file to mesh, then materials and bake | No CAD source exists |
| Non-developer must edit the scene | Spline | Self-hosting is needed (Enterprise only) |

- Suggested order of trials: (1) add measurements and numeric feedback to the scripted workflow; (2) use one AI model as a high-poly bake source for a single organic asset, trying TRELLIS.2 or Pixal3D locally and Tripo P2.0 or Rodin through a paid API; (3) try one splat backdrop.
- The bake step already in place is the asset that makes AI output usable, because it moves detail from a dense, messy mesh onto a clean one. The missing skill in the current practice is retopology and UV work, not generation.

### Gaps
- No independent 2026 survey of professional studios was found; "professionals recommend" rests mostly on vendor and small-studio guides.
- No measured cleanup time was found for the December 2026 model versions. A small in-house trial would answer this better than more reading.
