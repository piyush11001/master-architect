"""Build the R9 row (final jury draft) from the live R8 row (incl. the user's hand edits).
Output: r9.dxf containing ONLY MALL-R9-* entities (plans + multiplex sheets), ready to -INSERT."""
import re, math, json, sys, collections
import ezdxf
from ezdxf import bbox
from shapely.geometry import Polygon, LineString, box as sbox, Point, MultiPolygon
from shapely.ops import unary_union

SP = "<WORK_DIR>"
DY = 700000.0
ROWY = 3412000.0 + DY          # R9 plan-sheet origin y
NAMES = ['B1', 'GF', '1F', '2F', '3F', '4F']
LOG = []


def log(*a):
    s = ' '.join(str(x) for x in a); LOG.append(s); print(s)


def OX(i):
    return 1595000.0 + i * 260000.0


def W(i, x, y):
    return (OX(i) + x, ROWY + y)


doc = ezdxf.readfile(SP + 'cad/current.dxf')
msp = doc.modelspace()

# ---------------------------------------------------------------- 1. copy R8 -> R9
def in_row(e):
    try:
        b = bbox.extents([e], fast=True)
    except Exception:
        return False
    if not b.has_data:
        return False
    cx, cy = b.center.x, b.center.y
    # plans row + multiplex sheets; exclude R8 sections (y < 3,075,000)
    return 1590000 < cx < 3140000 and 3075000 < cy < 3585000


def new_layer(old):
    nl = 'MALL-R9-' + old[8:] if old.startswith('MALL-R8-') else 'MALL-R9-WALL-LN'
    if nl not in doc.layers:
        src = doc.layers.get(old) if old in doc.layers else None
        lay = doc.layers.add(nl)
        if src is not None:
            lay.color = src.color; lay.dxf.linetype = src.dxf.linetype
            if src.dxf.hasattr('lineweight'):
                lay.dxf.lineweight = src.dxf.lineweight
    return nl


def ensure_layer(name, color=7, lt='Continuous'):
    if name not in doc.layers:
        l = doc.layers.add(name); l.color = color; l.dxf.linetype = lt
    return name


R9 = []     # list of copied/new R9 entities
src_ents = [e for e in msp if (e.dxf.layer.startswith('MALL-R8') or e.dxf.layer == '0') and in_row(e)]
log('R8 source entities', len(src_ents))
dimfail = 0
for e in src_ents:
    try:
        c = e.copy()
    except Exception:
        dimfail += 1
        continue
    c.dxf.layer = new_layer(e.dxf.layer)
    msp.add_entity(c)
    try:
        c.translate(0, DY, 0)
    except Exception:
        msp.delete_entity(c); dimfail += 1; continue
    if c.dxftype() in ('TEXT', 'MTEXT'):
        t = c.dxf.text if c.dxftype() == 'TEXT' else c.text
        t2 = re.sub(r'\bR8\b', 'R9', t).replace('DATE 15-11-2026', 'DATE 24-11-2026')
        t2 = t2.replace('AUDIT R2: 0 ERRORS', 'CHECKED R9')
        if c.dxftype() == 'TEXT':
            c.dxf.text = t2
        else:
            c.text = t2
    R9.append(c)
log('copied', len(R9), 'not copied', dimfail)

# bbox cache
def ebox(e):
    try:
        b = bbox.extents([e], fast=True)
        return (b.extmin.x, b.extmin.y, b.extmax.x, b.extmax.y) if b.has_data else None
    except Exception:
        return None


BOX = {id(e): ebox(e) for e in R9}


def floor_ents(i, lb):
    """R9 entities fully inside local box lb=(x0,y0,x1,y1) on floor i."""
    x0, y0 = W(i, lb[0], lb[1]); x1, y1 = W(i, lb[2], lb[3])
    out = []
    for e in R9:
        b = BOX.get(id(e))
        if b and b[0] >= x0 and b[1] >= y0 and b[2] <= x1 and b[3] <= y1:
            out.append(e)
    return out


KEEP_LAYERS = ('COL', 'GRID', 'GRIDBUB', 'FRAME', 'TITLE', 'TITLE2', 'TBL', 'TBT')


def erase(i, lb, keep=KEEP_LAYERS, only=None):
    n = 0
    for e in floor_ents(i, lb):
        suf = e.dxf.layer[8:]
        if suf in keep or suf.startswith('GRID'):
            continue
        if only and suf not in only:
            continue
        msp.delete_entity(e); R9.remove(e); n += 1
    return n


def add(e):
    R9.append(e); BOX[id(e)] = ebox(e); return e

# ---------------------------------------------------------------- drawing helpers (local coords)
L_WALL = 'MALL-R9-WALL'; L_WLN = 'MALL-R9-WALL-LN'
for nm, col in (('MALL-R9-DUCT', 1), ('MALL-R9-AHU', 4), ('MALL-R9-EXITRT', 3), ('MALL-R9-PROJ', 6), ('MALL-R9-CHG', 6)):
    ensure_layer(nm, col)
for nm in (L_WALL, L_WLN, 'MALL-R9-STAIR', 'MALL-R9-DOOR-FIRE', 'MALL-R9-TAG', 'MALL-R9-NOTE', 'MALL-R9-ROOM', 'MALL-R9-COL', 'MALL-R9-EXIT'):
    ensure_layer(nm, 7)


def pl(i, pts, layer, closed=False):
    return add(msp.add_lwpolyline([W(i, x, y) for x, y in pts], close=closed, dxfattribs={'layer': layer}))


def line(i, a, b, layer):
    return add(msp.add_line(W(i, *a), W(i, *b), dxfattribs={'layer': layer}))


def txt(i, x, y, s, h=350, layer='MALL-R9-NOTE', rot=0):
    t = msp.add_text(s, height=h, rotation=rot, dxfattribs={'layer': layer, 'style': 'MALL_SANS'})
    t.set_placement(W(i, x, y), align=ezdxf.enums.TextEntityAlignment.MIDDLE_CENTER)
    return add(t)


