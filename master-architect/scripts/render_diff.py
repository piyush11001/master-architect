"""Render a region of the live DXF with user additions (red) and removals (blue)."""
import sys, json
import ezdxf
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle

SP = "<WORK_DIR>"
x0, y0, x1, y1 = map(float, sys.argv[1:5])
out = sys.argv[5]
prefix = sys.argv[6] if len(sys.argv) > 6 else 'MALL-R8'

doc = ezdxf.readfile(SP + 'cad/current.dxf') if not hasattr(sys, '_doc') else sys._doc
msp = doc.modelspace()
d = json.load(open(SP + 'diff_r8.json'))
added = {a['h'] for a in d['added'] if a['t'] != 'DIMENSION'}

fig, ax = plt.subplots(figsize=(22, 22 * (y1 - y0) / (x1 - x0)), dpi=110)


def inside(pts):
    return any(x0 <= p[0] <= x1 and y0 <= p[1] <= y1 for p in pts)


for e in msp:
    L = e.dxf.layer
    if not (L.startswith(prefix) or L == '0'):
        continue
    t = e.dxftype()
    col = 'red' if e.dxf.handle in added else ('0.35' if 'GRID' not in L else '0.8')
    lw = 1.2 if e.dxf.handle in added else 0.35
    try:
        if t == 'LWPOLYLINE':
            pts = [p[:2] for p in e.get_points('xy')]
            if e.closed:
                pts.append(pts[0])
            if inside(pts):
                ax.plot([p[0] for p in pts], [p[1] for p in pts], color=col, lw=lw)
        elif t == 'LINE':
            pts = [e.dxf.start[:2], e.dxf.end[:2]]
            if inside(pts):
                ax.plot([p[0] for p in pts], [p[1] for p in pts], color=col, lw=lw)
        elif t == 'HATCH':
            for p in e.paths:
                if hasattr(p, 'vertices'):
                    pts = [v[:2] for v in p.vertices]
                    if inside(pts):
                        ax.fill([q[0] for q in pts], [q[1] for q in pts], color=('red' if col == 'red' else '0.15'), lw=0)
        elif t in ('CIRCLE', 'ARC'):
            c = e.dxf.center
            if inside([c]):
                ax.add_patch(plt.Circle((c.x, c.y), e.dxf.radius, fill=False, color=col, lw=lw))
        elif t == 'TEXT':
            p = e.dxf.insert
            if inside([p]) and e.dxf.height > 250:
                ax.text(p.x, p.y, e.dxf.text, fontsize=4.5, color=('red' if col == 'red' else 'navy'))
        elif t == 'INSERT':
            p = e.dxf.insert
            if inside([p]):
                ax.plot([p.x], [p.y], 's', ms=2, color=col)
    except Exception:
        pass

for x in d['deleted']:
    at = x['at']
    if not at:
        continue
    if len(at) == 4:
        if x0 <= at[0] <= x1 and y0 <= at[1] <= y1:
            ax.add_patch(Rectangle((at[0], at[1]), max(at[2] - at[0], 200), max(at[3] - at[1], 200), fill=False, ec='blue', lw=0.9, ls='--'))
    else:
        if x0 <= at[0] <= x1 and y0 <= at[1] <= y1:
            ax.plot([at[0]], [at[1]], 'x', color='blue', ms=4)
            if x['k'] == 'T':
                ax.text(at[0], at[1] - 600, x['txt'], fontsize=4, color='blue')

ax.set_xlim(x0, x1); ax.set_ylim(y0, y1); ax.set_aspect('equal'); ax.axis('off')
plt.savefig(out, bbox_inches='tight', dpi=110)
print('saved', out)
