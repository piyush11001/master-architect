"""Fast region renderer for any DXF: render_region.py file.dxf out.png x0 y0 x1 y1 [width_in]"""
import sys, math
import ezdxf
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon as MP, Arc

src, out = sys.argv[1], sys.argv[2]
x0, y0, x1, y1 = map(float, sys.argv[3:7])
wi = float(sys.argv[7]) if len(sys.argv) > 7 else 30
doc = ezdxf.readfile(src)
msp = doc.modelspace()
fig, ax = plt.subplots(figsize=(wi, wi * (y1 - y0) / (x1 - x0) + 0.3), dpi=110)
COL = {'LEVEL': 'red', 'DIM': 'green', 'LEADER': 'darkorange', 'GLAZ': 'teal', 'SKY': 'teal', 'ESC': 'blue', 'LIFT': 'blue',
       'SEAT': 'purple', 'EARTH': 'saddlebrown', 'GRID': '0.6', 'CEIL': '0.5', 'BEYOND': '0.55', 'BLOCK': 'green', 'DUCT': 'red'}


def colr(layer):
    for k, v in COL.items():
        if layer.endswith(k):
            return v
    return 'black'


def inside(pts):
    return any(x0 <= p[0] <= x1 and y0 <= p[1] <= y1 for p in pts)


def draw(e, depth=0):
    t = e.dxftype(); c = colr(e.dxf.layer)
    try:
        if t == 'LWPOLYLINE':
            pts = [p[:2] for p in e.get_points('xy')]
            if e.closed:
                pts.append(pts[0])
            if inside(pts):
                ax.plot([p[0] for p in pts], [p[1] for p in pts], color=c, lw=0.35)
        elif t == 'LINE':
            pts = [(e.dxf.start.x, e.dxf.start.y), (e.dxf.end.x, e.dxf.end.y)]
            if inside(pts):
                ax.plot([p[0] for p in pts], [p[1] for p in pts], color=c, lw=0.35)
        elif t == 'POLYLINE':
            pts = [(v.dxf.location.x, v.dxf.location.y) for v in e.vertices]
            if pts and inside(pts):
                ax.plot([p[0] for p in pts], [p[1] for p in pts], color=c, lw=0.3)
        elif t == 'HATCH':
            solid = e.dxf.solid_fill
            for p in e.paths:
                if hasattr(p, 'vertices'):
                    pts = [(v[0], v[1]) for v in p.vertices]
                    if inside(pts):
                        ax.add_patch(MP(pts, closed=True, fc=('0.15' if solid else 'none'), ec=(c if not solid else 'none'), lw=0.2,
                                        hatch=(None if solid else '...')))
        elif t in ('ARC', 'SPLINE', 'ELLIPSE') or (t == 'CIRCLE' and e.dxf.extrusion.z < 0):
            from ezdxf import path as _p
            pts = [(v.x, v.y) for v in _p.make_path(e).flattening(10)]
            if inside(pts):
                ax.plot([q[0] for q in pts], [q[1] for q in pts], color=c, lw=0.35)
        elif t in ('CIRCLE', 'ARC'):
            ctr = e.dxf.center
            if inside([(ctr.x, ctr.y)]):
                if t == 'CIRCLE':
                    ax.add_patch(plt.Circle((ctr.x, ctr.y), e.dxf.radius, fill=False, color=c, lw=0.35))
                else:
                    ax.add_patch(Arc((ctr.x, ctr.y), 2 * e.dxf.radius, 2 * e.dxf.radius, theta1=e.dxf.start_angle, theta2=e.dxf.end_angle, color=c, lw=0.35))
        elif t == 'TEXT':
            p = e.dxf.align_point if e.dxf.hasattr('align_point') and e.dxf.halign else e.dxf.insert
            if inside([(p.x, p.y)]):
                fs = max(2.5, e.dxf.height / (x1 - x0) * wi * 72 * 0.95)
                ha = {0: 'left', 1: 'center', 2: 'right', 4: 'center'}.get(e.dxf.halign, 'left')
                va = {0: 'baseline', 1: 'bottom', 2: 'center', 3: 'top'}.get(e.dxf.valign, 'baseline')
                ax.text(p.x, p.y, e.dxf.text, fontsize=fs, color=c, rotation=e.dxf.rotation, ha=ha, va=va)
        elif t in ('INSERT', 'DIMENSION') and depth < 3:
            p = e.dxf.insert if t == 'INSERT' else e.dxf.defpoint
            for v in e.virtual_entities():
                draw(v, depth + 1)
    except Exception:
        pass


for e in msp:
    draw(e)
ax.set_xlim(x0, x1); ax.set_ylim(y0, y1); ax.set_aspect('equal'); ax.axis('off')
plt.savefig(out, dpi=110, bbox_inches='tight', facecolor='white')
print('saved', out)
