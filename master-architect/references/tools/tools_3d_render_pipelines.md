# Tool skills — SketchUp, Rhino, Lumion, Twinmotion (+ interop) (X001–X020)

Pick the tool by the job, then follow its workflow. Blender (B-skills) stays the default because its MCP is proven in this skill; use the others when the user has a model there, asks for them, or needs their strengths.

| Need | Best tool |
|---|---|
| Quick massing, the user's existing .skp, push/pull from CAD | SketchUp (X003–X006) |
| Complex / parametric façades, curved forms, Grasshopper | Rhino (X007–X010) |
| Fast photoreal stills/video with big landscape + people libraries | Lumion (X011–X013) or Twinmotion (X014–X016) |
| Full control, procedural materials, scripted pipeline, free | Blender (B-skills) |

### X001 · Detect what is available
**Use:** before choosing a tool.
**Do:** look at the tool list for MCP servers named like `sketchup`, `rhino`, `blender`, `twinmotion`; check installed apps (Windows: `Get-ChildItem "C:\Program Files" -Filter *SketchUp*` / `*Rhino*` / `*Lumion*` / `*Twinmotion*`). Report: tool, version, MCP yes/no.
**Check:** never install a plugin or MCP server without the user's yes (say what it is, its source, and that it runs code inside the app).

### X002 · Interop formats, units and axes
**Use:** moving models between CAD, SketchUp, Rhino, Blender, Lumion, Twinmotion.
**Do:** units metres everywhere (or mm consistently). DWG/DXF → plans/sections; SKP native for Lumion/Twinmotion; 3DM for Rhino; FBX (Y-up, set "apply transform"/scale 1.0) for Lumion/Twinmotion/Unreal; glTF/GLB for web; USD for Twinmotion/Omniverse; OBJ for geometry only; IFC for BIM. Blender is Z-up; FBX/glTF are Y-up — use the exporter's axis options, never rotate the model by hand. Keep the CAD origin: model near 0,0,0 (shift large survey coordinates and note the offset).
**Check:** import a 1 m test cube with the model; it must measure 1.000 m in the target app.

### X003 · SketchUp MCP setup
**Use:** the user wants SketchUp driven by AI.
**Do:** options found on GitHub: `zinin/sketchup-mcp2` (Python server + Ruby extension over local TCP, `uvx sketchup-mcp2`; its `eval_ruby` tool is off by default), `darwin/supex` (macOS-first, full Ruby API REPL), `tarkiin/sketchup-mcp` (HTTP localhost:8080). Pattern: install the .rbz in Extension Manager → start the server from the Extensions/Plugins menu → register the MCP in the client config. Default port is often 9876 — the Blender MCP may use the same port, so set a different one for SketchUp. Keep the server on localhost.
**Check:** a test call returns the model name and units before any modelling.

### X004 · SketchUp modelling workflow (from CAD plans)
**Use:** building the 3D model in SketchUp.
**Do:** Model Info → Units: metres/mm, precision 0.001. Import the cleaned DWG (only wall, column, opening, level layers) into its own tag; group it and lock. Push/pull walls per floor at the level table heights (A044); each element a **group or component** (walls, slabs, columns, glazing, railings, furniture), tags by category (A-WALL, A-SLAB, A-GLAZ, L-TREE…), floors as separate groups. Front faces white (Reverse faces where blue shows outside). Windows/doors as components with cut-opening. Purge unused before export.
**Check:** no loose geometry at top level; no reversed faces (Monochrome style check); dimensions match the CAD.

### X005 · SketchUp materials for photoreal export
**Use:** before Lumion/Twinmotion/Blender export.
**Do:** one material per real material with a clear name (CONC_board, GLASS_clear, STONE_granite…), textures sized to real-world dimensions (e.g. brick 0.24 × 0.075 module), position textures on visible faces, avoid default "Material1". Glass slightly tinted with opacity; never paint inside faces of groups differently from the group unless intended.
**Check:** material list ≈ real materials (10–30), not hundreds of duplicates.

