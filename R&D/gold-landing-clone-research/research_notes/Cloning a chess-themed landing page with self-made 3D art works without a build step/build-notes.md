# Build notes: DemoGold landing page

Takeaway: a static page plus a browser-side render toolchain covers layout, motion, stills, a live 3D model, a loop video and a Blender export. Nothing was installed.

Paths below are relative to `mock-sources/gold-landing/` (ignored by Git, local to this machine). Working copy at the time of writing: `D:/repos/gold-landing`.

## Versions

| Part | Version | Loaded from |
| :--- | :--- | :--- |
| GSAP and ScrollTrigger | 3.15.0 | jsDelivr |
| Lenis | 1.3.4 | jsDelivr |
| three.js | 0.170.0 | jsDelivr; page loads it only on desktop with a mouse |
| mp4-muxer | 5.2.2 (MIT) | jsDelivr; recording tool only, not the page |
| Blender | 5.3.1 | already installed; used for the check only |

## Models and materials (`js/chess3d.js`)

- Lathe outlines for king, queen, bishop, rook, pawn. The knight is an inflated side silhouette.
- `stone()` patches `MeshPhysicalMaterial` with `onBeforeCompile`. Without photos the marble is a noise formula; with photos `slab()` projects one picture from three axes with a noisy blend.
- `ore()` measures `(r - b) / r` to find gold, then raises metalness to 0.95 and roughness to about 0.27. This needs neutral grey stone and one saturated gold, which the image brief asked for.

## Generated pictures

- Made by `gpt-6.3-astra`, effort max, in Codex through HAD, read-only sandbox, built-in image tool. The final text reports were not visible on screen; every picture was reviewed by eye.
- Eight PNG files and both briefs are in `ai-originals/`; names say which were used or rejected.
- Marble pictures are 1254 x 1254, studio panoramas 1774 x 887. The page stopped using the studio picture on 2026-12-25 (see "Live king lighting").

## Video (`tools/render-art.html?video`)

- 420 frames at 30 fps, 1600 x 782, rendered at 1.5x and scaled down.
- All motion is a function of `sin` and `cos` of one turn; dust grains rise a whole number of rounds. Mean pixel difference between last and first frame 2.36, between two near frames 1.39 (0 to 255 scale).
- WebCodecs `VideoEncoder`, H.264 `avc1.640028`, 1.6 Mbit/s target: 2,791,299 bytes. At 2.6 Mbit/s it was 4,585 KB.
- The page sets the source within 300 px of the section and pauses it outside that range. `cta.webp` stays below it as the fallback.

## Blender export (`tools/export-glb.html`)

- `bakeMaterial()` draws each stone part in its texture layout with the same `slab()` and `ore()` code as the page.
- Lathe texture rows are respaced by real outline length; otherwise short curves take most of the texture.
- Colour is JPEG, sRGB. Metal and roughness share one PNG, linear. Clearcoat uses the glTF extension.
- `PARTS` in the export file must keep the order of parts in `king()`; a different count stops the export.

| Object | Points | Texture |
| :--- | :--- | :--- |
| Body | 40,506 | 2048 x 4096 |
| Plinth | 7,740 | 2048 x 1024 |
| Ball | 3,185 (3,183 in Blender) | 1024 x 1024 |
| NeckRing | 3,225 | plain gold |
| Collar | 580 | plain gold |

`king.glb`: 4,451,612 bytes, SHA-256 `dbe21468ba9812372cddc680e92157a59968fe0ea85385d8fc5a70fde519d3c0`.
Blender import: size 2.04 x 2.04 x 6.35, bottom at 0, six images with correct colour spaces, Cycles render without errors.

## Cycles trial (`cycles-trial/`)

- `cycles_king.py` imports `king.glb`, adds three area lamps, a dim grey world and the page camera (14 degrees, 27.5 units away). White stone gets a subsurface weight of 0.08. No floor. View transform Khronos PBR Neutral, 1188 x 1785, transparent, denoised.
- Chosen look `final`; looks `a`, `b` and `c` were tried and stay in the script.

