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
