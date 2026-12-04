"""section_from_plan.py - derive a building section FROM the floor plans (master-architect skill, A079).

Reads one DXF holding the floor plans (each floor anywhere in the drawing, given by an origin),
follows a section cut line (straight or jogged, any angle) through every floor and reports, per floor:
  CUT    : walls, columns, doors, windows, stairs, lifts, voids crossed (stations along the cut, metres)
  BEYOND : elements visible within the depth of view on the look side (projected onto the cut)
  GRID   : grid lines crossed (+ bubble labels when found)
plus consistency WARNINGS (misses stairs, cut along a wall, columns not stacked, riser fit,
level table errors, cut through a column centre). Optional outputs: a schematic section preview
PNG and a DXF of the schematic section (x = station, y = level) to start drafting from.

Usage:
    python section_from_plan.py section_config.json [--json out.json] [--preview out.png] [--dxf out.dxf]

Config (JSON):
{
  "dxf": "plans.dxf",              # path (relative to the config file is OK)
  "units_to_m": 1.0,               # drawing units -> metres (mm drawing: 0.001)
  "layers": {                      # fnmatch patterns, case-insensitive
     "wall": ["*WALL*", "*POCHE*"], "column": ["*COL*"], "door": ["*DOOR*"],
     "window": ["*GLAZ*", "*WIN*"], "stair": ["*STAIR*"], "lift": ["*LIFT*"],
     "void": ["*VOID*", "*ATRIUM*"], "grid": ["*GRID*"]
  },
  "floors": [                      # bottom to top
     {"name": "GF", "ffl": 0.45, "height": 4.35, "origin": [0, 0], "window": [x0, y0, x1, y1]},
     {"name": "L1", "ffl": 4.80, "height": 4.35, "origin": [260, 0]}
  ],
  "cut": {"name": "A-A", "points": [[x, y], [x, y]], "look": "left", "depth": 25},
  "defaults": {"door_head": 2.1, "sill": 0.9, "win_head": 2.1, "slab": 0.2, "riser_max": 0.19,
               "riser_target": 0.15, "max_wall": 0.6}
}
Cut points are in FLOOR-LOCAL coordinates (drawing units, relative to each floor's origin).
"look": which side of the cut (walking from the first point to the last) you look at.
"""
import argparse
import fnmatch
import json
import math
import os
import sys

try:
    import ezdxf
    from ezdxf import path as ezpath
    from shapely.geometry import LineString, Point, Polygon, MultiLineString, GeometryCollection
    from shapely.ops import unary_union
except ImportError as e:  # pragma: no cover
    sys.exit(f"Missing library: {e}. Install with: pip install ezdxf shapely matplotlib")

CATS = ('wall', 'column', 'door', 'window', 'stair', 'lift', 'void')
DEFAULTS = dict(door_head=2.1, sill=0.9, win_head=2.1, slab=0.2, riser_max=0.19, riser_target=0.15,
                max_wall=0.6, flatten=0.05)


# ------------------------------------------------------------------ reading
def _match(layer, patterns):
    lay = layer.upper()
    return any(fnmatch.fnmatch(lay, p.upper()) for p in patterns)


def _iter_entities(msp):
    """Model-space entities with INSERTs exploded (virtual, nested)."""
    stack = list(msp)
    while stack:
        e = stack.pop()
        if e.dxftype() == 'INSERT':
            try:
                for v in e.virtual_entities():
                    if v.dxf.layer == '0':
                        v.dxf.layer = e.dxf.layer  # BYBLOCK-style layer inheritance
                    stack.append(v)
            except Exception:
                pass
            continue
        yield e


def _xy(v):
    return (float(v[0]), float(v[1]))


CONVERT_ERRORS = {}


