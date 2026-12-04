# Blender skills 08 — Cameras and composition (B087–B094)

`mp.camera(name, loc, target, lens, two_point=True)` keeps the camera level and frames height with lens shift (verticals stay vertical). Store every camera in `cameras.json` (X018).

### B087 · Archviz camera rules
**Use:** every still.
**Do:** eye height 1.5–1.7 m for street views; focal length 24–35 mm exterior (full-frame 36 mm sensor), 16–24 mm interiors (avoid < 16 mm), 50–85 mm for details/compressed façades; two-point perspective (level camera + shift); aspect 3:2 or 16:9 for boards, 4:5 portrait for tall towers.
**Check:** vertical lines vertical in the render.

### B088 · Hero entrance view
**Use:** board 1 / cover image.
**Do:** 3/4 view showing the entrance façade and one side, sun lighting the entrance façade, people walking toward the entry, foreground element (tree branch, planter) for depth, keep the camera outside context blocks and clear of avenue trees.
**Check:** entry clearly readable; building fills 50–70 % of the frame.

### B089 · Aerial and bird's-eye views
**Use:** site planning, massing, landscape.
**Do:** 2 aerials: 45° from the main road corner and from the opposite corner; height 60–150 m depending on site; lens 35–50 mm; include roads and context to explain the site.
**Check:** north orientation consistent with drawings (state it in the caption).

### B090 · Interior and under-croft views
**Use:** atria, lobbies, levitated ground floors, courtyards.
**Do:** eye level 1.6 m, lens 20–24 mm, one-point perspective for symmetrical spaces, look toward light (windows/atrium) for depth, people for scale.
**Check:** ceiling and floor both visible; no camera inside a wall.

### B091 · Composition
**Use:** framing any shot.
**Do:** rule of thirds/golden ratio guides (camera overlay), leading lines (paths, edges) into the entrance, foreground–midground–background layers, horizon at 1/3, avoid tangents (building edge touching frame edge), breathing space in the direction of the façade.
**Check:** thumbnail at 10 % size still reads.

### B092 · Orthographic and axonometric cameras
**Use:** elevations, plans, axonometric diagrams (block model, form generation, exploded axo).
**Do:** orthographic camera, ortho scale = width of the subject + 10 %; elevation: rotation (90°, 0, facing angle); plan: (0,0,0) looking down; isometric: rotation (54.736°, 0, 45°); military axo variant (rotation 45° plan, 60°–90° tilt).
**Check:** ortho scale noted so drawings can be scaled (1 BU = 1 m).

### B093 · Form-generation and diagram cameras
**Use:** concept steps (A038), zoning, circulation diagrams.
**Do:** one fixed axonometric camera; each step is a collection; render each step with only its collection visible (view layer or hide_render loop); same lighting/material (clay B050 + one accent colour).
**Check:** all steps aligned when flipping through.

### B094 · Depth of field and lens effects
**Use:** detail shots, interiors.
**Do:** DOF only for close/detail views (f/2.8–5.6, focus object = subject empty); none on main exteriors (or very subtle f/11+); slight vignette and lens distortion in compositing optional (B101).
**Check:** the subject is sharp.
