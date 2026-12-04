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