def _geoms(e, flatten):
    """Return (polygons, lines) in drawing units for one entity."""
    t = e.dxftype()
    polys, lines = [], []
    try:
        if t == 'LINE':
            lines.append(LineString([_xy(e.dxf.start), _xy(e.dxf.end)]))
        elif t in ('LWPOLYLINE', 'POLYLINE', 'SPLINE', 'ARC', 'ELLIPSE'):
            p = ezpath.make_path(e)
            pts = [_xy(v) for v in p.flattening(flatten)]
            closed = getattr(e, 'closed', False) or (t == 'LWPOLYLINE' and e.closed) or \
                (t == 'POLYLINE' and e.is_closed)
            if len(pts) >= 3 and closed:
                pg = Polygon(pts)
                polys.append(pg if pg.is_valid else pg.buffer(0))
            elif len(pts) >= 2:
                lines.append(LineString(pts))
        elif t == 'CIRCLE':
            polys.append(Point(_xy(e.dxf.center)).buffer(e.dxf.radius, 24))
        elif t == 'HATCH':
            for p in ezpath.from_hatch(e):
                pts = [_xy(v) for v in p.flattening(flatten)]
                if len(pts) >= 3:
                    pg = Polygon(pts)
                    polys.append(pg if pg.is_valid else pg.buffer(0))
        elif t == 'SOLID':
            pts = [_xy(e.dxf.vtx0), _xy(e.dxf.vtx1), _xy(e.dxf.vtx3), _xy(e.dxf.vtx2)]
            polys.append(Polygon(pts).buffer(0))
    except Exception as ex:  # count, never hide silently
        key = f"{t}: {type(ex).__name__}: {ex}"
        CONVERT_ERRORS[key] = CONVERT_ERRORS.get(key, 0) + 1
    return polys, lines


def load_floor(doc, layers, floor, units, flatten):
    """Per category: dict(polys=[...], lines=[...]) in floor-local METRES. Also grid lines + texts."""
    ox, oy = floor.get('origin', [0, 0])
    win = floor.get('window')
    out = {c: {'polys': [], 'lines': []} for c in CATS}
    grid_lines, grid_texts = [], []

    def tr(g):
        from shapely import affinity
        g = affinity.translate(g, -ox, -oy)
        return affinity.scale(g, units, units, origin=(0, 0))

    for e in _iter_entities(doc.modelspace()):
        lay = e.dxf.get('layer', '0')
        if win:
            try:
                bb = ezdxf.bbox.extents([e], fast=True)
                if not bb.has_data or bb.extmax.x < win[0] or bb.extmin.x > win[2] or bb.extmax.y < win[1] or bb.extmin.y > win[3]:
                    continue
            except Exception:
                pass
        if _match(lay, layers.get('grid', [])):
            if e.dxftype() in ('TEXT', 'MTEXT', 'ATTRIB'):
                txt = e.plain_text() if e.dxftype() == 'MTEXT' else e.dxf.text
                ins = e.dxf.insert
                grid_texts.append((tr(Point(ins[0], ins[1])), txt.strip()))
            else:
                _, ls = _geoms(e, flatten)
                grid_lines += [tr(l) for l in ls]
            continue
        for c in CATS:
            if _match(lay, layers.get(c, [])):
                ps, ls = _geoms(e, flatten)
                out[c]['polys'] += [tr(p) for p in ps if not p.is_empty]
                out[c]['lines'] += [tr(l) for l in ls]
                break
    return out, grid_lines, grid_texts


# ------------------------------------------------------------------ geometry along the cut
def merge(iv, gap=0.02):
    iv = sorted([tuple(sorted(i)) for i in iv])
    out = []
    for a, b in iv:
        if out and a <= out[-1][1] + gap:
            out[-1] = (out[-1][0], max(out[-1][1], b))
        else:
            out.append((a, b))
    return [(round(a, 3), round(b, 3)) for a, b in out]


def _parts(g):
    if g.is_empty:
        return []
    if hasattr(g, 'geoms'):
        r = []
        for x in g.geoms:
            r += _parts(x)
        return r
    return [g]