| Lamp | Place in Blender | Size | Power | Same lamp in three.js (`x, z, -y`) | Radiance |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Softbox | -10, -6, 8 | 4.5 x 6 | 1500 W | -10, 8, 6 | 17.7 |
| Strip | 8, -3, 4.5 | 0.9 x 8 | 520 W | 8, 4.5, 3 | 23 |
| Overhead | 0, 2, 13 | 5 x 3 | 330 W | 0, 13, -2 | 7 |

Radiance is `power / (pi * area)`. World strength is 0.15 in both.

- `king-studio.blend` (4,272,642 bytes) holds the scene with packed pictures, 192 samples. It reopened in Blender 5.3.1 in background mode and in a window.
- F12 in the window, 192 samples, same scene: 44.80 s with Cycles Render Devices set to None, 10.48 s with OptiX on an RTX 3060. One run each. The device choice is a Blender preference on this machine, not part of the file.
- `king-f12.png` is the 44.80 s render, saved from the window. `king-cycles.png` came from the script.

## Live king lighting (`js/chess3d.js`)

- `LAMPS` and `studio()` build a small scene with three bright planes and turn it into the environment map (PMREM). It replaces `studio.webp` and `brighten()`.
- The environment map casts no shadows. `SOFT` scales its diffuse part by 0.62, and two directional lights at the Softbox and Strip places add shape: key 1.85 with shadows, rim 1 without.
- White stone clearcoat 0.85; black stone clearcoat 0.6 and environment intensity 0.6, because the strip reflection on the plinth was too hard.
- `lamps` is on only after `loadPhotos()`, so the other stills keep their old light. `hero.webp` and `hero-blur.webp` were rendered again; `king.glb` was not exported again.
- Remaining difference from Cycles: no light bounces between surfaces, so the area under the collar is darker.

Frame times at 1440 x 900 in the app's browser pane, RTX 3060, Blender also open, 150 frames per run:

| Run after page load | King | Median | 95th percentile | Longest |
| :--- | :--- | :--- | :--- | :--- |
| Load 1 | turning | 33.4 ms | 483.7 ms | not recorded |
| Load 2, run 1 | still | 33.4 ms | 366.9 ms | 517 ms |
| Load 2, run 2 | turning | 33.4 ms | 33.5 ms | 34 ms |
| Load 2, run 3 | still | 33.3 ms | 33.5 ms | 50 ms |
| Load 2, run 4 | turning | 33.4 ms | 33.5 ms | 34 ms |

The stalls also came with a still king. Their cause is not known. The old light reached about 60 frames per second in an earlier session; it was not measured again under these conditions.

## Trophy (`mock-sources/trader-trophy/`, first page version: `js/trophy.js`)

The page now shows pre-rendered pictures; see "Trophy turntable". The page parts of this section describe the Three.js version, still reachable with `?trophy=3d`.

Pictures: `gpt-6.3-astra`, effort medium, Codex 0.180.0 through HAD, read-only sandbox, built-in image tool. Four files for three requests; the bull was drawn twice. Brief: `build/astra-brief.txt`. The worker's final text was not visible; every picture was reviewed by eye.

Blender 5.3.1 through Blender MCP 1.0.3. The session had no `mcp__blender__*` tools, so a standard MCP client (`build/run.py`) called the same server. This does not count as replay C of #241. Renders, exports and checks ran headless.

- Lathe parts come from measured outlines with rounded corners. The medallion is a grid pushed along the bowl's surface normal by the height picture: 0.7 mm base, up to 9.5 mm more.
- Weighted normals on the numeral and the candles keep the flat faces flat.
- Cycles, view transform Khronos PBR Neutral, OptiX, 96 samples, 1000 x 1400: 8 to 10 s per picture.

| Export | Size | Triangles | Draw calls | Note |
| :--- | :--- | :--- | :--- | :--- |
| First, all parts | 6.00 MB | 170,532 | 25 | PNG marble |
| Joined, relief decimated to 0.35 | 2.86 MB | 134,177 | 8 | jagged streaks above the bull's head |
| Final, relief rebuilt at 150 cells | 3.13 MB | 149,332 | 8 | `trophy.glb`; slightly over the skill's 3 MB limit |
| Final with `EXT_meshopt_compression` | 1.25 MB | 149,332 | 8 | the page's file; needs `MeshoptDecoder` |

