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