def cut_intervals(cut, polys, lines, max_wall, mode='pair', ref=None):
    """Stations crossed (projected onto ref, default the cut itself).
    Polygons give intervals directly. Line-work: mode 'pair' pairs consecutive crossings that are
    <= max_wall apart (double-line walls); mode 'cluster' joins all crossings closer than max_wall
    (glazing lines, stair treads, lift lines). Unpaired single crossings are returned separately."""
    ref = ref or cut
    iv = []
    if polys:
        u = unary_union([p for p in polys if p.is_valid and not p.is_empty])
        for part in _parts(u.intersection(cut)):
            if part.geom_type == 'LineString' and part.length > 1e-6:
                s = [ref.project(Point(c)) for c in (part.coords[0], part.coords[-1])]
                iv.append((min(s), max(s)))
    singles = []
    if lines:
        st = []
        for l in lines:
            for part in _parts(l.intersection(cut)):
                if part.geom_type == 'Point':
                    st.append(ref.project(part))
                elif part.geom_type == 'LineString':  # collinear overlap
                    s = [ref.project(Point(c)) for c in (part.coords[0], part.coords[-1])]
                    iv.append((min(s), max(s)))
        st = sorted(set(round(s, 4) for s in st))
        if mode == 'cluster':
            grp = []
            for s in st:
                if grp and s - grp[-1] > max_wall:
                    (iv.append((grp[0], grp[-1])) if len(grp) > 1 else singles.append(grp[0]))
                    grp = []
                grp.append(s)
            if grp:
                (iv.append((grp[0], grp[-1])) if len(grp) > 1 else singles.append(grp[0]))
        else:
            i = 0
            while i < len(st):
                if i + 1 < len(st) and st[i + 1] - st[i] <= max_wall:
                    iv.append((st[i], st[i + 1]))
                    i += 2
                else:
                    singles.append(st[i])
                    i += 1
    return merge(iv), [round(s, 3) for s in singles]


def _iv_intersect(a, b):
    out = []
    for a0, a1 in a:
        for b0, b1 in b:
            lo, hi = max(a0, b0), min(a1, b1)
            if hi - lo > 0.02:
                out.append((lo, hi))
    return merge(out)


def _iv_subtract(a, b):
    out = []
    for a0, a1 in a:
        segs = [(a0, a1)]
        for b0, b1 in b:
            nxt = []
            for s0, s1 in segs:
                if b1 <= s0 or b0 >= s1:
                    nxt.append((s0, s1))
                    continue
                if b0 > s0:
                    nxt.append((s0, b0))
                if b1 < s1:
                    nxt.append((b1, s1))
            segs = nxt
        out += [s for s in segs if s[1] - s[0] > 0.02]
    return merge(out)


def _offset(line, dist):
    try:
        return line.offset_curve(dist)
    except AttributeError:  # shapely < 2
        return line.parallel_offset(abs(dist), 'left' if dist > 0 else 'right')


def find_openings(cut, geo, wall_iv, max_wall, offsets=(0.4, 0.8, 1.2)):
    """Wall openings crossed by the cut: a wall present on BOTH sides of the cut (sampled on
    parallel offset lines) but absent ON the cut = a door/window/plain opening in that wall."""
    gaps = []
    for d in offsets:
        sides = []
        for sgn in (1, -1):
            ol = _offset(cut, sgn * d)
            if ol.is_empty or ol.length < 1e-6:
                sides = []
                break
            iv, _ = cut_intervals(ol, geo['wall']['polys'], geo['wall']['lines'], max_wall, 'pair', ref=cut)
            sides.append(iv)
        if len(sides) == 2:
            gaps += _iv_intersect(sides[0], sides[1])
    gaps = [g for g in _iv_subtract(merge(gaps), wall_iv) if g[1] - g[0] <= max_wall * 1.5]
    out = []
    for s0, s1 in gaps:
        mid = cut.interpolate((s0 + s1) / 2)
        kind = 'opening'
        win_geo = geo['window']['polys'] + geo['window']['lines']
        door_geo = geo['door']['polys'] + geo['door']['lines']
        if any(g.distance(mid) <= max_wall for g in win_geo):
            kind = 'window'
        elif any(g.distance(mid) <= 1.5 for g in door_geo):
            kind = 'door'
        out.append({'s0': round(s0, 3), 's1': round(s1, 3), 'kind': kind})
    return out


def beyond(cut, band, polys, lines, cut_iv):
    """Elements inside the view band but not cut: projected [s0, s1] and distance from the cut."""
    res = []
    for g in list(polys) + list(lines):
        if not g.intersects(band) or g.intersects(cut):
            continue
        gi = g.intersection(band)
        coords = []
        for p in _parts(gi):
            if hasattr(p, 'exterior'):
                coords += list(p.exterior.coords)
            else:
                coords += list(p.coords)
        if not coords:
            continue
        ss = [cut.project(Point(c)) for c in coords]
        d = min(cut.distance(Point(c)) for c in coords)
        res.append((round(min(ss), 3), round(max(ss), 3), round(d, 2)))
    res.sort(key=lambda r: (r[2], r[0]))
    return res


