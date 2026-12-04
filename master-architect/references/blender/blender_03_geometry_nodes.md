# Blender skills 03 — Geometry Nodes and procedural architecture (B029–B038)

### B029 · Geometry Nodes from Python (version-safe)
**Use:** any parametric element driven from code.
**Do:** `ng = bpy.data.node_groups.new(name, 'GeometryNodeTree')`; sockets with `mp.gn_socket(ng, 'Geometry', 'NodeSocketGeometry')` (+ OUTPUT) and parameters (`NodeSocketFloat`, `NodeSocketInt`, `NodeSocketObject`, `NodeSocketMaterial`); `group.inputs.new()` is gone since 4.0. Set modifier inputs with `mp.gn_set(mod, 'Spacing', 1.5)` — on 5.2 the old `mod['Socket_2'] = v` raises TypeError; the value lives at `mod.properties.inputs.Socket_2.value`. Read socket names of GN nodes from `node.inputs` before linking (names change between versions).
**Check:** expose 3–6 parameters (spacing, depth, count, seed, material) so the user can tune in the N-panel.

### B030 · Curtain wall / mullion grid
**Use:** glazed façades.
**Do:** façade plane → Grid or `Mesh to Curve` of edges at mullion spacing (1.2–1.5 m horizontal, floor height vertical) → `Curve to Mesh` with a rectangle profile 50 × 150 mm → realise; glass panel = plane with solidify 24 mm; spandrel at slab zone.
**Check:** mullion lines align with floor slabs and the grid.

### B031 · Trusses and space frames
**Use:** long-span roofs, atria, canopies.
**Do:** truss: top/bottom chords + diagonals from points along a curve (depth span/10–15), members as `Curve to Mesh` with circle/box profile; space frame: grid of points two layers offset ½ module + diagonal connections, nodes as spheres.
**Check:** depth and module from A113.

### B032 · Fins, louvres and attractor façades
**Use:** shading façades (A125) and parametric concepts.
**Do:** points on façade lines → instance a fin; rotation/depth driven by distance to an attractor empty or by sun direction (dot product of normal and sun vector); seed for variation; materials per fin type.
**Check:** count unique fin types (fabrication logic) and report it.

### B033 · Railings and balustrades along paths
**Use:** stairs, atria edges, balconies, ramps.
**Do:** curve path → resample at baluster spacing (≤ 100–150 mm for kids-safe infill or 1.2 m posts + glass) → instance posts; handrail = curve to mesh (Ø 40–50 mm) at 0.9 / 1.1 m; glass balustrade as extruded band 12 mm.
**Check:** heights from A102/A107.

### B034 · Jaali, perforated and pattern panels
**Use:** screens, cladding with patterns.
**Do:** light option: alpha mask image on a panel (Cycles: mix transparent; EEVEE: blend/dither); real geometry option: grid of holes via boolean of instanced cylinders (heavier); pattern density from daylight needs.
**Check:** use geometry only for close-ups; alpha for distant views.

### B035 · Scatter vegetation and ground cover
**Use:** lawns, planters, forests, hedges.
**Do:** `Distribute Points on Faces` (Poisson disk, min distance by plant size) on a selected area (vertex group / attribute) → `Instance on Points` with a collection of 3–5 plant variants, `Random Value` for scale 0.8–1.2 and Z rotation, `Realize` only if exporting.
**Check:** density by distance from camera (denser near, sparse far) to save memory.

### B036 · Parametric stairs
**Use:** many stairs of different heights.
**Do:** inputs: rise, riser count, tread, width, landing → mesh line of N points → instance treads (box) with offsets (i × tread, i × riser) → waist slab via convex hull of tread corners; mirror for dog-leg.
**Check:** riser × count = rise exactly.

### B037 · Roads, kerbs and markings along curves
**Use:** site roads, parking, footpaths.
**Do:** road centre curve → `Curve to Mesh` with road profile (carriageway + kerb 150 mm + footpath); markings as dashed instances along the curve (3 m dash / 3 m gap typical urban); parking bays from a grid 2.5 × 5.0.
**Check:** widths from A020/A059.

### B038 · Masonry, tiles and cladding modules
**Use:** close-up hero surfaces where texture tiling shows.
**Do:** instance real bricks/tiles/stone panels on a grid with joints (brick 230 × 75 + 10 mm joint; cladding 600 × 1200) and per-instance random colour attribute fed into the material (Attribute node) — the most realistic look for hero walls.
**Check:** only on surfaces within ~10 m of the hero camera.
