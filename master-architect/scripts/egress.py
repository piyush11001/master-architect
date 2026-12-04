"""R9 egress simulation on the drawn plans (250 mm grid).
Phase 1: travel distance (8-neighbour Dijkstra) from every walkable cell to the nearest protected-stair interior (GF: also outside).
Phase 2: occupant load (NBCS 2026 SP 7:2026 Table 2 factors / fixed seats) assigned to the nearest stair -> flow time per stair
(SFPE hydraulic model: walking 1.2 m/s level, 0.6 m/s on stairs; specific flow 1.3 p/s/m level, 1.0 p/s/m stairs, boundary 0.15 m each side).
Outputs: egress_<floor>.png heat maps, egress_results.json."""
import json, math, heapq, sys
import numpy as np
from scipy import ndimage
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
sys.path.insert(0, "<WORK_DIR>")
import geom
from geom import RES, NX, NY, STAIRS, NAMES, FFL

SP = geom.SP
FLIGHT = {'S1': 3.5, 'S2': 3.6, 'S3': 3.9, 'S4': 2.5, 'R1': 3.0, 'R2': 3.5, 'R3': 3.0, 'R4': 2.0}
HALLS = {'AUDI 1': (3, (68000, 111000, 82500, 129000), 140), 'AUDI 2': (3, (68000, 94000, 82500, 109000), 120),
         'AUDI 3': (3, (85500, 104500, 101000, 116000), 100), 'AUDI 4': (3, (85500, 117000, 97000, 130800), 90),
         'IMAX': (4, (115100, 95000, 149000, 116000), 300), }