def riser_fit(height, target=0.15, rmax=0.19):
    n = max(1, round(height / target))
    r = height / n
    while r > rmax:
        n += 1
        r = height / n
    return n, round(r * 1000, 1)


# ------------------------------------------------------------------ main analysis
def analyse(cfg, base_dir='.'):
    d = dict(DEFAULTS, **cfg.get('defaults', {}))
    units = float(cfg.get('units_to_m', 1.0))
    dxf_path = cfg['dxf'] if os.path.isabs(cfg['dxf']) else os.path.join(base_dir, cfg['dxf'])
    doc = ezdxf.readfile(dxf_path)
    layers = cfg['layers']
    floors = cfg['floors']
    cutc = cfg['cut']
    pts = [(x * units, y * units) for x, y in cutc['points']]
    cut = LineString(pts)
    look = cutc.get('look', 'left').lower()
    depth = float(cutc.get('depth', 20))
    band = cut.buffer(depth if look == 'left' else -depth, single_sided=True)
    warnings = []

    # level table sanity
    for i, f in enumerate(floors):
        if i + 1 < len(floors):
            nxt = floors[i + 1]['ffl']
            if nxt <= f['ffl']:
                warnings.append(f"LEVELS: {floors[i+1]['name']} FFL {nxt} is not above {f['name']} FFL {f['ffl']}")
            elif 'height' in f and abs((nxt - f['ffl']) - f['height']) > 0.005:
                warnings.append(f"LEVELS: {f['name']} height {f['height']} != FFL difference {round(nxt - f['ffl'], 3)}")
    for seg_i in range(len(pts) - 1):
        a, b = pts[seg_i], pts[seg_i + 1]
        if math.hypot(b[0] - a[0], b[1] - a[1]) < 1e-6:
            warnings.append('CUT: zero-length segment in the cut line')

    out_floors, grid_out = [], {}
    for f in floors:
        geo, glines, gtexts = load_floor(doc, layers, f, units, d['flatten'])
        rec = {'name': f['name'], 'ffl': f['ffl'], 'height': f.get('height'), 'cut': {}, 'singles': {}, 'beyond': {}}
        for c in CATS:
            mode = 'pair' if c == 'wall' else 'cluster'
            iv, singles = cut_intervals(cut, geo[c]['polys'], geo[c]['lines'], d['max_wall'], mode)
            rec['cut'][c] = iv
            if singles:
                rec['singles'][c] = singles
            rec['beyond'][c] = beyond(cut, band, geo[c]['polys'], geo[c]['lines'], iv)[:40]
        # openings in walls crossed by the cut -> doors (lintel above), windows (sill + lintel), plain
        rec['openings'] = find_openings(cut, geo, rec['cut']['wall'], d['max_wall'])
        rec['cut']['door'] = merge([(o['s0'], o['s1']) for o in rec['openings'] if o['kind'] == 'door'])
        rec['cut']['window'] = merge(rec['cut']['window'] + [(o['s0'], o['s1']) for o in rec['openings'] if o['kind'] == 'window'])
        # grid crossings + labels
        for gl in glines:
            x = gl.intersection(cut)
            for p in _parts(x):
                if p.geom_type != 'Point':
                    continue
                s = round(cut.project(p), 3)
                label = ''
                ends = [Point(gl.coords[0]), Point(gl.coords[-1])]
                best = None
                for tp, txt in gtexts:
                    dd = min(tp.distance(e) for e in ends)
                    if dd < 2.0 and (best is None or dd < best):
                        best, label = dd, txt
                grid_out.setdefault(s, label or grid_out.get(s, ''))
        # per-floor checks
        walls = rec['cut']['wall']
        long_walls = [w for w in walls if w[1] - w[0] > 3.0]
        if long_walls:
            warnings.append(f"{f['name']}: cut runs ALONG a wall for {max(w[1]-w[0] for w in long_walls):.1f} m "
                            f"(station {long_walls[0][0]}) - move the cut line off the wall face (>= 0.5 m)")
        for cint in rec['cut']['column']:
            col_polys = [p for p in geo['column']['polys'] if p.intersects(cut)]
            for cp in col_polys:
                if cut.distance(cp.centroid) < 0.25 * math.sqrt(cp.area) and cp.area > 0.01:
                    warnings.append(f"{f['name']}: cut passes through the centre of a column at s~{cint[0]:.2f} - intended?")
                    break
        out_floors.append(rec)

    # cross-floor checks
    if not any(r['cut']['stair'] for r in out_floors):
        warnings.append('STAIRS: the cut crosses no stair on any floor - every set needs a section through the main stair/core (A063)')
    for lo, hi in zip(out_floors, out_floors[1:]):
        for a, b in hi['cut']['column']:
            mid = (a + b) / 2
            if lo['cut']['column'] and not any(x - 0.2 <= mid <= y + 0.2 for x, y in lo['cut']['column']):
                warnings.append(f"STRUCTURE: column on {hi['name']} at s~{mid:.2f} has no column below on {lo['name']} "
                                "(transfer girder needed or move it)")
    for r in out_floors:
        h = r.get('height')
        if h and r['cut']['stair']:
            n, mm = riser_fit(h, d['riser_target'], d['riser_max'])
            r['stair_risers'] = {'count': n, 'riser_mm': mm, 'per_flight': math.ceil(n / 2)}
            if math.ceil(n / 2) > 15:
                warnings.append(f"STAIRS {r['name']}: {math.ceil(n/2)} risers per flight > 15 - add a landing/flight")

    for k, n in CONVERT_ERRORS.items():
        warnings.append(f"READ: {n} entities could not be converted ({k})")
    length = round(cut.length, 3)
    grid = [{'s': s, 'label': l} for s, l in sorted(grid_out.items())]
    return {'section': cutc.get('name', 'A-A'), 'look': look, 'depth': depth, 'length': length,
            'floors': out_floors, 'grid': grid, 'warnings': warnings, 'defaults': d}


