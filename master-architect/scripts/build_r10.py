"""R10 clean set from R9: one merged wall poche per floor, cores redrawn as single units (stair + fire lift
opening onto the stair landing + FD/ED + pressurisation shaft), premium audi removed (4F -> FEC extension + cafe),
leftover pockets reported for use assignment. Output r10.dxf (MALL-R10-* only)."""
import math, json, sys, collections
import ezdxf
from ezdxf import bbox
from shapely.geometry import Polygon, LineString, Point, box as sbox, MultiPolygon
from shapely.ops import unary_union

SP = "<WORK_DIR>"
DY = 700000.0
ROW9 = 4112000.0
ROWY = ROW9 + DY
NAMES = ['B1', 'GF', '1F', '2F', '3F', '4F']
LOG = []


def log(*a):
    s = ' '.join(str(x) for x in a); LOG.append(s); print(s)


def OX(i):
    return 1595000.0 + i * 260000.0


def W(i, x, y):
    return (OX(i) + x, ROWY + y)


doc = ezdxf.readfile(SP + 'r9.dxf')
msp = doc.modelspace()

# ---------------------------------------------------------------- 1. R9 -> R10 (move up 700 m, rename layers)
for lay in list(doc.layers):
    if lay.dxf.name.startswith('MALL-R9-'):
        nl = 'MALL-R10-' + lay.dxf.name[8:]
        if nl not in doc.layers:
            l = doc.layers.add(nl); l.color = lay.color; l.dxf.linetype = lay.dxf.linetype
for e in msp:
    if e.dxf.layer.startswith('MALL-R9-'):
        e.dxf.layer = 'MALL-R10-' + e.dxf.layer[8:]
    try:
        e.translate(0, DY, 0)
    except Exception:
        pass
    if e.dxftype() == 'TEXT':
        e.dxf.text = e.dxf.text.replace('R9', 'R10').replace('REV R10', 'REV R10')
R = list(msp)


def ebox(e):
    try:
        b = bbox.extents([e], fast=True)
        return (b.extmin.x, b.extmin.y, b.extmax.x, b.extmax.y) if b.has_data else None
    except Exception:
        return None


BOX = {id(e): ebox(e) for e in R}


def ensure(name, color=7):
    if name not in doc.layers:
        l = doc.layers.add(name); l.color = color
    return name


L_WALL, L_WLN = 'MALL-R10-WALL', 'MALL-R10-WALL-LN'
for nm, c in (('STAIR', 7), ('LIFT', 5), ('LIFT-DOOR', 5), ('DUCT', 1), ('DOOR-FIRE', 7), ('TAG', 7), ('NOTE', 7), ('ROOM', 7), ('EXIT', 3), ('CHG', 6), ('FURN', 8), ('SEAT', 6)):
    ensure('MALL-R10-' + nm, c)


def add(e):
    R.append(e); BOX[id(e)] = ebox(e); return e


def kill(e):
    try:
        msp.delete_entity(e)
    except Exception:
        pass
    if e in R:
        R.remove(e)


def pl(i, pts, layer, closed=False):
    return add(msp.add_lwpolyline([W(i, x, y) for x, y in pts], close=closed, dxfattribs={'layer': layer}))


def line(i, a, b, layer):
    return add(msp.add_line(W(i, *a), W(i, *b), dxfattribs={'layer': layer}))


def txt(i, x, y, s, h=320, layer='MALL-R10-NOTE', rot=0, style='MALL_SANS'):
    t = msp.add_text(s, height=h, rotation=rot, dxfattribs={'layer': layer, 'style': style})
    t.set_placement(W(i, x, y), align=ezdxf.enums.TextEntityAlignment.MIDDLE_CENTER)
    return add(t)


def hatch_geom(i, g, layer=L_WALL, outline=L_WLN):
    for p in ([g] if isinstance(g, Polygon) else list(getattr(g, 'geoms', []))):
        if p.is_empty or p.area < 2e4:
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


def door(i, hx, hy, w, ang_wall, ang_leaf, layer='MALL-R10-DOOR-FIRE'):
    lx = hx + w * math.cos(math.radians(ang_leaf)); ly = hy + w * math.sin(math.radians(ang_leaf))
    line(i, (hx, hy), (lx, ly), layer)
    a0, a1 = sorted([ang_wall % 360, ang_leaf % 360])
    if a1 - a0 > 180:
        a0, a1 = a1, a0 + 360
    add(msp.add_arc(W(i, hx, hy), w, a0, a1, dxfattribs={'layer': layer}))


