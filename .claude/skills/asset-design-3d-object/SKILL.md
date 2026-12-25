---
name: asset-design-3d-object
description: Blender to web. Model in Blender, export a checked .glb and show it with Three.js. Use when a web page needs a 3D model, when a .glb looks wrong on a page, or when a page must match a Blender render.
---

# Asset Design: 3D Object

The `.glb` is a **lossy** hand-off: it carries shape, image textures, a few material
numbers and animation. Everything else is baked into images before export or rebuilt in
Three.js after it. The exporter drops most of the rest without a message, so the file
itself is the proof, not the exit code.

For a `.glb` that already exists and looks wrong, follow
[wrong-look.md](references/wrong-look.md) instead of the steps.

Facts here were tested with Blender 5.3.1 and Three.js 0.170.0.

## 1. Choose the route

| The page needs | Route |
| :--- | :--- |
| No turning or interaction | Render a picture or video in Blender; stop there |
| Only a viewer to turn one model | Steps 2 to 4, then `<model-viewer>` |
| Simple lathe-like or data-driven shapes | Write the geometry in Three.js; go to step 5 |
| A distinct shape with interaction | All steps |
| Exactly the Cycles look | Pre-rendered frames, one per angle; live Three.js only comes close |

Tell the User the route and its reason in one line. Done when one row is chosen.

## 2. Model

Work through `blender -b --factory-startup --python <script> -- <args>` unless the User
models by hand; tell them it runs without a window. Save the `.blend` as the source.

- Real size in metres, base at height 0, origin at the turning point, scale applied.
- One clear object name per part the page moves or recolours.
- UVs without overlap on every part that gets a baked image.

Done when the `.blend` is saved and a test render shows the intended shape.

## 3. Bake

List each material input and where its value comes from. An input survives as a constant
or as an image texture wired to Principled BSDF. Bake every other one with Cycles:

- **Colour**: wire the colour into an Emission shader and bake `EMIT`. A `DIFFUSE` bake
  turns metal black.
- **Metallic**: also through Emission; it has no bake type. **Roughness**: `ROUGHNESS`.
- **Normal**: `NORMAL`, for bump and high-poly detail.
- **Occlusion** (optional): `AO`. It darkens creases that Three.js leaves too bright.

Pack occlusion, roughness and metallic into the red, green and blue of one image. Set it
and the normal map to `Non-Color`. Occlusion reaches the file only through a node group
named `glTF Material Output` with an input named `Occlusion`.

Subsurface has no place in the file: approximate it in the colour or accept the loss.

A failed bake can still end with exit code 0 and leave a blank image, so open every baked
image.

Done when every input on the list is a constant or an image that shows its pattern, and a
render with the baked materials looks like the original.

## 4. Export and check

`bpy.ops.export_scene.gltf` with `export_format='GLB'`. Off by default, so set when needed:
`export_apply` (modifiers), `use_selection`, `export_cameras`, `export_lights`. Area lamps
and world light never export; plan the light in step 5.

To shrink the file, use the exporter first, since it needs no install:
`export_image_format='WEBP'`, `export_meshopt_compression_enable`,
`export_draco_mesh_compression_enable`. Smaller images usually save more than either mesh
option, and each mesh option needs its decoder on the page. `WEBP` stores no PNG or JPEG
copy: Three.js reads it, but keep `AUTO` for a file that other viewers open.

Then read the JSON chunk of the `.glb` and compare it with the step 3 list: parts, point
counts, textures per material, factors, extensions. A material that has lost its texture
shows up as plain white here. The JSON proves that a texture exists, not what it shows: take
each image out of the `.glb` and look at it. Record the file size.

The warning "More than one shader node tex image used for a texture" is expected for the
packed image of step 3.

Done when every item on the list is in the file or named as an accepted loss.

## 5. Show

- Serve the page over HTTP. Pin the Three.js version, addons included.
- `GLTFLoader` sets the colour space of its textures; set it by hand only on textures you
  load yourself. Call `setMeshoptDecoder`, `setDRACOLoader` or `setKTX2Loader` when the file
  lists that extension.
- Give the scene an environment map. Metal without one is black.
- Occlusion maps dim environment light only. A directional light needs a shadow map.
- Match the tone mapping to Blender's view transform: `AgX` (Blender's default) with
  `AgXToneMapping`, `Khronos PBR Neutral` with `NeutralToneMapping`. AgX mutes strong
  colours such as gold; choose Neutral on both sides to keep them.
- Put a still picture under the canvas. It stays when WebGL fails and for reduced motion.
- Draw only when something moved and the canvas is on screen; cap the pixel ratio at 2.

When the page must look like a Blender render, follow
[match-cycles-light.md](references/match-cycles-light.md).

Done when screenshots show the model at desktop width, at phone width and after a turn, and
the console is clean.

## 6. Compare and report

Put a Blender render and a page screenshot side by side, same angle. Name each visible
difference as fixed or accepted. Measure frame times while the model moves, in a visible
tab.

Report the route, file size, accepted losses, frame times and what was not tested, such as
real phones, other browsers and weak graphics cards.