# ------------------------------------------------------------------ outputs
def _runs(extent, holes):
    a, b = extent
    runs, cur = [], a
    for h0, h1 in merge(holes):
        if h1 <= a or h0 >= b:
            continue
        if h0 > cur:
            runs.append((cur, h0))
        cur = max(cur, h1)
    if cur < b:
        runs.append((cur, b))
    return runs


def _extent(rec):
    walls = rec['cut']['wall'] + rec['cut']['column'] + [(o['s0'], o['s1']) for o in rec.get('openings', [])]
    if not walls:
        return None
    return min(w[0] for w in walls), max(w[1] for w in walls)


def slabs(res):
    """Slab runs per level: (name, top_z, runs). A floor's slab spans its outer walls minus its voids,
    minus lift shafts (not at the lowest level: pit below) and minus the stair openings of the stair
    rising from the floor BELOW (a stair never cuts the slab it starts on). Adds the roof slab."""
    fl = res['floors']
    out = []
    for i, r in enumerate(fl):
        ext = _extent(r)
        if not ext:
            continue
        holes = list(r['cut']['void'])
        if i > 0:
            holes += r['cut']['lift'] + fl[i - 1]['cut']['stair']
        out.append((r['name'], r['ffl'], _runs(ext, holes)))
    top = fl[-1]
    ext = _extent(top)
    if ext and top.get('height'):
        out.append(('ROOF', round(top['ffl'] + top['height'], 3), _runs(ext, top['cut']['stair'] + top['cut']['lift'])))
    return out