SHA-256: `trophy.glb` `723d1e526f57ac385eff517c7c0f4a0da8c1b8ae7ba854bc398321ae5e4ee044`; page file `c7e30cbd48d841dc7c63794919e2da306b3b63b4e7c80f5ba3c2a1a64a5747f3`.

Page light: seven Blender area lamps as bright planes in the environment map, radiance `power / (pi * area)`, no directional light and no shadow map. Two tall strips and a brighter floor are not in Blender; they stand in for bounced light. A radial gradient plane is the contact shadow.

Behaviour: `trophy.webp` is the page's own first frame, 900 x 1080. The model loads within 600 px of the screen, not with reduced data. One greeting turn, skipped with reduced motion. Drawing stops when nothing moves.

Checks on the page:

- Emulated 1440 x 900, 768 x 1024 and 375 x 812; no sideways overflow and no console error from the final files.
- Button turn and mouse drag at 1440 x 900. Forced context loss showed the picture; restore brought the model back.
- Reduced motion in headless Chrome over DevTools (`build/reduced-motion-check.mjs`): two screenshots 0.7 s apart were identical, and a button press changed the picture.
- Frame time 31.3 ms while turning and 31.2 ms with the trophy still, so the browser pane was the limit; the trophy's own cost is unknown.
- `build/rebuild.py` steps gave the same object places, vertex counts and material slots as `trophy.blend`; lamps' power and pixels were not compared.

Known limits: the numeral reads mirrored from behind, and the sample chat bubble can cover the right turn button at some scroll positions.

## Trophy turntable (`js/trophy-frames.js`, current page version)

- `build/turntable.py`: 72 pictures, 5 degrees apart, Cycles, 128 samples, 900 x 1080, transparent, floor as shadow catcher, same camera as the page. The trophy turns; lamps and camera stay.
- `build/encode.py`: WebP quality 75 at 900 and 600 px wide. Shadow alpha below 0.1 is dropped, alpha has 32 levels, and edges fade. One tested picture at 900 px: 139 KB (quality 72) before this cleaning, 52 KB (quality 75) after.
- Sets on disk: 3,144,500 bytes (900) and 2,160,756 bytes (600). The page takes the 900 set when stage width times pixel ratio, capped at 2, is over 660.
- Loading: `900/00.webp` as a normal image, eight views near the screen, then the rest. At most 24 decoded pictures stay in memory. A failed picture gets one more try, then its neighbour shows. Reduced data keeps the first picture.
- Checks in headless Chrome (`build/turn-check.mjs`): 1440 x 900 at pixel ratio 1 and 2, 375 x 812 at 2, 768 x 1024 with reduced motion. Button and drag changed the picture; no sideways overflow; no console errors. With 11 pictures blocked it still turned.
- Trophy transfer: 2.23 MB, 3.22 MB at 1440 x 900 with pixel ratio 2. Three.js version: 1.37 MB without the library.
- Median frame gap 31 ms, the same as with the trophy still, so the browser was the limit. Longest gap 94 to 125 ms in runs with the greeting turn (219 ms with blocked pictures); cause not studied.
- Four browsers at once overloaded `save_server.py`; the parallel checks used a temporary server with a longer queue.

## How to repeat

1. Page: `python -m http.server 8080 --bind 127.0.0.1` in the project folder.
2. Stills, video, model: `python tools/save_server.py`, then open `tools/render-art.html`, `tools/render-art.html?video` or `tools/export-glb.html` on port 5181.
3. Model check: the Blender command in the project `README.md`.
4. Cycles picture or scene: `blender -b --factory-startup --python cycles_king.py -- <king.glb> <out.png or out.blend> 192 final`, with full paths.
5. Trophy: the commands in `mock-sources/trader-trophy/README.md`.

## Gaps

- Not tested: Safari, Firefox, a real phone, weak GPUs. Reduced motion was tested for the trophy only.
- The comparisons between the page king, the exported king and the Cycles king were visual, not measured.
- Frame rate of the old and new light under equal conditions, and the cause of the stalls after page load.
- Facts about the original site were read on 2026-12-24 and can change.
