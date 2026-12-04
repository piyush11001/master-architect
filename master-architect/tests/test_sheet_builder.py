"""Self-test for scripts/sheet_builder.py.  Run: python tests/test_sheet_builder.py [out_dir]
Needs tests/test_section_from_plan.py to have produced test_plans.dxf in the same out_dir (it is
re-created here if missing)."""
import os
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'scripts'))
import ezdxf  # noqa: E402
import sheet_builder as sb  # noqa: E402

OUT = os.path.abspath(sys.argv[1]) if len(sys.argv) > 1 else tempfile.mkdtemp(prefix='sb_')
os.makedirs(OUT, exist_ok=True)
plans = os.path.join(OUT, 'test_plans.dxf')
if not os.path.exists(plans):
    subprocess.run([sys.executable, os.path.join(HERE, 'test_section_from_plan.py'), OUT], check=True,
                   stdout=subprocess.DEVNULL)
fails = []


def check(name, cond, info=''):
    print(('PASS ' if cond else 'FAIL ') + name + (f'  [{info}]' if info else ''))
    if not cond:
        fails.append(name)


spec = {
    'project': 'TEST MALL', 'size': 'A1', 'orientation': 'landscape',
    'title_block': {'width': 180, 'fields': {'sheet_title': 'PLANS', 'sheet_no': 'A-201', 'date': '2026-12-04', 'rev': 'R1'}},
    'items': [
        {'type': 'dxf', 'title': 'GROUND FLOOR PLAN', 'dxf': plans, 'window': [-1, -4, 31, 16], 'scale': 100},
        {'type': 'dxf', 'title': 'FIRST FLOOR PLAN', 'dxf': plans, 'window': [49, -4, 81, 16], 'scale': 100},
        {'type': 'text', 'title': 'NOTES', 'text': '1. All dimensions in mm.\\P2. Levels in m.', 'width_mm': 120, 'height_mm': 60},
        {'type': 'box', 'title': 'KEY PLAN', 'width_mm': 80, 'height_mm': 60},
        {'type': 'dxf', 'title': 'SITE PLAN (too big at 1:50)', 'dxf': plans, 'window': [-1, -4, 81, 16], 'scale': 50},
        {'type': 'dxf', 'title': 'GF AGAIN', 'dxf': plans, 'window': [-1, -4, 31, 16], 'scale': 100},
        {'type': 'dxf', 'title': 'L1 AGAIN', 'dxf': plans, 'window': [49, -4, 81, 16], 'scale': 100},
    ],
}
dr, sheets, report = sb.layout(spec)
check('A1 drawable width ~ 615 mm', 600 < dr['x1'] - dr['x0'] < 630, dr['x1'] - dr['x0'])
st = {r['item']: r for r in report}
check('1:100 plan 32 x 20 m -> 320 x 200 mm FIT OK', st['GROUND FLOOR PLAN']['status'] == 'FIT OK' and st['GROUND FLOOR PLAN']['size_mm'] == [320.0, 200.0])
adv = st['SITE PLAN (too big at 1:50)']
check('oversize item reported with advice', adv['status'] == 'DOES NOT FIT' and adv['advice']['largest_scale_that_fits'] == '1:200'
      and adv['advice']['smallest_sheet_at_this_scale'].startswith('none'), adv)
adv2 = sb.fit_advice({'type': 'dxf', 'window': [0, 0, 40, 20], 'scale': 100}, dr, '.')
check('400 mm drawing at 1:100 -> A2 landscape (437 mm drawable) is the smallest sheet', adv2['smallest_sheet_at_this_scale'] == 'A2 landscape', adv2)
check('auto second sheet when full', len(sheets) == 2, len(sheets))
ok = True
for pls in sheets:
    for p in pls:
        if p['x'] < dr['x0'] - 1e-6 or p['x'] + p['w'] > dr['x1'] + 1e-6 or p['y'] < dr['y0'] - 1e-6 or p['y'] + p['h'] + sb.TITLE_SPACE > dr['y1'] + 1e-6:
            ok = False
    for i, a in enumerate(pls):
        for b in pls[i + 1:]:
            if a['x'] < b['x'] + b['w'] and b['x'] < a['x'] + a['w'] and a['y'] < b['y'] + b['h'] + sb.TITLE_SPACE and b['y'] < a['y'] + a['h'] + sb.TITLE_SPACE:
                ok = False
check('all items inside drawable area, no overlaps', ok)
first = sheets[0][0]
check('reading order: first item top-left', abs(first['x'] - dr['x0']) < 1e-6 and abs(first['y'] + first['h'] + sb.TITLE_SPACE - dr['y1']) < 1e-6)

out = os.path.join(OUT, 'sheets.dxf')
sb.build(spec, os.path.dirname(out), out)
doc = ezdxf.readfile(out)
cnt = {}
for e in doc.modelspace():
    cnt[e.dxf.layer] = cnt.get(e.dxf.layer, 0) + 1
check('DXF has border, title block, drawings, fills, text', all(cnt.get(k) for k in ('SHEET-BORDER', 'SHEET-TB', 'SHEET-DWG', 'SHEET-FILL', 'SHEET-TEXT')), cnt)
texts = [e.dxf.text for e in doc.modelspace() if e.dxftype() == 'TEXT']
check('titles carry the scale', any(t == 'GROUND FLOOR PLAN  1:100' for t in texts))
check('sheet numbers paginated', 'A-201-1/2' in texts and 'A-201-2/2' in texts, [t for t in texts if t.startswith('A-201')])
# true scale: GF external wall 30 m long -> 300 mm at 1:100
sizes = []
for e in doc.modelspace():
    if e.dxftype() == 'HATCH':
        for path in ezdxf.path.from_hatch(e):
            v = list(path.control_vertices())
            xs, ys = [p[0] for p in v], [p[1] for p in v]
            sizes.append((round(max(xs) - min(xs), 2), round(max(ys) - min(ys), 2)))
check('drawing copied at true scale (30 x 0.3 m wall = 300 x 3 mm)', (300.0, 3.0) in sizes, sorted(set(sizes))[:6])
vlines = [e for e in doc.modelspace() if e.dxftype() == 'LWPOLYLINE' and e.dxf.layer == 'SHEET-DWG'
          and len(e) == 2 and abs(e[0][0] - e[1][0]) < 1e-6 and abs(abs(e[0][1] - e[1][1]) - 190) < 0.5]
check('grid lines clipped at the window top (y -3..16 m = 190 mm at 1:100), not dropped', len(vlines) >= 8, len(vlines))
png = sb.preview(out, os.path.join(OUT, 'sheets.png'))
check('preview written', os.path.getsize(png) > 10000)
print('RESULT', 'OK' if not fails else 'FAILED: ' + ', '.join(fails))
sys.exit(0 if not fails else 1)