FOOD = {4: (25000, 52000, 52000, 80000)}      # 3F food court zone (approx.)
LIMIT = 45.0                                    # m, fully sprinklered (NBC)
F = geom.load_floors()
import pickle as _pk
ROOMS = {}
for k, L, h, pts, ex in _pk.load(open(SP + (geom.SRC.replace('.dxf','_cache.pkl')), 'rb')):
    if k == 'T' and L in ('MALL-R11-ROOM', 'MALL-R11-ROOMB', 'MALL-R11-TAG', 'MALL-R11-STREET', 'MALL-R10-ROOM', 'MALL-R10-ROOMB', 'MALL-R10-TAG', 'MALL-R10-STREET', 'MALL-R9-ROOM', 'MALL-R9-ROOMB', 'MALL-R9-TAG', 'MALL-R9-STREET'):
        x, y = pts[0]; i = int((x - 1595000) // 260000)
        if 0 <= i <= 5 and geom.ROWY < y < geom.ROWY + 168200:
            ROOMS.setdefault(i, []).append((x - (1595000 + i * 260000), y - geom.ROWY, ex[0]))


def dijkstra(walk, targets):
    INF = 1e18
    dist = np.full(walk.shape, INF); lab = np.full(walk.shape, -1, dtype=np.int32)
    pq = []
    for k, cells in enumerate(targets):
        for (iy, ix) in cells:
            dist[iy, ix] = 0; lab[iy, ix] = k; heapq.heappush(pq, (0.0, iy, ix))
    nb = [(-1, 0, 1), (1, 0, 1), (0, -1, 1), (0, 1, 1), (-1, -1, 1.4142), (-1, 1, 1.4142), (1, -1, 1.4142), (1, 1, 1.4142)]
    H, Wd = walk.shape
    while pq:
        d, y, x = heapq.heappop(pq)
        if d > dist[y, x]:
            continue
        for dy, dx, w in nb:
            yy, xx = y + dy, x + dx
            if 0 <= yy < H and 0 <= xx < Wd and walk[yy, xx]:
                if dy and dx and not (walk[y, xx] and walk[yy, x]):
                    continue
                nd = d + w
                if nd < dist[yy, xx]:
                    dist[yy, xx] = nd; lab[yy, xx] = lab[y, x]; heapq.heappush(pq, (nd, yy, xx))
    dist[dist >= INF] = np.nan
    return dist * RES / 1000.0, lab


def cells_of_box(b, mask=None):
    x0, y0, x1, y1 = b
    ix0, ix1 = int(x0 / RES) + 1, int(x1 / RES) - 1; iy0, iy1 = int(y0 / RES) + 1, int(y1 / RES) - 1
    out = [(iy, ix) for iy in range(iy0, iy1 + 1) for ix in range(ix0, ix1 + 1)]
    return out


results = {'floors': {}, 'halls': {}, 'stairs': {}, 'notes': []}
stair_people = {k: 0.0 for k in STAIRS}
for f in range(0, 6):
    R = geom.rasters(F, f)
    walk = R['walk'].copy()
    names = []; targets = []
    for nm, (b, fls) in STAIRS.items():
        if f in fls:
            cells = cells_of_box(b)
            for (iy, ix) in cells:      # stair interiors are walkable targets
                if 0 <= iy < NY and 0 <= ix < NX:
                    walk[iy, ix] = True
            names.append(nm); targets.append(cells)
    if f == 1:   # GF: final exits = outside
        out = ~R['inside'] & ~R['wall']
        lab_, n = ndimage.label(out)
        border = set(np.unique(np.concatenate([lab_[0, :], lab_[-1, :], lab_[:, 0], lab_[:, -1]]))) - {0}
        outc = np.isin(lab_, list(border)) & ndimage.binary_dilation(R['inside'], iterations=3)
        # open-air spaces on GF count as outside: open-sky tree court + canyon / arch-tunnel entry hall
        import ezdxf as _ez
        from PIL import Image as _Im
        _d = _ez.readfile(SP + geom.SRC); _img = _Im.new('1', (NX, NY), 0)
        for e in _d.modelspace().query('LWPOLYLINE CIRCLE'):
            if e.dxf.layer not in ('MALL-R11-CANYON', 'MALL-R11-ENTRY', 'MALL-R11-COURT', 'MALL-R10-CANYON', 'MALL-R10-ENTRY', 'MALL-R10-COURT', 'MALL-R9-CANYON', 'MALL-R9-ENTRY', 'MALL-R9-COURT') and not (e.dxftype() == 'CIRCLE' and e.dxf.radius > 12000):
                continue
            if e.dxftype() == 'CIRCLE':
                c = e.dxf.center
                if not (1855000 < c.x < 2093000 and geom.ROWY < c.y < geom.ROWY + 168200):
                    continue
                from shapely.geometry import Point as _P
                geom._draw(_img, _P(c.x - 1855000, c.y - geom.ROWY).buffer(e.dxf.radius - 400))
            else:
                pts = [(p[0] - 1855000, p[1] - geom.ROWY) for p in e.get_points('xy')]
                if len(pts) >= 3 and all(0 < x < 238000 and 0 < y < 168200 for x, y in pts):
                    from shapely.geometry import Polygon as _Pg
                    geom._draw(_img, _Pg(pts).buffer(0))
        openair = np.array(_img, dtype=bool) & ~R['wall']
        outc |= openair
        ys, xs = np.nonzero(outc)
        walk |= outc
        names.append('OUTSIDE'); targets.append(list(zip(ys, xs)))
    dist, lab = dijkstra(walk, targets)
    occ = R['walk']
    dd = np.where(occ, dist, np.nan)
    unreach = int(np.sum(occ & np.isnan(dist)) * RES * RES / 1e6)
    reach = dd[~np.isnan(dd)]
    mx = float(np.nanmax(reach)) if reach.size else 0
    over = float(np.sum(reach > LIMIT) * RES * RES / 1e6)
    # report pockets: unreachable rooms and cells beyond the limit (with nearest room label)
    pk = []
    for nmk, m in (('UNREACHABLE', occ & np.isnan(dist)), ('>45m', occ & (np.nan_to_num(dist) > LIMIT))):
        lab_, n_ = ndimage.label(m)
        for k in range(1, n_ + 1):
            ys_, xs_ = np.nonzero(lab_ == k)
            a_ = len(ys_) * RES * RES / 1e6
            if a_ < 1:
                continue
            cx_, cy_ = xs_.mean() * RES, ys_.mean() * RES
            near = sorted(((x - cx_) ** 2 + (y - cy_) ** 2, t) for (x, y, t) in ROOMS.get(f, []))[:1]
            pk.append({'type': nmk, 'm2': round(a_), 'at': [round(cx_ / 1000, 1), round(cy_ / 1000, 1)], 'near': near[0][1] if near else ''})
    results.setdefault('pockets', {})[NAMES[f]] = pk
    # occupant load
    area = float(np.sum(occ) * RES * RES / 1e6)
    factor = 2.1 if f == 1 else (30.0 if f == 0 else 4.3)
    hall_cells = np.zeros_like(occ)
    seats = 0
    for hn, (hf, b, n) in HALLS.items():
        if hf == f or (hf + 1 == f and hn != 'PREMIUM'):
            x0, y0, x1, y1 = b
            hall_cells[int(y0 / RES):int(y1 / RES), int(x0 / RES):int(x1 / RES)] = True
            seats += n / (2 if hn != 'PREMIUM' else 1)          # two-level halls: seats split between exit levels
    general = occ & ~hall_cells
    people_map = general.astype(float) * (RES * RES / 1e6) / factor
    if f in FOOD:
        x0, y0, x1, y1 = FOOD[f]
        m = np.zeros_like(occ); m[int(y0 / RES):int(y1 / RES), int(x0 / RES):int(x1 / RES)] = True
        people_map[m & general] = (RES * RES / 1e6) / 1.8
    hall_area = max(1, np.sum(hall_cells & occ))
    people_map[hall_cells & occ] = seats / hall_area
    P = float(people_map.sum())
    per = {}
    for k, nm in enumerate(names):
        per[nm] = float(people_map[(lab == k)].sum())
        if nm in stair_people:
            stair_people[nm] += per[nm]
    # flow time per exit (door / flight)
    t_exit = {}
    for nm, p in per.items():
        if nm == 'OUTSIDE':
            cap = 1.3 * (12.0 - 0.3)          # GF external doors (>= 12 m aggregate drawn) p/s
        else:
            cap = min(1.3 * (2.0 - 0.3), 1.0 * (FLIGHT[nm] - 0.3)) if nm in FLIGHT else 1.0
        t_exit[nm] = p / cap
    t_walk = mx / 1.2
    t_floor = max(t_exit.values()) + t_walk if t_exit else 0
    need_w = P * 0.010
    have_w = sum(FLIGHT[n] for n in names if n in FLIGHT)
    results['floors'][NAMES[f]] = {'walk_area_m2': round(area), 'occupants': round(P), 'max_travel_m': round(mx, 1),
                                   'area_beyond_45m_m2': round(over), 'unreachable_m2': unreach,
                                   'exit_width_needed_m': round(need_w, 1), 'stair_width_provided_m': round(have_w, 1),
                                   'per_exit_people': {k: round(v) for k, v in per.items()},
                                   'time_to_protected_area_s': round(t_floor)}
    # halls
    for hn, (hf, b, n) in HALLS.items():
        if hf != f:
            continue
        x0, y0, x1, y1 = b
        sub = dd[int(y0 / RES):int(y1 / RES), int(x0 / RES):int(x1 / RES)]
        labs = lab[int(y0 / RES):int(y1 / RES), int(x0 / RES):int(x1 / RES)]
        used = sorted(set(names[k] for k in np.unique(labs[~np.isnan(sub)]) if k >= 0))
        results['halls'][hn] = {'floor': NAMES[f], 'max_travel_m': round(float(np.nanmax(sub)), 1) if np.any(~np.isnan(sub)) else None,
                                'stairs_reached': used}
    # heat map
    fig, ax = plt.subplots(figsize=(14, 10), dpi=100)
    img = np.where(R['wall'], -5, dd)
    cm = plt.cm.RdYlGn_r.copy(); cm.set_bad('white'); cm.set_under('black')
    ax.imshow(np.ma.masked_invalid(img), origin='lower', cmap=cm, vmin=0, vmax=LIMIT, extent=(0, geom.WX / 1000, 0, geom.WY / 1000))
    for nm, (b, fls) in STAIRS.items():
        if f in fls:
            ax.add_patch(plt.Rectangle((b[0] / 1000, b[1] / 1000), (b[2] - b[0]) / 1000, (b[3] - b[1]) / 1000, fill=False, ec='blue', lw=1.5))
            ax.text((b[0] + b[2]) / 2000, (b[1] + b[3]) / 2000, nm, color='blue', fontsize=9, ha='center', weight='bold')
    if np.any(occ & np.isnan(dist)):
        ys, xs = np.nonzero(occ & np.isnan(dist)); ax.plot(xs * RES / 1000, ys * RES / 1000, 'm.', ms=0.5)
    ax.set_xlim(10, 175); ax.set_ylim(25, 155)
    ax.set_title(f'R9 {NAMES[f]} egress: travel distance to protected stair (m), limit {LIMIT:.0f} m | max {mx:.1f} m | '
                 f'occupants {P:.0f} | {t_floor:.0f} s to protected area', fontsize=10)
    sm = plt.cm.ScalarMappable(cmap=cm, norm=plt.Normalize(0, LIMIT)); fig.colorbar(sm, ax=ax, fraction=0.03)
    fig.savefig(SP + f'egress_{NAMES[f]}.png', bbox_inches='tight'); plt.close(fig)
    print(NAMES[f], results['floors'][NAMES[f]])
# whole-building phased-simultaneous evacuation through stairs
for nm, p in stair_people.items():
    if p <= 0:
        continue
    b, fls = STAIRS[nm]
    top = max(fls); descent = sum((FFL[k + 1] - FFL[k]) if k + 1 in FFL else 0 for k in range(1, top)) / 1000.0 * 2.2  # sloped length
    flow = 1.0 * (FLIGHT[nm] - 0.3)
    results['stairs'][nm] = {'people_total': round(p), 'flight_m': FLIGHT[nm], 'flow_p_s': round(flow, 2),
                             'stair_time_s': round(p / flow + descent / 0.6)}
print(json.dumps(results['halls'], indent=0)); print(json.dumps(results['stairs'], indent=0))
json.dump(results, open(SP + 'egress_results.json', 'w'), indent=1)
