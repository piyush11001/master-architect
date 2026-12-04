"""R11 = R10 cleaned for the jury: narrow slivers merged / corridors widened, clutter removed (route arrows, labels,
magenta projection hatches, crude furniture), the user's own CAD library blocks for furniture, consistent layer colours.
Output r11.dxf (MALL-R11-* only)."""
import math, json, sys
import ezdxf
from ezdxf import bbox
from ezdxf.addons import Importer
from shapely.geometry import Polygon, LineString, Point, box as sbox
from shapely.ops import unary_union

SP = "<WORK_DIR>"
DY = 700000.0
ROWY = 4812000.0 + DY
NAMES = ['B1', 'GF', '1F', '2F', '3F', '4F']
LOG = []
INCH = 25.4


def log(*a):
    s = ' '.join(str(x) for x in a); LOG.append(s); print(s)


def OX(i):
    return 1595000.0 + i * 260000.0


def W(i, x, y):
    return (OX(i) + x, ROWY + y)


doc = ezdxf.readfile(SP + 'r10.dxf')
msp = doc.modelspace()
for lay in list(doc.layers):
    n = lay.dxf.name
    if n.startswith('MALL-R10-'):
        nl = 'MALL-R11-' + n[9:]
        if nl not in doc.layers:
            l = doc.layers.add(nl); l.color = lay.color; l.dxf.linetype = lay.dxf.linetype
for e in msp:
    if e.dxf.layer.startswith('MALL-R10-'):
        e.dxf.layer = 'MALL-R11-' + e.dxf.layer[9:]
    try:
        e.translate(0, DY, 0)
    except Exception:
        pass
    if e.dxftype() == 'TEXT':
        e.dxf.text = e.dxf.text.replace('R10', 'R11')
R = list(msp)


def ebox(e):
    try:
        b = bbox.extents([e], fast=True)
        return (b.extmin.x, b.extmin.y, b.extmax.x, b.extmax.y) if b.has_data else None
    except Exception:
        return None


BOX = {id(e): ebox(e) for e in R}


def add(e):
    R.append(e); BOX[id(e)] = ebox(e); return e


def kill(e):
    try:
        msp.delete_entity(e)
    except Exception:
        pass
    if e in R:
        R.remove(e)


