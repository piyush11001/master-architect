# Blender skills 04 — Architectural material library (B039–B050)

Values are Principled BSDF starting points (Base Color linear-ish sRGB, Roughness, Metallic). For photoreal use image PBR sets through `mp.pbr_material` (B052–B055) and keep these as fallbacks. Real-world tile size goes in `size_m`.

### B039 · Concrete (board-formed, smooth, exposed)
**Use:** structure, brutalist façades, floors.
**Do:** `mp.procedural_concrete()` (mid-grey 0.45, board lines 150 mm, roughness 0.55–0.85, bump) or Poly Haven `concrete_*` sets, size 2–4 m. Never pure white; add stains/leaks (B058).
**Check:** mid-grey reads as concrete under AgX, not plaster.

### B040 · Glass (clear, tinted, frosted, mirror)
**Use:** windows, curtain walls, balustrades.
**Do:** `mp.glass('GLASS_clear','clear')` (transmission 1, IOR 1.52, roughness 0); tinted for high-performance façades (slight blue-green/grey); frosted roughness 0.3–0.4; reflective façade: metallic 0 + low roughness + dark tint. Give glass real thickness. EEVEE: enable raytracing / screen-space refraction for the material.
**Check:** interiors visible behind glass (add interior "fake rooms" or simple interiors for depth).

### B041 · Metals (steel, aluminium, copper, corten)
**Use:** frames, fins, cladding, railings.
**Do:** metallic 1, base colour = metal tint (steel 0.56, alum 0.91, copper 0.95/0.64/0.54), roughness 0.25–0.45 brushed, 0.05–0.15 polished; anodised: metallic 1 + coloured base; corten: rust image set, metallic 0, roughness 0.8.
**Check:** add anisotropy only on brushed close-ups.

### B042 · Wood (timber cladding, floors, louvres)
**Use:** warm façades, interiors.
**Do:** image set (Poly Haven `wood_*`, `plank_*`) with real plank widths (100–200 mm), grain along the length (rotate mapping), roughness 0.4–0.7, slight colour variation per plank (object random / attribute).
**Check:** grain direction correct on every face (box mapping can rotate it — use UVs on hero pieces).

### B043 · Brick and block
**Use:** masonry walls.
**Do:** brick sets size per module (230 × 75 + 10 mm joints → texture tile ≈ 0.96 × 0.34 m for 4 × 4 bricks; check the texture's brick count), displacement/bump for joints, mortar slightly lighter/rougher, laterite red for coastal Indian sites.
**Check:** brick course height ≈ 85 mm measured in the render.

### B044 · Stone and tiles
**Use:** paving, cladding, floors.
**Do:** granite/kota/sandstone sets with tile sizes 600 × 600 / 600 × 1200, joints 3–5 mm, roughness 0.3 polished – 0.8 flamed, random per-tile tint (B038).
**Check:** tile size matches the drawing finish schedule (A130).

### B045 · Plaster and paint
**Use:** walls, ceilings, interiors.
**Do:** base colour from the paint shade (avoid pure white: 0.8 max), roughness 0.6–0.9, very fine noise bump (scale 200+), slight dirt at the base.
**Check:** walls are not flat-shaded "CG white".

### B046 · Ground materials
**Use:** site, landscape.
**Do:** grass (image + scattered grass geometry close up), soil, red laterite, gravel (with displacement), asphalt (dark 0.05–0.08, rough 0.85, oil stains), paving bricks (herringbone), kerb concrete.
**Check:** asphalt is dark grey, not black.

### B047 · Water
**Use:** pools, ponds, fountains.
**Do:** transmission 1, IOR 1.33, roughness 0–0.05, base colour tinted cyan/teal, wave normal via noise/wave bump (small), pool tile beneath for colour, caustics off for speed (or shadow caustics in Cycles 3.2+ for hero pools).
**Check:** visible edge/coping and a darker deep end.

### B048 · Foliage and bark
**Use:** trees, shrubs, green walls.
**Do:** leaves: two-sided, base colour from texture, translucency/subsurface 0.1–0.3, roughness 0.5; bark: image set with displacement; vary hue per instance (Object Info → Random → small hue shift).
**Check:** trees not all identical green.

### B049 · Emission, lights and screens
**Use:** night views, signage, screens, LED strips.
**Do:** emission colour + strength (signage 5–20 W/m² equivalent, screens 2–5), keep real lamps for actual illumination (emission meshes are noisy light sources in Cycles).
**Check:** night renders have window glow from interior lights (B083).

### B050 · Clay / white model material
**Use:** massing, form-generation diagrams, competition white models.
**Do:** base 0.8, roughness 0.5, glass as light-blue translucent or same white with low transmission, ambient occlusion pass for edges, freestyle lines optional (B105).
**Check:** consistent across all diagram renders.
