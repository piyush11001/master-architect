# Stage 0 — project intake (ask EVERY new project)

## The two mandatory questions
Ask both at the start of every NEW project (not on revisions of the same project), before any drawing. In Claude Code use AskUserQuestion; in any other AI ask them as plain numbered questions and wait.

**Q1 — Block model.** "Do you have a block / massing model for this project?"
- Yes — CAD file (DWG/DXF): ask for the path; read it (SKILL.md "Reading the DWG").
- Yes — 3D file (Blender / SketchUp / Rhino / Revit): ask for the path; import (B009, X002).
- Yes — photos/sketch of a physical model: ask for the images; trace footprint + heights, confirm numbers.
- No — make it for me → run **A033** (block model from the programme) + **B011** (build it in Blender), show it, get a yes.

**Q2 — Site analysis and literature study.** "Do you have a site analysis and a literature / case study?"
- Both: ask for the files/sheets; extract the findings table (A024) and inferences (A031).
- Only site analysis → do the literature study yourself (A025–A031).
- Only literature study → do the site analysis yourself (A013–A024).
- Neither — do both for me → run both, site analysis first.

If the user says "skip" or urges you on: proceed with your own versions, label every item "assumed — confirm", and list them once in the stage summary.

## Doing it yourself — outputs and order
1. **Brief + programme** (A001–A004) — always.
2. **Site analysis** (A013–A024): web search for climate (IMD / EPW / weatherspark), sun path for the coordinates (`mp.solar_position` gives exact angles), wind rose, bye-laws of the city (DCR/UDCPR/master plan), soil/seismic zone, context maps. Output `site_analysis.md` + one sheet PNG (sheet builder A148) + the "finding → design response" table.
3. **Literature study** (A025–A031): 3–5 cases via web search (ArchDaily, Dezeen, ArchEyes, archnet, books), each with plans AND sections, analysed with the A027 framework, comparative matrix (A030), 8–15 inferences (A031). Output `literature_study.md` + comparison sheet. Cite every source; redraw, never copy drawings.
4. **Block model** (A033 + B011) from programme + site envelope + inferences: `block_model.json` + Blender massing + top/axo renders.
5. Confirm with the user, then continue to zoning (A035) and the normal deliverables.

## Recording answers
Write `project_intake.md` next to the project files: date, the two answers, file paths given, what you produced, assumptions. On a later session of the same project, read it instead of asking again.
