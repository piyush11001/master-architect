# Blender skills 06 — Landscape, vegetation and entourage (B067–B076)

### B067 · Landscape from the ground plan
**Use:** every exterior model.
**Do:** from the site plan / GF landscape plan: site boundary, setbacks, roads + footpaths with markings (B037), gate, drop-off, plaza, steps + 1:12 ramps, paths, under-croft paving, raised planters, pools cut into the site, lawns, boundary wall, benches, bollards, street lights — at true levels (road ±0.00, kerb +0.15, site +0.45, paving +0.47 or as the level table says).
**Check:** top ortho render overlays the landscape plan.

### B068 · Trees from the site analysis (species, size, placement)
**Use:** planting.
**Do:** species from the site analysis native list (A019) — e.g. for coastal India: neem, peepal, rain tree, gulmohar, coconut palm, bamboo, frangipani; real heights (palm 10–15 m, rain tree 15–20 m canopy 20 m, ornamental 4–6 m). Prototypes from Poly Haven / Sketchfab / generated, 3–5 variants per species, placed as linked duplicates (`mp.scatter`) with scale 0.85–1.15 and random Z rotation; avenue trees 6–10 m c/c; windbreak rows on the hot-wind side.
**Check:** trees never clash with buildings, pods, lights or the hero camera view.

### B069 · Shrubs, hedges, groundcover and grass
**Use:** planters, lawns, edges.
**Do:** hedges as boxes with leaf scatter or hedge assets 0.6–1.2 m; groundcover via GN scatter (B035) in planters; lawns: image grass for far, geometry grass (hair curves or scattered blades) within 15 m of the camera; dry/brown patches for realism in hot climates.
**Check:** no perfectly uniform carpet of grass.

### B070 · Water features
**Use:** pools, reflecting pools, fountains, ponds.
**Do:** cut the basin into the site (boolean), coping stones, tiled bottom, water surface 50–100 mm below coping with B047 material, gentle wave bump; fountains with particle/simple curved jets.
**Check:** reflections show the building (place to reward the hero camera).

### B071 · People
**Use:** scale and life in every eye-level render.
**Do:** 3D people assets or cut-out PNG cards (alpha, facing camera, shadow-catching) — real height 1.6–1.8 m; groups of 2–3, walking along paths, sitting on benches; motion-blurred walkers for life; no people inside glass walls or floating.
**Check:** eye level of standing people on the horizon line at 1.6 m camera height.

### B072 · Vehicles and street furniture
**Use:** roads, drop-offs, basements.
**Do:** cars 4.5 × 1.8 m, buses 12 m, two-wheelers; parked in bays, a few on roads (motion blur optional); street lights 6–9 m at 25–30 m c/c, bollards, benches, bins, signage, bicycle stands.
**Check:** vehicles on the correct side of the road (India: left-hand traffic).

### B073 · Context and background
**Use:** urban or open sites.
**Do:** neighbour massing (B025), distant hills/skyline via HDRI or background plates, atmospheric depth (volume scatter or mist pass in compositing B101).
**Check:** context supports but does not compete with the building.

### B074 · Seasonal and climate look
**Use:** telling the climate story.
**Do:** monsoon: wet ground (lower roughness + darker), puddles (flat planes with water), overcast HDRI; summer: dry ground, harsh shadows; winter morning: low sun, haze. Match the site analysis (A014).
**Check:** vegetation colours match the season.

### B075 · Entourage at night
**Use:** night/dusk renders.
**Do:** street lights with real lamps (2700–4000 K), lit shop windows, car light trails (emission curves), fewer people, interior lights on (B083).
**Check:** light sources inside fixtures, not floating.

### B076 · Landscape QA
**Use:** before rendering exteriors.
**Do:** checks: nothing floating or buried (raycast down), tree count per species, plants inside planters only, no tree in front of the main entry in the hero view, paths connected, levels at steps/ramps right.
**Check:** report table; fix fails.
