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
