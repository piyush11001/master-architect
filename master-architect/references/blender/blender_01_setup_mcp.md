# Blender skills 01 — Setup, MCP rules, version safety (B001–B012)

Helper library: `scripts/blender/mp_helpers.py` (tested on Blender 5.2 LTS by `tests/test_blender_helpers.py`). Load it first in every session:
```python
import importlib.util, bpy
P = r"C:/Users/<you>/.claude/skills/master-architect/scripts/blender/mp_helpers.py"   # adjust to the install path
spec = importlib.util.spec_from_file_location("mp_helpers", P)
mp = importlib.util.module_from_spec(spec); spec.loader.exec_module(mp)
```

### B001 · Session start (MCP)
**Use:** every Blender task.
**Do:** `get_addon_status` (version, libraries: Poly Haven / Sketchfab / generators on?), `get_scene_info`, then load mp_helpers. If Blender is closed, run `blender.exe -b <file> --python script.py` (B012).
**Check:** state Blender version + which asset libraries are on before planning materials.

### B002 · Version-safe API rules (4.2 → 5.x)
**Use:** writing any bpy code.
**Do:** find nodes by `node.type`, never by name; read enums from RNA (`mp.enum_items`); EEVEE id `BLENDER_EEVEE_NEXT` on 4.2–4.5, `BLENDER_EEVEE` on 5.x (`mp.set_engine`); Principled v2 names: `Emission Color`, `Transmission Weight`, `Coat Weight`, `Specular IOR Level`; **5.x renamed `Fac` sockets to `Factor`** (noise, wave, color ramp, mix) — use `mp.sock(node, 'Factor', 'Fac')`; Mix colour = `ShaderNodeMix` with `data_type='RGBA'` (pick sockets by name AND type); sky types in 5.2: SINGLE_SCATTERING / MULTIPLE_SCATTERING / PREETHAM / HOSEK_WILKIE (Nishita renamed); `scene.node_tree` (compositor) → `scene.compositing_node_group` in 5.x; `action.fcurves` removed in 5.0 (slotted actions); `context.copy()` overrides → `context.temp_override`; `use_nodes` deprecated in 5.x.
**Check:** wrap engine/enum assignments in try/except TypeError; print the version at the top of the run.

### B003 · Units and scale
**Use:** first step of any model.
**Do:** `mp.set_units_metric()` (metric, scale 1.0, metres); model in CAD plan coordinates (x, y in m) with ±0.00 = road or plinth as in the level table (A044). Large survey coordinates: subtract an origin offset and store it in a custom property `scene["mp_origin"]`.
**Check:** a 1.7 m person block measures 1.70 m.

### B004 · Collections and naming
**Use:** organising every scene.
**Do:** root collection `<PROJ>_ROOT` → `SITE`, `LANDSCAPE`, `BUILDING_<floor>`, `STRUCTURE`, `FACADE`, `GLAZING`, `CORES`, `ROOF`, `CONTEXT`, `ENTOURAGE`, `LIGHTS`, `CAMERAS`, `HELPERS` (hidden in render). Objects `<CAT>_<floor>_<name>` (e.g. `SLAB_L2`, `WALL_GF_ext`). Materials `<MAT>_<variant>` (CONC_board, GLASS_clear).
**Check:** nothing loose in the scene root collection.

### B005 · Helpers in a text datablock
**Use:** long sessions through MCP (code must be re-sent each call).
**Do:** store mp_helpers in `bpy.data.texts["mp_helpers.py"]` once; each later call does `ns = {}; exec(bpy.data.texts["mp_helpers.py"].as_string(), ns)` and uses `ns['prism']` etc. Saves tokens and keeps behaviour identical.
**Check:** the text datablock is saved inside the .blend.

### B006 · Safe code execution
**Use:** every execute-code call.
**Do:** small steps (one collection or system per call), idempotent (delete/rebuild your own collection, never the user's), return a short dict of results, catch exceptions and print them. Never delete objects you did not create.
**Check:** after each call, `look` at the result (B007).

### B007 · Look early, look often
**Use:** after each modelling/material/lighting step.
**Do:** MCP `look` in viewport (solid) for geometry, material preview for materials, rendered for lighting; small max_size for quick checks, larger only for finals. Compare against the CAD plan screenshot.
**Check:** describe what you see and what you will fix before the next step.

### B008 · File versioning
**Use:** every save.
**Do:** never overwrite the user's .blend: `bpy.ops.wm.save_as_mainfile(filepath=..._R<n>.blend, copy=True)`; renders to `Renders/<view>_R<n>.png`; keep a `CHANGELOG.txt` next to it.
**Check:** previous files untouched (modification time unchanged).

### B009 · Importing CAD (DXF/SVG/OBJ)
**Use:** bringing plans into Blender.
**Do:** preferred: read DXF with ezdxf outside Blender, build polygons in Python (shapely), send vertex lists to `mp.prism` (exact, layer-aware). Alternatives: Blender DXF importer add-on (check it is enabled), SVG import (scale = 1 px → m factor), OBJ from Rhino/SketchUp. Always verify one known dimension.
**Check:** plan overlay (image empty or DXF lines) aligns with the model at 3 corners.

### B010 · Asset libraries via MCP
**Use:** trees, people, cars, furniture, HDRIs, textures.
**Do:** `search_assets` → `import_asset` (Poly Haven CC0 textures/HDRIs/models, Sketchfab, Poly Pizza); `generate_3d` only for one-off hero objects (costs a credit, 1–3 min). Imported models arrive at random scale: use `world_bounding_box`, scale to real size (tree 6–12 m, person 1.7 m, car 4.5 m), put on the ground.
**Check:** log asset name + licence in `assets_credits.md` (X019).

### B011 · Block model build (Stage 0, no block model)
**Use:** the user has no block/massing model.
**Do:** from `block_model.json` (A033): one `mp.box` per zone box, material colour per zone (public red, semi orange, private blue, service grey, circulation yellow), cores dark grey, labels as text objects, site boundary + setbacks as curves, collection `BLOCK_MODEL`. Cameras: top ortho + 2 axonometrics (B092). Render workbench/EEVEE quickly.
**Check:** areas per box printed vs programme; the user confirms.

### B012 · Background (no-UI) runs
**Use:** Blender not open, batch work, heavy renders.
**Do:** `blender.exe -b "<file>.blend" --python script.py -- args`; inside: parse `sys.argv[sys.argv.index('--')+1:]`, build, `save_as_mainfile(copy=True)` to a new file, render stills; end with `os._exit(0)` after flushing. Windows path: `C:\Program Files\Blender Foundation\Blender <ver>\blender.exe`.
**Check:** script prints a RESULT line; the exit code is 0.
