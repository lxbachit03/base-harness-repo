# Runtimes and rendering techniques for 3D on a web page (state: 25 December 2026)

Reading notes:
- "Self-reported" marks a claim made by the maker of the product.
- "npm registry" figures (version, publish date, licence, peer range) were read from `registry.npmjs.org` on 2026-12-25.
- "CDN measurement" figures are published files fetched from jsDelivr on 2026-12-25 and compressed with `gzip -9` by the researcher. No code was run. They are whole files, not tree-shaken app bundles. Bundlephobia answered with a bot check, so it was not used.
- Several pages were read through a summarising fetch tool. Exact wording should be rechecked before it is quoted.

## 1. Three.js today: release, WebGPURenderer and TSL, and what an upgrade from r170 brings

### Takeaway
Three.js is at r188 (21 December 2026). The project's focus has moved to `WebGPURenderer`, but its own manual still calls that renderer experimental and still recommends `WebGLRenderer` for pure WebGL 2 apps. For a page with one baked model, WebGPU is an option for specific effects, not an automatic upgrade. Moving from r170 to r188 also changes the look of PBR materials, so it needs a visual re-check.

### Cited Findings

**Releases**
- Latest is `three` 0.188.0, published 2026-12-21, MIT. 0.170.0 was published 2024-10-31, so the current practice is about 26 months and 18 releases behind — [npm registry](https://registry.npmjs.org/three)
- Recent dates: r181 2025-11-19, r182 2025-12-10, r183 2026-02-20, r184 2026-04-16, r185 2026-07-01, r186 2026-09-24, r187 2026-10-30, r188 2026-12-21 — [GitHub releases API](https://api.github.com/repos/mrdoob/three.js/releases?per_page=20)

**Official status of the two renderers** (manual page, undated, read 2026-12-25)
- `WebGPURenderer` is "still in an experimental state", though the manual says its maturity has greatly improved — [three.js manual](https://threejs.org/manual/pages/webgpurenderer.html)
- `WebGLRenderer` is "still maintained and the recommended choice for pure WebGL 2 applications", but there are no plans to add larger new features to it — [three.js manual](https://threejs.org/manual/pages/webgpurenderer.html)
- `WebGPURenderer` falls back to a WebGL 2 backend automatically; `forceWebGL: true` forces it — [three.js manual](https://threejs.org/manual/pages/webgpurenderer.html)
- Not supported in `WebGPURenderer`: `ShaderMaterial`, `RawShaderMaterial`, `onBeforeCompile()` and `EffectComposer`. These must be ported to node materials, TSL and the new post-processing stack — [three.js manual](https://threejs.org/manual/pages/webgpurenderer.html)
- Contradicting claim: some agency and news posts say WebGPU in three.js is production-ready since r171 (search summary only) — [example search hit](https://www.utsubo.com/blog/threejs-2026-what-changed). The project's own manual does not say this.
- The WebGL 2 fallback lacks indirect draws, workgroup memory and storage textures. WebGPU also needs a secure context, so plain-HTTP staging always falls back. Vendor blog, updated Sep 2026 — [Utsubo migration guide](https://www.utsubo.com/blog/webgpu-threejs-migration-guide)

**Performance evidence: WebGPURenderer is not faster by default**
- Many separate meshes (4,000 meshes, about 8M triangles, r183, RTX 4090 Laptop, Chrome 148, 2026-05-29). User report, no maintainer reply seen — [three.js forum](https://discourse.threejs.org/t/webgpurenderer-2x-slower-cpu-and-5-10x-slower-first-frame-than-webglrenderer-on-many-mesh-scenes-r183-same-on-both-backends/91904)

| Renderer | CPU per frame | Cold first frame |
|---|---|---|
| WebGLRenderer | 4.5 ms | 32 ms |
| WebGPURenderer, WebGPU backend | 9.7 ms | 167 ms |
| WebGPURenderer, `forceWebGL` | 10.3 ms | 344 ms |

- Issue #30560 (opened 2025-02-19, still open, labelled "High priority"): 20,000 non-instanced meshes ran at about 60 FPS in WebGL and 15 FPS in WebGPURenderer on an M1 Pro. A September 2026 comment on r186 reports the WebGL 2 fallback at 2.88 ms versus 2.20 ms for `WebGLRenderer` — [GitHub #30560](https://github.com/mrdoob/three.js/issues/30560)
- Issue #33821 (opened 2026-06-16, still open): material initialisation is far slower. About 2,100 ms versus 131 ms for 10,000 meshes with one material each. On 2026-09-26 collaborator gkjohnson wrote that there are too many drawbacks to justify his migration at the moment — [GitHub #33821](https://github.com/mrdoob/three.js/issues/33821), [numbers quoted in forum thread](https://discourse.threejs.org/t/the-dawn-of-inadequacy/95624.md)
- r188 (after those reports) rewrote `compileAsync()`, and r187 made it compile pipelines in parallel — [releases](https://api.github.com/repos/mrdoob/three.js/releases?per_page=20). No measurement was found of how much this fixes.
- Instancing: 100,000 instanced plants gave 20.26 FPS (WebGL), 20.15 (WebGPU), 20.24 (WebGPURenderer on WebGL 2). r186.1, RTX 5070 Ti, Chromium 155, 1280x720. So there was no difference when limited by triangles — [three.js forum, Oct 2026](https://discourse.threejs.org/t/three-js-plant-instancing-benchmark-240-desktop-samples-csv-json-and-a-standalone-harness/95719.md)
- A user who moved from r170 WebGL to r182 WebGPU reported lower frame rates and harder shadows. Collaborator Mugen87 said the regressions were fixed for r183 — [forum, Jan 2026](https://discourse.threejs.org/t/webgpu-significant-performance-drop-and-shadow-quality-regression-in-r182-vs-webgl-r170/89322.md)

**Size (CDN measurement, minified + gzip)**

| Build | gzip |
|---|---|
| r170 `three.module.min.js` | 171 KB |
| r188 WebGL: core 106 + module 92 | 198 KB |
| r188 WebGPU: core 106 + webgpu 131 + tsl 4 | 241 KB |

- Files: [r170](https://cdn.jsdelivr.net/npm/three@0.170.0/build/three.module.min.js), [r188 core](https://cdn.jsdelivr.net/npm/three@0.188.0/build/three.core.min.js), [r188 module](https://cdn.jsdelivr.net/npm/three@0.188.0/build/three.module.min.js), [r188 webgpu](https://cdn.jsdelivr.net/npm/three@0.188.0/build/three.webgpu.min.js), [r188 tsl](https://cdn.jsdelivr.net/npm/three@0.188.0/build/three.tsl.min.js)
- Importing `WebGLRenderer` next to `three/webgpu` grew one esbuild bundle from 220 KB to 307 KB gzip (r186, single vendor test) — [Utsubo](https://www.utsubo.com/blog/webgpu-threejs-migration-guide)

**What is new since r170**
- WebGPU-side effects as TSL nodes: SSGI, SSR (with denoiser), TRAA/TAAU, GTAO, bloom and others; r188 updated most of them — [releases](https://api.github.com/repos/mrdoob/three.js/releases?per_page=20)
- r187 added `MeshletDrawingPipeline` and `VisibilityBufferDrawingPipeline` for `WebGPURenderer` — [releases](https://api.github.com/repos/mrdoob/three.js/releases?per_page=20)
- Light probe grids: position-dependent diffuse GI baked on the GPU, in r184. There is a WebGL version too (`LightProbeGridWebGL`) — [releases](https://api.github.com/repos/mrdoob/three.js/releases?per_page=20), [docs](https://threejs.org/docs/pages/LightProbeGrid.html)
- Native `GaussianSplat` object in r186, for `WebGPURenderer` only, including its WebGL 2 fallback — [docs](https://threejs.org/docs/pages/GaussianSplat.html)
- `HTMLTexture` (HTML-in-canvas) in r184, updated in r185 — [releases](https://api.github.com/repos/mrdoob/three.js/releases?per_page=20)

**Breaking changes that touch the current practice** — all from the [Migration Guide](https://github.com/mrdoob/three.js/wiki/Migration-Guide)

| Release | Change | Effect on a plain WebGL page |
|---|---|---|
| r171 | `three/webgpu` and `three/tsl` entry points | Only if moving to WebGPU |
| r180 | `RGBELoader` renamed `HDRLoader` | Import change |
| r181 | Indirect specular and PMREM improved; rough materials (above 0.5) a bit brighter | Look changes |
| r182 | `PCFSoftShadowMap` deprecated in WebGL; `PCFShadowMap` is now soft | Shadow look |
| r183 | `PostProcessing` renamed `RenderPipeline`; `Clock` deprecated for `Timer`; `RoomEnvironment` position changed | Look and API |
| r184 | Background and environment rotation direction now matches object rotation | Re-check rotated environments |
| r187 | PMREM uses cube render targets; reflections look slightly different | Look changes |
| r188 | Ambient and hemisphere lights add specular, so metals are no longer black without an environment map | Fill may be too bright |
| r188 | Multi-bounce AO weakens occlusion on bright and metallic surfaces, including `aoMap` | Baked AO looks weaker; re-bake or darken the map |
| r188 | `LightProbe` no longer lights anything | Replace with environment or probe grid |
| r188 | WebGL passes removed: `SSRPass`, `GTAOPass`, `SAOPass`, `SSAOPass`, `TAARenderPass`, `ProgressiveLightMap` | Built-in WebGL screen-space AO and SSR are gone |

- The guide recommends upgrading in steps of about 10 releases, because deprecation warnings last 10 releases — [Migration Guide](https://github.com/mrdoob/three.js/wiki/Migration-Guide)
- `GTAOPass.js` returns 404 at tag r188, which confirms the removal — [raw file at r188](https://raw.githubusercontent.com/mrdoob/three.js/r188/examples/jsm/postprocessing/GTAOPass.js)
- pmndrs `postprocessing` 6.39.6 (2026-11-01) declares `three >= 0.168.0 < 0.188.0`, so it does not yet accept r188 — [npm registry](https://registry.npmjs.org/postprocessing)
- `n8ao` 2.1.2 (2026-12-17, CC0) declares `three >= 0.137` and remains an AO option for WebGL — [npm registry](https://registry.npmjs.org/n8ao)

### Inferences
- For a hero with one baked GLB and few draw calls, the reported WebGPU slowdowns (thousands of meshes) would matter little, but the gain is also small. The clearest cost is the larger bundle and a slower cold start.
- WebGPURenderer earns its cost when the page needs GPU compute particles, SSGI or SSR with TRAA, or native splats.
- A sensible path is r170 to r180, then to r187 on `WebGLRenderer`, with screenshots compared at each step. Take r188 only after `aoMap` strength and fill lights are checked, and after `postprocessing` supports it if the page uses it.
- New built-in screen-space effects now arrive only on the WebGPU side. A WebGL page stays supported but gets few new features.
- The migration guide entries read here did not mention AgX, so AgX itself appears unchanged. PMREM and lighting changes still alter the final image.

### Gaps
- No independent measurement of `WebGPURenderer` r187 or r188 against `WebGLRenderer` was found.
- No official date or statement was found for `WebGPURenderer` leaving experimental status.
- The part of the migration guide after about 100,000 characters (older versions) was not read.

## 2. WebGPU browser support in late 2026

### Takeaway
WebGPU is on by default in Chrome, Edge, Safari 26+ and Firefox on Windows and Apple Silicon. Firefox on Linux, Android and Intel Macs is still missing. About 87 to 90% of global usage has it, versus about 97% for WebGL 2, so a WebGL 2 fallback is still required.

### Cited Findings
- Global usage from caniuse raw data, updated 2026-12-17: WebGPU 86.74% full + 3.25% partial; WebGL 2 97.26% — [caniuse data](https://raw.githubusercontent.com/Fyrd/caniuse/main/data.json)
- The caniuse page gave a different partial figure: 86.74% + 1.72% = 88.46%, from StatCounter, November 2026 — [caniuse WebGPU](https://caniuse.com/webgpu). The full-support figure is the same in both; the partial figure is unresolved.

| Browser | Status | Source |
|---|---|---|
| Chrome, Edge on Windows x64, macOS, ChromeOS | Since 113 | [gpuweb wiki, 2026-10-02](https://github.com/gpuweb/gpuweb/wiki/Implementation-Status) |
| Chrome on Linux | Intel Gen12+ since 144; NVIDIA on Wayland since 147; others behind a flag | [gpuweb wiki](https://github.com/gpuweb/gpuweb/wiki/Implementation-Status) |
| Chrome on Windows ARM64 | Behind a flag | [gpuweb wiki](https://github.com/gpuweb/gpuweb/wiki/Implementation-Status) |
| Chrome on Android | 121 for ARM, Qualcomm and Intel GPUs (Android 12+); 139 for Imagination (Android 16+); Samsung Xclipse and others to be decided | [gpuweb wiki](https://github.com/gpuweb/gpuweb/wiki/Implementation-Status) |
| Safari on macOS, iOS, iPadOS, visionOS | Since 26, on by default | [gpuweb wiki](https://github.com/gpuweb/gpuweb/wiki/Implementation-Status) |
| Safari on macOS older than 26 | Not on by default (caniuse marks macOS Safari as partial for this reason) | [caniuse data](https://raw.githubusercontent.com/Fyrd/caniuse/main/data.json) |
| Firefox on Windows | Since 141 | [MDN data](https://raw.githubusercontent.com/mdn/browser-compat-data/main/api/GPU.json) |
| Firefox on Apple Silicon | 145 on macOS 26; 147 on older macOS | [MDN data](https://raw.githubusercontent.com/mdn/browser-compat-data/main/api/GPU.json) |
| Firefox on Intel Mac, Linux, Android | Not supported in release builds | [MDN data](https://raw.githubusercontent.com/mdn/browser-compat-data/main/api/GPU.json) |

- Mozilla expected to ship on Linux in 2026 (wiki text, October 2026) — [gpuweb wiki](https://github.com/gpuweb/gpuweb/wiki/Implementation-Status). MDN data read on 2026-12-25 still says Linux is not supported.
- Samsung Internet is listed as supporting it from version 24 — [caniuse](https://caniuse.com/webgpu)

### Inferences
- "WebGPU works in all major browsers" is true by browser name, not by operating system.
- Roughly 7 to 10 points of global usage have WebGL 2 but not WebGPU (97.26 minus 86.74 to 89.99).

### Gaps
- No Firefox release note was found that confirms or dates a Linux or Android release.
- Usage share by country or for a specific audience was not checked.

## 3. React Three Fiber, Threlte, TresJS

### Takeaway
These are component layers over the same three.js. They help when the site already uses React, Svelte or Vue and the scene shares state with the UI. They do not improve image quality, and for a static page they only add weight.

### Cited Findings

| Package | Version and date | Needs | Licence |
|---|---|---|---|
| [@react-three/fiber](https://registry.npmjs.org/@react-three/fiber) | 9.8.2, 2026-10-14; beta 10.0.0-beta.1 | React 19 (below 19.4), three >= 0.156 | MIT |
| [@react-three/drei](https://registry.npmjs.org/@react-three/drei) | 10.7.9, 2026-09-25; alpha 11 | React 19, fiber 9 | MIT |
| [@react-three/postprocessing](https://registry.npmjs.org/@react-three/postprocessing) | 3.2.2, 2026-10-21 | fiber >= 9.7 | MIT |
| [@threlte/core](https://registry.npmjs.org/@threlte/core) | 8.7.0, 2026-11-02 | Svelte 5, three >= 0.172 | MIT |
| [@tresjs/core](https://registry.npmjs.org/@tresjs/core) | 5.13.0, 2026-12-18 | Vue 3.4+, three >= 0.133 | MIT |

- React Three Fiber v10 is the WebGPU version and is still beta. Root imports render with WebGPU; the WebGL path moves to a `/legacy` entry — [beta.1 notes](https://newreleases.io/project/npm/@react-three/fiber/release/10.0.0-beta.1)
- In one vendor's tests, drei `Text`, `Environment` with children, and `@react-three/postprocessing` failed or were unsupported on `WebGPURenderer` (Sep 2026) — [Utsubo](https://www.utsubo.com/blog/webgpu-threejs-migration-guide)
- TresJS docs (labelled 5.4.0, read as a search excerpt from a Netlify copy) call WebGPU experimental and enable it through a custom renderer factory — [TresJS docs](https://tresjs-docs.netlify.app/api/advanced/web-gpu)
- Threlte has an example with the "experimental" three.js WebGPURenderer (search excerpt, preview deployment) — [Threlte example](https://threlte-git-studio-threlte.vercel.app/docs/examples/renderers/webgpurenderer)

### Inferences
- Choose by the site's framework, not by rendering quality.
- drei is the main practical reason to use React here: ready-made controls, environments, loaders and staging.
- A plain HTML landing page with GSAP and Lenis should stay on plain three.js.

### Gaps
- No independent measurement of the overhead of these layers was found.
- No official Threlte statement on WebGPU support was found.

## 4. Babylon.js, PlayCanvas, Needle, model-viewer, Spline, Unicorn Studio, Rive

### Takeaway
Babylon.js and PlayCanvas are full engines that win for configurators, games, team editors and splats. `<model-viewer>` wins for a product viewer with AR. Spline, Unicorn Studio, Needle and Rive trade control and money for authoring speed. The notable 2026 newcomer is Babylon Lite: WebGPU only, but very small by its makers' figures.

### Cited Findings

| Tool | Version and date | Licence | Size (gzip, whole file) | Price |
|---|---|---|---|---|
| [Babylon.js](https://registry.npmjs.org/@babylonjs/core) | 9.40.0, 2026-12-14 | Apache-2.0 | 675 KB for one PBR scene (self-reported, [forum](https://forum.babylonjs.com/t/introducing-babylon-lite/63648)) | Free |
| [Babylon Lite](https://registry.npmjs.org/@babylonjs/lite) | 1.48.0, 2026-12-17 | Apache-2.0 | 34 KB for the same scene (self-reported) | Free |
| [PlayCanvas engine](https://registry.npmjs.org/playcanvas) | 2.25.0, 2026-12-17 | MIT | [773 KB](https://cdn.jsdelivr.net/npm/playcanvas@2.25.0/build/playcanvas.min.mjs), not tree-shaken | Engine free; editor below |
| [@playcanvas/react](https://registry.npmjs.org/@playcanvas/react) | 0.12.0, 2026-12-14 | MIT | Not measured | Free |
| [Needle Engine](https://registry.npmjs.org/@needle-tools/engine) | stable 5.1.16, 2026-10-14; `latest` tag is 6.0.0-alpha.10 | npm says MIT, but commercial use needs a paid plan | Not measured | Below |
| [`<model-viewer>`](https://registry.npmjs.org/@google/model-viewer) | 4.4.0, 2026-10-09 | Apache-2.0 | [289 KB](https://cdn.jsdelivr.net/npm/@google/model-viewer@4.4.0/dist/model-viewer.min.js), three.js included | Free |
| [Spline runtime](https://registry.npmjs.org/@splinetool/runtime) | 2.0.259, 2026-12-22 | No licence declared on npm | Entry file only: [38 KB](https://cdn.jsdelivr.net/npm/@splinetool/runtime@2.0.259/build/runtime.js); whole package 38 MB unpacked | Below |
| [Rive canvas](https://registry.npmjs.org/@rive-app/canvas) | 2.61.0, 2026-12-17 | MIT | [JS 159 KB](https://cdn.jsdelivr.net/npm/@rive-app/canvas@2.61.0/rive.js) + [WASM 1,015 KB](https://cdn.jsdelivr.net/npm/@rive-app/canvas@2.61.0/rive.wasm) | Below |

**Babylon.js**
- 9.0 (2026-03-26): clustered lighting for "hundreds or even thousands of lights" on WebGPU and WebGL 2, volumetric lighting, textured area lights, Frame Graph v1 (40% or more GPU memory saved in some cases), and splats in PLY, SPLAT, SPZ and SOG with shadow casting. All self-reported — [Windows Developer Blog](http://blogs.windows.com/windowsdeveloper/2026/03/26/announcing-babylon-js-9-0/)
- Babylon Lite (announced 2026-06-17): no WebGL fallback, backward compatibility is not a goal, and the team advises pinning versions. Self-reported averages: 19x less gzip JavaScript, frame CPU time 3.6x faster, startup 2.5x faster than Babylon.js — [Babylon forum](https://forum.babylonjs.com/t/introducing-babylon-lite/63648)

**PlayCanvas**
- Editor plans: Free $0 (1 GB); Personal $15/month (10 GB); Organization $50 per seat/month (50 GB). All allow downloading the app for self-hosting. The page contradicts itself on whether Free includes private projects — [PlayCanvas plans](https://playcanvas.com/plans)

**Needle Engine**
- Basic is free for non-commercial use with a watermark. Commercial use needs Pro. The search excerpt showed both EUR 49 and EUR 67 per user/month billed annually, and the live page could not be read — [Needle pricing](https://needle.tools/pricing), [licence FAQ](https://cloud.needle.tools/faq/can-i-use-needle-engine-for-commercial-projects)

**`<model-viewer>`**
- 4.3.0 (2026-06-01) added several models in one scene and a KTX2 API; 4.0.0 (2024-10-23) made PBR Neutral the default tone mapping. Releases 4.0.0 to 4.4.0 do not mention WebGPU or splats — [releases API](https://api.github.com/repos/google/model-viewer/releases?per_page=6)

**Spline** (per seat, monthly / yearly rate)
- Free with watermark; Hobby $15 / $12; Pro $30 / $25; Max $70 / $60; Enterprise custom. Code export starts at Pro; self-hosted export is listed only under Enterprise — [Spline pricing](https://spline.design/pricing)

**Unicorn Studio** (effects and shaders for layers, not a general 3D engine)
- Free: up to 8 publishes with branding, non-commercial only. Legend: $168/year or $20/month, with JSON export, commercial licence and no logo — [Unicorn Studio docs](https://www.unicorn.studio/docs/pricing/)

**Rive** (mainly interactive 2D vector)
- Free with splash screen; Cadet $9; Voyager $32; Enterprise $120 per seat/month. Runtimes are MIT with no royalties. The page also claims 3D in one scene, without details — [Rive pricing](https://rive.app/pricing)

**Benchmarks between engines**
- No independent 2026 test of three.js, Babylon.js and PlayCanvas on the same 3D scene was found. An older Galacean test shows Babylon ahead of three.js in animation, but Galacean is a competitor — [Galacean benchmark](https://galacean.antgroup.com/engine/en/docs/basics/benchmark/) (search excerpt)

### Inferences
- Lock-in, from low to high: three.js, Babylon.js and `<model-viewer>` (open code, glTF assets); PlayCanvas (open engine, hosted editor); Needle (commercial licence); Spline and Unicorn Studio (proprietary scene format and vendor runtime).
- Babylon Lite is the most interesting size option, but the missing WebGL fallback rules it out as the only path for a public landing page today.
- The Blender-to-GLB asset stays portable across three.js, Babylon, PlayCanvas and `<model-viewer>`. The light setup, camera and scroll code do not.
- Unicorn Studio and Rive complement a 3D hero; they do not replace it.

### Gaps
- Real Spline download size per scene was not measured; the runtime loads further files.
- Unicorn Studio runtime size and self-hosting terms were not found.
- The current Needle price needs a manual check.

## 5. Gaussian splats on the web

### Takeaway
Splats became mainstream on the web in 2026: native in three.js r186, in Babylon.js and in PlayCanvas, with a ratified glTF extension. They win for captured real places and objects. For a clean designed object such as a product or a chess piece, a baked mesh remains smaller and easier to relight and animate. A phone budget is about 1M splats.

### Cited Findings

**Renderers**

| Renderer | Status | Strength | Limit |
|---|---|---|---|
| three.js `GaussianSplat` | r186+, add-on | Native; PLY, SPZ, SPLAT, KSPLAT and glTF; raycasting ([radiancefields](https://radiancefields.com/three.js-ships-its-native-gaussian-splat-renderer-and-splat-raycasting-in-r186)) | Not for `WebGLRenderer`; docs show no level of detail ([docs](https://threejs.org/docs/pages/GaussianSplat.html)) |
| [Spark](https://registry.npmjs.org/@sparkjsdev/spark) | 2.4.0, 2026-10-20, MIT, three >= 0.180 | Works with WebGL 2; streaming level of detail | [981 KB gzip](https://cdn.jsdelivr.net/npm/@sparkjsdev/spark@2.4.0/dist/spark.module.min.js) whole file |
| [Spark Radix](https://registry.npmjs.org/@sparkjsdev/radix) | 0.0.2, 2026-12-16, experimental | WebGPU sorting | No level of detail, no SOG ([radiancefields](https://radiancefields.com/spark-radix-brings-webgpu-splat-rendering-to-threejs)) |
| PlayCanvas and SuperSplat | Engine 2.25.0; SuperSplat MIT | Editor, streamed SOG, WebGPU renderer | Another engine to adopt |
| Babylon.js 9 | Built in | Several file formats, shadows, global sorting ([blog](http://blogs.windows.com/windowsdeveloper/2026/03/26/announcing-babylon-js-9-0/)) | Another engine to adopt |
| [GaussianSplats3D](https://registry.npmjs.org/@mkkellogg/gaussian-splats-3d) | 0.4.7, 2025-01-25 | Origin of KSPLAT | No npm release for almost two years |

**Formats and size**
- Raw PLY with full colour data: 10M splats up to 2.3 GB; the same scene in SPZ is about 200 to 250 MB. Self-reported, April 2026 — [World Labs, Spark 2.0](https://worldlabs.ai/blog/spark-2.0)
- SOG is 15 to 20x smaller than PLY, SPZ about 10x. PlayCanvas created SOG and recommends it — [PlayCanvas docs](https://developer.playcanvas.com/user-manual/gaussian-splatting/formats/)
- Counter-example: a user got 315 MB PLY to 50 MB SOG, about 6x (search excerpt) — [PlayCanvas forum](https://forum.playcanvas.com/t/ply-vs-sog/42359)
- `KHR_gaussian_splatting` has the status "Complete, Ratified by the Khronos Group" — [glTF registry](https://github.com/KhronosGroup/glTF/tree/main/extensions/2.0/Khronos/KHR_gaussian_splatting). The date is reported as 2026-09-03 by one secondary source, which also says compression (`..._compression_spz_2`) is still a draft (search excerpt) — [radiancefields](https://radiancefields.com/platforms/the-khronos-group)

**Frame rate**
- iPhone 13 Pro Max, PlayCanvas, 642x1126, self-reported 2026-06-03 — [PlayCanvas blog](https://blog.playcanvas.com/new-in-supersplat-webgpu-and-streaming-bring-huge-performance-wins)

| Splats | WebGL 2 FPS | WebGPU FPS |
|---|---|---|
| 1M | 38.1 | 77.6 |
| 2M | 35.5 | 73.2 |
| 3M | 25.5 | 52.7 |
| 4M | 20.4 | 42.4 |

- The same post on an M4 Max: equal at 1M (137 versus 139 FPS), 5.7x faster with WebGPU at 35M — [PlayCanvas blog](https://blog.playcanvas.com/new-in-supersplat-webgpu-and-streaming-bring-huge-performance-wins)
- Academic test (Feb 2026), 1.06M splats: 38.5 ms on iPhone 15 Pro Max, 33.6 ms on Redmi K70 Pro, 105.2 ms on the older Oppo Find X2, for the authors' own WebGPU renderer; other viewers were slower. This is about 26, 30 and 10 FPS — [WebSplatter paper](https://arxiv.org/html/2602.03207)
- The two sources disagree strongly at about 1M splats on iPhone (77.6 FPS versus about 26 FPS). Scene, resolution and renderer differ.
- Spark 2.0 uses a budget of 500K to 2.5M splats per frame by device and chose WebGL 2 for reach — [World Labs](https://worldlabs.ai/blog/spark-2.0)
- Radix versus Spark on an M3 Max: 1.37x faster on WebGPU; Spark is 1.09x faster on WebGL 2 (self-reported, via secondary source) — [radiancefields](https://radiancefields.com/spark-radix-brings-webgpu-splat-rendering-to-threejs)

### Inferences
- By these ratios, 1M full-colour splats is about 230 MB as PLY, 20 to 25 MB as SPZ and 11 to 15 MB as SOG. That is heavy for a landing page hero; aim well below 500K splats or crop tightly.
- On a page that stays on `WebGLRenderer`, Spark is the direct choice. On `WebGPURenderer`, try the native class first.
- Splats store the captured light. They suit fixed-light scenery behind a mesh hero better than an object whose light changes on scroll.

### Gaps
- No independent phone test of Spark, PlayCanvas and three.js native on the same scene was found.
- No same-file size test of SOG and SPZ was found.

## 6. Higher realism: path tracing, SSGI, baking, probes, transmission, ray tracing

### Takeaway
Baked light is still the best realism per millisecond for a mostly static hero on ordinary hardware. Screen-space GI with temporal anti-aliasing is now available in three.js but only on `WebGPURenderer`, and it costs a lot per pixel. Browser path tracing is for stills and references. Hardware ray tracing in WebGPU is only a proposal.

### Cited Findings

| Technique | Status December 2026 | Source |
|---|---|---|
| Path tracing: `three-gpu-pathtracer` 0.0.31 (2026-12-09, MIT) | Now requires WebGPU and three >= 0.187. README warns the WebGPU path tracer "is not yet stable". Standard and Physical materials only | [README](https://raw.githubusercontent.com/gkjohnson/three-gpu-pathtracer/main/README.md), [npm](https://registry.npmjs.org/three-gpu-pathtracer) |
| SSGI: `SSGINode` | WebGPURenderer add-on. Cost is `sliceCount x stepCount x 2` samples per pixel; Low is 24, Medium 32, High 96 with temporal filtering, which needs TRAA and can ghost | [docs](https://threejs.org/docs/pages/SSGINode.html) |
| SSR: `SSRNode` | WebGPURenderer add-on, reworked in r185 and r188. The WebGL `SSRPass` was removed in r188 | [Migration Guide](https://github.com/mrdoob/three.js/wiki/Migration-Guide) |
| Light probe grid | Bakes on the GPU at run time, with extra bounces; diffuse only; versions for both renderers | [docs](https://threejs.org/docs/pages/LightProbeGrid.html) |
| Transmission, clearcoat, dispersion | In `MeshPhysicalMaterial`. Higher per-pixel cost, added as each effect is enabled; docs advise always using an environment map | [docs](https://threejs.org/docs/pages/MeshPhysicalMaterial.html) |
| `realism-effects` (SSGI, TRAA, motion blur for WebGL) | Unmaintained in practice: last npm release 1.1.2 on 2023-05-12, last push 2024-02-04 | [npm](https://registry.npmjs.org/realism-effects), [GitHub API](https://api.github.com/repos/0beqz/realism-effects) |

**Hardware ray tracing in WebGPU**
- Issue "Add ability to create acceleration structures" was opened 2026-10-13 and sits in Milestone 3 — [gpuweb #11053](https://github.com/gpuweb/gpuweb/issues/11053)
- Two proposals are open and unmerged on 2026-12-25: acceleration structures ([#11054](https://github.com/gpuweb/gpuweb/pull/11054)) and ray query ([#11056](https://github.com/gpuweb/gpuweb/pull/11056)). Commenters mention a private Chromium prototype. Nothing ships in a browser.

### Inferences
- For fixed light and a moving camera: bake in Blender Cycles (combined, or light and AO), then add a real environment map for reflections. That keeps cost at texture lookups.
- For moving light: SSGI or probe grids. For a phone, probe grids are the safer of the two because they are baked, then sampled.
- Use the path tracer to render reference stills or a poster, not the live hero.
- One transmissive object is reasonable on a desktop. Several overlapping ones, or large ones on phones, should be tested or faked with a baked or matcap look.
- Do not start new work on `realism-effects`.

### Gaps
- No published frame times for `SSGINode`, `SSRNode` or `TRAANode` on a laptop or phone were found. Any millisecond figure must be measured on the target scene.
- No measured cost of transmission was found.

## 7. New platform features

### Takeaway
Usable now with a small fallback: view transitions, OffscreenCanvas, and CSS scroll-driven animations. New in late 2026: HTML-in-canvas (Chromium 157 only) and `<model>` (Safari 27 only). Both are progressive enhancements, not foundations.

### Cited Findings

| Feature | Chrome | Safari | Firefox | Usage (caniuse, 2026-12-17) |
|---|---|---|---|---|
| Scroll-driven animations (`animation-timeline`) | 115 | 26 | 159 | Not read |
| View transitions, same document | 111 | 18 | 144 | 93.33% |
| View transitions, between pages | 126 | 18.2 | 162 | 88.36% + 1.53% partial |
| OffscreenCanvas (WebGL in it) | 69 | 16.4 (WebGL 17) | 105 | 96.48% + 0.46% partial |
| WebGPU in OffscreenCanvas | 113 partial, 144 | 26 | 141 partial | Not listed |
| HTML-in-canvas | 157 | No | No | Not listed |
| `<model>` | No | 27 | No | Not listed |

- Table sources: [MDN animation-timeline](https://raw.githubusercontent.com/mdn/browser-compat-data/main/css/properties/animation-timeline.json), [MDN Document](https://raw.githubusercontent.com/mdn/browser-compat-data/main/api/Document.json), [MDN @view-transition](https://raw.githubusercontent.com/mdn/browser-compat-data/main/css/at-rules/view-transition.json), [MDN OffscreenCanvas](https://raw.githubusercontent.com/mdn/browser-compat-data/main/api/OffscreenCanvas.json), [caniuse data](https://raw.githubusercontent.com/Fyrd/caniuse/main/data.json)

**HTML-in-canvas**
- Stable release in Chrome 157, announced 2026-10-26. Works in 2D, WebGL and WebGPU. The page calls three.js `HTMLTexture` support experimental and notes that library support is third-party. It advises feature detection and an HTML overlay as fallback — [Chrome for Developers](https://developer.chrome.com/blog/html-in-canvas)
- The method names changed in Chrome 150 and 155, so older tutorials are wrong — [Chrome: API changes](https://developer.chrome.com/blog/html-in-canvas-ot-changes?hl=en)
- No implementation in Firefox or Safari (InfoQ, December 2026, search excerpt) — [InfoQ](https://infoq.com/news/2026/12/chrome-html-in-canvas)

**`<model>`**
- Safari 27 brings it to iOS, iPadOS and macOS; it was on visionOS before. It takes several sources (USDZ and binary glTF in the examples), an `<img>` fallback, `environmentmap` and `stagemode` — [WebKit, 2026-09-17](https://webkit.org/blog/18325/webkit-features-for-safari-27-0/)
- Safari 27 shipped on 2026-09-14, and Chrome and Firefox have no support (secondary source) — [Cinevva](https://app.cinevva.com/news/2026-09-17-safari-27-model-element-webgpu-clip-planes)

**Current scroll stack**
- GSAP 3.15.1 (2026-11-04) uses its own "no charge" standard licence, not MIT; a 4.0 beta exists — [npm registry](https://registry.npmjs.org/gsap). Size: core 28 KB + ScrollTrigger 18 KB gzip — [core](https://cdn.jsdelivr.net/npm/gsap@3.15.1/dist/gsap.min.js), [ScrollTrigger](https://cdn.jsdelivr.net/npm/gsap@3.15.1/dist/ScrollTrigger.min.js)
- Lenis 1.3.32 (2026-12-18), MIT; a 2.0 dev version exists — [npm registry](https://registry.npmjs.org/lenis). Size: [7 KB gzip](https://cdn.jsdelivr.net/npm/lenis@1.3.32/dist/lenis.min.js)

**Loading practice**
- One vendor guide (2026, search excerpt) advises a real image or headline as the first large paint, loading the 3D bundle after it, and moving rendering to a worker with OffscreenCanvas — [Utsubo SEO guide](https://www.utsubo.com/blog/webgl-three-js-site-seo-rankable-guide)
- In a worker the canvas has no layout size and many DOM APIs are missing, so size and input must be passed in — [Evil Martians](https://evilmartians.com/chronicles/faster-webgl-three-js-3d-graphics-with-offscreencanvas-and-web-workers) (older article, search excerpt)

### Inferences
- CSS scroll-driven animations can replace ScrollTrigger for DOM effects (fade, parallax). They do not drive a three.js camera directly, so ScrollTrigger or a small scroll reader stays for that.
- OffscreenCanvas helps input response most when shader compilation or GLB decoding blocks the main thread. For a small baked model it adds more complexity than value.
- HTML-in-canvas is worth a trial for text or UI on a 3D surface, with a normal DOM overlay elsewhere.
- `<model>` could serve Apple users a light product viewer, but it gives no control over custom shaders or scroll choreography.

### Gaps
- Mozilla's and WebKit's formal positions on HTML-in-canvas were not read.
- Usage share for scroll-driven animations was not read.

## 8. Decision guide: when each option wins or loses against plain three.js with WebGL

### Takeaway
Keep plain three.js with `WebGLRenderer` and baked light as the default for a designed hero object, and upgrade the version. Add WebGPU, splats or another engine only when a named need appears.

### Cited Findings
- The evidence for each row is in sections 1 to 7. The two that decide most cases: the manual still recommends `WebGLRenderer` for pure WebGL 2 apps — [three.js manual](https://threejs.org/manual/pages/webgpurenderer.html); and WebGL 2 reaches 97.26% of usage versus 86.74% full support for WebGPU — [caniuse data](https://raw.githubusercontent.com/Fyrd/caniuse/main/data.json)

### Inferences

| Need | Best choice | Why | Loses when |
|---|---|---|---|
| One designed object, fixed light, scroll camera | three.js `WebGLRenderer`, baked, r187 or r188 | Widest reach, smallest risk | Light or scene must change freely |
| Compute particles, SSGI, SSR, TRAA | three.js `WebGPURenderer` + TSL with WebGL 2 fallback | These effects exist only there | Thousands of separate meshes; existing GLSL or `EffectComposer` code |
| React, Svelte or Vue app sharing state with 3D | R3F 9, Threlte 8, TresJS 5 | Component model and helpers | Static page without the framework |
| Product viewer with AR, little code | `<model-viewer>` | AR, controls and loading built in | Custom choreography or shaders |
| Configurator or game, many features included | Babylon.js 9 | Complete engine, Apache-2.0 | Bundle size matters |
| Smallest engine, controlled browsers | Babylon Lite | Very small (self-reported) | Any visitor without WebGPU |
| Team editing a scene in a browser; large splat scenes | PlayCanvas | Hosted editor, streamed SOG | Small one-off page |
| Real captured place or object | Spark (WebGL) or native `GaussianSplat` (WebGPU) | Photo-like capture | Relighting, tight download budget |
| Designer without code, fast result | Spline | Visual editor | Need for control, self-hosting or low cost |
| 2D shader or motion accents | Unicorn Studio, Rive | Fast authoring | Real 3D object |
| Reference still or poster | Blender Cycles or `three-gpu-pathtracer` | True global illumination | Live animation |

Suggested order of low-risk upgrades to the current practice:
1. Move three.js from r170 to r187 in two steps, comparing screenshots. Then assess r188 for baked AO and fill light.
2. Replace or supplement the hand-made plane environment with a rendered HDR environment, because PMREM reflections improved in r181 and r187.
3. Add a poster image as the first paint and load the 3D bundle after it.
4. Use CSS scroll-driven animations for DOM effects and keep ScrollTrigger for the camera.
5. Build one WebGPU trial (SSGI + TRAA) and measure frame time and first frame on a mid-range phone and an integrated-GPU laptop before adopting it.

### Gaps
- The guide rests on documentation, issue reports and self-reported numbers. No engine was run or measured in this research.
