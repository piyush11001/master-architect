"""Self-test for scripts/section_from_plan.py.  Run:  python tests/test_section_from_plan.py [out_dir]
Builds a synthetic 2-floor plan DXF (hatched + double-line walls, a window, a door with swing,
columns, a stair, a void, grid with bubbles) and checks what the section engine finds."""
import json
import os
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'scripts'))
import ezdxf  # noqa: E402
import section_from_plan as sfp  # noqa: E402

OUT = os.path.abspath(sys.argv[1]) if len(sys.argv) > 1 else tempfile.mkdtemp(prefix='sfp_')
os.makedirs(OUT, exist_ok=True)
fails = []


def check(name, cond, info=''):
    print(('PASS ' if cond else 'FAIL ') + name + (f'  [{info}]' if info else ''))
    if not cond:
        fails.append(name)


def rect_hatch(msp, x0, y0, x1, y1, layer):
    h = msp.add_hatch(dxfattribs={'layer': layer})
    h.set_solid_fill()
    h.paths.add_polyline_path([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], is_closed=True)


def build_plan(path):
    doc = ezdxf.new('R2018')
    msp = doc.modelspace()
    for ox, cols in ((0, (6, 12, 18, 24)), (50, (6, 12, 21, 24))):
        # external walls (hatched poche); west wall has a window gap y 6.8-8.4
        rect_hatch(msp, ox + 0, 0, ox + 30, 0.3, 'A-WALL')
        rect_hatch(msp, ox + 0, 14.7, ox + 30, 15, 'A-WALL')
        rect_hatch(msp, ox + 0, 0, ox + 0.3, 6.8, 'A-WALL')
        rect_hatch(msp, ox + 0, 8.4, ox + 0.3, 15, 'A-WALL')
        rect_hatch(msp, ox + 29.7, 0, ox + 30, 15, 'A-WALL')
        for gx in (0.1, 0.2):
            msp.add_line((ox + gx, 6.8), (ox + gx, 8.4), dxfattribs={'layer': 'A-GLAZ'})
        # internal double-line wall at x=15 with a door opening y 7.0-8.0
        for x in (14.925, 15.075):
            msp.add_line((ox + x, 0.3), (ox + x, 7.0), dxfattribs={'layer': 'A-WALL'})
            msp.add_line((ox + x, 8.0), (ox + x, 14.7), dxfattribs={'layer': 'A-WALL'})
        msp.add_arc((ox + 15.075, 7.0), 1.0, 0, 90, dxfattribs={'layer': 'A-DOOR'})
        msp.add_line((ox + 15.075, 7.0), (ox + 16.075, 7.0), dxfattribs={'layer': 'A-DOOR'})
        # beyond: a wall north of the cut
        rect_hatch(msp, ox + 2, 12, ox + 10, 12.15, 'A-WALL')
        # columns 600x600, centred 0.3 m north of the straight cut
        for cx in cols:
            msp.add_lwpolyline([(ox + cx - .3, 7.6), (ox + cx + .3, 7.6), (ox + cx + .3, 8.2), (ox + cx - .3, 8.2)],
                               close=True, dxfattribs={'layer': 'S-COLS'})
        # stair treads x 20-23 (every 0.3 m), y 9-11
        for i in range(11):
            x = 20 + i * 0.3
            msp.add_line((ox + x, 9), (ox + x, 11), dxfattribs={'layer': 'A-STAIR'})
        # grid with bubble labels
        for i, gx in enumerate((6, 12, 18, 24)):
            msp.add_line((ox + gx, -3), (ox + gx, 18), dxfattribs={'layer': 'S-GRID'})
            msp.add_text(str(i + 1), height=0.5, dxfattribs={'layer': 'S-GRID'}).set_placement((ox + gx, -3.5))
    # void (atrium) only on L1
    msp.add_lwpolyline([(58, 5), (61, 5), (61, 10), (58, 10)], close=True, dxfattribs={'layer': 'A-VOID'})
    doc.saveas(path)
    return path


plan = build_plan(os.path.join(OUT, 'test_plans.dxf'))
cfg = {
    'dxf': plan, 'units_to_m': 1.0,
    'layers': {'wall': ['*WALL*'], 'column': ['*COL*'], 'door': ['*DOOR*'], 'window': ['*GLAZ*'],
               'stair': ['*STAIR*'], 'lift': ['*LIFT*'], 'void': ['*VOID*'], 'grid': ['*GRID*']},
    'floors': [{'name': 'GF', 'ffl': 0.45, 'height': 4.35, 'origin': [0, 0], 'window': [-6, -6, 40, 20]},
               {'name': 'L1', 'ffl': 4.80, 'height': 4.35, 'origin': [50, 0], 'window': [44, -6, 90, 20]}],
    'cut': {'name': 'A-A', 'points': [[-5, 7.7], [35, 7.7]], 'look': 'left', 'depth': 25},
}