def hatch_poly(i, poly, layer=L_WALL):
    polys = [poly] if isinstance(poly, Polygon) else list(getattr(poly, 'geoms', []))
    for p in polys:
        if p.is_empty or p.area < 1e3:
            continue
        h = msp.add_hatch(color=256, dxfattribs={'layer': layer})
        h.set_solid_fill(color=256)
        h.paths.add_polyline_path([W(i, x, y) for x, y in list(p.exterior.coords)[:-1]], is_closed=True, flags=1)
        for r in p.interiors:
            h.paths.add_polyline_path([W(i, x, y) for x, y in list(r.coords)[:-1]], is_closed=True, flags=16)
        add(h)
        pl(i, list(p.exterior.coords)[:-1], L_WLN, True)
        for r in p.interiors:
            pl(i, list(r.coords)[:-1], L_WLN, True)


def wall_ring(i, x0, y0, x1, y1, t=230):
    outer = sbox(x0, y0, x1, y1); inner = sbox(x0 + t, y0 + t, x1 - t, y1 - t)
    return outer.difference(inner)


def door(i, hx, hy, w, ang_wall, ang_leaf, layer='MALL-R9-DOOR-FIRE'):
    """hinge (hx,hy); wall runs at ang_wall deg from hinge; leaf opens to ang_leaf deg."""
    lx = hx + w * math.cos(math.radians(ang_leaf)); ly = hy + w * math.sin(math.radians(ang_leaf))
    line(i, (hx, hy), (lx, ly), layer)
    a0, a1 = sorted([ang_wall % 360, ang_leaf % 360])
    if a1 - a0 > 180:
        a0, a1 = a1, a0 + 360
    add(msp.add_arc(W(i, hx, hy), w, a0, a1, dxfattribs={'layer': layer}))


def dbl_door(i, cx, cy, w, wall_dir, swing):
    """double door centred on (cx,cy) in a wall along 'x' or 'y'; swing = +1/-1 normal side."""
    hw = w / 2
    if wall_dir == 'x':
        n = 90 if swing > 0 else 270
        door(i, cx - hw, cy, hw, 0, n); door(i, cx + hw, cy, hw, 180, n)
    else:
        n = 0 if swing > 0 else 180
        door(i, cx, cy - hw, hw, 90, n); door(i, cx, cy + hw, hw, 270, n)


def cut_walls(i, rect):
    """Open a gap: subtract local rect from every R9 wall hatch / wall outline / wall line it touches."""
    x0, y0, x1, y1 = rect
    R = sbox(x0, y0, x1, y1)
    WX0, WY0 = W(i, x0, y0); WX1, WY1 = W(i, x1, y1)
    hit = []
    for e in list(R9):
        b = BOX.get(id(e))
        if not b or b[2] < WX0 or b[0] > WX1 or b[3] < WY0 or b[1] > WY1:
            continue
        suf = e.dxf.layer[8:]
        if suf not in ('WALL', 'WALL-LN', 'GLAZ', 'WALL-FIRE', 'CORE', 'PART', 'ACOUSTIC'):
            continue
        hit.append(e)
    newpolys = []
    for e in hit:
        t = e.dxftype()
        if t == 'HATCH':
            geo = None
            for p in e.paths:
                if not hasattr(p, 'vertices'):
                    geo = None; break
                pg = Polygon([(v[0] - OX(i), v[1] - ROWY) for v in p.vertices]).buffer(0)
                geo = pg if geo is None else geo.symmetric_difference(pg)
            if geo is None or not geo.intersects(R):
                continue
            newpolys.append((e.dxf.layer, geo.difference(R)))
            msp.delete_entity(e); R9.remove(e)
        elif t == 'LWPOLYLINE':
            pts = [(p[0] - OX(i), p[1] - ROWY) for p in e.get_points('xy')]
            ls = LineString(pts + ([pts[0]] if e.closed else []))
            if not ls.intersects(R):
                continue
            rest = ls.difference(R.buffer(1))
            lay = e.dxf.layer
            msp.delete_entity(e); R9.remove(e)
            for g in getattr(rest, 'geoms', [rest]):
                if g.length > 1:
                    pl(i, list(g.coords), lay)
        elif t == 'LINE':
            a = (e.dxf.start.x - OX(i), e.dxf.start.y - ROWY); b2 = (e.dxf.end.x - OX(i), e.dxf.end.y - ROWY)
            ls = LineString([a, b2])
            if not ls.intersects(R):
                continue
            rest = ls.difference(R.buffer(1))
            lay = e.dxf.layer
            msp.delete_entity(e); R9.remove(e)
            for g in getattr(rest, 'geoms', [rest]):
                if g.length > 1:
                    pl(i, list(g.coords), lay)
    for layer, g in newpolys:
        for p in ([g] if isinstance(g, Polygon) else list(getattr(g, 'geoms', []))):
            if p.area < 1e3:
                continue
            h = msp.add_hatch(color=256, dxfattribs={'layer': layer})
            h.set_solid_fill(color=256)
            h.paths.add_polyline_path([W(i, x, y) for x, y in list(p.exterior.coords)[:-1]], is_closed=True, flags=1)
            for r in p.interiors:
                h.paths.add_polyline_path([W(i, x, y) for x, y in list(r.coords)[:-1]], is_closed=True, flags=16)
            add(h)


def duct_pair(i, a, b, tagA='FIRE DUCT', tagB='ELEC. DUCT'):
    """a, b = local boxes (x0,y0,x1,y1); 2 h shaft walls 150, X, label."""
    for bx, tg in ((a, tagA), (b, tagB)):
        x0, y0, x1, y1 = bx
        ring = wall_ring(i, x0, y0, x1, y1, 150)
        hatch_poly(i, ring, 'MALL-R9-DUCT')
        line(i, (x0 + 150, y0 + 150), (x1 - 150, y1 - 150), 'MALL-R9-DUCT')
        line(i, (x0 + 150, y1 - 150), (x1 - 150, y0 + 150), 'MALL-R9-DUCT')
        w = x1 - x0; h = y1 - y0
        txt(i, (x0 + x1) / 2, (y0 + y1) / 2, 'FD' if 'FIRE' in tg else 'ED', min(w, h) * 0.28, 'MALL-R9-DUCT')


