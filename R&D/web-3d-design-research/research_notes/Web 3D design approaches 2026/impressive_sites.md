# Impressive 3D websites of 2025-2026 and how they were made

Method note: about 19 search and fetch calls, mostly Codrops case studies written by the makers. Page text was read through a summarising fetch tool, so numbers are the tool's reading of the page. Re-check any figure before quoting it. Today is 2026-12-25. Figures are self-reported by the makers unless stated.

## Which 3D sites won or were nominated in 2025-2026, and how each was made

### Takeaway
Awwwards, FWA and Webby award status could be confirmed for only a few sites. The best-documented builds come from Codrops case studies by the makers. Across them, the stack is Three.js (raw or React Three Fiber), GSAP, Lenis, with Blender or Cinema 4D baking, Draco/Meshopt/KTX2 compression, and quality tiers. I could not confirm the Awwwards Site of the Year 2025 or 2026 winners or the nominee lists.

### Cited Findings
Cases are numbered 1-12. "Award" lines say what a source actually states.

1. **Aether 1 earbuds, OFF+BRAND (Codrops, 2025-08-06).**
   - Stack: Three.js, GSAP, Lenis, Web Audio, Webflow front end. Cinema 4D, Blender, Redshift, Midjourney and Figma were used for concept and baking. — [Codrops](https://tympanus.net/codrops/2025/08/06/building-aether-1-sound-without-boundaries/)
   - Pipeline: animation baked and exported as .glb, about 200 keyframes between each of 7 scroll anchors; ambient occlusion baked on merged meshes; one camera on two circular paths. — [Codrops](https://tympanus.net/codrops/2025/08/06/building-aether-1-sound-without-boundaries/)
   - Lighting: not fully baked because the product rotates. Only AO is baked; real-time physical material with a glass matcap, Fresnel edges, faked bloom (camera-facing plane with a pre-made texture) and shader-faked depth of field. — [Codrops](https://tympanus.net/codrops/2025/08/06/building-aether-1-sound-without-boundaries/)
   - Signature effect: GPU particle flow fields (GPGPU) and a fluid cursor effect run at 7.5% resolution; looping scroll scenes blended in post-processing. — [Codrops](https://tympanus.net/codrops/2025/08/06/building-aether-1-sound-without-boundaries/)
   - Performance (self-reported): steady 60 FPS including on an iPhone SE (2020); invisible low-poly proxies are used for raycasting. — [Codrops](https://tympanus.net/codrops/2025/08/06/building-aether-1-sound-without-boundaries/)
   - Award CONFLICT (round 2): OFF+BRAND's own Codrops text says Aether 1 won the 2025 Webby for Best Use of Animation or Motion Graphics, but a search of Webby and Webflow pages found no such entry; it found a Webflow award (Best Animated Experience) for Aether1 and a different 2025 Webby winner in that Craft category. Treat the Webby claim as UNCONFIRMED (agency's claim only). — [Codrops OFF+BRAND story, 2026-08-17](https://tympanus.net/codrops/2026/08/17/creativity-at-enterprise-scale-without-compromise-the-offbrand-story/), [Webflow awards page](https://webflow.com/webflowconf/webflow-awards-recipient/aether1), [Webby 2025 winners release](https://www.webbyawards.com/press/press-releases/29th-annual-webby-awards-announce-2025-winners/)

2. **Lando Norris site, OFF+BRAND.**
   - Awwwards lists it as Site of the Day; the Awwwards "Site of the Year 2025" badge appeared only in scraped listing snippets, so treat it as unconfirmed. — [Awwwards](https://www.awwwards.com/sites/lando-norris)
   - The agency's head of development predicted it would be Site of the Year; no award is confirmed in that text. It was a hero experience built in under two months. — [Codrops OFF+BRAND story](https://tympanus.net/codrops/2026/08/17/creativity-at-enterprise-scale-without-compromise-the-offbrand-story/)
   - Technique is not documented by the makers. Third-party summaries say Three.js with depth maps, custom shaders and CSS masking for a pseudo-3D portrait, and a community recreation uses React Three Fiber and GLSL. These are second-hand. — [Syntax summary via search](https://recapio.com/digest/this-website-is-insane-stack-explained-by-syntax), [community recreation](https://flavioow.github.io/threejs-depth-portrait/)

3. **Emotion Agency site (Codrops, 2026-12-18; launched 2026-09-03).**
   - Stack: Nuxt 4, Vue 3, Three.js with postprocessing, GSAP ticker as the only clock, Lenis, Howler/Web Audio. One scene renders at a time. — [Codrops](https://tympanus.net/codrops/2026/12/18/emotion-agency/)
   - Assets: Draco geometry, KTX2 or WebP textures; a Sketchfab interior reworked; procedural sakura tree. Blender is not mentioned. — [Codrops](https://tympanus.net/codrops/2026/12/18/emotion-agency/)
   - Lighting: one directional light plus fog colour; day/night is a single 0-to-1 tween. — [Codrops](https://tympanus.net/codrops/2026/12/18/emotion-agency/)
   - Effects: about 78,400 GPU particles forming shapes, cursor wake with RGB split, ring transition with lensing, WebGL text with real DOM text kept for SEO. — [Codrops](https://tympanus.net/codrops/2026/12/18/emotion-agency/)
   - Performance: dropped WebGPU for WebGL for browser reach; frame governor lowers pixel ratio to 1.5, then turns off antialiasing; shader precompile cut program-link wait on one cold navigation from 1,555 ms to 1.5 ms (re-checked, corrected from "under 2 ms"); a Low preset is picked at startup for touch devices. — [Codrops](https://tympanus.net/codrops/2026/12/18/emotion-agency/)

4. **Clipo homepage (Codrops, 2026-12-23, Chien Pham).**
   - Blender Geometry Nodes scenes export through a Python script as small JSON recipes that the browser rebuilds with the same math in TypeScript (React Three Fiber). Static parts are precomputed or baked. — [Codrops](https://tympanus.net/codrops/2026/12/23/clipo/)
   - One fixed shared canvas serves six scenes using scissoring, instead of six WebGL contexts. Mostly unlit basic materials; glass only on a few hero props. — [Codrops](https://tympanus.net/codrops/2026/12/23/clipo/)
   - Self-reported numbers: hero scene 63 KB gzipped; draw calls cut from about 180 to 1; removing glass from some parts cut GPU time from about 1.66 ms to 0.71 ms; team measures worst-frame time, not average FPS. — [Codrops](https://tympanus.net/codrops/2026/12/23/clipo/)

5. **Brice Deguigne '26 portfolio (Codrops, 2026-11-25).**
   - Fully baked room: Cycles bakes lighting to one lightmap per surface on a second UV set; export script writes .glb plus WebP textures; only camera-visible faces are exported. — [Codrops](https://tympanus.net/codrops/2026/11/25/brice-deguigne-3d-portfolio/)
   - Three.js with TSL targets WebGPU and falls back to WebGL 2. — [Codrops](https://tympanus.net/codrops/2026/11/25/brice-deguigne-3d-portfolio/)
   - Self-reported: initial download cut from about 8.8 MB to about 3 MB; four GPU-name-based quality tiers with automatic downgrade remembered between visits; 50-60 fps on a Galaxy A54. Normal maps were dropped because baked light hid them. — [Codrops](https://tympanus.net/codrops/2026/11/25/brice-deguigne-3d-portfolio/)

6. **Scroll-driven 3D portfolio, Joseph Santamaria (Codrops, 2026-04-28).**
   - Three.js, GSAP ScrollTrigger and Observer, Blender for modelling, composing and baking; Draco on heavy glTF; KTX2/Basis textures, which the author credits with moving a scene from stuttering to smooth on mid-range hardware. — [Codrops](https://tympanus.net/codrops/?p=114641)
   - Instancing reportedly moved the scene from about 30 to 144 FPS; atmospheric effects render at low resolution; culling instead of LOD tiers since the camera path is known. All self-reported. — [Codrops](https://tympanus.net/codrops/?p=114641)

7. **Trionn site (Codrops, 2026-07-15).**
   - Raw Three.js (not R3F) with GSAP, Lenis driven from the GSAP ticker, Next.js, Web Audio. — [Codrops](https://tympanus.net/codrops/2026/07/15/the-architecture-behind-trionn-coordinating-gsap-three-js-lenis-and-web-audio/)
   - A 371-frame WebP sequence plays by swapping an img source, preloaded in idle batches of 20; a precomputed depth map gives a one-plane parallax portrait; most audio is synthesised; glow uses layered lines instead of a bloom pass. — [Codrops](https://tympanus.net/codrops/2026/07/15/the-architecture-behind-trionn-coordinating-gsap-three-js-lenis-and-web-audio/)
   - The makers say a shared canvas manager would have helped; each section ran its own scene. — same source.

8. **Tsitsipas digital athlete, OFF+BRAND (Codrops, 2026-07-01).**
   - Photogrammetry scan with about 70 cameras, three levels of detail; eight textures merged into one in Blender; Cinema 4D/Redshift lighting; shadows and AO baked into textures for static poses, AO and diffuse only for the animated version; Mixamo rig, Marvelous Designer clothing. Production took 14 days against an 5-8 day estimate. No award mentioned. — [Codrops](https://tympanus.net/codrops/2026/07/01/sculpting-a-digital-athlete-capturing-stefanos-tsitsipas-beyond-the-court/)

9. **Crafting Nature / roots-to-leaves site, Robin Navas (Codrops, 2025-12-04).**
   - WordPress (Bedrock, Sage) with Vite, Three.js plus postprocessing, GSAP, Lenis. Tree model from Sketchfab, curves exported from Blender as JSON; high-threshold bloom, fog, GPU vector-field particles, refraction-style rain pass. No profiling data given; no lighting setup described. — [Codrops](https://tympanus.net/codrops/2025/12/04/crafting-nature-beyond-technology-a-project-from-roots-to-leaves/)

10. **OPTIKKA scroll animation (Codrops, 2025-10-16): not live 3D, but a 3D look.**
    - See the next section for details. — [Codrops](https://tympanus.net/codrops/2025/10/16/creating-smooth-scroll-synchronized-animation-for-optikka-from-html5-video-to-frame-sequences/)

11. **Further 2026 Codrops case studies found in the list but not opened** (titles and one-line scopes only, from the list page): The Spark, a WebGPU compute/TSL particle system (2026-12-22); Daiki Fujita portfolio with a navigable 3D dream mode (2026-12-09); 6G Studio, a glass avatar made in Meshy with Three.js (2026-12-04); What the Rain Saw, a real-time painterly shader (2026-12-02); Houmahani Kane, one morphing sphere (2026-11-26). — [Codrops case-study tag](https://tympanus.net/codrops/tag/case-study/)

12. **Active Theory and Lusion 2026 Site of the Day entries** (Cyera AI Guardian, 2026-11-11; Spotify Wrapped Party, 2026-07-24; EverSwap by Lusion, 2026-06-22) appear in Awwwards listings found through search. I did not open them and found no maker breakdown. — [Awwwards listing via search](https://www.awwwards.com/inspiration_search/parallax/?page=1)

### Inferences
- The two cases with documented baking (Aether 1, Deguigne) show the same split: bake what does not move, keep a thin real-time layer (matcap, Fresnel, fake bloom) on what does.
- For a single rotating king, the Aether 1 recipe (baked AO plus glass or physical material plus faked bloom) is the closest documented analogue.
- Award status is mostly not confirmed in the makers' own text; avoid claiming "award-winning" for any case except the Aether 1 Webby and the Awwwards Site of the Day for Lando Norris.

### Gaps
- Awwwards Site of the Year 2025 and 2026 winners and nominees: the fetched award page held no list and search returned only scraped listings. Not confirmed.
- FWA, CSS Design Awards and three.js showcase placements: not searched successfully.
- Makers' own breakdowns for the Lando Norris, Active Theory and Lusion 2026 sites: not found. Lusion, Immersive Garden, 14islands, Utsubo and Bruno Simon blogs were not reached in the call budget.
- The 2026 dates come from the pages as fetched; I did not independently cross-check publication dates.

## Repeating techniques, with an example and a source for each

### Takeaway
The recurring patterns are baked lighting with a thin real-time layer, texture and geometry compression, one shared canvas or one scene at a time, scroll mapped to one normalised value, GPU particles, low-resolution post effects, and automatic quality tiers.

### Cited Findings
- Fully baked scene: Deguigne bakes Cycles lightmaps to WebP and reads them as plain textures, so the GPU does no lighting. — [Codrops](https://tympanus.net/codrops/2026/11/25/brice-deguigne-3d-portfolio/)
- Partial baking (AO only) plus matcap-style glass and Fresnel for a rotating product: Aether 1. — [Codrops](https://tympanus.net/codrops/2025/08/06/building-aether-1-sound-without-boundaries/)
- Custom shaders and GPU particles: Emotion Agency (about 78,400 particles, cursor impulses). — [Codrops](https://tympanus.net/codrops/2026/12/18/emotion-agency/)
- Fluid and cursor effects at reduced resolution: Aether 1 fluid at 7.5% resolution; Emotion Agency cursor wake in one half-float pass. — [Aether 1](https://tympanus.net/codrops/2025/08/06/building-aether-1-sound-without-boundaries/), [Emotion Agency](https://tympanus.net/codrops/2026/12/18/emotion-agency/)
- Selective post-processing: Crafting Nature uses a high bloom threshold so only chosen elements glow; Trionn replaces bloom with layered lines; Aether 1 fakes bloom with a texture plane. — [Crafting Nature](https://tympanus.net/codrops/2025/12/04/crafting-nature-beyond-technology-a-project-from-roots-to-leaves/), [Trionn](https://tympanus.net/codrops/2026/07/15/the-architecture-behind-trionn-coordinating-gsap-three-js-lenis-and-web-audio/)
- Scroll-driven camera: Santamaria maps scroll progress to camera and object animation, with Observer unifying input and snap tuning; Aether 1 bakes 200 keyframes between scroll anchors. — [Codrops](https://tympanus.net/codrops/?p=114641), [Aether 1](https://tympanus.net/codrops/2025/08/06/building-aether-1-sound-without-boundaries/)
- Shared canvas with DOM sync: Clipo uses one fixed canvas with scissored slots per scene; Trionn names this as a regret. — [Clipo](https://tympanus.net/codrops/2026/12/23/clipo/), [Trionn](https://tympanus.net/codrops/2026/07/15/the-architecture-behind-trionn-coordinating-gsap-three-js-lenis-and-web-audio/)
- Transitions: Emotion Agency ring transition with lensing and shared-data "flights"; Aether 1 blends two scene copies in post to loop. — sources as above.
- Glass and transmission, used sparingly: Clipo reserves glass for a few props and measured the GPU saving from removing it elsewhere; Aether 1 uses a light glass matcap material instead of true transmission. — [Clipo](https://tympanus.net/codrops/2026/12/23/clipo/), [Aether 1](https://tympanus.net/codrops/2025/08/06/building-aether-1-sound-without-boundaries/)
- Sound: Trionn synthesises most audio with Web Audio and drives a fog shader from an analyser; Emotion Agency asks visitors to opt in to sound and loads only one track first. — [Trionn](https://tympanus.net/codrops/2026/07/15/the-architecture-behind-trionn-coordinating-gsap-three-js-lenis-and-web-audio/), [Emotion Agency](https://tympanus.net/codrops/2026/12/18/emotion-agency/)
- Compression and instancing: Draco, Meshopt, KTX2/Basis, WebP lightmaps; instancing and culling. — [Santamaria](https://tympanus.net/codrops/?p=114641), [Clipo](https://tympanus.net/codrops/2026/12/23/clipo/)
- Quality tiers and device handling: Deguigne (four tiers, auto downgrade), Emotion Agency (Low preset, frame governor), Trionn (gsap.matchMedia). — sources as above.
- Selective WebGL, mostly flat 2D otherwise: OFF+BRAND's Trevor Noah site. — [Codrops OFF+BRAND story](https://tympanus.net/codrops/2026/08/17/creativity-at-enterprise-scale-without-compromise-the-offbrand-story/)

### Inferences
- For one hero object, the cheapest sound set is: baked AO or lightmap, one HDRI or matcap-like look, KTX2 textures, Draco or Meshopt geometry, a pixel-ratio cap, and a static fallback.
- Measuring worst-frame time (Clipo) is a better target than average FPS.

### Gaps
- No tutorial links were gathered for each technique beyond the case studies themselves.
- Conference talks, GitHub repositories and the three.js forum were not searched.

## 3D look without live 3D

### Takeaway
Frame sequences on a canvas or img give the most control and the most realism, at the cost of requests and bandwidth. Alpha video needs two encodes (HEVC for Safari, VP9 WebM elsewhere). Depth-map parallax is a cheap middle path. I found no sourced comparison for Rive, Unicorn Studio, CSS 3D or AI-generated loops.

### Cited Findings
- OPTIKKA moved from scroll-synced HTML5 video to frame sequences because video stuttered, especially on mobile; frames were extracted with FFmpeg at 30 fps and converted to WebP quality 80; 1,182 frames on desktop and 880 on tablet and mobile; first 10 frames load immediately, the rest load in a background queue, about 5 frames ahead or behind the scroll direction. No file sizes or fallback were given. — [Codrops, 2025-10-16](https://tympanus.net/codrops/2025/10/16/creating-smooth-scroll-synchronized-animation-for-optikka-from-html5-video-to-frame-sequences/)
- Trionn plays a 371-frame WebP sequence by swapping an img source, with idle-time preloading in batches of 20. — [Codrops, 2026-07-15](https://tympanus.net/codrops/2026/07/15/the-architecture-behind-trionn-coordinating-gsap-three-js-lenis-and-web-audio/)
- Apple-style approach: canvas-drawn frames for the AirPods Pro page, reported to load better on slow connections (a CSS-Tricks article); Apple's internal implementation is not documented. — [CSS-Tricks](https://css-tricks.com/?p=308477)
- Frontend Masters says sequences beat video because they can run forward and backward, drawn on a canvas. — [Frontend Masters](https://frontendmasters.com/courses/winning-websites/display-images-on-a-canvas)
- Downside: many requests and heavy repainting can cost battery on large retina screens; the "80%" saving claimed in that blog is one unverified claim. — [DEV Community](https://dev.to/sagarparmarr/genx-from-childhood-flipbooks-to-premium-scroll-animation-1j4)
- A secondhand claim says Apple serves a static image to small screens and slow devices. — [Builder.io](https://site.builder.io/blog/3d-gsap)
- Video with alpha: ship HEVC with alpha first (type with codecs hvc1) for Safari, then VP9 WebM with alpha. Safari does not render VP9 transparency. The stock libx265 encoder lacks alpha support; macOS VideoToolbox is the usual route. In one test, VP9 was 1.1 MB and HEVC 3.4 MB. — [Jake Archibald, 2024](https://jakearchibald.com/2024/video-with-transparency/), [Chrome blog](https://developer.chrome.com/blog/alpha-transparency-in-chrome-video/)
- 2.5D depth-map parallax: Trionn's lion portrait uses a precomputed depth map on one textured plane; the Lando Norris effect is described by third parties as depth maps plus shaders (unconfirmed by makers). — [Trionn](https://tympanus.net/codrops/2026/07/15/the-architecture-behind-trionn-coordinating-gsap-three-js-lenis-and-web-audio/), [community recreation](https://flavioow.github.io/threejs-depth-portrait/)
- Clipo bakes the laptop case into a WebP of a few hundred KB and plays a short video for the loader: baked stills inside a live scene. — [Codrops](https://tympanus.net/codrops/2026/12/23/clipo/)

### Inferences
- For a chess king, a rotate-on-scroll 36 to 120 frame sequence in WebP or AVIF rendered from Cycles would look best and be most predictable, but loses free orbit and live lighting. A live GLB with a baked-AO look keeps interactivity.
- A sequence is a good low-power fallback for the live 3D version (static poster for reduced motion or no WebGL).

### Gaps
- No sourced comparison of file size, realism and accessibility between sequence, alpha video, Rive, Unicorn Studio, CSS 3D transforms and AI-generated loops.
- No AVIF-versus-WebP sequence encoding guidance found; OPTIKKA article does not mention AVIF.
- Who uses Rive or Unicorn Studio for 3D-looking heroes: not researched.

## Art direction advice and criticisms

### Takeaway
Professionals' advice is to use WebGL selectively, serve the story, and keep it smooth on every device. Direct critiques of overused 3D hero objects were not found. Accessibility guidance is clear: respect reduced-motion and give a fallback.

### Cited Findings
- OFF+BRAND advice: keep technology in service of the story, use 2D where possible and WebGL selectively, ensure smooth motion on all devices because stutter ruins the effect, make navigation a creative feature. — [Codrops OFF+BRAND story](https://tympanus.net/codrops/2026/08/17/creativity-at-enterprise-scale-without-compromise-the-offbrand-story/)
- OFF+BRAND notes the Lando Norris concept spawned many imitations online (their claim). — same source.
- Aether 1 process: sketch with Midjourney, scale against a real reference product, storyboard and motion-test in Figma before building. — [Codrops](https://tympanus.net/codrops/2025/08/06/building-aether-1-sound-without-boundaries/)
- Clipo art direction: unlit basic materials so colours match the design palette, with glass only on hero props. — [Codrops](https://tympanus.net/codrops/2026/12/23/clipo/)
- Emotion Agency keeps real DOM text for SEO even when text is drawn in WebGL, and loads a Low preset rather than a separate mobile experience. — [Codrops](https://tympanus.net/codrops/2026/12/18/emotion-agency/)
- Accessibility: prefers-reduced-motion should yield a reduced variant; Primer ranks decorative motion such as parallax as most likely to cause harm; for JS-driven 3D, check the query before starting animation; Apple.com disabled some scaling and background video motion for reduced-motion users. — [web.dev](https://web.dev/prefers-reduced-motion), [Primer](https://primer.style/accessibility/design-guidance/motion-and-animation), [WebKit](https://webkit.org/blog/7551/responsive-design-for-motion/)
- Opinion posts: 3D earns its place when it explains something flat media cannot; provide static or 2D fallbacks and pause controls. — [DEV Community](https://dev.to/marcelo_cedeno_db0066d913/when-3d-web-design-is-worth-the-complexity-53aa), [DesignRush](https://www.designrush.com/best-designs/websites/trends/how-3d-web-design-drives-real-ux-performance)
- Trionn handles reduced motion by slowing the hero rotation rather than disabling it. — [Codrops](https://tympanus.net/codrops/2026/07/15/the-architecture-behind-trionn-coordinating-gsap-three-js-lenis-and-web-audio/)

### Inferences
- Low-risk, impressive recipe for one hero object: one subject, restrained palette, baked contact shadow or AO, a slow easing-based scroll rotation, a capped pixel ratio, a poster image fallback, and a reduced-motion branch that stops the rotation.

### Gaps
- No sourced guidance on lighting, composition, colour or motion easing from professional art directors was found beyond the above.
- No source directly criticising overused 3D hero objects, scroll-jacking or heavy loaders was found in this pass; the second search for the single-hero-object critique was not run.

## Which 3D sites won or were nominated in 2025-2026, and how each was made (round 2: awards confirmed, new cases)

### Takeaway
Awwwards' own winners page now confirms the 2025 3D winners: Lando Norris (Site of the Year and Users' Choice) and Messenger by abeto (Developer Site of the Year). Bruno Simon's folio-2025 and Igloo Inc (abeto) are now documented from primary sources. Round 2 brings the total to 17 documented cases. FWA of the Year and three.js showcase placements stay unconfirmed.

### Cited Findings
Awards (award body or award-entry pages):
- Awwwards annual winners page lists Site of the Year: Lando Norris (43 votes); Developer Site of the Year: Messenger (54 votes); Site of the Year Users' Choice: Lando Norris (596 votes); Agency of the Year: Immersive Garden (39 votes); E-commerce: Scout Motors; Studio: Malvah; Independent: Louis Paquet. The page text fetched shows no year; the page navigation labels it "winners of 2025", so the year rests on that label. — [Awwwards winners](https://www.awwwards.com/annual-awards/winners)
- Lando Norris: Site of the Day 2025-11-17, SOTD score 8.18, Dev Award 7.58 (accessibility sub-score 7.00, WPO 7.60); tags WebGL, GSAP, Webflow, 3D; credited to OFF+BRAND; no case study page. — [Awwwards](https://www.awwwards.com/sites/lando-norris)
- Messenger by abeto: Site of the Day 2025-11-10, score 7.92; Dev Award 8.21 (animations 9.00, WPO 8.80, accessibility 7.60); tags WebGL, WebSockets, Three.js; no case study page. — [Awwwards](https://www.awwwards.com/sites/messenger)
- Igloo Inc (abeto with Bureaux): Site of the Day 2024-07-23 (score 7.92), Dev Award 7.66; an earlier search snippet said it took both Site of the Year awards in the 2024 edition. It also won a 2026 Webby for Best Visual Design - Aesthetic and was a nominee for Technical Achievement; abeto's engineer is credited. — [Awwwards](https://www.awwwards.com/sites/igloo-inc), [Webby 2026](https://winners.webbyawards.com/2026/websites-and-mobile-sites/features-design/best-visual-design-aesthetic/361001/igloo-inc), [Awwwards 2024 SOTY page](https://www.awwwards.com/annual-awards-2024/site-of-the-year)
- Search snippets (not opened) show 2026 Site of the Day entries: Cyera AI Guardian (Active Theory, 2026-11-11), Spotify Wrapped Party (Active Theory, 2026-07-24), EverSwap (Lusion, 2026-06-22). — [Awwwards listing via search](https://www.awwwards.com/inspiration_search/parallax/?page=1)
- Immersive Garden's own site was Site of the Day on 2025-01-07 (search summary); its case study lists Three.js, Blender, Houdini, ZBrush, Vue and Nuxt. — [Awwwards case study](https://www.awwwards.com/case-study-immersive-gardens-new-website.html)

New documented cases:
13. **Bruno Simon folio-2025 (Awwwards case study, 2026-03-11, written by Simon).**
   - Three.js with TSL: runs on WebGPU where supported, with a lower preset on mobile (water blur and depth of field off, smaller shadow maps). Front-end code MIT on GitHub. — [Awwwards](https://www.awwwards.com/brunos-portfolio-case-study.html), [GitHub folio-2025](https://github.com/brunosimon/folio-2025)
   - Blender pipeline: the whole world is in Blender; object-name prefixes act as instructions (physics bodies, empties for collision and respawn); colour comes from a shared palette texture read through UVs. Baking is not mentioned. — [Awwwards](https://www.awwwards.com/brunos-portfolio-case-study.html)
   - Compression: ETC1S and UASTC textures, Draco models; README runs glTF-Transform and KTX-Software, with ETC1S quality 255, and says not to compress at export. — [Awwwards](https://www.awwwards.com/brunos-portfolio-case-study.html), [GitHub](https://github.com/brunosimon/folio-2025)
   - Performance: instancing, looped grass/water/terrain geometry, frustum culling, merged geometry. — [Awwwards](https://www.awwwards.com/brunos-portfolio-case-study.html)
   - The README does not mention WebGPU or give benchmarks.
14. **Igloo Inc (Awwwards case study, abeto and Bureaux).**
   - Houdini and Blender for 3D; Three.js, three-mesh-bvh, Svelte, GSAP, Vite. A custom exporter turned VDB volume data into a compressed browser format described as smaller than a typical web image; ice-block geometry is procedural; UI text is drawn in WebGL (SDF) to avoid style recalculation; transitions mix chromatic aberration, displacement and frost; the intro is rendered in real time rather than pre-rendered. Lighting setup is not described. Performance was measured throughout, no numbers given. — [Awwwards case study](https://awwwards.com/igloo-inc-case-study.html)
15. **Messenger by abeto (Communication Arts web pick).**
   - Blender and Houdini for modelling, three.js front end, most other parts in-house; outlines and a restrained palette for a hand-drawn look; world capped at ten players per world. The maker-side breakdown stays thin: no shader, baking or size details. — [Communication Arts](https://www.commarts.com/webpicks/messenger)
16. **Lusion, Oryzo AI desk scene (Lusion blog; no date on the page).**
   - Houdini and Redshift renders; the team chose Gaussian splatting because image sequences lacked interactivity and real-time PBR missed the quality bar. Views rendered in Houdini, splats trained in Postshot. A full-scene splat reached about 900,000 splats with flaws, so splats were limited to props and desk reflections: about 78,233 splats on desktop and 44,683 on mobile (self-reported), with textured geometry for the rest. — [Lusion blog](https://blog.lusion.co/oryzo-bts-part-2-7-3d-design-and-motion-graphics)
   - Lusion's 2026 Codrops profile adds art-direction lessons only (commit to a concept, pick a visual language per project) and no pipeline detail. — [Codrops 2026-04-13](https://tympanus.net/codrops/2026/04/13/lusion-where-digital-craft-meets-ambitious-experimentation/)
17. **What the Rain Saw (Codrops, 2026-12-02, Canberk Polat).**
   - Real-time painterly look with an anisotropic Kuwahara filter, temporal reprojection and about 40,000 rain drops on desktop (12,000 on phones). City modelled in Blender via Python and the Blender MCP server, lighting baked in Cycles; glTF Transform with WebP and Draco. Kuwahara first ran at about 14 fps at 720p on an integrated Intel GPU and crashed a phone's WebGL context; fixes were 75% resolution and a smaller sample radius (54 ms to 29 ms on one laptop). Strokes stay static on phones and with reduced motion. All self-reported. — [Codrops](https://tympanus.net/codrops/2026/12/02/what-the-rain-saw/)
18. **Other 2026 Codrops cases opened:**
   - The Spark (2026-12-22, Ethan Chiu): R3F with Three.js TSL on WebGPU compute, about thirty particle systems, shared pools cut pre-show compute shaders on phones from 115 to 83 (self-reported); no asset pipeline, lighting or fallback described. — [Codrops](https://tympanus.net/codrops/2026/12/22/the-spark/)
   - Daiki Fujita portfolio (2026-12-09): Framer with Three.js/GLSL, Blender characters, procedural shard, all audio synthesised, no performance numbers. — [Codrops](https://tympanus.net/codrops/2026/12/09/daiki-fujita-portfolio-2026/)
   - 6G Studio (2026-12-04, Evan Fasquelle): Vite, Three.js WebGL 2, glass avatar generated with ChatGPT and Meshy, rigged in Blender by Claude Code; phones get lighter textures; no fps numbers. — [Codrops](https://tympanus.net/codrops/2026/12/04/6g-studio-portfolio/)
   - Houmahani Kane (2026-11-26): one shared sphere geometry morphs between project shapes via vertex data, custom GLSL, no benchmarks. — [Codrops](https://tympanus.net/codrops/2026/11/26/houmahani-kane-portfolio/)
19. **Vizcom homepage, OFF+BRAND (Webflow blog):** built with OGL.js for bundle size, not Three.js; AI-generated models, planar reflections, lower-resolution textures on mobile. — [Webflow](https://webflow.com/blog/vizcom-offbrand-homepage-motion)

Studio sources that were not reachable or thin:
- Active Theory: only older Medium posts (Hydra in-house framework with Three.js) surfaced; no 2025-2026 breakdown. — [Active Theory Medium](https://medium.com/active-theory/the-story-of-technology-built-at-active-theory-5d17ae0e3fb4)
- 14islands: project pages list Three.js/R3F (Goals, Blobmixer); no 2025 technical article found. — [14islands Goals](https://www.14islands.com/work/goals)
- Utsubo: practice guide, not a case study (see art-direction section below for its figures). — [Utsubo](https://www.utsubo.com/blog/threejs-best-practices-100-tips)

Figure re-checks against the page text (round 2):
- Aether 1: 200 keyframes between anchors and seven anchors, fluid at 7.5% of screen resolution, "solid 60 FPS" including iPhone SE (2020), bloom plane and near-free depth of field. Re-checked, correct. — [Codrops](https://tympanus.net/codrops/2025/08/06/building-aether-1-sound-without-boundaries/)
- Deguigne: 8.8 MB reduced to about 3 MB before the room opens; four quality levels picked from GPU name; 50-60 fps on the author's test phone (Galaxy A54 from earlier summary; the quote just says "test phone"); reflection at one third resolution capped near 40 fps. Re-checked. — [Codrops](https://tympanus.net/codrops/2026/11/25/brice-deguigne-3d-portfolio/)
- Clipo: 63 KB gzipped hero; paper sheets about 180 of roughly 300 draw calls reduced to one; transmission removal 1.66 to 0.71 ms; bunny 833 KB (4096 atlas) to 250 KB (1365x864); worst frame 117 ms on an Intel Mac; about 3 ms GPU per frame. Re-checked. Correction: the "glass removal" is removal of transmission on the rollers and rods. — [Codrops](https://tympanus.net/codrops/2026/12/23/clipo/)
- Santamaria: "30 FPS and 144" instancing comparison and the 144 FPS claim are conditional on capable hardware; no device names or mobile numbers. Re-checked, with caveat. — [Codrops](https://tympanus.net/codrops/?p=114641)
- OPTIKKA: 1,182 desktop and 880 tablet and mobile frames, WebP quality 80, 30 fps extraction, first 10 frames, 5 ahead. Re-checked. Correction: the earlier "end offset 1,500 and 1,800" is not re-verified and should not be quoted. — [Codrops](https://tympanus.net/codrops/2025/10/16/creating-smooth-scroll-synchronized-animation-for-optikka-from-html5-video-to-frame-sequences/)
- Trionn: 371 WebP frames, idle batches of 20, precomputed depth map with a single fragment shader; the makers regret not having a shared canvas manager. Re-checked. — [Codrops](https://tympanus.net/codrops/2026/07/15/the-architecture-behind-trionn-coordinating-gsap-three-js-lenis-and-web-audio/)
- Emotion Agency: 78,400 particles (two 280x280 float textures) on High; pixel ratio 1.5 then multisampling off; link time 1,555 ms to 1.5 ms (corrected from "under 2 ms"); grass blades about 135,000 to 78,000; launch 2026-09-03. Re-checked. — [Codrops](https://tympanus.net/codrops/2026/12/18/emotion-agency/)
- Aether 1 Webby claim: NOT re-confirmed; see the conflict note in the first section.

### Inferences
- The only two cases with fully primary technical accounts of a Blender-to-web asset path that resemble a single hero model are Bruno Simon (Blender names, ETC1S/UASTC/Draco via glTF-Transform) and Deguigne/Rain Saw (Cycles bake, WebP). Both match the usual sound practice.
- The most-awarded 3D sites (Lando Norris, Messenger) have little or no maker documentation, so their techniques should be described only as tags (WebGL, GSAP, Webflow, 3D; WebGL, Three.js) plus third-party guesses.
- Dev Award sub-scores show accessibility and SEO as the weakest area even on winners (7.00 to 7.60), which supports keeping real DOM text and a reduced-motion path.

### Gaps
- FWA of the Year 2025 and 2026: a search returned an unrelated football-writer award; not confirmed.
- three.js showcase placements: not searched successfully.
- Awwwards Site of the Year 2026 winner and nominees: not published or not reachable as of the pages fetched.
- The winners page year label comes from the navigation text, not the page body.
- No technical breakdown found for Lando Norris, Messenger shaders, Active Theory 2026 sites or Immersive Garden 2025 sites beyond the notes above.
- Igloo Inc Site of the Year 2024 rests on a search summary of the Awwwards 2024 page, not opened.

## Repeating techniques, with an example and a source for each (round 2)

### Takeaway
Primary guides now back the practice list: KTX2 for texture memory, Meshopt or Draco for geometry, baked light for static parts, a pixel-ratio cap and on-demand rendering.

### Cited Findings
- Utsubo guide (Jocelyn Lecamus, updated 2026-09-11, three.js r186): about 100 draw calls per frame on mobile as a budget (attributed to three.js maintainer Don McCurdy), vertices under about 100,000, textures 2048 px or less unless hero; PNG/JPEG are decoded on the GPU (a 2048x2048 mipmapped PNG about 21 MiB) while KTX2 typically uses 4 to 8 times less; UASTC for normal/ORM maps and ETC1S for base colour; Draco often around 95% smaller geometry but may cost more than it saves on small models; Meshopt decodes faster; bake lightmaps and AO in Blender Cycles onto a second UV set; cap pixel ratio at 2; render on demand. — [Utsubo](https://www.utsubo.com/blog/threejs-best-practices-100-tips)
- HackerNoon (2026-12-17, AlexKoho) poster-first pattern: static poster with fixed size, remove it only after the first 3D frame, skip 3D on reduced data, 2g or software GPU, load via dynamic import after load or idle, render on demand, pixel ratio cap about 1.5 on small screens and 1.75 elsewhere, reduced motion draws the final state once, start when about a third of the hero is visible. Practitioner blog, not a standards body. — [HackerNoon](https://hackernoon.com/how-to-ship-a-webgl-hero-without-hurting-page-load)
- Gaussian splats as a hybrid for pre-rendered quality in real time: Lusion Oryzo (splat counts above). — [Lusion](https://blog.lusion.co/oryzo-bts-part-2-7-3d-design-and-motion-graphics)
- Filename or object-name conventions as an export contract (Blender to code): Bruno Simon. — [Awwwards](https://www.awwwards.com/brunos-portfolio-case-study.html)
- Selective post-processing as a mobile risk: Rain Saw's filter crashed a phone context before being cut to 75% resolution. — [Codrops](https://tympanus.net/codrops/2026/12/02/what-the-rain-saw/)

### Inferences
- For a chess king: KTX2 (ETC1S for base colour, UASTC for normal), Meshopt or Draco only if the mesh is large, one baked AO set, DPR cap 2, render on demand with a poster fallback is a sourced, low-risk baseline.

### Gaps
- Utsubo article was read as a summary; its "95%" Draco figure and the 21 MiB example were not re-opened line by line.

## 3D look without live 3D (round 2)

### Takeaway
Sources exist for each alternative but no source compares them head to head. Frame sequences and alpha video are well documented; Rive, Unicorn Studio, CSS 3D and AI-generated loops have only vendor docs or general guidance.

### Cited Findings
- Frame sequence numbers: a GreenSock forum post describes 1920x1080 frames of about 90-200 KB each with about 100 frames; this is a third-party example, not Apple's. No source found gives Apple's own frame count, format or sizes. — [GSAP forum](https://gsap.com/community/forums/topic/25188-airpods-image-sequence-animation-using-scrolltrigger/)
- OPTIKKA (2025): 1,182 frames desktop, 880 tablet and mobile, WebP quality 80; no file sizes. — [Codrops](https://tympanus.net/codrops/2025/10/16/creating-smooth-scroll-synchronized-animation-for-optikka-from-html5-video-to-frame-sequences/)
- Video for hero loops: web.dev pairs autoplay with muted, loop and playsinline; MDN says strip audio and export WebM plus MP4/H.264; ImageKit (vendor) reports one case of 44.4 MB MP4 becoming 7.8 MB WebM VP9. — [web.dev](https://web.dev/learn/performance/video-performance), [MDN](https://developer.mozilla.org/docs/Learn_web_development/Extensions/Performance/video), [ImageKit](https://imagekit.io/guides/video-optimization)
- AI-generated loops: no source found specific to Veo, Kling or similar; the general video guidance above applies. No evidence on realism, control or accessibility beyond that.
- Depth-map parallax: Codrops tutorials exist: relighting images with depth maps in Three.js with TSL/WebGPU (2026-08-19, Dominik Fojcik; recommends smoothing 8-bit depth maps to avoid banding and a depth model such as Depth Anything 3), and a WebGPU depth-map scanning effect; Trionn ships a precomputed depth map with one shader. — [Codrops relighting](https://tympanus.net/codrops/2026/08/19/relighting-images-with-depth-maps-and-three-js/), [Trionn](https://tympanus.net/codrops/2026/07/15/the-architecture-behind-trionn-coordinating-gsap-three-js-lenis-and-web-audio/)
- CSS 3D transforms: no lighting model; preserve-3d must be declared on every intermediate wrapper and overflow hidden can break it; elements stay DOM nodes with native events and text; suited to rotations, flips and UI-level 3D, while real shading needs WebGL. Mixed sources (articles and a Mozilla bug), not a formal comparison. — [web.dev 3D CSS](https://web.dev/articles/3d-css), [svilenkovic comparison](https://svilenkovic.com/3d/webgl-vs-css-3d)
- Rive: docs say recreating graphics in Rive often gives much smaller files than importing Lottie, recommend WebP images, caching the .riv file, and note blend modes are costly on web; Rive's canvas runtime is lighter than WebGL ones. — [Rive best practices](https://rive.app/docs/getting-started/best-practices)
- Unicorn Studio: docs say shaders are compiled and optimised per layer at publish and static layers draw once; no byte sizes given. — [Unicorn Studio performance](https://unicorn.studio/docs/performance)
- Not live 3D but OGL: Vizcom/OFF+BRAND used OGL.js for bundle size. — [Webflow](https://webflow.com/blog/vizcom-offbrand-homepage-motion)

### Inferences
- A bake-to-Cycles still image or short sequence gives the highest control of look for one object; alpha video is the cheapest interactive-free motion but has the Safari two-encode burden.

### Gaps
- No head-to-head comparison of realism, file size, control and accessibility across sequence, alpha video, Rive, Unicorn Studio, CSS 3D, depth parallax and AI loops.
- No source found for Rive or Unicorn Studio being used for photoreal 3D hero objects.
- Apple's own frame counts, formats and sizes: not found.

## Art direction advice and criticisms (round 2)

### Takeaway
Usability research criticises scrolljacking and heavy parallax, and practitioner posts argue a decorative WebGL hero can be a liability. Both are consistent with the earlier advice: restraint, a poster fallback, and no scroll hijack around text.

### Cited Findings
- NN/g, Sara Paul, 2023-08-06: usability testing found most participants at least mildly disoriented by scrolljacking; long scrolljacks and changed scroll with text to read were worst; mobile worse; recommends using it only with a clear purpose, mixing with normal scrolling, keeping important text out, and avoiding it on mobile. The article's own line: scrolljacking leads to more user pain than benefits. — [NN/g](https://www.nngroup.com/articles/scrolljacking-101/)
- NN/g on parallax: when tied to scroll speed, people may not get time to read animated text; modern uses are more restrained; put content first. NN/g found parallax barely holds attention (as reported by Fast Company). — [NN/g parallax](https://www.nngroup.com/articles/parallax-usability/), [Fast Company](https://www.fastcompany.com/90309395/why-parallax-scrolling-needs-to-die)
- A List Apart: exaggerated parallax and scrolljacking are likely to trigger vestibular disorders. — [A List Apart](https://alistapart.com/article/designing-safer-web-animation-for-motion-sensitivity)
- A developer who removed a decorative WebGL hero in favour of an image reported the hero was slower, less reliable and less useful (single practitioner post). — [DEV Community](https://dev.to/thexper_f46a597a4e23988d2/why-i-rebuilt-my-rpg-map-editor-landing-page-with-css-instead-of-webgl-55gf)
- Elementor argues most sites should not feel like immersive worlds and should lead users to action; Webdesigner Depot asks whether 3D is innovation or distraction (both opinion, vendor or trade). — [Elementor](https://elementor.com/blog/3d-web-design/), [Webdesigner Depot](https://webdesignerdepot.com/?p=63479)
- OFF+BRAND says the Lando Norris concept spawned many imitations (their claim), which fits the "overused" worry but is not a critic's statement. — [Codrops](https://tympanus.net/codrops/2026/08/17/creativity-at-enterprise-scale-without-compromise-the-offbrand-story/)
- Awwwards Dev Award sub-scores for the top 3D winners show accessibility around 7.0 to 7.6 versus animation 8.6 to 9.6. — [Lando Norris](https://www.awwwards.com/sites/lando-norris), [Messenger](https://www.awwwards.com/sites/messenger), [Igloo](https://www.awwwards.com/sites/igloo-inc)

### Inferences
- Scroll-driven rotation of one object should stay short, leave text out of the scrolled-through zone, and keep normal scroll speed (no hijack); a reduced-motion variant is both an accessibility and a usability measure.

### Gaps
- No Smashing Magazine or named-designer essay on overused 3D heroes found; critique is thin and mostly vendor or personal blogs.
- No NN/g study specific to WebGL or 3D product heroes (only scrolljacking and parallax).
- Professional guidance on lighting, colour and easing for one hero object: still only the maker advice in the earlier rounds.