res = sfp.analyse(cfg)
print(sfp.report(res))
gf, l1 = res['floors']
near = lambda iv, a, b, tol=0.06: any(abs(x - a) <= tol and abs(y - b) <= tol for x, y in iv)  # noqa: E731

check('length 40 m', abs(res['length'] - 40) < 1e-6)
check('east wall cut (hatch) s 34.7-35.0', near(gf['cut']['wall'], 34.7, 35.0), gf['cut']['wall'])
check('west wall is a WINDOW opening s 5.0-5.3', any(o['kind'] == 'window' and abs(o['s0'] - 5.0) < .06 and abs(o['s1'] - 5.3) < .06 for o in gf['openings']), gf['openings'])
check('internal wall is a DOOR opening s 19.925-20.075', any(o['kind'] == 'door' and abs(o['s0'] - 19.925) < .06 for o in gf['openings']), gf['openings'])
check('4 columns cut on GF', len(gf['cut']['column']) == 4, gf['cut']['column'])
check('grid labels 1-4 at s 11,17,23,29', [g['label'] for g in res['grid']] == ['1', '2', '3', '4'] and abs(res['grid'][0]['s'] - 11) < 1e-6, res['grid'])
check('beyond wall north (s 7-15) seen', any(abs(a - 7) < .06 and abs(b - 15) < .06 for a, b, dd in gf['beyond']['wall']), gf['beyond']['wall'][:5])
check('void on L1 s 13-16', near(l1['cut']['void'], 13, 16), l1['cut']['void'])
check('warning: misses stairs', any(w.startswith('STAIRS: the cut crosses no stair') for w in res['warnings']))
check('warning: L1 column at s~26 not stacked', any('STRUCTURE' in w and '26.00' in w for w in res['warnings']), res['warnings'])
check('no cut-along-wall false alarm', not any('ALONG a wall' in w for w in res['warnings']))

# jogged cut through the stair
cfg2 = json.loads(json.dumps(cfg))
cfg2['cut'] = {'name': 'B-B', 'points': [[-5, 7.7], [19, 7.7], [19, 10], [35, 10]], 'look': 'left', 'depth': 20}
res2 = sfp.analyse(cfg2)
g2 = res2['floors'][0]
check('jogged cut finds the stair (cluster of treads)', len(g2['cut']['stair']) == 1 and g2['cut']['stair'][0][1] - g2['cut']['stair'][0][0] > 2.9, g2['cut']['stair'])
check('stair riser fit 29 x 150 mm', g2.get('stair_risers', {}).get('count') == 29 and abs(g2['stair_risers']['riser_mm'] - 150) < 0.1, g2.get('stair_risers'))
check('no stair warning on jogged cut', not any(w.startswith('STAIRS: the cut crosses no stair') for w in res2['warnings']))

# cut along a wall face -> warning
cfg3 = json.loads(json.dumps(cfg))
cfg3['cut']['points'] = [[-5, 0.15], [35, 0.15]]
res3 = sfp.analyse(cfg3)
check('warning: cut along a wall', any('ALONG a wall' in w for w in res3['warnings']))

# level table error
cfg4 = json.loads(json.dumps(cfg))
cfg4['floors'][0]['height'] = 4.0
res4 = sfp.analyse(cfg4)
check('warning: level table mismatch', any(w.startswith('LEVELS') for w in res4['warnings']))

sl = {n: runs for n, z, runs in sfp.slabs(res2)}
check('GF slab NOT opened under the stair', not any(a < 28.5 < b for a, b in []) and any(a <= 28.8 <= b for a, b in sl['GF']), sl['GF'])
check('L1 slab opened where the GF stair arrives', not any(a <= 28.8 <= b for a, b in sl['L1']), sl['L1'])
check('roof slab added', 'ROOF' in sl and abs([z for n, z, r in sfp.slabs(res2) if n == 'ROOF'][0] - 9.15) < 1e-6)
png = sfp.preview(res2, os.path.join(OUT, 'section_B-B.png'))
dxf = sfp.to_dxf(res2, os.path.join(OUT, 'section_B-B.dxf'))
check('preview written', os.path.getsize(png) > 5000)
doc = ezdxf.readfile(dxf)
cnt = {}
for e in doc.modelspace():
    cnt[e.dxf.layer] = cnt.get(e.dxf.layer, 0) + 1
check('section DXF has cut + level + grid layers', all(cnt.get(k) for k in ('SEC-CUT', 'SEC-LEVEL', 'SEC-GRID')), cnt)

print('OUT', OUT)
print('RESULT', 'OK' if not fails else 'FAILED: ' + ', '.join(fails))
sys.exit(0 if not fails else 1)
