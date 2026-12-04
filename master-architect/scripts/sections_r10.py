"""R9 detailed double-line sections A-A .. D-D (1:100, true mm) from the R9 plan geometry.
Style follows the user's cross-section reference: T.O.F.L. level tags at right, dimension chain,
grid bubbles, callouts, skylight dome over atrium, curtain wall, downloaded CAD blocks for
escalators, lift cars, people and trees. Output secs.dxf (MALL-R10-SEC-* layers)."""
import math, sys, collections
import numpy as np
import ezdxf
from ezdxf.addons import Importer
from ezdxf import bbox
from shapely.geometry import LineString, Point, box as sbox
sys.path.insert(0, "<WORK_DIR>")
import geom
from geom import RES, NX, NY, FFL, STAIRS, NAMES

SP = geom.SP
BL = SP + 'blocks_dl/'
ROOF = {'LW': 20600, 'RW': 30000}
SLAB = 200; BEAM_D = 600; BEAM_W = 300
GRID_X = [(str(n + 1), 15000 + 9000 * n) for n in range(18)]
GRID_Y = [('A', 146500), ('B', 130000), ('C', 113500), ('D', 97000), ('E', 80500), ('F', 64000), ('G', 47500), ('H', 31000)]
# halls: (floor of lower level, local box, screen side, rows/riser) ; lower floor slab = rake base
HALLS = [('AUDI 1 (140)', 3, (68000, 111000, 82500, 129000), 'S'), ('AUDI 2 (120)', 3, (68000, 94000, 82500, 109000), 'S'),
         ('AUDI 3 (100)', 3, (85500, 104500, 101000, 116000), 'W'), ('AUDI 4 (90)', 3, (85500, 117000, 97000, 130800), 'S'),
         ('IMAX (300)', 4, (115100, 95000, 149000, 116000), 'W'), ]
PROJ = [(4, (69000, 127000, 81500, 129000)), (4, (69000, 107200, 81500, 109000)), (4, (99000, 105500, 101000, 115000)),
        (4, (86500, 128800, 96000, 130800))]
SECTIONS = [  # name, axis, value, s-range, frame origin x (R9 row), description
    ('A-A', 'h', 105000, (20000, 175000), 1700000, 'S1 + PVR AUDI 2 / 3 + ESCALATOR ATRIUM + IMAX + FEC EXTENSION'),
    ('B-B', 'v', 88000, (25000, 150000), 1929618, 'S2 + MALL STREET + PVR AUDI 3 / 4 + S3'),
    ('C-C', 'v', 128500, (55000, 140000), 2148243, 'NEW STAIR R4 + ESCALATOR VOID + IMAX + LIFT LOBBY'),
    ('D-D', 'v', 147000, (55000, 140000), 2360679, 'FIRE STAIRS R1 / R2 + TOILETS + IMAX / FEC EXTENSION')]
FRAME_W, FRAME_H, FRAME_Y = 217618.0, 62000.0, 4408000.0
GL_Y = 22000.0          # section y of GL (+-0.00) above frame bottom

doc = ezdxf.new('R2018', setup=True)
msp = doc.modelspace()
doc.header['$INSUNITS'] = 4
if 'MALL_SANS' not in doc.styles:
    doc.styles.add('MALL_SANS', font='arial.ttf'); doc.styles.add('MALL_SANS_B', font='arialbd.ttf')
LAY = {'POCHE': 7, 'CUT': 7, 'BEYOND': 8, 'GLAZ': 4, 'STAIR': 7, 'LEVEL': 1, 'DIM': 3, 'TEXT': 7, 'TITLE': 7, 'GRID': 8, 'EARTH': 32,
       'BLOCK': 8, 'ESC': 5, 'LIFT': 5, 'SEAT': 6, 'CEIL': 8, 'LEADER': 2, 'FRAME': 7, 'SKY': 4, 'DUCT': 1, 'ROOF': 3}
for k, c in LAY.items():
    l = doc.layers.add('MALL-R10-SEC-' + k); l.color = c
doc.layers.get('MALL-R10-SEC-BEYOND').dxf.linetype = 'DASHED' if 'DASHED' in doc.linetypes else 'Continuous'
doc.layers.get('MALL-R10-SEC-CEIL').dxf.linetype = 'DASHED' if 'DASHED' in doc.linetypes else 'Continuous'
doc.layers.get('MALL-R10-SEC-GRID').dxf.linetype = 'CENTER' if 'CENTER' in doc.linetypes else 'Continuous'


def Ly(k):
    return 'MALL-R10-SEC-' + k

# ---------------------------------------------------------------- blocks from downloaded DWGs
def make_block_from_region(src_path, name, region, unit_scale, base='minxminy'):
    s = ezdxf.readfile(src_path); smsp = s.modelspace()
    imp = Importer(s, doc)
    ents = []
    for e in smsp:
        if e.dxftype() in ('DIMENSION', 'MTEXT', 'TEXT'):
            continue
        try:
            b = bbox.extents([e], fast=True)
        except Exception:
            continue
        if not b.has_data:
            continue
        c = b.center
        if region[0] <= c.x <= region[2] and region[1] <= c.y <= region[3]:
            ents.append(e)
    imp.import_entities(ents, doc.blocks.new(name) if name not in doc.blocks else doc.blocks.get(name))
    imp.finalize()
    blk = doc.blocks.get(name)
    b = bbox.extents(blk, fast=True)
    for e in blk:
        e.dxf.layer = '0'
        try:
            e.translate(-b.extmin.x, -b.extmin.y, 0); e.scale_uniform(unit_scale)
        except Exception:
            pass
    b2 = bbox.extents(blk, fast=True)
    return (b2.size.x, b2.size.y)


# escalator side profile (top-right of escalator_1.dwg): region found from its extents
esc_doc = ezdxf.readfile(BL + '110-escalator-1/blk.dxf'); eb = bbox.extents(esc_doc.modelspace(), fast=True)
mx = eb.extmin.x + (eb.extmax.x - eb.extmin.x) * 0.55; my = eb.extmin.y + (eb.extmax.y - eb.extmin.y) * 0.62
ESC_SIZE = make_block_from_region(BL + '110-escalator-1/blk.dxf', 'DL_ESCALATOR_SIDE', (mx, my, eb.extmax.x + 1, eb.extmax.y + 1), 1.0)
KONE_SIZE = make_block_from_region(BL + '459-elevators-kone-section-cabin/blk.dxf', 'DL_KONE_LIFT_CAR', (12400, 3050, 14000, 6150), 1.0)
# people: cluster the casual-people sheet into single figures (standing rows)
pdoc = ezdxf.readfile(BL + '295-casual-people/blk.dxf'); pms = pdoc.modelspace()
pb = [(e, bbox.extents([e], fast=True)) for e in pms if e.dxftype() not in ('TEXT', 'MTEXT', 'DIMENSION')]
pb = [(e, b) for e, b in pb if b.has_data]
rows = collections.defaultdict(list)
for e, b in pb:
    rows[round(b.center.y / 2.4)].append((e, b))
