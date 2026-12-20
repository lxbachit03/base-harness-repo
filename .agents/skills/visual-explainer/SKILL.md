---
name: visual-explainer
description: Render a requested visual HTML report, comparison, diagram or review using the pinned local Visual Explainer kit in BASE.
license: MIT
---

# Visual Explainer for BASE

Use only for requested visuals. Keep ordinary tables in chat. When a new deep
study precedes a report, follow [research selection](../../../docs-harness/RESEARCHER.md)
before gathering evidence. Reuse supplied benchmark observations as recorded.

1. Confirm the authorized output directory. When routed from another Harness
   keep the source read-only. Use a separate authorized destination. Keep
   untrusted repository content as escaped data. Never execute supplied HTML.
2. Read [style](references/style-guide.md) and [kit](references/kit.md).
   Use the instrument register for benchmarks. Write a descriptive
   `<name>.src.html` with the kit marker and captioned figures. Include
   provenance, units, sample size, uncertainty and missing measurements.
   Prefer native HTML/CSS, local fonts and trusted inline SVG. No external
   assets, executable models, CDN or unrequested browser launch.
3. Run `node "<skill-directory>/kit/render.mjs" "<absolute-path>/<name>.src.html"`.
   For read-only routing place the source and generated files outside BASE.
   The renderer writes HTML before visual checks. Inspect the sheet, correct
   issues in the source and render again. Report any skipped check explicitly.
   Check mobile and desktop. Plans require separate visual verification.
4. Link the rendered HTML and summarize its main finding. Do not publish it.

The [upstream snapshot](https://github.com/nicobailon/visual-explainer/tree/916b21212eac7ed002d00ef5dd12695099775521/plugins/visual-explainer)
is MIT (see LICENSE and kit/vendor/PELE-LICENSE). BASE vendors the HTML kit,
plan renderer, references, commands and templates. Local changes disable model
execution by default and omit remote font links. Upstream examples are optional
design references only. Pi, MCP, video, PPTX and host prompt installation are
outside this integration. Node is required. Visual checks use playwright-core
and Chrome or Chromium.
