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
