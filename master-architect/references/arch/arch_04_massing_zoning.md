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
