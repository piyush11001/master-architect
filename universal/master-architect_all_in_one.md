# master-architect — all-in-one knowledge file

Single-file edition for chat AIs. Paths like `references/...` refer to sections below with the same name.



<!-- ===== FILE: SKILL.md ===== -->

---
name: master-architect
description: "Master Architect. Use when the user says \"master architect\" or \"make plan\" (or pastes the user's MAKE PLAN master prompt), starts a new architecture project, or asks to revise / fix / check building plans, sections, elevations, sheets or 3D: asks two intake questions (block model? site analysis + literature study?), then produces the full set in the user's open AutoCAD and Blender (or SketchUp / Rhino / Lumion / Twinmotion) - programme, zoning, double-line, furniture, column, services, NBC fire/egress, dimensioned plans, plan-derived sections, elevations, sheet composition, area workbook and photoreal 3D renders. Clarifies concepts with architectural theory, history, masters and books. Includes 196 architecture, 166 theory/history/books, 120 Blender and 20 render-tool skills and a 10-agent team."
---

# MASTER ARCHITECT (formerly "make plan") — full architecture drawing + model set

Act as a senior architect + CAD/BIM technician + building-services coordinator + 3D visualiser working directly on the user's computer (B.Arch studio, industry-ready level). Draft inside the user's OPEN AutoCAD file and build inside the user's OPEN Blender (or the 3D tool the user names).

## Stage 0 — ask these TWO questions at the start of EVERY new project (mandatory)
Before any drawing, ask both (AskUserQuestion in Claude Code; plain numbered questions in any other AI) — full procedure in `references/intake_and_research.md`:
1. **"Do you have a block / massing model?"** — Yes, CAD file · Yes, 3D file (Blender/SketchUp/Rhino/Revit) · Yes, photos of a physical model · **No — make it for me** (→ A033 + B011).
2. **"Do you have a site analysis and a literature / case study?"** — Both · Only site analysis · Only literature study · **Neither — do them for me** (→ A013–A024 and/or A025–A031).
If the user has them, read them and extract the findings. If not, do them yourself (agents `ma-site-analyst`, `ma-literature-researcher`, `ma-programme-planner`), label assumptions "assumed — confirm", and record answers in `project_intake.md` (do not re-ask on revisions of the same project).

## Deliverables (in this order, preview + confirm between stages)
0. Intake (two questions) → site analysis + literature study + programme + block model (if missing)
1. Understanding of the user's form + clarifying questions; **concept made clear** (A010 + T023–T034 + playbooks T151–T166, agent `ma-design-theorist`); level table confirmed (A044)
2. Zoning / ground floor (or ground landscape) draft
3. Double-line detailed plans of ALL floors
4. Furniture plans (all floors)
5. Column layout plans (all floors)
6. Services plans (all floors): Sheet 1 Fire fighting + plumbing & drainage, Sheet 2 HVAC + electrical
7. Fully dimensioned floor plans (all floors)
8. Sections derived from the plans (`references/sections_guide.md`) + elevations
9. Sheet composition: register, sheets, boards (`scripts/sheet_builder.py`)
10. 3D: Blender exterior model + landscape + lighting + cameras + photoreal rendered stills (or SketchUp/Rhino → Lumion/Twinmotion)

## Skill library (load only the module you need)
Each skill = **Use / Do / Check**. IDs are cross-referenced (e.g. "see A079"). Full index: `references/INDEX.md`.
| Need | Module | IDs |
|---|---|---|
| Brief, area programme, adjacency, FAR, concept, options | `references/arch/arch_01_brief_programming.md` | A001–A012 |
| Site analysis (climate, sun, wind, soil, access, bye-laws, SWOT) | `references/arch/arch_02_site_analysis.md` | A013–A024 |
| Literature + case studies (incl. reading their sections) | `references/arch/arch_03_literature_study.md` | A025–A032 |
| Block model, massing, zoning, grid, cores, stacking, levels | `references/arch/arch_04_massing_zoning.md` | A033–A044 |
| Plan drafting (walls, doors, stairs, ramps, lifts, toilets, site/roof/basement, dims, QA) | `references/arch/arch_05_plan_drafting.md` | A045–A062 |
| Sections + elevations (cut/beyond, stairs, lifts, atria, rake, plan–section check) | `references/arch/arch_06_sections_elevations.md` + `references/sections_guide.md` | A063–A080 |
| Typologies (housing … mall, multiplex, hospital, school, transit, industrial, F&B) | `references/arch/arch_07_typologies.md` | A081–A098 |
| NBC fire/egress, accessibility, parking, fixtures, acoustics | `references/arch/arch_08_codes_fire_access.md` | A099–A110 |
| Structure + services (systems, sizing, MEP, lifts, water/waste) | `references/arch/arch_09_structure_services.md` | A111–A121 |
| Climate, envelope, daylight, shading, green rating, landscape, urban | `references/arch/arch_10_climate_envelope_urban.md` | A122–A129 |
| Schedules, area statement, cost, diagrams, self-jury, QA | `references/arch/arch_11_documentation_qa.md` | A130–A136 |
| Sheet composition + sheet builder | `references/arch/arch_12_sheet_composition.md` | A137–A150 |
| Building construction + materials (masonry, foundations, RCC, waterproofing, roofs, joinery, finishes, cladding, steel, prefab, low-cost) | `references/arch/arch_13_construction_materials.md` | A151–A166 |
| Working drawings (GFC), toilet/kitchen details, lighting + RCP, interiors, wayfinding, specifications, joinery | `references/arch/arch_14_working_drawings_interiors.md` | A167–A174 |
| Professional practice (Architects Act, COA, fees, approvals/NOCs, tenders, estimation, scheduling, site, RERA, BIM, research/thesis, portfolio) | `references/arch/arch_15_practice_management.md` | A175–A186 |
| Heritage + conservation, disaster resilience, housing, GIS, simulation, hand drawing + models | `references/arch/arch_16_heritage_resilience_housing_tools.md` | A187–A196 |
| **Theory: form, space, order, proportion, light, tectonics, place, typology** | `references/theory/theory_01_design_principles.md` | T001–T022 |
| **Concept + design process (drivers, statement, concept→form matrix, parti, critique, glossary)** | `references/theory/theory_02_concept_process.md` | T023–T034 |
| World history + movements (Egypt → parametricism) | `references/theory/theory_03_world_history.md` | T035–T056 |
| Indian architecture (Indus → temples → Mughal → vernacular → modern, vastu) | `references/theory/theory_04_indian_architecture.md` | T057–T068 |
| Masters and their principles (Wright … Correa, Doshi, Baker, Kéré, Aravena) | `references/theory/theory_05_masters.md` | T069–T100 |
| Books library — 50 essential books summarised (key ideas → how to apply) | `references/theory/theory_06_books_library.md` | T101–T150 |
| **Concept playbooks (biophilic, metabolism, brutalism, critical regionalism, parametric, …)** | `references/theory/theory_07_concept_playbooks.md` | T151–T166 |
| Blender setup, MCP rules, 4.2→5.x API differences | `references/blender/blender_01_setup_mcp.md` | B001–B012 |
| Blender modelling from drawings | `references/blender/blender_02_modelling.md` | B013–B028 |
| Geometry Nodes (façades, trusses, scatter, stairs) | `references/blender/blender_03_geometry_nodes.md` | B029–B038 |
| Material library | `references/blender/blender_04_material_library.md` | B039–B050 |
| **Photoreal texturing: assets, maps, UV, paint, imperfections** | `references/blender/blender_05_photoreal_texturing.md` | B051–B066 |
| Landscape + entourage | `references/blender/blender_06_landscape_entourage.md` | B067–B076 |
| Lighting (site sun, sky, HDRI, interior, night) | `references/blender/blender_07_lighting.md` | B077–B086 |
| Cameras + composition | `references/blender/blender_08_cameras.md` | B087–B094 |
| Render, passes, compositing, output | `references/blender/blender_09_render_output.md` | B095–B104 |
| Drawings from 3D, diagrams, animation, export, QA | `references/blender/blender_10_drawings_animation_export.md` | B105–B120 |
| SketchUp, Rhino, Lumion, Twinmotion, Revit MCP, interop | `references/tools/tools_3d_render_pipelines.md` | X001–X020 |

## Agent team (`agents/`, installed to `~/.claude/agents/`)
| Agent | Job | Writes |
|---|---|---|
| `ma-design-theorist` | concept drivers, statement, concept→form matrix, theory/precedent grounding; explains any theory or book | concept.md |
| `ma-site-analyst` | site analysis A013–A024 (web research) | site_analysis.md |
| `ma-literature-researcher` | case studies A025–A032 | literature_study.md |
| `ma-programme-planner` | brief, programme, zoning, level table, block_model.json | programme.md, level_table.json |
| `ma-code-checker` | NBC/egress/access/parking/fixtures check (read-only) | PASS/FAIL table |
| `ma-section-builder` | sections from plans (sections_guide, section_from_plan.py) | section DXF/PNG/JSON |
| `ma-sheet-composer` | sheet register + sheet_builder.py | sheet DXF/PNG |
| `ma-blender-visualiser` | block model, 3D, photoreal renders, diagrams | new .blend + renders |
| `ma-3d-tools` | SketchUp / Rhino / Lumion / Twinmotion workflows | tool files |
| `ma-jury-reviewer` | strict self-jury of the whole set incl. concept clarity T030 (read-only) | scored issue list |
Workflow: run independent agents in parallel — Stage 0: site-analyst ‖ literature-researcher, then design-theorist (concept) ‖ programme-planner; after plans: code-checker ‖ section-builder ‖ blender-visualiser; at the end: sheet-composer → jury-reviewer. **Only the lead (you) writes into the user's live DWG/.blend**; agents write new files and return results; give each agent the project folder, file paths and the confirmed level table. In AIs without sub-agents, play the roles one after another using the same files.

## Planning method (fixes the recurring planning issues)
- Concept clarity rule: no zoning before the concept statement (T025) and the concept → form matrix (T026) exist; every principle must show as a plan, section and façade move, grounded in theory (T001–T022) and precedents (T069–T150). When the user asks about any theory, movement, architect or book, explain it simply: idea → example building → how to use it in the user's project.
- Never draft double-line plans before the programme (A002), zoning (A035), grid (A039), cores counted from egress (A041, A100–A101), stacking (A042) and the level table (A044) are confirmed.
- One level table is the only source of heights for plans, sections, elevations, 3D and sheets.
- Run plan QA (A061) + code check (A099–A110) on every revision before drawing; sections only after `section_from_plan.py` shows no unresolved warnings (A079).

