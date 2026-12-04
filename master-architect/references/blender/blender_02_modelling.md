# Blender skills 02 — Architectural modelling from the drawings (B013–B028)

The 3D model is built FROM the confirmed plans, sections and level table — never invented. If the model and drawings disagree, the drawings win; report the clash.

### B013 · Plan-to-model pipeline
**Use:** every exterior/interior model.
**Do:** for each floor: walls (poché polygons) → `mp.prism` from SSL to next SSL − beam; slabs = floor polygon minus voids (shapely difference) → prism with slab thickness; columns from the column plan; cores from the plan; glazing from window/glass layers. One collection per floor.
**Check:** overlay a top ortho render on the CAD plan: edges coincide.

### B014 · Walls with openings
**Use:** façades and interiors.
**Do:** build wall prisms, then boolean cutters per door/window from the plan (width, sill, head from A049/A050) — or build walls as segments between openings (cleaner topology, faster). Apply booleans only at the end (keep modifiers live while designing).
**Check:** no z-fighting faces; openings align on every floor.

### B015 · Slabs, fascias and edges
**Use:** floor plates and roof.
**Do:** slab 0.2–0.25 m + finish; fascia/projecting edge 0.3–0.6 m where the elevation shows; drip edge; slab edge bevel 5–10 mm (B051).
**Check:** slab tops at FFL, bottoms at FFL − thickness (from level table).

### B016 · Columns and structure
**Use:** visible structure, under-crofts, atria.
**Do:** columns as prisms (square) or cylinders (round, 32+ segments), beams under slabs at grid lines (depth span/12), transfer girders, trusses for long spans (array of members or GN, B031).
**Check:** column grid = CAD grid.

### B017 · Glazing and curtain walls
**Use:** windows, shopfronts, curtain walls.
**Do:** glass as a single thin solid (6–24 mm) or a plane with solidify (Cycles: solid with thickness refracts correctly); mullions/transoms 50 × 150 mm at 1.2–1.5 m c/c (array modifier or GN B030), spandrel panels at slabs, frames with bevel.
**Check:** glass has thickness or is set thin-walled; normals outward.

### B018 · Stairs
**Use:** feature stairs, fire stairs visible in 3D.
**Do:** generate treads/risers from riser/tread/width (A051) in Python (one tread = box), stringer or waist slab, landings, handrails 0.9 m (curve with bevel or GN). Fire stairs as solid towers with mumty in exterior models.
**Check:** riser count × riser = floor-to-floor.

### B019 · Ramps and escalators
**Use:** vehicular ramps, accessible ramps, escalators.
**Do:** ramp = slab sheared to the slope (1:12 / 1:8), side walls/rails; escalators = real asset or simple truss + steps + glass balustrade at 30°, length from A053.
**Check:** slope matches drawing labels.

### B020 · Roofs and roof features
**Use:** roof plans in 3D.
**Do:** parapets 1.0–1.2 m, mumties, water tanks, AHUs/chillers boxes, solar panels tilted at site latitude facing south (northern hemisphere), skylights (glass + frame), green roof (soil 150–300 + plants).
**Check:** every feature exists in the roof plan (A058).

### B021 · Façade elements
**Use:** fins, louvres, jaali, screens, planters.
**Do:** fins as arrays on the grid (depth/spacing from A125), louvres angled, jaali as boolean pattern on a panel or alpha-masked texture (lighter), planter troughs with green walls; parametric versions in GN (B030–B034).
**Check:** rhythm matches the elevation drawing.

### B022 · Doors, windows and frames
**Use:** close-up/eye-level views.
**Do:** frame profiles 50–100 mm with bevel, handles, glass inset 20–40 mm from the wall face (shows depth), sills and lintels/chajjas.
**Check:** no glass flush with the wall face (looks fake).

### B023 · Topology hygiene
**Use:** before materials/UVs.
**Do:** merge by distance (0.1 mm), recalc normals outside, remove loose geometry, apply scale (Ctrl+A → Scale) before bevel/UV, avoid n-gons on curved/deformed surfaces, triangulate nothing manually.
**Check:** face orientation overlay all blue outside.

### B024 · Terrain and site
**Use:** sloping sites, landscape base.
**Do:** from contour polylines: points → Delaunay (scipy/shapely) → mesh, or GN "points to mesh"; cut building pads and basement ramps; roads/footpaths as separate meshes 0.15 m kerb height; site boundary wall.
**Check:** spot levels on the site plan match terrain z within 0.05 m.

### B025 · Context buildings
**Use:** urban sites.
**Do:** neighbours as simple massing (white/grey clay material, or soft façade texture), heights from the site analysis or OSM (Blender OSM add-on / blosm if installed), roads, pavements, streetlights.
**Check:** context does not block the hero camera (B088).

### B026 · Pods, capsules and special forms
**Use:** the user's metabolist pods and similar.
**Do:** rounded box (bevel with segments 6–8), porthole windows via boolean cylinders, capsule lifts as glass cylinders on rails outside the tower footprint.
**Check:** pods do not intersect towers or trees.

### B027 · Interiors
**Use:** interior renders and walkthroughs.
**Do:** walls inward-facing with thickness, ceilings + false ceilings (FFL + 3.0), skirting 100 mm, light fixtures matched to the RCP, furniture from the furniture plan (asset library), door frames, floor finishes with real tile sizes.
**Check:** interior and exterior share the same model (or linked collections).

### B028 · Model QA
**Use:** before materials.
**Do:** script checks: objects without material, non-applied scale, flipped normals, duplicate overlapping objects (same bbox), objects below ground, huge polycounts (> 2M tris per object), hidden-but-renderable helpers.
**Check:** print a table; fix before texturing.