### X006 · SketchUp Ruby automation via MCP
**Use:** repetitive modelling (floors, façade fins, louvres, arrays).
**Do:** small Ruby snippets: `model = Sketchup.active_model; ents = model.active_entities; model.start_operation('MakePlan R1', true) … model.commit_operation` (one undo step). Create faces from point arrays in inches internally — convert with `.m` / `.mm` (e.g. `10.m`). Put each generated set in its own group + tag.
**Check:** one `start_operation` per action so Ctrl+Z removes it cleanly.

### X007 · Rhino MCP setup
**Use:** the user wants Rhino/Grasshopper driven by AI.
**Do:** `jingcheng-chen/rhinomcp` (Rhino 8 plugin from the Package Manager, start with the `mcpstart` command; client: `uvx rhinomcp`; Claude Code: `claude mcp add rhino -- uvx rhinomcp`). It exposes geometry creation, document info, layers/materials, RhinoScript-Python execution and Grasshopper tools. Alternatives: `mustafaisildakcom/rhino-mcp`, Grasshopper-focused `alfredatnycu/grasshopper-mcp`.
**Check:** document units = metres (or mm) and tolerance 0.001 before modelling.

### X008 · Rhino modelling workflow
**Use:** complex or curved buildings, façades.
**Do:** import DWG to layers; layer tree by element AND material (Lumion ignores Rhino layers but reads materials — so assign materials by layer); closed polysurfaces for solids (`ExtrudeCrv` + `Cap`), `BooleanDifference` for openings, `Contour` for floor plates of free-form masses, `Make2D` / `ClippingDrawings` for plan/section line work back to CAD. Keep surfaces' normals outward (`Dir`).
**Check:** `SelBadObjects` returns nothing; `What` on key solids says "closed".

### X009 · Grasshopper parametric façades
**Use:** fins, louvres, panels, perforations driven by sun/views.
**Do:** surface → `Divide Domain²` → panel grid → attractor (sun vector / point) → fin rotation/depth or perforation radius → `Bake` to a named layer. Ladybug for sun vectors / radiation if installed. Keep panel sizes to a fabrication module (e.g. 1.2 × 3.0 m) and count unique panels.
**Check:** panel schedule (count by type) exported to CSV.

### X010 · Rhino to renderers
**Use:** sending Rhino models to Lumion/Twinmotion/Blender.
**Do:** Lumion: LiveSync for Rhino (live) or export FBX/DAE; Twinmotion: Datasmith Exporter + Direct Link (X014); Blender: export FBX/OBJ in metres or 3DM import add-on. Split very large meshes by material; mesh settings: smooth, max edge length ~ 0.5 m for curved panels.
**Check:** curved surfaces show no faceting in the renderer at hero camera distance.

### X011 · Lumion workflow (no official MCP/API)
**Use:** fast photoreal stills/video, big landscape.
**Do:** there is no official Lumion MCP or scripting API; automation means preparing the model and settings, then the user (or computer-use with permission) operates Lumion. Link: LiveSync plugin (SketchUp, Rhino, Revit, ArchiCAD…) for real-time sync incl. PBR material parameters (Lumion 2026), or import .skp/.fbx/.dae. Assign Lumion library materials per imported material; add context (terrain, trees, people, cars) from the library; place cameras at the same positions as the Blender/plan cameras (B087–B094).
**Check:** model imported in metres (people at 1.7 m look right); faces not flickering (no coplanar duplicates).

### X012 · Lumion photoreal settings
**Use:** final Lumion renders.
**Do:** real sun position for the site (location + date/time), real sky / sky light, ray tracing on (RTX GPU), reflections on glass/water, materials with weathering + edge wear, foliage variety (3–5 species from the site list), people with motion blur for life, camera eye height 1.6 m, two-point perspective, mild depth of field, output 4K or larger for boards.
**Check:** compare against a real photo reference: shadows, sky, vegetation density, scale.

