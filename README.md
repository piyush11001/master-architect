# Master Architect — AI skill for architects (v3, 2026-12-04)

An Agent Skill (open `SKILL.md` standard) that turns an AI into a senior architect + CAD technician + services coordinator + 3D visualiser: programme → zoning → plans → services → plan-derived sections → elevations → sheets → photoreal 3D.

**Contents**
- `master-architect/SKILL.md` — entry point: the two Stage-0 questions, workflow, module router, agent team, all proven drafting rules.
- 196 architecture & design skills (A001–A196): construction & materials, working drawings & interiors, professional practice (Architects Act, fees, approvals, tenders, estimation, RERA, BIM, thesis), heritage, disaster resilience, housing, GIS, simulation, hand representation, plus brief/programme, site analysis, literature study, block model/zoning, plan drafting, sections & elevations, 18 typologies, NBC fire/egress/accessibility, structure & services, climate/envelope/landscape/urban, documentation & QA, sheet composition.
- 166 theory skills (T001–T166): design principles, concept process, world + Indian history, 32 masters, 50 essential books summarised, 16 concept playbooks.
- 120 Blender skills (B001–B120): Blender 4.2–5.x API rules, modelling from drawings, Geometry Nodes, materials, **photoreal texturing pipeline (maps, real scale, UVs, paint, imperfections)**, landscape, site-accurate lighting, cameras, rendering, drawings from 3D, animation, export.
- 20 tool skills (X001–X020): SketchUp MCP, Rhino MCP/Grasshopper, Lumion (LiveSync), Twinmotion (Datasmith Direct Link, path tracer), Revit MCP, interop, assets, photoreal acceptance test.
- 10 agents (`master-architect/agents/`): design theorist, site analyst, literature researcher, programme planner, code checker, section builder, sheet composer, Blender visualiser, 3D tools, jury reviewer.
- Scripts (tested): `section_from_plan.py` (sections from plans), `sheet_builder.py` (sheet fit + layout), `blender/mp_helpers.py` (version-safe Blender helpers), `validate_skill.py` (checks everything), plus the proven mall pipeline scripts.

## Install

| AI | How |
|---|---|
| **Claude Code** (CLI / desktop Code tab) | `powershell -ExecutionPolicy Bypass -File .\install.ps1` (Windows) or `sh install.sh` → skill in `~/.claude/skills/master-architect`, agents in `~/.claude/agents` |
| **Claude.ai / Claude desktop chat** | Settings → Capabilities → Skills → upload a zip of the `master-architect/` folder (or run `python build_package.py` → `dist/master-architect-skill.zip`) |
| **OpenAI Codex CLI** | `install.ps1 -Target codex` (→ `~/.codex/skills/master-architect`) |
| **GitHub Copilot CLI / coding agent** | `install.ps1 -Target copilot` (→ `~/.copilot/skills`), or copy `master-architect/` into a repo's `.github/skills/` |
| **Cursor / Windsurf / Gemini CLI / other agents** | copy `master-architect/` into the project and point the agent's rules file (`AGENTS.md`, `GEMINI.md`, `.cursor/rules`) at `master-architect/SKILL.md` |
| **ChatGPT custom GPT / Gemini Gem / any chat AI** | paste `universal/SYSTEM_PROMPT.md` into the instructions and upload `universal/master-architect_all_in_one.md` as knowledge |

Python for the scripts: `pip install ezdxf shapely matplotlib` (Blender scripts run inside Blender).

Verify: `python master-architect/scripts/validate_skill.py --run-tests --blender "C:\Program Files\Blender Foundation\Blender 5.2\blender.exe"`

## Sources used for the research
Section method: Columbia CDP orthographic drawing module, Illustrarch section guides, Aalto "Projection and Section", Designing Buildings wiki, Autodesk section-line docs, United-BIM coordination checklist (full list in `references/sections_guide.md`). Planning numbers cross-checked against open GitHub skill sets (Abhinavbwj/Skills-Architects, Urban-Design-Skills-Claude — MIT; AlpacaLabsLLC/skills-for-architects — MIT); Blender 5.x API differences cross-checked against TMHSDigital/Blender-Developer-Tools (facts only, no text reused) and verified live in Blender 5.2. Tool workflows: Lumion LiveSync and Twinmotion Datasmith docs, rhinomcp and SketchUp MCP project pages. All text written fresh for this skill.

## Notes
- Third-party CAD blocks (e.g. the escalator side elevation used by `sections_r11.py`) are not redistributed: download them yourself from the source named in SKILL.md and respect their licences.
- The older `build_r*.py` / `sections*.py` scripts come from a real mall project: their paths are placeholders (`<WORK_DIR>`, `<PROJECT_DIR>`) — edit the constants at the top before running.
- Planning numbers are design defaults; always check the current codes (NBC/NBCS, local bye-laws, COA notifications) for real projects.

## License
MIT — see [LICENSE](LICENSE). You may use, modify and share this skill freely, keeping the copyright notice. The book entries are original summaries; the books themselves remain under their authors' and publishers' copyright. Building codes and standards cited (NBC, IS codes, COA rules) belong to their issuing bodies — always check the official current text.
