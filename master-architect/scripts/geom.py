"""Floor geometry from the R9 DXF: vectors (shapely) + 250 mm rasters (walkable / inside / walls).
Used by the section generator and the egress simulation."""
import os, pickle, math
import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage
import ezdxf
from shapely.geometry import Polygon, LineString, Point, box as sbox
from shapely.ops import unary_union

SP = "<WORK_DIR>"
ROWY = float(os.environ.get('GEOM_ROWY', '4112000'))
SRC = os.environ.get('GEOM_SRC', 'r9.dxf')
PFX = len(os.environ.get('GEOM_PFX', 'MALL-R9-'))
RES = 250.0
WX, WY = 238000.0, 168200.0
NX, NY = int(WX / RES), int(WY / RES)
NAMES = ['B1', 'GF', '1F', '2F', '3F', '4F']
FFL = {0: -4450, 1: 500, 2: 5900, 3: 10700, 4: 15500, 5: 20600}
ROOF_LW, ROOF_RW = 20600, 30000
STAIRS = {  # local boxes; floors served
    'S1': ((60300, 99750, 68000, 112300), range(0, 5)), 'S2': ((87300, 40500, 95200, 53100), range(0, 5)),
    'S3': ((78200, 131000, 91600, 139400), range(0, 5)), 'S4': ((45000, 76500, 51000, 87300), range(0, 5)),
    'R1': ((141000, 68800, 152700, 75900), range(0, 6)), 'R2': ((141000, 121300, 153700, 129500), range(0, 6)),
    'R3': ((116100, 117000, 122700, 129300), range(0, 6)), 'R4': ((126400, 83800, 131060, 93360), range(1, 6))}


def OX(i):
    return 1595000.0 + i * 260000.0