PEOPLE = []
for rk in sorted(rows):
    items = sorted(rows[rk], key=lambda t: t[1].center.x)
    groups = []; cur = []; curx = None
    for e, b in items:
        if cur and b.extmin.x > curx + 0.12:
            groups.append(cur); cur = []
        cur.append((e, b)); curx = max(curx or -1e9, b.extmax.x) if cur[:-1] else b.extmax.x
    if cur:
        groups.append(cur)
    for g in groups:
        x0 = min(b.extmin.x for e, b in g); x1 = max(b.extmax.x for e, b in g)
        y0 = min(b.extmin.y for e, b in g); y1 = max(b.extmax.y for e, b in g)
        if 1.2 < (y1 - y0) < 2.2 and (x1 - x0) < 1.3:      # single standing figure (units = m)
            PEOPLE.append((x0, y0, x1, y1))
pnames = []
for k, r in enumerate(PEOPLE[:10]):
    nm = f'DL_PERSON_{k + 1:02d}'
    make_block_from_region(BL + '295-casual-people/blk.dxf', nm, (r[0] - 0.01, r[1] - 0.01, r[2] + 0.01, r[3] + 0.01), 1000.0)
    blk = doc.blocks.get(nm); hb = bbox.extents(blk, fast=True)
    if hb.has_data and hb.size.y > 0:
        f = 1750.0 / hb.size.y
        for e in blk:
            try:
                e.scale_uniform(f)
            except Exception:
                pass
        pnames.append(nm)
# trees: import the 8 side-view tree blocks as they are (mm)
tdoc = ezdxf.readfile(BL + '1229-tree-line-drawing/blk.dxf')
imp = Importer(tdoc, doc)
TREES = [b.name for b in tdoc.blocks if 'tree' in b.name.lower() and '_side' in b.name.lower()]
for t in TREES:
    imp.import_block(t)
imp.finalize()
TREES = [t for t in TREES if t in doc.blocks]
TREE_SIZE = {}
for t in TREES:
    b = bbox.extents(doc.blocks.get(t), fast=True); TREE_SIZE[t] = (b.extmin.x, b.extmin.y, b.size.x, b.size.y)
print('blocks: escalator', ESC_SIZE, 'kone', KONE_SIZE, 'people', len(pnames), 'trees', len(TREES))

# ---------------------------------------------------------------- plan data
F = geom.load_floors()
RAS = {}
for f in range(6):
    R = geom.rasters(F, f)
    # wall raster for sections without lifts (lifts drawn separately)
    from PIL import Image
    w = Image.new('1', (NX, NY), 0)
    for g in F[f]['wall'] + F[f]['col'] + F[f]['duct'] + F[f]['proj']:
        geom._draw(w, g)
    for g in F[f]['wline'] + F[f]['sani']:
        geom._draw(w, g, 1, 1)
    R['wall_s'] = np.array(w, dtype=bool)
    RAS[f] = R