### X013 · Lumion → sheets/video
**Use:** delivering Lumion output.
**Do:** still sets: hero, aerial, eye-level, interior, night; video: 10–20 s clips, slow camera moves (1–1.5 m/s walking), 24–30 fps, 1080p minimum; name files `<PROJ>_<VIEW>_<REV>.png`; place on boards via the sheet builder (A148).
**Check:** same camera names as the Blender set so views are comparable.

### X014 · Twinmotion Datasmith Direct Link
**Use:** Twinmotion from SketchUp, Rhino, Revit, ArchiCAD.
**Do:** install the Datasmith Exporter plugin in the design app → in Twinmotion Import → Direct Link tab → pick the scene; Auto Sync pushes every change (Rhino's button looks the same on/off — confirm in its command history), or Synchronize manually. Hierarchy, components and materials are kept. For single planes with different materials per side, import both faces.
**Check:** after each sync, materials you changed in Twinmotion are still applied (re-check substitutions).

### X015 · Twinmotion photoreal settings
**Use:** final Twinmotion renders.
**Do:** Path Tracer for finals (Windows only; Low/Medium/High presets set samples and bounces in Preferences; enable multi-GPU if present); geo-location for the sun; real-world materials from the library (or Quixel/Megascans assets), vegetation with Season/Growth settings, people/vehicles, exposure + white balance, depth of field, 4K+ output. Known issue: very large Rhino Datasmith imports can hang the path tracer — split or simplify.
**Check:** render one low-sample frame first; then the final.

### X016 · Twinmotion MCP (third-party) — use with care
**Use:** only if the user asks for AI-driven Twinmotion.
**Do:** no official Twinmotion MCP was found; a third-party hosted server (ScanBIM Labs "twinmotion-mcp") works through Autodesk Platform Services (APS) credentials and imports Revit models to the cloud. Tell the user it uploads their model to a third-party service and needs their APS keys; get their yes before using.
**Check:** prefer Direct Link + manual/computer-use control for private projects.

### X017 · Revit MCP (official)
**Use:** BIM projects in Revit 2027+.
**Do:** Autodesk released an official open-source Revit MCP server (2026, Apache 2.0). If present, use it to read levels, grids, walls, rooms, sheets; otherwise keep the pyRevit route in SKILL.md.
**Check:** levels/grids in Revit match the level table (A044).

### X018 · Same cameras across tools
**Use:** comparing or mixing renderers.
**Do:** store camera list in `cameras.json` (name, position, target, focal length, sensor 36 mm, shift) in plan coordinates; recreate in Blender (B087), SketchUp scenes, Rhino named views, Lumion/Twinmotion (manually from the numbers).
**Check:** overlay a quick render from two tools — horizon and building edges coincide.

### X019 · Asset libraries (legal sources)
**Use:** trees, people, cars, furniture, textures.
**Do:** free/CC0: Poly Haven (textures, HDRIs, models), ambientCG (CC0 PBR), Poly Pizza; BlenderKit (free tier); SketchUp 3D Warehouse (check licence); Lumion/Twinmotion built-in libraries; Quixel Megascans (free with Unreal/Twinmotion terms). Note the licence + URL of every asset in `assets_credits.md`.
**Check:** no watermarked or paid asset used without a licence.

### X020 · Photoreal acceptance test (any renderer)
**Use:** before showing any render.
**Do:** 10 checks: real-world scale (people 1.7 m, doors 2.1 m), bevelled edges catching light, no texture stretching/obvious tiling, roughness varies, glass reflects + slight tint, believable sun + sky, contact shadows/AO under objects, vegetation density and variety, camera eye height and vertical lines vertical, exposure/white balance natural (AgX/filmic).
**Check:** list PASS/FAIL; fix FAILs before sending.
