# Blender skills 10 — Drawings from 3D, diagrams, animation, export, QA (B105–B120)

### B105 · Line drawings with Freestyle / Line Art
**Use:** elevations, axonometrics, sectional perspectives with linework.
**Do:** Freestyle (Render → Freestyle; line sets: silhouette, crease 135°, border, external contour; thickness 1–2 px scaled to resolution) or Grease Pencil Line Art modifier (5.x: GPv3 API) on a collection; white/clay material underneath; export SVG via Freestyle SVG add-on if enabled.
**Check:** line weights read cut > outline > detail.

### B106 · Sectional perspective
**Use:** presentation sections (A075).
**Do:** `mp.section_cut(objects, plane_point, plane_normal)` places a boolean box on the far side of the cut plane (non-destructive); cut faces get a solid poché material (black/dark grey) via a separate "cap" — simplest: give each object a second material slot used on boolean-created faces (Boolean modifier Material mode "Transfer") or render a flat-coloured section plane behind; one-point camera perpendicular to the cut, lens 24–35 mm.
**Check:** cut position = the 2D section line (same coordinates).

### B107 · Exploded axonometric
**Use:** structure/services/programme diagrams.
**Do:** duplicate collections per layer (structure, floors, cores, façade, roof), offset each in Z (e.g. 8–15 m apart), dashed guide lines (Freestyle or thin cylinders) between layers, ortho isometric camera (B092), clay + colour coding.
**Check:** labels added in the sheet, not in 3D.

### B108 · Zoning / programme colour model
**Use:** zoning diagrams from the 3D.
**Do:** materials per zone with the zoning colours (A035), slight transparency on upper floors to show lower ones, ortho axo camera; legend built on the sheet.
**Check:** colours identical to the 2D zoning plan.

### B109 · Circulation and fire-escape diagrams in 3D
**Use:** jury explanation of flows.
**Do:** curves along routes (public red, service grey, fire green) with arrow heads (array along curve), cores highlighted, people icons; render with EEVEE/Workbench.
**Check:** routes match the plans (A008, A101).

### B110 · Plan and elevation renders
**Use:** rendered plans/elevations for boards.
**Do:** ortho top camera at slab level with a cutter above (section box) for rendered plans; ortho elevations with soft sun shadows at 45°; scale noted (ortho scale ↔ sheet scale).
**Check:** overlay with the CAD drawing at the same scale.

### B111 · Diagram styling
**Use:** all analytical renders.
**Do:** one style for the whole set: clay base, max 3 accent colours, ambient occlusion, soft sky, no textures, consistent camera.
**Check:** diagrams look like one family on the board.

### B112 · Model-to-CAD export
**Use:** sending 3D linework back to AutoCAD.
**Do:** Freestyle SVG → import in AutoCAD via a converter, or compute section/plan intersections in Python (bmesh.ops.bisect_plane on copies → edges → DXF with ezdxf), keep metres.
**Check:** exported lines align with the CAD grid.

### B113 · Walkthrough animation
**Use:** walkthrough videos.
**Do:** waypoints at eye height 1.65 m → Catmull-Rom/Bezier path → camera Follow Path, look-target empty with Track To, speed 1.0–1.4 m/s walking, holds at atria, escalator rides between floors; 24–30 fps; ~2–3 min max; check frames with `look(mode=frames)`.
**Check:** no camera passing through walls/furniture; smooth acceleration.

### B114 · Construction / assembly sequence animation
**Use:** explaining structure and phasing.
**Do:** collections appear in order (foundation → columns → slabs → cores → façade → landscape) using keyed visibility or scale-Z from 0 to 1 with ease; 2–4 s per stage.
**Check:** order matches real construction logic.

### B115 · Sun-path / day-cycle timelapse
**Use:** climate storytelling.
**Do:** keyframe `mp.sun_and_sky` hourly from 06:00 to 18:00 (one frame per 10 min), sky follows, exposure keyed to avoid dark ends.
**Check:** shadows sweep in the correct direction for the hemisphere.

### B116 · Animation (5.x slotted actions)
**Use:** any keyframing by code.
**Do:** use `obj.keyframe_insert(data_path, frame=…)` (works in all versions); avoid `action.fcurves` (removed in 5.0 — layered/slotted actions: use the slot's channelbag to edit curves); set interpolation through the keyframes returned by the channelbag only on 5.x.
**Check:** play back once in the viewport (or render frames 1, mid, end).

### B117 · Scene optimisation
**Use:** big projects (malls, campuses).
**Do:** instances/linked duplicates for repeated items, collection instances for repeated floors, decimate far context, Simplify (max subdivision, texture limit), persistent data for animations, purge orphan data, keep the .blend < 1–2 GB.
**Check:** viewport stays interactive (≥ 10 fps in solid mode).

### B118 · Linking and library files
**Use:** team or multi-file projects.
**Do:** keep the building in `MODEL.blend`, landscape in `SITE.blend`, entourage library `ASSETS.blend`; link collections (File → Link) into `RENDER.blend`; relative paths; pack only for sending.
**Check:** Find Missing Files reports none.

### B119 · Export to other tools
**Use:** Lumion, Twinmotion, Unreal, web, VR, Rhino/SketchUp.
**Do:** FBX (scale 1.0, Apply Transform, Forward −Z/Up Y as the target expects, embed textures off — copy texture folder), glTF/GLB for web/VR (bake procedural materials first, B063), USD for Twinmotion/Omniverse, OBJ for geometry only; triangulate only if the target needs it.
**Check:** re-import to Blender or the target: scale and materials survive (X002).

### B120 · Blender final QA (before showing renders)
**Use:** every delivery.
**Do:** run `mp.report_scene()` + X020 photoreal checklist + B066 texturing checklist + B076 landscape QA; confirm the model matches the latest drawing revision (levels, openings, cores); save `<proj>_R<n>.blend` (copy) and list render files.
**Check:** a final table PASS/FAIL to the user; known gaps stated.
