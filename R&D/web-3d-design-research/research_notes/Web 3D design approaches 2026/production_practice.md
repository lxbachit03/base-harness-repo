# Production practice for 3D on web pages (state: 25 December 2026)

Evidence labels used below:

- **[primary]** specification, source code or first-party documentation that I read.
- **[vendor]** self-reported by someone who sells 3D or related services.
- **[one user]** a single practitioner's measurement, not replicated.
- **[abstract]** only an abstract, a summary page or a search extract was read, not the full paper.

Nothing was installed or run. Source code was read, not executed, so a claim such as "Blender 5.3 has a KTX2 option" means that the option is in the code, not that the output was tested.

Versions at the time of writing: three.js r188 (21 Dec 2026), r187 (30 Oct 2026), r186 (24 Sep 2026) — [three.js releases](https://github.com/mrdoob/three.js/releases). meshoptimizer v1.3 (25 Sep 2026) — [releases](https://github.com/zeux/meshoptimizer/releases). model-viewer 4.4.0 (9 Oct 2026) — [releases](https://github.com/google/model-viewer/releases).

## 1. Does the existing workflow miss anything or get anything wrong?

### Takeaway
The core of the workflow is sound. The largest gaps are GPU texture memory (WebP does not reduce it), shader and texture warm-up, control over the start of loading, non-drag controls, and numeric budgets. Three facts depend on the Three.js version: rules tested on 0.170 are partly out of date on r188.

### Cited Findings

**Confirmed as right**

| Workflow step | Verdict | Source |
|---|---|---|
| Pack occlusion, roughness, metallic in R, G, B | Right. Shopify asks for exactly this layout | [Shopify](https://help.shopify.com/en/partners/resources/creating-3d-models) (undated) |
| Real-world scale, origin at the base, no overlapping UVs | Right | [Shopify](https://help.shopify.com/en/partners/resources/creating-3d-models) |
| Constant instead of a flat texture | Right. One number is one less texture to compress | [Khronos KTX Artist Guide](https://github.com/KhronosGroup/3D-Formats-Guidelines/blob/main/KTXArtistGuide.md) |
| Smaller images usually save more than mesh compression | Direction supported: textures and materials are usually a larger share of the file than geometry [abstract] | [Khronos asset guidelines](https://github.com/mlimper/3DC-Asset-Creation/blob/main/asset-creation-guidelines/RealtimeAssetCreationGuidelines.md) |
| Draw only when something moved | Right. A permanent loop is what "generally drains batteries the most" | [pmndrs](https://github.com/pmndrs/react-three-fiber/blob/master/docs/advanced/scaling-performance.mdx) |
| Neutral tone mapping for saturated product colour; AgX mutes it | Right | [model-viewer tone mapping](https://modelviewer.dev/examples/tone-mapping) |
| Still picture under the canvas | Right, and it is also the main LCP tool (section 5) | [web.dev LCP](https://web.dev/articles/lcp) |
| Environment map for metal | Still the best advice, but see the r188 change below | [Migration guide](https://github.com/mrdoob/three.js/wiki/Migration-Guide) |

**Version-dependent: true on 0.170, changed by r188** — all from the [three.js migration guide](https://github.com/mrdoob/three.js/wiki/Migration-Guide) [primary]

- r188: `AmbientLight` and `HemisphereLight` now add specular reflection. With one of them and no environment map, metal is no longer black. If they are used as a fill beside an environment map, the fill now reflects too, so lower its intensity.
- r188: multi-bounce occlusion makes occlusion noticeably weaker on bright and metallic surfaces. The guide says to re-bake or darken the `aoMap` and not to raise `aoMapIntensity` above 1. A baked AO map tuned on 0.170 will look too weak.
- r188: `GTAOPass`, `SAOPass`, `SSAOPass` and `SSRPass` were removed. The replacements (`GTAONode`, `SSAONode`) need `WebGPURenderer`. A `WebGLRenderer` page that wants built-in screen-space AO must pin r187 or earlier, use a third-party effect, or rely on baked AO.
- r187: environment prefiltering (PMREM) was rebuilt, so materials look slightly different.
- r183: the light position of `RoomEnvironment` changed, so scenes lit by it look different.
- r182: `PCFSoftShadowMap` is deprecated in `WebGLRenderer`; `PCFShadowMap` is now soft.
- r181: rough materials (roughness above 0.5) became a bit brighter through better energy conservation.
- r180: `RGBELoader` was renamed `HDRLoader`.
- r176: `GLTFLoader` no longer detects WebP or AVIF support.

**Meshopt extension trap** [primary]

- The Blender 5.3 exporter offers `EXT_meshopt_compression` (default) and `KHR_meshopt_compression` — [Blender 5.3 branch source](https://github.com/blender/blender/blob/blender-v5.3-release/scripts/addons_core/io_scene_gltf2/__init__.py).
- `KHR_meshopt_compression` is absent from `GLTFLoader` in r170, r181 and r182, and present from r183 — compared in the [three.js source by tag](https://github.com/mrdoob/three.js/blob/r183/examples/jsm/loaders/GLTFLoader.js). A page pinned to 0.170 must keep the EXT default.

**KTX2 is now available from Blender itself** [primary]

- The 5.3 exporter has "Create Compressed Images" with type `WEBP` or `KTX2`, optional Zstandard for non-colour (UASTC) textures, and an optional PNG fallback. The options are `export_image_add_compressed_images`, `export_compressed_images_type`, `export_use_ktx_compression` and `export_compressed_images_fallback`. KTX2 is **not** a value of `export_image_format` — [Blender 5.3 branch source](https://github.com/blender/blender/blob/blender-v5.3-release/scripts/addons_core/io_scene_gltf2/__init__.py).

### Inferences: ranked list of what to add or change

1. **Add a GPU memory line to the export check**: width × height × 4 × 1.333 bytes per WebP, PNG or JPEG texture. Three 2048² maps are about 67 MB on the GPU, whatever the download size.
2. **Choose KTX2 or WebP by situation** instead of defaulting to WebP (section 3).
3. **Add a warm-up step** before the poster is removed: `compileAsync`, `initTexture`, one real render, then swap (section 5).
4. **Add a loading policy**: poster first with high priority, 3D library by dynamic import, start after load or near the viewport, skip on save-data and software rendering.
5. **Add buttons for every drag**: keyboard support alone does not satisfy WCAG 2.5.7 (section 6).
6. **Add numeric budgets** (section 2) and fail the check when they are exceeded.
7. **Record the Three.js version next to every look rule**, and repeat the side-by-side comparison after each upgrade.
8. **Handle `webglcontextlost`**: show the still picture again.
9. **Treat pixel ratio 2 as an upper limit, not a target**, on phones and with expensive materials.
10. **Run glTF Validator** besides reading the JSON chunk. The two checks find different faults: the workflow's own image inspection remains necessary, because a validator does not judge whether a bake looks right.

### Gaps
- I did not test whether KTX2 files from Blender 5.3 load correctly in Three.js.
- The Blender check used the head of the 5.3 release branch (add-on 5.3.43), which may be slightly newer than 5.3.1.

## 2. Asset budgets

### Takeaway
The only detailed cross-industry table is from Khronos: 3 MB, 150,000 triangles, under 20 draw calls and 2K textures for a single item on the mobile web. It dates from October 2020 and is still the current version. Use it as a conservative ceiling, then measure.

### Cited Findings

**Khronos 3D Commerce publishing targets, v1.0.0, last updated 20 October 2020** [primary] — [Publishing Targets](https://github.com/mlimper/3DC-Asset-Creation/blob/main/asset-creation-guidelines/full-version/sec99_PublishingTargets/PublishingTargets.md)

| Target | Max file | Max triangles | Draw calls: target (max) | Max texture (JPG) |
|---|---|---|---|---|
| Single item, mobile AR or 3D web catalogue | 3 MB | 150,000 | <20 (500) | 2K |
| Single item, desktop 3D web | 3 MB | 250,000 | <100 (800) | 2K |
| Web planning tool, per item | 1 MB | 40,000 | <5 (50) | 1K |
| Banner advertisement | 500 KB | 30,000 | <5 (100) | 512 |

- The document contradicts itself for banners: the table says 30,000 triangles, the text says 60,000.
- It warns that the numbers are "likely to change rapidly", and that the budget is for the whole application, not for one asset.
- A 100 KB preview version normally drops the normal map and keeps a small base colour and a simplified mesh.
- When maps must be dropped, keep them in this order: base colour, ORM, normal, emissive.
- The link is to a mirror of the Khronos repository; the original raw path returned 404. The [Khronos registry](https://registry.khronos.org/3DCommerce/AssetCreation) lists the same version as current [abstract].

**Other first-party numbers**

- Shopify: about 4 MB total; mobile web textures no larger than 2048²; one material per model unless necessary; no fixed polygon count — [Shopify](https://help.shopify.com/en/partners/resources/creating-3d-models) (undated, read December 2026).
- pmndrs: each mesh is a draw call; 1,000 is "the very maximum", a few hundred or less is best — [Scaling performance](https://github.com/pmndrs/react-three-fiber/blob/master/docs/advanced/scaling-performance.mdx) (current branch).
- glTF-Transform `optimize` defaults: textures limited to 2048 px, Meshopt compression, mesh joining, palette textures, simplification and pruning all on — [source](https://github.com/donmccurdy/glTF-Transform/blob/main/packages/cli/src/cli.ts) (current branch) [primary].
- ORM can often be a quarter of the pixels of base colour, for example 512² beside 1024² — [Khronos materials section](https://github.com/mlimper/3DC-Asset-Creation/blob/main/asset-creation-guidelines/full-version/sec05_MaterialsAndTextures/MaterialsAndTextures.md) (2020; still valid, but Khronos says to judge per model).
- Textures should have power-of-two sizes. For KTX2, sizes must at least be multiples of 4 — [KTX Artist Guide](https://github.com/KhronosGroup/3D-Formats-Guidelines/blob/main/KTXArtistGuide.md).

**Weaker sources**

- Apple Quick Look: 100,000 triangles and 2048² textures are repeated in a developer forum as past Apple advice. Apple states no fixed limit; the "too large" error can come from memory in use, not from file size [abstract] — [Apple forum 693867](https://developer.apple.com/forums/thread/693867), [118710](https://developer.apple.com/forums/thread/118710).
- An agency article (updated 11 September 2026, based on r186) suggests about 100 draw calls and under 100,000 vertices on mobile, quoting a Don McCurdy forum post. It also gives its own unmeasured guidelines: three or fewer dynamic lights, shadow maps of 512–1024 on mobile and 1024–2048 on desktop — [Utsubo](https://www.utsubo.com/blog/threejs-best-practices-100-tips) [vendor].

### Inferences
- A practical limit for one hero object: up to 3 MB, up to 100,000–150,000 triangles, under 20 draw calls, one to three materials, 2048² only for base colour, 1024² for the rest.
- The 2020 table was written for JPG and has no GPU memory column. That is its main weakness today. No source gives an official memory limit, so set your own; about 50–100 MB of textures for a single hero object is a judgement, not a cited figure.
- A baked single-atlas workflow meets the draw-call target easily. Its risk is texture size, not draw calls.
- Joining meshes conflicts with the workflow rule of one named object per moving part. Join only the parts that never move.

### Gaps
- No official GPU memory budget was found from Khronos, Google, Apple or Shopify.
- The model-viewer FAQ gives no numeric budgets.
- Google's and Apple's own current asset tables were not confirmed.

## 3. Compression and glTF extensions

### Takeaway
WebP and AVIF reduce the download only; KTX2 also reduces GPU memory and upload stalls. Meshopt is the better default for a hero because it decodes faster; Draco is often smaller. Keep the EXT form of Meshopt for wide support: the KHR form is still a release candidate.

### Cited Findings

**Textures**

| Format | Download | GPU memory | Best use |
|---|---|---|---|
| PNG, JPEG, WebP, AVIF | Small for WebP and AVIF | Fully uncompressed: about 90 MB for one 4096² texture with mipmaps | Short visits where first paint matters most |
| KTX2 ETC1S | About the same as JPEG | 4–8 times smaller | Colour textures |
| KTX2 UASTC + Zstandard | About 1–2 times JPEG | About 4 times smaller | Normal maps, ORM, high quality |

- Source of the table: [Don McCurdy, 11 Feb 2024](https://www.donmccurdy.com/2024/02/11/web-texture-formats/) (glTF-Transform author). It still holds: the memory rule is arithmetic, and model-viewer's FAQ agrees that KTX2 mainly saves GPU memory and upload time and not download size — [model-viewer FAQ data](https://github.com/google/model-viewer/blob/master/packages/modelviewer.dev/data/faq.json). One statement is outdated: it calls AVIF in glTF only a proposal, while `GLTFLoader` now lists `EXT_texture_avif` — [GLTFLoader](https://github.com/mrdoob/three.js/blob/dev/examples/jsm/loaders/GLTFLoader.js).
- Khronos measurement, stained glass lamp: JPG+PNG 13 MB on disk and 96 MB on the GPU; mixed UASTC and ETC1S 10 MB and 21 MB — [KTX Artist Guide](https://github.com/KhronosGroup/3D-Formats-Guidelines/blob/main/KTXArtistGuide.md) (undated).
- Khronos measurement, duck with one 512² texture: PNG 118 KB on disk and 1.5 MB on the GPU; ETC1S 116 KB and 277 KB — same guide.
- Quality: ETC1S alone gave obvious block artefacts on the lamp. UASTC is recommended for packed ORM, normal and clearcoat textures — same guide.
- Basis formats do not support HDR images, so keep HDR environment maps small — [Don McCurdy](https://www.donmccurdy.com/2024/02/11/web-texture-formats/).

**Geometry: Meshopt vs Draco**

- Practitioner test on a large building model (178 MB of geometry before compression, KTX2 textures equal in both): total download 63.4 MB Meshopt vs 56.7 MB Draco; laptop decode 0.42 s vs 1.05 s; tablet 1.10 s vs 2.45 s; first pixels 1.2 s vs 2.0 s — [elf3d, 2025](https://elf3d.pages.dev/blog/blog-25-008.html) [one user].
- The meshoptimizer author's older numbers: Buddha model 1.86 MB and about 401 ms with Draco, about 2.99 MB and about 14 ms with Meshopt plus Zstandard — [zeux gist](https://gist.github.com/zeux/b48678a44944187c16f55ad6cca45e78) (undated; author of one of the two codecs) [abstract].
- Meshopt decoders run at about 1 GB/s on modern desktop hardware, and the output is designed to be compressed again by gzip, Brotli or Zstandard — [KHR_meshopt_compression specification](https://github.com/KhronosGroup/glTF/blob/main/extensions/2.0/Khronos/KHR_meshopt_compression/README.md) [primary].
- Meshopt also compresses animation and morph targets; Draco compresses geometry only — [same specification](https://github.com/KhronosGroup/glTF/blob/main/extensions/2.0/Khronos/KHR_meshopt_compression/README.md), [glTF-Transform source](https://github.com/donmccurdy/glTF-Transform/blob/main/packages/cli/src/cli.ts).
- glTF-Transform `optimize` uses Meshopt by default — [source](https://github.com/donmccurdy/glTF-Transform/blob/main/packages/cli/src/cli.ts).
- gltfpack: `-c` writes the EXT form; `-cz` or `-ce khr` writes the KHR form; `-tc` writes KTX2; `-tw` writes WebP. gltfpack cannot handle Draco — [gltfpack README](https://github.com/zeux/meshoptimizer/blob/master/gltf/README.md).

**Extension status** — [glTF extension registry](https://github.com/KhronosGroup/glTF/blob/main/extensions/README.md), last updated 23 November 2026 [primary]; loader support from [GLTFLoader, dev branch](https://github.com/mrdoob/three.js/blob/dev/examples/jsm/loaders/GLTFLoader.js)

| Extension | Registry status | Built into Three.js GLTFLoader |
|---|---|---|
| clearcoat, sheen, transmission, volume, ior, specular, iridescence, anisotropy, dispersion, emissive_strength | Ratified | Yes |
| KHR_texture_basisu, EXT_texture_webp, EXT_meshopt_compression, KHR_draco_mesh_compression, KHR_mesh_quantization | Ratified | Yes (decoders must be set for basisu, Meshopt and Draco) |
| KHR_materials_variants | Ratified | Only through a separate plugin |
| KHR_materials_retroreflection | Ratified | Not seen in the loader's list |
| KHR_gaussian_splatting | Ratified | Only through a separate plugin |
| KHR_meshopt_compression | Release candidate, by its own specification page; missing from the registry list | Yes, from r183 |
| KHR_materials_diffuse_transmission | Release candidate | No |
| KHR_materials_subsurface | Initial draft | No |
| EXT_texture_avif | Not in the registry list | Yes |

**Validation tools**

- glTF Validator is still published as development releases. The newest found is 2.0.0-dev.3.10, 22 October 2024 — [releases](https://github.com/KhronosGroup/glTF-Validator/releases). Newer extensions may therefore be reported as unknown (inference).
- `gltf-transform inspect` reports geometry-heavy scenes, texture-heavy scenes and too many draw calls — [glTF-Transform CLI](https://gltf-transform.dev/cli).

### Inferences
- Simple rule: WebP for one short-lived hero with a few textures up to 1024–2048². KTX2 when there are several 2K textures, several models, long sessions, or iPhones among the targets.
- KTX2 brings its own cost: the transcoder must be downloaded and started. No source measured this for a single small model, so measure both variants.
- For a small baked object (under about 50,000 triangles), geometry is a small part of the file, so the choice between Meshopt and Draco hardly matters. Do not use both.
- The workflow is right that subsurface has no place in a portable file. That is still true in December 2026.

### Gaps
- No independent 2025–2026 benchmark of Meshopt vs Draco with Brotli on small product models was found.
- glTF Report was not checked.

## 4. Realism

### Takeaway
Sources agree more on materials and lighting than on tricks: bevel every edge, vary roughness, keep light out of base colour, use a good environment map, and ground the object with a shadow. Neutral tone mapping is for colour accuracy; AgX is for a filmic look.

### Cited Findings

**Shape and material** — Khronos guidelines, 2020; general principles that still hold

- Bevel all product edges. Perfectly sharp edges do not exist in daily life and look unrealistic — [Geometry section](https://github.com/mlimper/3DC-Asset-Creation/blob/main/asset-creation-guidelines/full-version/sec03_Geometry/Geometry.md).
- Use a roughness texture whenever possible. It "can significantly increase realism", because real surfaces have wear, fingerprints and dust. Keep wear subtle on products — [Materials section](https://github.com/mlimper/3DC-Asset-Creation/blob/main/asset-creation-guidelines/full-version/sec05_MaterialsAndTextures/MaterialsAndTextures.md).
- Keep base colour between 30 and 243 (sRGB, 8 bit) — same section.
- Metalness should be 0 or 1, with intermediate values only at antialiased transitions — same section.
- Do not bake lighting into base colour. It looks wrong under other light — same section.
- Do not bake occlusion between parts that move relative to each other. The shadow stays behind — same section.
- A renderer vendor lists the same causes of a fake look: inaccurate albedo, uniform roughness, wrongly scaled normal maps, unsuitable reflection. Uniform low roughness reads as plastic — [Chaos](https://blog.chaos.com/pbr-materials-physically-based-rendering-explained) [vendor] [abstract].
- Very low roughness causes numerical and aliasing problems: Filament clamps clearcoat roughness at 0.089, and Frostbite clamps roughness for analytic lights at 0.045 — [Filament](https://google.github.io/filament/main/filament.html).

**Tone mapping**

- Khronos PBR Neutral keeps colours 1:1 up to about 0.8 linear and compresses only above that. It was made for e-commerce, and assumes neutral (grey) lighting — [model-viewer](https://modelviewer.dev/examples/tone-mapping).
- The same page says ACES and AgX both lose significant saturation. Some sRGB colours, such as canary yellow, cannot be reached with ACES. The page's author designed the Neutral mapper, so it is not a neutral judge.
- model-viewer made Neutral its default in v4.0.0 — [release notes](https://github.com/google/model-viewer/releases/tag/v4.0.0). The tone mapping page itself still describes ACES as the default, so that page is out of date on this point.
- Counterview: one artist's comparison finds AgX more natural in light behaviour, and Neutral flatter or more "CGI" in some scenes — [Julia Moller](https://sites.google.com/view/juliamoller/blog/colour-accuracy) [one user] [abstract].
- Do not lower exposure to avoid clipped highlights on shiny objects. It would need a drop of more than 50 times — [model-viewer](https://modelviewer.dev/examples/tone-mapping).
- In Three.js, tone mapping applies only when drawing to the screen, not to a custom render target — [WebGLRenderer docs](https://threejs.org/docs/pages/WebGLRenderer.html). With post-processing, `OutputPass` must therefore come at the end — `GammaCorrectionShader` was removed in r188 in favour of `OutputPass` — [migration guide](https://github.com/mrdoob/three.js/wiki/Migration-Guide).

**Cost of effects**

- `MeshPhysicalMaterial` costs more per pixel than other materials, and each enabled effect adds cost. Always give it an environment map — [source documentation](https://github.com/mrdoob/three.js/blob/dev/src/materials/MeshPhysicalMaterial.js).
- Transmission needs its own render target. Lowering `transmissionResolutionScale` (default 1) can give "significant performance improvements" — [WebGLRenderer docs](https://threejs.org/docs/pages/WebGLRenderer.html).
- For static scenes, set `shadowMap.autoUpdate` to false and update only when needed — same docs.
- A shadow-casting point light renders the scene six times — [Utsubo](https://www.utsubo.com/blog/threejs-best-practices-100-tips).

### Inferences
- The workflow has no explicit step for bevels, roughness variation, base colour range or a ground shadow. All four are cheap to add to the model and bake checklists.
- For one static object, bake the contact shadow in Cycles onto a plane with an unlit material. This costs one small texture and no shadow pass. Khronos advises against shipping a shadow *inside* a reusable product model, so keep it as a separate page asset.
- PBR maps are the right bake for an object that turns or is relit. Bake full lighting only when both object and light stay still.
- Compare with Blender using the same view transform on both sides; otherwise the comparison measures the tone mapper and not the material.

### Gaps
- No controlled study was found on which factor makes real-time objects look fake. The advice is expert practice.
- No measured cost table for bloom, depth of field or AO on current phones was found.
- No authoritative guidance on HDRI resolution was found, only the general advice to keep HDR images small.

## 5. Runtime performance and Core Web Vitals

### Takeaway
On first load, the danger is not the frame rate but the first frame: shader compilation, texture upload and long tasks. Show an image first, load the 3D code late, warm everything up behind the image, and swap only after a finished frame.

### Cited Findings

**Targets**

- 60 Hz leaves 16.66 ms per frame; plan for about 10 ms of own work — [web.dev](https://web.dev/articles/rendering-performance).
- LCP good at 2.5 s or less, poor above 4 s, at the 75th percentile — [web.dev LCP, updated 4 Sep 2025](https://web.dev/articles/lcp).
- INP good at 200 ms or less, poor above 500 ms. Clicks, taps and keys count; scrolling, hovering and zooming do not — [web.dev INP, updated 2 Sep 2025](https://web.dev/articles/inp).

**LCP and the hero**

- `canvas` is not in the list of LCP element types. Images, video posters, CSS `url()` backgrounds and text blocks are — [web.dev LCP](https://web.dev/articles/lcp).
- Chromium ignores elements with opacity 0, elements that cover the full viewport, and low-content placeholder images — same page. A full-screen poster or a blurred placeholder may therefore not count.
- An LCP element that is later removed keeps its LCP time unless a larger element renders — same page. Removing the poster after the swap does no harm.
- Recipe from a December 2026 article: poster with fixed dimensions, `srcset`, real `alt` text and `fetchpriority="high"`; start 3D after `load` in idle time (2,500 ms timeout); dynamic `import()`; skip with save-data, 2G or software WebGL; swap after the first drawn frame; pixel ratio about 1.5 on small screens and 1.75 elsewhere — [HackerNoon, 17 Dec 2026](https://hackernoon.com/how-to-ship-a-webgl-hero-without-hurting-page-load) [one user, no before/after data].
- Google's own Lighthouse example goes further and loads the viewer script only at the first mouse, touch, scroll or key event — [model-viewer Lighthouse example](https://github.com/google/model-viewer/blob/master/packages/modelviewer.dev/examples/lighthouse.html).

**First-frame stalls**

- `compileAsync` avoids stalls through `KHR_parallel_shader_compile`. Lights and environment must be set before the call — [WebGLRenderer docs](https://threejs.org/docs/pages/WebGLRenderer.html).
- Without that extension, `compileAsync` can resolve before linking is finished — [three.js forum, 28 Sep 2026](https://discourse.threejs.org/t/why-a-heavy-three-js-scene-tanks-pagespeed-and-it-is-not-your-javascript/94734) [one user].
- `initTexture` uploads a texture before first use, which avoids "noticeable lags" — [WebGLRenderer docs](https://threejs.org/docs/pages/WebGLRenderer.html). The upload itself still blocks [abstract] — [forum](https://discourse.threejs.org/t/is-there-a-way-to-await-webglrenderer-inittexture/26503).
- Measured example (particles, bloom, 14 shader programs): one task of 656 ms, PageSpeed 73 and TBT about 700 ms before; PageSpeed 97 and TBT 140 ms after a fence, per-program warm-up and split tasks — [forum, 28 Sep 2026](https://discourse.threejs.org/t/why-a-heavy-three-js-scene-tanks-pagespeed-and-it-is-not-your-javascript/94734) [one user; the author sells a related product].
- The same post notes that PageSpeed runs WebGL in software without a GPU, and that its score varies by 7–10 points between runs. Use the median of three.

**Memory, context loss, phones**

- WebGL gives no way to query available video memory, so budget conservatively, delete objects early, and release a finished context with `WEBGL_lose_context` — [MDN WebGL best practices](https://github.com/mdn/content/blob/main/files/en-us/web/api/webgl_api/webgl_best_practices/index.md).
- MDN also suggests a smaller back buffer, batching draw calls, mipmaps for every texture seen in 3D, and `device-pixel-content-box` to avoid moiré at fractional pixel ratios — same page.
- WebKit bug 300782 (15 Oct 2025, still NEW at the last activity on 11 March 2026): texture-heavy WebGL pages are killed by iOS under memory pressure and reload in a loop. No official limit is given — [WebKit](https://bugs.webkit.org/show_bug.cgi?id=300782).
- Pixel cost: ratio 3 draws nine times the pixels of ratio 1, ratio 2 four times (arithmetic).
- Heat: Android documents that a hot device lowers CPU and GPU clocks [abstract] — [Android](https://developer.android.com/games/optimize/adpf/gamemode/fps-throttling). A blog gives about 1,600 mW at 30 fps and 2,800 mW at 60 fps for mobile games, without naming a method, so treat it as weak [abstract] — [DEV](https://dev.to/gameoptim/mobile-game-power-optimization-why-30-fps-vs-60-fps-can-double-energy-usage-real-data-breakdown-110n).

**WebGL or WebGPU renderer**

- The three.js manual still calls `WebGPURenderer` experimental. It says `WebGLRenderer` is maintained and "the recommended choice for pure WebGL 2 applications", but will get no large new features — [manual](https://threejs.org/manual/pages/webgpurenderer.html) (read 25 Dec 2026) [primary].
- `ShaderMaterial`, `onBeforeCompile` and `EffectComposer` do not work in `WebGPURenderer` — same page.
- Measurement with 4,000 meshes on r183: first frame 32 ms with WebGL, 167 ms with WebGPU and 344 ms with the WebGL 2 fallback — [forum, 29 May 2026](https://discourse.threejs.org/t/webgpurenderer-2x-slower-cpu-and-5-10x-slower-first-frame-than-webglrenderer-on-many-mesh-scenes-r183-same-on-both-backends/91904) [one user, high-end laptop].
- Several blogs call it production-ready since r171, for example [Utsubo](https://www.utsubo.com/blog/webgpu-threejs-migration-guide) [vendor] [abstract]. This conflicts with the official manual; prefer the manual.

### Inferences
- For a single baked object, stay with `WebGLRenderer`. The reason to move would be screen-space AO, compute or TSL.
- Order for the page: poster → idle or near-viewport → import library and fetch model in parallel → set environment, lights and tone mapping → `compileAsync` → `initTexture` for each texture → one real render → swap → draw on demand.
- Adaptive quality should lower the pixel ratio while the object moves, then draw one sharp frame at rest. This suits on-demand drawing well.
- Loading at the first interaction protects the Lighthouse score most, but the user who interacts first has to wait. Near-viewport idle loading is the better compromise for a hero.
- Profile in a fresh browser profile: cached shaders hide the compile cost.

### Gaps
- No measured battery data for a Three.js hero on a phone was found.
- No official iOS memory limit exists in the sources read. Test on a real, older iPhone.
- CLS was not researched separately; reserving the size of the poster and canvas is standard practice.

## 6. Accessibility and user experience

### Takeaway
Level A and AA already require a pause control for automatic motion over five seconds, single-pointer buttons for every drag, keyboard operation and a text alternative. `prefers-reduced-motion` is necessary but does not replace the pause control.

### Cited Findings

| Criterion | Level | Meaning for a 3D object |
|---|---|---|
| [2.2.2 Pause, Stop, Hide](https://www.w3.org/WAI/WCAG22/Understanding/pause-stop-hide.html) | A | Motion that starts by itself, lasts over 5 s and is beside other content needs a pause, stop or hide control. Decorative motion is not exempt. Motion started by hover, focus or scrolling into view **counts as automatic** |
| [2.5.7 Dragging Movements](https://www.w3.org/WAI/WCAG22/Understanding/dragging-movements.html) | AA | Drag to rotate needs a click or tap alternative. Keyboard support alone does not satisfy it. W3C's example is a map with arrow buttons |
| [2.3.3 Animation from Interactions](https://www.w3.org/WAI/WCAG22/Understanding/animation-from-interactions.html) | AAA | Non-essential motion triggered by interaction, including parallax and scroll effects, can be turned off. `prefers-reduced-motion` is a listed technique (C39, SCR40) |

- HTML: authors must provide canvas fallback content with essentially the same function. Focusable elements inside `canvas` remain reachable by keyboard, and should map one-to-one to the interactive regions — [HTML Standard](https://html.spec.whatwg.org/multipage/canvas.html).
- Screen readers: developers report the best results from an `aria-label` with a role description on a focusable element, and arrow-key rotation; results differ between screen readers [abstract] — [three.js forum](https://discourse.threejs.org/t/accessibility-for-3d-websites/87092), [model-viewer issue 464](https://github.com/google/model-viewer/issues/464).
- model-viewer uses `touch-action="pan-y"` in its examples, so a vertical swipe over the model still scrolls the page — [loading examples](https://github.com/google/model-viewer/blob/master/packages/modelviewer.dev/examples/loading/index.html).

**Scroll control** — [Nielsen Norman Group, 6 August 2023](https://www.nngroup.com/articles/scrolljacking-101/) (qualitative usability test; number of participants not stated)

- Most participants were at least mildly disoriented, and some thought the page was broken.
- It was worst when scroll speed or direction changed while users had to read, and on mobile.
- It was tolerated best when it revealed useful information in steps.
- Advice: not above the fold, avoid it on mobile, keep text short, keep navigation visible, and leave normal sections between.
- Age: from 2023, but it concerns human behaviour and nothing newer that contradicts it was found.

### Inferences
- The workflow covers reduced motion but not the rest. Add: visible rotate-left and rotate-right buttons (they serve 2.5.7 and keyboard use together), a pause button for any auto-rotation or idle motion, and a text alternative that says what the object is.
- The cheapest way to meet 2.2.2 is to have motion that stops within five seconds, or none until the user acts.
- If the model is purely decorative, hide the canvas from assistive technology and keep the information in the page text.
- If the model carries information, such as parts or colours, repeat that information as HTML.
- Never capture the wheel for zoom on a landing page: it blocks page scrolling.

### Gaps
- W3C has no specific guidance for rotating a 3D object. The 2.5.7 reading above is by analogy with W3C's map example.
- No screen reader comparison dated 2026 was found.

## 7. Evidence: when does 3D help or hurt?

### Takeaway
Independent evidence supports 3D, AR and try-on tools when they reduce real uncertainty about a product (fit, size, look). The average effect is modest and depends on product and design. Many users never touch such viewers. I found no controlled test of a decorative 3D hero.

### Cited Findings

**Independent or peer-reviewed, positive or conditional**

- Randomised field experiment, virtual fit information at an online clothing retailer: higher conversion and order value, lower fulfilment cost from returns and multiple sizes [abstract, no effect sizes seen] — [Gallino & Moreno, MSOM 2018](https://pubsonline.informs.org/doi/fpi/10.1287/msom.2017.0686).
- Two large field experiments plus a laboratory experiment, virtual fitting rooms: a substantial positive effect on sales and fewer returns, but **counterproductive when used improperly**, such as personalised try-on beside conventional pictures [abstract] — [Yang & Xiong, JMIS 2019](https://jmis-web.org/articles/1444).
- Observational data from a cosmetics retailer (160,400 customers, 19 months): purchase rate nearly 20% higher for users of AR — [Kellogg Insight](https://insight.kellogg.northwestern.edu/article/selling-niche-products-augmented-reality). Users chose AR themselves, so the difference is not proof of cause. The American Marketing Association's summary calls the overall impact small, strongest for less popular, niche and expensive products [abstract] — [AMA, 2021](https://www.ama.org/2021/04/20/augmented-reality-in-retail-and-its-impact-on-sales-2/).
- Natural experiment, home furnishing retailer: AR raised online sales of larger products, where spatial fit is uncertain [abstract; size of the effect not seen] — [Pfaff & Spann, 2025](https://epub.ub.uni-muenchen.de/128040/).
- Laboratory study, 144 participants: a 3D store interface gave more flow, satisfaction, time spent and patronage intention than 2D [abstract] — [2019 record](https://experts.umn.edu/en/publications/effects-of-3d-vs-2d-interfaces-and-product-coordination-methods/).

**Independent, negative or limiting**

- Baymard usability testing: **83% did not try the 360-degree view** where it was offered, and 59% consistently skipped product videos. A subset liked them very much. Baymard's conclusion is that these supplement a good set of images and do not replace it — [Baymard](https://www.baymard.com/ecommerce-design-examples/video-and-360-views) (undated; research firm that sells access to its full reports).
- User study, 39 participants, stereoscopic 3D shop interface vs 2D: 2D was significantly better in efficiency, satisfaction and overall usability [abstract] — [El Profesional de la Información, 2018](https://ddd.uab.cat/pub/artpub/2018/234636/proinf_a2018v27n5p1116.pdf). Stereoscopic 3D is not the same as a WebGL model, so this transfers only partly.
- More visual tools are not always better: greater use of alternative photos was associated with more returns and lower net sales, and colour swatches had no effect on returns [abstract] — [De, Hu & Rahman, ISR 2013](https://pubsonline.informs.org/doi/10.1287/isre.2013.0487).
- Three experiments found higher purchase intention for a 360-degree image, but the advantage weakened for mentally busy users. **Caution:** the repository page says "This paper has been withdrawn". It is unclear whether this means the repository copy or the article, so do not rely on it until checked — [Bryant University](https://digitalcommons.bryant.edu/mark_jou/125).

**Loading time**

- Google reported that 53% of mobile visits are likely to be abandoned when a page takes longer than 3 s (2016) [abstract] — [Google](https://blog.google/products/admanager/the-need-for-mobile-speed/).
- Google/SOASTA (2017): the probability of a bounce rises by 113% as load time goes from 1 s to 7 s; a model prediction, not an experiment [abstract] — [Think with Google](https://business.google.com/uk/think/marketing-strategies/mobile-page-speed-load-time/).
- Both are correlational, old and published by a company with an interest in speed. The direction is still accepted, but the exact numbers should not be quoted as current.

**Vendor claims (self-reported; not evidence of cause)** — all read as search extracts

- Shopify, Rebecca Minkoff: visitors who interacted with a 3D model were 27% more likely to order — [Shopify](https://www.shopify.com/case-studies/rebecca-minkoff).
- Sketchfab, Made.com: customers who engaged with a 3D model were 25% more likely to buy — [Sketchfab](https://sketchfab.com/blogs/enterprise/ecommerce/3d-viewer-furniture-made-com).
- Binkies, O2 Czech Republic: 14.48% conversion lift — [Binkies](https://binkies3d.com/case-studies/o2-cz).
- The first two compare users who chose to interact with users who did not. Interested buyers interact more, so the figure overstates the effect.

### Inferences
- 3D is justified when turning, configuring or sizing the object answers a buyer's question. For atmosphere only, a rendered picture or short video gives most of the benefit at lower cost. This supports step 1 of the existing workflow ("no turning or interaction: render a picture").
- Never hide essential information inside the viewer, because most users may not open or turn it.
- To learn the effect on a specific page, run an A/B test of poster only against poster plus 3D, for all visitors. Do not compare interacting with non-interacting visitors.

### Gaps
- No controlled experiment on a decorative WebGL hero was found, in either direction.
- No peer-reviewed 2025–2026 field experiment on ordinary turnable 3D product viewers was found. The closest work concerns AR and virtual try-on, which are different tools.
- Full texts at INFORMS, HKU and LMU Munich could not be opened, so effect sizes are missing.

## 8. Checklist to compare with the workflow

### Takeaway
Each line is a check with a number or a yes/no answer. "New" means that the existing workflow does not contain it.

### Cited Findings
Sources for each line are in the section named in the last column.

| # | Check | Limit or answer | Status | Section |
|---|---|---|---|---|
| 1 | Total `.glb` size | ≤ 3 MB (Khronos), about 4 MB (Shopify) | New number | 2 |
| 2 | Triangles | ≤ 150,000 mobile, ≤ 250,000 desktop | New number | 2 |
| 3 | Draw calls | < 20 target for one item on mobile | New | 2 |
| 4 | Texture size | ≤ 2048²; ORM often half the width of base colour | New number | 2 |
| 5 | GPU texture memory | Calculate w × h × 4 × 1.333 per WebP, PNG or JPEG texture | New | 3 |
| 6 | WebP or KTX2 | Decide by memory and session length; KTX2 option exists in Blender 5.3 | Change | 1, 3 |
| 7 | Meshopt form | EXT by default; KHR only from Three.js r183 | New | 1, 3 |
| 8 | glTF Validator | No errors | New | 3 |
| 9 | Edges bevelled, roughness varied | Yes | New | 4 |
| 10 | Base colour 30–243, metalness 0 or 1 | Yes | New | 4 |
| 11 | No occlusion baked between moving parts | Yes | New | 4 |
| 12 | Same view transform in Blender and page | Yes | Confirmed | 4 |
| 13 | Look checked again after a Three.js upgrade | Yes; AO, PMREM and ambient light changed up to r188 | Change | 1 |
| 14 | Poster is a real `<img>`, high priority, fixed size, not full viewport | LCP ≤ 2.5 s | Extend | 5 |
| 15 | 3D code loaded late, by dynamic import | Yes | New | 5 |
| 16 | `compileAsync`, `initTexture`, one render, then swap | Yes | New | 5 |
| 17 | Own frame work | about 10 ms of 16.66 ms | New number | 5 |
| 18 | Pixel ratio | ≤ 2; about 1.5 on phones is reasonable | Refine | 5 |
| 19 | Context loss returns to the still picture | Yes | New | 5 |
| 20 | Skip 3D for save-data and software WebGL | Yes | New | 5 |
| 21 | Drag has button alternatives | WCAG 2.5.7 AA | New | 6 |
| 22 | Automatic motion ≤ 5 s or has a pause control | WCAG 2.2.2 A | New | 6 |
| 23 | Text alternative and keyboard operation | Yes | New | 6 |
| 24 | Page scroll not captured | Yes | New | 6 |
| 25 | Tested on a real, older iPhone and a mid-range Android phone | Yes | New | 5 |

### Inferences
- Highest value for least work: 5, 14, 16, 21 and 22.
- The number in line 18 for phones comes from one article and is a starting point, not a standard.

### Gaps
- None of these limits was tested on the project's own models in this research.
