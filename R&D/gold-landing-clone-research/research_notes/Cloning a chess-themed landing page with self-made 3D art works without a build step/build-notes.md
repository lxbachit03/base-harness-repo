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
- Marble pictures are 1254 x 1254, studio panoramas 1774 x 887.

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

## How to repeat

1. Page: `python -m http.server 8080 --bind 127.0.0.1` in the project folder.
2. Stills, video, model: `python tools/save_server.py`, then open `tools/render-art.html`, `tools/render-art.html?video` or `tools/export-glb.html` on port 5181.
3. Model check: the Blender command in the project `README.md`.

## Gaps

- Not tested: Safari, Firefox, a real phone, weak GPUs, reduced motion.
- The comparison between the page king and the exported king was visual, not measured.
- Facts about the original site were read on 2026-12-24 and can change.