def preview(res, path):
    import matplotlib
    matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    from matplotlib.patches import Rectangle, Polygon as MPoly
    d = res['defaults']
    L = res['length']
    fl = res['floors']
    top = fl[-1]['ffl'] + (fl[-1].get('height') or 4)
    fig, ax = plt.subplots(figsize=(max(8, L / 4), max(4, top / 3)))
    for r in fl:
        z, h = r['ffl'], (r.get('height') or 4)
        for s0, s1, dist in sum((r['beyond'][c] for c in ('wall', 'column')), []):
            ax.add_patch(Rectangle((s0, z), s1 - s0, h - d['slab'], fill=False, lw=0.3, ec='0.7'))
        for s0, s1 in r['cut']['wall']:
            ax.add_patch(Rectangle((s0, z), s1 - s0, h - d['slab'], fc='k', ec='k', lw=0.5))
        for s0, s1 in r['cut']['column']:
            ax.add_patch(Rectangle((s0, z), s1 - s0, h - d['slab'], fc='0.35', ec='k', lw=0.5))
        for o in r.get('openings', []):
            s0, s1 = o['s0'], o['s1']
            if o['kind'] == 'window':   # wall below sill + lintel above head
                ax.add_patch(Rectangle((s0, z), s1 - s0, d['sill'], fc='k'))
                ax.add_patch(Rectangle((s0, z + d['win_head']), s1 - s0, h - d['slab'] - d['win_head'], fc='k'))
                ax.plot([s0 + (s1 - s0) / 3] * 2, [z + d['sill'], z + d['win_head']], c='b', lw=0.6)
                ax.plot([s0 + 2 * (s1 - s0) / 3] * 2, [z + d['sill'], z + d['win_head']], c='b', lw=0.6)
            else:                        # door / opening: lintel above door head
                ax.add_patch(Rectangle((s0, z + d['door_head']), s1 - s0, h - d['slab'] - d['door_head'], fc='k'))
                ax.add_patch(Rectangle((s0, z), s1 - s0, d['door_head'], fill=False, ec='r', lw=0.4))
        for s0, s1 in r['cut']['stair']:
            ax.add_patch(MPoly([(s0, z), (s1, z + h), (s1, z + h - 0.18), (s0, z - 0.18)], closed=True,
                               fc='0.5', ec='k', lw=0.4, hatch='///'))
        for s0, s1 in r['cut']['lift']:
            ax.add_patch(Rectangle((s0, z), s1 - s0, h, fill=False, ec='m', lw=0.6, hatch='x'))
        ax.axhline(z, ls='--', lw=0.3, c='0.5')
        ax.text(L + 0.5, z, f"v {r['name']} {z:+.3f}", va='center', fontsize=7)
    for name, zt, runs in slabs(res):
        for s0, s1 in runs:
            ax.add_patch(Rectangle((s0, zt - d['slab']), s1 - s0, d['slab'], fc='k', ec='k'))
        if name == 'ROOF':
            ax.axhline(zt, ls='--', lw=0.3, c='0.5')
            ax.text(L + 0.5, zt, f"v ROOF {zt:+.3f}", va='center', fontsize=7)
    for g in res['grid']:
        ax.plot([g['s'], g['s']], [-1.5, top], ls='-.', lw=0.3, c='0.6')
        ax.add_patch(plt.Circle((g['s'], -2.0), 0.5, fill=False, lw=0.5))
        ax.text(g['s'], -2.0, g['label'], ha='center', va='center', fontsize=6)
    ax.axhline(0, lw=1.2, c='k')
    ax.set_xlim(-2, L + 6)
    ax.set_ylim(-3, top + 2)
    ax.set_aspect('equal')
    ax.set_title(f"SECTION {res['section']} (schematic from plans, look {res['look']})", fontsize=9)
    fig.tight_layout()
    fig.savefig(path, dpi=150)
    plt.close(fig)
    return path


