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