def floor_of(b):
    if not b:
        return None
    cx, cy = (b[0] + b[2]) / 2, (b[1] + b[3]) / 2
    i = int((cx - 1595000) // 260000)
    return i if 0 <= i <= 5 and ROWY < cy < ROWY + 168200 else None


def ents_in(i, lb, fully=True):
    x0, y0 = W(i, lb[0], lb[1]); x1, y1 = W(i, lb[2], lb[3]); out = []
    for e in R:
        b = BOX.get(id(e))
        if not b:
            continue
        if fully and b[0] >= x0 and b[1] >= y0 and b[2] <= x1 and b[3] <= y1:
            out.append(e)
        elif not fully and not (b[2] < x0 or b[0] > x1 or b[3] < y0 or b[1] > y1):
            out.append(e)
    return out


def pl(i, pts, layer, closed=False):
    return add(msp.add_lwpolyline([W(i, x, y) for x, y in pts], close=closed, dxfattribs={'layer': layer}))


def line(i, a, b, layer):
    return add(msp.add_line(W(i, *a), W(i, *b), dxfattribs={'layer': layer}))


def txt(i, x, y, s, h=320, layer='MALL-R11-ROOM', rot=0, style='MALL_SANS'):
    t = msp.add_text(s, height=h, rotation=rot, dxfattribs={'layer': layer, 'style': style})
    t.set_placement(W(i, x, y), align=ezdxf.enums.TextEntityAlignment.MIDDLE_CENTER)
    return add(t)


def door(i, hx, hy, w, ang_wall, ang_leaf, layer='MALL-R11-DOOR'):
    lx = hx + w * math.cos(math.radians(ang_leaf)); ly = hy + w * math.sin(math.radians(ang_leaf))
    line(i, (hx, hy), (lx, ly), layer)
    a0, a1 = sorted([ang_wall % 360, ang_leaf % 360])
    if a1 - a0 > 180:
        a0, a1 = a1, a0 + 360
    add(msp.add_arc(W(i, hx, hy), w, a0, a1, dxfattribs={'layer': layer}))


def local_poly(i, e):
    geo = None
    for p in e.paths:
        if not hasattr(p, 'vertices'):
            return None
        pg = Polygon([(v[0] - OX(i), v[1] - ROWY) for v in p.vertices]).buffer(0)
        geo = pg if geo is None else geo.symmetric_difference(pg)
    return geo


def hatch_geom(i, g, layer='MALL-R11-WALL', outline='MALL-R11-WALL-LN'):
    for p in ([g] if isinstance(g, Polygon) else list(getattr(g, 'geoms', []))):
        if p.geom_type != 'Polygon' or p.is_empty or p.area < 2e4:
            continue
        h = msp.add_hatch(color=256, dxfattribs={'layer': layer}); h.set_solid_fill(color=256)
        h.paths.add_polyline_path([W(i, x, y) for x, y in list(p.exterior.coords)[:-1]], is_closed=True, flags=1)
        for r in p.interiors:
            h.paths.add_polyline_path([W(i, x, y) for x, y in list(r.coords)[:-1]], is_closed=True, flags=16)
        add(h)
        if outline:
            pl(i, list(p.exterior.coords)[:-1], outline, True)
            for r in p.interiors:
                pl(i, list(r.coords)[:-1], outline, True)

# ---------------------------------------------------------------- 1. clutter off the main plans (multiplex sheets keep their routes)
PLAN_ROW = (1590000, ROWY - 1000, 3140000, ROWY + 170000)


def on_plans(b):
    return b and PLAN_ROW[0] < b[0] and b[2] < PLAN_ROW[2] and PLAN_ROW[1] < b[1] and b[3] < PLAN_ROW[3]


n = 0
for e in list(R):
    suf = e.dxf.layer[9:]; b = BOX.get(id(e))
    if not on_plans(b):
        continue
    t = e.dxftype()
    if suf == 'EXITRT':
        kill(e); n += 1
    elif t == 'TEXT' and any(k in e.dxf.text for k in ('LIGHT LOCK', '->', 'UPPER ENTRY', 'UPPER ->', 'TO S3', 'TO R4', 'TO R3', 'EXIT TO TREE', 'DOOR 1.', 'TOILET ENTRY', '2.0 m EXIT', '(2 h WALLS', 'PROTECTED EXIT CORRIDOR', 'IMAX LOWER LEVEL', 'SUPPLY + RETURN', 'STAFF')):
        kill(e); n += 1
    elif suf == 'PROJ' and t == 'HATCH':
        kill(e); n += 1
    elif suf == 'FURN' and t in ('CIRCLE',):
        kill(e); n += 1
log('plan clutter removed:', n)
# projection rooms: clean single-line rooms
PROJ = {'AUDI 1': (69000, 127000, 81500, 129000), 'AUDI 2': (69000, 107200, 81500, 109000),
        'AUDI 3': (99000, 105500, 101000, 115000), 'AUDI 4': (86500, 128800, 96000, 130800)}
for e in list(R):
    if e.dxf.layer.endswith('-PROJ') and on_plans(BOX.get(id(e))):
        kill(e)
for nm, (x0, y0, x1, y1) in PROJ.items():
    hatch_geom(4, sbox(x0, y0, x1, y1).difference(sbox(x0 + 150, y0 + 150, x1 - 150, y1 - 150)))
    vert = (x1 - x0) < (y1 - y0)
    txt(4, (x0 + x1) / 2, (y0 + y1) / 2, 'PROJECTION', 220, rot=90 if vert else 0)

# ---------------------------------------------------------------- 2. slivers: merge into the wall poche / widen corridors
FILL = {  # floor: local boxes to make solid (gap between two walls / leftover strips)
    4: [(148850, 95000, 150050, 114200), (119800, 116000, 124400, 117300), (95100, 42400, 97200, 53300)],
    5: [(148850, 95000, 150050, 114200), (121000, 94400, 162500, 95000)],
    2: [(95100, 42400, 96600, 53200)],
    3: [(95100, 42400, 96600, 53300), (104400, 41900, 104900, 53300),
        (57000, 100600, 60400, 103900)],
}
for f in (0, 1, 2, 3, 4, 5):
    FILL.setdefault(f, [])
    if f in (3, 4):
        FILL[f].append((57000, 100600, 60400, 103900))
CLOSE_FILL = {1: [(113800, 115200, 123200, 129500)], 2: [(113800, 115200, 123200, 129500)]}
TIP_OPEN = {}
WEDGE = {1: [(114550, 116300), (116100, 116300), (116100, 129300), (115700, 129300), (114550, 126000)],
         2: [(114550, 116300), (116100, 116300), (116100, 129300), (115700, 129300), (114550, 126000)]}
AUDI4_MOVE = {3, 4}      # widen the Audi-3 entry corridor between Audi 3 and Audi 4 to 2.0 m
for i in range(6):
    hs = [e for e in list(R) if e.dxftype() == 'HATCH' and e.dxf.layer == 'MALL-R11-WALL' and floor_of(BOX.get(id(e))) == i]
    geos = [local_poly(i, e) for e in hs]
    geos = [g for g in geos if g is not None]
    if not geos:
        continue
    U = unary_union(geos)
    adds = [sbox(*b) for b in FILL.get(i, []) if b[2] - b[0] > 10]
    # only fill the part of each box that is a real sliver (closing of the poche) or the box itself when it is a listed strip
    closed = U.buffer(800, join_style=2).buffer(-800, join_style=2)
    fillg = unary_union([a.intersection(closed) if a.area > 30e6 else a for a in adds]) if adds else None
    if fillg is not None and not fillg.is_empty:
        U = unary_union([U, fillg])
    close15 = U.buffer(2600, join_style=2).buffer(-2600, join_style=2)
    if i in WEDGE:
        U = unary_union([U, Polygon(WEDGE[i])])
    if i in TIP_OPEN:      # partition cutting off the SE tip: the tip joins the shop
        tb = TIP_OPEN[i]
        U = U.difference(sbox(*tb).difference(sbox(122450, 51450, 123350, 52550)))
        for e in ents_in(i, (tb[0] - 50, tb[1] - 50, tb[2] + 50, tb[3] + 50), fully=True):
            if e.dxf.layer[9:] in ('WALL-LN', 'GLAZ'):
                kill(e)
    for bx in CLOSE_FILL.get(i, []):
        g = sbox(*bx).intersection(close15).difference(U)
        if not g.is_empty:
            U = unary_union([U, g]); log(f'  {NAMES[i]}: sliver closed', round(g.area / 1e6, 1), 'm2 at', bx[:2])
    if i == 5:      # IMAX upper level: second exit, 2.0 m door in the north wall to the IMAX lobby (-> R3 / R2)
        U = U.difference(sbox(131000, 115300, 133000, 116800))
    if i in AUDI4_MOVE:
        U = U.difference(sbox(85700, 117250, 96900, 117700))            # old Audi 4 front wall
        U = unary_union([U, sbox(85500, 118100, 97230, 118330)])         # new wall 0.8 m back -> 2.0 m corridor
        for e in ents_in(i, (85700, 117000, 96900, 118600), fully=True):
            if e.dxf.layer[9:] in ('SEAT', 'ROOM', 'AREA', 'WALL-LN') and e.dxftype() != 'TEXT':
                kill(e)
        txt(i, 91300, 117200, 'AUDI 3 ENTRY CORRIDOR 2.0 m', 220, 'MALL-R11-NOTE')
    # drop old outlines inside the new poche, old hatches; redraw
    Ui = U.buffer(40)
    for e in list(R):
        if e.dxf.layer == 'MALL-R11-WALL-LN' and e.dxftype() in ('LWPOLYLINE', 'LINE') and floor_of(BOX.get(id(e))) == i:
            pts = [(p[0] - OX(i), p[1] - ROWY) for p in e.get_points('xy')] if e.dxftype() == 'LWPOLYLINE' else \
                [(e.dxf.start.x - OX(i), e.dxf.start.y - ROWY), (e.dxf.end.x - OX(i), e.dxf.end.y - ROWY)]
            if len(pts) >= 2:
                ls = LineString(pts + ([pts[0]] if e.dxftype() == 'LWPOLYLINE' and e.closed else []))
                if Ui.contains(ls):
                    kill(e)
    for e in hs:
        kill(e)
    hatch_geom(i, U)
log('slivers merged, Audi-3 entry corridor widened to 2.0 m (2F, 3F)')
# doors that opened into removed slivers
for i in (4,):           # mall management office: new door to the FEC on its south wall
    door(i, 152300, 95000, 1500, 0, 90)
door(5, 131000, 116000, 1000, 0, 90, 'MALL-R11-DOOR-FIRE'); door(5, 133000, 116000, 1000, 180, 90, 'MALL-R11-DOOR-FIRE')
txt(5, 132000, 118200, 'IMAX EXIT 2.0 m', 260, 'MALL-R11-EXIT')
log('IMAX 4F north exit added')

# ---------------------------------------------------------------- 3. the user's library blocks for furniture
lib = ezdxf.readfile(SP + 'lib/lib.dxf')
imp = Importer(lib, doc)
for bn in ('12PDIN01', 'SOFA-2', 'PLANT1'):
    imp.import_block(bn)
imp.finalize()
for nm in ('FURN', 'PLANT'):
    if 'MALL-R11-' + nm not in doc.layers:
        doc.layers.add('MALL-R11-' + nm)


def place(i, name, x, y, sc=1.0, rot=0, layer='MALL-R11-FURN'):
    add(msp.add_blockref(name, W(i, x, y), dxfattribs={'layer': layer, 'xscale': sc, 'yscale': sc, 'rotation': rot}))


D4 = 72 * INCH / 2      # dining set half size (mm)
# 3F cinema lounge (pocket A): dining sets instead of circles
for (x, y) in ((63500, 117000), (66500, 117000), (63500, 127500), (64700, 123900)):
    place(4, '12PDIN01', x - D4, y - D4, INCH)
# 4F FEC cafe lounge
for (x, y) in ((153500, 99000), (157000, 99000), (160000, 100500), (153500, 102300), (157000, 102500)):
    place(5, '12PDIN01', x - D4, y - D4, INCH)
# planters at the lounges
for (i, x, y) in ((4, 60500, 113800), (5, 161000, 104500), (5, 151000, 104800)):
    place(i, 'PLANT1', x - 285, y - 230, 1.0, 0, 'MALL-R11-PLANT')
log('library blocks placed (12PDIN01 dining sets, PLANT1)')

# ---------------------------------------------------------------- 3b. text tidy-up
for e in list(R):
    if e.dxftype() != 'TEXT' or not on_plans(BOX.get(id(e))):
        continue
    t = e.dxf.text
    if 'IMAX / PREMIUM' in t:
        e.dxf.text = t.replace('IMAX / PREMIUM', 'IMAX / FEC')
    i = floor_of(BOX[id(e)])
    if i in (4, 5) and t == 'STORE / BOH':
        b = BOX[id(e)]
        if 140000 < b[0] - OX(i) < 150000 and 113000 < b[1] - ROWY < 122000:
            kill(e); continue
    if i in (3, 4) and t in ('DUCT',):
        kill(e); continue
    if i in (3, 4) and t.startswith('CINEMA PASSAGE'):
        kill(e)
        txt(i, 84000, 112000, 'PROTECTED CINEMA PASSAGE 3.0 m', 260, 'MALL-R11-STREET', 90)
        continue

# ---------------------------------------------------------------- 3c. multiplex sheets rebuilt from the cleaned R11 plans + exit table
EG = json.load(open(SP + 'egress_results.json'))
SHEETS = [((1632000, 4578000), 4, (44000, 76000, 104000, 147000), 'MULTIPLEX-1 (PVR) - UPPER / ENTRY LEVEL 3F', ['AUDI 1', 'AUDI 2', 'AUDI 3', 'AUDI 4']),
          ((1772000, 4578000), 3, (44000, 76000, 104000, 147000), 'MULTIPLEX-1 (PVR) - LOWER / EXIT LEVEL 2F', ['AUDI 1', 'AUDI 2', 'AUDI 3', 'AUDI 4']),
          ((1977000, 4578000), 5, (110000, 62000, 168000, 136000), 'MULTIPLEX-2 (IMAX) - UPPER LEVEL 4F + FEC EXTENSION', ['IMAX']),
          ((2117000, 4578000), 4, (110000, 62000, 168000, 136000), 'MULTIPLEX-2 (IMAX) - LOWER / EXIT LEVEL 3F', ['IMAX'])]
for (fx_, fy_), fl, reg, title, halls in SHEETS:
    FX, FY = fx_, fy_ + DY
    for e in list(R):
        b = BOX.get(id(e))
        if b and b[0] >= FX + 900 and b[2] <= FX + 83200 and b[1] >= FY + 1500 and b[3] <= FY + 118000:
            if e.dxf.layer.endswith('-FRAME') or (b[0] > FX + 74000 and b[1] > FY + 104000) or e.dxf.layer[9:] in ('TBL', 'TBT') or b[0] > FX + 56000 and b[3] < FY + 9500:
                continue
            kill(e)
    rx0, ry0, rx1, ry1 = reg
    dx = FX + 1500 + (81000 - (rx1 - rx0)) / 2 - (OX(fl) + rx0)
    dy = FY + 23000 + (94000 - (ry1 - ry0)) / 2 - (ROWY + ry0)
    for e in ents_in(fl, reg, fully=True):
        if e.dxf.layer[9:] in ('FRAME', 'TBL', 'TBT', 'TITLE', 'TITLE2', 'CHG', 'SECLINE', 'GRID', 'GRIDBUB', 'GRIDT'):
            continue
        try:
            c = e.copy()
        except Exception:
            continue
        msp.add_entity(c); c.translate(dx, dy, 0); add(c)
    # walls that run past the window (merged poche, facade lines): clip to the window
    RB = sbox(*reg)
    for e in ents_in(fl, reg, fully=False):
        if e in ents_in(fl, reg, fully=True):
            continue
        suf = e.dxf.layer[9:]; t_ = e.dxftype()
        if t_ == 'HATCH' and suf in ('WALL', 'DUCT'):
            g = local_poly(fl, e)
            if g is None:
                continue
            g = g.intersection(RB)
            for pg in ([g] if g.geom_type == 'Polygon' else [q for q in getattr(g, 'geoms', []) if q.geom_type == 'Polygon']):
                if pg.area < 2e4:
                    continue
                h = msp.add_hatch(color=256, dxfattribs={'layer': e.dxf.layer}); h.set_solid_fill(color=256)
                h.paths.add_polyline_path([(OX(fl) + x + dx, ROWY + y + dy) for x, y in list(pg.exterior.coords)[:-1]], is_closed=True, flags=1)
                for r_ in pg.interiors:
                    h.paths.add_polyline_path([(OX(fl) + x + dx, ROWY + y + dy) for x, y in list(r_.coords)[:-1]], is_closed=True, flags=16)
                add(h)
                for ring_ in [pg.exterior] + list(pg.interiors):
                    add(msp.add_lwpolyline([(OX(fl) + x + dx, ROWY + y + dy) for x, y in ring_.coords], dxfattribs={'layer': 'MALL-R11-WALL-LN'}))
        elif t_ in ('LWPOLYLINE', 'LINE') and suf in ('WALL-LN', 'GLAZ', 'PART', 'VOID', 'ESC'):
            pts = [(q[0] - OX(fl), q[1] - ROWY) for q in e.get_points('xy')] if t_ == 'LWPOLYLINE' else                 [(e.dxf.start.x - OX(fl), e.dxf.start.y - ROWY), (e.dxf.end.x - OX(fl), e.dxf.end.y - ROWY)]
            if len(pts) < 2:
                continue
            ls = LineString(pts + ([pts[0]] if t_ == 'LWPOLYLINE' and e.closed else [])).intersection(RB)
            for g in getattr(ls, 'geoms', [ls]):
                if g.geom_type == 'LineString' and g.length > 50:
                    add(msp.add_lwpolyline([(OX(fl) + x + dx, ROWY + y + dy) for x, y in g.coords], dxfattribs={'layer': e.dxf.layer}))
    t = msp.add_text(title + '  (R11)', height=900, dxfattribs={'layer': 'MALL-R11-TITLE', 'style': 'MALL_SANS_B'}); t.set_placement((FX + 3000, FY + 20000)); add(t)
    rows = [('HALL', 'EXIT LEVEL', 'WORST SEAT TO STAIR', 'STAIRS REACHED')] + [(h, EG['halls'][h]['floor'], f"{EG['halls'][h]['max_travel_m']} m  (LIMIT 45 m)", ' / '.join(EG['halls'][h]['stairs_reached'])) for h in halls if h in EG['halls']]
    for r_, row in enumerate(rows):
        for c_, (v, w) in enumerate(zip(row, (9000, 9000, 16000, 14000))):
            xx = FX + 3000 + sum((9000, 9000, 16000, 14000)[:c_])
            t = msp.add_text(str(v), height=420 if r_ else 460, dxfattribs={'layer': 'MALL-R11-NOTE', 'style': 'MALL_SANS_B' if r_ == 0 else 'MALL_SANS'})
            t.set_placement((xx, FY + 17000 - r_ * 1000)); add(t)
    t = msp.add_text('SCALE 1:100 | NBCS 2026 SP 7:2026 PART F: >= 2 REMOTE EXITS PER HALL (ONE AT SCREEN END), EXIT DOORS 2.0 m, LIGHT LOCKS, TRAVEL <= 45 m (SPRINKLERED) - VERIFIED BY EGRESS SIMULATION',
                     height=360, dxfattribs={'layer': 'MALL-R11-NOTE', 'style': 'MALL_SANS'}); t.set_placement((FX + 3000, FY + 11000)); add(t)
log('multiplex sheets rebuilt from R11 plans (no route clutter, exit table)')

# ---------------------------------------------------------------- 3d. section cut lines: only 4 m heavy end stubs (no line across the plan)
for e in list(R):
    if e.dxf.layer.endswith('-SECLINE') and e.dxftype() == 'LWPOLYLINE' and on_plans(BOX.get(id(e))):
        pts = [q[:2] for q in e.get_points('xy')]
        if len(pts) == 2 and math.dist(pts[0], pts[1]) > 20000:
            (ax_, ay_), (bx_, by_) = pts; L_ = math.dist(pts[0], pts[1]); ux, uy = (bx_ - ax_) / L_, (by_ - ay_) / L_
            lay_ = e.dxf.layer; kill(e)
            for (sx, sy, d) in ((ax_, ay_, 1), (bx_, by_, -1)):
                pa = (sx + ux * 1400 * d, sy + uy * 1400 * d); pb = (sx + ux * 5400 * d, sy + uy * 5400 * d)
                add(msp.add_lwpolyline([pa, pb], dxfattribs={'layer': lay_, 'const_width': 250}))

# ---------------------------------------------------------------- 3e. revision notes fit inside the sheet frame
for e in list(R):
    if e.dxftype() == 'TEXT' and e.dxf.layer.endswith('-CHG') and on_plans(BOX.get(id(e))):
        e.dxf.height = 230
for e in list(R):          # any text crossing the sheet frame is scaled down to fit
    if e.dxftype() != 'TEXT' or not on_plans(BOX.get(id(e))):
        continue
    b = ebox(e); i = floor_of(b)
    if b is None or i is None:
        continue
    lim = OX(i) + 236300
    if b[2] > lim and b[0] < lim:
        f_ = (lim - b[0]) / (b[2] - b[0]) * 0.97
        e.dxf.height = e.dxf.height * f_
        if e.dxf.hasattr('width'):
            pass

# ---------------------------------------------------------------- 4. consistent layer colours (plot-friendly)
PAL = {'WALL': 7, 'WALL-LN': 7, 'COL': 8, 'GLAZ': 4, 'DOOR': 1, 'DOOR-FIRE': 1, 'SANI-DOOR': 1, 'SANI': 8, 'SANI-PART': 8, 'STAIR': 8,
       'LIFT': 5, 'LIFT-DOOR': 5, 'DUCT': 1, 'ROOM': 7, 'ROOMB': 7, 'AREA': 8, 'TAG': 7, 'NOTE': 8, 'EXIT': 3, 'EXITSIGN': 3,
       'FURN': 8, 'PLANT': 3, 'SEAT': 8, 'VOID': 8, 'ESC': 8, 'GRID': 252, 'GRIDBUB': 8, 'GRIDT': 7, 'CHG': 8, 'AHU': 7, 'PROJ': 7,
       'SECLINE': 1, 'EXITRT': 3, 'STREET': 8, 'CANYON': 8, 'ENTRY': 8, 'FIREDRIVE': 8, 'OVERHEAD': 8, 'SHUTTER': 8, 'DOCK': 8,
       'ACOUSTIC': 8, 'PASSAGE': 8, 'BAL': 4, 'NORTH': 7, 'RISER': 8, 'KEYH': 8, 'DIM': 8, 'SCREEN': 8, 'ROUTE': 30, 'YARD': 8, 'PARK': 8, 'RAMP': 8, 'PART': 7, 'PORT': 8, 'SHAFT': 8, 'SLAB-BELOW': 8}
for l in doc.layers:
    n = l.dxf.name
    if n.startswith('MALL-R11-') and n[9:] in PAL:
        l.color = PAL[n[9:]]

# ---------------------------------------------------------------- 5. keep only R11 and save
for e in list(msp):
    if not e.dxf.layer.startswith('MALL-R11-'):
        msp.delete_entity(e)
doc.saveas(SP + 'r11.dxf')
json.dump(LOG, open(SP + 'r11_log.json', 'w'), indent=1)
log('saved r11.dxf', len(msp))
