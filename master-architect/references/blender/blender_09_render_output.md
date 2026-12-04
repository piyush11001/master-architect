# Blender skills 09 — Render settings, passes, compositing, output (B095–B104)

### B095 · Engine choice
**Use:** before final renders.
**Do:** Cycles for final photoreal (correct GI, glass, caustic-like light); EEVEE (`BLENDER_EEVEE` on 5.x) with raytracing for fast previews, animations, diagrams; Workbench for clay/massing diagrams. `mp.set_engine(...)`.
**Check:** state which engine and why in the stage summary.

### B096 · Cycles quality settings
**Use:** Cycles finals.
**Do:** `mp.cycles_quality(samples=256–1024, denoise=True, adaptive_threshold=0.01)` — exteriors 256–512 + OpenImageDenoise/OptiX, interiors 512–2048; bounces: total 12, diffuse 4–6, glossy 4–6, transmission 12, transparent 16; clamp indirect 10; caustics off; light tree on; GPU (OptiX/CUDA/HIP) when available.
**Check:** render a 25 % region first to check noise/time.

### B097 · EEVEE quality settings
**Use:** EEVEE previews/animations.
**Do:** raytracing on (screen-trace + fallback to light probes), shadows resolution high, soft shadows, light threshold 0.01, volumetrics only if needed, film filter 1.5, motion blur for animations; glass materials: render method "Dithered" + raytraced transmission.
**Check:** compare one frame against Cycles for material plausibility.

### B098 · Resolution and aspect for boards
**Use:** setting output size.
**Do:** A1 board full width at 300 dpi ≈ 9900 px (use 6000–7000 px for renders placed at 2/3 width); A3 ≈ 4960 px wide; screen/jury projection 3840 × 2160; percentage 25–50 % for tests.
**Check:** printed size ÷ pixels ≥ 200 dpi.

### B099 · Render passes (AOVs)
**Use:** compositing and post-production.
**Do:** enable: Denoising data, Mist, AO, Cryptomatte (object + material), Shadow catcher if used, Emission, Diffuse/Glossy direct/indirect when grading; save multilayer EXR for finals, PNG 16-bit for quick output.
**Check:** Cryptomatte available for masking glass/vegetation in Photoshop.

### B100 · Denoising
**Use:** every Cycles render.
**Do:** OpenImageDenoise (CPU/GPU) for finals with albedo + normal passes, OptiX for fast previews; for animations use temporal-friendly settings (higher samples) to avoid flicker.
**Check:** no blotchy "painterly" textures — if seen, raise samples.

### B101 · Compositing (5.x compositor)
**Use:** finishing stills.
**Do:** in 5.x the compositor tree is `scene.compositing_node_group` (not `scene.node_tree`); typical chain: Render Layers → Denoise (if not in render) → Glare (Fog Glow, small) → mist-based atmospheric depth (mix with sky colour) → Lens Distortion (dispersion 0.005) → slight vignette (Ellipse Mask + blur) → Color Balance → Composite. Keep it subtle.
**Check:** compare before/after; reject if it looks "filtered".

### B102 · Post-production (outside Blender)
**Use:** final boards.
**Do:** levels/curves, sky replacement only if consistent with the sun, add/replace people with matching light, sharpen 0.3–0.5 px, export sRGB JPG 90 % or PNG.
**Check:** shadows of added people match the sun direction.

### B103 · Batch rendering all cameras
**Use:** producing the still set.
**Do:** loop over cameras in `CAMERAS` collection: set scene.camera, per-camera resolution/sun preset from a dict, `mp.render_still(f"Renders/{cam.name}_R{n}.png", cam)`; in background mode (B012) for long runs; write a contact sheet afterwards.
**Check:** every file written; list sizes and render times.

### B104 · Render troubleshooting
**Use:** noise, fireflies, black glass, missing textures, crashes.
**Do:** fireflies → clamp indirect, larger lamps, remove tiny bright emitters; black glass → transmission bounces ≥ 12, glass has thickness, normals outward; pink textures → missing image paths (File → External Data → Find Missing); out of memory → lower texture res (B064), instance vegetation, simplify (Render → Simplify, texture limit 2K); z-fighting → delete duplicate faces.
**Check:** describe the cause found, not just the fix.