def floor_of_box(b):
    if not b:
        return None
    cx, cy = (b[0] + b[2]) / 2, (b[1] + b[3]) / 2
    i = int((cx - 1595000) // 260000)
    if 0 <= i <= 5 and ROWY < cy < ROWY + 168200:
        return i
    return None


def local_poly(i, e):
    """polygon of a hatch (even-odd of paths) in local coords"""
    geo = None
    for p in e.paths:
        if not hasattr(p, 'vertices'):
            return None
        pg = Polygon([(v[0] - OX(i), v[1] - ROWY) for v in p.vertices]).buffer(0)
        geo = pg if geo is None else geo.symmetric_difference(pg)
    return geo

# ---------------------------------------------------------------- 2. cores: definitions (local mm)
# stair box, floors served, lifts (box, door side toward the stair landing), ducts (two boxes), extra solid shafts
CORES = {
    'S1': dict(box=(60300, 99750, 68000, 112300), floors=range(0, 5),
               lifts=[('FL1', (57300, 108800, 60300, 111800), 'E')],
               ducts=[(64500, 112300, 66150, 113900), (66250, 112300, 67900, 113900)],
               shafts=[('PRESS. SHAFT', (57300, 103900, 60300, 108800))],
               clear=[(57000, 99500, 68300, 114200)]),
    'S2': dict(box=(87300, 40500, 95200, 53100), floors=range(0, 5),
               lifts=[('FL2', (84400, 49900, 87300, 52800), 'E'), ('FL3', (84400, 41000, 87300, 43900), 'E')],
               ducts=[], shafts=[('PRESS. SHAFT', (84400, 43900, 87300, 49900))],
               clear=[(84100, 40300, 95500, 53300)]),
    'S3': dict(box=(78200, 131000, 91600, 139400), floors=range(0, 5),
               lifts=[('FL4', (88000, 139400, 90900, 142300), 'S')],
               ducts=[(91600, 136200, 93300, 137750), (91600, 137850, 93300, 139400)],
               shafts=[], clear=[(77900, 130700, 93600, 142600)]),
    'S4': dict(box=(45000, 76500, 51000, 87300), floors=range(0, 5), lifts=[],
               ducts=[(51000, 83900, 54100, 85650), (51000, 85750, 54100, 87500)], shafts=[],
               clear=[(44700, 76200, 54300, 87700)]),
    'R1': dict(box=(141000, 68800, 152700, 75900), floors=range(0, 6),
               lifts=[('SL2 FIRE+SERVICE', (141000, 65800, 144000, 68800), 'N'), ('FL5', (149600, 65800, 152600, 68800), 'N')],
               ducts=[(152560, 72255, 156300, 73703), (152560, 73933, 156970, 75430)], shafts=[],
               clear=[(140700, 65500, 157300, 76200)]),
    'R2': dict(box=(141000, 121300, 153700, 129500), floors=range(0, 6), lifts=[],
               ducts=[(153700, 121600, 155400, 125300), (155500, 121600, 157200, 124300)], shafts=[],
               clear=[(140700, 121000, 155400, 131500)]),
    'R3': dict(box=(116100, 117000, 122700, 129300), floors=range(0, 6),
               lifts=[('FL6', (122700, 125600, 125600, 128500), 'W')],
               ducts=[(122700, 117200, 124300, 118750), (122700, 118850, 124300, 120400)], shafts=[],
               clear=[(115800, 116700, 125900, 129600)]),
    'R4': dict(box=(126400, 83800, 131060, 93360), floors=range(1, 6), lifts=[],
               ducts=[(126600, 82150, 128650, 83650), (128750, 82150, 130850, 83650)], shafts=[],
               clear=[(126100, 81900, 131360, 93600)]),
}
OLD_LIFTS = {'FL1': (57100, 103700, 60500, 107000), 'FL2': (84200, 49600, 87500, 52900), 'FL3': (84200, 43900, 87500, 47300),
             'FL4': (83200, 139200, 87000, 142400), 'FL5': (144300, 66200, 146800, 68800), 'SL2': (141200, 66200, 143700, 68800),
             'FL6': (135300, 130300, 137700, 132600)}
OLD_DUCTS = {'S1': [(64400, 112300, 68000, 113800)], 'S3': [(91650, 136100, 93450, 139500)], 'R3': [(122750, 117100, 124550, 120500)],
             'R4': [(126500, 82050, 130950, 83750)], 'S4': [(50900, 83800, 54250, 87700)], 'R1': [(152400, 72000, 157300, 75700)],
             'R2': [(153900, 121500, 157500, 125400)]}
for _f in (1, 2):
    OLD_DUCTS[('R2', _f)] = []      # GF / 1F keep the user's triangular R2 duct


def ducts_for(name, i):
    if name == 'R2' and i in (1, 2):
        return []
    return CORES[name]['ducts']


KEEP = ('GRID', 'GRIDBUB', 'GRIDT', 'COL', 'FRAME', 'TITLE', 'TITLE2', 'TBL', 'TBT', 'SECLINE', 'CHG', 'NORTH', 'KEY', 'KEYH')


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


def clip_crossing(i, rect):
    """subtract rect from wall hatches / wall lines that cross it (keeps walls outside the core)"""
    Rr = sbox(*rect)
    for e in ents_in(i, rect, fully=False):
        suf = e.dxf.layer[9:]
        t = e.dxftype()
        if suf in KEEP:
            continue
        if t == 'HATCH' and suf in ('WALL', 'DUCT', 'SHAFT'):
            g = local_poly(i, e)
            if g is None or not g.intersects(Rr):
                continue
            lay = e.dxf.layer; kill(e); hatch_geom(i, g.difference(Rr), lay, None)
        elif t in ('LWPOLYLINE', 'LINE') and suf in ('WALL-LN', 'GLAZ', 'PART', 'DUCT', 'LIFT', 'STAIR', 'WALL-FIRE'):
            pts = [(p[0] - OX(i), p[1] - ROWY) for p in e.get_points('xy')] if t == 'LWPOLYLINE' else \
                [(e.dxf.start.x - OX(i), e.dxf.start.y - ROWY), (e.dxf.end.x - OX(i), e.dxf.end.y - ROWY)]
            closed = t == 'LWPOLYLINE' and e.closed
            ls = LineString(pts + ([pts[0]] if closed else []))
            if not ls.intersects(Rr):
                continue
            rest = ls.difference(Rr); lay = e.dxf.layer; kill(e)
            for g in getattr(rest, 'geoms', [rest]):
                if g.length > 30:
                    pl(i, list(g.coords), lay)


def ring(b, t):
    x0, y0, x1, y1 = b
    return sbox(x0, y0, x1, y1).difference(sbox(x0 + t, y0 + t, x1 - t, y1 - t))


def stair_flights(i, b, tag, up_note=True):
    x0, y0, x1, y1 = b; t = 230
    ix0, iy0, ix1, iy1 = x0 + t, y0 + t, x1 - t, y1 - t
    along_y = (iy1 - iy0) >= (ix1 - ix0)
    if along_y:
        Wd = ix1 - ix0; fw = (Wd - 200) / 2; land = min(2200, (iy1 - iy0) * 0.22)
        f0, f1 = iy0 + land, iy1 - land
        n = max(8, int((f1 - f0) // 300))
        for k in range(n + 1):
            yy = f0 + k * (f1 - f0) / n
            line(i, (ix0, yy), (ix0 + fw, yy), 'MALL-R10-STAIR'); line(i, (ix1 - fw, yy), (ix1, yy), 'MALL-R10-STAIR')
        pl(i, [(ix0 + fw, f0), (ix0 + fw, f1), (ix1 - fw, f1), (ix1 - fw, f0)], 'MALL-R10-STAIR', True)   # well + handrails
        line(i, (ix0 + fw / 2, f0 + 300), (ix0 + fw / 2, f1 - 300), 'MALL-R10-STAIR')
        line(i, (ix0 + fw / 2, f1 - 300), (ix0 + fw / 2 - 250, f1 - 700), 'MALL-R10-STAIR'); line(i, (ix0 + fw / 2, f1 - 300), (ix0 + fw / 2 + 250, f1 - 700), 'MALL-R10-STAIR')
        txt(i, ix0 + fw / 2, f0 - 500, 'UP', 280, 'MALL-R10-STAIR')
    else:
        Hd = iy1 - iy0; fw = (Hd - 200) / 2; land = min(2200, (ix1 - ix0) * 0.22)
        f0, f1 = ix0 + land, ix1 - land
        n = max(8, int((f1 - f0) // 300))
        for k in range(n + 1):
            xx = f0 + k * (f1 - f0) / n
            line(i, (xx, iy0), (xx, iy0 + fw), 'MALL-R10-STAIR'); line(i, (xx, iy1 - fw), (xx, iy1), 'MALL-R10-STAIR')
        pl(i, [(f0, iy0 + fw), (f1, iy0 + fw), (f1, iy1 - fw), (f0, iy1 - fw)], 'MALL-R10-STAIR', True)
        line(i, (f0 + 300, iy0 + fw / 2), (f1 - 300, iy0 + fw / 2), 'MALL-R10-STAIR')
        line(i, (f1 - 300, iy0 + fw / 2), (f1 - 700, iy0 + fw / 2 - 250), 'MALL-R10-STAIR'); line(i, (f1 - 300, iy0 + fw / 2), (f1 - 700, iy0 + fw / 2 + 250), 'MALL-R10-STAIR')
        txt(i, f0 - 600, iy0 + fw / 2, 'UP', 280, 'MALL-R10-STAIR')
    txt(i, (x0 + x1) / 2, (y0 + y1) / 2, tag, 520, 'MALL-R10-TAG', style='MALL_SANS_B')


def build_core(i, name, C, doors):
    sb = C['box']
    walls = [ring(sb, 230)]
    for _, lb, _s in C['lifts']:
        walls.append(ring(lb, 200))
    for db in C['ducts']:
        walls.append(ring(db, 150))
    for _, shb in C['shafts']:
        walls.append(ring(shb, 150))
    U = unary_union(walls)
    # openings: stair doors (kept from R9), lift doors toward the stair landing
    cuts = []
    for (hx, hy, r, a0, a1) in doors:
        for ang in (a0, a1):
            ex, ey = hx + r * math.cos(math.radians(ang)), hy + r * math.sin(math.radians(ang))
            mid = Point((hx + ex) / 2, (hy + ey) / 2)
            if U.buffer(60).contains(mid):
                cuts.append(LineString([(hx, hy), (ex, ey)]).buffer(400, cap_style=2))
                break
    lift_doors = []
    for nm, lb, side in C['lifts']:
        x0, y0, x1, y1 = lb; cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
        if side in 'EW':
            xw = x1 if side == 'E' else x0
            seg = LineString([(xw, cy - 550), (xw, cy + 550)])
        else:
            yw = y1 if side == 'N' else y0
            seg = LineString([(cx - 550, yw), (cx + 550, yw)])
        cuts.append(seg.buffer(260, cap_style=2)); lift_doors.append((nm, lb, side, seg))
    U2 = U.difference(unary_union(cuts)) if cuts else U
    hatch_geom(i, U2)
    # interiors
    stair_flights(i, sb, name)
    for nm, lb, side, seg in lift_doors:
        x0, y0, x1, y1 = lb
        line(i, (x0 + 350, y0 + 350), (x1 - 350, y1 - 350), 'MALL-R10-LIFT'); line(i, (x0 + 350, y1 - 350), (x1 - 350, y0 + 350), 'MALL-R10-LIFT')
        pl(i, [(x0 + 300, y0 + 300), (x1 - 300, y0 + 300), (x1 - 300, y1 - 300), (x0 + 300, y1 - 300)], 'MALL-R10-LIFT', True)
        (ax, ay), (bx, by) = seg.coords
        line(i, (ax, ay), (bx, by), 'MALL-R10-LIFT-DOOR')
        txt(i, (x0 + x1) / 2, y0 - 450 if side == 'N' else (y1 + 450 if side == 'S' else (y0 + y1) / 2 + 1700), nm, 230, 'MALL-R10-TAG')
    for k, db in enumerate(C['ducts']):
        x0, y0, x1, y1 = db
        line(i, (x0 + 150, y0 + 150), (x1 - 150, y1 - 150), 'MALL-R10-DUCT'); line(i, (x0 + 150, y1 - 150), (x1 - 150, y0 + 150), 'MALL-R10-DUCT')
        txt(i, (x0 + x1) / 2, (y0 + y1) / 2, 'FD' if k == 0 else 'ED', min(x1 - x0, y1 - y0) * 0.3, 'MALL-R10-DUCT')
    for nm, shb in C['shafts']:
        x0, y0, x1, y1 = shb
        line(i, (x0 + 150, y0 + 150), (x1 - 150, y1 - 150), 'MALL-R10-DUCT')
        txt(i, (x0 + x1) / 2, (y0 + y1) / 2, nm, 200, 'MALL-R10-DUCT', 90 if (y1 - y0) > (x1 - x0) else 0)
    for (hx, hy, r, a0, a1) in doors:
        add(msp.add_arc(W(i, hx, hy), r, a0, a1, dxfattribs={'layer': 'MALL-R10-DOOR-FIRE'}))
        lx, ly = hx + r * math.cos(math.radians(a1)), hy + r * math.sin(math.radians(a1))
        line(i, (hx, hy), (lx, ly), 'MALL-R10-DOOR-FIRE')


core_log = {}
for name, C in CORES.items():
    for i in C['floors']:
        # keep this floor's stair doors (fire-door arcs on / near the stair boundary)
        sb = C['box']; zone = sbox(*sb).buffer(700)
        doors = []
        for e in ents_in(i, (sb[0] - 2500, sb[1] - 2500, sb[2] + 2500, sb[3] + 2500), fully=False):
            if e.dxftype() == 'ARC' and e.dxf.layer[9:] in ('DOOR-FIRE', 'DOOR', 'WALL-LN', 'SANI-DOOR') and 700 <= e.dxf.radius <= 2300:
                c = (e.dxf.center.x - OX(i), e.dxf.center.y - ROWY)
                if zone.contains(Point(c)) and not sbox(sb[0] + 500, sb[1] + 500, sb[2] - 500, sb[3] - 500).contains(Point(c)):
                    doors.append((c[0], c[1], e.dxf.radius, e.dxf.start_angle, e.dxf.end_angle))
        # wipe the core zone (and old lift spots) then clip walls that cross it
        comps = [C['box']] + [lb for _, lb, _ in C['lifts']] + list(ducts_for(name, i)) + [sh for _, sh in C['shafts']]
        zones = [(b[0] - 60, b[1] - 60, b[2] + 60, b[3] + 60) for b in comps] + [OLD_LIFTS[n.split()[0]] for n, _, _ in C['lifts'] if n.split()[0] in OLD_LIFTS] + OLD_DUCTS.get((name, i), OLD_DUCTS.get(name, []))
        n_k = 0
        for zr in zones:
            for e in ents_in(i, zr, fully=True):
                if e.dxf.layer[9:] not in KEEP:
                    kill(e); n_k += 1
            clip_crossing(i, zr)
        C2 = dict(C); C2['ducts'] = list(ducts_for(name, i))
        build_core(i, name, C2, doors)
        core_log[(name, NAMES[i])] = (n_k, len(doors))
log('cores rebuilt:', len(core_log), 'floor-cores;', 'doors kept', sum(v[1] for v in core_log.values()))

# ---------------------------------------------------------------- 2b. access fixes found by the R10 simulation
for i in (2, 3, 4, 5):      # R2 south fire door onto its east landing (ducts now block the old east door)
    clip_crossing(i, (150600, 121000, 152400, 121600)); door(i, 150600, 121300, 1800, 0, 270)
clip_crossing(2, (146000, 80500, 148000, 80950)); door(2, 146000, 80700, 1200, 0, 270, 'MALL-R10-DOOR')
txt(2, 149500, 78000, 'F-25 STOCK', 260, 'MALL-R10-ROOM')
clip_crossing(4, (137000, 65800, 138600, 67700)); door(4, 137000, 66700, 1200, 0, 270, 'MALL-R10-DOOR')
clip_crossing(2, (64000, 99400, 65800, 100100)); door(2, 64000, 99750, 1800, 0, 90)          # S1 south door (1F street)
txt(2, 64900, 98700, 'EXIT', 260, 'MALL-R10-EXIT')
for i in (3, 4, 5):                                                                            # R1 north door restored
    clip_crossing(i, (150000, 75600, 151800, 76200)); door(i, 151800, 75900, 1800, 180, 270)
txt(4, 143500, 64400, 'HOUSEKEEPING STORE', 240, 'MALL-R10-ROOM')
clip_crossing(5, (155000, 113600, 156600, 114400)); door(5, 155000, 114000, 1200, 0, 90, 'MALL-R10-DOOR')
clip_crossing(5, (155000, 115800, 156600, 117000)); door(5, 155000, 116300, 1200, 0, 90, 'MALL-R10-DOOR')
txt(5, 157500, 117500, 'FEC STORE', 260, 'MALL-R10-ROOM')
for e in ents_in(5, (148000, 109000, 166000, 123500), fully=True):
    if e.dxftype() == 'TEXT' and 'PREMIUM' in e.dxf.text:
        e.dxf.text = 'FEC REAR EXIT CORRIDOR -> R2' if BOX[id(e)][0] < W(5, 153500, 0)[0] else ''
for e in ents_in(5, (138000, 112000, 152000, 122000), fully=True):
    if e.dxftype() == 'TEXT' and 'IMAX / PREMIUM' in e.dxf.text:
        e.dxf.text = 'AHU ROOM (IMAX / FEC)'
log('access fixes: R2 south doors, F-25 stock, housekeeping store, FEC store')

# ---------------------------------------------------------------- 3. remove the premium audi (4F) -> FEC extension + cafe
PA = (150000, 95000, 163500, 115200)
for e in ents_in(5, PA, fully=True):
    suf = e.dxf.layer[9:]
    if suf in ('SEAT', 'ROOM', 'ROOMB', 'AREA', 'EXITRT', 'NOTE', 'EXIT') or (e.dxftype() == 'LWPOLYLINE' and suf in ('WALL-LN',) and BOX[id(e)][3] - BOX[id(e)][1] < 400):
        kill(e)
for e in ents_in(5, (148000, 109000, 160000, 123500), fully=True):    # premium rear-exit corridor + arrow from R9
    if e.dxf.layer[9:] in ('EXITRT', 'EXIT'):
        kill(e)
txt(5, 156500, 106500, 'FEC EXTENSION · VR ARENA', 480, 'MALL-R10-ROOM', style='MALL_SANS_B')
txt(5, 156500, 105300, '+ CAFE LOUNGE  245 m2', 340, 'MALL-R10-ROOM')
for k, (x, y) in enumerate([(153500, 99000), (157000, 99000), (160000, 100500), (153500, 102000), (157000, 102300)]):
    add(msp.add_circle(W(5, x, y), 450, dxfattribs={'layer': 'MALL-R10-FURN'}))
    for a in range(0, 360, 90):
        add(msp.add_circle(W(5, x + 750 * math.cos(math.radians(a)), y + 750 * math.sin(math.radians(a))), 220, dxfattribs={'layer': 'MALL-R10-FURN'}))
for k in range(4):
    pl(5, [(152500 + k * 2600, 110000), (154500 + k * 2600, 110000), (154500 + k * 2600, 112500), (152500 + k * 2600, 112500)], 'MALL-R10-FURN', True)
    txt(5, 153500 + k * 2600, 111250, 'VR', 220, 'MALL-R10-FURN')
log('premium audi removed -> FEC extension + cafe (4F)')

# ---------------------------------------------------------------- 3b. leftover pockets in the PVR wing get a use (2F BOH / plant, 3F lounge + kiosks)
def fx(y):            # NW facade line x at height y (from (50.0,112.1) to (80.9,144.75))
    return 50000 + (y - 112100) * (30900 / 32650)


def part(i, a, b, t=115):
    hatch_geom(i, LineString([a, b]).buffer(t / 2, cap_style=2))


def cut(i, rect):
    clip_crossing(i, rect)


f2, f3 = 3, 4
# pocket A (NW triangle above S1)
part(f2, (fx(121000) - 300, 121000), (68000, 121000))
part(f2, (fx(127000) - 300, 127000), (68000, 127000))
cut(f2, (61000, 112100, 62600, 112500)); door(f2, 61000, 112300, 1500, 0, 90)        # staff door from S1 (2 h)
for y, (n1, n2) in ((117500, ('MULTIPLEX-1 BOH (STAFF)', 'LOCKERS + REST  48 m2')), (124000, ('MANAGER + FIRST AID', '38 m2')),
                    (129500, ('CLEANING + CONSUMABLES', 'STORE'))):
    xm = (max(fx(y), 52000) + 68000) / 2
    txt(f2, xm, y + 350, n1, 300, 'MALL-R10-ROOM'); txt(f2, xm, y - 350, n2, 240, 'MALL-R10-ROOM')
for y in (121000, 127000):
    cut(f2, (66400, y - 200, 67400, y + 200)); door(f2, 66400, y, 900, 0, 90, 'MALL-R10-DOOR')
part(f2, (66300, 113900), (66300, 130000))                                                 # staff corridor 1.6 m
txt(f2, 67150, 118500, 'STAFF', 200, 'MALL-R10-NOTE', 90)
# 3F: lounge + kiosks over the same triangle (opens off the 3F foyer)
txt(f3, 61500, 122500, 'CINEMA LOUNGE + F&B KIOSKS', 360, 'MALL-R10-ROOM', style='MALL_SANS_B')
txt(f3, 61500, 121500, '~200 m2 · 3 KIOSKS · 40 SEATS', 260, 'MALL-R10-ROOM')
for k, y in enumerate((116500, 119200, 125000)):
    x0 = max(fx(y), 52000) + 600
    pl(f3, [(x0, y), (x0 + 2400, y), (x0 + 2400, y + 1200), (x0, y + 1200)], 'MALL-R10-FURN', True)
    txt(f3, x0 + 1200, y + 600, f'K{k + 1}', 200, 'MALL-R10-FURN')
for (x, y) in ((63500, 117000), (66000, 117000), (63500, 127500), (66000, 127500), (64700, 124500)):
    add(msp.add_circle(W(f3, x, y), 400, dxfattribs={'layer': 'MALL-R10-FURN'}))
    for a in (0, 90, 180, 270):
        add(msp.add_circle(W(f3, x + 700 * math.cos(math.radians(a)), y + 700 * math.sin(math.radians(a))), 200, dxfattribs={'layer': 'MALL-R10-FURN'}))
# pocket B (strip east of the Audi 4 exit corridor)
for f, (n1, n2) in ((f2, ('AHU-2 PLANT (MULTIPLEX-1)', '2 h ROOM · 34 m2')), (f3, ('F&B STORE (CINEMA)', '34 m2'))):
    cut(f, (99350, 124200, 99600, 125700)); door(f, 99480, 124200, 1200, 90, 0, 'MALL-R10-DOOR')
    txt(f, 101900, 128000, n1, 240, 'MALL-R10-ROOM', 90); txt(f, 101900, 121600, n2, 200, 'MALL-R10-ROOM', 90)
for f in range(0, 5):     # stray wall stub left from the old FL4 position (NW of S3)
    for e in ents_in(f, (73300, 137300, 78150, 142300), fully=True):
        if e.dxf.layer[9:] not in KEEP:
            kill(e)
# BOH rooms open onto the staff corridor
for y in (118000, 124000, 128300):
    cut(f2, (66100, y - 450, 66500, y + 450)); door(f2, 66300, y - 450, 900, 90, 180, 'MALL-R10-DOOR')
for f in range(0, 6):     # old FL6 shaft on the north facade (FL6 now sits in the R3 core)
    for e in ents_in(f, (134800, 129600, 138400, 133300), fully=True):
        if e.dxf.layer[9:] not in KEEP:
            kill(e)
log('pockets A / B given uses on 2F + 3F')

# ---------------------------------------------------------------- 4. one merged wall poche per floor (no double walls anywhere)
merged = {}
for i in range(6):
    hs = []; geos = []
    for e in list(R):
        if e.dxftype() == 'HATCH' and e.dxf.layer == L_WALL:
            b = BOX.get(id(e)); f = floor_of_box(b)
            if f == i:
                g = local_poly(i, e)
                if g is not None and not g.is_empty:
                    hs.append(e); geos.append(g)
    if not geos:
        continue
    U = unary_union([g.buffer(0) for g in geos]).buffer(15).buffer(-15)
    blob = U.buffer(-700).buffer(720)
    if not blob.is_empty and blob.area > 2e6:
        log(f'  {NAMES[i]}: accidental solid fill removed', round(blob.area / 1e6, 1), 'm2 at', [round(v / 1000, 1) for v in blob.bounds])
        U = U.difference(blob)
    # outline polylines of the old hatches (lying on / inside the merged poche) are redundant
    Ui = U.buffer(40)
    dead = 0
    for e in list(R):
        if e.dxf.layer != L_WLN or e.dxftype() not in ('LWPOLYLINE', 'LINE'):
            continue
        b = BOX.get(id(e))
        if floor_of_box(b) != i:
            continue
        pts = [(p[0] - OX(i), p[1] - ROWY) for p in e.get_points('xy')] if e.dxftype() == 'LWPOLYLINE' else \
            [(e.dxf.start.x - OX(i), e.dxf.start.y - ROWY), (e.dxf.end.x - OX(i), e.dxf.end.y - ROWY)]
        if len(pts) < 2:
            continue
        ls = LineString(pts + ([pts[0]] if e.dxftype() == 'LWPOLYLINE' and e.closed else []))
        if Ui.contains(ls):
            kill(e); dead += 1
    for e in hs:
        kill(e)
    hatch_geom(i, U)
    merged[NAMES[i]] = (len(hs), dead)
log('merged poche per floor (hatches merged, redundant outlines removed):', merged)

# ---------------------------------------------------------------- 5. exact duplicate cleanup (same layer + same geometry)
seen = {}; dup = 0
for e in list(R):
    t = e.dxftype()
    try:
        if t == 'LINE':
            a = (round(e.dxf.start.x / 20), round(e.dxf.start.y / 20)); b = (round(e.dxf.end.x / 20), round(e.dxf.end.y / 20))
            k = (e.dxf.layer, 'L', tuple(sorted([a, b])))
        elif t == 'LWPOLYLINE':
            k = (e.dxf.layer, 'P', tuple(sorted((round(p[0] / 20), round(p[1] / 20)) for p in e.get_points('xy'))))
        elif t in ('ARC', 'CIRCLE'):
            k = (e.dxf.layer, t, round(e.dxf.center.x / 20), round(e.dxf.center.y / 20), round(e.dxf.radius / 20))
        elif t == 'TEXT':
            k = (e.dxf.layer, 'T', e.dxf.text, round(e.dxf.insert.x / 200), round(e.dxf.insert.y / 200))
        else:
            continue
    except Exception:
        continue
    if k in seen:
        kill(e); dup += 1
    else:
        seen[k] = e
log('exact duplicates removed:', dup)

# ---------------------------------------------------------------- 5b. multiplex sheets regenerated from the R10 plans
SHEETS = [((1632000, 3878000), 4, (44000, 76000, 104000, 147000), 'MULTIPLEX-1 (PVR) - UPPER / ENTRY LEVEL 3F (R10)'),
          ((1772000, 3878000), 3, (44000, 76000, 104000, 147000), 'MULTIPLEX-1 (PVR) - LOWER / EXIT LEVEL 2F (R10)'),
          ((1977000, 3878000), 5, (110000, 55000, 168000, 136000), 'MULTIPLEX-2 (IMAX) - UPPER LEVEL 4F + FEC EXTENSION (R10)'),
          ((2117000, 3878000), 4, (110000, 55000, 168000, 136000), 'MULTIPLEX-2 (IMAX) - LOWER / EXIT LEVEL 3F (R10)')]
for (fx_, fy_), fl, reg, title in SHEETS:
    FX, FY = fx_, fy_ + DY
    for e in list(R):
        b = BOX.get(id(e))
        if b and b[0] >= FX + 900 and b[2] <= FX + 83200 and b[1] >= FY + 18000 and b[3] <= FY + 118000:
            if e.dxf.layer.endswith('-FRAME') or (b[0] > FX + 74000 and b[1] > FY + 104000):
                continue
            kill(e)
    rx0, ry0, rx1, ry1 = reg
    dx = FX + 1500 + (81000 - (rx1 - rx0)) / 2 - (OX(fl) + rx0)
    dy = FY + 23000 + (94000 - (ry1 - ry0)) / 2 - (ROWY + ry0)
    for e in ents_in(fl, reg, fully=True):
        if e.dxf.layer[9:] in ('FRAME', 'TBL', 'TBT', 'TITLE', 'TITLE2', 'CHG', 'SECLINE'):
            continue
        try:
            c = e.copy()
        except Exception:
            continue
        msp.add_entity(c); c.translate(dx, dy, 0); add(c)
    t = msp.add_text(title, height=900, dxfattribs={'layer': 'MALL-R10-TITLE', 'style': 'MALL_SANS_B'}); t.set_placement((FX + 3000, FY + 20000)); add(t)
    t = msp.add_text('SCALE 1:100 | EXIT ROUTES TRACED TO PROTECTED STAIRS | NBCS 2026 SP 7:2026 PART F: >= 2 REMOTE EXITS PER HALL, EXIT DOORS 2.0 m, TRAVEL <= 45 m',
                     height=380, dxfattribs={'layer': 'MALL-R10-NOTE', 'style': 'MALL_SANS'}); t.set_placement((FX + 3000, FY + 18800)); add(t)
log('multiplex sheets regenerated from R10 plans')

# ---------------------------------------------------------------- 6. revision note
for i in range(6):
    for e in ents_in(i, (185000, 90000, 238000, 112000), fully=True):
        if e.dxf.layer.endswith('-CHG'):
            kill(e)
    for k, s in enumerate(['R10 (24-11-2026) - CLEAN SET:', 'a. ONE MERGED POCHE PER FLOOR - NO DOUBLE WALLS / LINES.',
                           'b. CORES REDRAWN AS ONE UNIT: STAIR + FIRE LIFT ON THE STAIR LANDING + FD / ED + PRESS. SHAFT.',
                           'c. PREMIUM AUDI REMOVED: 4F FEC EXTENSION (VR ARENA) + CAFE LOUNGE.',
                           'd. LEFTOVER POCKETS GIVEN A USE (SHOPS 2F, FOOD / FEC 3F).']):
        t = msp.add_text(s, height=360 if k else 400, dxfattribs={'layer': 'MALL-R10-CHG', 'style': 'MALL_SANS'})
        t.set_placement(W(i, 191500, 108500 - k * 750)); add(t)

doc.saveas(SP + 'r10.dxf')
json.dump(LOG, open(SP + 'r10_log.json', 'w'), indent=1)
log('saved r10.dxf', len(msp))
