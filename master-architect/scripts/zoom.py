"""Zoom renderer: same local window on several floors of one revision row.
usage: zoom.py out.png lx0 ly0 lx1 ly1 floors(e.g. 1,2,3) [rowY0=3412000] [prefix=MALL-R8]
local coords = (x - (1595000 + i*260000), y - rowY0)."""
import sys, json, pickle, os
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

SP = "<WORK_DIR>"
CACHE = SP + os.environ.get('ZCACHE','ents_cache.pkl')


def load():
    if os.path.exists(CACHE):
        return pickle.load(open(CACHE, 'rb'))
    import ezdxf
    doc = ezdxf.readfile(SP + os.environ.get('ZSRC','cad/current.dxf'))
    out = []
    for e in doc.modelspace():
        L = e.dxf.layer; t = e.dxftype(); h = e.dxf.handle
        try:
            if t == 'LWPOLYLINE':
                pts = [tuple(p[:2]) for p in e.get_points('xy')]
                out.append(('PL', L, h, pts, bool(e.closed)))
            elif t == 'LINE':
                out.append(('PL', L, h, [(e.dxf.start.x,e.dxf.start.y),(e.dxf.end.x,e.dxf.end.y)], False))
            elif t == 'HATCH':
                paths = [[tuple(v[:2]) for v in p.vertices] for p in e.paths if hasattr(p, 'vertices')]
                if paths:
                    out.append(('HH', L, h, [q for pth in paths for q in pth], paths))
            elif t == 'CIRCLE':
                out.append(('C', L, h, [(e.dxf.center.x,e.dxf.center.y)], e.dxf.radius))
            elif t == 'ARC':
                out.append(('A', L, h, [(e.dxf.center.x,e.dxf.center.y)], (e.dxf.radius, e.dxf.start_angle, e.dxf.end_angle)))
            elif t == 'TEXT':
                out.append(('T', L, h, [(e.dxf.insert.x,e.dxf.insert.y)], (e.dxf.text, e.dxf.height)))
            elif t == 'INSERT':
                out.append(('I', L, h, [(e.dxf.insert.x,e.dxf.insert.y)], e.dxf.name))
        except Exception:
            pass
    pickle.dump(out, open(CACHE, 'wb'))
    return out


def main():
    out = sys.argv[1]
    lx0, ly0, lx1, ly1 = map(float, sys.argv[2:6])
    floors = [int(f) for f in sys.argv[6].split(',')]
    rowY = float(sys.argv[7]) if len(sys.argv) > 7 else 3412000.0
    prefix = sys.argv[8] if len(sys.argv) > 8 else 'MALL-R8'
    ents = load()
    added = set()
    if os.path.exists(SP + 'diff_r8.json') and prefix == 'MALL-R8':
        added = {a['h'] for a in json.load(open(SP + 'diff_r8.json'))['added'] if a['t'] != 'DIMENSION'}
    n = len(floors)
    w = float(os.environ.get("ZW","9"))
    fig, axs = plt.subplots(1, n, figsize=(w * n, w * (ly1 - ly0) / (lx1 - lx0) + 0.5), dpi=120)
    if n == 1:
        axs = [axs]
    names = ['B1', 'GF', '1F', '2F', '3F', '4F']
    for ax, i in zip(axs, floors):
        ox = 1595000 + i * 260000; oy = rowY
        X0, Y0, X1, Y1 = ox + lx0, oy + ly0, ox + lx1, oy + ly1
        for k, L, h, pts, extra in ents:
            if not (L.startswith(prefix) or (L == '0' and prefix == 'MALL-R8')):
                continue
            if not any(X0 <= p[0] <= X1 and Y0 <= p[1] <= Y1 for p in pts):
                continue
            red = h in added
            col = 'red' if red else ('0.75' if 'GRID' in L else '0.2')
            xs = [p[0] - ox for p in pts]; ys = [p[1] - oy for p in pts]
            if k == 'PL':
                if extra:
                    xs.append(xs[0]); ys.append(ys[0])
                ax.plot(xs, ys, color=col, lw=0.8 if red else 0.5)
            elif k == 'HH':
                from shapely.geometry import Polygon as _Pg
                from shapely.geometry.polygon import orient as _or
                from matplotlib.path import Path as _Pa
                from matplotlib.patches import PathPatch as _PP
                g = None
                for pth in extra:
                    try:
                        pg = _Pg([(a - ox, b - oy) for a, b in pth]).buffer(0)
                    except Exception:
                        continue
                    g = pg if g is None else g.symmetric_difference(pg)
                if g is not None and not g.is_empty:
                    for pp in ([g] if g.geom_type == 'Polygon' else list(getattr(g, 'geoms', []))):
                        if pp.geom_type != 'Polygon':
                            continue
                        pp = _or(pp)
                        verts = list(pp.exterior.coords); codes = [_Pa.MOVETO] + [_Pa.LINETO] * (len(verts) - 2) + [_Pa.CLOSEPOLY]
                        for r in pp.interiors:
                            rv = list(r.coords); verts += rv; codes += [_Pa.MOVETO] + [_Pa.LINETO] * (len(rv) - 2) + [_Pa.CLOSEPOLY]
                        ax.add_patch(_PP(_Pa(verts, codes), fc=('salmon' if red else '0.35'), lw=0))
            elif k == 'C':
                ax.add_patch(plt.Circle((xs[0], ys[0]), extra, fill=False, color=col, lw=0.5))
            elif k == 'A':
                import matplotlib.patches as mp
                ax.add_patch(mp.Arc((xs[0], ys[0]), 2 * extra[0], 2 * extra[0], theta1=extra[1], theta2=extra[2], color=col, lw=0.5))
            elif k == 'T':
                ax.text(xs[0], ys[0], extra[0], fontsize=6, color=('red' if red else 'navy'))
            elif k == 'I':
                ax.plot(xs, ys, 's', ms=3, color=col); ax.text(xs[0], ys[0], extra, fontsize=4, color='green')
        ax.set_xlim(lx0, lx1); ax.set_ylim(ly0, ly1); ax.set_aspect('equal')
        ax.set_title(names[i]); ax.tick_params(labelsize=6); ax.grid(True, lw=0.2)
    plt.tight_layout(); plt.savefig(out, dpi=120)
    print('saved', out)


if __name__ == '__main__':
    main()
