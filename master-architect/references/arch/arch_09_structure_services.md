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