# room labels
import pickle
ents = pickle.load(open(SP + 'r10_cache.pkl', 'rb'))
ROOMTX = collections.defaultdict(list)
for k, L, h, pts, ex in ents:
    if k == 'T' and L in ('MALL-R10-ROOM', 'MALL-R10-ROOMB', 'MALL-R10-STREET'):
        x, y = pts[0]; i = int((x - 1595000) // 260000)
        if 0 <= i <= 5 and 4812000 < y < 4980200:
            ROOMTX[i].append((x - (1595000 + i * 260000), y - 4812000, ex[0]))


def sample(f, key, axis, c, s):
    if axis == 'h':
        ix = np.clip((s / RES).astype(int), 0, NX - 1); iy = int(min(max(c / RES, 0), NY - 1))
        return RAS[f][key][iy, ix]
    iy = np.clip((s / RES).astype(int), 0, NY - 1); ix = int(min(max(c / RES, 0), NX - 1))
    return RAS[f][key][iy, ix]


def runs(mask, s):
    out = []; st = None
    for k, m in enumerate(mask):
        if m and st is None:
            st = s[k]
        if not m and st is not None:
            out.append((st, s[k])); st = None
    if st is not None:
        out.append((st, s[-1] + RES))
    return out


def cutline(axis, c, s0, s1):
    return LineString([(s0, c), (s1, c)]) if axis == 'h' else LineString([(c, s0), (c, s1)])


def s_of(axis, x, y):
    return x if axis == 'h' else y


def geo_intervals(axis, c, s0, s1, geoms):
    L = cutline(axis, c, s0, s1); out = []
    for g in geoms:
        try:
            ii = L.intersection(g)
        except Exception:
            continue
        for p in getattr(ii, 'geoms', [ii]):
            if p.is_empty:
                continue
            if p.geom_type == 'LineString':
                cs = [s_of(axis, *q) for q in p.coords]; out.append((min(cs), max(cs)))
            elif p.geom_type == 'Point':
                out.append((s_of(axis, p.x, p.y), s_of(axis, p.x, p.y)))
    return out

# ---------------------------------------------------------------- primitives (section coords: X = frame x0 + (s - s0) + margin, Y = frame y + GL_Y + z)
class Sec:
    def __init__(self, x0, s0):
        self.X0 = x0 + 18000 - s0; self.Y0 = FRAME_Y + GL_Y

    def P(self, s, z):
        return (self.X0 + s, self.Y0 + z)


def rect(S, s0, z0, s1, z1, layer='POCHE', fill=True):
    pts = [S.P(s0, z0), S.P(s1, z0), S.P(s1, z1), S.P(s0, z1)]
    if fill and abs(s1 - s0) > 1 and abs(z1 - z0) > 1:
        h = msp.add_hatch(color=256, dxfattribs={'layer': Ly(layer)}); h.set_solid_fill(color=256)
        h.paths.add_polyline_path(pts, is_closed=True)
    msp.add_lwpolyline(pts, close=True, dxfattribs={'layer': Ly('CUT' if fill else layer)})


def ln(S, a, b, layer='CUT'):
    msp.add_line(S.P(*a), S.P(*b), dxfattribs={'layer': Ly(layer)})


def tx(S, s, z, t, h=250, layer='TEXT', align='MIDDLE_CENTER', rot=0, style='MALL_SANS'):
    e = msp.add_text(t, height=h, rotation=rot, dxfattribs={'layer': Ly(layer), 'style': style})
    e.set_placement(S.P(s, z), align=getattr(ezdxf.enums.TextEntityAlignment, align))


def blk(S, name, s, z, sx=1.0, sy=None, layer='BLOCK', rot=0):
    msp.add_blockref(name, S.P(s, z), dxfattribs={'layer': Ly(layer), 'xscale': sx, 'yscale': sy if sy else sx, 'rotation': rot})


def leader(S, a, b, text):
    return
    msp.add_lwpolyline([S.P(*a), S.P(*b), S.P(b[0] + 2500, b[1])], dxfattribs={'layer': Ly('LEADER')})
    msp.add_circle(S.P(*a), 120, dxfattribs={'layer': Ly('LEADER')})
    tx(S, b[0] + 2700, b[1] + 60, text, 230, 'LEADER', 'BOTTOM_LEFT')

# ---------------------------------------------------------------- draw one section
def draw_section(name, axis, c, srange, fx, desc):
    s0, s1 = srange
    S = Sec(fx, s0)
    s = np.arange(s0, s1, RES)
    top_of = {}
    # frame + title block
    fy = FRAME_Y
    for d in (0, 1000):
        msp.add_lwpolyline([(fx + d, fy + d), (fx + FRAME_W - d, fy + d), (fx + FRAME_W - d, fy + FRAME_H - d), (fx + d, fy + FRAME_H - d)], close=True, dxfattribs={'layer': Ly('FRAME')})
    tb = fx + FRAME_W - 46000
    msp.add_lwpolyline([(tb, fy + 1000), (fx + FRAME_W - 1000, fy + 1000), (fx + FRAME_W - 1000, fy + 9000), (tb, fy + 9000)], close=True, dxfattribs={'layer': Ly('FRAME')})
    for k, t in enumerate(['AD-5 MAJOR PROJECT · SHOPPING MALL · SECTOR 19, NAVA RAIPUR', f'R10 DETAILED SECTION {name}  ·  {desc}',
                           f'SHEET S-{"ABCD".index(name[0]) + 1} · SCALE 1:100 · A0 EXTENDED · DATE 24-11-2026 · REV R10',
                           'AMITY SCHOOL OF ARCHITECTURE & PLANNING · B.ARCH V · ARC3501', 'NBCS 2026 (SP 7:2026) CHECKED R10 · DRAWN BY: ________________']):
        e = msp.add_text(t, height=420 if k else 480, dxfattribs={'layer': Ly('TITLE'), 'style': 'MALL_SANS'}); e.set_placement((tb + 800, fy + 7800 - k * 1350))
    e = msp.add_text(f'SECTION {name}', height=2200, dxfattribs={'layer': Ly('TITLE'), 'style': 'MALL_SANS_B'})
    e.set_placement((fx + 18000, fy + 4200))
    msp.add_line((fx + 18000, fy + 3700), (fx + 60000, fy + 3700), dxfattribs={'layer': Ly('TITLE')})
    e = msp.add_text(f'SCALE 1:100  |  {desc}  |  ALL LEVELS IN METRES ABOVE GL ±0.00 (RL 325.04)  |  LOOKING {"NORTH" if axis == "h" else "WEST"}',
                     height=420, dxfattribs={'layer': Ly('TITLE'), 'style': 'MALL_SANS'}); e.set_placement((fx + 18000, fy + 2400))

    # extents per floor
    inside = {f: sample(f, 'inside', axis, c, s) for f in range(6)}
    voidm = {f: sample(f, 'void', axis, c, s) for f in range(6)}
    wallm = {f: sample(f, 'wall_s', axis, c, s) for f in range(6)}
    bmin = min(r[0] for f in range(1, 6) for r in runs(inside[f], s)) if any(inside[f].any() for f in range(1, 6)) else s0
    bmax = max(r[1] for f in range(1, 6) for r in runs(inside[f], s)) if any(inside[f].any() for f in range(1, 6)) else s1

    # ground, earth, basement
    gl0, gl1 = s0 - 10000, s1 + 8000
    ln(S, (gl0, 0), (gl1, 0), 'CUT')
    b1 = runs(inside[0], s)
    if b1:
        a, b = b1[0][0], b1[-1][1]
        rect(S, a - 300, -5050 - 100, b + 300, -4450 - 600 + 0, 'POCHE')          # raft 600 + pcc
        rect(S, a - 300, -5050, a, 0, 'POCHE'); rect(S, b, -5050, b + 300, 0, 'POCHE')   # retaining walls
        for (x0, x1) in ((gl0, a - 300), (b + 300, gl1)):
            h = msp.add_hatch(dxfattribs={'layer': Ly('EARTH')}); h.set_pattern_fill('DOTS', scale=40)
            h.paths.add_polyline_path([S.P(x0, -350), S.P(x1, -350), S.P(x1, 0), S.P(x0, 0)], is_closed=True)
        h = msp.add_hatch(dxfattribs={'layer': Ly('EARTH')}); h.set_pattern_fill('DOTS', scale=40)
        h.paths.add_polyline_path([S.P(a - 300, -5500), S.P(b + 300, -5500), S.P(b + 300, -5150), S.P(a - 300, -5150)], is_closed=True)
        # foundations: columns continue below the raft with break marks (teacher standard)
        for gv in [v for _, v in (GRID_X if axis == 'h' else GRID_Y) if a + 300 < v < b - 300]:
            ln(S, (gv - 250, -5150), (gv - 250, -6600), 'CUT'); ln(S, (gv + 250, -5150), (gv + 250, -6600), 'CUT')
            msp.add_lwpolyline([S.P(gv - 700, -6600), S.P(gv - 100, -6600), S.P(gv, -6350), S.P(gv + 100, -6850), S.P(gv + 200, -6600), S.P(gv + 700, -6600)], dxfattribs={'layer': Ly('CUT')})
        # parked cars in the basement bays (front elevation)
        for q in np.arange(a + 2500, b - 2500, 5400):
            if any(abs(q - v) < 1300 for _, v in (GRID_X if axis == 'h' else GRID_Y)):
                continue
            zc = -4450
            msp.add_lwpolyline([S.P(q - 900, zc + 150), S.P(q - 900, zc + 700), S.P(q - 750, zc + 800), S.P(q - 600, zc + 1350), S.P(q + 600, zc + 1350),
                                S.P(q + 750, zc + 800), S.P(q + 900, zc + 700), S.P(q + 900, zc + 150), S.P(q - 900, zc + 150)], dxfattribs={'layer': Ly('BLOCK')})
            msp.add_lwpolyline([S.P(q - 550, zc + 850), S.P(q - 450, zc + 1250), S.P(q + 450, zc + 1250), S.P(q + 550, zc + 850), S.P(q - 550, zc + 850)], dxfattribs={'layer': Ly('BLOCK')})
            for sx in (-700, 700):
                rect(S, q + sx - 150, zc, q + sx + 150, zc + 200, 'POCHE')
            ln(S, (q - 200, zc + 450), (q + 200, zc + 450), 'BLOCK')
        leader(S, (a + 3000, -4800), (a - 9000, -8200), 'RAFT 600 RCC + 100 PCC + HDPE MEMBRANE')
        leader(S, (a - 150, -2500), (a - 9000, -9600 + 600), 'RETAINING WALL 300 RCC + MEMBRANE')
    # floors
    grid_s = [(lab, v) for lab, v in (GRID_X if axis == 'h' else GRID_Y) if bmin - 500 <= v <= bmax + 500]
    for f in range(0, 6):
        z = FFL[f]
        top = None
        for f2 in range(f + 1, 6):
            top = FFL[f2]; break
        slab_runs = runs(inside[f] & ~voidm[f], s) if f >= 1 else []
        # slab f (top surface at FFL); beams at grid lines
        for a, b in slab_runs:
            rect(S, a, z - SLAB, b, z, 'POCHE')
            for lab, gv in grid_s:
                if a + 200 < gv < b - 200:
                    rect(S, gv - BEAM_W / 2, z - SLAB - BEAM_D, gv + BEAM_W / 2, z - SLAB, 'POCHE')
            # finishes line + plinth / edge band
            ln(S, (a, z + 50), (b, z + 50), 'BEYOND')
        # roof over this floor where the floor above has no slab
        if f >= 1:
            above_inside = inside[f + 1] if f + 1 <= 5 else np.zeros_like(inside[f])
            rf = inside[f] & ~above_inside
            for a, b in runs(rf, s):
                zr = ROOF['RW'] if f == 5 else FFL[f + 1]
                # IMAX / premium hall boxes rise to RW roof on 4F
                rect(S, a, zr - SLAB, b, zr, 'POCHE')
                rect(S, a, zr, a + 230, zr + 1200, 'POCHE'); rect(S, b - 230, zr, b, zr + 1200, 'POCHE')   # parapets
                ln(S, (a + 230, zr + 450), (b - 230, zr + 450), 'ROOF')                                  # green roof build-up
                top_of[(a, b)] = zr
        # walls / columns cut on this floor (storey height)
        zt = (FFL[f + 1] if f + 1 <= 5 else ROOF['RW']) - SLAB
        if f == 0:
            zt = FFL[1] - SLAB
        for a, b in runs(wallm[f] & inside[f], s):
            if b - a < 120:
                continue
            rect(S, a, z, b, zt if b - a < 1500 else z + 300, 'POCHE') if b - a >= 1500 else rect(S, a, z, b, zt, 'POCHE')
        # curtain wall where glazing / facade crosses with no wall
        for a, b in geo_intervals(axis, c, s0, s1, F[f]['glaz']):
            m = (a + b) / 2
            ln(S, (m - 60, z), (m - 60, zt), 'GLAZ'); ln(S, (m + 60, z), (m + 60, zt), 'GLAZ')
            for k in range(1, int((zt - z) / 1500) + 1):
                ln(S, (m - 200, z + k * 1500), (m + 200, z + k * 1500), 'GLAZ')
        # false ceiling (rooms, not halls / voids)
        room_runs = []
        if 1 <= f <= 3:
            for a, b in runs(inside[f] & ~voidm[f] & ~wallm[f], s):
                if b - a < 6000:
                    continue
                for q in np.arange(a + 1500, b - 1500, 6000):
                    ln(S, (q, z), (q, z + 3000), 'BEYOND')
                    ln(S, (q + 700, z + 1700), (q + 1100, z + 2200), 'BEYOND'); ln(S, (q + 850, z + 1700), (q + 1250, z + 2200), 'BEYOND')
                    if (q - a) % 12000 < 6000:
                        msp.add_lwpolyline([S.P(q + 2000, z), S.P(q + 2000, z + 2400), S.P(q + 3000, z + 2400), S.P(q + 3000, z)], dxfattribs={'layer': Ly('BEYOND')})
                        ln(S, (q + 2000, z + 2400), (q + 3000, z), 'BEYOND')
        if 1 <= f <= 4:
            for a, b in runs(inside[f] & ~voidm[f] & ~wallm[f], s):
                if b - a > 3000:
                    ln(S, (a, z + 3000), (b, z + 3000), 'CEIL'); room_runs.append((a, b))
        # room labels (reference style): name, FFL tag, false-ceiling tag with marker
        if 1 <= f <= 5:
            lab_done = []
            for (x, y, t) in ROOMTX[f]:
                d = abs((y if axis == 'h' else x) - c)
                sv = x if axis == 'h' else y
                if d < 9000 and s0 < sv < s1 and inside[f][min(len(s) - 1, max(0, int((sv - s0) / RES)))] and all(abs(sv - q) > 9000 for q in lab_done):
                    tx(S, sv, z + 1300, t[:28], 300, style='MALL_SANS_B')
                    tx(S, sv, z + 850, f'FFL {z / 1000:+.3f}', 220)
                    if any(a < sv < b for a, b in room_runs):
                        msp.add_lwpolyline([S.P(sv, z + 3000), S.P(sv - 250, z + 2600), S.P(sv + 250, z + 2600)], close=True, dxfattribs={'layer': Ly('LEVEL')})
                        tx(S, sv, z + 2350, 'F.C.', 200); tx(S, sv, z + 2050, f'ELV {(z + 3000) / 1000:+.3f}', 180)
                    lab_done.append(sv)
        elif f == 0:
            for a, b in runs(inside[0], s):
                tx(S, (a + b) / 2, -2300, 'BASEMENT PARKING · SERVICES (B1)', 320)
    # stairs (dog-leg, every riser), mumty
    for nm, (bx, fls) in STAIRS.items():
        x0, y0, x1, y1 = bx
        if axis == 'h' and not (y0 < c < y1):
            continue
        if axis == 'v' and not (x0 < c < x1):
            continue
        a, b = (x0, x1) if axis == 'h' else (y0, y1)
        fl = [f for f in fls]
        lo, hi = min(fl), max(fl)
        rect(S, a - 230, FFL[lo], a, (ROOF['RW'] if hi == 5 else FFL[hi + 1]) + 3000, 'POCHE')
        rect(S, b, FFL[lo], b + 230, (ROOF['RW'] if hi == 5 else FFL[hi + 1]) + 3000, 'POCHE')
        for f in fl:
            zb = FFL[f]; ztp = ROOF['RW'] if f == 5 else (FFL[f + 1] if f + 1 <= 5 else ROOF['RW'])
            if f == hi and hi < 5:
                ztp = FFL[hi + 1]
            rise = ztp - zb; n = max(2, int(round(rise / 150.0))); r = rise / n; half = n // 2
            land = 1800; run_len = (b - a) - 2 * land; g = run_len / half
            zm = zb + half * r
            # cut flight: up from a+land to b-land
            pts = []
            for k in range(half):
                pts += [S.P(a + land + k * g, zb + k * r), S.P(a + land + k * g, zb + (k + 1) * r)]
            pts.append(S.P(b - land, zm))
            msp.add_lwpolyline(pts, dxfattribs={'layer': Ly('STAIR')})
            # waist slab
            msp.add_lwpolyline([S.P(a + land, zb - 180), S.P(b - land, zm - 180)], dxfattribs={'layer': Ly('STAIR')})
            h = msp.add_hatch(color=256, dxfattribs={'layer': Ly('POCHE')}); h.set_solid_fill(color=256)
            h.paths.add_polyline_path([S.P(a + land, zb - 180), S.P(b - land, zm - 180), S.P(b - land, zm), S.P(a + land, zb)], is_closed=True)
            rect(S, b - land, zm - 180, b, zm, 'POCHE')                                   # mid landing
            # return flight beyond (dashed)
            pts = []
            for k in range(n - half):
                pts += [S.P(b - land - k * g, zm + k * r), S.P(b - land - k * g, zm + (k + 1) * r)]
            msp.add_lwpolyline(pts, dxfattribs={'layer': Ly('BEYOND')})
            # handrail 900
            msp.add_lwpolyline([S.P(a + land, zb + 900), S.P(b - land, zm + 900)], dxfattribs={'layer': Ly('STAIR')})
        tx(S, (a + b) / 2, FFL[lo] + 2600, f'{nm}  PROTECTED STAIR', 280, 'STAIR')
        tx(S, (a + b) / 2, FFL[lo] + 2150, 'R 150 / T 300 · 2 h · PRESSURISED', 200, 'STAIR')
        zr = ROOF['RW'] if hi == 5 else FFL[hi + 1]
        rect(S, a - 230, zr + 3000, b + 230, zr + 3200, 'POCHE')
        tx(S, (a + b) / 2, zr + 1500, 'MUMTY', 260)
    # lifts: shaft + KONE car + pit / overrun
    for f in range(6):
        for a, b in geo_intervals(axis, c, s0, s1, [g.envelope for g in F[f]['lift'] if g.area > 2e6]):
            if b - a < 1200:
                continue
            ln(S, (a, FFL[f]), (a, FFL[f] + 4000), 'LIFT'); ln(S, (b, FFL[f]), (b, FFL[f] + 4000), 'LIFT')
            if f == 1:
                sx = (b - a) / KONE_SIZE[0] * 0.85
                blk(S, 'DL_KONE_LIFT_CAR', a + (b - a) * 0.075, FFL[1], sx, 2400 / KONE_SIZE[1], 'LIFT')
                rect(S, a, FFL[0] - 1600, b, FFL[0] - 1450, 'POCHE'); tx(S, (a + b) / 2, FFL[0] - 1000, 'PIT 1.6 m', 180)
    # escalators (downloaded block, scaled to the storey rise)
    done = set()
    for f in range(1, 5):
        for a, b in geo_intervals(axis, c, s0, s1, F[f]['esc']):
            if b - a < 2500 or (round(a), f) in done:
                continue
            done.add((round(a), f))
            rise = FFL[f + 1] - FFL[f]; run = rise / math.tan(math.radians(30)) + 4800
            blk(S, 'DL_ESCALATOR_SIDE', a, FFL[f] - 900, run / ESC_SIZE[0], (rise + 1500) / ESC_SIZE[1], 'ESC')
            tx(S, a + run / 2, FFL[f] + rise / 2 + 1500, 'ESCALATOR 30° · 1000 STEP', 220, 'ESC', rot=30)
            if f == 1:
                leader(S, (a + run * 0.4, FFL[f] + rise * 0.45), (a + run * 0.4 - 12000, FFL[f] + rise + 2800),
                       'ESCALATOR (CAD BLOCK: DWGMODELS.COM) · SS BALUSTRADE + 12 mm TOUGHENED GLASS')
    # atrium voids: glass guard rails + skylight dome at roof
    for f in range(2, 6):
        for a, b in runs(voidm[f] & inside[f], s):
            if b - a < 2500:
                continue
            for e_, dd in ((a, -1), (b, 1)):
                x0_, x1_ = (e_ - 3000, e_) if dd < 0 else (e_, e_ + 3000)
                msp.add_lwpolyline([S.P(x0_, FFL[f]), S.P(x1_, FFL[f]), S.P(x1_, FFL[f] + 1100), S.P(x0_, FFL[f] + 1100)], close=True, dxfattribs={'layer': Ly('GLAZ')})
                for k in range(2):
                    xm = x0_ + 900 + k * 1200
                    ln(S, (xm, FFL[f] + 350), (xm + 350, FFL[f] + 750), 'GLAZ'); ln(S, (xm + 150, FFL[f] + 350), (xm + 500, FFL[f] + 750), 'GLAZ')
            is_hall = any((h[2][0] - 600 <= (a if axis == 'h' else 0) or True) for h in HALLS) and False
    top_void = []
    for a, b in top_void:
        zr = FFL[4] if any(inside[4][int((a - s0) / RES):int((b - s0) / RES)]) is False else ROOF['RW']
        zr = FFL[4] if not inside[4][int(((a + b) / 2 - s0) / RES)] else FFL[5] if not inside[5][int(((a + b) / 2 - s0) / RES)] else ROOF['RW']
        cx_, w2 = (a + b) / 2, (b - a) / 2
        pts = [S.P(cx_ + w2 * math.cos(math.radians(t)), zr + 1200 + 0.55 * w2 * math.sin(math.radians(t))) for t in range(0, 181, 6)]
        msp.add_lwpolyline(pts, dxfattribs={'layer': Ly('SKY')})
        pts2 = [S.P(cx_ + (w2 - 250) * math.cos(math.radians(t)), zr + 1200 + 0.55 * (w2 - 250) * math.sin(math.radians(t))) for t in range(0, 181, 6)]
        msp.add_lwpolyline(pts2, dxfattribs={'layer': Ly('SKY')})
        for t in range(15, 180, 15):
            p = (cx_ + w2 * math.cos(math.radians(t)), zr + 1200 + 0.55 * w2 * math.sin(math.radians(t)))
            ln(S, (cx_, zr + 1200), p, 'SKY')
        rect(S, a - 300, zr, a, zr + 1200, 'POCHE'); rect(S, b, zr, b + 300, zr + 1200, 'POCHE')
        leader(S, (cx_, zr + 1200 + 0.55 * w2), (cx_ + 6000, zr + 5200), 'SKYLIGHT: HEAT-STRENGTHENED LAMINATED DGU ON STEEL RIBS + SMOKE VENTS')
    # cinema halls: stadium rake, screen, projection
    for (hn, fl, (x0, y0, x1, y1), scr) in HALLS:
        if axis == 'h' and not (y0 < c < y1):
            continue
        if axis == 'v' and not (x0 < c < x1):
            continue
        a, b = (x0, x1) if axis == 'h' else (y0, y1)
        zb = FFL[fl]; ztop = (FFL[fl + 2] if fl + 2 <= 5 else ROOF['RW']) if fl < 5 else ROOF['RW']
        along = (axis == 'h' and scr in 'WE') or (axis == 'v' and scr in 'NS')
        pitch, riser = 1050, 450
        if along:
            front = a if scr in 'WS' else b; d = 1 if scr in 'WS' else -1
            start = front + d * 5200
            rows_n = int((abs((b if d > 0 else a) - start) - 1500) / pitch)
            pts = [S.P(start, zb)]
            for k in range(rows_n):
                sx = start + d * k * pitch
                pts += [S.P(sx, zb + k * riser), S.P(sx, zb + (k + 1) * riser), S.P(sx + d * pitch, zb + (k + 1) * riser)]
            end = start + d * rows_n * pitch
            # stepped 200 RCC rake slab on raking beams (not a solid wedge)
            under = [S.P(end, zb + rows_n * riser - 200 - 400), S.P(start, zb - 200)]
            h = msp.add_hatch(color=256, dxfattribs={'layer': Ly('POCHE')}); h.set_solid_fill(color=256)
            h.paths.add_polyline_path(pts[1:] + under, is_closed=True)
            # raking beam + supporting columns under the rake (beyond)
            for k in range(1, rows_n, 4):
                sx = start + d * k * pitch
                ln(S, (sx, zb), (sx, zb + k * riser - 200), 'BEYOND')
            tx(S, (start + end) / 2, zb + rows_n * riser * 0.25, 'VOID UNDER RAKE (AHU / STORE)', 200, rot=0)
            for k in range(0, rows_n, 1):
                sx = start + d * (k * pitch + 450)
                msp.add_lwpolyline([S.P(sx, zb + (k + 1) * riser), S.P(sx, zb + (k + 1) * riser + 450), S.P(sx + d * 450, zb + (k + 1) * riser + 450)], dxfattribs={'layer': Ly('SEAT')})
            scr_s = front + d * 600
            ln(S, (scr_s, zb + 1200), (scr_s, min(ztop - 1500, zb + 1200 + (abs(b - a) * 0.42))), 'CUT')
            tx(S, scr_s + d * 900, zb + 3500, 'SCREEN', 230, rot=90)
            # acoustic lining
            ln(S, (a + 150, zb), (a + 150, ztop - 900), 'BEYOND'); ln(S, (b - 150, zb), (b - 150, ztop - 900), 'BEYOND')
            # sight line from rear eye to screen bottom
            ey = zb + rows_n * riser + 1150

        else:
            ln(S, (a, zb + 2000), (b, zb + 2000), 'BEYOND')
        tx(S, (a + b) / 2, zb + 6200 if fl < 5 else zb + 5000, hn, 420, style='MALL_SANS_B')
        tx(S, (a + b) / 2, zb + 5600 if fl < 5 else zb + 4400, 'STADIUM RAKE · ROW PITCH 1.05 m · 450 RISER · ACOUSTIC LINING', 220)
    for fl, (x0, y0, x1, y1) in PROJ:
        if (axis == 'h' and y0 < c < y1) or (axis == 'v' and x0 < c < x1):
            a, b = (x0, x1) if axis == 'h' else (y0, y1)
            rect(S, a, FFL[fl], a + 150, FFL[fl] + 3000, 'POCHE'); rect(S, b - 150, FFL[fl], b, FFL[fl] + 3000, 'POCHE')
            tx(S, (a + b) / 2, FFL[fl] + 1400, 'PROJ.', 220)
    # grid lines + bubbles
    for lab, gv in grid_s:
        ln(S, (gv, -6000), (gv, 34000), 'GRID')
        msp.add_circle(S.P(gv, -8600), 900, dxfattribs={'layer': Ly('GRID')})
        tx(S, gv, -8600, lab, 700)
    # level tags at right (reference style) + dimension chain
    lv = [(-4450, 'BASEMENT FLOOR'), (0, 'GROUND LEVEL (ROAD)'), (500, 'GROUND FLOOR'), (5900, 'FIRST FLOOR'), (10700, 'SECOND FLOOR'),
          (15500, 'THIRD FLOOR'), (20600, 'FOURTH FLOOR / ROOF (LEFT WING)'), (30000, 'ROOF (RIGHT WING)'), (31200, 'PARAPET')]
    xr = bmax + 7000; xl = bmin - 7000
    for z, t in lv:
        # reference style: name above the level line, ELV below, both sides of the section
        ln(S, (bmax + 500, z), (xr + 9000, z), 'LEVEL'); ln(S, (xl - 9000, z), (bmin - 500, z), 'LEVEL')
        for xx, al, off in ((xr, 'BOTTOM_LEFT', 600), (xl, 'BOTTOM_RIGHT', -600)):
            msp.add_lwpolyline([S.P(xx, z), S.P(xx - 350, z + 500), S.P(xx + 350, z + 500)], close=True, dxfattribs={'layer': Ly('LEVEL')})
            tx(S, xx + off, z + 150, t, 280, 'LEVEL', al, style='MALL_SANS_B')
            tx(S, xx + off, z - 450, ('ELV ±0.000' if z == 0 else f'ELV {z / 1000:+.3f}'), 240, 'LEVEL', al)
    zs = [z for z, _ in lv]
    for z0_, z1_ in zip(zs[:-1], zs[1:]):
        d = msp.add_linear_dim(base=S.P(xr - 2500, 0), p1=S.P(bmax + 600, z0_), p2=S.P(bmax + 600, z1_), angle=90,
                               dxfattribs={'layer': Ly('DIM')}, override={'dimtxt': 280, 'dimasz': 200, 'dimtsz': 150, 'dimexe': 150, 'dimexo': 150, 'dimdec': 0})
        d.render()
    # overall building length dim
    d = msp.add_linear_dim(base=S.P(0, -11000), p1=S.P(bmin, 0), p2=S.P(bmax, 0), angle=0, dxfattribs={'layer': Ly('DIM')},
                           override={'dimtxt': 350, 'dimasz': 250, 'dimtsz': 200, 'dimdec': 0}); d.render()
    for (la, gv), (lb, gw) in zip(grid_s[:-1], grid_s[1:]):
        d = msp.add_linear_dim(base=S.P(0, -10200), p1=S.P(gv, 0), p2=S.P(gw, 0), angle=0, dxfattribs={'layer': Ly('DIM')},
                               override={'dimtxt': 260, 'dimasz': 180, 'dimtsz': 150, 'dimdec': 0}); d.render()
    # callouts
    leader(S, (bmin + 150, 8000), (bmin - 9000, 12500), 'CURTAIN WALL: 6+12+6 DGU, AL. MULLIONS @ 1.5 m')
    leader(S, (bmin + 3000, 10700 - 100), (bmin - 9000, 15500), 'RCC SLAB 200 + 50 FINISH, BEAMS 300 x 600 ON 9.0 m GRID')
    leader(S, (bmin + 3000, 13700), (bmin - 9000, 18200), 'GYPSUM FALSE CEILING @ FFL + 3.00 (SERVICES ABOVE)')
    leader(S, (bmin + 2000, 20600 + 450), (bmin - 9000, 24500), 'GREEN ROOF: 300 SOIL + FILTER + DRAINAGE + MEMBRANE ON RCC')
    leader(S, (bmin + 115, 21200), (bmin - 9000, 27000), 'PARAPET 1.2 m RCC')
    # entourage: people on floors, trees outside, car in B1
    pk = 0
    for f in range(0, 6):
        for a, b in runs(inside[f] & ~voidm[f] & ~wallm[f], s):
            for q in np.arange(a + 4500, b - 1500, 26000):
                if pnames:
                    blk(S, pnames[pk % len(pnames)], q, FFL[f]); pk += 1
    for q in list(np.arange(bmin - 14000, bmin - 4000, 9000)) + list(np.arange(bmax + 16000, gl1 - 2000, 9000)):
        if TREES:
            t = TREES[int(q) % len(TREES)]; ox_, oy_, w_, h_ = TREE_SIZE[t]
            sc = 9000.0 / h_ if h_ > 0 else 1
            blk(S, t, q - (ox_ + w_ / 2) * sc, -oy_ * sc, sc, sc, 'BLOCK')

    print(name, 'drawn', 'building', round(bmin), round(bmax))


for sec in SECTIONS:
    draw_section(*sec)

# ---------------------------------------------------------------- sheet S-5: schedules, standards, simulation results, human scale
import json
def schedules_sheet(fx):
    fy = FRAME_Y
    for d in (0, 1000):
        msp.add_lwpolyline([(fx + d, fy + d), (fx + FRAME_W - d, fy + d), (fx + FRAME_W - d, fy + FRAME_H - d), (fx + d, fy + FRAME_H - d)], close=True, dxfattribs={'layer': Ly('FRAME')})

    def T(x, y, s, h=330, st='MALL_SANS', layer='TEXT'):
        e = msp.add_text(s, height=h, dxfattribs={'layer': Ly(layer), 'style': st}); e.set_placement((fx + x, fy + y))

    def table(x, y, title, cols, rows, widths, rh=900):
        T(x, y + 400, title, 520, 'MALL_SANS_B')
        W = sum(widths); n = len(rows) + 1
        for k in range(n + 1):
            msp.add_line((fx + x, fy + y - k * rh), (fx + x + W, fy + y - k * rh), dxfattribs={'layer': Ly('CUT')})
        cx = x
        for w in widths + [0]:
            msp.add_line((fx + cx, fy + y), (fx + cx, fy + y - n * rh), dxfattribs={'layer': Ly('CUT')}); cx += w
        for r_, row in enumerate([cols] + rows):
            cx = x
            for c_, (w, v) in enumerate(zip(widths, row)):
                T(cx + 150, y - r_ * rh - rh + 280, str(v), 280, 'MALL_SANS_B' if r_ == 0 else 'MALL_SANS'); cx += w

    T(4000, 58500, 'SHEET S-5  ·  SCHEDULES, STRUCTURE, SERVICES, HUMAN SCALE + EGRESS SIMULATION (R10)', 1100, 'MALL_SANS_B')
    table(4000, 55500, 'COLUMN SCHEDULE', ['MARK', 'SIZE (mm)', 'GRID / LOCATION', 'FLOORS', 'REMARK'],
          [['C1', '900 x 900 RCC M40', '9.0 x 16.5 m GRID 1-18 / A-H', 'B1 - ROOF', 'TYPICAL, STACKED (32 ADDED IN R9)'],
           ['C2', '1000 x 1000 RCC M40', 'UNDER TRANSFER GIRDERS', 'B1 - 2F', 'CINEMA / IMAX SUPPORT'],
           ['C3', '600 DIA STEEL (CONC. FILLED)', 'ATRIUM EDGE / ENTRY', 'GF - 1F', 'NO COLUMN INSIDE ANY VOID'],
           ['RULE', 'COL IN 230 WALL ONLY', 'NOT IN STAIR / LIFT / WC', 'ALL', 'SPAN <= 16.5 m (PT BEAMS)']],
          [3000, 9000, 14000, 6000, 16000])
    table(4000, 47500, 'SLAB / BEAM / FOUNDATION SCHEDULE', ['MARK', 'SECTION (mm)', 'SPAN / USE', 'GRADE', 'REMARK'],
          [['S1', '200 RCC + 50 FINISH', 'ALL FLOORS 9.0 m', 'M30', 'ONE-WAY + PT BANDS'],
           ['B1', '300 x 600', '9.0 m SECONDARY', 'M30', 'SPAN / 15'],
           ['B2', '450 x 900 PT', '16.5 m PRIMARY', 'M40', 'POST-TENSIONED'],
           ['TG', '1000 x 1500', 'TRANSFER (AUDI / IMAX)', 'M40', 'SPAN / 8'],
           ['TR', '2000 DEEP STEEL TRUSS', '24-34 m IMAX ROOF', 'E350', 'ACOUSTIC DECK'],
           ['RF', 'RAFT 600 + PCC 100', 'BASEMENT', 'M35', 'HDPE MEMBRANE'],
           ['RW', '300 RETAINING WALL', 'B1 PERIMETER', 'M35', 'MEMBRANE + PROT. BOARD']],
          [3000, 9000, 12000, 4000, 20000])
    table(4000, 35500, 'SHAFT / SERVICES SCHEDULE', ['ITEM', 'SIZE', 'WHERE', 'RATING', 'CONTENT'],
          [['FD', '1500 x 1200 (CLEAR)', 'BESIDE EVERY PROTECTED STAIR', '2 h', 'WET RISER 150, LANDING VALVE / FLOOR'],
           ['ED', '1500 x 1200 (CLEAR)', 'BESIDE EVERY PROTECTED STAIR', '2 h', 'LT RISER, CABLE TRAYS 600'],
           ['AHU', '>= 6 x 4 m', 'MULTIPLEX-1 2F/3F, IMAX 3F/4F', '2 h', '1 TR / 18 m2 CINEMA'],
           ['SPR', '3.0 m GRID', 'ALL FLOORS', 'OH', '12 m2 / HEAD, 75 BELOW SOFFIT'],
           ['SMK', 'EXHAUST AT ATRIUM TOP', 'SKYLIGHT DOMES', '-', '6 AC/H, MAKE-UP AIR LOW']],
          [3000, 9000, 14000, 4000, 18000])
    # egress results
    try:
        r = json.load(open(SP + 'egress_results.json'))
        rows = [[k, v['occupants'], f"{v['max_travel_m']} m", v['area_beyond_45m_m2'], f"{v['exit_width_needed_m']} / {v['stair_width_provided_m']} m",
                 f"{v['time_to_protected_area_s']} s"] for k, v in r['floors'].items()]
        table(56000, 55500, 'EGRESS SIMULATION (250 mm GRID, NBCS 2026 LOADS, SFPE FLOWS)', ['FLOOR', 'OCCUPANTS', 'MAX TRAVEL', 'm2 > 45 m', 'WIDTH NEED / HAVE', 'TO SAFE AREA'],
              rows, [4000, 5000, 6000, 5000, 9000, 6000])
        rows = [[k, v['floor'], f"{v['max_travel_m']} m", ' / '.join(v['stairs_reached'])] for k, v in r['halls'].items()]
        table(56000, 47500, 'CINEMA HALL EXIT CHECK (LIMIT 45 m, >= 2 REMOTE EXITS)', ['HALL', 'EXIT LEVEL', 'WORST SEAT', 'STAIRS REACHED'], rows, [6000, 6000, 7000, 16000])
    except Exception as ex:
        T(56000, 55000, 'egress results missing: ' + str(ex))
    # human scale + furniture figures with dimensions
    hx, hy = 100000, 12000
    T(hx, 33000, 'HUMAN SCALE + FURNITURE (1:50 SYMBOLS, mm)', 520, 'MALL_SANS_B')
    for k, nm in enumerate(pnames[:4]):
        msp.add_blockref(nm, (fx + hx + k * 2600, fy + hy), dxfattribs={'layer': Ly('BLOCK')})
    msp.add_linear_dim(base=(fx + hx - 1200, fy + hy), p1=(fx + hx - 600, fy + hy), p2=(fx + hx - 600, fy + hy + 1750), angle=90,
                       dxfattribs={'layer': Ly('DIM')}, override={'dimtxt': 250, 'dimasz': 150, 'dimdec': 0}).render()
    T(hx + 11000, hy + 1550, 'EYE 1550 (STANDING) / 1150 (SEATED)', 260)
    T(hx + 11000, hy + 1050, 'SHOULDER 450-520 · PERSON IN PLAN 600 x 450', 260)
    T(hx + 11000, hy + 550, 'WHEELCHAIR 700 x 1200 · TURN 1500 · SPACE 900 x 1400', 260)
    items = [('CINEMA SEAT', 550, 1050, 'ROW PITCH 1050, <= 14 / ROW'), ('RECLINER', 900, 1900, 'PITCH 1900-2000'), ('FOOD TABLE 4', 900, 900, '2.0 m2 / SEAT'),
             ('WC CUBICLE', 900, 1500, 'ACC. WC 1500 x 1750 MIN'), ('GONDOLA', 1200, 900, 'AISLE 1200 MIN'), ('CASH COUNTER', 1800, 700, 'QUEUE 1200'),
             ('PARKING BAY', 2500, 5000, 'AISLE 6000'), ('LIFT 16 p', 2000, 1400, 'SHAFT 2600 x 2200')]
    for k, (nm, w, d, note) in enumerate(items):
        x0 = hx + (k % 4) * 11500; y0 = 25500 - (k // 4) * 9000
        sc = 0.5 if max(w, d) > 2500 else 1.0
        msp.add_lwpolyline([(fx + x0, fy + y0), (fx + x0 + w * sc, fy + y0), (fx + x0 + w * sc, fy + y0 + d * sc), (fx + x0, fy + y0 + d * sc)], close=True, dxfattribs={'layer': Ly('CUT')})
        msp.add_linear_dim(base=(fx + x0, fy + y0 - 500), p1=(fx + x0, fy + y0), p2=(fx + x0 + w * sc, fy + y0), angle=0, dxfattribs={'layer': Ly('DIM')},
                           override={'dimtxt': 220, 'dimasz': 120, 'dimdec': 0, 'dimlfac': 1 / sc}).render()
        msp.add_linear_dim(base=(fx + x0 - 500, fy + y0), p1=(fx + x0, fy + y0), p2=(fx + x0, fy + y0 + d * sc), angle=90, dxfattribs={'layer': Ly('DIM')},
                           override={'dimtxt': 220, 'dimasz': 120, 'dimdec': 0, 'dimlfac': 1 / sc}).render()
        T(x0, y0 + d * sc + 600, nm, 280, 'MALL_SANS_B'); T(x0, y0 - 1500, note, 220)
    T(4000, 8000, 'NOTES: STRUCTURAL SIZES ARE PRELIMINARY (TO BE CONFIRMED BY STRUCTURAL ENGINEER). SIMULATION = GRID SHORTEST-PATH + SFPE HYDRAULIC FLOW ON THE DRAWN R9 PLANS;', 300)
    T(4000, 7300, 'IT IS A DESIGN CHECK, NOT A STATUTORY CERTIFICATE - FINAL NOC NEEDS CFO REVIEW (PATHFINDER / FDS BY A FIRE CONSULTANT).', 300)
    e = msp.add_text('AD-5 MAJOR PROJECT · SHOPPING MALL · SECTOR 19, NAVA RAIPUR · SHEET S-5 · REV R10 · 24-11-2026', height=420, dxfattribs={'layer': Ly('TITLE'), 'style': 'MALL_SANS'})
    e.set_placement((fx + 120000, fy + 3000))


schedules_sheet(2583000)
doc.saveas(SP + 'secs_r10.dxf')
print('saved secs.dxf', len(msp))