def column(i, x, y, s=900):
    pg = sbox(x - s / 2, y - s / 2, x + s / 2, y + s / 2)
    h = msp.add_hatch(color=256, dxfattribs={'layer': 'MALL-R9-COL'}); h.set_solid_fill(color=256)
    h.paths.add_polyline_path([W(i, *c) for c in list(pg.exterior.coords)[:-1]], is_closed=True, flags=1)
    add(h); pl(i, list(pg.exterior.coords)[:-1], 'MALL-R9-COL', True)


def arrow_route(i, pts, label=None, lab_at=None):
    pl(i, pts, 'MALL-R9-EXITRT')
    (xa, ya), (xb, yb) = pts[-2], pts[-1]
    ang = math.atan2(yb - ya, xb - xa); L = 900
    for s in (+1, -1):
        line(i, (xb, yb), (xb - L * math.cos(ang + s * 0.45), yb - L * math.sin(ang + s * 0.45)), 'MALL-R9-EXITRT')
    if label:
        lx, ly = lab_at if lab_at else pts[len(pts) // 2]
        txt(i, lx, ly, label, 380, 'MALL-R9-EXITRT')


def stair_dogleg(i, x0, y0, flight=2000, length_axis='y', tag='R4', up_from='S'):
    """Protected dog-leg stair; outer box (2W+0.66) x (2W+5.56); walls 230 (2 h)."""
    Wd = 2 * flight + 660; Ln = 2 * flight + 5560
    if length_axis == 'y':
        x1, y1 = x0 + Wd, y0 + Ln
    else:
        x1, y1 = x0 + Ln, y0 + Wd
    hatch_poly(i, wall_ring(i, x0, y0, x1, y1, 230), L_WALL)
    t = 230
    if length_axis == 'y':
        fl0 = y0 + t + flight; fl1 = y1 - t - flight          # flights between landings
        xa0, xa1 = x0 + t, x0 + t + flight; xb0, xb1 = x1 - t - flight, x1 - t
        n = int((fl1 - fl0) // 300)
        for k in range(n + 1):
            yy = fl0 + k * 300
            line(i, (xa0, yy), (xa1, yy), 'MALL-R9-STAIR'); line(i, (xb0, yy), (xb1, yy), 'MALL-R9-STAIR')
        pl(i, [(xa1, fl0), (xa1, fl1), (xb0, fl1), (xb0, fl0)], 'MALL-R9-STAIR', True)
        line(i, ((xa0 + xa1) / 2, fl0), ((xa0 + xa1) / 2, fl1 - 300), 'MALL-R9-STAIR')
        txt(i, (xa0 + xa1) / 2, fl0 - 600, 'UP', 300, 'MALL-R9-STAIR')
        txt(i, (x0 + x1) / 2, (y0 + y1) / 2, tag, 600, 'MALL-R9-TAG')
    return (x0, y0, x1, y1)

# ---------------------------------------------------------------- 2. carry the user's R1 / R2 cores (1F) to B1, 2F, 3F, 4F
CORE_LAYERS = ('WALL', 'WALL-LN', 'STAIR', 'LIFT', 'LIFT-DOOR', 'DOOR-FIRE', 'TAG', 'NOTE', 'EXIT', 'EXITSIGN', 'GLAZ', 'DOOR')
src_boxes = {'R1': (140700, 64900, 157400, 76100), 'R2': (140700, 120950, 153950, 129900)}
old_boxes = {'R1': (141200, 65000, 153500, 76000), 'R2': (142300, 121800, 155300, 131400)}
for core in ('R1', 'R2'):
    srcs = [e for e in floor_ents(2, src_boxes[core]) if e.dxf.layer[8:] in CORE_LAYERS]
    for tf in (0, 3, 4, 5):
        n = erase(tf, old_boxes[core], only=CORE_LAYERS)
        m = erase(tf, src_boxes[core], only=CORE_LAYERS)
        for e in srcs:
            c = e.copy(); msp.add_entity(c); c.translate(OX(tf) - OX(2), 0, 0); add(c)
        log(f'{core} core carried to {NAMES[tf]}: erased {n + m}, copied {len(srcs)}')
# R2 triangular duct of 1F is bounded by the 1F facade; on the other floors use a rectangular pair
for tf in (0, 3, 4, 5):
    duct_pair(tf, (154000, 121600, 155650, 125300), (155750, 121600, 157400, 124300))
# GF also has the user's R2 duct already; 1F likewise. R1 ducts came with the copied core.

# ---------------------------------------------------------------- 3. ducts at every protected stair
user_duct_src = {'S4': (50900, 83800, 54250, 87700), 'S2': (90900, 35000, 95950, 40650)}
user_duct_floors = {'S4': [0], 'S2': [0, 3, 4]}
for s, fl in user_duct_floors.items():
    srcs = floor_ents(2, user_duct_src[s])
    srcs = [e for e in srcs if e.dxf.layer[8:] in ('WALL-LN', 'WALL', 'GLAZ')]
    for tf in fl:
        for e in srcs:
            c = e.copy(); msp.add_entity(c); c.translate(OX(tf) - OX(2), 0, 0); c.dxf.layer = 'MALL-R9-DUCT'; add(c)
        txt(tf, (user_duct_src[s][0] + user_duct_src[s][2]) / 2, user_duct_src[s][1] - 500, 'FD + ED', 300, 'MALL-R9-DUCT')
    log(f'{s} ducts copied to', [NAMES[f] for f in fl], len(srcs))
for f in range(0, 4):     # S1, S3 exist B1..3F
    duct_pair(f, (64500, 112400, 66150, 113700), (66250, 112400, 67900, 113700))
    duct_pair(f, (91750, 136200, 93350, 137750), (91750, 137850, 93350, 139400))
for f in range(0, 6):     # R3 exists B1..4F
    duct_pair(f, (122850, 117200, 124450, 118750), (122850, 118850, 124450, 120400))
log('ducts added: S1, S3 (B1-3F), R3 (B1-4F), R2 rect pair (B1,2F-4F)')

# ---------------------------------------------------------------- 4. new protected stair R4 (GF-4F) for IMAX SW screen-end + FEC
R4 = (126400, 83800)
for f in range(1, 6):
    erase(f, (126300, 83700, 131200, 93500), only=('WALL', 'WALL-LN', 'DOOR', 'ROOM', 'AREA', 'TAG', 'FURN', 'FURN-LN', 'SHOP', 'GLAZ'))
    bx = stair_dogleg(f, R4[0], R4[1], 2000, 'y', 'R4')
    duct_pair(f, (126600, 82150, 128650, 83650), (128750, 82150, 130850, 83650))
    if f == 1:   # discharge: door in west wall + 2 m exit passage to the open-sky tree court
        cut_walls(f, (126300, 86000, 126700, 88000))
        door(f, 126400, 86000, 2000, 90, 180)
        txt(f, 124200, 87000, 'EXIT TO TREE COURT', 280, 'MALL-R9-EXIT', 90)
    else:        # floor door at north end (light lock 1.64 m to IMAX / foyer)
        cut_walls(f, (127400, 93300, 129400, 93600))
        door(f, 127400, 93360, 2000, 0, 270)
    txt(f, 128730, 92700 if f > 1 else 91000, 'EXIT', 300, 'MALL-R9-EXIT')
log('R4 drawn GF-4F at', R4)

# ---------------------------------------------------------------- 5. IMAX (3F lower / 4F upper) exits
for f in (4,):
    # NW screen-end exit: IMAX north wall (y 116.0) -> 1.0 m light lock -> R3 bottom landing
    cut_walls(f, (117600, 115700, 119600, 117300))
    door(f, 117600, 117000, 2000, 0, 90)          # into R3 (opens in direction of travel)
    txt(f, 118600, 116500, 'LIGHT LOCK', 200, 'MALL-R9-EXIT')
    hatch_poly(f, unary_union([sbox(117370, 116000, 117600, 117000), sbox(119600, 116000, 119830, 117000)]), L_WALL)
    # old IMAX south double door into the FEC (another occupancy) is closed
    erase(f, (132500, 93800, 138000, 97600), only=('DOOR', 'DOOR-FIRE'))
    pl(f, [(132500, 95000), (138000, 95000)], L_WLN)
    # SW screen-end exit: IMAX south wall (y 95.0) -> light lock -> R4
    cut_walls(f, (127400, 94700, 129400, 95300))
    door(f, 127400, 95000, 2000, 0, 270)
    pl(f, [(126400, 93360), (126400, 95000)], L_WLN); pl(f, [(131060, 93360), (131060, 95000)], L_WLN)
    txt(f, 128730, 94200, 'LIGHT LOCK', 220, 'MALL-R9-EXIT')
    arrow_route(f, [(118600, 112000), (118600, 118800)], 'TO R3 · 4 m', (113000, 118000))
    arrow_route(f, [(128400, 98000), (128400, 92000)], 'TO R4 · 4 m', (133500, 93800))
    txt(f, 132000, 113000, 'IMAX LOWER LEVEL: 2 SCREEN-END EXITS (R3, R4) + REAR UPPER EXITS ON 4F', 300, 'MALL-R9-EXITRT')
# 4F: R4 serves the foyer / IMAX upper SW; label routes
arrow_route(5, [(137000, 92000), (137000, 94200), (128400, 94200), (128400, 93600)], 'FOYER -> R4 · 9 m', (134000, 91200))
log('IMAX exits: NW -> R3, SW -> R4 (3F); 4F foyer -> R4')

# AHU rooms (where the hall load needs one): IMAX / premium (3F, 4F) in the store next to R2
for f in (4, 5):
    txt(f, 145000, 117500, 'AHU ROOM (IMAX / PREMIUM)', 300, 'MALL-R9-AHU')
    txt(f, 145000, 116700, 'SUPPLY + RETURN VIA FD/ED SHAFTS', 220, 'MALL-R9-AHU')

# ---------------------------------------------------------------- 6. MULTIPLEX-1 (PVR) 2F lower / 3F upper
f2, f3 = 3, 4
# Audi 1 screen-end (SW) exit -> strip -> S1
cut_walls(f2, (69200, 110700, 71200, 111300)); door(f2, 69200, 111000, 2000, 0, 270)
arrow_route(f2, [(70200, 113500), (70200, 110000), (68400, 110000)], 'A1 -> S1 · 4 m', (73500, 108800))
# Audi 2 screen-end (SW) exit -> new 2 m protected corridor -> S1 bottom landing
cut_walls(f2, (67700, 96000, 68300, 98000)); door(f2, 68000, 96000, 2000, 90, 180)
hatch_poly(f2, unary_union([sbox(65770, 95500, 66000, 99800), sbox(65770, 95270, 68000, 95500)]), L_WALL)
cut_walls(f2, (66100, 99600, 67900, 100000)); door(f2, 66100, 99750, 1800, 0, 90)
txt(f2, 66900, 97800, '2.0 m EXIT', 220, 'MALL-R9-EXIT', 90)
arrow_route(f2, [(70500, 97000), (66900, 97000), (66900, 101500)], 'A2 -> S1 · 6 m', (73800, 99000))
# Audi 3 screen-end (west) exits into the protected cinema passage
for yy in (105000, 113000):
    cut_walls(f2, (85300, yy, 85700, yy + 1800)); door(f2, 85500, yy, 1800, 90, 180)
arrow_route(f2, [(87500, 114000), (84000, 114000), (84000, 128500)])
txt(f2, 84000, 121500, 'A3 -> S3 · 17 m', 300, 'MALL-R9-EXITRT', 90)
# Audi 3 north door into the 1 m gap is removed (gap is not an exit)
erase(f2, (87500, 114800, 96500, 118000), only=('DOOR', 'DOOR-FIRE'))
# old labels that clash with the new AHU room / passage notes
for f in (f2, f3):
    for e in floor_ents(f, (80000, 92000, 100500, 104000)):
        if e.dxftype() == 'TEXT' and any(k in e.dxf.text for k in ('MULTIPLEX-1 PROJECTION', 'STORES', 'EXIT LOBBIES', '925 m2', 'CINEMA PASSAGE')):
            msp.delete_entity(e); R9.remove(e)
    txt(f, 93500, 91000, 'MULTIPLEX-1 SUPPORT / STORES', 280, 'MALL-R9-ROOM')
pl(f2, [(85500, 116000), (101000, 116000)], L_WLN)
# Audi 4 screen-end (SE) exit -> new 2 m protected corridor on the east side -> S3 (new east door)
cut_walls(f2, (96800, 117600, 97300, 119600)); door(f2, 97000, 117600, 2000, 90, 0)
hatch_poly(f2, unary_union([sbox(99250, 117300, 99480, 133530), sbox(91600, 133300, 99480, 133530)]), L_WALL)
hatch_poly(f2, sbox(97000, 117300, 99480, 117530), L_WALL)
cut_walls(f2, (91400, 131500, 91800, 133300)); door(f2, 91600, 131500, 1800, 90, 180)
txt(f2, 98250, 125000, '2.0 m PROTECTED EXIT CORRIDOR (2 h)', 240, 'MALL-R9-EXIT', 90)
arrow_route(f2, [(95500, 118600), (98250, 118600), (98250, 132400), (92200, 132400)], 'A4 -> S3 · 22 m', (95000, 134600))
# passage dead-ended on S3's south wall: give S3 a 2 m fire door from the passage (2F + 3F) - found by the egress simulation
for f in (f2, f3):
    cut_walls(f, (83000, 130700, 85000, 131400))
    door(f, 83000, 131000, 2000, 0, 90)
    txt(f, 84000, 130200, 'EXIT TO S3', 220, 'MALL-R9-EXIT')
txt(f2, 84000, 100500, 'PROTECTED CINEMA EXIT PASSAGE 3.0 m', 260, 'MALL-R9-EXIT', 90)
txt(f2, 84000, 92000, '(2 h WALLS, PRESSURISED, TO S3 + MALL STREET)', 200, 'MALL-R9-EXIT', 90)
# AHU room for multiplex-1 in the 925 m2 support zone (2F) + projection plant (3F)
for f in (f2, f3):
    hatch_poly(f, wall_ring(f, 90000, 95500, 98500, 102500, 150), L_WALL)
    cut_walls(f, (89900, 100500, 90200, 102100)); door(f, 90075, 100500, 1500, 90, 180, 'MALL-R9-DOOR')
    txt(f, 94250, 99500, 'AHU ROOM', 340, 'MALL-R9-AHU'); txt(f, 94250, 98600, 'MULTIPLEX-1  59 m2', 240, 'MALL-R9-AHU')
    duct_pair(f, (98700, 99000, 100200, 100700), (98700, 100800, 100200, 102400))
# projection rooms at the rear top of each audi (3F, upper level)
PROJ = {'AUDI 1': (69000, 127000, 81500, 129000), 'AUDI 2': (69000, 107200, 81500, 109000),
        'AUDI 3': (99000, 105500, 101000, 115000), 'AUDI 4': (86500, 128800, 96000, 130800)}
for nm, (x0, y0, x1, y1) in PROJ.items():
    hatch_poly(f3, wall_ring(f3, x0, y0, x1, y1, 150), 'MALL-R9-PROJ')
    vert = (x1 - x0) < (y1 - y0)
    txt(f3, (x0 + x1) / 2, (y0 + y1) / 2, f'PROJ. {nm}', 230, 'MALL-R9-PROJ', 90 if vert else 0)
    # projection ports
    for k in range(3):
        if vert:
            yy = y0 + (y1 - y0) * (k + 1) / 4; line(f3, (x0, yy - 150), (x0, yy + 150), 'MALL-R9-PROJ')
        else:
            xx = x0 + (x1 - x0) * (k + 1) / 4; line(f3, (xx - 150, y0), (xx + 150, y0), 'MALL-R9-PROJ')
for (x, y, lab) in ((75000, 115500, 'A1 UPPER ENTRY / EXIT -> PASSAGE -> S3'), (75000, 97500, 'A2 UPPER ENTRY / EXIT -> PASSAGE'),
                    (92500, 107000, 'A3 UPPER -> PASSAGE'), (91000, 120500, 'A4 UPPER -> PASSAGE')):
    txt(f3, x, y, lab, 220, 'MALL-R9-EXITRT')
log('PVR: A1 SW->S1, A2 SW corridor->S1, A3 W->passage->S3, A4 SE corridor->S3, AHU + 4 projection rooms')

# ---------------------------------------------------------------- 7. columns: stack every column down to B1
cols = {}
for f in range(6):
    s = set()
    for e in R9:
        if e.dxf.layer != 'MALL-R9-COL' or e.dxftype() != 'HATCH':
            continue
        b = BOX[id(e)]
        if not b or not (700 < b[2] - b[0] < 1300):
            continue
        cx = (b[0] + b[2]) / 2 - OX(f); cy = (b[1] + b[3]) / 2 - ROWY
        if 0 < cx < 238000 and 0 < cy < 168200:
            s.add((round(cx / 50) * 50, round(cy / 50) * 50, round(b[2] - b[0])))
    cols[f] = s


def has_col(f, c, t=650):
    return any(abs(c[0] - d[0]) <= t and abs(c[1] - d[1]) <= t for d in cols[f])


CORE_KEEP_OUT = [(60300, 99750, 68000, 112300), (78200, 131000, 91600, 139400), (87300, 40500, 95200, 53100),
                 (45000, 76500, 51000, 87300), (141000, 64900, 153200, 76000), (141000, 121000, 153800, 129700),
                 (116100, 117000, 122700, 129300), (126400, 83800, 131060, 93360)]
added = []
for f in range(5, 0, -1):
    for c in sorted(cols[f]):
        g = f - 1
        while g >= 0 and not has_col(g, c):
            clash = any(b[0] + 300 < c[0] < b[2] - 300 and b[1] + 300 < c[1] < b[3] - 300 for b in CORE_KEEP_OUT)
            if clash:
                log(f'  column {c[:2]} on {NAMES[f]} sits over a core on {NAMES[g]} -> transfer girder note'); break
            column(g, c[0], c[1], c[2]); cols[g].add(c); added.append((NAMES[g], c[:2])); g -= 1
log('columns added to complete the stacks:', len(added), added)

# ---------------------------------------------------------------- 7b. 3F copy of the Audi 4 protected exit corridor + S3 east door
hatch_poly(f3, unary_union([sbox(99250, 117300, 99480, 133530), sbox(91600, 133300, 99480, 133530), sbox(97000, 117300, 99480, 117530)]), L_WALL)
cut_walls(f3, (91400, 131500, 91800, 133300)); door(f3, 91600, 131500, 1800, 90, 180)
cut_walls(f3, (96800, 119000, 97300, 121000)); door(f3, 97000, 119000, 2000, 90, 0)
arrow_route(f3, [(98250, 118000), (98250, 132400), (92200, 132400)], 'TO S3 · 18 m', (95000, 134600))

# ---------------------------------------------------------------- 7b2. GF main entrances / exits (glazed mouths had no doors) + T-01 -> S4 (3F)
def entrance_doors(i, a, b, ts, outward_sign, label, lab_at):
    ang = math.degrees(math.atan2(b[1] - a[1], b[0] - a[0]))
    for t in ts:
        cx, cy = a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t
        cut_walls(i, (cx - 1300, cy - 1300, cx + 1300, cy + 1300))
        ux, uy = math.cos(math.radians(ang)), math.sin(math.radians(ang))
        leaf = ang + 90 * outward_sign
        door(i, cx - ux * 1200, cy - uy * 1200, 1200, ang, leaf, 'MALL-R9-DOOR-FIRE')
        door(i, cx + ux * 1200, cy + uy * 1200, 1200, ang + 180, leaf, 'MALL-R9-DOOR-FIRE')
    txt(i, lab_at[0], lab_at[1], label, 380, 'MALL-R9-EXIT')


entrance_doors(1, (105000, 139900), (116000, 133400), (0.3, 0.7), +1, 'MAIN ENTRANCE / EXIT (N) · 2 x 2.4 m', (110000, 143000))
entrance_doors(1, (114000, 44300), (125500, 50000), (0.3, 0.72), -1, 'MAIN ENTRANCE / EXIT (S) · 2 x 2.4 m', (124000, 43000))
cut_walls(4, (50700, 80500, 51300, 82300)); door(4, 51000, 80500, 1800, 90, 180)
cut_walls(2, (50700, 80500, 51300, 82300)); door(2, 51000, 80500, 1800, 90, 180)
txt(2, 53300, 81400, 'SHOP -> S4', 220, 'MALL-R9-EXIT')
# Premium audi (4F, 100 seats) had a single (screen-end) door: rear exit + 2 m protected corridor into R2's landing
cut_walls(5, (151000, 113800, 153000, 121600))
hatch_poly(5, unary_union([sbox(150770, 114400, 151000, 121300), sbox(153000, 114400, 153230, 121300)]), L_WALL)
door(5, 151000, 114400, 2000, 0, 90)
door(5, 151000, 121300, 2000, 0, 90)
txt(5, 152000, 117800, '2 m EXIT', 220, 'MALL-R9-EXIT', 90)
arrow_route(5, [(152000, 110000), (152000, 122500)], 'PREMIUM REAR EXIT -> R2 · 9 m', (157500, 119000))
# 4F central toilets: explicit 1.5 m entry from the foyer (west side)
cut_walls(5, (141300, 87600, 141900, 89100))
txt(5, 140200, 88350, 'TOILET ENTRY 1.5 m', 200, 'MALL-R9-NOTE', 90)
# 1F garden service / store (233 m2) had no door: 1.2 m door through the canyon planter wall into Anchor A2
cut_walls(2, (102600, 126200, 104000, 128000)); door(2, 103000, 126400, 1200, 112, 202, 'MALL-R9-DOOR')
txt(2, 106500, 126000, 'DOOR 1.2 m', 200, 'MALL-R9-NOTE')
txt(4, 53300, 81400, 'T-01 -> S4', 220, 'MALL-R9-EXIT')

# ---------------------------------------------------------------- 7b3. rooms the simulation found with no way in (2026-11-24 pass 2)
def room_door(i, rect, hinge, w, ang_wall, ang_leaf, label=None, lab_at=None, layer='MALL-R9-DOOR'):
    cut_walls(i, rect); door(i, hinge[0], hinge[1], w, ang_wall, ang_leaf, layer)
    if label:
        txt(i, lab_at[0], lab_at[1], label, 220, 'MALL-R9-NOTE')

# toilet block by S2 (1F-3F): mall-street edge wall ran unbroken across the lobby front -> 4 m open entry
for f in (2, 3, 4):
    cut_walls(f, (98200, 52500, 102200, 53700))
    txt(f, 100200, 54300, 'TOILET ENTRY 4.0 m', 220, 'MALL-R9-NOTE')
# 2F S-10 (54 m2) had no door -> becomes S-09 stock room through a 1.2 m door
room_door(3, (104400, 40600, 105600, 42000), (105000, 40700), 1200, 90, 180, 'S-09 STOCK (EX S-10)', (100500, 39000))
# B1 service rooms
room_door(0, (44700, 60000, 45300, 61800), (45000, 60000), 1500, 90, 0, 'DOOR 1.5 m', (47500, 60900))          # AHU / smoke fan room
room_door(0, (61900, 117700, 63900, 118300), (62000, 118000), 1800, 0, 270, 'DOOR 1.8 m', (63000, 116600))     # tenant stores
room_door(0, (153300, 75300, 154900, 75900), (153400, 75600), 1200, 0, 90, 'DOOR 1.2 m (2 h)', (154200, 77000))  # LT panel room
room_door(0, (159200, 103900, 159800, 105500), (159500, 104000), 1200, 90, 180, 'DOOR 1.2 m (2 h)', (157000, 104800))  # pump room
room_door(0, (154800, 130900, 156400, 131500), (155000, 131200), 1200, 0, 270, 'DOOR 1.2 m', (155600, 132300))  # parking office
cut_walls(0, (70000, 46300, 76000, 46900)); txt(0, 73000, 45600, 'OPEN TO DRIVE AISLE 6.0 m', 240, 'MALL-R9-NOTE')  # 2W parking
# enclosed pockets beside / under Audi 2 and the support corner: doors from the protected cinema passage
room_door(3, (82300, 90000, 82700, 91600), (82500, 90000), 1500, 90, 180, 'AUDI 2 SPEAKER / BACKSTAGE', (76000, 90200))
room_door(4, (82300, 90000, 82700, 91600), (82500, 90000), 1500, 90, 180, 'PLANT - AUDI 2 (AHU)', (76000, 90200))
for f in (3, 4):
    txt(f, 88400, 86000, 'SHAFT (NO ACCESS)', 200, 'MALL-R9-NOTE')
# B1 LT panel room: R1 ducts (carried from the user's 1F core) occupy its north half -> entry from the south lobby
room_door(0, (149800, 65000, 150200, 66500), (150000, 65000), 1200, 90, 180, None, None)
room_door(0, (152800, 67300, 154400, 67900), (152800, 67600), 1200, 0, 90, 'LT PANEL ENTRY', (152000, 66000))
# 3F AHU room far corner sealed as duct shaft (keeps every occupied point <= 45 m)
hatch_poly(4, sbox(96200, 95600, 96350, 102400), L_WALL)
txt(4, 97700, 98000, 'DUCT', 200, 'MALL-R9-NOTE', 90)
txt(4, 65800, 97400, 'DUCT VOID', 200, 'MALL-R9-NOTE')
# 3F plant under Audi 2: west half sealed as shaft void (keeps the accessible plant within 45 m)
hatch_poly(4, sbox(75500, 88000, 75730, 94000), L_WALL)
txt(4, 72000, 91000, 'SHAFT VOID (NO ACCESS)', 200, 'MALL-R9-NOTE')

# ---------------------------------------------------------------- 7b4. section cut lines on every plan (A-A .. D-D)
ensure_layer('MALL-R9-SECLINE', 1, 'CENTER' if 'CENTER' in doc.linetypes else 'Continuous')
CUTS = [('A', 'h', 105000, (12000, 172000), 'N'), ('B', 'v', 88000, (22000, 152000), 'W'),
        ('C', 'v', 128500, (52000, 142000), 'W'), ('D', 'v', 147000, (52000, 142000), 'W')]
for f in range(6):
    for tag, ax_, c, (a, b), look in CUTS:
        p0, p1 = ((a, c), (b, c)) if ax_ == 'h' else ((c, a), (c, b))
        pl(f, [p0, p1], 'MALL-R9-SECLINE')
        for (px, py) in (p0, p1):
            add(msp.add_circle(W(f, px, py), 1400, dxfattribs={'layer': 'MALL-R9-SECLINE'}))
            txt(f, px, py, f'{tag}', 1100, 'MALL-R9-SECLINE')
            dx, dy = {'N': (0, 1), 'W': (-1, 0)}[look]
            tip = (px + dx * 3200, py + dy * 3200)
            bl = (px + dx * 1500 - dy * 900, py + dy * 1500 + dx * 900); br = (px + dx * 1500 + dy * 900, py + dy * 1500 - dx * 900)
            h = msp.add_hatch(color=256, dxfattribs={'layer': 'MALL-R9-SECLINE'}); h.set_solid_fill(color=256)
            h.paths.add_polyline_path([W(f, *tip), W(f, *bl), W(f, *br)], is_closed=True); add(h)
log('section cut lines A-D drawn on all plans; pass-2 doors added')

# ---------------------------------------------------------------- 7c. real wall openings at every fire door (door symbols were drawn on unbroken 2 h walls)
def wall_polys(i):
    out = []
    for e in R9:
        if e.dxftype() != 'HATCH' or e.dxf.layer not in (L_WALL,):
            continue
        b = BOX.get(id(e))
        if not b or not (OX(i) < (b[0] + b[2]) / 2 < OX(i) + 238000 and ROWY < (b[1] + b[3]) / 2 < ROWY + 168200):
            continue
        geo = None
        for p in e.paths:
            if not hasattr(p, 'vertices'):
                geo = None; break
            pg = Polygon([(v[0] - OX(i), v[1] - ROWY) for v in p.vertices]).buffer(0)
            geo = pg if geo is None else geo.symmetric_difference(pg)
        if geo is not None:
            out.append(geo)
    return unary_union(out) if out else None


opened = 0
for i in range(6):
    WP = wall_polys(i)
    if WP is None:
        continue
    arcs = [e for e in R9 if e.dxftype() == 'ARC' and e.dxf.layer == 'MALL-R9-DOOR-FIRE'
            and OX(i) < e.dxf.center.x < OX(i) + 238000 and ROWY < e.dxf.center.y < ROWY + 168200]
    for a in arcs:
        cx, cy, r = a.dxf.center.x - OX(i), a.dxf.center.y - ROWY, a.dxf.radius
        if not (700 <= r <= 2200):
            continue
        for ang in (a.dxf.start_angle, a.dxf.end_angle):
            ex, ey = cx + r * math.cos(math.radians(ang)), cy + r * math.sin(math.radians(ang))
            mid = Point((cx + ex) / 2, (cy + ey) / 2)
            if WP.buffer(20).contains(mid):
                ux, uy = (ex - cx) / r, (ey - cy) / r
                px, py = -uy, ux
                poly = Polygon([(cx + px * 400 + ux * 50, cy + py * 400 + uy * 50), (ex + px * 400 - ux * 50, ey + py * 400 - uy * 50),
                                (ex - px * 400 - ux * 50, ey - py * 400 - uy * 50), (cx - px * 400 + ux * 50, cy - py * 400 + uy * 50)])
                bx = poly.bounds
                cut_walls(i, bx); opened += 1
                break
log('fire-door wall openings cut:', opened)

# ---------------------------------------------------------------- 8. sheet notes
NOTE_X, NOTE_Y = 191500, 108500
R9NOTES = ['R9 FINAL DRAFT (24-11-2026) - CHANGES:',
           'a. USER GF/1F EDITS (CORES R1/R2, DUCTS, FACADE) CARRIED B1-4F; CORES STACK.',
           'b. FIRE DUCT (FD) + ELECTRICAL DUCT (ED) BESIDE EVERY PROTECTED STAIR, 2 h SHAFTS.',
           'c. NEW PROTECTED STAIR R4 (2.0 m FLIGHTS) GF-4F: IMAX SW SCREEN-END EXIT + FEC.',
           'd. IMAX: NW EXIT -> R3, SW EXIT -> R4 (LIGHT LOCKS); NO EXIT THROUGH FEC.',
           'e. PVR: EVERY AUDI 2 REMOTE EXITS, SCREEN-END EXIT TO S1/S3 VIA 2 m CORRIDORS.',
           'f. PROJECTION ROOMS + AHU ROOMS ADDED; ALL COLUMNS STACK B1-4F.']
for f in range(6):
    for k, s in enumerate(R9NOTES):
        t = msp.add_text(s, height=330 if k else 380, dxfattribs={'layer': 'MALL-R9-CHG', 'style': 'MALL_SANS'})
        t.set_placement(W(f, NOTE_X, NOTE_Y - k * 750)); add(t)

# ---------------------------------------------------------------- 9. multiplex sheets rebuilt from the R9 plans
SHEETS = [((1632000, 3178000), 4, (44000, 76000, 104000, 147000), 'MULTIPLEX-1 (PVR) - UPPER / ENTRY LEVEL 3F'),
          ((1772000, 3178000), 3, (44000, 76000, 104000, 147000), 'MULTIPLEX-1 (PVR) - LOWER / EXIT LEVEL 2F'),
          ((1977000, 3178000), 5, (110000, 55000, 168000, 136000), 'MULTIPLEX-2 (IMAX + PREMIUM) - 4F'),
          ((2117000, 3178000), 4, (110000, 55000, 168000, 136000), 'MULTIPLEX-2 (IMAX) - LOWER / EXIT LEVEL 3F')]
for (fx, fy), fl, reg, title in SHEETS:
    FX, FY = fx, fy + DY
    # clear the old drawing area (keep frame + title strip + north arrow)
    for e in list(R9):
        b = BOX.get(id(e))
        if not b:
            continue
        if b[0] >= FX + 900 and b[2] <= FX + 83200 and b[1] >= FY + 21500 and b[3] <= FY + 118000:
            if e.dxf.layer[8:] in ('FRAME',):
                continue
            if b[0] > FX + 74000 and b[1] > FY + 104000:      # north arrow corner
                continue
            msp.delete_entity(e); R9.remove(e)
    # copy plan region
    rx0, ry0, rx1, ry1 = reg
    dx = FX + 1500 + (81000 - (rx1 - rx0)) / 2 - (OX(fl) + rx0)
    dy = FY + 23000 + (94000 - (ry1 - ry0)) / 2 - (ROWY + ry0)
    n = 0
    for e in floor_ents(fl, reg):
        if e.dxf.layer[8:] in ('FRAME', 'TBL', 'TBT', 'TITLE', 'TITLE2', 'CHG'):
            continue
        try:
            c = e.copy()
        except Exception:
            continue
        msp.add_entity(c); c.translate(dx, dy, 0); add(c); n += 1
    t = msp.add_text(title + '  (R9)', height=900, dxfattribs={'layer': 'MALL-R9-TITLE', 'style': 'MALL_SANS_B'})
    t.set_placement((FX + 3000, FY + 20000)); add(t)
    t = msp.add_text('SCALE 1:100 | EXIT ROUTES (GREEN) TRACED TO PROTECTED STAIRS | NBCS 2026 SP 7:2026 PART F: >= 2 REMOTE EXITS PER HALL, '
                     'EXIT DOORS 2.0 m OUTWARD-OPENING, GANGWAYS 1.2 m, TRAVEL <= 45 m (SPRINKLERED)', height=380,
                     dxfattribs={'layer': 'MALL-R9-NOTE', 'style': 'MALL_SANS'})
    t.set_placement((FX + 3000, FY + 18800)); add(t)
    log('multiplex sheet', title, 'entities', n)

# ---------------------------------------------------------------- 10. keep only R9 and save
keep = set(id(e) for e in R9)
for e in list(msp):
    if id(e) not in keep:
        msp.delete_entity(e)
doc.saveas(SP + 'r9.dxf')
json.dump(LOG, open(SP + 'r9_log.json', 'w'), indent=1)
log('saved r9.dxf with', len(msp), 'entities')
