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
