# Coordinator checks (2026-12-25)

These checks override the other notes where they differ. "Page text" means the figure was found in the text of the page itself, not in a summary.

## Local test: KTX2 from Blender

Blender 5.3.1 (build of 2026-12-08), background mode; a sphere with two generated 2048 x 2048 images (colour, roughness); shown with Three.js 0.170.0, `WebGLRenderer`, on an RTX 3060 PC in the built-in Chromium browser.

| Export | File | GPU bytes per 2048 x 2048 image | Load time (one run) |
| --- | --- | --- | --- |
| PNG (`AUTO`) | 1,388,016 bytes | 22.4 MB (computed, with mipmaps) | 53 ms |
| WebP (`export_image_format='WEBP'`) | 738,228 bytes | 22.4 MB (computed, with mipmaps) | 46 ms |
| KTX2, default options | 5,876,692 bytes | not loaded | not measured |
| KTX2 + `export_use_ktx_compression=True`, `export_compressed_images_fallback=False` | 2,004,824 bytes | 4.2 MB (read from the loaded texture, format 36492, BPTC) | 321 ms, transcoder start included |

- The KTX2 file loads in Three.js 0.170.0 with `KTX2Loader`. GPU memory per image falls by about 5 times.
- **Fault found:** the KTX2 images hold one mip level only (`levelCount` 1 in the header). Three.js cannot make mipmaps for compressed textures, so the sphere looked speckled beside the PNG and WebP ones, which looked the same as each other.
- The PNG copies stayed in the file even with the fallback option off, in this configuration (`export_image_format='AUTO'`).
- `export_image_format='KTX2'` is refused: the enum has only AUTO, JPEG, WEBP, NONE.
- So the built-in KTX2 option is not ready to recommend as is. A separate tool that writes mipmaps (glTF-Transform with KTX-Software, or gltfpack) is the likely route; not installed and not tested.
- Test images are synthetic grids; real marble may compress differently.

## The DemoGold king file

`king.glb`: 4,451,612 bytes, 107,776 triangles, 5 meshes, six images (three PNG, three JPEG). Computed GPU memory with mipmaps: 123 MB, of which two 2048 x 4096 images take 44.7 MB each. Against the Khronos single-item target (3 MB, 150,000 triangles, 2K textures) it passes on triangles and fails on file size and texture size. The live page does not load this file: it builds the king in Three.js code, so this is a finding about the export, not about the page.

## Re-checked against page text

Correct as noted: Aether 1 (AO-only bake, glass matcap, 7.5%, 60 FPS on iPhone SE 2020; no Webby claim on that page); Deguigne (8.8 MB to about 3 MB, four quality levels, WebGPU with WebGL 2 through TSL); Clipo (63 KB gzipped; 1.66 to 0.71 ms after removing transmission; 4096² atlas about 64 MB on the GPU; a script sends Python into the running Blender over a socket); Emotion Agency (78,400 particles; 1,555 ms to 1.5 ms); OPTIKKA (1,182 / 880 frames; stuttering given as a drawback of video); Lusion Oryzo (900,000 splats had flaws; 78,233 / 44,683 used; image sequences and video lacked interactivity, real-time PBR fell short); What the Rain Saw (14 fps at 720p on an integrated Intel GPU, Adreno 610 lost its context); Bruno Simon (TSL, WebGPU, ETC1S, UASTC, Draco); Awwwards winners (Lando Norris, Messenger, Immersive Garden); BlenderWorld (42.2% for GPT-6-Astra, 25.6% for Opus-5); 3DHarnessBench (0.813 to 0.856 with part measurements, row "MV + Parts"); Baymard (83%, 59%); Hunyuan3D-2.1 licence (excludes EU, UK, South Korea); three.js manual ("experimental state"; WebGLRenderer "recommended choice for pure WebGL 2 applications"); migration guide entries for r181, r183, r187, r188; npm dates (0.170.0 on 2024-10-31, 0.188.0 on 2026-12-21); glTF registry (`KHR_gaussian_splatting` ratified, subsurface still initial draft); caniuse WebGPU 86.74% full and 3.25% partial; web.dev LCP (canvas not in the element list; full-viewport elements ignored in Chromium); WCAG 2.5.7 (separate from keyboard accessibility, needs a single-pointer way).

Important detail on AI agents: "What the Rain Saw" was built from Python scripts through the Blender MCP server **with Claude**, light baked in Cycles, compressed with glTF Transform. "6G Studio" was built with Claude Code and Three.js around a 3D avatar made in Meshy. Deguigne also names Claude for optimisation. So the Blender-script-plus-bake practice of this repository is the same as that of published 2026 work.

Details on WebGPU support from caniuse: Safari on macOS is partial because it is on by default only on macOS 26 or later; Firefox is on by default only on Windows and on macOS 26 or later with Apple Silicon.

Not re-checked by the coordinator: prices, AI-generator versions and licences other than Hunyuan3D-2.1, engine bundle sizes, splat frame rates, the academic effect studies, Khronos budget table (read by the researcher from a mirror).
