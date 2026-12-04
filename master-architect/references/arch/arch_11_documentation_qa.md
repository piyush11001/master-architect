# Architecture skills 11 — Documentation, schedules and QA (A130–A136)

### A130 · Schedules (door, window, finish, column)
**Use:** every final set.
**Do:** door: tag, size W × H, type (flush, glazed, fire 2 h, roller shutter), material, frame, hardware, qty per floor. Window: tag, W × H, sill, type (casement, sliding, fixed, ventilator), glass, qty. Finish: room, floor, skirting, wall, ceiling (height). Column: tag, size, grid, floors. Generate from the drawn tags (count by script, never by hand).
**Check:** tags on plans = rows in schedules (scripted count).

### A131 · Area statement
**Use:** every set (and the user's NBCS xlsx workbook — see SKILL.md).
**Do:** per floor: carpet, built-up (incl. walls), FAR area (excl. exempt: parking, services, staircases as per local DCR), ground coverage, totals vs permissible; programme vs drawn (± %), efficiency (A003).
**Check:** drawn areas computed from the CAD polygons, not typed.

### A132 · Quick cost estimate / BOQ outline
**Use:** when asked for cost or feasibility.
**Do:** plinth-area rate × BUA by category (basement, superstructure, façade premium, services 25–35 % of civil for AC buildings, landscape, external works, contingency 5–10 %); quote the rate source (CPWD PAR, local SOR) and year; BOQ outline by trade if needed.
**Check:** say it is a ± 20–25 % concept estimate.

### A133 · Diagrams for the jury
**Use:** concept and analysis boards.
**Do:** concept diagram, form-generation steps (A038), zoning (colour), circulation (flows A008), structure (exploded grid), services (vertical shafts), climate (sun/wind arrows on section), sustainability, fire-escape diagram. Clean vector style, one colour per system, consistent legend.
**Check:** each diagram answers one question in its title.

### A134 · Self-jury (pre-review)
**Use:** before every submission or jury (mandatory for the user).
**Do:** walk through as a juror: brief fulfilled? site response? zoning logic? circulation + egress (NBC numbers)? structure stacking? services shafts? sections match plans (A079)? elevations match plans? 3D matches drawings? labels, scales, north, title blocks? Score 1–5 per item; list the top 10 likely questions + answers.
**Check:** fix every item scoring ≤ 3 before handing over.

### A135 · Presentation narrative and storyboard
**Use:** planning the boards / slide deck.
**Do:** story: context → problem → research (site, literature) → concept → form → plans → sections → elevations → details/services → 3D → conclusion. 1 idea per board; hero render on the first board; drawings at true scale.
**Check:** the sheet order (A140) follows the story.

### A136 · Drawing QA automation
**Use:** any CAD output before handing over.
**Do:** script checks on the DXF: entities on layer 0, duplicate overlapping entities, unclosed poché polylines, text overlaps (bbox), dims whose measurement ≠ override, empty layers, blocks missing, objects far from the drawing extents (stray points).
**Check:** zero errors or each exception explained.