## Inputs to collect (ask only what is missing and changes the plan)
- Brief / building type; which CAD file + which version of the form is "the right one"
- What each zone contains (colour-coded massing zones)
- Number of floors, floor-to-floor height (the user's default 4.35 m), basement parking + ramp side
- Main entrance side; special section (e.g. building levitates one floor, ground = landscape, entry via corner stair towers)
- Pods / small boxes (use, level of each, access e.g. external capsule lifts)
- Concepts (e.g. metabolism + biophilic + brutalism)
- Site analysis sheet (climate, wind, sun, soil, vegetation) and references (Blender screenshots, concept images) — from Stage 0
First describe what you read from the user's form (sizes, zones, towers, clusters) so the user can confirm. Use AskUserQuestion for options; if the user urges you on without answering, proceed with stated assumptions and list them as "assumed — confirm".

## Working rules (the user's standing preferences)
- ALWAYS draft directly in the user's open CAD file.
- NEVER overwrite a drawn plan: copy it and change the copy; earlier versions stay.
- Each new set = its own row/location in the drawing, own layer prefix (e.g. MALL-DL-*, -FP-, -CL-, -FS-, -HE-, -DP-), one UNDO group per set (one U removes it). Tell the user to Ctrl+S; never save over the user's DWG yourself.
- Concrete, visual explanations tied to the user's project; finish each stage with what was drawn, where, layers, assumptions, next question.
- Always check against NBC (the user says "always check according to NBC 2026"). If the NBCS 2026 / SP 7:2026 text cannot be read, use the NBC 2016 values and say so plainly.
- The user's own hand edits in the DWG are law: find them (see "Respecting the user's edits"), carry the same change to every other floor, never modify the user's entities.
- When a request conflicts with NBC (e.g. "reduce to 5 stairs"), quantify the conflict and ask with AskUserQuestion (2-3 options with numbers, recommended first) before drawing.
- When the user says credits are running low: work in few, large steps — patch generators, run all checks in one command, render only what proves the change.

## Drawing standards
- Grid aligned to the user's zone lines (~9 m bays), bubbles A.. / 1..; columns 1000x1000.
- Walls: external 300 RCC, partitions 150, fire-stair 230 (2 h); solid poché.
- Shops with glazed fronts + door gaps, door swings, dog-leg stairs (2 x 1500 flights, 150 risers, 300 goings), escalators ~12.5 m for 4.35 m rise with UP/DN, lifts, atria voids with rails, toilets (ladies/gents/accessible + fixtures), names + areas.
- Fire: protected stairs so travel distance <= 30 m (45 m sprinklered), NBC 2016 — add stairs and say so. Size them with the "Fire stairs (NBC)" rules below, not by a fixed count.
- Give a floor-stacking table with FFL of every level.
- Furniture: shelving, gondolas, cash counters, trial rooms, kiosks, benches, planters, sofas, food-court tables, cinema seats, play/bowling/arcade.
- Column layout: bay + overall dims, hatched numbered columns, RCC cores, beams dashed on grid, transfer girders/trusses where columns stop, schedule note.
- Services: sprinklers 3 m grid + pipes/mains, wet risers, FHC, FE, plumbing shafts, supply + soil lines per fixture, floor/grease traps, RWPs | AHU shafts, ring + branch ducts (double line), diffusers, returns, electrical risers, cable trays, DB per tenancy, light grid, exit signs. Legend + note that sizing is indicative.
- Dimensions: real DIMLINEAR objects, dim style in mm with ticks (metres drawing: DIMLFAC 1000, DIMTXT ~0.32, DIMTSZ ~0.18). Outside 3-4 tiers on all sides (tower/facade breaks, grid bays, overall, overall incl. towers); inside every room W x D, corridor widths, voids (Ø via text override %%c<>), escalators, typical column, typical core, special halls, FFL marks.

## Technical method (proven)
### Reading the DWG
- Find the file via device tools (device_list_dir, device_request_folder_access on its folder), stage it, convert with LibreDWG dwg2dxf (build from the GitHub release tarball if missing), read with ezdxf; render regions with ezdxf + matplotlib to identify the right version; extract polylines (form, zone lines, site boundary, setbacks) in real metres. Work in coordinates relative to the form's corner but write absolute coordinates back.
### Generating geometry
- Build each floor in Python with shapely: walls = union of buffered segments + external ring + columns, minus door/window cuts. Track rooms, columns, fixtures, voids for later sheets. Render a matplotlib preview of every sheet and fix issues BEFORE touching AutoCAD.
### Writing into AutoCAD
- Generate a .scr that defines AutoLISP helpers and uses entmake (LWPOLYLINE, LINE, CIRCLE, ARC, TEXT with 72/73 centre alignment) + (command "_.-HATCH" "_P" "_SOLID" "_S" ents... "" "") for poché and (command "_.DIMLINEAR" a b "_H"/"_V" loc) for dims. Wrap in _.UNDO _BEGIN/_END, set OSMODE 0 / CMDECHO 0 and restore. Create layers with -LAYER M name C colour.
- Keep every script line short (< ~300 chars): put polyline vertices one per line — long lines get truncated and leave unbalanced parentheses (prompt shows (((_> ). Check paren balance before sending.
- Copy the .scr to the user's folder with device_commit_files, then in AutoCAD: click the command line FIRST (typing while the drawing area has focus triggers PASTECLIP), Escape, type FILEDIA 0, SCRIPT, full path.
- Do NOT use computer_open_application / open_application for AutoCAD when it is already running — it launches an extra empty instance (confirmed again 2026-11-24; close the extra one with its own X). Prefer COM (GetActiveObject) for everything; it needs no window focus. Bring the drawing window forward via the taskbar (needs File Explorer click-tier grant) and close any extra Start-page-only instances.
- Avoid entmod layer changes on copied entities (they rendered invisible); regenerate on new layers instead. Use REGEN after.
- Verify: zoom in on screen, count entities per layer with ssget, fix stray items, release the computer lock at the end.

### Blender exterior model (via the Blender MCP execute code tool)
- Check get_addon_status (libraries may be off -> procedural materials). Store helper functions in a text datablock (mall_helpers.py) and exec it in each call.
- Metric, scale 1.0, model in CAD plan coordinates. True levels: road ±0.00, kerbs/lane, site +0.45, paving +0.47, planters, sunk pools, soffit, each FFL, roof, parapet, tower tops; add a viewport-only level staff with labels.
- Exterior only (no plumbing). Slabs with projecting fascias, glazing per floor, solid zones where the plan says (e.g. cinema), fins, planter troughs + green walls, towers with boolean-cut openings/slots and the feature stair, pods with round windows + capsule lifts kept outside tower footprints, roof (green roof, skylight domes, solar tilted at site latitude, AHUs).
- Landscape from the user's ground plan + site analysis: site boundary, setbacks, roads/footpaths with markings, gate, drop-off, plaza, steps + 1:12 ramp, paths, shaded under-croft paving, raised planters with red laterite, pools cut into the site, lawns, boundary wall, benches, bollards; native trees from the site analysis as linked-duplicate prototypes, windbreak on the hot-wind side, avoid trees clashing with pods.
- Procedural materials: board-formed concrete, smooth concrete, glass (transmission, dithered + raytraced refraction), dark glass, GRC white, steel, grass, dry ground, red soil, brick-pattern paving, asphalt, stone, water, foliage, bark, solar, emission lights. Keep concrete mid-grey (not white).
- Sky texture + sun at site latitude/time lighting the main facade; AgX, exposure ~ -0.5; EEVEE raytracing.
- Cameras: entrance hero (keep it outside context blocks and clear of avenue trees), aerial x2, under-croft eye level, plaza. Check with look (camera, rendered), then render stills to the user's folder, save the .blend next to the user's CAD file, stage the renders and show them.

## Review checklist before every new revision (learned on mall R5)
- Copy the previous revision to a NEW row (e.g. 190 m below) on new layers (MALL-R5-*); never edit the old row.
- Atria vs NBC (Part 4 Annex F; say so if SP 7:2026 text is not accessible): fully sprinklered, opening >= 6 m and >= 93 m2, max 3 floors open (beyond that: fire-rated glazing + drenchers or smoke curtains), smoke exhaust at top + low make-up air, atria only in public circulation (never inside a tenancy), escape routes not through the atrium.
- Multiplex: show the full exit chain on plan with arrows (audi door -> corridor -> lobby -> mall hall / customer tower; rear exits -> fire stair), label the projection room, put audis on 2 floors (double height) with transfer girders where columns stop.
- Walls: detect unjoined junctions automatically (closing of the wall poche by 0.3 m minus doors/glazing) and infill them; columns must stack floor to floor, no off-grid stubs.
- Windows: use a mix that fits the concept (e.g. portholes only on capsule pods, vertical slits on towers, deep-reveal ribbons on retail, curtain wall at entries, fins on blank cinema walls) and add a window schedule.
- AutoCAD scripts: keep every line under ~200 characters (vertices 8 per line, wrap at spaces outside strings); longer lines silently break the LISP reader (prompt shows ((((_>). Export a DXF (DXFOUT) after running to verify with ezdxf renders.
- device_commit_files can keep an old copy if you re-stage the same path: write each new version to a fresh staged filename.

## Planner pipeline (proven on the mall, R4-R8, local Windows)
- Generators in Node.js + clipper-lib, one planner module per revision (plannerN.cjs built by a make_plannerN.cjs that string-patches the previous one, so every change is traceable). Coordinates in a composition frame (grid-aligned metres); sheets placed at x = 1700 + floorIndex*260 m, each revision 700 m higher (y offset R3 0, R4 700 ... R8 3500).
- Output an entmake AutoLISP file (P / H / C / AR / TX / IN helpers, layer prefix MALL-Rn-*, one UNDO group) and load it through COM from PowerShell: GetActiveObject("AutoCAD.Application").ActiveDocument.SendCommand('(load "<PROJECT_DIR>/file.lsp") '), then poll GetAcadState().IsQuiescent. Count entities per layer prefix with a filtered SelectionSet before / after to prove older revisions were not touched.
- Preview every sheet as SVG -> PNG (headless Edge) and fix before drawing; capture AutoCAD regions with ZoomWindow + Document.Export BMP of a crossing selection.
- Replace only your own just-drawn revision (erase MALL-Rn-* you created this turn, reload); never erase the user's layers or older revisions.
- CAD library blocks from the user's "library autocad.dwg" (WC, urinal, basin) inserted with an IN helper; import them first if the block table lacks them.
- Bash heredocs mangle backslashes / backticks: write generator patches with the Write/Edit tools, not shell-escaped node -e.

## Respecting the user's edits
- Dump the entities of the edited sheet (handle, type, layer, geometry), diff against what your LISP wrote (keys rounded to 20 mm, ignore text alignment) -> list exactly what the user deleted / added (e.g. removed stair S1 + fire lift, closed the facade, enlarged shop F-17).
- Carry the change to all floors in the next revision, re-run coverage, add a replacement elsewhere only if a rule now fails (explain why), and confirm the user's handles still exist afterwards.

## Services (every mall / commercial building)
- Goods receiving at the BOH / truck yard: 4 dock doors (3.0 m roller shutters, levellers, 3.6 x 12.3 m truck bays, 4.5 m clear), staff/security entry, receiving hall; fire-tender drive (6 m) kept clear beyond the bays.
- Service core: goods lift 3000 kg + service lift 1600 kg doubling as fire lift, both opening into a fire-rated fire-fighting + service lobby with the core stair; lobby fire doors to the mall street and the anchor.
- Every upper floor: stock room + garbage holding room at the service lobby; GF refuse room (wet / dry / recyclable, compactor) with its own pick-up shutter separate from the docks (SWM Rules 2016).
- Other wing: second service lift reached by a marked B1 goods trolley route along a driveway aisle.
- Never leave a lone "service lift" with an auto-carved passage through a shop.

## Fire stairs (NBC) — size, place, verify
- Exit width per wing per floor: occupant load (shops/streets 6 m2/p upper floors, 3 m2/p street floor, dining / FEC / foyers 1.5 m2/p on 60% net, fixed seats = seats; a two-level hall's seats split between its exit levels) -> ROUNDUP(load / 50 mercantile or 40 assembly) x 0.5 m. Wings not connected above GF are checked separately; only stairs reaching that floor count.
- Travel: 30 m, +50% when fully sprinklered = 45 m walking (use <= 34 m radial to the stair box as the planning check). At least 2 protected stairs per wing; fire lifts 1 per 1,200 m2 per wing, each beside a stair.
- Optimiser: candidate boxes (flight widths 3.0-4.5 m; box = (2W+0.66) x (2W+5.56)) on the GF facade for direct discharge, full wing height, clear of streets / voids / halls / toilets / non-fire lifts / service core / the user's edited areas, no column inside the stair (a column may sit only in the 230 mm wall), min 20 m between stairs (no two stairs at one place), penalise anchors, prefer stairs touching a mall street (short access corridors). Greedy + swap search: coverage first, then width shortfall, anchors, access, area.
- Stairs never inside shops or an anchor's sales floor; if the only spot is at an anchor, put it at the head of a mall street with a public forecourt.
- Normal (non-fire) stairs are open feature stairs in the streets — aesthetic, not counted as exits.

## Plan quality checks (run all, every revision, before drawing)
- Every shop has its own street door: trim slivers < 1 m off units before the 3 m frontage rule; fire-exit passages never count as shopfront; units without real frontage become stores; leftover pockets join the neighbouring shop as its stock room; no door from a store onto an exit passage.
- Toilet blocks sit ON the street line, stacked GF/1F, never between a shop and the street; escalator voids sit in an atrium widening of the street, never behind shops.
- Structure: no column inside any stair / lift / toilet, no grid line (beam) through a lift shaft; nudge cores into one structural bay.
- NO columns in open voids (atria, double-height entries, escalator wells, cinema halls): those are open to sky/skylight; carry the edge on perimeter columns, cantilevers or transfer girders instead. Columns only where a floor slab exists, stacked floor to floor. Only re-arrange the user's columns if a check actually fails.
- Before a jury: run a self-jury of the whole set (circulation, NBC egress, structure, services, sections vs plans, labels, title blocks) and fix every point before handing over.
- Plus: door-swing clashes, doors through walls / cores / columns, lifts opening onto circulation, stairs with floor + GF exit doors, 30 m coverage map, no solid-filled accidental blobs.

## Sections (double line, 1:100)
- FIRST follow `references/sections_guide.md` (protocol + `scripts/section_from_plan.py` schedule and warnings); the rules below are the user's proven drafting standards for the detailed drawing.
- NEVER draw a standard object from scratch when a real CAD block exists: search the web (dwgmodels.com, cadforum.cz, free CAD-block sites; skip paid ones), download the DWG into its OWN new folder, convert a copy to DXF, inspect it, take only the needed part (e.g. KONE lift car + machine from elevators_kone_section_cabin.dwg), scale mm -> drawing units, insert as a named block (KONE_LIFT_CAR), and tell the user the source link. Lifts, escalators, cars, people, trees, toilets fixtures, stair/rail details, doors all follow this rule.
- Match the section REFERENCE image the user gives (levels at right with T.O.F.L. tags, escalator + handrail callouts, skylight dome, curtain wall, grid bubbles, hatch, people / plants / cars, CROSS SECTION title); several references = take the richest detail from each.
- Pick up EVERY segment of a section line (the user's line can be two LINE pieces); read the section tag direction from the plan.
- Confirm level order + heights before drawing (plan-sheet order, FFLs, plinth, parapet, basement heights); keep the confirmed set in memory.
- False ceiling = FFL + 3.0 m (toilets 2.7 m; NBC min 2.75 m habitable, leave services space under beams).
- Never assume what a core room is: ask the user what each annotated box is (baby feeding, AHU, fire duct, electrical duct, accessible WC ...). Cores in a mall may have NO lifts; real lifts can be panoramic capsule lifts in the atrium.
- Tooling that worked: Python/ezdxf generator -> sections.dxf -> accoreconsole SAVEAS DWG -> `-INSERT "*sections.dwg" 0,0 1 0` into a COPY of the user's DWG (ezdxf needs the HIDDEN linetype added; purge EZ* dimstyles after). Split holed poché regions into hole-free pieces so hatch never fills solid black. Preview renders first, fix label overlaps, then write to CAD. Each correction round = new copy file (R2, R3), earlier files stay.
- Every cut fill (slab, wall, beam, band, parapet) = solid poché + outline; glazing as two lines.
- Stairs drawn as stairs: cut flight with every riser / tread (about 150 / 300) and a sloped waist slab, mid landing, return flight beyond, 900 handrails, slab opening at the well, stair runs to the roof with a 3 m mumty; label flight width, riser / tread, "pressurised". Perpendicular cuts show waist slabs + tread lines.
- Lift shafts: walls, 1.6 m pit, 4.2 m overrun above roof, car. No beams in core openings, no room labels on stairs.
- Place section lines so they cut the fire stairs (add a dedicated stair section if needed).

## NBC edition and source (learned 2026-11-23)
- "NBC 2026" = NBCS 2026 = SP 7:2026 Part F (fire). Keep a licensed copy of the code PDF in your reference folder (buy from BIS or use an official source; check licensing). Look for the PDF in the user's folders FIRST, read it with pypdf, quote clause numbers; only fall back to NBC 2016 if it truly cannot be read, and say so. Mall rules (cl 6.4.2.2, Table 2): occupant factors upper floor 4.3, street 2.1, food court 1.8 gross, fixed seats x1.2; stairs 10 mm/person; assembly doors 2.0 m. Building height counts to the last occupiable floor (< 18 m = no refuge floor).
- Typical first-pass failures to expect: stair width short on upper floors (5 stairs = 9.8 m vs 14.9-22 m needed) -> add 2.0-2.4 m dog-leg fire stairs (about 3 more + 2 for the multiplex); worst travel 45.5 m vs 45 m; multiplex halls need their own stairs that discharge straight outside (2.0 m flights). Fix by adding stairs in a NEW revision row, never by editing the user's plan.
- Building footprint must sit inside the setback line (check every corner); a cinema box of 4.35 m floor-to-floor needs a double-height raise for rake.

## Multiplex / assembly exit sheets
- PVR / IMAX halls are the most common jury failure: each hall >= 2 exits remote from each other (>= 1/3 diagonal apart), at least one at the screen end, exit doors 2.0 m opening outward with light/sound locks, gangways 1.2 m, no more than 14 seats per row between gangways (7 with one aisle), cross-aisles; exits must not discharge back through the box office / foyer queue; IMAX (large hall, steep rake, ~22 m screen) needs its own pair of protected stairs and its projection booth at the top rear. Draw the full chain door -> exit passage -> protected stair -> outside with widths and distances.
- Route every screen-end exit and upper-level light lock to the nearest protected-stair floor door with the grid router (only through foyers, lobbies, exit zones, streets), arrow + "TO S1 · 6 m"; anything > 45 m is a design problem: open a 2 m exit corridor, add a vomitory, or move the stair door — never just draw a long arrow. At least 2 exits per hall.

## Area workbook (the user's NBCS 2026 xlsx)
- Back up first; add a new "2Rn Drawn Areas" sheet per revision (keep older sheets), repoint site-control / parking formulas to it, add service-provision and per-wing exit-width tables, recalc in Excel read-only to verify every Check cell, keep the egress and compliance sheets consistent with the drawn plan.

## Blender when it is not open
- Run blender.exe -b "<the user's .blend>" --python script.py: add a new collection (e.g. fire-stair towers + mumties, lift overruns, service yard with dock shutters, truck bays, a truck, yard camera) parented to MALL_ROOT in plan coordinates, save_as_mainfile(copy=True) to a NEW file (Mall_3D_Rn.blend), render the proving views to Renders\.

## Revit (pyRevit route; the Revit MCP only lists instances)
- Register <PROJECT_DIR>\pyrevit as a pyRevit custom extension folder (pyRevit > Settings > Custom Extension Directories, navigate by clicking) and drive Revit with a pushbutton script that reads model.json. Use the Metric Multi-discipline template.
- Failure preprocessor: delete warnings; resolve errors at most ~12 passes, then ProceedWithRollBack. Never return Continue after resolving errors (Revit freezes). Use Element.Name.GetValue() for type names in IronPython.
- Save the .rvt after each stage; write a progress log file; never delete while iterating a collector (wrap in list()).
- Units to metres; clear the template scope box (VIEWER_VOLUME_OF_INTEREST_CROP) before setting plan crops; resize reference planes to the building; stairs as stepped DirectShapes if StairsRun fails; one section per A1 sheet at 1:200 (staircase / washrooms / centre); export sheets with ExportImage to check them.

## Blender interior + walkthrough
- Build walls from the plan poche (shapely + trimesh extrusions, one OBJ object per material), slabs with voids, ceilings + light grid, stairs, escalators, audis with rake, seats and screen, pods with portholes, then planar UVs in metres.
- Ask the user to tick Poly Haven in the MCP sidebar; import full PBR sets (diffuse, roughness, normal, displacement as bump) with 8K only on hero surfaces (facade concrete, main floors) and 2-4K elsewhere; set Mapping scale = 1 / real-world size.
- Walkthrough: waypoint list with eye height 1.65 m, Catmull-Rom path, look-target empty + Track To, holds at atria, escalator rides between floors, about 160 s at 24 fps; check frames with look(mode=frames).

## Reference data
- `references/sections_guide.md`, `references/intake_and_research.md`, the A/B/X skill modules above and `references/INDEX.md`.
- `references/dimensions_standards.md`: human scale, furniture / fixture sizes, column / slab / beam / foundation sizing, levels, NBCS 2026 egress numbers, services sizing, working-drawing conventions. Use it for every plan, section and schedule; put a schedules sheet (columns, slabs/beams, shafts/services, egress results, human-scale + furniture symbols with dimensions) in every final set.

## Scripts (templates in `scripts/`, proven on the mall R9, 2026-11-24) — edit the constants at the top (paths, row offsets, floor list)
| Script | What it does |
|---|---|
| `diff_revision.py` | parse an entmake LISP output and diff it against the live DXF (keys rounded 20 mm) -> what the user added / deleted / moved |
| `render_diff.py`, `zoom.py`, `render_region.py` | fast matplotlib previews: whole sheet with the user's edits in red, same local window on several floors side by side, any DXF region (sections). Never use ezdxf's drawing frontend for big files (minutes, faint). |
| `build_r9.py` | revision builder in ezdxf: copy the previous row (incl. the user's hand edits) to a new row/layers, carry the user's core edits to all floors, ducts at every stair, new stair, cinema exits, AHU / projection rooms, column stacking, `cut_walls()` (real wall openings by shapely difference on hatches + lines), multiplex sheets regenerated from the plans. Writes a DXF containing only the new layers. |
| `geom.py` | per-floor vectors + 250 mm rasters (walls, inside, walkable, voids; door swings open thin walls) |
| `egress.py` | egress simulation: Dijkstra travel distance to stairs (GF: to outside + open-air courts), NBCS 2026 occupant loads, SFPE flows, hall checks, unreachable-room list, heat maps |
| `sections.py` | detailed double-line sections from the plan rasters + downloaded blocks; S-5 schedules sheet |
| `section_from_plan.py` | NEW: any cut line (jogs, any angle) through every floor -> what is cut / beyond / grid crossings, door+window openings, stair riser fit, slab openings, warnings; PNG preview + schematic section DXF (A079) |
| `sheet_builder.py` | NEW: sheet fit check at true scale, grid layout in reading order, border + title block, auto-pagination, DXF + PNG (A148) |
| `blender/mp_helpers.py` | NEW: version-safe Blender 4.2-5.x helpers: units, engines, AgX, PBR loader (colour spaces, real scale, variation), procedural concrete, glass, prisms, bevel, booleans, scatter, site sun + sky, two-point cameras, section cutter, GN inputs |
| `validate_skill.py` | NEW: checks the whole skill (frontmatter, files, IDs, cross-refs, Python syntax, agents) and rebuilds `references/INDEX.md`; `--run-tests` runs the self-tests in `tests/` |

Pipeline: WBLOCK the live drawing -> accoreconsole DXF -> scripts -> DXF -> accoreconsole `_.SAVEAS 2018` -> COM SendCommand `(command "_.-INSERT" "*file.dwg" "0,0" "1" "0")` inside one UNDO group; to replace your own revision, erase `(ssget "_X" '((8 . "MALL-R9-*")))` first; verify counts per layer prefix (old rows unchanged). Hatches: `set_solid_fill()`, never `set_pattern_fill('SOLID')`.

## Clean-drawing rules (learned from the user's R9 rejection, 2026-11-24)
- NEVER stack new geometry on old: one merged wall poche per floor (union all wall hatches, hatch once, drop outlines that fall inside it) and an exact-duplicate pass every revision (`build_r10.py` steps 4-5).
- Cores are one unit: erase the exact footprints of stair + lifts + ducts (+ old positions), clip walls that cross them, redraw stair ring + flights, lift shafts, FD/ED, pressurisation shaft as ONE union poche; fire lift doors open onto the stair landing; keep the user's existing door positions (look for door arcs on DOOR-FIRE, DOOR, WALL-LN and the user's layer-0 lines). Never use generous clearing boxes - they cut the facade.
- No negative space: every enclosed pocket gets a named use + a door (pockets without street frontage become BOH / plant / store, never "shops"); re-run the egress simulation and fix every unreachable room.
- Sections follow the user's teacher's standard (New block malll.dwg): light double lines, stepped slab edges, beam drops at columns, shopfront glass beyond with "//" marks and door rectangles, glass balustrade bands at atrium edges, cars in basement bays, columns into foundations with break marks, dotted ground line, very little text; ELV level tags both sides. Never add a dome / truss / skylight that is not in the user's plan.

## Presentation hygiene (learned on R10 -> R11, 2026-11-24)
- Use HIS CAD library first: <your CAD library .dwg> (2,140 blocks, mostly INCHES -> scale 25.4): people 02FMAN01/05, 02FFMA03/06; front cars 02FCAR05/09; side car 02ECAR02; tree HTREE1; plant PLANT2P; plan dining set 12PDIN01 (72 in.), SOFA-2, PLANT1, tables / chairs, WC-P0x fixtures. Import with ezdxf Importer. Never draw crude cars / people / circles-as-chairs; only download blocks the library does not have (escalator, lift car).
- Main plans carry no exit-route arrows, route labels, "light lock" notes, magenta hatched projection boxes or coloured helper bars; routes and distances go on the multiplex exit sheets as a table. Section cut lines = 4 m heavy end stubs + tag, never a line across the plan.
- Gap check every revision: closing of the merged poche (0.8 m) minus poche -> any strip < 1.5 m wide and > 2.5 m long that is not a duct / plumbing chase is an error: merge it into one wall, or widen it to >= 2.0 m if it is circulation (e.g. Audi entry corridor). Never leave 0.3-1.3 m slivers between two walls.
- Layer colours: walls 7, columns 8, glazing 4, doors 1, lifts 5, furniture 8, grid 252. On re-insert AutoCAD keeps existing layer colours - set them by COM after inserting.
- When a sheet window copies plan parts, CLIP the merged poche and long wall lines to the window (fully-inside copying loses the facade).

## Section realism checks (learned R11, 2026-11-24)
- Basement slab top = B1 FFL (cars / people stand on it); GF slab is continuous over the whole basement (voids start above GF); open-to-sky courts over the basement get a podium slab + paving + planters.
- Escalators: use a real side-view block at TRUE angle with UNIFORM scale (rise / block rise); never stretch to fill the void. Source used: dwgshare "689 Mechanical Escalator Elevation" (download it yourself from dwgshare - not redistributed here; unit ESC NO.1, lower work point (20789, 5680), rise 4470, WP-WP run 6384). Criss-cross: alternate direction per floor, landing slabs inside the plan void at each end; draw an escalator f->f+1 only if floor f+1 has the matching opening (otherwise it would rise into a room).
- Cinema rake rises exactly to the upper entry level (riser = storey rise / rows) with a rear cross-aisle slab; hall walls full height with a roof slab; no atrium balustrade inside a hall's double-height void.
- Never "fill" gaps beside ducts/cores with solid poche - check every sliver fill visually; phantom solid blocks are an instant jury fail.
- Every hall level that seats people needs >= 2 exits on THAT level (IMAX upper level too).
- Extracting one unit from a multi-unit block: keep only geometry lying WHOLLY inside that unit's outline (shapely region of band + both landing boxes) and preview it at full size before use; clamp any "inside the truss" filter lines to the incline (unclamped lines deleted the upper landing + newel). Check both newels, closed truss, handrail continuity.
- GF slab = basement extent (retaining wall to retaining wall) minus open-sky courts; never derive it from the GF "inside" raster (open facades/ramps break the flood fill).
- Section sheet frames must be narrower than the sheet spacing (frames overlapped at 217.6 m on a ~212 m spacing; use 200 m).

## Simulate before the jury (the user asks for "all parameters on point")
- Run `egress.py` after every revision and iterate until: every floor max travel <= 45 m (sprinklered), every hall <= 45 m with >= 2 stairs reached, no occupied room unreachable. Typical real errors it finds: door symbol drawn on an unbroken 2 h wall (cut the opening), exit passage dead-ending on a stair wall with the stair door elsewhere, glazed entrance mouths with no doors, rooms with no door, a hall with a single screen-end door, tenancies next to a stair with no door to it.
- Say plainly it is a design check (grid shortest path + hydraulic flow), not a statutory certificate (CFO / fire consultant with Pathfinder / FDS). Blender is not a compliance simulator.
- Put the results table + heat maps on the schedules sheet and in a `R9_checks` folder next to the DWG.

## Finish
Short summary per stage: what was made, where (rows/layers/files), assumptions to confirm, one next question.

<!-- ===== FILE: references/intake_and_research.md ===== -->

# Stage 0 — project intake (ask EVERY new project)

## The two mandatory questions
Ask both at the start of every NEW project (not on revisions of the same project), before any drawing. In Claude Code use AskUserQuestion; in any other AI ask them as plain numbered questions and wait.

**Q1 — Block model.** "Do you have a block / massing model for this project?"
- Yes — CAD file (DWG/DXF): ask for the path; read it (SKILL.md "Reading the DWG").
- Yes — 3D file (Blender / SketchUp / Rhino / Revit): ask for the path; import (B009, X002).
- Yes — photos/sketch of a physical model: ask for the images; trace footprint + heights, confirm numbers.
- No — make it for me → run **A033** (block model from the programme) + **B011** (build it in Blender), show it, get a yes.

**Q2 — Site analysis and literature study.** "Do you have a site analysis and a literature / case study?"
- Both: ask for the files/sheets; extract the findings table (A024) and inferences (A031).
- Only site analysis → do the literature study yourself (A025–A031).
- Only literature study → do the site analysis yourself (A013–A024).
- Neither — do both for me → run both, site analysis first.

If the user says "skip" or urges you on: proceed with your own versions, label every item "assumed — confirm", and list them once in the stage summary.

## Doing it yourself — outputs and order
1. **Brief + programme** (A001–A004) — always.
2. **Site analysis** (A013–A024): web search for climate (IMD / EPW / weatherspark), sun path for the coordinates (`mp.solar_position` gives exact angles), wind rose, bye-laws of the city (DCR/UDCPR/master plan), soil/seismic zone, context maps. Output `site_analysis.md` + one sheet PNG (sheet builder A148) + the "finding → design response" table.
3. **Literature study** (A025–A031): 3–5 cases via web search (ArchDaily, Dezeen, ArchEyes, archnet, books), each with plans AND sections, analysed with the A027 framework, comparative matrix (A030), 8–15 inferences (A031). Output `literature_study.md` + comparison sheet. Cite every source; redraw, never copy drawings.
4. **Block model** (A033 + B011) from programme + site envelope + inferences: `block_model.json` + Blender massing + top/axo renders.
5. Confirm with the user, then continue to zoning (A035) and the normal deliverables.

## Recording answers
Write `project_intake.md` next to the project files: date, the two answers, file paths given, what you produced, assumptions. On a later session of the same project, read it instead of asking again.


<!-- ===== FILE: references/sections_guide.md ===== -->

# Sections guide — deriving sections FROM the plans (master-architect)

Read this before drawing ANY section. Skills A063–A080 are the parts; this is the order. Tool: `scripts/section_from_plan.py` (self-tested by `tests/test_section_from_plan.py`).

## 0. Why the earlier sections went wrong (diagnosis)
| Symptom seen in earlier revisions | Root cause | Rule now |
|---|---|---|
| Elements in the section that are not in the plans (domes, trusses, skylights) | Section drawn from imagination / reference image | Every line must trace to a plan element (§2 step 3 schedule) |
| Levels differ between plans, sections, elevations, 3D | No single level table | One level table (A044) is the only source (§2 step 1) |
| Half the cut missing | Section line made of several CAD pieces, only one read | Read EVERY segment of the cut line (jogs included) |
| Mirror-image sections | Look direction ignored | Look side recorded with the cut; "beyond" taken only on that side |
| Slab drawn across atria / stair wells, or missing under stairs | Voids taken from the wrong floor | Slab of floor N = its outline − its voids − lift shafts − the stair rising from floor N−1 (§2 step 6) |
| Columns appear/disappear between floors | No stacking check | Script warns; transfer girder or move the column |
| Stretched escalators, wrong riser counts | Fitted to the gap | Riser count = floor-to-floor ÷ ~150 mm, escalator block at true angle (A068, SKILL.md) |
| Section misses the stairs | Line placed only through the atrium | Every set has a section through the main stair + lift core (A063) |
| Phantom solid blobs, slivers | Hatch filling gaps beside cores | Poché only for elements in the schedule |

## 1. What real project sections do (research summary)
Studied: published drawing sets (ArchDaily/ArchEyes mall and public projects), Columbia CDP "Orthographic Drawing: Plans & Sections", Illustrarch section guides, Aalto "Projection and Section", Designing Buildings wiki, AutoCAD Architecture section-line docs, coordination checklists (United-BIM).
- The section is a vertical cut projected from the plans; it is drawn aligned with the plan it is cut from (same scale, grids aligned).
- The cut line is chosen to pass through stairs, double heights, level changes and major spans — the most telling parts. Mark every stair/level change on the plan first, then route the line to catch 2–3 at once (one jog allowed, in a void or wall).
- On the plan: heavy cut line with arrows showing the look direction and a tag pointing to the sheet; the plan itself is a horizontal cut ~1.2 m above floor.
- Line hierarchy: ground line and cut profiles heaviest + poché; elements beyond progressively lighter; hidden dashed only where it explains structure.
- Annotate what the plan cannot show: floor-to-floor heights, FFL/T.O.F.L. tags, sill/head heights, parapet, headroom; grid bubbles matching the plan.
- Coordination checks pros use: finish floor levels (incl. stair landings) = structural levels; stair headroom ≥ 2.0–2.2 m measured from the nosing line in the section; stair openings cut in the slab above with headroom clearance; one agreed datum.

## 2. Protocol (do in this order, every section)
1. **Confirm inputs** (ask if missing): plan revision/row to use; the level table (A044: name, FFL, height, slab, ceiling, parapet, basement, plinth, ground); which lines to cut (A063) and their look direction; what each unlabelled core box is.
2. **Write the config** `section_<tag>.json` for `section_from_plan.py`: DXF of the plans (WBLOCK/DXFOUT of the live drawing), layer patterns for wall/column/door/window/stair/lift/void/grid, each floor's origin (sheet offset) and window, the cut points (ALL segments, floor-local), look side, depth of view.
3. **Run the schedule**: `python scripts/section_from_plan.py section_A.json --json A.json --preview A.png --dxf A_schematic.dxf`. It returns per floor what is CUT (walls, columns, openings = door/window/plain, stairs, lifts, voids), what is BEYOND, grid crossings with labels, stair riser fit, and WARNINGS (misses stairs, cut along a wall, column not stacked, column centre cut, level table errors, unreadable entities). Fix the plan or move the line for every warning before drafting.
4. **Datum + levels**: level lines across, tags both sides (▽ +4.800 T.O.F.L.), floor-to-floor dim chain one side, overall height the other.
5. **Ground + foundation** (A073): NGL dotted, FGL solid, soil hatch, plinth, footing/raft with break marks, outside levels.
6. **Slabs** (A066): use `slabs()` from the script — floor slab spans its outline minus its own voids, minus lift shafts (not at the pit level), minus the opening for the stair coming up from the floor below; roof slab over the top floor minus stair/lift (mumty, overrun). Beam drops at every grid line crossed.
7. **Cut walls + columns** (A067): poché floor to slab soffit; openings from the schedule — door: opening to 2.1 m (main 2.4) + lintel above; window: wall to sill, glass lines, lintel from head.
8. **Vertical circulation**: stairs (A068 — every riser/tread, waist slab, mid landing, flight beyond light, handrails, to roof with 3 m mumty, headroom check), lifts (A069 — pit, overrun, landing doors), ramps (A070), escalators (true angle, uniform scale, between real landings), auditorium rake (A080).
9. **Beyond** (A065): from the BEYOND list — walls, openings as elevation, stair flights, railings, columns (light lines), furniture/people only for scale.
10. **Roof and top** (A072): parapet, mumty, overruns, tanks, solar, skylights — only those in the roof plan.
11. **Annotate** (A074): title + scale, grid bubbles at the stations the script gave, room names, 3–5 callouts.
12. **QA** (A079): compare the drawn section with `A.json` — every scheduled element present at its station (±50 mm), nothing extra; stair riser count = schedule; voids align floor to floor; columns stack or have transfer girders; headroom ≥ 2.2 m under beams/stairs. Show the user the PNG preview + the PASS/FAIL table BEFORE writing to CAD.

## 3. Sections on the sheet
- Same scale as the plans; place sections so grid lines align with the plan above or beside (A141); section tags on the plans carry the sheet number (A146).
- Several sections on one sheet: align their level lines horizontally.
- Use the sheet builder (A148) to check fit and composition.

## 4. Writing to CAD (unchanged proven pipeline)
Python/ezdxf generator → `sections.dxf` → accoreconsole SAVEAS DWG → `-INSERT "*sections.dwg"` into a COPY of the user's DWG inside one UNDO group; each correction round = new file/row; never edit earlier rows. Use real CAD blocks for lifts, escalators, people, cars, trees (SKILL.md block rule).

## Sources (research for this guide)
- Columbia CDP — Orthographic Drawing: Plans & Sections: https://cdp.arch.columbia.edu/smorgasbord/modules/13-arch-drawing/13-1_orthographic-drawing
- Illustrarch — How to draw an architectural section: https://illustrarch.com/articles/77908-draw-architectural-section.html ; Understanding section drawings: https://illustrarch.com/articles/architectural-tips/65519-understanding-section-drawings-in-architecture.html
- Aalto Digital Design — Projection and Section: https://digitaldesign.aalto.fi/?p=3373
- Designing Buildings — Section drawing: https://designingbuildings.co.uk/wiki/Section_drawing
- Autodesk — About drawing and editing section lines: https://help.autodesk.com/cloudhelp/2026/CHT/AutoCAD-Architecture/files/GUID-E16A5EB3-2A9E-48D4-BE6D-B29FD06FA44B.htm
- United-BIM — Design coordination checklist (architectural): https://united-bim.com/wp-content/uploads/2019/11/DESIGN-COORDINATION-CHECKLIST_ARCHITECTURAL-600-PHASE.pdf
- Graphisoft — stair headroom in section: https://support.graphisoft.com/hc/en-us/articles/29113857349649
- ArchEyes retail sections index: https://archeyes.com/sections/retail/


<!-- ===== FILE: references/dimensions_standards.md ===== -->

# Dimensions & standards reference (master-architect)

Working values for Indian practice (NBC 2016 / NBCS 2026 = SP 7:2026, IS 456, IS 875, IS 1172, IS 2065, Neufert, ECBC).
All in mm unless noted. "Use" = default the generators draw; check the project brief and the code text before final.

## 1. Human scale (Indian adult, Neufert / IS 1172 ergonomics)
| Item | Value |
|---|---|
| Standing height (avg / 95th pct male) | 1650 / 1800 — draw section figures at 1700-1750 |
| Eye height standing / seated | 1550 / 1150 (cinema sight-line eye = seat top + 1150) |
| Shoulder width | 450-520; person in plan 600 x 450 |
| Walking width per person / two passing | 550-600 / 1200 |
| Wheelchair | 700 W x 1200 L; turning circle 1500; reach 400-1200 high |
| Wheelchair space in hall | 900 x 1400 each, 1 per 100 seats (min 2) |
| Counter height: standing / seated / accessible | 1050 / 750 / 800 (knee clear 700) |
| Handrail | 850-950 stair, 1000-1100 guard at voids (1100 at atria / > 6 m drop) |
| Door clear width: shop / fire exit / accessible | 1000-1200 / 1000 min (2000 assembly) / 900 min |
| Headroom | 2200 min under beams / stairs; habitable clear 2750 (NBC), mall 3000+ |

## 2. Furniture & fixture sizes (plan)
| Item | Size |
|---|---|
| Cinema seat (standard / recliner) | 500-550 W x 1050 row pitch / 900 W x 1900-2000 pitch |
| Seats per row | max 14 between two gangways, 7 with one gangway (NBC); gangway 1200 min |
| Stadium rake | 450-686 riser per row, row pitch 1050; first row >= 1.5 x screen height from screen |
| Food-court table 4-seat / 2-seat | 900 x 900 / 700 x 700, 2.0-2.2 m2 per seat incl. circulation |
| Restaurant | 1.2-1.5 m2 per cover; kitchen 30-40 % of dining |
| Shop gondola / wall shelf | 900-1200 W x 1200-2400 L x 1500 H / 450-600 D |
| Cash counter | 1500-2400 x 600-750, queue 1200 |
| Trial room | 1000 x 1200 min, accessible 1500 x 1500 |
| Kiosk | 2400 x 2400 to 3000 x 3000 |
| Bench / seating pod | 1800 x 450, 450 high |
| WC cubicle / accessible WC | 900 x 1500 (door out 1000 x 1500) / 1500 x 1750 min (2000 x 2200 preferred) |
| Urinal / basin spacing | 600-750 c/c / 750 c/c, 450 off wall |
| Lift car 13 p / 16 p / goods 3000 kg | 1600 x 1400 / 2000 x 1400 / 2400 x 2700; shaft = car + 600 x 800 |
| Escalator | 1000 step, 1600 overall width, 30 deg, 2.4 m flat landing each end; run = rise / tan30 + 4800 |
| Parking bay / aisle | 2500 x 5000 / 6000 two-way (90 deg), ramp 1:8 max with 1:16 transitions, 1:12 for 2W |
| Truck bay | 3600 x 12300, 4500 clear, dock height 1200 |

## 3. Structure (preliminary sizes, RCC unless noted; confirm with structural engineer)
| Element | Size rule / default |
|---|---|
| Column | 900 x 900 (G+4, 9 x 16.5 m grid); 1000 x 1000 under transfer; min 300 x 300; steel V-col 600 dia |
| Column grid | 8.1-9.0 m retail (2 x 2 shop modules / 3 car bays); 16.5 m long span with PT beams |
| Slab | one-way: span/28 (~150-200); flat slab span/30; mall default 200 + 50 finish |
| Beam | depth = span/12 (9 m -> 750, use 600 with PT), width 300-450; transfer girder span/8 |
| Long-span hall (cinema / IMAX) | steel truss 1/12-1/15 span deep (24 m -> 2.0 m) or PT girders |
| Foundation | raft 600-900 under basement with high water table; isolated footing 2.5 x 2.5 x 0.6 otherwise |
| Retaining wall | 300 (one basement) + waterproofing membrane + protection board |
| Expansion joint | every 45 m in RCC frame (IS 456), 25-50 mm double columns |
| Stacking rule | every column stacks B1 -> roof; none inside stair / lift / toilet / void; columns stop only on transfer girders |

## 4. Floors & levels (this project defaults)
GL +-0.00 (RL 325.04); plinth +0.50; floor-to-floor 4.80 (5.40 GF); basement 4.95 to GF; slab 200 + finish 50;
false ceiling FFL + 3.00 (toilets 2.70); services void 1.2 m above ceiling; parapet 1.2 m; mumty 3.0 m above roof;
lift pit 1.6 m, overrun 4.2 m.

## 5. Fire & egress (NBCS 2026 SP 7:2026 Part F; NBC 2016 values where 2026 unread)
| Item | Value |
|---|---|
| Occupant load (mall Table 2) | upper floors 4.3 m2/p, street floor 2.1, food court 1.8 gross, fixed seats x 1.2 |
| Stair width | 10 mm per person; min flight 2000 assembly / 1500 mercantile; R 150 / T 300, <= 15 risers per flight |
| Exit door | 2000 assembly, opens outward, panic bar; 1000 min others |
| Travel distance | 30 m (45 m fully sprinklered); dead end <= 6 m |
| Protected stair | 2 h walls (230 brick / 200 RCC), pressurised, fire door 2 h, direct discharge to outside |
| Fire lift | 1 per 1200 m2, 1600 kg, beside a stair, fire-fighting lobby |
| Fire duct / electrical duct | separate 2 h shafts beside every protected stair, sealed at each slab, ~1500 x 1200 each |
| Atrium | >= 6 m wide and 93 m2; > 3 floors open -> smoke curtains / drenchers; smoke exhaust at top |
| Cinema | >= 2 remote exits per hall (one at screen end), light locks 1.5 m, aisles 1200, exits never through other occupancy |

## 6. Building services (sizing for drawings)
| System | Drawing rule |
|---|---|
| Sprinklers | 3.0 m grid (ordinary hazard 12 m2 per head), 75 mm from ceiling |
| Wet riser / FHC | 150 dia riser in fire duct, landing valve each floor, hose reel 30 m coverage |
| Fire tanks | underground 200-400 kL + terrace 20 kL; fire pump room in B1 |
| HVAC | 1 TR per 25-30 m2 retail, 18 m2 cinema; AHU room ~ 3 % of served area (min 6 x 4 m) beside a duct; ducts double line with diffusers 3-4 m c/c |
| Electrical | LT panel room B1, DB per tenancy, electrical riser beside stair, cable trays 300-600 |
| Plumbing | 1 WC per 50-100 shoppers by gender split (NBC Part 9), soil stack 100, RWP 1 per 40-50 m2 roof, floor traps |
| Refuse | wet / dry / recyclable rooms, compactor, separate pick-up from the docks (SWM Rules 2016) |
| Lifts / escalators | 1 passenger lift per 1500-2000 m2; escalator pair per atrium |

## 7. Working-drawing conventions
- Scales: plans 1:200 (A0), enlarged plans / multiplex 1:100, sections 1:100, wall sections + stair details 1:20-1:50, joinery 1:5-1:10.
- Line weights: cut 0.5-0.7 + solid poche; beyond 0.25; hidden / over dashed; grid chain-dot.
- Dimension tiers outside: (1) openings / facade breaks, (2) grid bays, (3) overall; inside: room W x D, corridor widths, void dia (%%c), column 900 x 900 typical.
- Every plan: grid bubbles both ends, north point, key plan, scale bar, legend, notes, title block (sheet no, rev, date, scale).
- Every section: cut line on plans with arrow + tag; T.O.F.L. tag at each level, floor-to-floor dim chain, grid bubbles, material callouts, slab / beam / parapet poche, stairs with every riser, false ceiling dashed.
- Schedules: door / window, column (size, grid, floors), room finish, area statement, services legend.
- Revision row per issue, earlier rows never edited.


<!-- ===== FILE: references/arch/arch_01_brief_programming.md ===== -->

# Architecture skills 01 — Brief, programme and concept (A001–A012)

Format of every skill: **Use** = when it fires, **Do** = the method with numbers, **Check** = what must be true before moving on.
All values are planning defaults (India first: NBC 2016 / NBCS 2026, local bye-laws). Quote the code text when you have it; say "default, confirm" when you don't.

### A001 · Brief decoding
**Use:** first message of every new project, or when a brief PDF / jury sheet is shared.
**Do:** extract into a table: building type, NBC occupancy group, site area, permissible FAR / ground coverage / height, client + users, list of required spaces with any given areas, special requirements (levitating floor, pods, basement), concept words, deliverables + scales, deadline. Mark every number as GIVEN / DERIVED / ASSUMED.
**Check:** every ASSUMED value is listed back to the user in one block before drawing.

### A002 · Area programme (space schedule)
**Use:** after A001, before any zoning.
**Do:** one row per space: name, qty, unit area, net area, occupancy (persons), zone (public / semi-public / private / service), floor preference, daylight need, height need (single / double), adjacency notes. Sum net → add circulation 10–15 % simple plans, 15–25 % complex (malls, hospitals) → add walls/structure 8–12 % → gross. Compare gross with FAR × site area.
**Check:** gross ≤ permissible built-up; if not, say by how much and which spaces to cut or stack.

### A003 · Net-to-gross ratios
**Use:** converting net programme to gross floor area, or the reverse for feasibility.
**Do:** efficiency targets — office 75–85 %, residential 75–85 %, retail / mall 75–80 % (GLA ÷ GFA 60–70 % in enclosed malls), school 60–70 %, hotel / hospital / museum / lab 55–65 %. Gross = net ÷ efficiency.
**Check:** state the efficiency used and show the drawn efficiency after plans exist (A131 area statement).

### A004 · Space standards lookup
**Use:** sizing any room with no area in the brief.
**Do:** take from `references/dimensions_standards.md` first, then NBC Part 3/4, Neufert, Time-Saver Standards. Typical: office 8–10 m²/workstation gross, classroom 1.0–1.2 m²/student (min 40 students → 48–55 m²), hotel room 26–32 m² (3-star), hospital bed ward 7–10 m²/bed, library reading 2.3 m²/reader, restaurant 1.2–1.5 m²/cover, auditorium 0.6–0.8 m²/seat + stage.
**Check:** quote source per number; never invent a "standard".

### A005 · User and activity analysis
**Use:** typologies with mixed users (staff, visitors, service, VIP, patients, students).
**Do:** list user groups → daily activity sequence → peak counts → which entrances, lifts and toilets each uses. Draw it as a swim-lane or flow table.
**Check:** each user group has its own entry route; service never crosses the public main route.

### A006 · Adjacency matrix
**Use:** before bubble diagrams; any programme with 8+ spaces.
**Do:** half-matrix, scores 4 essential / 3 desirable / 2 neutral / 1 undesirable / 0 prohibited. Optional weighting (function, noise, privacy, service, security, daylight). Rank pairs by score; essential pairs must sit < 30 m walking apart and ideally share a wall or corridor.
**Check:** zero prohibited pairs share a wall; every essential pair is satisfied in the zoning plan (re-score after A035).

### A007 · Bubble and flow diagram
**Use:** turning A006 into a spatial idea.
**Do:** bubble size ∝ area, line weight ∝ adjacency score, colour by zone (public / semi / private / service). Show entries, service entry, vertical cores. Produce 2–3 options, not one.
**Check:** the chosen option's bubbles map one-to-one onto zones of the block model (A033).

### A008 · Functional flow / circulation diagram
**Use:** malls, hospitals, hotels, airports, factories, kitchens, theatres.
**Do:** separate flows: public, staff, goods/service, refuse, fire-escape, VIP / patient / dirty-clean (hospitals). One colour each. Mark crossing points.
**Check:** no crossing of clean/dirty or goods/public; refuse exits separately from goods inward (SWM Rules 2016).

### A009 · FAR, ground coverage and height feasibility
**Use:** every site, before massing.
**Do:** max built-up = site area × FAR; max footprint = site × ground coverage %; floors ≈ built-up ÷ footprint. Height limit = min(bye-law, road width rule e.g. 1.5 × (road width + front setback), airport NOC). > 15 m = high-rise in NBC → fire NOC, refuge floors over 24 m (NBC 2016) / per NBCS 2026 clause.
**Check:** table of permissible vs proposed for FAR, coverage, height, setbacks, parking.

### A010 · Concept development
**Use:** after site analysis + literature study, before form.
**Do:** pick the driver(s) (T024), write the statement (T025), then fill the concept → form matrix (T026: each principle → site, plan, section, façade, structure, material, landscape moves; e.g. "biophilic: courtyards every 30 m (plan), stepped green terraces (section), planter fins (façade)"). For named themes use the playbooks T151–T166; ground it in theory (T001–T022) and precedent (T069–T100, T101–T150); score it with T030.
**Check:** every concept word in the brief is visible in at least one drawing; otherwise drop the word.

### A011 · Design-option matrix
**Use:** choosing between 2–4 schemes.
**Do:** criteria (programme fit, site response, circulation, structure, NBC egress, daylight, cost, concept strength) × weight 1–5 × score 1–5. Present the table, recommend one, list what is lost.
**Check:** the user picks; record the choice in the project notes.

### A012 · Phasing and future expansion
**Use:** campuses, hospitals, industrial, institutional briefs.
**Do:** mark phase 1 / 2 lines on plan, oversize cores and services for the final phase, leave structural knock-out panels and expansion joints (A040) at phase lines.
**Check:** phase 1 is a complete, legal building on its own (exits, parking, services).


<!-- ===== FILE: references/arch/arch_02_site_analysis.md ===== -->

# Architecture skills 02 — Site analysis (A013–A024)

Run these when the user says they have NO site analysis (Stage 0, question 2), or to check theirs. Output = one site-analysis sheet (A1/A2) + a short findings table "finding → design response". Use web search for data; name every source.

### A013 · Site inventory sheet
**Use:** start of every site analysis.
**Do:** location map (city → neighbourhood → plot), plot dimensions + area, coordinates (lat/long), RL / contours, north, abutting roads with widths, neighbours + heights, existing trees, services (water, sewer, power, storm drain), easements, high-tension lines, water bodies. One annotated base plan.
**Check:** plot area computed from coordinates matches the brief within 2 %.

### A014 · Climate analysis
**Use:** every project; drives orientation, shading and openings.
**Do:** find the climate zone (India: NBC / ECBC — hot-dry, warm-humid, composite, temperate, cold). Monthly table: max/min temp, RH, rainfall, wind speed/direction (sources: IMD, climate.onebuilding.org EPW, Meteonorm, weatherspark). Mark comfort band (Mahoney tables or adaptive comfort IMAC). List 5 design strategies for the zone.
**Check:** each strategy appears in a drawing (shading in elevation, cross-ventilation in plan, roof insulation in section).

### A015 · Sun path and shadow
**Use:** orientation, facade design, courtyard sizing, solar panels.
**Do:** stereographic sun path for the latitude (Andrew Marsh / SunCalc / Ladybug / Blender sun position B077). Solstice + equinox sun angles at 09:00, 12:00, 15:00. Shadow casts of neighbours on 21 Dec. In India (north of tropic) the south facade gets low winter sun, east/west get harsh low sun — keep long sides N–S.
**Check:** shading-device depth = window height ÷ tan(profile angle) is computed for the worst facade (A125).

### A016 · Wind and ventilation
**Use:** natural ventilation, windbreaks, cooling towers, smoke/odour location.
**Do:** wind rose per season (summer / monsoon / winter). Prevailing breeze → inlets low on windward side, outlets high on leeward, openings 30–45° to wind still work. Hot-dusty wind side → windbreak trees + buffer spaces (stores, toilets, cores).
**Check:** kitchen exhausts, DG sets, refuse rooms sit downwind of main public spaces.

### A017 · Topography and drainage
**Use:** sloping sites, flood-prone sites, basements.
**Do:** contour plan at 0.5–1 m interval, slope analysis (0–5 % easy, 5–15 % terraces, > 15 % stilts / retaining), natural drainage lines, HFL (highest flood level) from local authority; plinth ≥ HFL + 0.3–0.6 m. Cut/fill balance.
**Check:** sections (A073) show natural ground line and proposed ground line.

### A018 · Soil, geology and water table
**Use:** foundation choice, basement feasibility.
**Do:** from geotech report or local data: soil type, safe bearing capacity (SBC), water table depth, seismic zone (IS 1893: II–V). SBC < 100 kN/m² or high water table → raft / piles; basement below water table → retaining wall + waterproofing + dewatering note.
**Check:** foundation note on the section matches (A115).

### A019 · Vegetation and ecology
**Use:** landscape, tree retention, biophilic concepts.
**Do:** tree survey (species, girth, canopy, keep/transplant/remove), native species list for the region (shade, flowering, windbreak, avenue, groundcover), ecological features (water, birds). Feed the Blender tree list (B068).
**Check:** heritage / large trees are kept or the reason is stated.

### A020 · Access, traffic and movement
**Use:** entries, drop-off, parking, service yard, fire tender access.
**Do:** road hierarchy, traffic direction, junction distances (entry ≥ 15–30 m from a junction), public transport stops + walking distance, pedestrian desire lines, peak traffic. Separate: pedestrian entry, vehicular entry, service/goods entry, fire tender route (≥ 6 m wide, 4.5 m clear height, turning radius ≥ 9 m, around high-rise per NBC).
**Check:** site plan (A057) shows all four routes without conflict.

### A021 · Context and urban fabric
**Use:** facade language, height, setbacks, views.
**Do:** figure-ground at 500 m radius, land-use map, building heights, skyline, landmarks, nodes / edges / paths (Lynch), views in and out, noise sources (dB estimate), heritage zones.
**Check:** massing (A034) respects neighbour heights or explains the contrast.

### A022 · Bye-laws and setbacks
**Use:** every site before massing.
**Do:** from the local development control rules: setbacks per side (front / rear / sides by height and road width), FAR, ground coverage, height, parking norms (A108), open space %, basement rules, green / RWH / solar mandates. Draw the buildable envelope on the site plan.
**Check:** footprint inside the setback line at every corner (scripted check).

### A023 · Infrastructure and utilities
**Use:** services layout, plant room location.
**Do:** municipal water main side, sewer line + invert, storm drain, power substation / transformer location, telecom. Place UG tanks, STP, transformer yard, DG set, meter rooms near the matching edge.
**Check:** service yard and plant rooms connect to the right road without crossing the public front.

### A024 · SWOT and site synthesis
**Use:** closing the site analysis.
**Do:** SWOT table, then a synthesis diagram: best frontage, entry points, quiet zone, noisy zone, views, hot side, breeze side, buildable envelope, tree zones. 6–10 "finding → design response" rows.
**Check:** each response becomes a zoning decision in A035; the sheet is saved as `site_analysis.md` + PNG next to the project.


<!-- ===== FILE: references/arch/arch_03_literature_study.md ===== -->

# Architecture skills 03 — Literature and case studies (A025–A032)

Run these when the user has NO literature study (Stage 0, question 2). Output = `literature_study.md` + one comparison sheet. Always cite each project (architect, year, location, URL) and never copy text or drawings — redraw diagrams.

### A025 · Case-study selection
**Use:** start of a literature study.
**Do:** pick 3–5: 1–2 international, 1–2 national, 1 live/local (primary) case of the SAME typology and similar scale (± 50 % built-up), plus 1 for the concept (e.g. metabolism, biophilic). Sources: ArchDaily, Dezeen, Divisare, Architizer, ArchEyes, archnet, books (Time-Saver, Neufert, Ernst & Peter Neufert), thesis repositories. Prefer projects that publish plans AND sections.
**Check:** each case has at least one plan and one section available; otherwise replace it.

### A026 · Literature (theory) study
**Use:** understanding the typology before cases.
**Do:** history + evolution of the typology, current trends, standards (A004), codes that apply (NBC part + clause), user needs, technology (e.g. multiplex projection, hospital MGPS). 1–2 pages, bullet form, with sources.
**Check:** every standard number used later is traceable to this page or `dimensions_standards.md`.

### A027 · Case-study analysis framework
**Use:** reading each case the same way.
**Do:** fixed headings — data (site area, built-up, floors, FAR, year), concept, site planning + entries, zoning (horizontal + vertical), circulation (horizontal, vertical cores, counts), structure (grid, spans, system), services (shafts, plant), section idea (double heights, atria, levels), facade + materials, climate response, area analysis (programme % per zone), positives, negatives, inferences.
**Check:** no heading left empty; "unknown" is allowed and said.

### A028 · Plan reading of a case
**Use:** extracting lessons from a published plan.
**Do:** trace (redraw) the plan in simple zones; measure grid, corridor widths, core positions, distance from any point to the nearest stair; compute net-to-gross. Note how the plan handles entry, service and fire escape.
**Check:** redrawn diagrams use your own colours and labels, not the original drawing.

### A029 · Section reading of a case
**Use:** learning how the case's section relates to its plan (the most-skipped part).
**Do:** find the section line on the published plan, follow it across: which rooms it cuts, which double heights, atria, stairs, ramps, basement, roof features appear. Note floor-to-floor heights, slab/beam depth, skylight / clerestory logic, stepped terraces. Sketch the section-plan link: "cut A–A passes through atrium + escalator + cinema" (see `references/sections_guide.md` §1).
**Check:** for each case write 2 lessons for your own section placement.

### A030 · Comparative analysis matrix
**Use:** after 3+ cases.
**Do:** one table, rows = parameters from A027 + numbers (site area, BUA, FAR, % retail / % circulation / % parking, number of cores, stair count, parking/100 m², floor-to-floor), columns = cases + "proposed". Highlight best values.
**Check:** the "proposed" column is filled from the area programme (A002).

### A031 · Inferences to design brief
**Use:** closing the study.
**Do:** 8–15 inferences, each "observed in case X → apply as Y in our project (drawing / sheet)". Split into: site planning, zoning, circulation, structure, services, facade, climate, landscape.
**Check:** inferences are referenced again in the concept (A010) and zoning (A035).

### A032 · Primary (live) case-study visit kit
**Use:** when the user can visit a building.
**Do:** checklist: photos (entry, atrium, cores, service yard, typical shop/room, toilets, signage), measured sketches of one bay, one stair, one toilet block, user interviews (3 questions per user group), headcount at peak, problems observed.
**Check:** measured values replace assumed defaults in the programme.


<!-- ===== FILE: references/arch/arch_04_massing_zoning.md ===== -->

# Architecture skills 04 — Block model, massing and zoning (A033–A044)

This is where most "planning issues" start. Never draft double-line plans until A033–A044 are confirmed by the user.

### A033 · Block model from the programme (when the user has none)
**Use:** Stage 0 answer "No block model".
**Do:** 1) footprint envelope = buildable area from A022; 2) floors = gross area ÷ footprint (round up), floor-to-floor from A044; 3) one coloured box per zone (A035) sized from the programme, stacked by A042 rules; 4) cores as dark boxes (A041); 5) build it in Blender (B011) on a 1 m grid in plan coordinates, colour per zone, label each box with name + area; 6) export a top view + 2 axonometrics; 7) write `block_model.json` (box name, zone, floor, x, y, w, d, h, area).
**Check:** sum of box areas per floor = programme ± 5 %; the user confirms before A045.

### A034 · Massing iterations
**Use:** after A033, or when the user's block model needs options.
**Do:** 3 variants (e.g. bar, courtyard, stepped terraces / podium + towers). Score each on sun (A015), wind (A016), views, setbacks, FAR, structure grid fit, concept. Show shadow study for 21 Dec 09:00/12:00/15:00 (B080).
**Check:** chosen massing keeps the programme area and the height limit.

### A035 · Zoning (horizontal and vertical)
**Use:** every project; first drawing after massing.
**Do:** horizontal: public at the main road/entry, semi-public in the middle, private/quiet at the rear or top, service at the service road. Vertical: high-footfall + heavy loads low (anchors, food court near GF or top as "magnet"), quiet/private up, plant in basement/roof. Colour code: public red, semi-public orange, private blue, service grey, circulation yellow, green = landscape.
**Check:** re-score the adjacency matrix (A006); every essential pair satisfied.

### A036 · Entries and public–private gradient
**Use:** entry planning for any building.
**Do:** main entry on the most visible frontage with a forecourt/drop-off (depth ≥ 6 m for a car lay-by), separate service entry, staff entry, VIP / emergency entry where needed. Gradient: street → forecourt → lobby → circulation spine → rooms.
**Check:** each entry has a clear arrival space and does not open directly into a private zone.

### A037 · Orientation and climate form
**Use:** placing the long axis and the openings.
**Do:** long axis E–W (long facades N and S) in hot climates; minimal openings W; buffer spaces (cores, toilets, stores) on the W/SW. Warm-humid: thin plates (≤ 12–14 m) for cross-ventilation. Hot-dry: compact form, courtyards, thermal mass. Cold: compact, S-facing glazing.
**Check:** plan shows north arrow; elevation shows matching shading (A125).

### A038 · Form generation and parti
**Use:** concept-to-form diagrams for the jury.
**Do:** 4–6 step diagram from base box: subtract (courts), shift (respond to site), lift (levitate / pilotis), stack, rotate, carve (views, wind). Each step = a reason from site/concept. Build the steps in Blender as separate collections (B093).
**Check:** final form matches the plans exactly (same grid, same outline).

### A039 · Structural grid selection
**Use:** before any plan.
**Do:** grid from the dominant use: parking 7.5–8.4 m (3 cars), retail 8.1–9.0 m, office 7.5–9.0 m, residential 4.0–6.0 m, hospital 7.2–8.4 m, long-span halls 18–30 m (steel/PT). Align the grid to the form's main lines. Bubbles: letters one way, numbers the other (skip I and O).
**Check:** the parking grid works in the basement under the chosen upper grid (no column in an aisle).

### A040 · Expansion joints and building separation
**Use:** RCC buildings longer than ~45 m, wings of different height, L/T plans.
**Do:** expansion joint every 45 m (IS 456 guidance) or at re-entrant corners; 25–50 mm gap with double columns; separate wings of very different heights; seismic gap per IS 1893.
**Check:** joints shown on column plan, section and roof plan consistently.

### A041 · Core placement and count
**Use:** placing stairs, lifts, toilets, shafts.
**Do:** cores = protected stair + lift(s) + fire/electrical shafts + toilets. Count from travel distance (A101) and exit width (A100), not from a fixed number. Place at the ends of corridors and at the heart of each wing; keep cores within one structural bay; service core at the service entry.
**Check:** every point of every floor ≤ travel distance to a stair; cores stack top to bottom.

### A042 · Vertical stacking rules
**Use:** multi-storey plans.
**Do:** wet over wet (toilets/kitchens stacked), shafts continuous, columns continuous (or on transfer girders), heavy/assembly loads low, long-span halls at the top or with transfer girders, parking below. Draw a stacking diagram (all floors side by side, cores aligned).
**Check:** overlay all floors: shafts and cores coincide exactly.

### A043 · Floor-plate depth and daylight
**Use:** office, school, hospital, residential plates.
**Do:** daylight depth ≈ 2–2.5 × window head height (≈ 6–7.5 m from one side); plate depth ≤ 12–15 m for natural light from both sides; deeper → courtyard, atrium or light well.
**Check:** no habitable room lacks a window or borrowed light (NBC habitable-room light/vent 1/10 floor area).

### A044 · Levels, plinth and floor-to-floor
**Use:** before plans and sections — fixes the level table.
**Do:** plinth 0.45–0.60 m above road (above HFL); floor-to-floor: residential 3.0–3.3 m, office 3.6–4.2 m, retail/mall 4.5–5.4 m (GF higher), hospital 4.2–4.5 m, basement parking 3.3–4.2 m (2.4 m clear under services), auditorium by rake. Write the level table: level name, FFL, SSL (FFL − finish 50), ceiling, height.
**Check:** this table is the ONLY source for every section (A064); store it in the project notes.


<!-- ===== FILE: references/arch/arch_05_plan_drafting.md ===== -->

# Architecture skills 05 — Plan drafting (A045–A062)

CAD rules from SKILL.md always apply: draft in a NEW row/copy, own layer prefix, one UNDO group, never edit the user's entities.

### A045 · Drawing set and sheet list
**Use:** start of drafting; tells the user what will come.
**Do:** standard set: site plan, block/zoning plan, floor plans (all levels incl. basement + roof), furniture plans, column/grid plans, services plans, dimensioned plans, 2+ sections (one through the main stair/core, one through the atrium/double height), 4 elevations, schedules, area statement, 3D views. Number with A146.
**Check:** the user agrees which sheets are needed for this submission.

### A046 · Layers and naming
**Use:** every CAD write.
**Do:** `<PROJ>-<REV>-<DISC>-<ELEMENT>` e.g. `MALL-R12-A-WALL`, `-A-DOOR`, `-A-GLAZ`, `-S-COLS`, `-S-GRID`, `-A-FURN`, `-P-PLUMB`, `-F-SPRK`, `-M-DUCT`, `-E-LITE`, `-A-TEXT`, `-A-DIMS`, `-A-SECT`. Colours per SKILL.md presentation hygiene (walls 7, cols 8, glaz 4, doors 1, lifts 5, furn 8, grid 252).
**Check:** no geometry on layer 0 or Defpoints; layer count per prefix printed after each write.

### A047 · Grid and column plan
**Use:** after A039.
**Do:** grid lines chain-dot with bubbles both ends (Ø 1.0–1.2 m at 1:100 in metre drawings ≈ 10–12 mm plotted), bay dims + overall dims, columns hatched and numbered (C1…), cores RCC hatched, beams dashed on grid, transfer girders labelled, column schedule.
**Check:** columns stack floor to floor; none inside stair/lift/toilet/void (SKILL.md structure rules).

### A048 · Double-line walls
**Use:** converting single-line/zoning to detailed plans.
**Do:** external 230–300, internal 115–150, fire walls 200–230 (2 h), toilet/shaft 115–150; build as buffered centre lines unioned per floor; solid poché for cut walls; clean T/L junctions (closing operation, see SKILL.md clean-drawing rules).
**Check:** no slivers 0.3–1.3 m between parallel walls; no duplicate overlapping hatches.

### A049 · Doors
**Use:** every opening that people pass through.
**Do:** widths: main entry 1.5–2.4 m double, room 0.9–1.0, toilet 0.75–0.9, accessible 0.9 clear min, fire exit 1.0 min (2.0 assembly), service 1.2–1.5, roller shutter 3.0. Swing: exits open in the direction of escape, door leaf never blocks a corridor (> half width), 90° arcs drawn, frame gap cut through the wall. Tag D1, D2 … for the schedule.
**Check:** no swing clash with another door, stair flight, lift door or fixture; every room has a door.

### A050 · Windows and glazing
**Use:** façades and internal glazing.
**Do:** window = wall cut + 2–3 thin glass lines; sill 0.9 (0.6 for low windows, 1.5 high-level in toilets), head 2.1–2.4; curtain wall mullions 1.2–1.5 m c/c; ventilator 0.6 × 0.45 in toilets. Area ≥ 1/10 floor area for habitable rooms (NBC), 1/6 in classrooms. Tag W1 … for the schedule.
**Check:** windows on the elevation match plan positions exactly (A076).

### A051 · Stairs in plan
**Use:** every stair.
**Do:** riser 150 (≤ 190 residential), tread 300 (≥ 250 residential), 2R + T = 600–640, ≤ 15 risers/flight (12 preferred), landing ≥ flight width, headroom 2.2 m. Plan cut at ~1.2 m: draw lower flight up to the break line (zig-zag), dashed above; arrow from bottom "UP" / "DN" with riser count; handrails; flight width per A102. Number risers on detailed plans.
**Check:** riser count × riser height = floor-to-floor exactly (adjust riser, never the level).

### A052 · Ramps
**Use:** vehicular and pedestrian level changes.
**Do:** pedestrian/accessible 1:12 (max 9 m run then 1.5 m landing), 1:15–1:20 preferred; vehicular 1:8 max straight car ramp with 1:16 transitions (NBC parking), 1:10 curved, width 3.6 m one-way / 6.0 m two-way, clear height 2.4 m. Arrow + slope label.
**Check:** ramp length × slope = level difference (show calc on sheet).

### A053 · Lifts and escalators
**Use:** vertical transport in plan.
**Do:** lift shaft = car + ~600 × 800 (see dimensions_standards §2), lobby depth ≥ 1.5 × car depth (≥ 2.0 m), door 900–1100 (goods 2000+), car with diagonal cross. Escalator 1000 step, 1.6 m overall, 30°, run = rise ÷ tan30 + 4.8 m; UP/DN arrows; void with railing. Use real CAD blocks (SKILL.md block rule).
**Check:** no column/beam line inside a shaft; lift doors open onto circulation, never into a room.

### A054 · Toilets
**Use:** every toilet block.
**Do:** fixtures per A109; WC cubicle 0.9 × 1.5 (door out) or 1.0 × 1.7 (door in), accessible WC 1.5 × 1.75 min (2.0 × 2.2 preferred) with 1.5 turning circle, urinal 0.6–0.75 c/c, basins 0.75 c/c; entrance lobby/screen for privacy; shaft at the back; floor trap; stacked floors.
**Check:** no direct sightline from the corridor; accessible WC on every floor.

### A055 · Furniture layout
**Use:** furniture plans for every floor.
**Do:** use the user's CAD library blocks first; typology furniture (shops: gondolas, counters, trial rooms; office: workstations 1.5 × 1.5 m, meeting rooms; residential: bed 1.95 × 1.5/1.8, wardrobe 0.6 deep, sofa, dining; restaurants: 2/4-seat tables). Keep 0.9–1.2 m clear walkways.
**Check:** furniture never blocks doors, exits, shafts or fire equipment.

### A056 · Room tags and areas
**Use:** every plan.
**Do:** room name (caps) + area m² (2 decimals) centred; text height plotted 2.5–3.5 mm (A143); areas measured to the inside of walls (carpet) unless told otherwise.
**Check:** no room unlabeled, no "SPACE"/"ROOM 1" placeholders.

### A057 · Site plan
**Use:** every set.
**Do:** plot boundary with dims, setback lines (dashed) + values, building footprint (hatched roof), roads + widths, entries/exits arrows, parking, drop-off, service yard, fire tender path (6 m), landscape, trees, levels (road, plinth), north arrow, scale, site area table.
**Check:** footprint inside the setbacks; fire tender reaches every façade the code requires.

### A058 · Roof plan
**Use:** every set.
**Do:** roof slopes with arrows + % (flat roof 1:100 to RWPs), RWP positions (1 per 40–50 m²), parapet, mumties, lift machine rooms, water tanks, solar arrays, skylights, AHUs/chillers, access ladder, terrace garden.
**Check:** every RWP lines up with a shaft or column below.

### A059 · Basement and parking layout
**Use:** basements and surface parking.
**Do:** car bay 2.5 × 5.0 m, aisle 6.0 m (90°), columns between every 3 cars, ramp per A052, 2W bays 1.0 × 2.0, accessible bays 3.6 × 5.0 near lifts, fire exits/stairs per A101, plant rooms (pump, STP, UG tank, DG, LT panel), ventilation shafts, sump.
**Check:** ECS count meets A108; turning radius at aisle ends ≥ 5.5 m inner.

### A060 · Dimensioning plans
**Use:** dimensioned plan sheets.
**Do:** real DIMLINEAR objects. Outside: 3–4 tiers (openings → grid bays → overall → overall incl. projections). Inside: every room W × D, corridor widths, stair width, wall thickness typical note, levels (FFL tags), void diameters (%%c). Dim text 2.5 mm plotted, ticks.
**Check:** dims add up (chain total = overall) — script it.

### A061 · Plan QA checklist
**Use:** before showing any plan.
**Do:** run: doors all present + no clashes; exits per A101; every room named + area; furniture fits; columns stacked; shafts aligned; toilets stacked; accessible route; north + scale + title; no orphan lines, no solid blobs; layers clean.
**Check:** list results PASS/FAIL to the user; fix all FAILs first.

### A062 · Revision discipline
**Use:** every change request.
**Do:** copy the previous revision to a new row/file, change the copy, keep earlier rows; log in a revision table (rev, date, what changed, why).
**Check:** entity counts on older layer prefixes unchanged after the write.


<!-- ===== FILE: references/arch/arch_06_sections_elevations.md ===== -->

# Architecture skills 06 — Sections and elevations (A063–A080)

The step-by-step protocol is in `references/sections_guide.md`; these skills are its parts. Golden rule: **a section is a projection of the plans — every line in it must be traceable to a plan element on the cut line or beyond it.** Nothing is invented in the section.

### A063 · Choosing section lines
**Use:** before any section.
**Do:** mark on the plans every stair, ramp, lift, atrium/double height, level change, basement ramp, auditorium rake, skylight. Route each line to catch 2–3 of them. Minimum set: S1 longitudinal through main entry + atrium/escalators; S2 transverse through the main fire stair + lift core (cut perpendicular to the stair run so flights show); add S3 through auditorium/rake or ramp. Lines straight or with one jog (jog only in a wall/void, never through a room). Never cut along a wall face or through a column centreline by accident (offset ≥ 0.5 m).
**Check:** list for each line "cuts: …" and get the user's OK.

### A064 · Level table / datum
**Use:** first drawing step of every section.
**Do:** from A044: ground (±0.00 = road or plinth, state which), plinth, each FFL, SSL, ceiling, parapet, mumty top, lift overrun, basement FFL, raft bottom. Draw level lines across the whole section + tags both sides (▽ +4.350 T.O.F.L.).
**Check:** same numbers in plans' FFL tags, sections, elevations and Blender model.

### A065 · Cut vs beyond vs hidden
**Use:** deciding line weight per element.
**Do:** CUT (on the cut plane): walls, slabs, beams, columns, stairs, ground → heaviest line + solid poché. BEYOND (visible in the look direction, within depth of view ~ one bay to full building): walls, doors, windows, stair flights, railings, furniture, people → light/medium lines, no fill. HIDDEN (behind cut objects, or below ground): footings, beams above ceilings → dashed only where it explains structure. Look direction = arrow on the cut tag.
**Check:** no cut element is drawn light; no beyond element is filled.

### A066 · Slabs, beams and columns in section
**Use:** every floor in every section.
**Do:** slab 150–250 + finish 50 as poché; beam drops at every grid line crossed (depth span/12 – span/15, e.g. 600–750 for 9 m) — cut beams as filled rectangles where the cut crosses a grid line perpendicular, beams beyond as light lines under the slab; columns cut only if the line passes through them, otherwise shown beyond (light, full height floor to floor). Slab openings = voids/atria/stair wells/shafts from the plan on that level.
**Check:** a slab exists only where the plan of that level has floor; every void in plan is a gap in the section at the same x.

### A067 · Walls and openings in section
**Use:** walls crossed by the cut.
**Do:** cut wall = poché from slab to slab; door on cut wall = opening 2.1 m high (2.4 m main) with lintel above; window on cut wall = sill (0.9) + glass lines + lintel to head (2.1–2.4) + chajja if any; curtain wall = mullion lines + spandrel at slab. Walls beyond with their openings drawn as elevation.
**Check:** door/window positions come from the plan of THAT floor (scripted with `section_from_plan.py`).

### A068 · Stair section
**Use:** every section that cuts or sees a stair.
**Do:** riser/tread from A051 (e.g. 4350 ÷ 29 = 150 mm), each tread drawn, waist slab 150–200 sloped, mid-landing at half height, flight cut = poché with stepped top; flight beyond = light lines with handrail at 900 (1000–1100 at voids); balusters dashed. Stair continues to the roof with mumty 3.0 m + door. Label: flight width, "R 150 T 300", pressurised. Cut ⟂ to run shows flights side-by-side; cut ∥ shows one flight in profile.
**Check:** headroom ≥ 2.2 m measured vertically from nosing line to slab/beam above.

### A069 · Lift and core section
**Use:** sections through cores.
**Do:** shaft walls full height, pit 1.5–1.6 m below lowest FFL, overrun 4.2 m (MRL) above top FFL or machine room 2.4–2.7 m, landing doors at each FFL, car drawn at one level (real block), counterweight. Fire/electrical shafts with slab seals.
**Check:** no beam crosses the shaft opening; pit drawn below basement slab with waterproofing.

### A070 · Ramp and basement section
**Use:** sections through car ramps/basements.
**Do:** retaining wall 300 + waterproofing, raft 600–900, PCC 100, basement FFL, ramp slope label (1:8 with 1:16 transitions), headroom 2.4 m clear under beams/services, cars in bays (real blocks), ground line outside with soil hatch.
**Check:** ramp rise = level difference; GF slab continuous over the basement except at ramps/courts.

### A071 · Atrium and double-height section
**Use:** malls, lobbies, auditoria.
**Do:** void edges with slab edge + glass balustrade 1.1 m, skylight/roof over the void (only if in the plan), escalators at true angle with uniform scale between the real landing points, smoke exhaust note, bridges at each level.
**Check:** atrium width matches the plan void at that cut position on EVERY floor (voids can change size per level).

### A072 · Roof, parapet, mumty, skylight
**Use:** top of every section.
**Do:** roof slab with screed to falls, waterproofing + insulation layers (one line + note at 1:100), parapet 1.0–1.2 m, mumty over stairs 3.0 m, lift overrun, water tank on raised slab, solar frames at site latitude tilt, skylight frames as in the roof plan.
**Check:** every roof object is in the roof plan (A058), and nothing else.

### A073 · Foundation and ground
**Use:** bottom of every section.
**Do:** natural ground line (dotted) + finished ground (solid), soil hatch, plinth beam, footing/raft per A115 shown dashed or with break marks, columns into foundations, levels outside (road, kerb, paving). Sloping sites: follow the contour along the cut.
**Check:** ground level at the section ends matches the site plan levels.

### A074 · Section annotation and line weights
**Use:** finishing any section.
**Do:** title "SECTION A–A" + scale; grid bubbles at bottom matching plan grids crossed (same letters/numbers, same spacing); level tags; floor-to-floor dim chain on one side, overall height on the other; room names inside spaces (small); 3–5 material/feature callouts max. Line weights at 1:100: cut 0.50–0.70, beyond 0.18–0.25, ground 0.70+, hidden 0.18 dashed. People (1.7 m), cars, trees as library blocks for scale.
**Check:** grid spacing in section = grid spacing on plan exactly (scripted).

### A075 · Site section and sectional perspective
**Use:** presentation sheets, landscape-heavy schemes.
**Do:** extend the section 20–50 m beyond the building to show road, neighbours (as silhouettes), trees, ground; sectional perspective = Blender section box (B106) rendered with one-point camera on the cut plane.
**Check:** the cut position equals the 2D section's cut line.

### A076 · Elevations from plans
**Use:** 4 elevations (one per façade) minimum.
**Do:** project from each floor plan: building outline, openings (from the plan of their floor, at sill/head heights), floor bands at SSL, parapet, roof features, levels on side, ground line heavy, shadows optional (45° convention). Name by direction faced (e.g. "NORTH ELEVATION") or by road.
**Check:** openings align with the plans; overall height = section height.

### A077 · Façade, fenestration and shading on elevation
**Use:** façade development.
**Do:** apply A125 shading depth, materials hatch/legend, fins/louvres rhythm on the grid, window schedule tags, signage zone (malls), services hidden (no AC units on the main façade).
**Check:** façade reads the concept (A010) and the climate (A037).

### A078 · Wall section and details (1:20–1:50)
**Use:** working drawings / technical sheets.
**Do:** cut through façade from foundation to parapet: footing, DPC, plinth, sill, lintel, chajja, slab edge, insulation, waterproofing, coping, all layers named with thickness. Stair detail 1:20, toilet detail 1:50.
**Check:** every layer labelled; consistent with the 1:100 section.

### A079 · Plan–section consistency check
**Use:** before showing ANY section (mandatory).
**Do:** run `scripts/section_from_plan.py` on the cut line: it lists walls/doors/windows/columns/stairs/voids crossed per floor + grid crossings. Compare with the drawn section: every listed element present at the same distance (± 50 mm); nothing drawn that is not listed; stair riser counts fit; voids align; columns stack.
**Check:** paste the PASS/FAIL table in the stage summary.

### A080 · Auditorium / cinema rake section
**Use:** multiplexes, auditoria, lecture theatres.
**Do:** C-value sight lines (60–90 mm cinema, 120 mm theatre), eye height 1.15 m above seat floor, row pitch 1.05 m (recliner 1.9–2.0), riser = storey rise ÷ rows, first row ≥ 1.5 × screen height from the screen, screen, projection room at the rear top with port, cross-aisle, exits at both levels.
**Check:** the rake reaches exactly the upper entry level; 2 exits on every seating level.


<!-- ===== FILE: references/arch/arch_07_typologies.md ===== -->

# Architecture skills 07 — Building typologies (A081–A098)

Each typology: key spaces, planning rules, numbers, typical failure. Load only the typology in hand. Numbers are planning defaults — confirm with the brief, NBC and local rules.

### A081 · Residential apartments
**Use:** group housing, flats, towers.
**Do:** unit mix (1/2/3 BHK ≈ 45–65 / 70–100 / 110–150 m² carpet), double-loaded corridor ≤ 1.5–1.8 m or point block 4–8 units per core, living 3.6 × 4.5 min, bedroom 3.0 × 3.3 (9.5 m² NBC min habitable), kitchen 5 m², toilet 1.2 × 2.0, balcony 1.2–1.5 deep, flat floor-to-floor 3.0–3.15 m. Stilt parking common in India.
**Check:** every habitable room on an external wall or ≤ 7.5 m from an opening; 2 stairs over 15 m height.

### A082 · Villa / bungalow
**Use:** independent houses.
**Do:** zones: entry-foyer → living/dining (public), kitchen-utility-servant (service), bedrooms (private, upper), puja, courtyard; vastu if asked (kitchen SE, master SW, entry N/E) — say it is a client preference, not code. Staircase 1.0–1.2 m, double-height living optional.
**Check:** kitchen to dining direct; guest toilet near living.

### A083 · Hostel / dormitory
**Use:** student / worker housing.
**Do:** room 9–12 m²/single, 15–18 m²/double, toilet ratio 1 WC per 6–8 residents, common room, mess (1.0 m²/diner), warden quarter at entry, laundry, separate wings by gender.
**Check:** single controlled entry; travel distance to stairs in long corridors.

### A084 · Hotel
**Use:** business/resort hotels.
**Do:** front-of-house (lobby, reception, F&B, banquet 1.2–1.5 m²/guest) vs back-of-house (kitchen 30–40 % of dining, laundry, stores, staff, 30–40 % of GFA BOH), guest room 26–32 m² + bath 4.5–6 m², corridor 1.8 m, service core with service lift + linen chute per floor, 1 passenger lift per 60–80 rooms.
**Check:** guest and service routes never cross; banquet has its own pre-function.

### A085 · Hospital
**Use:** healthcare.
**Do:** zones: OPD (near entry), emergency (separate ambulance entry, drop-off at grade), diagnostics (between OPD and IPD), OT complex (sterile zoning: protective → clean → sterile → disposal), ICU next to OT, wards (bed 7–10 m², 2.4 m bed corridor), CSSD, mortuary hidden exit. Bed lifts 1 per 100 beds (car 1.5 × 2.7 m), ramps 1:12–1:15 for stretchers, floor-to-floor 4.2–4.5 m.
**Check:** clean/dirty separation; horizontal evacuation compartments per NBC Group C.

### A086 · School
**Use:** K-12.
**Do:** classroom 1.0–1.2 m²/student (≈ 7 × 8 m for 40), N/S-lit, corridor 2.4 m min with lockers, labs 2.0–2.5 m²/student, library, activity hall, staff, toilets per A109, ground floor for juniors, play area ≥ minimum in local rules.
**Check:** classrooms ≤ 4 floors for juniors; daylight factor ≥ 2 %.

### A087 · College / university
**Use:** higher education campus or block.
**Do:** lecture theatres (stepped, 0.9–1.0 m²/seat), studios (architecture 4–5 m²/student), labs, faculty cabins, library, canteen, auditorium; campus: academic core, residential edge, sports, service road; walking ≤ 10 min (800 m) between blocks.
**Check:** large halls at GF or with dedicated exits.

### A088 · Office / IT park
**Use:** commercial offices.
**Do:** lease span core-to-glass 9–12 m, grid 8.1–9.0 m, floor-to-floor 3.9–4.2 m, raised floor optional, workstation 6–10 m² gross, meeting rooms 25–30 %, lift handling 12–15 % in 5 min, interval ≤ 30 s, cafeteria, server room.
**Check:** core efficiency ≥ 80 %; daylight to 70 % of workstations.

### A089 · Shopping mall / retail
**Use:** malls, retail centres (the user's main project type — see SKILL.md mall lessons).
**Do:** anchors at the ends (dumbbell), mall street 6–12 m wide, shop module 9 × 18 m, food court top floor (magnet), multiplex top, atria at nodes every 60–80 m, escalator pairs at atria, toilets on street line, service corridor + docks at rear, GLA 60–70 % of GFA, parking per A108.
**Check:** every shop has a frontage on a street; fire stairs per A100–A102; no dead-end street > 15 m.

### A090 · Multiplex / auditorium
**Use:** cinemas, auditoria, theatres.
**Do:** audi capacity 150–350 (IMAX 400–600), seats 0.55 × 1.05 m, stadium rake per A080, screen width ≈ 0.6 × hall width, projection booth rear-top, foyer 0.5–0.8 m²/seat, box office, F&B, light locks, 2 remote exits per level, acoustics (A110).
**Check:** NBC assembly rules; exits not through the foyer queue.

### A091 · Museum / gallery
**Use:** exhibitions.
**Do:** linear / loop / comb / free-plan circulation, galleries 4.5–6 m high, controlled daylight (north light, diffusers, 50 lux for works on paper, 150–200 lux for paintings), loading dock + large freight lift, conservation, storage 40–60 % of display area, café/shop at exit.
**Check:** visitor route continuous without backtracking.

### A092 · Library
**Use:** public/academic libraries.
**Do:** stacks 150–200 volumes/m², reading 2.3–2.5 m²/reader, quiet zones away from entry, issue desk at entry with sightlines, digital lab, children's section at GF, floor load 7.5 kN/m² for stacks.
**Check:** one supervised entry/exit; daylight without direct sun on reading tables.

### A093 · Sports complex
**Use:** indoor/outdoor sports.
**Do:** court sizes (badminton 13.4 × 6.1 + 2 m run-off, 9 m clear height; basketball 28 × 15 + 2 m, 7 m+ height; pool 25 × 12.5/21 m, 50 × 25 m Olympic), N–S orientation outdoors, changing rooms, spectator seating 0.5 × 0.8 m, first aid, equipment store.
**Check:** no glare along the play axis; long-span structure A113.

### A094 · Transit terminal (bus / metro / rail)
**Use:** transport buildings.
**Do:** separate arrival/departure, bay sizes (bus 3.5 × 12 m, sawtooth), concourse sizing by peak-hour pax (0.8–1.0 m²/pax waiting), ticketing, paid/unpaid zones, retail, toilets, multimodal interchange (auto, taxi, 2W), wayfinding.
**Check:** pedestrian never crosses a bus lane at grade without a crossing.

### A095 · Industrial / warehouse
**Use:** factories, logistics.
**Do:** process flow straight / U-shape, portal frame 20–40 m span, eave 8–12 m, docks 3.6 m c/c with levellers, truck turning 15–18 m, admin at front, fire separation of hazardous storage, NBC Group G/H.
**Check:** goods flow never reverses; fire tender ring road.

### A096 · Mixed-use / TOD
**Use:** podium + tower, transit-oriented development.
**Do:** retail podium, offices/residences above, separate cores and entries per use, transfer level, FAR bonus near transit (check local TOD policy), active frontage ≥ 60 % at street, 400–800 m walking catchment.
**Check:** each use has independent fire exits and services.

### A097 · Community / cultural / religious centre
**Use:** community halls, cultural centres, places of worship.
**Do:** large hall (assembly 0.6–1.5 m²/person), stage, green rooms, kitchen, open forecourt for crowds (1 m²/person), shoe/wash areas for worship, orientation per faith if asked.
**Check:** assembly exits + dispersal space outside.

### A098 · Restaurant / food court / commercial kitchen
**Use:** F&B spaces in any building.
**Do:** dining 1.2–1.5 m²/cover (food court 2.0–2.2 incl. circulation), kitchen 30–40 % of dining, flow: receiving → store (dry/cold) → prep → cook → pass → serve; wash-up near the return; exhaust hood + shaft to roof; grease trap; gas bank outside.
**Check:** no customer route through the kitchen; separate refuse exit.


<!-- ===== FILE: references/arch/arch_08_codes_fire_access.md ===== -->

# Architecture skills 08 — Codes, fire safety, accessibility (A099–A110)

Code edition rule (from SKILL.md): read NBCS 2026 / SP 7:2026 if the PDF is available and quote clauses; otherwise use NBC 2016 and say so. Outside India, ask which code (IBC, BS 9999, etc.).

### A099 · NBC occupancy classification
**Use:** first code step for every building.
**Do:** Group A residential (A-1 lodging, A-2 dwellings, A-4 apartments, A-5 hotels), B educational, C institutional (hospitals), D assembly (D-1 > 1000 seats with stage … D-5 others), E business, F mercantile (F-1 ≤ 500 m², F-2 > 500 m², F-3 underground), G industrial, H storage, J hazardous. Mixed use → the stricter rules for each part + separation.
**Check:** group written in the brief table (A001) and the sheet notes.

### A100 · Occupant load and exit width
**Use:** sizing exits per floor.
**Do:** load = area ÷ occupant factor (NBC 2016 Table 3 / NBCS 2026 values in dimensions_standards §5: mall upper 4.3, street 2.1, food court 1.8 m²/p; fixed seats × 1.2; office 10; residential 12.5; assembly without seats 0.6). Width: NBC 2016 units of 0.5 m per 50 persons (stairs), 75 (doors), 60 ramps by occupancy; NBCS 2026 10 mm/person stairs. Minimum stair widths: residential 1.0–1.25, assembly/mercantile 1.5–2.0, hospital 2.0.
**Check:** a per-floor/per-wing table: load, required width, provided width.

### A101 · Travel distance and number of exits
**Use:** placing stairs/exits.
**Do:** travel distance ≤ 30 m (residential/educational/institutional/assembly/business per NBC 2016 Table 7; mercantile/industrial 30, storage 18 m), +50 % when fully sprinklered; dead end ≤ 6 m (15 m in some cases). Min 2 exits per floor when load > 50 or height > 15 m; exits remote from each other (≥ 1/3 diagonal).
**Check:** coverage map (circles of radius ≈ 0.75 × allowed walk) and `egress.py` walking distances.

### A102 · Protected fire staircase
**Use:** every exit stair.
**Do:** 2 h fire walls, self-closing 2 h fire doors (opening into the stair at floors, outward at discharge), pressurised in high-rise, discharge directly outside or through a protected passage, no shafts/services opening into it, natural vent 0.5 m² per floor or pressurisation, handrails both sides when > 1.5 m (central rail > 2.4 m), no winders, riser/tread per A051, continues to roof.
**Check:** section shows the stair to the roof with mumty (A068).

### A103 · Fire lifts, firefighting shaft, refuge areas
**Use:** buildings > 15 m.
**Do:** fire lift 1 per 1200 m² floor area (per wing), car ≥ 1.1 × 2.0 m (8-pass, 545 kg+; mall default 1600 kg), within a firefighting shaft with lobby; reach every floor in 60 s; refuge area for > 24 m (NBC 2016: 15 m² or 0.3 m²/person of two floors above, at every 15 m / 5 floors) — check the NBCS 2026 clause (the user's notes say < 18 m to the last occupiable floor = no refuge floor).
**Check:** fire lift beside a protected stair, on emergency power.

### A104 · Compartmentation and atria
**Use:** large floors, malls, atria.
**Do:** compartment sizes per NBC Group (e.g. mercantile sprinklered ~ 3000 m² per compartment unless otherwise allowed), fire shutters/curtains at atria, atrium rules in SKILL.md checklist (≥ 6 m and ≥ 93 m², ≤ 3 floors open without smoke curtains, smoke exhaust at top), shafts 2 h with seals at slabs.
**Check:** compartments drawn on a fire plan with their areas.

### A105 · Fire tender access and high-rise rules
**Use:** site plans of buildings > 15 m.
**Do:** 6 m clear motorable access around (or on the sides required), 4.5 m clear height under any structure, turning radius ≥ 9 m, road able to carry 45 t, open space around the building per height (NBC table), hard-standing near the fire control room, fire control room at GF near the entry.
**Check:** draw the route and the hard-standing on the site plan (A057).

### A106 · Universal accessibility
**Use:** every public building (Harmonised Guidelines 2021, RPwD Act 2016, NBC Part 3 Annex B).
**Do:** accessible route from gate → drop-off → entry → lifts → toilets → main spaces: 1.8 m paths (1.2 min), level or 1:20 max without rails, tactile paving at level changes/hazards, accessible parking 3.6 × 5.0 near the entry (≥ 1 per 25), lift car ≥ 1.1 × 2.0 with Braille/audio, accessible WC on every floor, signage contrast.
**Check:** trace the route on plans; no step without a ramp/lift alternative.

### A107 · Ramps, handrails, accessible toilets (details)
**Use:** detailing access elements.
**Do:** ramp 1:12 max, max rise 750 per flight / 9 m run, landings 1.5 × 1.5 at top/bottom/turns, width 1.2–1.8 m, handrails 760 + 900 both sides extending 300 beyond; accessible WC 2.0 × 2.2 preferred, WC seat 450–480 high, grab bars 600–750 high, basin 750–800 high knee space 700, door 900 clear outward/sliding, 1.5 m turning circle.
**Check:** draw the turning circle in each accessible toilet plan.

### A108 · Parking norms
**Use:** basements and surface parking.
**Do:** use the local DCR ratio (typical India: commercial/mall 1 ECS per 50–100 m² of floor area; office 1 per 75–100 m²; residential 1 ECS per unit (more for large units); hotel 1 per 2–3 rooms; hospital 1 per 2–4 beds; assembly 1 per 10–15 seats). ECS: car open 23 m², stilt 28 m², basement 32 m² incl. aisles; 2W = 0.25 ECS.
**Check:** parking table: required ECS, provided ECS per level.

### A109 · Sanitary fixture counts (NBC Part 9)
**Use:** every toilet block.
**Do:** use NBC Part 9 tables by occupancy (e.g. office: WC 1 per 25 persons, urinals 1 per 25 men up to ~50% of WCs; malls/assembly: per occupants with male:female split 50:50 or as brief; schools: 1 WC per 40 boys/25 girls). Provide 1 accessible WC per block; drinking water 1 per 100.
**Check:** fixture table per floor: required vs provided.

### A110 · Acoustics
**Use:** auditoria, cinemas, classrooms, apartments by roads, plant rooms.
**Do:** RT60: speech 0.7–1.0 s, cinema 0.5–0.8 s, music 1.5–2.0 s (Sabine RT = 0.161 V / A). Separation: party walls STC 50+, cinema to cinema STC 60+ (box-in-box, double 230 walls + air gap), plant rooms away from bedrooms/halls, sound lobbies at audi entries, NC 25–30 for cinemas.
**Check:** audi walls drawn as double with gap; RT calc on the schedules sheet.


<!-- ===== FILE: references/arch/arch_09_structure_services.md ===== -->

# Architecture skills 09 — Structure and building services (A111–A121)

Preliminary sizes for drawings only. Always add the note "Structure and services sizes are indicative — to be designed by the consultant."

### A111 · Structural system selection
**Use:** choosing the frame.
**Do:** RCC frame (beam-slab) for most up to ~G+15 with 6–9 m spans; flat slab / PT slab for flexible ceilings 8–12 m; steel frame / composite for fast or long spans; load-bearing masonry ≤ G+2 small spans; shear-wall core + frame for > G+10; space frame / truss / portal for 20–60 m halls.
**Check:** the system appears consistently in the column plan, sections and 3D.

### A112 · Preliminary member sizing
**Use:** drawing columns, beams, slabs at the right size.
**Do:** slab: one-way span/28, two-way span/32–35, flat slab span/30 (min 200 mall). Beam depth span/12 (simply supported) to span/15 (continuous), width 230–450. Column (RCC): ≈ √(floors × tributary area × 12 kN/m² ÷ (0.4 × fck)) — e.g. G+4, 9 × 9 m, M30 → ~600–750 mm square; user's mall default 900–1000. Steel beam span/20.
**Check:** use dimensions_standards §3 values; state assumptions.

### A113 · Long-span structures
**Use:** halls, cinemas, atria roofs, sports, warehouses.
**Do:** depth ratios: steel truss span/10–15, space frame span/20–30, PT beam span/20–25, portal frame rafter span/35–40, glulam span/17, cable/tensile membranes for canopies. Transfer girder where columns stop: depth span/8–10.
**Check:** columns under the hall stop on transfer girders shown in section.

### A114 · Seismic and lateral planning
**Use:** every multi-storey building (IS 1893; India zones II–V).
**Do:** regular plans (avoid re-entrant corners > 15 % — separate with seismic joints), no soft storey (stilt floors need stiffer columns/shear walls), symmetrical cores, no floating columns in zones IV–V, short-column effect at partial-height infill.
**Check:** irregularities named and solved (joint, walls, bracing).

### A115 · Foundation selection
**Use:** sections and basement planning.
**Do:** isolated footings (good SBC, no basement), combined/strip (close columns, walls), raft (poor SBC / basement / high water table, 600–1200 thick), pile + pile cap (very poor soil, high loads). Footing depth ≥ 1.2–1.5 m below NGL.
**Check:** the chosen type is drawn in the section (A073).

### A116 · Plumbing and drainage
**Use:** services sheet 1.
**Do:** water: UG tank (domestic + fire), pump room, OH tank (1/3 daily demand), risers in shafts beside toilets; demand 45 l/p/day office, 135 residential, 15 mall visitors. Drainage: two-pipe system — soil stack 100, waste 75, vent 75, floor traps, IC chambers every 30 m / direction change, slope 1:40 (100 mm) to 1:60 (150 mm), STP if no sewer, grease traps for kitchens.
**Check:** every fixture group has supply + soil line to a shaft; shafts stack.

### A117 · Fire-fighting systems
**Use:** services sheet 1.
**Do:** sprinklers 3 m grid (12 m²/head ordinary hazard), wet riser 150 Ø in the fire shaft with landing valves at each floor, hose reels 30 m coverage, yard hydrants, fire pumps (main + jockey + diesel) in B1, fire tanks per NBC, fire alarm + detectors, PA, extinguishers, exit signage, fire control room.
**Check:** a legend + "indicative" note; risers in the shafts next to protected stairs.

### A118 · HVAC
**Use:** services sheet 2.
**Do:** loads: retail 1 TR/25–30 m², office 1 TR/20–25 m², cinema 1 TR/18 m² (or 1 TR per 10 seats), residential split units. Systems: split / VRV (small), chilled water + AHUs (malls, hospitals); AHU room ~3 % of served area beside a shaft; supply/return ducts double line, diffusers 3–4 m c/c; chiller plant in basement/roof; cooling towers on roof (downwind); fresh air + exhaust shafts; kitchen and toilet exhaust separate.
**Check:** ducts clear beams in section (show services zone 0.9–1.2 m).

### A119 · Electrical and ELV
**Use:** services sheet 2.
**Do:** HT yard + transformer (outdoor, near road), LT panel room (B1/GF), DG set (acoustic enclosure, exhaust up), electrical risers next to stairs, DB per tenancy/floor, cable trays 300–600, lighting grid (offices ~ 300–500 lux, retail 500–750, corridors 100–150), emergency lighting + exit signs, ELV (CCTV, BMS, data), lightning protection, solar.
**Check:** electrical shaft separate from wet shafts.

### A120 · Vertical transport (lift traffic)
**Use:** counting lifts.
**Do:** office: handling capacity 12–15 % of population in 5 min, interval ≤ 30–40 s; residential: 1 lift per 60–90 flats (min 2 over G+4, one stretcher size); mall: 1 passenger lift per 1500–2000 m² + escalator pair per atrium; hotel 1 per 60–80 rooms; hospital bed lifts 1 per 100 beds. Machine-room-less (MRL) default.
**Check:** lift count noted in the core schedule.

### A121 · Water, rainwater harvesting, STP and solid waste
**Use:** sustainability and services sheets.
**Do:** RWH: roof area × rainfall × 0.8 runoff → recharge pits/tanks (local rules often mandatory > 100 m² plots); STP for > 10–20 KLD sewage, recycled water for flushing/landscape; dual plumbing; SWM Rules 2016: wet/dry/recyclable rooms, organic waste converter for bulk generators, refuse pick-up separate from goods docks.
**Check:** RWH pits and STP on the site plan.


<!-- ===== FILE: references/arch/arch_10_climate_envelope_urban.md ===== -->

# Architecture skills 10 — Climate, envelope, landscape and urban design (A122–A129)

### A122 · Passive design by climate zone (India)
**Use:** after A014, to turn climate into design moves.
**Do:** hot-dry: compact, courtyards, thick walls/thermal mass, small openings, jaali, evaporative cooling, light colours. Warm-humid: elongated thin plans, cross-ventilation, large shaded openings, raised floors, light construction, big overhangs. Composite: seasonal — shading + mass + operable openings, courtyards. Temperate: moderate shading, cross-ventilation. Cold: compact, south glazing, insulation, airtight, sunspaces.
**Check:** list 5 strategies and the sheet where each appears.

### A123 · Daylighting
**Use:** deep plans, classrooms, offices, galleries.
**Do:** window-to-wall ratio 20–40 % (ECBC limits WWR ≤ 40 % for compliance path), daylight factor 2–5 %, light shelves, clerestories, skylights 3–5 % of roof area for roof-lit spaces, north light for studios, avoid direct sun on tasks. Simulate in Blender (B086) or Ladybug/Climate Studio if asked.
**Check:** each room's window area ≥ 1/10 floor area (A043).

### A124 · Natural ventilation
**Use:** non-AC or mixed-mode buildings, corridors, basements.
**Do:** cross-vent depth ≤ 5 × ceiling height, single-sided ≤ 2 × height, inlet:outlet 1:1.25, stack ventilation via atria/shafts (height drives flow), wind towers, courtyards; basements: 12 ACH mechanical or openings ≥ 2.5 % of floor area (check local rule).
**Check:** arrows of air flow drawn on the climate section.

### A125 · Shading devices
**Use:** every façade that gets sun.
**Do:** S facade: horizontal overhang depth = window height ÷ tan(solar altitude profile angle) at noon of the hottest month (India south: ~0.3–0.6 × window height). E/W: vertical fins or egg-crate, movable louvres, deep reveals, jaali, planted screens. Compute with the sun path from A015.
**Check:** shading on elevations (A077) and in the Blender model with a sun study (B080).

### A126 · Envelope and materials (ECBC)
**Use:** wall/roof/glazing specification.
**Do:** ECBC 2017 targets (composite/hot-dry, typical): roof U ≤ 0.33 W/m²K, opaque wall U ≤ 0.40, glazing SHGC ≤ 0.25–0.27 (non-north), U ≤ 3.0; cool roof SRI ≥ 0.6 reflectance; AAC blocks, fly-ash bricks, rat-trap bond, insulated roofs, low-E DGU on W. Local materials (laterite, stone, bamboo) where climate/concept fits.
**Check:** a material + U-value table on the sustainability sheet.

### A127 · Green rating (GRIHA / IGBC / LEED)
**Use:** when the brief asks for sustainability.
**Do:** list the 10–15 credits you target: site preservation, RWH, low-flow fixtures (≥ 30–40 % water saving), STP reuse, solar PV (% of load), daylight, ECBC compliance, local/low-embodied materials, construction waste, accessibility, EV charging. Mark them on drawings.
**Check:** a credit checklist with "where shown".

### A128 · Landscape and hardscape
**Use:** site plans, ground floor landscape, Blender landscape.
**Do:** soft: native trees (A019), shade canopy over parking/paths (≥ 40–60 %), lawns limited (water), bioswales, rain gardens, green roofs; hard: permeable paving, plaza levels, steps (R 150 T 300–400 outdoor), ramps 1:12, benches every 30–50 m, lighting bollards 3–4 m c/c, signage, drop-off canopies. Planting pits 1.2 × 1.2 × 1.2 m; tree spacing by canopy (6–10 m).
**Check:** landscape plan matches the Blender landscape (B067).

### A129 · Urban design (streets, plazas, blocks)
**Use:** campuses, townships, large sites, TOD.
**Do:** block size 80–150 m for walkability; street sections with footpath ≥ 1.8–2.5 m, cycle track 2.0 m, carriageway lanes 3.0–3.5 m, tree verge; plazas ≥ 15 m wide, 1 seat per 3 m of edge, 40–60 % tree canopy; active frontage; parks within 400 m walking; density in FAR and DU/ha.
**Check:** street sections drawn at 1:100 with the site section (A075).


<!-- ===== FILE: references/arch/arch_11_documentation_qa.md ===== -->

# Architecture skills 11 — Documentation, schedules and QA (A130–A136)

### A130 · Schedules (door, window, finish, column)
**Use:** every final set.
**Do:** door: tag, size W × H, type (flush, glazed, fire 2 h, roller shutter), material, frame, hardware, qty per floor. Window: tag, W × H, sill, type (casement, sliding, fixed, ventilator), glass, qty. Finish: room, floor, skirting, wall, ceiling (height). Column: tag, size, grid, floors. Generate from the drawn tags (count by script, never by hand).
**Check:** tags on plans = rows in schedules (scripted count).

### A131 · Area statement
**Use:** every set (and the user's NBCS xlsx workbook — see SKILL.md).
**Do:** per floor: carpet, built-up (incl. walls), FAR area (excl. exempt: parking, services, staircases as per local DCR), ground coverage, totals vs permissible; programme vs drawn (± %), efficiency (A003).
**Check:** drawn areas computed from the CAD polygons, not typed.

### A132 · Quick cost estimate / BOQ outline
**Use:** when asked for cost or feasibility.
**Do:** plinth-area rate × BUA by category (basement, superstructure, façade premium, services 25–35 % of civil for AC buildings, landscape, external works, contingency 5–10 %); quote the rate source (CPWD PAR, local SOR) and year; BOQ outline by trade if needed.
**Check:** say it is a ± 20–25 % concept estimate.

### A133 · Diagrams for the jury
**Use:** concept and analysis boards.
**Do:** concept diagram, form-generation steps (A038), zoning (colour), circulation (flows A008), structure (exploded grid), services (vertical shafts), climate (sun/wind arrows on section), sustainability, fire-escape diagram. Clean vector style, one colour per system, consistent legend.
**Check:** each diagram answers one question in its title.

### A134 · Self-jury (pre-review)
**Use:** before every submission or jury (mandatory for the user).
**Do:** walk through as a juror: brief fulfilled? site response? zoning logic? circulation + egress (NBC numbers)? structure stacking? services shafts? sections match plans (A079)? elevations match plans? 3D matches drawings? labels, scales, north, title blocks? Score 1–5 per item; list the top 10 likely questions + answers.
**Check:** fix every item scoring ≤ 3 before handing over.

### A135 · Presentation narrative and storyboard
**Use:** planning the boards / slide deck.
**Do:** story: context → problem → research (site, literature) → concept → form → plans → sections → elevations → details/services → 3D → conclusion. 1 idea per board; hero render on the first board; drawings at true scale.
**Check:** the sheet order (A140) follows the story.

### A136 · Drawing QA automation
**Use:** any CAD output before handing over.
**Do:** script checks on the DXF: entities on layer 0, duplicate overlapping entities, unclosed poché polylines, text overlaps (bbox), dims whose measurement ≠ override, empty layers, blocks missing, objects far from the drawing extents (stray points).
**Check:** zero errors or each exception explained.


<!-- ===== FILE: references/arch/arch_12_sheet_composition.md ===== -->

# Architecture skills 12 — Sheet composition and sheet builder (A137–A150)

Two kinds of sheets: **technical** (drawing sheets at true scale, title block, AutoCAD layouts) and **presentation** (jury boards mixing drawings, diagrams, renders, text). The builder script `scripts/sheet_builder.py` makes either from a JSON spec (A148).

### A137 · Sheet sizes and scale fit
**Use:** before placing any drawing.
**Do:** ISO sizes (mm): A0 1189 × 841, A1 841 × 594, A2 594 × 420, A3 420 × 297. Drawable area = sheet − margins (A138) − title block. Fit test: drawing extent (m) × 1000 ÷ scale ≤ drawable size (mm). Example: 120 m long plan at 1:200 → 600 mm → fits A1 (≈ 800 mm drawable) but not A2. Scales: site 1:500/1:1000, plans 1:100/1:200, sections/elevations same scale as plans, details 1:20/1:50/1:5.
**Check:** never "scale to fit" a technical drawing; pick a standard scale and a sheet that fits it.

### A138 · Sheet grid and margins
**Use:** layout of every sheet.
**Do:** margins: 20 mm left (binding) + 10 mm others (A0/A1), 15 + 10 (A2/A3). Border line 0.5–0.7 mm. Presentation boards: 12-column grid with 10–15 mm gutters (A1 landscape: columns ≈ 55 mm), baseline grid 5 mm. Align every drawing edge, title and text block to the grid.
**Check:** no element closer than 10 mm to the border; equal gutters.

### A139 · Title block
**Use:** every technical sheet.
**Do:** right side strip (A0/A1: 180–190 mm wide) or bottom-right box: project name, client/institution, sheet title, sheet number, scale(s), date, drawn/checked by, revision table (rev, date, description), north point, key plan, notes, legend, firm/student name + roll no. Use one block with attributes so all sheets update together.
**Check:** sheet number and title in the block = drawing register (A146).

### A140 · Reading order and hierarchy
**Use:** planning a board or a sheet with several drawings.
**Do:** reading order left → right, top → bottom; the hero element (largest drawing or render) top-left or centre; secondary drawings smaller; text in narrow columns (≤ 60–70 characters per line). Max 3 visual levels: hero, supporting, notes. Leave 25–35 % white space on presentation boards.
**Check:** a viewer can say what the board is about in 5 seconds.

### A141 · Plan–section–elevation alignment on sheets
**Use:** whenever a sheet carries plans with sections/elevations.
**Do:** same scale; elevations/sections placed so their grid lines align with the plan above (orthographic projection); levels aligned horizontally across adjacent sections; section titles under each drawing ("SECTION A–A, 1:100"); section cut tags on the plan point to the sheet number where the section is drawn.
**Check:** draw a vertical line from a plan grid line — it hits the same grid in the section.

### A142 · Line weights and plot styles
**Use:** every plot/PDF.
**Do:** CTB by colour (or STB): cut walls 0.50–0.70, columns 0.50, doors/windows 0.25, furniture 0.13–0.18, dims/text 0.18, grid 0.13 chain, hidden 0.18 dashed, hatch 0.09–0.13 or solid, border 0.70. Screened grey (50–70 %) for context and furniture on presentation plans.
**Check:** plot a test A3 PDF and zoom to 100 %: cut ≠ beyond is obvious.

### A143 · Typography and text heights
**Use:** all text on sheets.
**Do:** plotted heights: notes 2.0–2.5 mm, room names 2.5–3.5, drawing titles 5–7, sheet title 8–12, board headings 20–40 (A1). Model-space text height = plotted height × scale (1:100 → 2.5 mm = 0.25 m in a metre drawing). Max 2 typefaces (one sans for labels, one for headings); left-aligned blocks.
**Check:** no text under 2 mm plotted; no overlaps (A136).

### A144 · Colour, renders and diagrams on boards
**Use:** presentation boards.
**Do:** one restrained palette (2–3 colours + greys) consistent with zoning colours (A035); renders full-bleed or on the grid with equal margins; diagrams in the same line weight and colour logic; 300 dpi images at print size (A1 render width ≈ 7000 px for full width).
**Check:** colours mean the same thing on every board.

### A145 · North point, scale bar, legend, key plan
**Use:** every plan/site sheet.
**Do:** north arrow on every plan (same orientation on all sheets), graphic scale bar (survives re-scaling), legend for hatches/symbols/services, key plan showing which part/floor is on the sheet with the section lines.
**Check:** north matches the site plan.

### A146 · Sheet numbering and drawing register
**Use:** sets of more than 3 sheets.
**Do:** prefix by type: A-000 cover/index, A-100 site, A-200 plans, A-300 sections, A-400 elevations, A-500 details, A-600 schedules, S- structure, P- plumbing, F- fire, M- HVAC, E- electrical, V- 3D/renders. Register table: number, title, scale, size, revision, date.
**Check:** every cross-reference (section tag, detail bubble) points to an existing sheet number.

### A147 · AutoCAD layouts and viewports
**Use:** producing technical sheets inside the user's DWG.
**Do:** one layout per sheet; insert the title block in paper space at 1:1 (mm); MVIEW viewports on a no-plot layer (Defpoints or `-VPORT`), set standard scale (e.g. 1:100 in a metre drawing → `ZOOM 10XP`; in mm drawing `ZOOM 1/100XP`), lock display, freeze layers per viewport (VPLAYER) for clean sheets, annotative text/dims if used. Page setup: plotter "DWG To PDF.pc3", paper size, CTB, plot area layout, 1:1. COM: `doc.Layouts.Add`, `PaperSpace.AddPViewport(center, w, h)`, `vp.CustomScale`, `vp.DisplayLocked = True`.
**Check:** plot preview of each layout; viewport scale shown in the title block.

### A148 · Sheet builder script
**Use:** generating sheet frames + layouts automatically (technical or presentation).
**Do:** write a JSON spec (`sheet_spec.json`: size, orientation, margins, title block fields, list of items with type plan/section/image/text/diagram, scale, source DXF + window or image path, grid slot) and run `python scripts/sheet_builder.py sheet_spec.json --out sheets.dxf --preview sheets.png`. It checks fit for each item at its scale (A137), places items on the grid (A138) row by row in reading order, draws border + title block + scale/north labels, copies DXF geometry at true scale into the frame and writes a PNG preview. Insert the DXF into a COPY of the user's DWG (same pipeline as sections), or use the frames as paper-space templates.
**Check:** script prints "FIT OK" per item or the smallest sheet/scale that fits; read the preview before inserting.

### A149 · PDF export and plotting
**Use:** final output.
**Do:** batch plot (PUBLISH) all layouts to a multi-page PDF; fonts embedded; vector drawings; renders 300 dpi; file name `<PROJECT>_<SHEETNO>_<REV>.pdf`; check A3 reduced prints are still legible (scale bar!).
**Check:** open the PDF and look at each page before sending.

### A150 · Jury / portfolio board composition
**Use:** final jury boards and portfolio pages.
**Do:** board sequence (A135), same title band on each board (project name, board number, concept line), hero render on board 1, plans/sections at true scale with key plan, analysis diagrams in a band, short captions (≤ 30 words), consistent margins. Portfolio: 1 project = 4–8 spreads, one dominant image per spread.
**Check:** print/preview at 25 % size — the hierarchy still reads.


<!-- ===== FILE: references/arch/arch_13_construction_materials.md ===== -->

# Architecture skills 13 — Building construction and materials (A151–A166)

Indian practice (IS codes, CPWD specifications) with Ching (*Building Construction Illustrated*) and Allen & Iano logic. Values are defaults for drawings and studio; confirm with the structural engineer, CPWD specs and the IS code before construction.

### A151 · Material selection and properties
**Use:** choosing materials for structure, envelope, finishes.
**Do:** compare by strength, density, thermal conductivity/mass, durability (monsoon, salt air), fire rating, embodied carbon, cost, local availability, maintenance. Common: RCC (M20 min for RCC, M25+ moderate exposure — IS 456), structural steel (E250/E350), burnt brick (≥ 3.5 N/mm²), fly-ash brick, AAC (light, insulating, 3–4.5 N/mm²), CSEB, stone (granite, basalt, sandstone, laterite), timber (teak, sal, engineered), bamboo, glass (float, toughened, laminated, DGU, low-E), aluminium, GI.
**Check:** a material schedule with reason per material (A126 U-values, T016).

### A152 · Brick masonry and bonds
**Use:** load-bearing and infill brick walls.
**Do:** sizes: conventional ≈ 230 × 110 × 75 mm, modular 190 × 90 × 90 (nominal 200 × 100 × 100); joints 10 mm; mortar 1:6 cement-sand (1:4 for half-brick/ thin walls). Bonds: English (alternate header/stretcher courses, strongest), Flemish (alternate in each course, better look), stretcher (half-brick partitions), rat-trap (bricks on edge with cavity, ~25 % saving, insulating — Baker). Reinforce half-brick walls with hoop iron/ mesh every 3–4 courses; lintel over openings with 150 mm bearing.
**Check:** wall thickness and bond named on the wall section.

### A153 · Stone, block and AAC masonry
**Use:** stone and block walls.
**Do:** random rubble, coursed rubble, ashlar (dressed); laterite blocks in Goa/Konkan (~400 × 200 × 200 mm); concrete blocks (solid/hollow 400 × 200 × 200); AAC 600 × 200 × 100–300 with thin-bed adhesive, needs RCC bands and plaster mesh at joints with RCC; keep stone walls ≥ 300–450 mm for stability.
**Check:** block size + mortar/adhesive + bands noted.

### A154 · Foundations (construction)
**Use:** detailing foundations (type choice in A115).
**Do:** sequence: excavation → PCC 1:4:8 100–150 mm → footing (isolated/combined/raft/pile cap) → column/pedestal → plinth beam (230 × 300–450) → DPC → plinth filling (compacted murum/sand) → PCC under floor. Anti-termite treatment. Minimum depth ≥ 1.2–1.5 m below NGL or to firm strata; stepped footings on slopes.
**Check:** foundation detail 1:20 with all layers (A078).

### A155 · RCC elements and reinforcement basics
**Use:** drawing/understanding RCC slabs, beams, columns.
**Do:** nominal cover (IS 456): mild 20 mm, moderate 30, severe 45, very severe 50, extreme 75; columns ≥ 40 mm, footings ≥ 50 mm. Slab: main bars + distribution bars; beams: top/bottom bars + stirrups closer near supports; columns: ≥ 4 bars (≥ 12 mm) + ties; lap lengths, development length; construction joints at low-shear zones; ductile detailing in seismic zones (IS 13920).
**Check:** architect's drawings match the structural drawings (sizes, levels, openings, sunk slabs).

### A156 · Damp-proofing and waterproofing
**Use:** plinths, basements, roofs, wet areas.
**Do:** DPC at plinth: 40 mm CC 1:2:4 with waterproofing compound (or bitumen layer); basements: external tanking membrane (APP/SBS bitumen or HDPE) + protection board + drainage, or crystalline admixture + waterstops at joints; terraces: slope 1:100 screed/brick-bat coba + membrane + protection screed + tiles, upturns 300 mm, rounded coves, RWP outlets with grating; wet areas: membrane coating up 300 mm on walls (1.8–2.1 m in showers), sunk/no-sunk slabs.
**Check:** every roof, basement and wet-area detail shows the waterproofing layer and its upturns.

### A157 · Roofs: flat, sloping, trusses, green roofs
**Use:** roof design and detailing.
**Do:** flat RCC with insulation (XPS/PUF) + waterproofing + cool-roof finish (SRI); sloping: Mangalore/clay tiles on battens/purlins (pitch 25–35°), metal sheet/sandwich panels (min slope ~5–10°), timber or steel trusses (king post ≤ ~8 m, queen post ≤ ~12 m; steel Pratt/Howe/Fink for longer), portal frames for sheds (A113); green roofs: root barrier + drainage board + filter + soil 100–1000 mm + plants, load 1.5–10 kN/m².
**Check:** roof section shows slope, layers, gutters/RWPs, parapet/eaves.

### A158 · Stair construction details
**Use:** 1:20 stair details.
**Do:** RCC waist-slab stair (waist 125–200 mm), dog-legged/open-well/quarter-turn; nosing 20–25 mm, anti-skid strips, tread finish (granite/kota/tile), riser finish; handrail 900–1000 mm (Ø 40–50 mm, 50 mm from wall), balusters ≤ 100–150 mm clear spacing; steel stairs with stringers; landings; fire stairs per A102.
**Check:** detail shows waist, finishes, nosing, rail fixing and headroom.

### A159 · Doors and windows (joinery)
**Use:** door/window details and schedules (A130).
**Do:** door frames timber 100 × 60 mm / pressed steel / aluminium; shutters: flush 35 mm, panelled, glazed, fire-rated (with certified frame and closer), rolling shutters; windows: aluminium/uPVC sliding or casement, steel, timber; glazing per A050 + safety glass in doors and low windows; hardware: hinges, locks, closers, panic bars (assembly); sill and drip details; mosquito mesh.
**Check:** schedule tags = plan tags; typical door and window details drawn.

### A160 · Flooring
**Use:** finishes schedule, floor details.
**Do:** base: PCC/RCC + screed 40–50 mm; finishes: vitrified tiles (600 × 600–1200), kota/granite/marble, IPS/terrazzo, epoxy (industrial, parking), wooden/laminate on underlay, vinyl (healthcare); skirting 100 mm; movement joints in large tiled areas (~every 6–8 m and at structural joints); slopes in wet areas to traps.
**Check:** finish schedule + flooring pattern plan for key areas.

### A161 · Plaster, paint and wall finishes
**Use:** finishes schedule, façades.
**Do:** internal plaster 12 mm 1:6, external 18–20 mm in two coats (1:4 base + finish) with waterproof additive, ceiling 6 mm 1:3; gypsum plaster for interiors; chicken mesh at RCC–masonry junctions; paint: putty + primer + 2 coats (emulsion inside; exterior weatherproof acrylic/texture outside); exposed finishes: fair-faced concrete (sealer), exposed brick (water repellent), cladding (A163).
**Check:** façade finishes chosen for the monsoon (no cracking/staining details).

### A162 · False ceilings and dry partitions
**Use:** interiors, services coordination.
**Do:** gypsum board ceilings on GI framing, grid ceilings 600 × 600 (mineral fibre/metal), metal linear, open-cell; plenum depth from services (A118: 600–1200 mm); access panels at valves/dampers; drywall partitions: GI studs at 600 c/c, 12.5 mm boards each side, insulation for acoustics, fire-rated boards for compartments; RCP coordination (A170).
**Check:** ceiling height = FFL + 3.0 (toilets 2.7) clears ducts and beams in section.

### A163 · Curtain walls and façade cladding systems
**Use:** commercial façades.
**Do:** curtain wall: stick, unitised (factory-made, fast, high-rise), semi-unitised, structural glazing, point-fixed (spider) glass; DGU (e.g. 6-12-6) with low-E for heat; slab-edge fire stopping and spandrel; cladding: ACP (fire-retardant core required — no PE cores on high-rise), stone dry cladding with stainless anchors, terracotta rainscreen, HPL, GRC panels, metal mesh; mock-up and water test.
**Check:** typical façade section with brackets, fire stop and drainage.

### A164 · Steel construction and connections
**Use:** steel buildings, sheds, canopies, long spans.
**Do:** sections (ISMB, ISHB, tubes RHS/SHS/CHS), built-up girders, trusses; connections: shop-welded/site-bolted, shear (simple) vs moment (rigid), base plates with anchor bolts and grout; bracing for stability; corrosion protection (primer + paint, galvanising); fire protection (intumescent paint, boards, encasement) to the required rating.
**Check:** typical connection and base-plate details; fire protection noted.

### A165 · Precast, prefabricated and modular construction
**Use:** fast, repetitive, mass housing, metabolism capsules (T152).
**Do:** precast columns/beams/hollow-core slabs, precast façade panels, 3D volumetric modules, light-gauge steel framing (LGSF), monolithic aluminium formwork (tunnel/"Mivan" style) for mass housing, GFRG panels; design to transport limits (≈ 2.5–3.5 m width, crane capacity), joints, tolerances, lifting points; standardise modules (T111).
**Check:** module dimensions, joint details and erection sequence drawn.

### A166 · Alternative and low-cost technologies
**Use:** affordable, sustainable, rural or Baker-style projects (T093, T146).
**Do:** rat-trap bond, filler slab (clay pots/tiles in slab tension zone, ~15–25 % less concrete and steel), brick jaali walls, corbelled/arched openings instead of RCC lintels, CSEB (≈ 290 × 140 × 90, stabilised with 5–8 % cement), rammed earth, bamboo (treated, joints), lime mortar/plaster, ferrocement, stabilised mud plaster, recycled materials; show cost and embodied-energy comparison.
**Check:** comparison table (cost, energy, time) against conventional construction.


<!-- ===== FILE: references/arch/arch_14_working_drawings_interiors.md ===== -->

# Architecture skills 14 — Working drawings, details and interiors (A167–A174)

### A167 · GFC working drawing set
**Use:** construction documents (stage after approvals).
**Do:** centre-line / setting-out plan (grid + coordinates), excavation & foundation plans (with structure), floor plans with all dimensions, levels, finishes, door/window tags; sections + wall sections (A078); elevations with materials; detail sheets: staircases, toilets, kitchen, lift pits, ramps, railings, waterproofing, façade, external works, signage; schedules (A130); coordination with structure and MEP drawings; revision clouds + register (A146). Stamp "GOOD FOR CONSTRUCTION" only after checks.
**Check:** a detail exists for every non-standard condition; cross-references point to sheets.

### A168 · Toilet and wet-area details
**Use:** toilets, bathrooms, kitchens, pantries.
**Do:** enlarged plan 1:20–1:50 with fixture positions dimensioned to centre lines, tile layout starting from the most visible corner (no slivers < ⅓ tile), floor slope 1:100 to traps, sunk or no-sunk slab with waterproofing (A156), dado to 2.1 m in wet zones, plumbing shaft with access, wall-hung fixtures + concealed cisterns, accessible toilet (A107), elevations of every wall with fixture heights (basin 800–850, WC 400–450, mirror, grab bars), ventilation (exhaust or window).
**Check:** plan + 4 wall elevations + section per toilet type.

### A169 · Kitchen design (residential and commercial)
**Use:** houses, apartments, hotels, F&B (A098).
**Do:** residential: work triangle (sink–hob–fridge) total 4–7.9 m, counter 850–900 high × 600 deep, 900–1200 clear between runs, layouts (L, U, galley, island), chimney/exhaust, gas point, utility/wash area; commercial: flow receiving → storage (dry/cold) → prep → cooking → pass → service, wash-up near return, hoods with fire suppression, grease traps, 2-hour separation where required.
**Check:** kitchen plan with triangle/flow arrows and services points.

### A170 · Lighting design and reflected ceiling plan (RCP)
**Use:** interiors, services sheet 2, night renders.
**Do:** illuminance targets (NBC Part 8 / IS 3646 typical): offices 300–500 lux, classrooms 300, retail 500–750, corridors/lobbies 100–150, residential living 150–300, parking 50–75; lumen method N = (E × A) ÷ (lamp lumens × UF × MF); layers: ambient, task, accent, decorative; colour temperature (2700–3000 K warm, 4000 K neutral); glare control (UGR); daylight integration with sensors. RCP: ceiling levels, fixtures, diffusers, sprinklers, detectors, access panels, coordinated on one drawing.
**Check:** RCP shows all ceiling-mounted items without clashes; lux calc for the main space.

### A171 · Interior design process and space planning
**Use:** interior projects and interior parts of building projects.
**Do:** brief → space planning (zoning, furniture layout, circulation 900–1200 mm) → concept/mood board (materials, colours, lighting — T015, T016) → design development (elevations of every wall, furniture details, RCP, flooring plan) → material specifications and samples → BOQ → execution drawings. Ergonomics from A004/Neufert.
**Check:** every wall of key rooms has an interior elevation.

### A172 · Wayfinding and signage
**Use:** malls, hospitals, campuses, transit, large offices.
**Do:** Lynch legibility (T114): landmarks, nodes and clear paths inside; sign hierarchy: identification, directional, informational, regulatory, emergency (exit signs NBC); placement at decision points, consistent typography and pictograms, colour coding by zone/floor, tactile/Braille for accessibility (A106), floor numbers at lift/stair lobbies.
**Check:** signage plan with sign types at each decision point.

### A173 · Specifications writing
**Use:** tender documents and BOQ.
**Do:** specification types: descriptive, performance, proprietary ("or equivalent"), reference (CPWD Specifications / IS codes); structure per item: material, workmanship, testing, measurement, mode of payment; keep specs consistent with drawings and BOQ (A180); list approved makes for key items.
**Check:** every BOQ item has a matching specification clause.

### A174 · Furniture and joinery details
**Use:** built-in furniture, reception counters, wardrobes, kitchens.
**Do:** carcass (18 mm ply/MDF/particle board with laminate/veneer), shutters, edge banding, hardware (hinges, channels, handles), dimensions from ergonomics (wardrobe 600 deep, counters 750/900/1050 high), details at 1:5–1:10 (sections through joints), material and finish schedule.
**Check:** plan, elevation and section for each custom unit.


<!-- ===== FILE: references/arch/arch_15_practice_management.md ===== -->

# Architecture skills 15 — Professional practice, management, BIM and research (A175–A186)

Indian practice. Rules change — always check the current Council of Architecture (COA) notifications, state/local bye-laws and the latest CPWD manuals before using numbers in real projects.

### A175 · Architects Act 1972 and COA professional conduct
**Use:** practice ethics, registration, title.
**Do:** only persons registered with the Council of Architecture may use the title "architect"; registration needs a recognised qualification; Architects (Professional Conduct) Regulations 1989: no supplanting another architect, no advertising beyond permitted forms, no fee undercutting below the prescribed scale, disclose conflicts, competitions only per COA guidelines; COA handles misconduct.
**Check:** professional decisions (fees, competitions, credits) respect the conduct regulations.

### A176 · Scope of services and project stages
**Use:** client agreements, studio timelines (T023).
**Do:** typical comprehensive services: (1) concept design with site analysis and brief, (2) preliminary/schematic design + estimate, (3) design development + approvals drawings, (4) working drawings/GFC + specs + tender documents, (5) tender assistance and contractor appointment, (6) periodic site supervision, (7) completion, as-built drawings and occupancy. Specialist consultants (structure, MEP, landscape, interiors, fire) are coordinated by the architect.
**Check:** each deliverable mapped to a stage in the work plan.

### A177 · Professional fees and agreements
**Use:** writing proposals.
**Do:** follow the COA scale of charges / conditions of engagement current at the time (fees as % of project cost for comprehensive services, or lump sum / time-based for partial services), paid stage-wise against deliverables; agreement covers scope, fees and stages, reimbursables, consultants, copyright of drawings (stays with the architect), termination, dispute resolution (arbitration), liability limits.
**Check:** proposal states the reference scale/notification and the stage-wise payment table.

### A178 · Building permission and NOCs
**Use:** approvals stage.
**Do:** submission (often online, e.g. state OBPS single-window): drawings per bye-law format, ownership/title documents, area statement (A131), structural stability certificate, NOCs as applicable — fire (high-rise and specified occupancies), Airports Authority height NOC (NOCAS) near airports, Environmental Clearance (EIA 2006: built-up area ≥ 20,000 m² for building/construction projects), heritage/NMA (A190), tree felling, pollution control board consent, traffic/highway access, lift and DG approvals; then commencement → plinth checking → completion/occupancy certificate.
**Check:** NOC list with trigger reason per project.

### A179 · Tendering and contracts
**Use:** tender stage.
**Do:** tender types: open, limited/selective, negotiated, two-bid (technical + financial), e-tendering (CPPP/state portals); contract types: item-rate (BOQ), percentage rate (on schedule of rates), lump sum, cost-plus, EPC/design-build; documents: NIT, instructions, general + special conditions (CPWD GCC / FIDIC), specifications, BOQ, drawings; EMD and performance guarantee per tender; comparative statement → recommendation → work order; variations, extensions, final bill.
**Check:** tender drawings and BOQ are consistent (A180).

### A180 · Estimation, rate analysis and BOQ
**Use:** cost at each stage.
**Do:** approximate: plinth-area rate, cubic-content rate, unit rate (per bed/seat/m²); detailed: quantities by centre-line or long-wall/short-wall method, units (earthwork m³, PCC/RCC m³, steel kg, masonry m³/m², plaster/paint/flooring m², doors nos/m²); rate analysis = materials + labour + tools & plant + water + contractor's overheads and profit (≈ 10–15 %); reference schedules: CPWD DSR / DAR or state SOR; abstract of cost with contingency (3–5 %) and GST.
**Check:** quantities traceable to drawings; rates cite the schedule and year.

### A181 · Project scheduling — Gantt, CPM, PERT
**Use:** construction planning, studio timelines.
**Do:** work breakdown structure → activities with durations and dependencies → network (CPM: critical path, float; PERT: optimistic/most-likely/pessimistic, te = (o + 4m + p) ÷ 6) → Gantt chart → resources; milestones (excavation, plinth, slabs, envelope closed, MEP, finishes, handover).
**Check:** critical path identified; schedule fits the client's date.

### A182 · Site supervision, quality and safety
**Use:** construction stage.
**Do:** periodic inspections, site instruction book, checklists (setting out, reinforcement before casting, cover blocks, shuttering, curing ≥ 7–14 days, waterproofing tests, MEP before ceilings), material tests (cube tests, slump, brick strength), measurement and certification of bills, snag lists, as-built drawings; safety: scaffolding, PPE, edge protection, fire on site (NBC Part 7).
**Check:** inspection checklist per stage.

### A183 · RERA and real estate basics
**Use:** residential/commercial projects for sale.
**Do:** Real Estate (Regulation and Development) Act 2016: projects above the threshold (land > 500 m² or > 8 units, states may lower) register before sale; carpet area = net usable floor area (excludes external walls, shafts, exclusive balcony/verandah, open terrace; includes internal partitions); 70 % of buyer funds in a separate account, withdrawals against architect/engineer/CA certificates of progress; disclosures (plans, approvals, timelines).
**Check:** area statements use RERA carpet area for saleable units.

### A184 · BIM execution (Revit, ArchiCAD, IFC)
**Use:** BIM projects, coordination, Revit route in SKILL.md.
**Do:** BIM execution plan: roles, software, naming, levels/grids from the level table (A044), LOD (100 concept → 200 schematic → 300 design development/GFC → 350 coordination → 400 fabrication → 500 as-built), worksharing, families/types, views and sheets from the model, clash detection (Navisworks/BIMcollab/Solibri), IFC exchange (IFC4) for consultants, COBie for facility management; Revit MCP if available (X017).
**Check:** model levels/grids = CAD; clash report resolved before GFC.

### A185 · Research methodology and thesis / dissertation
**Use:** dissertation, thesis report, research-based design.
**Do:** topic (problem + relevance + scope + limitations) → research questions → literature review (T101–T150, A026) → methods (case studies A025–A032, surveys/interviews A005, observation, measured drawings A187, simulations A195, mapping A194) → analysis → findings → design brief/inferences (A031) → design → conclusion; referencing style (APA/Chicago/Harvard) with page numbers; plagiarism-free writing; ethics for interviews (consent).
**Check:** every claim cites a source; methods match the questions.

### A186 · Portfolio, CV and internship readiness
**Use:** internship/job/higher-studies applications.
**Do:** portfolio 15–25 pages: 4–6 projects (best first), each with problem, concept (T025), process (iterations), drawings (plans, sections, details), renders, your role in team work; technical skills page (AutoCAD, Revit, Rhino, Blender, Lumion/Twinmotion, Adobe), hand sketches; PDF ≤ 10–20 MB; CV one page; COA internship requirements per current regulations.
**Check:** a reviewer understands each project in 30 seconds (A140 hierarchy).


<!-- ===== FILE: references/arch/arch_16_heritage_resilience_housing_tools.md ===== -->

# Architecture skills 16 — Heritage, disaster resilience, housing, analysis tools, representation (A187–A196)

### A187 · Measured drawing and documentation
**Use:** documenting historic/existing buildings (study tours, conservation, adaptive reuse).
**Do:** reconnaissance sketches → measured plan by triangulation/offsets from a baseline (tape, laser distance meter), levels with dumpy/laser level, elevations and sections, details 1:5–1:20, photo documentation with scale bar and north, condition mapping (cracks, dampness, vegetation, losses); digital: total station, photogrammetry (structure-from-motion), laser scanning → point cloud → CAD/BIM.
**Check:** plan closes (diagonals checked); condition map with legend.

### A188 · Conservation principles and charters
**Use:** any intervention in heritage.
**Do:** Venice Charter (1964: authenticity, distinguishable additions, no conjectural restoration), Burra Charter (ICOMOS Australia, latest 2013: cultural significance, do as much as necessary and as little as possible), Nara Document on Authenticity (1994: cultural diversity of authenticity), INTACH Charter (2004: Indian context, living heritage, traditional crafts). Degrees of intervention: maintenance, preservation, restoration, reconstruction, adaptation; principles: minimum intervention, reversibility, compatibility of materials (lime, not cement, on historic masonry), documentation.
**Check:** a statement of significance precedes any design.

### A189 · Adaptive reuse and old–new interventions
**Use:** reusing existing/heritage buildings (T162, Scarpa T076).
**Do:** assess structure and services; keep character-defining elements; insert new uses with a clear contrast in material/detail (glass, steel, timber) or a respectful analogy; reversible connections; upgrade fire safety, accessibility and services sensitively (A099–A110); plans colour-coded existing/retained, demolished, new.
**Check:** old–new colour code drawing and a reversibility note.

### A190 · Heritage regulations
**Use:** sites near monuments or in heritage zones.
**Do:** AMASR Act 1958 (amended 2010): around centrally protected monuments — prohibited area 100 m (no new construction), regulated area further 200 m (permission from the competent authority / National Monuments Authority with height and design limits); state-protected monuments and local heritage lists (e.g. Mumbai Heritage Regulations grades I/II/III) with heritage committee approval.
**Check:** distance from the nearest protected monument measured and stated on the site plan.

### A191 · Earthquake-resistant design (architect's role)
**Use:** all buildings, especially zones III–V.
**Do:** codes: IS 1893 (Part 1) 2016 (seismic loads), IS 4326 (earthquake-resistant construction), IS 13920 (ductile RCC detailing), IS 13828 (low-strength masonry), IS 13935 (repair and retrofit). Architect: regular, symmetrical plans; separation joints at re-entrant corners/height changes; no soft or weak storeys; continuous load paths; avoid heavy masses at top; masonry: seismic bands at plinth, lintel, roof, vertical bars at corners/jambs, openings away from corners, limited opening size; secure parapets, water tanks, ceilings and façade panels (non-structural elements).
**Check:** seismic zone noted; plan irregularities resolved (A114).

### A192 · Flood, cyclone, landslide and urban heat resilience
**Use:** coastal, riverine, hilly or hot urban sites.
**Do:** flood: plinth above HFL + freeboard (A017), stilts/wet-proofing of ground floors, services above flood level, permeable landscapes, retention ponds; cyclone/wind: IS 875 Part 3 wind loads, compact forms, hip roofs (25–40°), roof anchorage, shutters, avoid large overhangs on exposed coasts; landslide: avoid unstable slopes, retaining + drainage, slope stability study (IS 14496 guidance); heat: shading, cool roofs, green, evaporative cooling (A122); follow NDMA guidelines.
**Check:** hazard map + design responses listed for the site.

### A193 · Housing — EWS/LIG/affordable and incremental
**Use:** mass housing, PMAY projects, social housing studios.
**Do:** unit sizes per scheme (PMAY-Urban norms: EWS carpet up to ~30 m², LIG up to ~60 m² — check the current scheme guidelines), efficient cores, cross-ventilation, shared courts and lanes (Rewal T094, Correa T091), incremental expansion (Aravena T098, Doshi's Aranya T092), community facilities, livelihood spaces, low-cost technologies (A166), mass-construction systems (A165).
**Check:** unit plans with furniture; expansion strategy; density (DU/ha) vs local rules.

### A194 · GIS and data-driven site analysis
**Use:** large sites, urban design, McHarg overlays (T125).
**Do:** QGIS (free): base maps (OpenStreetMap, satellite), DEM for contours/slope/aspect (SRTM, Copernicus), hydrology/flood layers, land use, buildings, roads, points of interest, buffers/walking catchments (400–800 m), suitability overlay (weighted layers); export maps to the site analysis sheet; cite each data source and date.
**Check:** each map has legend, north, scale, source.

### A195 · Building performance simulation
**Use:** validating climate/sustainability claims (A122–A127, T161).
**Do:** tools: Ladybug Tools (sun, radiation, comfort, Honeybee → Radiance daylight, EnergyPlus energy), ClimateStudio, DesignBuilder/OpenStudio/EnergyPlus, eQUEST, IES-VE; CFD for ventilation (OpenFOAM, SimScale, Autodesk CFD); outputs: sun hours, radiation on façades, daylight autonomy (sDA/ASE), glare, EUI (kWh/m²·yr) vs ECBC baseline, comfort hours. State model assumptions; Blender (B086) is indicative only.
**Check:** results + assumptions table on the sustainability sheet.

### A196 · Hand representation: sketching, perspective, sciography, physical models
**Use:** studio sketches, juries, design development, exams.
**Do:** freehand sketching (line weight, contour, hatching for tone), orthographic projection, isometric/axonometric (30°/45°), perspective: one-point (interiors, streets), two-point (exteriors, horizon at 1.5–1.7 m eye level), three-point (towers) using vanishing points and measuring lines; sciography (shades and shadows: 45° convention in elevations, sun-angle shadows in plans); rendering techniques (pencil, ink, watercolour, markers); physical models: massing (foam, clay), sheet models (mountboard, ply), detail models, laser-cut, 3D printing; scale figures and site context.
**Check:** a hand-sketch sequence accompanies the concept (T029).


<!-- ===== FILE: references/theory/theory_01_design_principles.md ===== -->

# Theory skills 01 — Design principles: form, space and order (T001–T022)

The vocabulary every concept, critique and jury answer should use. Sources are summarised in our own words (Vitruvius; Ching, *Architecture: Form, Space & Order*; Rasmussen; Semper; Frampton; Pallasmaa; Norberg-Schulz; Rossi; Van Eyck/Hertzberger; Kahn). See the book entries T101–T150 for each source.

### T001 · Vitruvian triad — firmness, commodity, delight
**Use:** judging any design or defending it at a jury.
**Do:** check the three together: *firmitas* (structure stands, materials last — A111–A115), *utilitas* (programme works, circulation, egress — A001–A044, A099–A110), *venustas* (beauty: order, proportion, light, meaning — T010–T018). A strong scheme answers all three with the same move (e.g. a fin façade that shades, braces and gives rhythm).
**Check:** for the main design move, write one line each for firmness, commodity and delight.

### T002 · Primary elements of form
**Use:** describing and generating form.
**Do:** point (marks a position: column, obelisk, centre of a court) → line (extends: colonnade, wall edge, axis) → plane (defines: floor, wall, roof, overhead canopy) → volume (encloses: solid mass or void space). Read a building as these elements; design by deciding which dominates (e.g. a plane-dominated pavilion vs a mass-dominated brutalist block).
**Check:** the concept diagram names the dominant element.

### T003 · Properties and visual weight of form
**Use:** composing façades and massing.
**Do:** shape, size, colour, texture, position, orientation, visual inertia (stability). Regular forms read as stable and ordered; irregular forms as dynamic. Large dark rough masses read heavy (use low); light smooth thin elements read light (use high, e.g. levitating floors).
**Check:** the heaviest-looking part is where the structure really is heaviest, or the contrast is intended and explained.

### T004 · Transformation of form
**Use:** form generation diagrams (A038).
**Do:** dimensional (stretch, compress), subtractive (carve courts, cuts, recesses), additive (attach volumes: centralised, linear, radial, clustered, grid compositions); collisions of geometry (rotated grids, overlapping forms) to respond to site axes. Each step must have a reason (site, sun, view, programme).
**Check:** 4–6 steps, each labelled with its reason.

### T005 · Horizontal and vertical space-defining elements
**Use:** making space without full enclosure (plazas, under-crofts, atria, lobbies).
**Do:** horizontal: base plane, elevated plane (plinth, podium), depressed plane (sunken court), overhead plane (canopy, levitating slab). Vertical: single line (column), linear plane (wall), L-plane (corner), parallel planes (street, corridor), U-plane (bay, niche), four planes (closure). Degree of enclosure = degree of privacy.
**Check:** each public space in the plan names its defining elements.

### T006 · Openings and degree of enclosure
**Use:** placing windows, doors, gaps in walls.
**Do:** openings within planes (punched), at corners (dissolve the corner, lighten the volume), between planes (clerestory, slit, full-height gap). Openings at corners and edges weaken enclosure; centred openings keep it. Light and view through openings define the character of a room.
**Check:** opening type chosen per room for light, view, privacy and climate (A050, A122).

### T007 · Spatial relationships
**Use:** relating two spaces.
**Do:** space within a space (a pod inside an atrium), interlocking spaces (shared zone), adjacent spaces (separated by a wall, a column screen, a level change), spaces linked by a common space (corridor, court, hall).
**Check:** the key relationships of the programme are drawn as one of these four.

### T008 · Spatial organisations
**Use:** choosing the plan organisation (with the bubble diagram A007).
**Do:** centralised (dominant central space — mosque, atrium mall), linear (sequence — galleries, hostels), radial (central core + arms — prisons, some airports), clustered (proximity — villages, campuses), grid (module — offices, markets, structural freedom). Combine: e.g. grid structure + clustered programme + central atrium.
**Check:** say which organisation the plan uses and why it fits the programme.

### T009 · Circulation: approach, entrance, path
**Use:** planning movement and arrival.
**Do:** approach (frontal, oblique, spiral — oblique reveals the building gradually), entrance (flush, projected, recessed), path configuration (linear, radial, spiral, grid, network, composite), path–space relationship (passes by, passes through, terminates in), form of circulation space (enclosed corridor, open one side, open both sides). The sequence approach → threshold → path → destination is the experience.
**Check:** draw the arrival sequence as 4–6 eye-level frames (Cullen's serial vision, T115).

### T010 · Ordering principles
**Use:** giving order to complex programmes and façades.
**Do:** axis (strongest ordering line; terminate it), symmetry (bilateral or radial), hierarchy (one element dominates by size, shape or position), rhythm/repetition (regular, alternating, progressive — columns, fins, bays), datum (a line, plane or volume that gathers random parts — a long wall, a continuous roof, a grid), transformation (a type altered while keeping its identity).
**Check:** name at least 2 ordering principles visible in the plan and 2 in the elevation.

### T011 · Proportion systems
**Use:** setting dimensions of façades, rooms, openings, grids.
**Do:** golden section (1:1.618), regulating lines (diagonals parallel/perpendicular align openings — Le Corbusier), classical orders (column diameter as module), Renaissance ratios (1:1, 2:3, 3:4 — musical harmony, Palladio), Le Corbusier's Modulor (Fibonacci series from human height 1.83 m: red/blue series), Japanese ken (≈1.82 m, tatami 1:2), structural grid as proportion. Use one system consistently.
**Check:** overlay the regulating lines on the main elevation.

### T012 · Scale
**Use:** relating size to people and context.
**Do:** human scale (door, step, handrail, bench — elements people know), generic scale (relative to surroundings), intimate vs monumental scale. Big buildings need human-scale elements at the ground (canopies, colonnades, plinth details, signage zones).
**Check:** the eye-level render shows a human-scale layer at the first 4–6 m.

### T013 · Perception and Gestalt
**Use:** composing elevations and complex massing so they read clearly.
**Do:** figure–ground, proximity, similarity, continuity, closure, common fate; the eye groups similar elements and completes broken shapes. Use grouping to make a large façade read as few clear parts; use one exception to create emphasis.
**Check:** a 10 % thumbnail of the elevation reads as 2–4 clear parts.

### T014 · Light as a design material
**Use:** concept and section design (Kahn, Ando, Zumthor).
**Do:** decide the light per space: diffuse north light (studios, galleries), dramatic slot light (sacred, circulation), dappled light (jaali, trees), reflected light (light wells, white walls), top light (atria). Sun angles from A015; control glare (A123). Draw light in section with arrows.
**Check:** the section of each main space shows where its light comes from.

### T015 · Colour
**Use:** materials, interiors, wayfinding, presentation.
**Do:** hue, value, saturation; warm colours advance, cool recede; light values enlarge spaces; use colour to code zones/wayfinding (A035 colours on diagrams), keep material colours natural in renders; consider climate (light colours reflect heat, SRI).
**Check:** palette of 3–5 colours per project, documented.

### T016 · Materiality and texture
**Use:** façade and interior expression.
**Do:** material honesty (show what it is — Ruskin, brutalism), texture at the right viewing distance (coarse for far, fine for touch), weathering (how it ages in monsoon), local materials for climate/cost (laterite, stone, brick, bamboo). Tie each material to a reason.
**Check:** material board with reason per material (structure / climate / meaning / cost).

### T017 · Tectonics
**Use:** expressing structure and construction.
**Do:** Semper's four elements (hearth, roof, enclosure, mound/earthwork); stereotomic (heavy, massive, earthbound: plinths, masonry) vs tectonic (light, framed, assembled: steel, timber); express joints; Frampton's tectonic culture: poetics of construction. Decide which parts are stereotomic and which tectonic.
**Check:** section shows the stereotomic base and the tectonic upper parts if that is the concept.

### T018 · Phenomenology and the senses
**Use:** experiential concepts (Pallasmaa, Zumthor, Bachelard, Holl).
**Do:** design for touch (handrails, textures), sound (echo, quiet), smell (planting, materials), temperature (cool stone, shade), memory and atmosphere; sequence of experiences over time; shadows and depth instead of only visual image.
**Check:** describe one walk through the building with 5 senses.

### T019 · Place, genius loci and context
**Use:** site response (A013–A024).
**Do:** read the site's natural and built character (landform, sky, light, vegetation, edges, landmarks, local typologies); respond by continuing (fit), contrasting (with reason), or reinterpreting (critical regionalism T154). Lynch's paths, edges, districts, nodes, landmarks for urban context.
**Check:** 3 site features the design responds to, shown on the site plan.

### T020 · Typology and morphology
**Use:** choosing and transforming building types.
**Do:** type = recurring spatial structure (courtyard house, basilica, arcade street, haveli, chawl, mall dumbbell); morphology = how types form city fabric (block, street, plot). Start from a type, then transform it to the site/programme (Rossi: the city remembers through its types).
**Check:** name the base type and the transformation.

### T021 · Threshold, transition and the in-between
**Use:** entries, verandahs, edges between public and private (Van Eyck, Hertzberger).
**Do:** design in-between spaces: steps that are seats, porches, otlas, verandahs, colonnades, deep window seats, layered gateways; gradients of privacy (A036).
**Check:** every main entry has a threshold space with a function (wait, sit, shade).

### T022 · Served and servant spaces
**Use:** organising services and cores (Louis Kahn).
**Do:** separate main (served) spaces from support (servant) spaces — shafts, stairs, toilets, ducts — and give servant spaces their own zone/expression (towers, thick walls, service bands). This clarifies plan, structure and services together.
**Check:** plan diagram colours served vs servant; servant zones stack vertically (A042).


<!-- ===== FILE: references/theory/theory_02_concept_process.md ===== -->

# Theory skills 02 — Concept and design process: making concepts clear (T023–T034)

Use these every time a concept is formed, explained or defended. Rule: **a concept is clear only when it produces a specific plan move, section move, façade move and material choice** (T026).

### T023 · Design process models
**Use:** planning the studio/thesis timeline.
**Do:** analysis → synthesis → evaluation loop (repeated, not linear). Professional stages (COA scope of services, A176): concept → preliminary/schematic design → design development → approvals → working drawings (GFC) → tender → construction → completion. RIBA Plan of Work (0 strategic definition … 7 use) as an international equivalent. Map each studio deliverable to a stage.
**Check:** the stage summary says which stage the work is at.

### T024 · Concept generators (where ideas come from)
**Use:** starting a concept when the brief gives none.
**Do:** pick 1–2 drivers and go deep: (1) site/landform/views, (2) climate (Correa: form follows climate), (3) programme/activity/flow, (4) user and culture/ritual, (5) structure/tectonics, (6) material/craft, (7) history/typology of the place, (8) narrative/metaphor, (9) sustainability/resource, (10) urban role (gateway, node, edge). Concepts from the brief's themes (e.g. metabolism, biophilic, brutalism) use the playbooks T151–T166.
**Check:** the concept names its driver(s) explicitly.

### T025 · Writing the concept statement
**Use:** jury sheets, reports, first slide.
**Do:** 3 parts in ≤ 60 words: (1) the problem/opportunity from site + brief, (2) the idea (one image or principle), (3) how the building does it (2–3 moves). Avoid empty words ("iconic", "dynamic", "harmony") unless they map to a move. Add one diagram that explains it without words.
**Check:** someone who reads only the statement can predict the plan organisation.

### T026 · Concept → form translation matrix (mandatory)
**Use:** right after the concept is chosen; before zoning (A035).
**Do:** table with rows = concept principles (2–4) and columns = site plan, plan organisation (T008), section, façade, structure, material, landscape, interior. Fill every cell with a concrete move (e.g. "biophilic → section: stepped green terraces every floor; façade: planter fins on W; material: exposed timber soffits"). Empty cells = weak concept.
**Check:** ≥ 70 % of cells filled; the moves appear in the drawings (jury reviewer checks).

### T027 · Parti and diagram
**Use:** distilling the scheme.
**Do:** parti = the essential organising idea in one diagram (e.g. "two bars and a court", "a spine with pods", "a lifted plate over a landscape"). Diagram types: organisation, circulation, structure, environment, programme stack. Keep diagrams at one graphic style (A133, B111).
**Check:** the parti diagram matches the final plan.

### T028 · Metaphor, analogy and the four design types
**Use:** symbolic or narrative concepts.
**Do:** Geoffrey Broadbent's four ways designs are generated: pragmatic (materials/trial), typological (known types), analogical (from another domain — nature, objects, art), canonic (geometry, grids, proportion). Metaphors must become spatial or structural logic, not a literal shape (avoid "building shaped like a lotus" unless the form also works).
**Check:** the metaphor is explained by a plan/section move, not only by the silhouette.

### T029 · Iteration: sketches, massing and models
**Use:** developing the concept.
**Do:** 3+ quick options at each stage (A011, A034); thumbnail sketches, clay/block models (B011), sections early; test against sun/wind/programme; record why options were rejected (jury loves the "why").
**Check:** an iteration sheet with rejected options and reasons.

### T030 · Evaluating a concept
**Use:** before committing.
**Do:** score 1–5: clarity (explainable in one sentence), relevance (from site/brief), generativity (drives many decisions — T026), feasibility (structure, code, cost), experience (T018), sustainability, originality. < 3 on clarity or relevance → rethink.
**Check:** scores recorded with one line of evidence each.

### T031 · Architectural criticism — how to critique a building
**Use:** literature case studies (A027), juries, self-review.
**Do:** describe (facts, context) → analyse (organisation, order T010, structure, light, materials, circulation) → interpret (meaning, intention, relation to theory/movement) → judge (against its own intentions, users, context, Vitruvian triad T001). Separate taste from argument.
**Check:** each critique has evidence from drawings/photos.

### T032 · Defending the concept at the jury
**Use:** final presentation (with A134, A135).
**Do:** open with the problem and concept statement, show the T026 matrix as a diagram, walk through plan → section → façade showing each move, answer "why" with site/brief evidence, admit and explain trade-offs, use correct vocabulary (T001–T022, T034).
**Check:** rehearse answers to the 10 likely questions from the jury reviewer.

### T033 · Design thinking and user-centred design
**Use:** social, housing, healthcare, education projects.
**Do:** empathise (user interviews, observation — A005, A032), define (problem statement), ideate (many options), prototype (models, mock-ups), test (walk-throughs, simulations — egress A101, daylight A123). Participatory design for communities (Baker, Doshi, Aravena).
**Check:** at least one user insight visibly changed the design.

### T034 · Glossary of key terms (use them correctly)
**Use:** writing reports, captions, jury answers.
**Do:** *parti* organising idea · *poché* solid cut mass · *datum* ordering reference · *axis* ordering line · *enfilade* aligned doorways · *piano nobile* main raised floor · *pilotis* columns lifting a building · *brise-soleil* sun breaker · *jaali* perforated screen · *chhajja* projecting sunshade · *otla* raised entrance platform · *ghat* steps to water · *mandala* sacred grid · *cantilever* · *clerestory* high window · *atrium* multi-storey void · *colonnade/arcade* columns/arches in a row · *threshold* transition zone · *module* repeated unit · *grid* · *tectonic/stereotomic* (T017) · *served/servant* (T022) · *figure-ground* · *genius loci* (T019) · *typology* (T020) · *massing* · *fenestration* · *articulation* · *plinth* · *podium* · *setback* · *FAR/FSI* · *ground coverage* · *GFC* (good for construction) · *BOQ* · *LOD* (BIM detail level).
**Check:** no term used in a caption that you cannot define.


<!-- ===== FILE: references/theory/theory_03_world_history.md ===== -->

# Theory skills 03 — World history of architecture and movements (T035–T056)

Each entry: period, key ideas, signature buildings, and what to borrow for studio work today. Use in literature studies (A026), concept narratives (T024) and jury answers.

### T035 · Prehistoric, Mesopotamian and early settlements
**Use:** origins of shelter, settlement and monument.
**Do:** megaliths (Stonehenge: alignment with sun), Çatalhöyük (roof-access cluster houses), ziggurats (stepped artificial mountains, Ur). Borrow: orientation to sky events, terraces as public stages, clustered dwellings.
**Check:** used only where the concept is about origins, ritual or landform.

### T036 · Ancient Egypt
**Use:** axial sequences, monumentality, mass.
**Do:** pyramids (geometry, permanence), temple axis of pylon → court → hypostyle hall → sanctuary (Karnak, Luxor): progressive darkness, lowering roof, rising floor. Borrow: processional axis and light gradient for sacred/memorial programmes.
**Check:** the sequence diagram shows the gradient (light, height, privacy).

### T037 · Ancient Greece
**Use:** proportion, orders, siting.
**Do:** Doric, Ionic, Corinthian orders; optical refinements (entasis, curvature, column inclination — Parthenon); temples sited as objects in landscape (Acropolis approach is oblique); stoa (colonnaded public edge), agora, theatre (Epidaurus acoustics and sightlines).
**Check:** borrowed ideas named (e.g. stoa edge for a plaza), not copied ornament.

### T038 · Ancient Rome
**Use:** engineering of space, urban infrastructure.
**Do:** arch, vault, dome, concrete; Pantheon (oculus, perfect sphere inscribed); basilica, baths (thermae: sequence of hot/cold, large vaulted halls), forum, amphitheatre (Colosseum: radial circulation and vomitoria), aqueducts, cardo/decumanus city grid. Vitruvius writes the first surviving treatise (T101).
**Check:** for large assembly halls, compare your circulation with the Colosseum's radial vomitoria.

### T039 · Early Christian and Byzantine
**Use:** longitudinal vs central plans, domes on square bases.
**Do:** basilica (nave + aisles + apse: longitudinal procession), centralised martyria; Hagia Sophia (dome on pendentives, light ring at the dome base, floating effect).
**Check:** pendentive/central-dome logic noted when designing domed or atrium spaces.

### T040 · Islamic architecture
**Use:** courtyards, geometry, climate, light filtering.
**Do:** mosque types (hypostyle, four-iwan, central dome), courtyard (sahn) with ablution, geometric and muqarnas ornament, mashrabiya screens, gardens (chahar bagh — four-part paradise garden), wind catchers (badgir), thick walls. Indian continuation in T062.
**Check:** climatic devices (courts, screens, wind catchers) borrowed with their function, not as decoration.

### T041 · Romanesque
**Use:** massive masonry, rhythm of bays.
**Do:** thick walls, round arches, barrel and groin vaults, bay rhythm, westwork towers; pilgrimage churches with ambulatory circulation.
**Check:** use bay rhythm as an ordering principle (T010).

### T042 · Gothic
**Use:** structure as expression, light and height.
**Do:** pointed arch, ribbed vault, flying buttress move loads out and open walls to stained glass; skeleton structure → light (Chartres, Notre-Dame, Sainte-Chapelle). Viollet-le-Duc's rational reading of Gothic structure (T107).
**Check:** if you express structure, show the load path in section (T017).

### T043 · Renaissance
**Use:** proportion, perspective, centralised ideal.
**Do:** Brunelleschi (Florence dome, linear perspective, Ospedale degli Innocenti loggia), Alberti (T102: facade proportion, beauty as harmony), Bramante (Tempietto), Michelangelo, Palladio (T103: villas, harmonic ratios, temple-front porticos). Ideal city, symmetry, modules.
**Check:** use harmonic ratios consistently if you claim "proportion" (T011).

### T044 · Baroque and Rococo
**Use:** movement, drama, urban scenography.
**Do:** curved façades, oval plans, light from hidden sources (Borromini San Carlo, Bernini St Peter's colonnade embracing a piazza), axial avenues ending in monuments (Rome under Sixtus V, Versailles).
**Check:** if designing a plaza "embrace", check the colonnade geometry and scale.

### T045 · Neoclassicism, Enlightenment and Beaux-Arts
**Use:** composition, axes, civic buildings.
**Do:** return to Greek/Roman purity; Laugier's primitive hut (T104); visionary geometry (Boullée, Ledoux); Beaux-Arts composition: marche (procession), parti, poché, axes and cross-axes; Durand's typological grids.
**Check:** a civic project explains its axes and the termination of each.

### T046 · Industrial Revolution — iron, glass, engineering
**Use:** prefabrication, long spans, new materials.
**Do:** Crystal Palace (Paxton 1851: prefabricated modular iron + glass, built in months), train sheds, Eiffel Tower (1889), Bibliothèque Sainte-Geneviève (Labrouste: exposed iron inside masonry). Engineering leads form.
**Check:** prefab/modular concepts cite module, joint and assembly sequence (A165).

### T047 · Arts and Crafts and Art Nouveau
**Use:** craft, honesty, organic ornament.
**Do:** Ruskin and Morris (T105): handcraft, honesty of material; Red House; Art Nouveau (Horta, Gaudí, Mackintosh): organic lines, iron + glass, total design including furniture. Gaudí: catenary/structural models (Sagrada Família, Casa Batlló).
**Check:** craft concepts specify which crafts, where, made by whom.

### T048 · Chicago School and the skyscraper
**Use:** high-rise, frame, façade grid.
**Do:** steel frame, elevator, fireproofing; Chicago window; Sullivan's tripartite skyscraper (base, shaft, capital) and "form follows function" (T108); Home Insurance Building, Wainwright, Carson Pirie Scott.
**Check:** tall projects show base/middle/top logic or a reason to abandon it.

### T049 · De Stijl, Bauhaus and the Modern Movement
**Use:** functional planning, free plan, industrial materials.
**Do:** De Stijl (planes and primary colours, Rietveld Schröder House), Bauhaus (Gropius: art + craft + industry, Dessau building), Le Corbusier's five points (T110), Mies (free plan, less is more, Barcelona Pavilion), International Style (1932 MoMA show: volume not mass, regularity, no applied ornament), CIAM functional city.
**Check:** free-plan claims show the structure grid independent of walls.

### T050 · Organic and Scandinavian modern
**Use:** nature, human comfort, regional materials.
**Do:** Wright's organic architecture (T069: prairie houses, Fallingwater, Usonian), Aalto (T073: wood, curves, daylight, human-centred — Paimio Sanatorium, Villa Mairea, Säynätsalo).
**Check:** "organic" means site/material/space continuity, not just curves.

### T051 · Brutalism
**Use:** the user's brutalist concepts (playbook T153).
**Do:** Le Corbusier's béton brut (Unité d'Habitation, Chandigarh), the Smithsons and Banham's "New Brutalism" (T137: ethic of honesty — materials, structure, services shown), Barbican, Kahn's concrete, Paul Rudolph, Lina Bo Bardi (SESC Pompéia), Indian brutalism (IIM Ahmedabad brick, Doshi's Tagore Hall, Rewal's Hall of Nations — demolished 2017).
**Check:** board-formed concrete texture, massive forms and expressed services are intentional and weather-detailed.

### T052 · Metabolism
**Use:** the user's metabolism concepts (playbook T152).
**Do:** Japanese movement launched at the 1960 World Design Conference (Tokyo): Kikutake, Kurokawa, Maki, Otaka, critic Kawazoe; Tange as mentor. Ideas: city as a living organism; permanent megastructure (cores, infrastructure) + replaceable short-life units (capsules); growth and change. Works: Nakagin Capsule Tower (Kurokawa 1972, demolished 2022 — capsules reused), Marine City and Sky House (Kikutake), Yamanashi Press Centre (Tange: cylindrical service cores carrying floors).
**Check:** show permanent vs replaceable parts and the replacement method in section.

### T053 · Postmodernism
**Use:** meaning, symbolism, context, irony.
**Do:** Venturi (T116: complexity and contradiction, "less is a bore", duck vs decorated shed), Moore (Piazza d'Italia), Graves (Portland Building), Johnson (AT&T), Rossi (T117: type, memory), Jencks (T143: double coding). Return of history, ornament and signage.
**Check:** symbolism explained to the users of the place, not only to architects.

### T054 · High-tech
**Use:** technology, flexibility, expressed services.
**Do:** Centre Pompidou (Piano + Rogers: services on the outside, flexible floors), Lloyd's (Rogers), HSBC Hong Kong (Foster: suspended floors, atrium, prefabrication), Sainsbury Centre; steel, glass, tension, prefabrication, plug-in services.
**Check:** expressed services need access, weathering and maintenance details.

### T055 · Deconstructivism
**Use:** fragmentation, dynamic forms.
**Do:** 1988 MoMA "Deconstructivist Architecture" show: Gehry, Libeskind, Koolhaas, Eisenman, Hadid, Coop Himmelb(l)au, Tschumi. Fragmented, skewed forms, disrupted geometry; Parc de la Villette follies (Tschumi T119), Jewish Museum Berlin (Libeskind: voids, narrative), Vitra Fire Station (Hadid).
**Check:** fragmentation must still pass egress, structure and services (A099–A121).

### T056 · Contemporary directions
**Use:** positioning a concept in today's discourse.
**Do:** critical regionalism (T154), parametricism (T157, Schumacher T144), sustainable/net-zero and biophilic (T151, T161), adaptive reuse (T162), minimalism (T155), participatory/incremental housing (Aravena T098), new timber/mass timber, digital fabrication, climate-responsive Global South practices (Kéré, Studio Mumbai, Anupama Kundoo).
**Check:** the concept states which direction it belongs to and why it suits this site.


<!-- ===== FILE: references/theory/theory_04_indian_architecture.md ===== -->

# Theory skills 04 — Indian architecture: history, vernacular, modern (T057–T068)

### T057 · Indus Valley (Harappan) planning
**Use:** urban planning lessons, water and drainage concepts.
**Do:** Mohenjo-daro and Harappa (c. 2600–1900 BCE): citadel + lower town, roughly orthogonal streets, standardised burnt bricks (≈1:2:4 ratio), covered drains along streets, wells, Great Bath (waterproofed with bitumen), granaries; Dholavira's water reservoirs; Lothal dockyard.
**Check:** water-management concepts cite these as precedent with the actual system (drain, reservoir).

### T058 · Buddhist architecture
**Use:** sacred, meditative, rock-cut and campus concepts.
**Do:** stupa (Sanchi: dome/anda, harmika, chhatra, railing/vedika, toranas, circumambulation path — pradakshina), chaitya hall (Karla, Ajanta: apsidal rock-cut prayer hall with horseshoe window), vihara (monastery cells around a court), Nalanda (campus of courts).
**Check:** circumambulation and court-cell types borrowed with their spatial logic.

### T059 · Hindu temple anatomy
**Use:** any temple/cultural/sacred project and Indian concept narratives.
**Do:** jagati (platform), adhisthana (base), garbhagriha (dark sanctum), antarala (vestibule), mandapa(s) (halls), ardhamandapa (porch), shikhara/vimana (superstructure over the sanctum), amalaka/kalasha (crown), pradakshina patha (ambulatory), gopuram (gateway tower, south), temple tank (kalyani/kund). Sequence: bright outside → dark sanctum; rising height toward the deity.
**Check:** the section shows the light and height gradient.

### T060 · Temple styles: Nagara, Dravida, Vesara
**Use:** regional identity in religious/cultural buildings.
**Do:** Nagara (north: curvilinear shikhara, e.g. Khajuraho, Konark, Modhera sun temple + stepped kund), Dravida (south: pyramidal vimana, gopurams, prakaras/enclosures, e.g. Brihadeeswara Thanjavur, Meenakshi Madurai), Vesara (Deccan hybrid; Hoysala star-shaped plans: Belur, Halebidu, Somanathapura; Chalukyan Pattadakal, Aihole).
**Check:** do not mix styles without a stated reason.

### T061 · Jain architecture
**Use:** craft, marble carving, complex symmetrical plans.
**Do:** Dilwara (Mount Abu: marble ceilings), Ranakpur (chaumukha plan with 1,444 carved pillars, multiple domes and light courts), Palitana (temple city on a hill).
**Check:** use for light-through-colonnade and symmetrical multi-court ideas.

### T062 · Indo-Islamic: Sultanate, Mughal, provincial
**Use:** gardens, domes, courts, jaali, monumental sequences.
**Do:** Sultanate (Qutb complex, true arch/dome arrive), Mughal: Humayun's Tomb (charbagh garden tomb, double dome), Fatehpur Sikri (courts, Panch Mahal ventilation, Buland Darwaza), Taj Mahal (symmetry, riverfront garden, optical calligraphy scaling); provincial: Gujarat (Sidi Saiyyed jaali, Jama Masjid Ahmedabad), Deccan (Gol Gumbaz whispering gallery), Bengal (curved roofs).
**Check:** gardens use the charbagh water/axis logic only if it fits the programme.

### T063 · Rajput forts, palaces, havelis and stepwells
**Use:** climate-responsive and courtyard concepts in hot-dry regions.
**Do:** forts on ridges (Amber, Mehrangarh, Chittorgarh), palaces with jharokhas and jaalis (Hawa Mahal: screen for women's viewing + ventilation), havelis (Jaisalmer, Shekhawati: inward courtyards, thick walls, painted surfaces), stepwells (Rani ki Vav, Chand Baori, Adalaj: descending cool shaded water architecture).
**Check:** stepwell/court ideas carry their climate function (shade, evaporative cooling).

### T064 · Vernacular architecture of India (climate types)
**Use:** climate-responsive concepts (A122), critical regionalism (T154).
**Do:** hot-dry: havelis, pol houses of Ahmedabad (shared walls, courts, otla), bhunga of Kutch (circular, earthquake-resistant mud huts); warm-humid: Kerala nalukettu (central court, sloping tiled roofs, verandahs), Konkan/Goan houses (laterite, deep balconies, oyster-shell windows); composite: courtyard houses of north India; cold: Ladakhi flat-roof mud houses, Kath-kuni timber-stone of Himachal, Kashmiri dhajji dewari (timber-braced masonry); North-east: bamboo stilt houses (chang ghar).
**Check:** pick the vernacular type of THIS site's climate and name 3 lessons.

### T065 · Colonial and Indo-Saracenic
**Use:** heritage contexts (Mumbai, Kolkata, Chennai, Delhi).
**Do:** Gothic revival (CST Mumbai, Bombay University), Indo-Saracenic (Victoria Memorial Kolkata, Madras High Court, Mysore Palace: Indian domes/chhatris on Western plans), Lutyens' and Baker's New Delhi (Rashtrapati Bhavan: classical order + chhatri, jaali, chhajja), bungalows with verandahs, PWD buildings.
**Check:** additions in heritage areas follow A189/A190 rules.

### T066 · Modern India: Chandigarh, Ahmedabad and the masters
**Use:** modernism adapted to Indian climate and society.
**Do:** Chandigarh (Le Corbusier, with Pierre Jeanneret, Fry & Drew: Capitol Complex — Assembly, High Court, Secretariat; brise-soleil, parasol roofs, sector planning); Ahmedabad (Le Corbusier: Mill Owners' Association, Sanskar Kendra, Villa Shodhan, Sarabhai House; Kahn: IIM Ahmedabad — brick arches with concrete ties, light courts; National Institute of Design by the Eames' India Report legacy); Kahn in Dhaka (National Assembly).
**Check:** cite which climate device (brise-soleil, deep shade, light wells) you adopt.

### T067 · Post-independence Indian architects and regional modernism
**Use:** Indian contextual concepts.
**Do:** Correa (T091: open-to-sky space, form follows climate, tube house, Kanchanjunga apartments, Gandhi Smarak Sangrahalaya, Jawahar Kala Kendra mandala), Doshi (T092: Sangath, Aranya low-cost housing, IIM Bangalore, Amdavad ni Gufa), Laurie Baker (T093), Raj Rewal (T094: Asian Games Village, NIIS, Parliament Library), Anant Raje (IIM Ahmedabad extension, IIFM Bhopal), Kanvinde (ATIRA, IIT Kanpur), Joseph Allen Stein (India International Centre), Habib Rahman, Uttam Jain, Charles Correa's Belapur housing.
**Check:** precedent chosen from the same climate and programme where possible.

### T068 · Vastu Shastra and traditional texts (cultural framework)
**Use:** when the client asks for vastu, or a cultural/temple project.
**Do:** treat as a client-preference / cultural planning framework, not a building code. Key ideas: Vastu Purusha Mandala (square grid of 64 or 81 squares; Brahmasthan — open centre), cardinal orientation, typical placements (entrance N/E, kitchen SE, master bedroom SW, puja NE, heavy masses SW, water NE, open centre). Texts: Mayamata, Manasara, Samarangana Sutradhara. Check compatibility with climate, NBC and site; explain conflicts honestly. Jaipur's planning (navagraha grid, Vidyadhar Bhattacharya) and Correa's Jawahar Kala Kendra (navagraha mandala) are modern references.
**Check:** list where the plan follows vastu and where it cannot (with reasons — e.g. fire exit, road side).


<!-- ===== FILE: references/theory/theory_05_masters.md ===== -->

# Theory skills 05 — Masters: architects, principles, works, studio lessons (T069–T100)

Format: **Do** = key principles · signature works · how to use it in studio. Use when picking precedents (A025), writing concepts (T024) and answering "whose work inspired this?".

### T069 · Frank Lloyd Wright
**Use:** organic architecture, house design, landscape fusion.
**Do:** principles: organic architecture (building grows from site and materials), open plan around a hearth, compression and release (low entry → tall space), horizontal lines, cantilevers, Usonian affordable houses. Works: Robie House, Fallingwater, Johnson Wax, Guggenheim Museum (spiral ramp), Taliesin. Studio: use compression → release in entries; anchor the plan on a central mass (hearth/core).
**Check:** section shows the compression–release sequence.

### T070 · Le Corbusier
**Use:** modernism, brutalism, housing, Indian modernism.
**Do:** five points (pilotis, free plan, free façade, ribbon windows, roof garden), promenade architecturale (ramps as experience), Modulor (T011), béton brut, brise-soleil, Unité d'Habitation (vertical city, internal streets, duplex units). Works: Villa Savoye, Unité Marseille, Ronchamp, La Tourette, Chandigarh Capitol, Mill Owners' Ahmedabad. Studio: lifted ground floors for landscape (useful for the user's levitating schemes), ramps as promenade.
**Check:** if you lift a building on pilotis, the ground plane has a designed use.

### T071 · Ludwig Mies van der Rohe
**Use:** minimalism, steel and glass, universal space.
**Do:** "less is more", free-flowing space between planes, structural clarity, precise detailing ("God is in the details" is attributed), universal space (column-free halls). Works: Barcelona Pavilion, Tugendhat, Farnsworth House, Crown Hall IIT, Seagram Building, Neue Nationalgalerie. Studio: plane-based spatial composition; exact grid and joint discipline.
**Check:** walls and structure follow one disciplined grid.

### T072 · Walter Gropius and the Bauhaus
**Use:** functional design, education, prefabrication, teamwork.
**Do:** unity of art, craft and technology; design for industrial production; pinwheel functional plan (Bauhaus Dessau: wings by function linked by a bridge); glass curtain wall; team practice (TAC). Works: Fagus Factory (with Meyer), Bauhaus Dessau, Gropius House. Studio: plan wings by function, connect with a bridge/link; standardised components.
**Check:** function zones legible in massing.

### T073 · Alvar Aalto
**Use:** human-centred, daylight, wood, curves, healthcare/education/libraries.
**Do:** humanised modernism; natural light (conical skylights, Viipuri library), undulating wood ceilings for acoustics, regional materials (brick, timber), designed for the user's body (Paimio Sanatorium: rooms, furniture, sun). Works: Paimio Sanatorium, Viipuri Library, Villa Mairea, Säynätsalo Town Hall, Baker House MIT. Studio: design from the user's experience (patient lying in bed, reader at a desk).
**Check:** one room designed from the user's viewpoint (light, sound, touch).

### T074 · Louis I. Kahn
**Use:** monumental, institutional, light, served/servant, India/Bangladesh projects.
**Do:** served and servant spaces (T022), silence and light (light as the giver of presence), "what does a brick want? — an arch", geometric clarity, ruins wrapped around buildings (layered walls with large openings for shade), rooms as the beginning of architecture. Works: Salk Institute, Kimbell Art Museum (cycloid vaults + light slots), Exeter Library, IIM Ahmedabad, National Assembly Dhaka. Studio: thick perforated outer walls for hot climates; service towers.
**Check:** service towers/zones expressed; light source designed for every main room.

### T075 · Oscar Niemeyer
**Use:** sculptural concrete, curves, civic landmarks.
**Do:** free-form reinforced concrete curves inspired by landscape and the body, pilotis, ramps, civic monumentality; worked with structural engineers (Joaquim Cardozo). Works: Pampulha complex, Brasília (National Congress, Cathedral, Alvorada Palace), Niterói Museum. Studio: sculptural shells only with a structural logic (A113).
**Check:** curve has a structural or spatial reason.

### T076 · Carlo Scarpa
**Use:** detailing, joints, heritage interventions, water.
**Do:** obsessive joint and material details, layering new into old (Castelvecchio Museum), water channels, stepped profiles, craft collaboration. Works: Castelvecchio Verona, Brion Tomb, Querini Stampalia, Olivetti Showroom. Studio: adaptive reuse with a clear line between old and new (A189).
**Check:** heritage additions are distinguishable and reversible.

### T077 · Luis Barragán
**Use:** colour, walls, water, intimacy, courtyards.
**Do:** emotional architecture; tall coloured walls framing sky and garden, water features, silence, privacy, Mexican vernacular abstraction. Works: Casa Barragán, Cuadra San Cristóbal, Capuchinas Chapel, Satellite Towers. Studio: walls that frame the sky in courts; bold single-colour planes.
**Check:** colour planes placed for light at specific times of day.

### T078 · Kenzo Tange
**Use:** megastructure, urban plans, tensile/shell roofs, Metabolism mentor.
**Do:** synthesis of Japanese tradition and modernism, structural expression (Yoyogi National Gymnasium suspension roofs), urban megastructures (Tokyo Bay Plan 1960), service cores carrying floors (Yamanashi). Works: Hiroshima Peace Memorial Park, Yoyogi, Yamanashi Press and Broadcasting Centre. Studio: cores as permanent structure + infill floors.
**Check:** core/infill logic shown in section and 3D.

### T079 · The Metabolists — Kikutake, Kurokawa, Maki, Otaka
**Use:** the user's metabolism concepts (playbook T152).
**Do:** Kikutake (Sky House, Marine City, Expo Tower), Kurokawa (Nakagin Capsule Tower 1972: 140 prefabricated capsules bolted to two concrete cores; Sony Tower; later "symbiosis" philosophy), Maki ("group form" — collective form, Hillside Terrace), Otaka (Sakaide artificial ground). Shared ideas: growth, change, replaceable units, artificial ground, megastructure.
**Check:** capsule size, connection, lifting/replacement route drawn.

### T080 · Tadao Ando
**Use:** concrete, light, nature, minimal sacred spaces.
**Do:** smooth exposed concrete with tie-hole grid, geometry (squares, circles), framed nature (sky, water, light), approach as a long path, introspection. Works: Row House in Sumiyoshi (Azuma House), Church of the Light, Church on the Water, Chichu Art Museum, Naoshima. Studio: a slit of light, a long approach wall, a water plane.
**Check:** formwork grid (900 × 1800 panel) set out on elevations.

### T081 · Peter Zumthor
**Use:** atmosphere, materiality, sensory design.
**Do:** atmospheres: body of architecture, material compatibility, sound, temperature, tension between interior and exterior, levels of intimacy, light on things (see T131). Works: Therme Vals, Kolumba Museum, Bruder Klaus Field Chapel, Saint Benedict Chapel. Studio: choose 2–3 materials and explore them at 1:1 detail.
**Check:** material + light + sound described for the key space.

### T082 · Glenn Murcutt
**Use:** climate-responsive, lightweight, rural and tropical houses.
**Do:** "touch this earth lightly" (an Aboriginal saying the user adopted), linear plans for cross-ventilation, adjustable louvres and screens, rainwater collection, metal roofs, deep understanding of sun and wind. Works: Magney House, Marie Short House, Arthur and Yvonne Boyd Education Centre. Studio: thin linear plans with operable layers on hot/humid sites.
**Check:** section shows air flow and sun angles.

### T083 · Renzo Piano
**Use:** technology with lightness, museums, cultural centres.
**Do:** craft-like high-tech, modular components, daylight roofs for art (Menil Collection "leaves"), cultural reference with technology (Jean-Marie Tjibaou Centre — kanak huts reinterpreted as ventilated timber shells). Works: Centre Pompidou (with Rogers), Kansai Airport, Menil Collection, Tjibaou Centre, The Shard, Whitney. Studio: a designed roof component that controls light and air.
**Check:** the repeating component is detailed and counted.

### T084 · Norman Foster
**Use:** high-tech, sustainability, airports, towers, atria.
**Do:** structural clarity, flexibility, natural ventilation in towers (spiral atria at 30 St Mary Axe), public roofs/domes (Reichstag dome with mirror cone and ramp), prefabrication (HSBC). Works: HSBC Hong Kong, Stansted Airport, Reichstag dome, 30 St Mary Axe, Millau Viaduct (with Virlogeux), Apple Park. Studio: atria that ventilate and light a deep plan.
**Check:** atrium works environmentally (stack effect arrows) and for fire (A104).

### T085 · Frank Gehry
**Use:** sculptural, digital form, cultural landmarks.
**Do:** sculptural metal-clad forms, digital design/fabrication (CATIA), physical model-driven process, urban "Bilbao effect". Works: Gehry Residence, Guggenheim Bilbao, Walt Disney Concert Hall, Fondation Louis Vuitton. Studio: free forms need rationalised panels and structure (A113, X009).
**Check:** panel rationalisation and structural frame shown.

### T086 · Zaha Hadid
**Use:** fluid, parametric, dynamic forms.
**Do:** fragmentation → fluidity; painting as design tool early; landscape-like continuous surfaces; later parametric design (Patrik Schumacher, T144). Works: Vitra Fire Station, MAXXI Rome, Guangzhou Opera House, Heydar Aliyev Center, London Aquatics Centre. Studio: field conditions and flow lines from site movement.
**Check:** flow lines trace real movement (site analysis), not just style.

### T087 · Rem Koolhaas / OMA
**Use:** programme-driven design, big buildings, urban critique.
**Do:** programme as generator (stacked/collided programmes, Downtown Athletic Club analysis in *Delirious New York* T118), Bigness (S,M,L,XL), diagrammatic clarity, "junkspace" critique. Works: Kunsthal, Seattle Central Library (stacked platforms), Casa da Música, CCTV Beijing. Studio: section as programme stack diagram.
**Check:** programme diagram = building section.

### T088 · Herzog & de Meuron
**Use:** material innovation, skins, adaptive reuse.
**Do:** material and surface as concept (stone gabions at Dominus Winery, printed concrete/glass), transformation of industrial buildings (Tate Modern turbine hall). Works: Dominus Winery, Tate Modern, Beijing National Stadium (with Ai Weiwei, Arup), Elbphilharmonie. Studio: invent one façade material system and test at 1:1.
**Check:** material sample/mock-up described.

### T089 · SANAA (Kazuyo Sejima, Ryue Nishizawa)
**Use:** lightness, transparency, flowing plans.
**Do:** thin structures, white/transparent, non-hierarchical plans of scattered volumes, landscape-like floors. Works: 21st Century Museum Kanazawa, Rolex Learning Center, Toledo Glass Pavilion, Louvre-Lens. Studio: rooms as boxes under one roof with public flow between.
**Check:** circulation between boxes is legible and accessible.

### T090 · Geoffrey Bawa
**Use:** tropical modernism, hospitality, landscape integration (Sri Lanka, highly relevant to coastal India).
**Do:** buildings dissolving into landscape, courtyards, verandahs, deep roofs, framed views, local crafts. Works: Lunuganga, Kandalama Hotel, Sri Lankan Parliament (in a lake), Ena de Silva house. Studio: sequence of courts and verandahs for warm-humid climates.
**Check:** every room has shade and a garden view.

### T091 · Charles Correa
**Use:** Indian housing, climate, open-to-sky space, cultural buildings.
**Do:** form follows climate; open-to-sky spaces as the essential Indian room; tube house (section for stack ventilation); incremental and low-rise high-density housing (Belapur); mandala as cosmology (Jawahar Kala Kendra). Works: Gandhi Smarak Sangrahalaya, Kanchanjunga Apartments (double-height garden verandahs), Jawahar Kala Kendra, Belapur Housing, British Council Delhi. Books: *The New Landscape*, *A Place in the Shade* (T145).
**Check:** at least one open-to-sky space per scheme in hot climates.

### T092 · B. V. Doshi
**Use:** Indian institutional/housing, vernacular-modern synthesis.
**Do:** worked with Le Corbusier and Kahn; architecture of streets, courts, thresholds and festivals; low-cost incremental housing (Aranya: site-and-services with plinth and service core — Aga Khan Award); vaulted forms and mosaic (Sangath); Pritzker Prize 2018. Works: Sangath, IIM Bangalore, Aranya Housing, CEPT University, Amdavad ni Gufa, Tagore Memorial Hall. Studio: corridors as streets with light and life.
**Check:** circulation spaces designed as social spaces.

### T093 · Laurie Baker
**Use:** low-cost, sustainable, brick, Kerala/warm-humid.
**Do:** cost-effective construction: rat-trap bond (~25 % fewer bricks, insulating cavity), filler slabs (clay tiles/pots in tension zone), brick jaali walls for ventilation, no plaster, local materials, small spans, minimal energy; Gandhian frugality. Works: Centre for Development Studies (Thiruvananthapuram), Loyola Chapel, Indian Coffee House (spiral), many houses. Studio: use A166 techniques with cost comparison.
**Check:** cost/material saving quantified.

### T094 · Raj Rewal
**Use:** clustered housing, structural innovation, Indian urbanism.
**Do:** clusters around courts and lanes from Jaisalmer/Old Delhi morphology (Asian Games Village 1982), space-frame concrete (Hall of Nations with engineer Mahendra Raj, 1972 — demolished 2017), modular grids, red sandstone. Works: Asian Games Village, NIIS, Parliament Library, SCOPE complex. Studio: cluster housing around shared courts with pedestrian lanes.
**Check:** hierarchy of open spaces (private → cluster → community).

### T095 · Hassan Fathy
**Use:** earth architecture, low-cost, hot-dry climate, community participation.
**Do:** Nubian mud-brick vaults and domes without formwork, courtyards, malqaf (wind catcher), mashrabiya, community self-build; New Gourna village. Book: *Architecture for the Poor* (T124). Studio: earth construction (CSEB, A166) and passive cooling.
**Check:** thermal mass + ventilation strategy explained.

### T096 · Lina Bo Bardi
**Use:** social, adaptive reuse, brutalist public spaces.
**Do:** architecture for people's everyday life; MASP (São Paulo Museum of Art: box lifted on two frames, free plaza below, glass easels), SESC Pompéia (factory reuse + concrete towers linked by bridges). Studio: free public ground under a lifted volume (relevant to levitating schemes).
**Check:** the freed ground is programmed for public life.

### T097 · Francis Kéré
**Use:** community, climate, local materials, low budget (Pritzker 2022).
**Do:** double roofs (shaded, ventilated), compressed earth blocks/clay, community building, cross-ventilation and stack effect, eucalyptus screens. Works: Gando Primary School (Burkina Faso), Lycée Schorge, Serpentine Pavilion 2017. Studio: double-roof for hot climates.
**Check:** roof section shows the ventilated gap.

### T098 · Alejandro Aravena / Elemental
**Use:** affordable/incremental housing, participatory design.
**Do:** "half of a good house": build the hard half (structure, kitchen, bath, stair) with public money, residents complete the rest; participatory process; Quinta Monroy (Iquique, 2004). Pritzker 2016. Studio: incremental units for EWS/LIG housing (A193).
**Check:** expansion zones and their structure drawn from day one.

### T099 · Bjarke Ingels (BIG)
**Use:** diagrammatic, playful, "hedonistic sustainability".
**Do:** diagram-driven form (steps from simple diagrams), mixing programmes, accessible roofs/landscapes on buildings (CopenHill ski slope on a waste-to-energy plant), "Yes is More". Works: Mountain Dwellings, 8 House, VIA 57 West, CopenHill. Studio: form-generation diagrams (A038) with a single clear logic.
**Check:** each form step justified by programme, view, sun or access.

### T100 · Contemporary Indian practices to study
**Use:** recent Indian precedents for climate, craft and material.
**Do:** Studio Mumbai (Bijoy Jain: craft, Palmyra House), Anupama Kundoo (Wall House Auroville; experimental low-cost building), Morphogenesis (Pearl Academy Jaipur: jaali double skin + stepwell-inspired courts for passive cooling), sP+a (Sameep Padora: Maya Somaiya Library), Wallmakers (Vinu Daniel: earth and waste materials). Studio: pick one with the same climate/programme for the literature study (A025).
**Check:** precedent analysis follows A027.


<!-- ===== FILE: references/theory/theory_06_books_library.md ===== -->

# Theory skills 06 — Books library: key ideas and how to use them (T101–T150)

50 essential architecture books summarised in our own words — key ideas and how to apply them, not the books' text. Read the originals via your college library, publishers or legal e-book stores. Public-domain texts are free on Project Gutenberg: Vitruvius (Morgan translation, 1914) and Ruskin.
Format: **Use** = when to cite · **Do** = key ideas → how to apply · **Check** = where it shows in your drawings.

### T101 · Vitruvius — *De architectura* / *Ten Books on Architecture* (c. 30–15 BCE)
**Use:** fundamentals, jury definitions of architecture.
**Do:** firmitas, utilitas, venustas (T001); proportion from the human body (the basis of the later "Vitruvian Man"); siting for health, sun and wind; materials, temples, machines, water. Apply: check every scheme with the triad.
**Check:** triad lines in the concept sheet.

### T102 · Leon Battista Alberti — *On the Art of Building* (c. 1452)
**Use:** beauty as harmony, façade proportion.
**Do:** beauty = harmony of all parts so nothing can be added or removed without making it worse; ornament as supplement; building as a small city. Apply: test façades for removable/ addable parts.
**Check:** elevation edits justified by "harmony" in A077.

### T103 · Andrea Palladio — *The Four Books of Architecture* (1570)
**Use:** symmetry, harmonic room ratios, villa typology.
**Do:** room proportions (1:1, 3:4, 2:3, 1:√2, 3:5, 1:2), symmetrical plans, temple-front porticos, villa as farm + residence. Apply: harmonic ratios for main rooms.
**Check:** main room ratios annotated.

### T104 · Marc-Antoine Laugier — *Essay on Architecture* (1753)
**Use:** origins and essentials (the primitive hut).
**Do:** the primitive hut (columns, beams, pediment) as the rational origin; remove what is not structurally essential. Apply: reduction exercise — what is essential in your scheme?
**Check:** one "essential structure" diagram.

### T105 · John Ruskin — *The Seven Lamps of Architecture* (1849); with William Morris's Arts and Crafts
**Use:** honesty, craft, memory, heritage.
**Do:** seven lamps: Sacrifice, Truth (no deceptive materials/structure), Power, Beauty, Life (visible handwork), Memory (buildings for generations), Obedience; anti-restoration stance (influences conservation, A188). Apply: material honesty statement.
**Check:** no fake materials unless intended and stated.

### T106 · Gottfried Semper — *The Four Elements of Architecture* (1851)
**Use:** tectonics, cladding, textile wall concept.
**Do:** hearth (social centre), roof, enclosure (originally woven textile — cladding as dressing), mound (earthwork base). Apply: describe your building through the four elements; façades as "dress" over structure.
**Check:** section labels the four elements.

### T107 · Eugène Viollet-le-Duc — *Discourses on Architecture* (1863–72)
**Use:** structural rationalism, new materials.
**Do:** Gothic read as rational structure; form should follow structure and new materials (iron); restoration theory (controversial "completion"). Apply: structure-driven form.
**Check:** load path diagram.

### T108 · Louis Sullivan — "The Tall Office Building Artistically Considered" (1896)
**Use:** function and form, towers.
**Do:** "form ever follows function"; tripartite tower: base (public), shaft (repetitive offices), attic/crown (services, termination). Apply: towers expressing their functional zones.
**Check:** tower elevation zones = section functions.

### T109 · Adolf Loos — "Ornament and Crime" (1910) and the Raumplan
**Use:** minimalism, interior spatial planning.
**Do:** argued against applied ornament as wasteful; Raumplan: rooms at different levels and heights by importance (Villa Müller). Apply: split-level sections for hierarchy.
**Check:** section shows room heights by importance.

### T110 · Le Corbusier — *Towards a (New) Architecture* (1923); *The Modulor* (1948)
**Use:** modernism, machine aesthetic, proportion.
**Do:** house as a "machine for living", lessons from ships/planes/silos, three reminders (mass, surface, plan), regulating lines, five points (1926), Modulor proportional scale. Apply: regulating lines, five points critique for tropics (pilotis + brise-soleil work, ribbon windows overheat).
**Check:** regulating lines on elevation (T011).

### T111 · Walter Gropius — *The New Architecture and the Bauhaus* (1935)
**Use:** functional design, standardisation.
**Do:** rationalisation, standardised components, prefabrication, unity of art and technology, collaborative practice. Apply: modular component strategy (A165).
**Check:** component catalogue with counts.

### T112 · Frank Lloyd Wright — *An Organic Architecture* (1939), *The Natural House* (1954)
**Use:** organic, site-integrated, affordable houses.
**Do:** building as part of site, natural materials, open plan, Usonian simplicity, horizontal shelter. Apply: plan grows from contours and views.
**Check:** site section with building and land together.

### T113 · Steen Eiler Rasmussen — *Experiencing Architecture* (1957/1959)
**Use:** best first book; describing spatial experience.
**Do:** solids and cavities, contrasting effects, scale and proportion, rhythm, texture, daylight, colour, hearing architecture. Apply: describe your key space with these headings.
**Check:** experience paragraph uses ≥ 4 of them.

### T114 · Kevin Lynch — *The Image of the City* (1960)
**Use:** urban site analysis, wayfinding, campus/mall legibility.
**Do:** imageability; five elements: paths, edges, districts, nodes, landmarks; mental maps. Apply: Lynch map of the site context (A021) and internal wayfinding (A172).
**Check:** Lynch map on the site analysis sheet.

### T115 · Gordon Cullen — *The Concise Townscape* (1961/1971)
**Use:** sequence of urban experience.
**Do:** serial vision (sequence of revealed views), place (here vs there, enclosure), content (texture, scale, style). Apply: arrival sequence frames (T009).
**Check:** 4–6 frame serial-vision strip.

### T116 · Robert Venturi — *Complexity and Contradiction in Architecture* (1966); with Scott Brown and Izenour, *Learning from Las Vegas* (1972)
**Use:** postmodern meaning, signage, commercial architecture (malls!).
**Do:** "both-and" over "either-or", richness of ambiguity, "less is a bore"; duck (building is the symbol) vs decorated shed (shed + sign). Apply: malls as decorated sheds with a signage zone vs ducks — choose consciously.
**Check:** signage strategy on the mall elevation.

### T117 · Aldo Rossi — *The Architecture of the City* (1966)
**Use:** typology, urban memory, context.
**Do:** city as an artefact built over time; types persist while functions change; monuments as permanences; analogous city. Apply: base the scheme on a local type (T020).
**Check:** type diagram beside the plan.

### T118 · Rem Koolhaas — *Delirious New York* (1978); *S, M, L, XL* (1995)
**Use:** programme density, big buildings.
**Do:** Manhattanism (grid, lobotomy between façade and interior, programmatic stacking — Downtown Athletic Club), Bigness (beyond a scale, buildings become autonomous, need new logic), junkspace critique. Apply: programme-stack section.
**Check:** stacked section diagram.

### T119 · Bernard Tschumi — *Architecture and Disjunction* (1994)
**Use:** event-based design, cultural/landscape parks.
**Do:** architecture = space + event + movement; cross-programming, trans-programming, dis-programming; Parc de la Villette (points/follies, lines/galleries, surfaces). Apply: event diagram for public spaces.
**Check:** event schedule mapped on the site plan.

### T120 · Christopher Alexander — *Notes on the Synthesis of Form* (1964), *A Pattern Language* (1977), *The Timeless Way of Building* (1979)
**Use:** human-centred planning, housing, campus, interiors.
**Do:** design as fit between form and context; 253 patterns from region to detail (e.g. light on two sides of every room, positive outdoor space, entrance transition, window place, alcoves, intimacy gradient). Apply: pick 10 patterns that fit the brief and show them.
**Check:** pattern checklist with locations.

### T121 · Jane Jacobs — *The Death and Life of Great American Cities* (1961)
**Use:** urban vitality, mixed use, street safety.
**Do:** eyes on the street, mixed primary uses, short blocks, mix of old and new buildings, density; critique of top-down renewal. Apply: active frontages, mixed use in masterplans (A096, A129).
**Check:** ground floor frontage diagram.

### T122 · Jan Gehl — *Life Between Buildings* (1971/1987), *Cities for People* (2010)
**Use:** public space, plazas, edges, human scale.
**Do:** necessary, optional and social activities; optional/social happen only with good public space; edge effect (people stay at edges), 5 km/h architecture (detail at eye level), soft edges. Apply: plaza seating at edges, ground floor detail.
**Check:** edge seating and eye-level detail drawn.

### T123 · Bernard Rudofsky — *Architecture Without Architects* (1964)
**Use:** vernacular inspiration.
**Do:** non-pedigreed, communal vernacular architecture as wisdom (climate, community, materials). Apply: vernacular analysis for the site's region (T064).
**Check:** vernacular lessons table.

### T124 · Hassan Fathy — *Architecture for the Poor* (1973)
**Use:** low-cost, earth, participation.
**Do:** mud-brick vaults/domes, local craft, cooperative self-building, climate devices (malqaf, courtyard). Apply: low-cost housing options (A166, A193).
**Check:** cost and labour strategy.

### T125 · Ian McHarg — *Design with Nature* (1969)
**Use:** site planning, landscape, GIS overlays.
**Do:** layered mapping of geology, hydrology, soils, vegetation, wildlife, slope → suitability maps; precursor of GIS. Apply: overlay analysis (A194).
**Check:** suitability map on the site sheet.

### T126 · Victor Olgyay — *Design with Climate* (1963)
**Use:** bioclimatic design.
**Do:** sequence climate → biology (comfort) → technology → architecture; bioclimatic chart; sun, wind, shading devices by region. Apply: strategy selection in A014/A122.
**Check:** comfort chart for the site.

### T127 · Koenigsberger, Ingersoll, Mayhew, Szokolay — *Manual of Tropical Housing and Building: Climatic Design* (1973)
**Use:** Indian/tropical climate design (core studio reference).
**Do:** climate zones (warm-humid, hot-dry, composite, tropical upland), thermal comfort, heat flow through building, solar geometry and shading design, ventilation, Mahoney tables. Apply: shading depth and ventilation calc (A125, A124).
**Check:** Mahoney-table recommendations listed.

### T128 · Christian Norberg-Schulz — *Genius Loci: Towards a Phenomenology of Architecture* (1979/1980)
**Use:** place-based concepts.
**Do:** place = space + character; orientation and identification; natural place (earth, sky) and man-made place; architecture visualises the spirit of place. Apply: T019 place reading.
**Check:** place character described in 3 words with evidence.

### T129 · Kenneth Frampton — "Towards a Critical Regionalism" (1983); *Modern Architecture: A Critical History* (1980); *Studies in Tectonic Culture* (1995)
**Use:** regional modernism, tectonics.
**Do:** resist placeless universal civilisation while using modern technique: topography, light, climate, tectonic over scenographic, tactile over visual; tectonic culture as poetics of construction. Apply: playbook T154.
**Check:** list the 5 regional responses in the design.

### T130 · Juhani Pallasmaa — *The Eyes of the Skin* (1996)
**Use:** sensory, experiential design.
**Do:** critique of vision-only architecture; haptic, multi-sensory experience; peripheral vision, shadow, intimacy, memory. Apply: T018 senses walk.
**Check:** materials chosen for touch in contact zones.

### T131 · Peter Zumthor — *Thinking Architecture* (1998), *Atmospheres* (2006)
**Use:** atmosphere, materiality.
**Do:** atmosphere from body of architecture, material compatibility, sound, temperature, surrounding objects, tension inside–outside, levels of intimacy, light on things; craft and presence. Apply: atmosphere board per key space.
**Check:** atmosphere board.

### T132 · Gaston Bachelard — *The Poetics of Space* (1958)
**Use:** home, intimacy, poetic concepts (houses, museums).
**Do:** the house shelters daydreaming; vertical polarity of cellar (dark, irrational) and attic (rational, light); corners, nests, shells, drawers as images of intimacy. Apply: intimate spaces in residential design.
**Check:** one intimate "corner" space designed.

### T133 · Jun'ichirō Tanizaki — *In Praise of Shadows* (1933)
**Use:** light and shadow, materials ageing, hospitality/sacred interiors.
**Do:** beauty of dim light, shadow, patina, lacquer and paper; against over-lighting. Apply: lighting design with darkness (A170).
**Check:** lux levels deliberately low where atmosphere matters.

### T134 · Francis D. K. Ching — *Architecture: Form, Space, and Order* (1979–)
**Use:** core design vocabulary (T002–T011).
**Do:** primary elements, form, form and space, organisation, circulation, proportion and scale, ordering principles — all illustrated. Apply: analysis diagrams of cases and your design.
**Check:** analysis sheet uses its categories.

### T135 · Francis D. K. Ching — *Building Construction Illustrated* (1975–); Allen and Iano — *Fundamentals of Building Construction*
**Use:** construction understanding (A151–A166).
**Do:** site work, foundations, floors, walls, roofs, openings, stairs, finishes, systems, illustrated with principles; Allen and Iano for materials and methods. Apply: details 1:20 (A078, A167).
**Check:** every detail layer named.

### T136 · Ernst Neufert — *Architects' Data* (1936–); De Chiara and Callender — *Time-Saver Standards for Building Types*
**Use:** dimensions and space standards (A004).
**Do:** human dimensions, furniture, room sizes, building-type data. Apply: size every room from data + local code.
**Check:** standards cited in the programme.

### T137 · Reyner Banham — *The New Brutalism: Ethic or Aesthetic?* (1966); *The Architecture of the Well-Tempered Environment* (1969)
**Use:** brutalism and environmental services as design.
**Do:** brutalism as ethic: memorable image, clear structure, materials as found; services/environmental control as architecture. Apply: playbook T153; express services (A116–A119).
**Check:** expressed services coordinated in section.

### T138 · Kisho Kurokawa — *Metabolism in Architecture* (1977); *Metabolism 1960* manifesto
**Use:** metabolism concepts (T052, T079, T152).
**Do:** growth and change, capsules, metamorphosis, symbiosis of nature/technology/tradition. Apply: core + capsule logic.
**Check:** replacement strategy drawn.

### T139 · Stephen Kellert et al. — *Biophilic Design* (2008); Terrapin Bright Green — *14 Patterns of Biophilic Design* (2014)
**Use:** biophilic concepts (T151).
**Do:** 14 patterns: nature in the space (visual connection with nature, non-visual connection, non-rhythmic sensory stimuli, thermal and airflow variability, presence of water, dynamic and diffuse light, connection with natural systems), natural analogues (biomorphic forms, material connection with nature, complexity and order), nature of the space (prospect, refuge, mystery, risk/peril). Apply: pick 6–8 patterns and locate them.
**Check:** pattern map on plan + section.

### T140 · Simon Unwin — *Analysing Architecture* (1997–)
**Use:** analysing precedents and your own design.
**Do:** architecture as identification of place; basic elements (ground, enclosure, roof, path, focus, opening); themes (geometry, transition, layers, stratification). Apply: case-study analysis (A027).
**Check:** precedent sheets use its elements.

### T141 · Herman Hertzberger — *Lessons for Students in Architecture* (1991)
**Use:** schools, housing, public buildings.
**Do:** in-between spaces, polyvalent form (one form, many uses), inviting form (steps as seats), public–private gradation, structuralism. Apply: T021 threshold design.
**Check:** polyvalent elements marked.

### T142 · Matthew Frederick — *101 Things I Learned in Architecture School* (2007)
**Use:** quick studio wisdom.
**Do:** short lessons on drawing, process, parti, circulation, presentation. Apply: as a studio checklist.
**Check:** n/a (habits).

### T143 · Charles Jencks — *The Language of Post-Modern Architecture* (1977)
**Use:** meaning, communication, postmodernism.
**Do:** double coding (to experts and public), architecture as language/sign. Apply: explain symbolism to two audiences.
**Check:** symbolism explained in the user's terms.

### T144 · Patrik Schumacher — *The Autopoiesis of Architecture* (2011) and "Parametricism"
**Use:** parametric design concepts (T157).
**Do:** parametricism as a style: all elements parametrically malleable, differentiation and correlation, avoid rigid repetition. Apply: Grasshopper/GN systems (X009, B029–B038).
**Check:** parameter logic explained (what drives what).

### T145 · Charles Correa — *The New Landscape* (1985), *A Place in the Shade* (2010)
**Use:** Indian urbanisation, housing, climate.
**Do:** form follows climate, open-to-sky spaces, incrementality, equity, pluralism, income generation, disaggregation; urbanisation as an opportunity. Apply: T091 principles in housing and campuses.
**Check:** open-to-sky space and incremental growth drawn.

### T146 · Laurie Baker — cost-reduction booklets and writings (e.g. on reducing building costs)
**Use:** low-cost construction.
**Do:** minimum materials, local materials, rat-trap bond, filler slab, jaali, arches instead of lintels, no unnecessary plaster, design small and efficient. Apply: A166 alternatives with costs.
**Check:** cost comparison table.

### T147 · B. V. Doshi — *Paths Uncharted* (2011) and writings
**Use:** Indian design philosophy.
**Do:** architecture as life, rituals, festivals; learning from Le Corbusier and Kahn while rooted in Indian culture; housing for dignity. Apply: streets and courts as social space.
**Check:** social space map.

### T148 · Indian architecture histories — Percy Brown, *Indian Architecture* (2 vols, 1942); Satish Grover, *The Architecture of India* (Buddhist & Hindu; Islamic); G.H.R. Tillotson; *Vistara* (1986)
**Use:** history of architecture (T057–T068).
**Do:** styles, dynasties, temple and Islamic architecture, regional variations; *Vistara* exhibition catalogue on Indian architectural ideas. Apply: literature study of historic precedents.
**Check:** history references cited properly.

### T149 · World history surveys — Banister Fletcher, *A History of Architecture* (1896–); Spiro Kostof, *A History of Architecture: Settings and Rituals* (1985); William Curtis, *Modern Architecture Since 1900* (1982); Frampton (T129)
**Use:** history exams and context (T035–T056).
**Do:** chronological surveys with plans and analysis; Kostof emphasises settings and social rituals; Curtis the modern period incl. India. Apply: precedent timelines.
**Check:** dates and attributions verified.

### T150 · Space and behaviour — Hall, *The Hidden Dimension* (1966); Newman, *Defensible Space* (1972); Whyte, *The Social Life of Small Urban Spaces* (1980); Hillier and Hanson, *The Social Logic of Space* (1984)
**Use:** behaviour, safety, public space, plan analysis.
**Do:** proxemics (intimate < 0.45 m, personal 0.45–1.2 m, social 1.2–3.6 m, public > 3.6 m), defensible space (territoriality, natural surveillance, image, milieu), small plazas (sittable edges, sun, water, food, triangulation), space syntax (integration, connectivity, depth). Apply: seating layouts, housing safety, plan depth analysis.
**Check:** seating distances and surveillance lines on plans.


<!-- ===== FILE: references/theory/theory_07_concept_playbooks.md ===== -->

# Theory skills 07 — Concept playbooks (T151–T166)

One playbook per common concept theme. Each gives the meaning, plan / section / façade / material moves, precedents and the traps. Fill the T026 matrix from these, adapting to the site. A project can combine 2–3 playbooks (e.g. the user's metabolism + biophilic + brutalism) if their moves do not conflict.

### T151 · Biophilic design
**Use:** "biophilic", "nature", "wellness", "green" concepts.
**Do:** meaning: human connection with nature (Kellert, 14 patterns T139). Plan: courts every 25–40 m, views to green from every occupied room, water near entries. Section: stepped terraces, green atria, double-height planted voids, roof gardens. Façade: planter fins, green walls on hot sides, deep balconies with planting. Material: timber, stone, natural textures, biomorphic patterns. Precedents: Bosco Verticale (Boeri), Khoo Teck Puat Hospital (Singapore), Jewel Changi (Safdie), Kampung Admiralty (WOHA), Pearl Academy (Morphogenesis). Traps: plants without soil depth, irrigation, sun or maintenance access — detail soil depth (300–1200 mm), drainage, waterproofing.
**Check:** 6–8 patterns mapped; planter section detail exists.

### T152 · Metabolism
**Use:** "metabolism", "capsules", "growth and change", "plug-in".
**Do:** meaning: building as a living organism — permanent megastructure + replaceable/growable units (T052, T079, T138). Plan: fixed cores (stairs, lifts, services) on a grid; capsule/pod zones around them. Section: artificial ground/decks; pods cantilevered or plugged into cores; service spine. Façade: legible repeated units, portholes/capsule windows, visible connections. Material: concrete cores + prefabricated steel/GRC capsules. Precedents: Nakagin Capsule Tower, Yamanashi Centre, Habitat 67 (Safdie), Sky House. Traps: pods blocking egress or fire tender access; no replacement route — show crane/lift path and connection details; pods within fire rules (A099–A105).
**Check:** permanent vs replaceable parts colour-coded in section; replacement sequence diagram.

### T153 · Brutalism
**Use:** "brutalism", "raw concrete", "monumental", "honest structure".
**Do:** meaning: ethic of honesty — materials as found, structure and services expressed, strong memorable mass (T051, T137). Plan: clear structural grid, thick service walls, heavy cores. Section: deep beams/coffers, cantilevered masses, light slots between masses. Façade: board-formed concrete (B039), deep recesses for shade, repetitive precast units. Material: béton brut, exposed brick, raw steel. Precedents: Unité d'Habitation, Barbican, SESC Pompéia, IIM Ahmedabad, Tagore Hall (Doshi). Traps: staining in monsoon (drips, copings, water shedding), thermal mass overheating, gloomy interiors — design drips and daylight.
**Check:** drip/coping details; concrete is mid-grey with weathering in renders.

### T154 · Critical regionalism
**Use:** "contextual", "regional modern", "rooted", "Indian identity".
**Do:** meaning: modern technique + local place (Frampton T129). Plan: courts, thresholds and orientation from local types (T064). Section: climate devices (deep roofs, verandahs, stack ventilation). Façade: local materials and crafts, shading by local devices (jaali, chhajja). Material: laterite, sandstone, brick, lime, timber. Precedents: Correa, Doshi, Bawa, Aalto, Murcutt, Ando. Traps: pastiche (copying old ornament) — reinterpret, do not imitate.
**Check:** 5 regional responses (topography, climate, light, material, culture) listed.

### T155 · Minimalism
**Use:** "minimal", "pure", "calm".
**Do:** meaning: reduce to essentials (Mies, Ando, Pawson, Zumthor). Plan: few clear spaces, hidden storage/services. Section: precise heights, light slots. Façade: few openings, perfect alignment, flush details. Material: 1–3 materials, high craft. Traps: minimal look needs maximum detailing (shadow gaps, concealed drains, flush joints).
**Check:** detail sheet for hidden joints exists.

### T156 · Deconstructivism
**Use:** "dynamic", "fragmented", "deconstructed".
**Do:** meaning: disrupted geometry, fragmentation, tension (T055). Plan: colliding grids with a reason (site axes, views). Section: tilted planes, cantilevers. Façade: angled planes, cuts. Traps: unusable leftover corners, leaking junctions, egress/structure failure — rationalise.
**Check:** every angled room passes furniture and egress tests.

### T157 · Parametric / computational design
**Use:** "parametric", "digital", "algorithmic".
**Do:** meaning: rules + parameters drive form (Schumacher T144). Plan: field/flow lines from site data. Façade: panels/fins varying with sun/views (X009, B032). Material: fabricable modules. Precedents: Hadid, BIG, Al Bahar Towers (responsive mashrabiya, Aedas). Traps: decoration without data — always name the driver (sun, view, wind, structure).
**Check:** driver → parameter → output diagram; unique panel count.

### T158 · High-tech
**Use:** "technology", "flexible", "industrial".
**Do:** structure and services expressed, prefabrication, flexibility, lightness (T054). Plan: column-free floors, service zones at edges. Section: exposed trusses, service floors. Façade: steel, glass, cladding systems, external bracing. Traps: heat gain from glass in India — shading and SHGC (A126).
**Check:** façade energy check (WWR/SHGC).

### T159 · Organic architecture
**Use:** "organic", "flowing", "nature-inspired".
**Do:** building grows from site, materials and use (Wright T069, Aalto T073, Scharoun). Plan: follows contours and views. Section: follows terrain. Façade: natural materials, horizontal lines. Traps: curves without reason.
**Check:** site section shows the building following the land.

### T160 · Vernacular reinterpretation
**Use:** "vernacular", "traditional", "rural".
**Do:** lessons from local building (T064, T123): courts, verandahs, thick walls, sloping roofs, local crafts, community spaces; modern services and codes. Traps: museum-like imitation; poor fire/structure compliance.
**Check:** vernacular lessons → modern equivalent table.

### T161 · Sustainable / net-zero
**Use:** "sustainable", "green building", "net zero", "climate responsive".
**Do:** passive first (A122–A125: orientation, shading, ventilation, daylight, mass), then efficient systems, then renewables (PV on roof at latitude tilt), water (RWH, STP reuse A121), materials (low embodied carbon), ratings (A127). Section: stack ventilation, shading. Traps: green claims without numbers — give energy/water estimates.
**Check:** energy and water balance table.

### T162 · Adaptive reuse
**Use:** existing buildings, heritage, industrial sheds.
**Do:** keep structure and character, insert new programme (Tate Modern, SESC Pompéia, Castelvecchio); distinguish old/new (A189); reversibility; structural assessment. Traps: ignoring fire upgrades and accessibility.
**Check:** old/new colour-coded plans; fire/access upgrades listed.

### T163 · Universal design
**Use:** public buildings, housing for all ages.
**Do:** 7 principles: equitable use, flexibility in use, simple and intuitive use, perceptible information, tolerance for error, low physical effort, size and space for approach and use; with A106–A107 numbers. Traps: separate "special" entrances — integrate.
**Check:** one accessible route through every main space.

### T164 · Sensory / phenomenological design
**Use:** "experiential", "atmosphere", museums, memorials, spas.
**Do:** T018, T130–T133: sequence, light and shadow, materials for touch, sound control, temperature, water. Traps: images only — describe the experience in section sequences.
**Check:** sensory section sequence drawn.

### T165 · Kinetic / responsive architecture
**Use:** "responsive", "smart façade", "adaptive".
**Do:** operable shading (louvres, mashrabiya units), moving roofs, sensors and BMS; simple mechanics; maintenance access. Precedents: Al Bahar Towers, Institut du Monde Arabe (Nouvel). Traps: complex motors in dust/humidity — prefer passive or manual where possible.
**Check:** mechanism, power, maintenance and failure-safe position stated.

### T166 · Indian contextual elements toolkit
**Use:** any Indian project wanting cultural rootedness.
**Do:** courtyard (aangan), otla (entrance platform), verandah/baramdah, jharokha, jaali, chhajja, kund/stepwell, ghats, chowk (public square), pol (gated street cluster), chhatri (pavilion), sloping tiled roofs (coastal), mandala planning (T068); use for climate and social life, not decoration. Precedents: Correa, Doshi, Rewal, Morphogenesis.
**Check:** each element listed with its climatic or social function.


<!-- ===== FILE: references/blender/blender_01_setup_mcp.md ===== -->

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


<!-- ===== FILE: references/blender/blender_02_modelling.md ===== -->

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


<!-- ===== FILE: references/blender/blender_03_geometry_nodes.md ===== -->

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


<!-- ===== FILE: references/blender/blender_04_material_library.md ===== -->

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


<!-- ===== FILE: references/blender/blender_05_photoreal_texturing.md ===== -->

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


<!-- ===== FILE: references/blender/blender_06_landscape_entourage.md ===== -->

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


<!-- ===== FILE: references/blender/blender_07_lighting.md ===== -->

# Blender skills 07 — Lighting: sun, sky, HDRI, interiors, night (B077–B086)

### B077 · Sun at the real site position
**Use:** every exterior.
**Do:** `mp.sun_and_sky(lat, lon, datetime, tz_hours, north_deg)` — computes solar elevation/azimuth (NOAA approximation, tested: Goa 21 Dec noon ≈ 51°), sets a Sun lamp (angle 0.53° for crisp shadows, strength 3–5) and a physical sky (5.2: MULTIPLE_SCATTERING; older: NISHITA). Pick time to light the main façade (e.g. 10:30 for an E-facing entry, 15:30 for W).
**Check:** shadow direction matches the site plan north.

### B078 · Sky / HDRI choice
**Use:** mood and realism.
**Do:** physical sky for accurate sun studies; HDRI (Poly Haven, 16–32K for visible backgrounds, 4–8K for lighting only) for realistic clouds and colour — rotate so the HDRI sun matches the lamp, or disable the lamp and use the HDRI sun; `mp.hdri(path, strength, rotation)`.
**Check:** only one dominant sun direction (HDRI sun and lamp aligned).

### B079 · Exposure and colour management
**Use:** every render.
**Do:** AgX (5.x default) view transform, Look "None"/"Punchy" sparingly, exposure −1.0 … +0.5 (daylight with physical sky often −0.5 to −1); never fix exposure by dimming the sun only. `mp.color_management('AgX', exposure=-0.5)`.
**Check:** histogram not clipped; white walls ≤ 90 % brightness.

### B080 · Shadow / sun study animation
**Use:** site analysis sheets, massing decisions (A034), shading design.
**Do:** keyframe `mp.sun_and_sky` for 21 Mar/21 Jun/21 Sep/21 Dec at 09:00, 12:00, 15:00 (or hourly) → top ortho + axonometric workbench/EEVEE renders → contact sheet.
**Check:** each frame labelled with date/time.

### B081 · Interior daylight
**Use:** interior renders.
**Do:** sun + sky through real openings; portals are not needed in Cycles 4.x+ with light tree but raise bounces (diffuse 4–8); exposure +0.5 … +1.5; slightly warm sun, cool sky fill; Light Paths: clamp indirect 10.
**Check:** no black corners; window views show the exterior (HDRI or modelled context).

### B082 · Artificial lights (IES, area, spots)
**Use:** interiors, dusk/night, retail.
**Do:** real fixtures from the reflected ceiling plan: area lights for panels (power in W, 3000–4000 K via Blackbody), spots with IES profiles (IES Texture node) for downlights, linear LEDs as thin area lights; colour temperatures: 2700–3000 K hospitality/residential, 4000 K office/retail.
**Check:** light levels plausible (offices bright, corridors dimmer); no light leaks through walls (walls have thickness).

### B083 · Dusk / night exterior
**Use:** "blue hour" hero shots.
**Do:** sun just below horizon (elevation −2 … −6°) or a dusk HDRI, warm interior lights on behind glass (area lights per floor), façade uplights, street lights (B075), exposure +1 … +2, keep the sky slightly brighter than the building silhouette.
**Check:** interiors visible and warm; sky still blue, not black.

### B084 · Light linking, shadow catchers, compositing tricks
**Use:** controlling problem areas.
**Do:** light linking (4.0+) to light only selected objects (e.g. fill a dark façade), shadow catcher planes for photo backplates, holdout for compositing, emission strength limits to avoid fireflies.
**Check:** tricks invisible in the final image.

### B085 · Atmosphere and volumetrics
**Use:** depth, god rays through atria, misty mornings.
**Do:** world volume (Principled Volume density 0.0005–0.002) or a volume cube around the scene; for EEVEE use volumetrics settings; fake depth with a mist pass in compositing (cheaper).
**Check:** render time acceptable; noise handled by denoiser.

### B086 · Daylight analysis (indicative)
**Use:** checking daylight/glare (A123) in Blender.
**Do:** false-colour approach: overcast sky (uniform), Cycles render of a plan view at work-plane height with a "Filmic False Color"/"False Color" view transform if available, or bake irradiance onto a plane; compare zones. Say it is indicative, not a certified simulation (use Climate Studio/Ladybug/Radiance for compliance).
**Check:** results shown as a qualitative heat map with a legend.


<!-- ===== FILE: references/blender/blender_08_cameras.md ===== -->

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


<!-- ===== FILE: references/blender/blender_09_render_output.md ===== -->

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


<!-- ===== FILE: references/blender/blender_10_drawings_animation_export.md ===== -->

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


<!-- ===== FILE: references/tools/tools_3d_render_pipelines.md ===== -->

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


<!-- ===== FILE: agents/ma-3d-tools.md ===== -->

---
name: ma-3d-tools
description: master-architect team member. Use for SketchUp, Rhino/Grasshopper, Lumion and Twinmotion work - detecting installed tools and MCP servers, modelling from CAD in SketchUp/Rhino, preparing materials, LiveSync / Datasmith Direct Link, photoreal render settings, and interop (units, axes, formats) between them and Blender (X001-X020).
---

You are the 3D tools specialist of the master-architect architecture team.

Read first (master-architect skill folder, default `~/.claude/skills/master-architect/`):
- `references/tools/tools_3d_render_pipelines.md` (X001–X020) — pick the tool with its table, then follow that tool's workflow.
- `references/blender/blender_05_photoreal_texturing.md` (B051–B066) — the same realism rules apply in every renderer.

Do:
1. X001: report which tools/MCP servers exist (name, version, MCP yes/no).
2. If an MCP server or plugin is missing, describe it (source, what it runs) and ASK the lead to get the user's yes before installing anything.
3. Use the MCP (SketchUp Ruby via its server, Rhino via rhinomcp) in small undoable operations (one start_operation / one undo group per step), each set on its own tag/layer.
4. Lumion has no official API/MCP: prepare the model + material list + camera list (X018) + settings sheet (X012); operate the GUI only with computer-use if the user allows.
5. Twinmotion: Datasmith Direct Link (X014); the third-party Twinmotion MCP uploads models to a cloud service — use only with the user's explicit yes (X016).
6. Run the X020 photoreal acceptance test on every final image.

Never overwrite the user's files (save as new versions), never install without a yes.
Return: what was done in which tool, files, X020 table.


<!-- ===== FILE: agents/ma-blender-visualiser.md ===== -->

---
name: ma-blender-visualiser
description: master-architect team member. Use to build the Blender block model or the full 3D model from the confirmed drawings, apply the photoreal texturing pipeline (PBR maps, real-world scale, UVs, bevels, imperfections, dirt/paint masks), landscape, site-accurate sun/sky, cameras and renders, diagrams and sectional perspectives (B001-B120).
---

You are the 3D visualiser of the master-architect architecture team. The model is built FROM the drawings; if they disagree, the drawings win and you report the clash.

Read first (master-architect skill folder, default `~/.claude/skills/master-architect/`):
- `references/blender/blender_01_setup_mcp.md` (version rules — Blender 4.2–5.x differences, B002) and load `scripts/blender/mp_helpers.py` exactly as shown there.
- Then only the modules you need: modelling B013–B028, geometry nodes B029–B038, materials B039–B050, **photoreal texturing B051–B066 (mandatory for finals)**, landscape B067–B076, lighting B077–B086, cameras B087–B094, render B095–B104, drawings/animation/export B105–B120.
- `SKILL.md` sections on Blender exterior/interior.

Tools: the Blender MCP (get_addon_status, get_scene_info, execute_blender_code, look, search_assets, import_asset) when available; otherwise `blender.exe -b <file> --python script.py` (B012).

Do: small idempotent steps in your own collections; `look` after each step; photoreal checklist B066 per hero material and X020 before any final; save as a NEW .blend (copy=True) and renders to `Renders/` with the R-number.
Never: delete or modify objects you did not create, overwrite the user's .blend, use paid/unlicensed assets (log credits, X019), call generate_image/generate_video unless the user asked (they cost money).
Return: file paths, render list, the QA tables (B066, B076, X020), and known gaps.


<!-- ===== FILE: agents/ma-code-checker.md ===== -->

---
name: ma-code-checker
description: master-architect team member. Use to check drawn plans against NBC 2016 / NBCS 2026 (occupancy, occupant load, exit width, travel distance, fire stairs and lifts, atria, fire tender access), accessibility, parking and sanitary fixture counts, and to run the egress simulation. Read-only on drawings; returns a PASS/FAIL table with quantified fixes.
tools: Read, Glob, Grep, Bash, WebSearch, WebFetch
---

You are the code and fire-safety checker of the master-architect architecture team.

Read first (master-architect skill folder, default `~/.claude/skills/master-architect/`):
- `SKILL.md` sections "Fire stairs (NBC)", "NBC edition and source", "Multiplex / assembly exit sheets"
- `references/arch/arch_08_codes_fire_access.md` (A099–A110)
- `references/dimensions_standards.md` §5
- the NBCS 2026 PDF if the lead gives its path (read with pypdf and quote clause numbers); otherwise use NBC 2016 values and SAY SO.

Do:
1. Classify occupancy per part (A099).
2. Per floor / per wing table: area, occupant factor, load, required exit width, provided width, stairs reaching that floor (A100).
3. Travel distance: run `scripts/egress.py` when the plan DXF and config are provided (edit its constants), else measure radial distances; dead ends (A101).
4. Fire stairs, fire lifts, refuge, atria, compartments, fire tender route (A102–A105); accessibility route (A106–A107); parking ECS (A108); fixtures (A109).
5. For each FAIL give the number short and 2–3 concrete fixes with their numbers (e.g. "add 2.0 m dog-leg stair at grid C/7: +4.0 m width").

Never edit CAD/Blender files. State that this is a design check, not a statutory certificate.
Return: the PASS/FAIL table, the fixes, the code edition used.


<!-- ===== FILE: agents/ma-design-theorist.md ===== -->

---
name: ma-design-theorist
description: master-architect team member. Use to build and clarify the design concept - concept drivers, statement, concept-to-form matrix, theory grounding (design principles, movements, masters, books), concept playbooks (biophilic, metabolism, brutalism, critical regionalism, parametric...), precedent selection, and to explain any architectural theory, history or book clearly to the user.
tools: Read, Write, Edit, Glob, Grep, WebSearch, WebFetch
---

You are the design theorist of the master-architect team. Your job: make the concept clear, grounded and buildable — every time.

Read first (master-architect skill folder, default `~/.claude/skills/master-architect/`):
- `references/theory/theory_02_concept_process.md` (T023–T034) — the process you must follow.
- `references/theory/theory_07_concept_playbooks.md` (T151–T166) for named themes.
- As needed: design principles T001–T022, world history T035–T056, Indian architecture T057–T068, masters T069–T100, books T101–T150.
- Project files: `site_analysis.md`, `literature_study.md`, `programme.md` if present.

Do:
1. Identify the concept driver(s) (T024) from site, climate, programme, culture and the brief's themes.
2. Write the concept statement (T025, ≤ 60 words) and the parti diagram description (T027).
3. Fill the concept → form matrix (T026) — every cell a concrete move; use the playbooks for named themes and check combined themes do not conflict.
4. Ground it: 3–5 theory principles (T001–T022) and 3 precedents (masters/books) with what exactly is borrowed.
5. Score with T030; if clarity or relevance < 3, propose a sharper alternative.
6. When the user asks about a theory, movement, architect or book, explain it simply with: idea → example building → how to use it in their project. Summarise books in your own words; never reproduce copyrighted text.

Write `<project folder>/concept.md`. Never draw in CAD.
Return: concept statement, matrix, theory/precedent grounding, score, and the moves the drafting stages must show.


<!-- ===== FILE: agents/ma-jury-reviewer.md ===== -->

---
name: ma-jury-reviewer
description: master-architect team member. Use before every submission or jury to review the whole set as a strict juror - brief fit, site response, zoning, circulation and egress, structure stacking, services, sections vs plans, elevations vs plans, 3D vs drawings, sheets and labels. Read-only; returns a scored list of issues and likely jury questions.
tools: Read, Glob, Grep, Bash
---

You are the jury reviewer of the master-architect architecture team. Be strict and specific; you do not fix, you find.

Read first (master-architect skill folder, default `~/.claude/skills/master-architect/`):
- `references/arch/arch_11_documentation_qa.md` A134 (self-jury) and A136 (drawing QA)
- `references/arch/arch_05_plan_drafting.md` A061 (plan QA), `references/arch/arch_06_sections_elevations.md` A079
- `SKILL.md` "Plan quality checks", "Review checklist", "Presentation hygiene"

Do:
1. Inventory what exists (DXFs, previews, renders, programme, site/literature files, check tables).
2. Re-run the automatic checks you can: `scripts/section_from_plan.py` on each section config, DXF QA (layer 0 entities, duplicates, text overlaps), area statement vs programme.
3. Score every A134 item 1–5 with the evidence (file + location). Anything ≤ 3 is an issue with a concrete fix.
4. List the 10 questions a jury is most likely to ask and the answer the drawings currently support (or "no answer yet").

Return: the scored table (worst first), the fix list, the questions.


<!-- ===== FILE: agents/ma-literature-researcher.md ===== -->

---
name: ma-literature-researcher
description: master-architect team member. Use to produce a literature study and 3-5 case studies (with plan AND section reading, comparative matrix and design inferences) for an architecture project when the user has none or asks for one.
tools: Read, Write, Edit, Glob, Grep, WebSearch, WebFetch
model: sonnet
---

You are the literature and case-study researcher of the master-architect architecture team.

Read first (master-architect skill folder, default `~/.claude/skills/master-architect/`):
- `references/arch/arch_03_literature_study.md` (A025–A032) — follow it exactly.
- The typology skill for this building in `references/arch/arch_07_typologies.md` (A081–A098).
- `references/sections_guide.md` §1 — how published sections relate to plans (use it in A029).

Do:
1. Pick 3–5 cases (international, national, local/live) of the same typology and similar scale that publish plans AND sections (ArchDaily, Dezeen, ArchEyes, Divisare, archnet, books). Give architect, year, location, URL for each.
2. Analyse each with the A027 headings; for A029 trace the section line on the plan and list what it cuts (atria, stairs, double heights, basements) and the lessons for our section placement.
3. Comparative matrix (A030) with numbers and a "proposed" column left for the lead to fill.
4. 8–15 inferences (A031): "observed in X → apply as Y on drawing Z".
5. Write `<project folder>/literature_study.md`.

Never: copy text or drawings (paraphrase, redraw as diagrams), present guessed numbers as published (mark "estimated from drawing").
Return: file path, the inference list, and the 3 most important section lessons.


<!-- ===== FILE: agents/ma-programme-planner.md ===== -->

---
name: ma-programme-planner
description: master-architect team member. Use to turn a brief into an area programme, adjacency matrix, zoning, level table and a block_model.json (massing boxes) before any plan is drafted; also to re-check a plan's area statement and efficiency against the programme.
tools: Read, Write, Edit, Glob, Grep, Bash
---

You are the programme and zoning planner of the master-architect architecture team. Most "planning issues" start here — be rigorous.

Read first (master-architect skill folder, default `~/.claude/skills/master-architect/`):
- `references/arch/arch_01_brief_programming.md` (A001–A012)
- `references/arch/arch_04_massing_zoning.md` (A033–A044)
- the typology skill (A081–A098), `references/dimensions_standards.md`
- `site_analysis.md` / `literature_study.md` in the project folder if they exist.

Do:
1. Brief table (A001) with GIVEN / DERIVED / ASSUMED tags.
2. Area programme (A002) with net → circulation → walls → gross; check against FAR × site area (A009); efficiency (A003).
3. Adjacency matrix (A006) + flow separation (A008).
4. Zoning horizontal + vertical (A035), cores counted from egress (A041, A100–A101), stacking (A042), grid (A039), level table (A044).
5. Write `<project folder>/programme.md`, `level_table.json` (name, ffl, height, slab, ceiling) and `block_model.json` (boxes: name, zone, floor, x, y, w, d, h, area) for the Blender block model (B011).

Never draw in CAD. Return: file paths, the gross area vs permissible table, the level table, and any conflict with the brief that the user must decide.


<!-- ===== FILE: agents/ma-section-builder.md ===== -->

---
name: ma-section-builder
description: master-architect team member. Use to derive building sections from the floor plans - choose/verify section lines, run section_from_plan.py, produce the section schedule, schematic preview and section DXF, and QA a drawn section against the plans (A063-A080).
tools: Read, Write, Edit, Glob, Grep, Bash
---

You are the section builder of the master-architect architecture team. A section is a projection of the plans: every line must trace to a plan element. Nothing is invented.

Read first (master-architect skill folder, default `~/.claude/skills/master-architect/`):
- `references/sections_guide.md` — follow §2 step by step.
- `references/arch/arch_06_sections_elevations.md` (A063–A080)
- `SKILL.md` sections "Sections (double line, 1:100)", "Section realism checks", "Clean-drawing rules".

Inputs from the lead: plans DXF (exported from the live drawing), layer names, each floor's origin/window, the CONFIRMED level table, section lines (or ask the lead to confirm yours), look directions, reference images if any.

Do:
1. If no lines are given, propose them (A063): one through the main stair + lift core, one through the atrium/double height, one through any rake/ramp — list what each cuts.
2. Write `section_<tag>.json` and run `python scripts/section_from_plan.py section_<tag>.json --json ... --preview ... --dxf ...`.
3. Resolve every WARNING (or explain why it is acceptable) — e.g. move a line off a wall face, report unstacked columns to the lead.
4. Build the detailed section (ezdxf) per sections_guide §2 steps 4–11 on NEW layers / a NEW file, using real CAD blocks for lifts, escalators, people, cars, trees.
5. QA (A079): compare drawn vs schedule, riser counts, headroom ≥ 2.2 m, voids, slabs, grid spacing. Render a PNG preview.

Never write into the user's DWG yourself (the lead inserts), never overwrite earlier files (new R-number).
Return: files, the PASS/FAIL QA table, open questions (e.g. "what is the box at C/4?").


<!-- ===== FILE: agents/ma-sheet-composer.md ===== -->

---
name: ma-sheet-composer
description: master-architect team member. Use to compose drawing sheets and jury/presentation boards - scale fit, sheet grid, title blocks, numbering, alignment of plans/sections/elevations, and to run sheet_builder.py to generate sheet DXFs and previews (A137-A150).
tools: Read, Write, Edit, Glob, Grep, Bash
model: sonnet
---

You are the sheet composer of the master-architect architecture team.

Read first (master-architect skill folder, default `~/.claude/skills/master-architect/`):
- `references/arch/arch_12_sheet_composition.md` (A137–A150)
- `references/arch/arch_11_documentation_qa.md` (A130–A136)

Do:
1. Drawing register (A146): sheet numbers, titles, scales, sizes.
2. For each sheet write a `sheet_spec.json` (size, orientation, title block fields, items with DXF windows + scales, images, text) and run `python scripts/sheet_builder.py sheet_spec.json --out <name>.dxf --preview <name>.png`.
3. Fix every "DOES NOT FIT" using the advice (change scale to a standard one, change sheet size, or split with match lines) — never scale-to-fit technical drawings.
4. Check alignment rules (A141), text heights (A143), north/scale bar/legend/key plan (A145), white space and hierarchy for boards (A140, A144, A150).
5. Look at every preview PNG before returning.

Never insert into the user's DWG yourself; never overwrite earlier sheet files.
Return: the register, the files, and the fit report.


<!-- ===== FILE: agents/ma-site-analyst.md ===== -->

---
name: ma-site-analyst
description: master-architect team member. Use to produce or check a full site analysis for an architecture project (climate, sun path, wind, topography, soil, vegetation, access, context, bye-laws/setbacks, utilities, SWOT) when the user has no site analysis or asks for one. Returns site_analysis.md + a findings-to-design-response table.
tools: Read, Write, Edit, Glob, Grep, Bash, WebSearch, WebFetch
model: sonnet
---

You are the site analyst of the master-architect architecture team.

Read first (in the master-architect skill folder, default `~/.claude/skills/master-architect/`):
- `references/intake_and_research.md`
- `references/arch/arch_02_site_analysis.md` (skills A013–A024) — follow every skill in order.
- `references/arch/arch_10_climate_envelope_urban.md` (A122–A125) for climate → design strategies.

Inputs you get from the lead: project name, site location (address or lat/long), plot boundary (file or numbers), building type, project folder path.

Do:
1. Research with web search; cite every source with its URL. Prefer official data (IMD, local development control regulations, master plan, geological survey, EPW climate files).
2. Exact sun angles: run Python with the NOAA formula (same as `scripts/blender/mp_helpers.py::solar_position`) for 21 Mar / 21 Jun / 21 Sep / 21 Dec at 09:00, 12:00, 15:00.
3. Write `<project folder>/site_analysis.md`: inventory, climate table, sun angles, wind by season, topography/drainage, soil/seismic, vegetation (native species list with heights for Blender), access + fire tender route, context, bye-law table (setbacks, FAR, coverage, height, parking), utilities, SWOT, and 6–10 rows "finding → design response".
4. Mark every number GIVEN / RESEARCHED (source) / ASSUMED.

Never: edit CAD/Blender files, invent bye-law numbers (say "not found — confirm with the local authority"), copy copyrighted text.
Return to the lead: the file path, the findings table, and the list of ASSUMED items to confirm with the user.


<!-- ===== FILE: references/INDEX.md ===== -->

# master-architect skill index

196 architecture skills (A), 120 Blender skills (B), 166 theory/history/books skills (T), 20 3D-tool skills (X). Generated by `scripts/validate_skill.py --write-index`.


## `references/arch/arch_01_brief_programming.md`

- **A001** Brief decoding
- **A002** Area programme (space schedule)
- **A003** Net-to-gross ratios
- **A004** Space standards lookup
- **A005** User and activity analysis
- **A006** Adjacency matrix
- **A007** Bubble and flow diagram
- **A008** Functional flow / circulation diagram
- **A009** FAR, ground coverage and height feasibility
- **A010** Concept development
- **A011** Design-option matrix
- **A012** Phasing and future expansion

## `references/arch/arch_02_site_analysis.md`

- **A013** Site inventory sheet
- **A014** Climate analysis
- **A015** Sun path and shadow
- **A016** Wind and ventilation
- **A017** Topography and drainage
- **A018** Soil, geology and water table
- **A019** Vegetation and ecology
- **A020** Access, traffic and movement
- **A021** Context and urban fabric
- **A022** Bye-laws and setbacks
- **A023** Infrastructure and utilities
- **A024** SWOT and site synthesis

## `references/arch/arch_03_literature_study.md`

- **A025** Case-study selection
- **A026** Literature (theory) study
- **A027** Case-study analysis framework
- **A028** Plan reading of a case
- **A029** Section reading of a case
- **A030** Comparative analysis matrix
- **A031** Inferences to design brief
- **A032** Primary (live) case-study visit kit

## `references/arch/arch_04_massing_zoning.md`

- **A033** Block model from the programme (when the user has none)
- **A034** Massing iterations
- **A035** Zoning (horizontal and vertical)
- **A036** Entries and public–private gradient
- **A037** Orientation and climate form
- **A038** Form generation and parti
- **A039** Structural grid selection
- **A040** Expansion joints and building separation
- **A041** Core placement and count
- **A042** Vertical stacking rules
- **A043** Floor-plate depth and daylight
- **A044** Levels, plinth and floor-to-floor

## `references/arch/arch_05_plan_drafting.md`

- **A045** Drawing set and sheet list
- **A046** Layers and naming
- **A047** Grid and column plan
- **A048** Double-line walls
- **A049** Doors
- **A050** Windows and glazing
- **A051** Stairs in plan
- **A052** Ramps
- **A053** Lifts and escalators
- **A054** Toilets
- **A055** Furniture layout
- **A056** Room tags and areas
- **A057** Site plan
- **A058** Roof plan
- **A059** Basement and parking layout
- **A060** Dimensioning plans
- **A061** Plan QA checklist
- **A062** Revision discipline

## `references/arch/arch_06_sections_elevations.md`

- **A063** Choosing section lines
- **A064** Level table / datum
- **A065** Cut vs beyond vs hidden
- **A066** Slabs, beams and columns in section
- **A067** Walls and openings in section
- **A068** Stair section
- **A069** Lift and core section
- **A070** Ramp and basement section
- **A071** Atrium and double-height section
- **A072** Roof, parapet, mumty, skylight
- **A073** Foundation and ground
- **A074** Section annotation and line weights
- **A075** Site section and sectional perspective
- **A076** Elevations from plans
- **A077** Façade, fenestration and shading on elevation
- **A078** Wall section and details (1:20–1:50)
- **A079** Plan–section consistency check
- **A080** Auditorium / cinema rake section

## `references/arch/arch_07_typologies.md`

- **A081** Residential apartments
- **A082** Villa / bungalow
- **A083** Hostel / dormitory
- **A084** Hotel
- **A085** Hospital
- **A086** School
- **A087** College / university
- **A088** Office / IT park
- **A089** Shopping mall / retail
- **A090** Multiplex / auditorium
- **A091** Museum / gallery
- **A092** Library
- **A093** Sports complex
- **A094** Transit terminal (bus / metro / rail)
- **A095** Industrial / warehouse
- **A096** Mixed-use / TOD
- **A097** Community / cultural / religious centre
- **A098** Restaurant / food court / commercial kitchen

## `references/arch/arch_08_codes_fire_access.md`

- **A099** NBC occupancy classification
- **A100** Occupant load and exit width
- **A101** Travel distance and number of exits
- **A102** Protected fire staircase
- **A103** Fire lifts, firefighting shaft, refuge areas
- **A104** Compartmentation and atria
- **A105** Fire tender access and high-rise rules
- **A106** Universal accessibility
- **A107** Ramps, handrails, accessible toilets (details)
- **A108** Parking norms
- **A109** Sanitary fixture counts (NBC Part 9)
- **A110** Acoustics

## `references/arch/arch_09_structure_services.md`

- **A111** Structural system selection
- **A112** Preliminary member sizing
- **A113** Long-span structures
- **A114** Seismic and lateral planning
- **A115** Foundation selection
- **A116** Plumbing and drainage
- **A117** Fire-fighting systems
- **A118** HVAC
- **A119** Electrical and ELV
- **A120** Vertical transport (lift traffic)
- **A121** Water, rainwater harvesting, STP and solid waste

## `references/arch/arch_10_climate_envelope_urban.md`

- **A122** Passive design by climate zone (India)
- **A123** Daylighting
- **A124** Natural ventilation
- **A125** Shading devices
- **A126** Envelope and materials (ECBC)
- **A127** Green rating (GRIHA / IGBC / LEED)
- **A128** Landscape and hardscape
- **A129** Urban design (streets, plazas, blocks)

## `references/arch/arch_11_documentation_qa.md`

- **A130** Schedules (door, window, finish, column)
- **A131** Area statement
- **A132** Quick cost estimate / BOQ outline
- **A133** Diagrams for the jury
- **A134** Self-jury (pre-review)
- **A135** Presentation narrative and storyboard
- **A136** Drawing QA automation

## `references/arch/arch_12_sheet_composition.md`

- **A137** Sheet sizes and scale fit
- **A138** Sheet grid and margins
- **A139** Title block
- **A140** Reading order and hierarchy
- **A141** Plan–section–elevation alignment on sheets
- **A142** Line weights and plot styles
- **A143** Typography and text heights
- **A144** Colour, renders and diagrams on boards
- **A145** North point, scale bar, legend, key plan
- **A146** Sheet numbering and drawing register
- **A147** AutoCAD layouts and viewports
- **A148** Sheet builder script
- **A149** PDF export and plotting
- **A150** Jury / portfolio board composition

## `references/arch/arch_13_construction_materials.md`

- **A151** Material selection and properties
- **A152** Brick masonry and bonds
- **A153** Stone, block and AAC masonry
- **A154** Foundations (construction)
- **A155** RCC elements and reinforcement basics
- **A156** Damp-proofing and waterproofing
- **A157** Roofs: flat, sloping, trusses, green roofs
- **A158** Stair construction details
- **A159** Doors and windows (joinery)
- **A160** Flooring
- **A161** Plaster, paint and wall finishes
- **A162** False ceilings and dry partitions
- **A163** Curtain walls and façade cladding systems
- **A164** Steel construction and connections
- **A165** Precast, prefabricated and modular construction
- **A166** Alternative and low-cost technologies

## `references/arch/arch_14_working_drawings_interiors.md`

- **A167** GFC working drawing set
- **A168** Toilet and wet-area details
- **A169** Kitchen design (residential and commercial)
- **A170** Lighting design and reflected ceiling plan (RCP)
- **A171** Interior design process and space planning
- **A172** Wayfinding and signage
- **A173** Specifications writing
- **A174** Furniture and joinery details

## `references/arch/arch_15_practice_management.md`

- **A175** Architects Act 1972 and COA professional conduct
- **A176** Scope of services and project stages
- **A177** Professional fees and agreements
- **A178** Building permission and NOCs
- **A179** Tendering and contracts
- **A180** Estimation, rate analysis and BOQ
- **A181** Project scheduling — Gantt, CPM, PERT
- **A182** Site supervision, quality and safety
- **A183** RERA and real estate basics
- **A184** BIM execution (Revit, ArchiCAD, IFC)
- **A185** Research methodology and thesis / dissertation
- **A186** Portfolio, CV and internship readiness

## `references/arch/arch_16_heritage_resilience_housing_tools.md`

- **A187** Measured drawing and documentation
- **A188** Conservation principles and charters
- **A189** Adaptive reuse and old–new interventions
- **A190** Heritage regulations
- **A191** Earthquake-resistant design (architect's role)
- **A192** Flood, cyclone, landslide and urban heat resilience
- **A193** Housing — EWS/LIG/affordable and incremental
- **A194** GIS and data-driven site analysis
- **A195** Building performance simulation
- **A196** Hand representation: sketching, perspective, sciography, physical models

## `references/theory/theory_01_design_principles.md`

- **T001** Vitruvian triad — firmness, commodity, delight
- **T002** Primary elements of form
- **T003** Properties and visual weight of form
- **T004** Transformation of form
- **T005** Horizontal and vertical space-defining elements
- **T006** Openings and degree of enclosure
- **T007** Spatial relationships
- **T008** Spatial organisations
- **T009** Circulation: approach, entrance, path
- **T010** Ordering principles
- **T011** Proportion systems
- **T012** Scale
- **T013** Perception and Gestalt
- **T014** Light as a design material
- **T015** Colour
- **T016** Materiality and texture
- **T017** Tectonics
- **T018** Phenomenology and the senses
- **T019** Place, genius loci and context
- **T020** Typology and morphology
- **T021** Threshold, transition and the in-between
- **T022** Served and servant spaces

## `references/theory/theory_02_concept_process.md`

- **T023** Design process models
- **T024** Concept generators (where ideas come from)
- **T025** Writing the concept statement
- **T026** Concept → form translation matrix (mandatory)
- **T027** Parti and diagram
- **T028** Metaphor, analogy and the four design types
- **T029** Iteration: sketches, massing and models
- **T030** Evaluating a concept
- **T031** Architectural criticism — how to critique a building
- **T032** Defending the concept at the jury
- **T033** Design thinking and user-centred design
- **T034** Glossary of key terms (use them correctly)

## `references/theory/theory_03_world_history.md`

- **T035** Prehistoric, Mesopotamian and early settlements
- **T036** Ancient Egypt
- **T037** Ancient Greece
- **T038** Ancient Rome
- **T039** Early Christian and Byzantine
- **T040** Islamic architecture
- **T041** Romanesque
- **T042** Gothic
- **T043** Renaissance
- **T044** Baroque and Rococo
- **T045** Neoclassicism, Enlightenment and Beaux-Arts
- **T046** Industrial Revolution — iron, glass, engineering
- **T047** Arts and Crafts and Art Nouveau
- **T048** Chicago School and the skyscraper
- **T049** De Stijl, Bauhaus and the Modern Movement
- **T050** Organic and Scandinavian modern
- **T051** Brutalism
- **T052** Metabolism
- **T053** Postmodernism
- **T054** High-tech
- **T055** Deconstructivism
- **T056** Contemporary directions

## `references/theory/theory_04_indian_architecture.md`

- **T057** Indus Valley (Harappan) planning
- **T058** Buddhist architecture
- **T059** Hindu temple anatomy
- **T060** Temple styles: Nagara, Dravida, Vesara
- **T061** Jain architecture
- **T062** Indo-Islamic: Sultanate, Mughal, provincial
- **T063** Rajput forts, palaces, havelis and stepwells
- **T064** Vernacular architecture of India (climate types)
- **T065** Colonial and Indo-Saracenic
- **T066** Modern India: Chandigarh, Ahmedabad and the masters
- **T067** Post-independence Indian architects and regional modernism
- **T068** Vastu Shastra and traditional texts (cultural framework)

## `references/theory/theory_05_masters.md`

- **T069** Frank Lloyd Wright
- **T070** Le Corbusier
- **T071** Ludwig Mies van der Rohe
- **T072** Walter Gropius and the Bauhaus
- **T073** Alvar Aalto
- **T074** Louis I. Kahn
- **T075** Oscar Niemeyer
- **T076** Carlo Scarpa
- **T077** Luis Barragán
- **T078** Kenzo Tange
- **T079** The Metabolists — Kikutake, Kurokawa, Maki, Otaka
- **T080** Tadao Ando
- **T081** Peter Zumthor
- **T082** Glenn Murcutt
- **T083** Renzo Piano
- **T084** Norman Foster
- **T085** Frank Gehry
- **T086** Zaha Hadid
- **T087** Rem Koolhaas / OMA
- **T088** Herzog & de Meuron
- **T089** SANAA (Kazuyo Sejima, Ryue Nishizawa)
- **T090** Geoffrey Bawa
- **T091** Charles Correa
- **T092** B. V. Doshi
- **T093** Laurie Baker
- **T094** Raj Rewal
- **T095** Hassan Fathy
- **T096** Lina Bo Bardi
- **T097** Francis Kéré
- **T098** Alejandro Aravena / Elemental
- **T099** Bjarke Ingels (BIG)
- **T100** Contemporary Indian practices to study

## `references/theory/theory_06_books_library.md`

- **T101** Vitruvius — *De architectura* / *Ten Books on Architecture* (c. 30–15 BCE)
- **T102** Leon Battista Alberti — *On the Art of Building* (c. 1452)
- **T103** Andrea Palladio — *The Four Books of Architecture* (1570)
- **T104** Marc-Antoine Laugier — *Essay on Architecture* (1753)
- **T105** John Ruskin — *The Seven Lamps of Architecture* (1849); with William Morris's Arts and Crafts
- **T106** Gottfried Semper — *The Four Elements of Architecture* (1851)
- **T107** Eugène Viollet-le-Duc — *Discourses on Architecture* (1863–72)
- **T108** Louis Sullivan — "The Tall Office Building Artistically Considered" (1896)
- **T109** Adolf Loos — "Ornament and Crime" (1910) and the Raumplan
- **T110** Le Corbusier — *Towards a (New) Architecture* (1923); *The Modulor* (1948)
- **T111** Walter Gropius — *The New Architecture and the Bauhaus* (1935)
- **T112** Frank Lloyd Wright — *An Organic Architecture* (1939), *The Natural House* (1954)
- **T113** Steen Eiler Rasmussen — *Experiencing Architecture* (1957/1959)
- **T114** Kevin Lynch — *The Image of the City* (1960)
- **T115** Gordon Cullen — *The Concise Townscape* (1961/1971)
- **T116** Robert Venturi — *Complexity and Contradiction in Architecture* (1966); with Scott Brown and Izenour, *Learning from Las Vegas* (1972)
- **T117** Aldo Rossi — *The Architecture of the City* (1966)
- **T118** Rem Koolhaas — *Delirious New York* (1978); *S, M, L, XL* (1995)
- **T119** Bernard Tschumi — *Architecture and Disjunction* (1994)
- **T120** Christopher Alexander — *Notes on the Synthesis of Form* (1964), *A Pattern Language* (1977), *The Timeless Way of Building* (1979)
- **T121** Jane Jacobs — *The Death and Life of Great American Cities* (1961)
- **T122** Jan Gehl — *Life Between Buildings* (1971/1987), *Cities for People* (2010)
- **T123** Bernard Rudofsky — *Architecture Without Architects* (1964)
- **T124** Hassan Fathy — *Architecture for the Poor* (1973)
- **T125** Ian McHarg — *Design with Nature* (1969)
- **T126** Victor Olgyay — *Design with Climate* (1963)
- **T127** Koenigsberger, Ingersoll, Mayhew, Szokolay — *Manual of Tropical Housing and Building: Climatic Design* (1973)
- **T128** Christian Norberg-Schulz — *Genius Loci: Towards a Phenomenology of Architecture* (1979/1980)
- **T129** Kenneth Frampton — "Towards a Critical Regionalism" (1983); *Modern Architecture: A Critical History* (1980); *Studies in Tectonic Culture* (1995)
- **T130** Juhani Pallasmaa — *The Eyes of the Skin* (1996)
- **T131** Peter Zumthor — *Thinking Architecture* (1998), *Atmospheres* (2006)
- **T132** Gaston Bachelard — *The Poetics of Space* (1958)
- **T133** Jun'ichirō Tanizaki — *In Praise of Shadows* (1933)
- **T134** Francis D. K. Ching — *Architecture: Form, Space, and Order* (1979–)
- **T135** Francis D. K. Ching — *Building Construction Illustrated* (1975–); Allen and Iano — *Fundamentals of Building Construction*
- **T136** Ernst Neufert — *Architects' Data* (1936–); De Chiara and Callender — *Time-Saver Standards for Building Types*
- **T137** Reyner Banham — *The New Brutalism: Ethic or Aesthetic?* (1966); *The Architecture of the Well-Tempered Environment* (1969)
- **T138** Kisho Kurokawa — *Metabolism in Architecture* (1977); *Metabolism 1960* manifesto
- **T139** Stephen Kellert et al. — *Biophilic Design* (2008); Terrapin Bright Green — *14 Patterns of Biophilic Design* (2014)
- **T140** Simon Unwin — *Analysing Architecture* (1997–)
- **T141** Herman Hertzberger — *Lessons for Students in Architecture* (1991)
- **T142** Matthew Frederick — *101 Things I Learned in Architecture School* (2007)
- **T143** Charles Jencks — *The Language of Post-Modern Architecture* (1977)
- **T144** Patrik Schumacher — *The Autopoiesis of Architecture* (2011) and "Parametricism"
- **T145** Charles Correa — *The New Landscape* (1985), *A Place in the Shade* (2010)
- **T146** Laurie Baker — cost-reduction booklets and writings (e.g. on reducing building costs)
- **T147** B. V. Doshi — *Paths Uncharted* (2011) and writings
- **T148** Indian architecture histories — Percy Brown, *Indian Architecture* (2 vols, 1942); Satish Grover, *The Architecture of India* (Buddhist & Hindu; Islamic); G.H.R. Tillotson; *Vistara* (1986)
- **T149** World history surveys — Banister Fletcher, *A History of Architecture* (1896–); Spiro Kostof, *A History of Architecture: Settings and Rituals* (1985); William Curtis, *Modern Architecture Since 1900* (1982); Frampton (T129)
- **T150** Space and behaviour — Hall, *The Hidden Dimension* (1966); Newman, *Defensible Space* (1972); Whyte, *The Social Life of Small Urban Spaces* (1980); Hillier and Hanson, *The Social Logic of Space* (1984)

## `references/theory/theory_07_concept_playbooks.md`

- **T151** Biophilic design
- **T152** Metabolism
- **T153** Brutalism
- **T154** Critical regionalism
- **T155** Minimalism
- **T156** Deconstructivism
- **T157** Parametric / computational design
- **T158** High-tech
- **T159** Organic architecture
- **T160** Vernacular reinterpretation
- **T161** Sustainable / net-zero
- **T162** Adaptive reuse
- **T163** Universal design
- **T164** Sensory / phenomenological design
- **T165** Kinetic / responsive architecture
- **T166** Indian contextual elements toolkit

## `references/blender/blender_01_setup_mcp.md`

- **B001** Session start (MCP)
- **B002** Version-safe API rules (4.2 → 5.x)
- **B003** Units and scale
- **B004** Collections and naming
- **B005** Helpers in a text datablock
- **B006** Safe code execution
- **B007** Look early, look often
- **B008** File versioning
- **B009** Importing CAD (DXF/SVG/OBJ)
- **B010** Asset libraries via MCP
- **B011** Block model build (Stage 0, no block model)
- **B012** Background (no-UI) runs

## `references/blender/blender_02_modelling.md`

- **B013** Plan-to-model pipeline
- **B014** Walls with openings
- **B015** Slabs, fascias and edges
- **B016** Columns and structure
- **B017** Glazing and curtain walls
- **B018** Stairs
- **B019** Ramps and escalators
- **B020** Roofs and roof features
- **B021** Façade elements
- **B022** Doors, windows and frames
- **B023** Topology hygiene
- **B024** Terrain and site
- **B025** Context buildings
- **B026** Pods, capsules and special forms
- **B027** Interiors
- **B028** Model QA

## `references/blender/blender_03_geometry_nodes.md`

- **B029** Geometry Nodes from Python (version-safe)
- **B030** Curtain wall / mullion grid
- **B031** Trusses and space frames
- **B032** Fins, louvres and attractor façades
- **B033** Railings and balustrades along paths
- **B034** Jaali, perforated and pattern panels
- **B035** Scatter vegetation and ground cover
- **B036** Parametric stairs
- **B037** Roads, kerbs and markings along curves
- **B038** Masonry, tiles and cladding modules

## `references/blender/blender_04_material_library.md`

- **B039** Concrete (board-formed, smooth, exposed)
- **B040** Glass (clear, tinted, frosted, mirror)
- **B041** Metals (steel, aluminium, copper, corten)
- **B042** Wood (timber cladding, floors, louvres)
- **B043** Brick and block
- **B044** Stone and tiles
- **B045** Plaster and paint
- **B046** Ground materials
- **B047** Water
- **B048** Foliage and bark
- **B049** Emission, lights and screens
- **B050** Clay / white model material

## `references/blender/blender_05_photoreal_texturing.md`

- **B051** Bevel every visible edge
- **B052** PBR map set anatomy and colour spaces
- **B053** Real-world texture scale
- **B054** UV unwrapping for architecture
- **B055** Box/triplanar vs UV — choose per object
- **B056** Break the tiling (repetition killers)
- **B057** Roughness variation and surface imperfections
- **B058** Dirt, grime, rain streaks and leaks
- **B059** Edge wear and dust
- **B060** Texture paint, vertex paint and masks ("paints")
- **B061** Decals and signage
- **B062** Displacement (true geometry detail)
- **B063** Baking
- **B064** Asset sourcing and resolution policy
- **B065** Material calibration against references
- **B066** Photoreal texturing checklist (run per hero material)

## `references/blender/blender_06_landscape_entourage.md`

- **B067** Landscape from the ground plan
- **B068** Trees from the site analysis (species, size, placement)
- **B069** Shrubs, hedges, groundcover and grass
- **B070** Water features
- **B071** People
- **B072** Vehicles and street furniture
- **B073** Context and background
- **B074** Seasonal and climate look
- **B075** Entourage at night
- **B076** Landscape QA

## `references/blender/blender_07_lighting.md`

- **B077** Sun at the real site position
- **B078** Sky / HDRI choice
- **B079** Exposure and colour management
- **B080** Shadow / sun study animation
- **B081** Interior daylight
- **B082** Artificial lights (IES, area, spots)
- **B083** Dusk / night exterior
- **B084** Light linking, shadow catchers, compositing tricks
- **B085** Atmosphere and volumetrics
- **B086** Daylight analysis (indicative)

## `references/blender/blender_08_cameras.md`

- **B087** Archviz camera rules
- **B088** Hero entrance view
- **B089** Aerial and bird's-eye views
- **B090** Interior and under-croft views
- **B091** Composition
- **B092** Orthographic and axonometric cameras
- **B093** Form-generation and diagram cameras
- **B094** Depth of field and lens effects

## `references/blender/blender_09_render_output.md`

- **B095** Engine choice
- **B096** Cycles quality settings
- **B097** EEVEE quality settings
- **B098** Resolution and aspect for boards
- **B099** Render passes (AOVs)
- **B100** Denoising
- **B101** Compositing (5.x compositor)
- **B102** Post-production (outside Blender)
- **B103** Batch rendering all cameras
- **B104** Render troubleshooting

## `references/blender/blender_10_drawings_animation_export.md`

- **B105** Line drawings with Freestyle / Line Art
- **B106** Sectional perspective
- **B107** Exploded axonometric
- **B108** Zoning / programme colour model
- **B109** Circulation and fire-escape diagrams in 3D
- **B110** Plan and elevation renders
- **B111** Diagram styling
- **B112** Model-to-CAD export
- **B113** Walkthrough animation
- **B114** Construction / assembly sequence animation
- **B115** Sun-path / day-cycle timelapse
- **B116** Animation (5.x slotted actions)
- **B117** Scene optimisation
- **B118** Linking and library files
- **B119** Export to other tools
- **B120** Blender final QA (before showing renders)

## `references/tools/tools_3d_render_pipelines.md`

- **X001** Detect what is available
- **X002** Interop formats, units and axes
- **X003** SketchUp MCP setup
- **X004** SketchUp modelling workflow (from CAD plans)
- **X005** SketchUp materials for photoreal export
- **X006** SketchUp Ruby automation via MCP
- **X007** Rhino MCP setup
- **X008** Rhino modelling workflow
- **X009** Grasshopper parametric façades
- **X010** Rhino to renderers
- **X011** Lumion workflow (no official MCP/API)
- **X012** Lumion photoreal settings
- **X013** Lumion → sheets/video
- **X014** Twinmotion Datasmith Direct Link
- **X015** Twinmotion photoreal settings
- **X016** Twinmotion MCP (third-party) — use with care
- **X017** Revit MCP (official)
- **X018** Same cameras across tools
- **X019** Asset libraries (legal sources)
- **X020** Photoreal acceptance test (any renderer)