def to_dxf(res, path):
    d = res['defaults']
    doc = ezdxf.new('R2018', setup=True)
    msp = doc.modelspace()
    for name, col in (('SEC-CUT', 7), ('SEC-BEYOND', 8), ('SEC-LEVEL', 252), ('SEC-GRID', 252),
                      ('SEC-OPEN', 1), ('SEC-GLAZ', 4), ('SEC-STAIR', 7), ('SEC-TEXT', 7)):
        doc.layers.add(name, color=col)

    def rect(s0, z0, s1, z1, layer, fill=False):
        pts = [(s0, z0), (s1, z0), (s1, z1), (s0, z1)]
        msp.add_lwpolyline(pts, close=True, dxfattribs={'layer': layer})
        if fill:
            h = msp.add_hatch(dxfattribs={'layer': layer})
            h.set_solid_fill()
            h.paths.add_polyline_path(pts, is_closed=True)

    L = res['length']
    for r in res['floors']:
        z, h = r['ffl'], (r.get('height') or 4)
        for s0, s1 in r['cut']['wall'] + r['cut']['column']:
            rect(s0, z, s1, z + h - d['slab'], 'SEC-CUT', True)
        for o in r.get('openings', []):
            s0, s1 = o['s0'], o['s1']
            if o['kind'] == 'window':
                rect(s0, z, s1, z + d['sill'], 'SEC-CUT', True)
                rect(s0, z + d['win_head'], s1, z + h - d['slab'], 'SEC-CUT', True)
                rect(s0, z + d['sill'], s1, z + d['win_head'], 'SEC-GLAZ')
            else:
                rect(s0, z + d['door_head'], s1, z + h - d['slab'], 'SEC-CUT', True)
                rect(s0, z, s1, z + d['door_head'], 'SEC-OPEN')
        for s0, s1 in r['cut']['stair']:
            msp.add_line((s0, z), (s1, z + h), dxfattribs={'layer': 'SEC-STAIR'})
        for s0, s1, _ in r['beyond']['wall']:
            rect(s0, z, s1, z + h - d['slab'], 'SEC-BEYOND')
        msp.add_line((-2, z), (L + 2, z), dxfattribs={'layer': 'SEC-LEVEL', 'linetype': 'DASHED'})
        msp.add_text(f"{r['name']} {z:+.3f}", height=0.25, dxfattribs={'layer': 'SEC-TEXT'}).set_placement((L + 2.5, z))
    for name, zt, runs in slabs(res):
        for s0, s1 in runs:
            rect(s0, zt - d['slab'], s1, zt, 'SEC-CUT', True)
        if name == 'ROOF':
            msp.add_line((-2, zt), (L + 2, zt), dxfattribs={'layer': 'SEC-LEVEL', 'linetype': 'DASHED'})
            msp.add_text(f"ROOF {zt:+.3f}", height=0.25, dxfattribs={'layer': 'SEC-TEXT'}).set_placement((L + 2.5, zt))
    for g in res['grid']:
        msp.add_line((g['s'], -1.5), (g['s'], res['floors'][-1]['ffl'] + 5), dxfattribs={'layer': 'SEC-GRID', 'linetype': 'DASHDOT'})
        msp.add_circle((g['s'], -2.0), 0.5, dxfattribs={'layer': 'SEC-GRID'})
        if g['label']:
            msp.add_text(g['label'], height=0.4, dxfattribs={'layer': 'SEC-TEXT'}).set_placement(
                (g['s'], -2.0), align=ezdxf.enums.TextEntityAlignment.MIDDLE_CENTER)
    doc.saveas(path)
    return path


def report(res):
    lines = [f"SECTION {res['section']}  length {res['length']} m  look {res['look']}  depth {res['depth']} m"]
    lines.append('grid: ' + ', '.join(f"{g['label'] or '?'}@{g['s']}" for g in res['grid']))
    for r in res['floors']:
        lines.append(f"[{r['name']} FFL {r['ffl']:+.3f}]")
        for c in CATS:
            if r['cut'][c]:
                lines.append(f"  cut {c:7s}: " + ' '.join(f"{a:.2f}-{b:.2f}" for a, b in r['cut'][c]))
        for o in r.get('openings', []):
            lines.append(f"  opening : {o['kind']} {o['s0']:.2f}-{o['s1']:.2f}")
        if r.get('stair_risers'):
            sr = r['stair_risers']
            lines.append(f"  stair: {sr['count']} risers x {sr['riser_mm']} mm ({sr['per_flight']} per flight, dog-leg)")
        nb = {c: len(v) for c, v in r['beyond'].items() if v}
        if nb:
            lines.append('  beyond: ' + ', '.join(f"{c} {n}" for c, n in nb.items()))
    lines.append('WARNINGS:' if res['warnings'] else 'WARNINGS: none')
    lines += ['  - ' + w for w in res['warnings']]
    return '\n'.join(lines)


def main(argv=None):
    for stream in (sys.stdout, sys.stderr):
        try:
            stream.reconfigure(errors='replace')
        except Exception:
            pass
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('config')
    ap.add_argument('--json')
    ap.add_argument('--preview')
    ap.add_argument('--dxf')
    a = ap.parse_args(argv)
    with open(a.config, encoding='utf-8') as fh:
        cfg = json.load(fh)
    res = analyse(cfg, os.path.dirname(os.path.abspath(a.config)))
    print(report(res))
    if a.json:
        with open(a.json, 'w', encoding='utf-8') as fh:
            json.dump(res, fh, indent=1)
    if a.preview:
        preview(res, a.preview)
    if a.dxf:
        to_dxf(res, a.dxf)
    return res


if __name__ == '__main__':
    main()