def load_floors():
    cache = SP + 'geom_cache_' + SRC + '.pkl'
    if os.path.exists(cache) and os.path.getmtime(cache) > os.path.getmtime(SP + SRC):
        return pickle.load(open(cache, 'rb'))
    doc = ezdxf.readfile(SP + SRC); msp = doc.modelspace()
    F = {i: {k: [] for k in ('wall', 'col', 'duct', 'lift', 'void', 'glaz', 'wline', 'esc', 'seat', 'door', 'stairln', 'sani', 'proj')} for i in range(6)}

    def floor_of(x, y):
        i = int((x - 1595000) // 260000)
        if 0 <= i <= 5 and ROWY < y < ROWY + WY:
            return i
        return None

    for e in msp:
        L = e.dxf.layer[PFX:]; t = e.dxftype()
        try:
            if t == 'HATCH' and L in ('WALL', 'COL', 'DUCT', 'PROJ', 'SHAFT'):
                geo = None; i = None
                for p in e.paths:
                    if not hasattr(p, 'vertices'):
                        geo = None; break
                    v0 = p.vertices[0]; i = floor_of(v0[0], v0[1]) if i is None else i
                    if i is None:
                        break
                    pg = Polygon([(v[0] - OX(i), v[1] - ROWY) for v in p.vertices]).buffer(0)
                    geo = pg if geo is None else geo.symmetric_difference(pg)
                if geo is not None and i is not None:
                    F[i]['wall' if L in ('WALL', 'SHAFT') else L.lower()].append(geo)
            elif t in ('LWPOLYLINE', 'LINE'):
                pts = [tuple(p[:2]) for p in e.get_points('xy')] if t == 'LWPOLYLINE' else [(e.dxf.start.x, e.dxf.start.y), (e.dxf.end.x, e.dxf.end.y)]
                i = floor_of(*pts[0])
                if i is None:
                    continue
                loc = [(x - OX(i), y - ROWY) for x, y in pts]
                closed = t == 'LWPOLYLINE' and e.closed
                if L == 'VOID' and closed and len(loc) >= 3:
                    F[i]['void'].append(Polygon(loc).buffer(0))
                elif L == 'LIFT' and closed:
                    F[i]['lift'].append(Polygon(loc).buffer(0))
                elif L == 'ESC' and closed and len(loc) >= 3:
                    F[i]['esc'].append(Polygon(loc).buffer(0))
                elif L in ('WALL-LN', 'DUCT', 'WALL-FIRE', 'ACOUSTIC', 'PART'):
                    F[i]['wline'].append(LineString(loc + ([loc[0]] if closed else [])))
                elif L == 'GLAZ':
                    F[i]['glaz'].append(LineString(loc + ([loc[0]] if closed else [])))
                elif L == 'SEAT':
                    F[i]['seat'].append(LineString(loc))
                elif L == 'STAIR':
                    F[i]['stairln'].append(LineString(loc + ([loc[0]] if closed else [])))
                elif L in ('SANI-PART',):
                    F[i]['sani'].append(LineString(loc + ([loc[0]] if closed else [])))
            elif t == 'ARC' and L in ('DOOR', 'DOOR-FIRE', 'SANI-DOOR'):
                i = floor_of(e.dxf.center.x, e.dxf.center.y)
                if i is not None:
                    F[i]['door'].append((e.dxf.center.x - OX(i), e.dxf.center.y - ROWY, e.dxf.radius, L))
        except Exception:
            pass
    pickle.dump(F, open(cache, 'wb'))
    return F


def _draw(img, geom, fill=1, width=0):
    d = ImageDraw.Draw(img)
    gs = [geom] if not hasattr(geom, 'geoms') else list(geom.geoms)
    for g in gs:
        if g.is_empty:
            continue
        if g.geom_type == 'Polygon':
            d.polygon([(x / RES, y / RES) for x, y in g.exterior.coords], fill=fill)
            for r in g.interiors:
                d.polygon([(x / RES, y / RES) for x, y in r.coords], fill=0)
        elif g.geom_type in ('LineString', 'LinearRing'):
            d.line([(x / RES, y / RES) for x, y in g.coords], fill=fill, width=max(1, int(width)))
        elif g.geom_type in ('MultiPolygon', 'MultiLineString', 'GeometryCollection'):
            for h in g.geoms:
                _draw(img, h, fill, width)


def rasters(F, i):
    """returns dict: wall (bool), inside (bool), walk (bool)"""
    f = F[i]
    wall = Image.new('1', (NX, NY), 0)
    for g in f['wall'] + f['col'] + f['duct'] + f['lift'] + f['proj']:
        _draw(wall, g)
    thin = Image.new('1', (NX, NY), 0)
    for g in f['wline'] + f['glaz'] + f['sani']:
        _draw(thin, g, 1, 1)
    T = np.array(thin, dtype=bool)
    # doors: open thin wall lines inside every door swing (leaf drawn over glazing / outline)
    yy, xx = np.mgrid[0:NY, 0:NX]
    for (cx, cy, r, L) in f['door']:
        if r < 600 or r > 2600:
            continue
        ix0, ix1 = int((cx - r) / RES) - 1, int((cx + r) / RES) + 2
        iy0, iy1 = int((cy - r) / RES) - 1, int((cy + r) / RES) + 2
        ix0, iy0 = max(ix0, 0), max(iy0, 0)
        sub = (xx[iy0:iy1, ix0:ix1] * RES + RES / 2 - cx) ** 2 + (yy[iy0:iy1, ix0:ix1] * RES + RES / 2 - cy) ** 2 <= (r * 0.98) ** 2
        T[iy0:iy1, ix0:ix1] &= ~sub
        if L == 'DOOR-FIRE':     # fire doors in 2 h walls: the opening is cut in the R9 drawing, honour it in the hatch too
            WW = np.array(wall, dtype=bool)
            WW[iy0:iy1, ix0:ix1] &= ~sub
            wall = Image.fromarray(WW)
    W_ = np.array(wall, dtype=bool) | T
    # inside: flood fill from outside with walls dilated to close doors <= 2.6 m
    closed = ndimage.binary_dilation(W_, iterations=6)
    outside = ~closed
    lab, n = ndimage.label(outside)
    border = set(np.unique(np.concatenate([lab[0, :], lab[-1, :], lab[:, 0], lab[:, -1]])))
    out_mask = np.isin(lab, list(border - {0}))
    inside = ~ndimage.binary_dilation(out_mask, iterations=6) & ~W_
    inside = ndimage.binary_fill_holes(inside | W_) & ~out_mask
    void = Image.new('1', (NX, NY), 0)
    for g in f['void'] + f['esc']:
        _draw(void, g)
    V = np.array(void, dtype=bool)
    walk = inside & ~W_ & ~V
    return {'wall': W_, 'inside': inside, 'walk': walk, 'void': V}


if __name__ == '__main__':
    F = load_floors()
    for i in range(6):
        R = rasters(F, i)
        print(NAMES[i], 'inside m2', int(R['inside'].sum() * RES * RES / 1e6), 'walk m2', int(R['walk'].sum() * RES * RES / 1e6),
              {k: len(v) for k, v in F[i].items()})
