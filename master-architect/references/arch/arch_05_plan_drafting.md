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
