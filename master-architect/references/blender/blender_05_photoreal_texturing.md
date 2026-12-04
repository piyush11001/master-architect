# Blender skills 05 — Photoreal texturing pipeline: assets, maps, UVs, paint, imperfections (B051–B066)

This is the pipeline to follow for EVERY final render (summary of what pro archviz texturing tutorials and books teach: real scale, correct map colour spaces, bevels, roughness variation, layered imperfections, no visible tiling). Order: B064 assets → B051 bevel → B054/B055 UV or box → B052/B053 maps + scale → B056 break tiling → B057–B060 imperfections and paint → B062 displacement → B065 calibrate → B066 checklist.

### B051 · Bevel every visible edge
**Use:** all architecture before texturing (the #1 reason CG looks fake: razor-sharp edges).
**Do:** `mp.bevel(obj, width, segments)` — concrete/plaster 5–15 mm, metal/glass frames 1–3 mm, furniture 2–5 mm, 2–3 segments, angle limit 30°, harden normals on. Cycles-only alternative for far objects: Bevel shader node (radius 0.005–0.01) into Normal.
**Check:** in a rendered close-up, edges show a thin highlight line.

### B052 · PBR map set anatomy and colour spaces
**Use:** wiring any image texture set.
**Do:** Base Color/Albedo/Diffuse → **sRGB** → Base Color. Roughness, Metallic, AO, Height/Displacement, Normal, Opacity → **Non-Color**. Normal: use the OpenGL ("nor_gl") version — DirectX ("nor_dx") has the green channel flipped (invert G with Separate/Combine Color if only DX exists). AO multiplies Base Color lightly (0.3–0.6), never full. Glossiness map = 1 − roughness (Invert node). `mp.find_maps(folder)` picks the right files; `mp.pbr_material` sets colour spaces.
**Check:** select each Image Texture node: colour space is right; normal map not "inverted" looking (bumps lit from below = DX map).

### B053 · Real-world texture scale
**Use:** every textured material.
**Do:** know the physical size of the texture tile (Poly Haven lists it, e.g. "2 m × 2 m"; ambientCG similar; else measure a feature — brick course 85 mm, plank 150 mm, tile 600 mm). Mapping Scale = 1 / tile size in metres (`size_m` in `mp.pbr_material`), with Object coordinates on objects that have applied scale (Ctrl+A) or UVs unwrapped at real scale (B054).
**Check:** place a 1 m reference cube near the surface: features measure true size.

### B054 · UV unwrapping for architecture
**Use:** hero objects, wood with grain direction, tiles that must align to edges, anything exported to other tools/game engines.
**Do:** apply scale first. Walls/slabs/boxes: Cube Projection with cube size = 1.0 m (gives 1 UV unit = 1 m, so Mapping scale 1/tile works directly) or "Smart UV Project" (angle 66°, island margin 0.002) then scale UVs uniformly to real size. Curved/organic: mark seams on hidden edges, Unwrap (Angle Based/Conformal), straighten (Follow Active Quads). Keep **texel density** uniform: hero 1024 px/m, mid 512, far 256 (check with a UV checker grid image). Avoid stretching (checker squares stay square).
**Check:** UV checker shows square, same-size cells across all faces of an object.

### B055 · Box/triplanar vs UV — choose per object
**Use:** deciding mapping quickly.
**Do:** BOX projection + Object coordinates (blend 0.2–0.3) for: walls, slabs, columns, terrain, anything boxy or procedurally generated (no UV work, consistent scale, `mp.pbr_material` default). UV for: wood grain, tiles aligned to edges, signage/decals, curved panels, exported assets. Tangent-space normal maps need UVs — with box mapping use height → Bump (the helper does this automatically).
**Check:** no seams/smearing at box-projection corners on hero walls (raise blend or switch to UV).

### B056 · Break the tiling (repetition killers)
**Use:** any texture visible over > 3 tiles (floors, façades, ground, lawns).
**Do:** stack: (1) large-scale noise driving ±5–10 % value/hue variation (`color_variation` in the helper); (2) mix the same texture at two scales/rotations with a noise mask; (3) per-object random (Object Info → Random → Hue/Value ±3 %); (4) a macro "dirt/variation" texture at 10–20 m scale; (5) rotate mapping 90° per object for planks/tiles.
**Check:** squint at the render — no repeating blotches or grid pattern.

### B057 · Roughness variation and surface imperfections
**Use:** every reflective or semi-reflective surface (floors, glass, metal, polished stone, water).
**Do:** never a single roughness value on hero surfaces: overlay a noise or an imperfection map (smudges, fingerprints, scratches, dust — Poly Haven/Poliigon/ambientCG imperfection maps, Non-Color) onto roughness with 0.1–0.3 strength (`rough_variation`). Height/normal: add subtle waviness (large noise bump 0.02–0.05) — real reflective surfaces are never perfectly flat.
**Check:** reflections on floors/glass break up slightly; highlights not perfectly uniform.

### B058 · Dirt, grime, rain streaks and leaks
**Use:** exteriors (especially concrete, plaster, stone in monsoon climates), aged interiors.
**Do:** masks: Ambient Occlusion node (Cycles; "Only Local" for cavity dirt) → color ramp → mix darker/brown multiply into Base Color and raise roughness; **rain streaks** under sills/parapets/slab edges: vertical stretched noise (scale x 50, z 2) masked by a Z-gradient from each edge; ground splash band: Z gradient 0–0.4 m above ground, darker + rougher; moss/green on north/wet faces in humid climates.
**Check:** dirt sits where water and dust really collect (under edges, corners, bottoms), not everywhere.

### B059 · Edge wear and dust
**Use:** metal frames, painted steel, concrete corners, furniture.
**Do:** edge mask = Geometry Pointiness (Cycles) or Bevel-node vs true-normal difference → ramp → lighter/raw material at edges (chipped paint shows primer/metal); dust = Geometry Normal Z (top-facing) → ramp → light grey, high roughness, low strength (0.1–0.3).
**Check:** effect visible only up close; zero at mid/far distance.

### B060 · Texture paint, vertex paint and masks ("paints")
**Use:** hand-placed stains, wall paint colours per room, graffiti, wet patches, decals by hand.
**Do:** wall paint colours: one material per paint shade from the finish schedule, or one material with Attribute (colour attribute) for per-object/per-face colours. Hand masks: Vertex Paint (needs enough geometry) or Texture Paint on a new Non-Color image (1–2K) via UVs → use as a mix factor between clean and dirty versions. Save painted images to disk with the .blend (Image → Save).
**Check:** painted images are saved (not "packed only" by accident) and listed in the project folder.

### B061 · Decals and signage
**Use:** shop signage, wayfinding, road markings, stains, posters.
**Do:** decal = plane 1–2 mm off the surface with an alpha image (Principled Alpha or mix Transparent), shadow mode off in EEVEE; or project with UVs on the wall. Text signage: Text objects extruded 20–50 mm with emission for backlit letters.
**Check:** no z-fighting; legible at the hero camera.

### B062 · Displacement (true geometry detail)
**Use:** close-ups of brick, stone, gravel, bark, rough plaster.
**Do:** Cycles: material Displacement method "Displacement and Bump"; feed the height map into a Displacement node (scale = real depth, e.g. brick joints 0.01 m, midlevel 0.5); add Subdivision Surface (Simple) with adaptive subdivision if available (Cycles experimental feature set in some versions — check the render settings) or enough real subdivisions on hero objects only. Elsewhere use bump (B052).
**Check:** silhouettes/edges show relief at close range; render memory OK.

### B063 · Baking
**Use:** EEVEE finals, exports to Twinmotion/Lumion/web, speeding up heavy procedural materials.
**Do:** UV unwrap without overlaps (B054) → new image per map (2–4K) → Cycles Bake (Diffuse colour only, Roughness, Normal, AO) with selected object active image node → save PNG/EXR → rebuild a simple image-based material. For exports keep maps named `<mat>_basecolor/_roughness/_normal/_ao`.
**Check:** baked material matches the procedural look side by side.

### B064 · Asset sourcing and resolution policy
**Use:** before texturing (choose sets).
**Do:** sources: Poly Haven via MCP (CC0: textures, HDRIs, models), ambientCG (CC0), Poliigon/Quixel (licence), BlenderKit. Resolution: 8K only on hero surfaces filling the frame (main façade concrete, hero floor), 2–4K mid, 1K background; textures ≤ 2× the on-screen pixel size are wasted. Import full sets (diffuse, roughness, normal GL, displacement, AO).
**Check:** VRAM/RAM fits (Cycles GPU: total textures < 60–70 % of VRAM).

### B065 · Material calibration against references
**Use:** before the final render.
**Do:** keep albedo in physical ranges: no pure black (≥ 0.02) or pure white (≤ 0.85–0.9) base colours (fresh snow ~0.85, concrete 0.25–0.45, asphalt 0.05–0.1, grass 0.08–0.2); roughness from reality (glass 0–0.05, polished stone 0.1–0.2, concrete 0.6–0.9); compare a test render with a real photo of the material in similar light (side-by-side `look`).
**Check:** under AgX at normal exposure, nothing glows or goes muddy.

### B066 · Photoreal texturing checklist (run per hero material)
**Use:** last step before final lighting/render.
**Do:** 1 bevel ✓ 2 real scale ✓ 3 colour spaces ✓ 4 UV/box decided, no stretching ✓ 5 tiling broken ✓ 6 roughness varies ✓ 7 imperfections layer ✓ 8 dirt/streaks where physics puts them ✓ 9 displacement/bump depth plausible ✓ 10 calibrated albedo ✓. Report as a table with the material names.
**Check:** all 10 ✓ for hero materials; mid/far materials need 1–5 only.
