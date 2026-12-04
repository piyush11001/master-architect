"""sheet_builder.py — compose drawing / presentation sheets (master-architect skill, A137–A150).

Reads a JSON spec, checks that every drawing fits its sheet at its scale, places items in reading
order on the sheet grid (rows, gutters, margins), draws border + title block, copies DXF drawings at
TRUE scale (paper units = mm), adds titles "NAME  1:200", images and text blocks, and starts a new
sheet automatically when one is full. Outputs a DXF (all sheets side by side) + PNG previews.

Usage:
    python sheet_builder.py sheet_spec.json --out sheets.dxf --preview sheets.png

Spec (JSON):
{
  "project": "MALL", "size": "A1", "orientation": "landscape",
  "margins": {"left": 20, "other": 10}, "gutter": 12,
  "title_block": {"width": 180, "fields": {"project": "...", "sheet_title": "...", "sheet_no": "A-201",
                                           "scale": "AS SHOWN", "date": "2026-12-04", "drawn": "PK", "rev": "R1"}},
  "items": [
    {"type": "dxf", "title": "GROUND FLOOR PLAN", "dxf": "plans.dxf", "window": [x0, y0, x1, y1],
     "units_to_m": 1.0, "scale": 200, "layers": ["*"]},
    {"type": "image", "title": "HERO VIEW", "path": "hero.png", "width_mm": 300},
    {"type": "text", "title": "NOTES", "text": "1. ...", "width_mm": 120, "height_mm": 60, "text_h": 2.5},
    {"type": "box", "title": "KEY PLAN", "width_mm": 80, "height_mm": 60}
  ]
}
"""
import argparse
import fnmatch
import json
import os
import sys

import ezdxf
from ezdxf import disassemble
from ezdxf.enums import TextEntityAlignment

SIZES = {'A0': (1189, 841), 'A1': (841, 594), 'A2': (594, 420), 'A3': (420, 297), 'A4': (297, 210)}
STD_SCALES = [1, 2, 5, 10, 20, 25, 50, 100, 200, 250, 500, 1000, 1250, 2000, 2500, 5000]
TITLE_SPACE = 12.0   # mm reserved under each item for its title


def sheet_dims(size, orient):
    w, h = SIZES[size.upper()]
    return (w, h) if orient == 'landscape' else (h, w)


def drawable(spec):
    W, H = sheet_dims(spec.get('size', 'A1'), spec.get('orientation', 'landscape'))
    m = spec.get('margins', {})
    left = m.get('left', 20 if spec.get('size', 'A1').upper() in ('A0', 'A1') else 15)
    other = m.get('other', 10)
    tb = spec.get('title_block', {}).get('width', 180 if W >= 800 else 120)
    pad = 6.0
    return dict(W=W, H=H, x0=left + pad, y0=other + pad, x1=W - other - tb - pad, y1=H - other - pad,
                frame=(left, other, W - other, H - other), tb=(W - other - tb, other, W - other, H - other))


def _match(layer, pats):
    return any(fnmatch.fnmatch(layer.upper(), p.upper()) for p in pats)


def item_size(it, base_dir):
    """Paper size (mm) of an item without its title."""
    t = it['type']
    if t == 'dxf':
        x0, y0, x1, y1 = it['window']
        k = it.get('units_to_m', 1.0) * 1000.0 / it['scale']
        return (x1 - x0) * k, (y1 - y0) * k
    if t == 'image':
        w = it['width_mm']
        try:
            import matplotlib.image as mpimg
            img = mpimg.imread(_p(it['path'], base_dir))
            h = w * img.shape[0] / img.shape[1]
        except Exception:
            h = it.get('height_mm', w * 0.66)
        return w, h
    return it['width_mm'], it['height_mm']


def _p(path, base):
    return path if os.path.isabs(path) else os.path.join(base, path)


def fit_advice(it, dr, base_dir):
    """If a DXF item is too big: the largest standard scale that fits, and the smallest sheet at this scale."""
    if it['type'] != 'dxf':
        return None
    x0, y0, x1, y1 = it['window']
    ext_m = ((x1 - x0) * it.get('units_to_m', 1.0), (y1 - y0) * it.get('units_to_m', 1.0))
    aw, ah = dr['x1'] - dr['x0'], dr['y1'] - dr['y0'] - TITLE_SPACE
    scale_ok = next((s for s in STD_SCALES if ext_m[0] * 1000 / s <= aw and ext_m[1] * 1000 / s <= ah), None)
    sheet_ok = None
    for name in ('A3', 'A2', 'A1', 'A0'):
        for orient in ('landscape', 'portrait'):
            d2 = drawable({'size': name, 'orientation': orient})
            if ext_m[0] * 1000 / it['scale'] <= d2['x1'] - d2['x0'] and ext_m[1] * 1000 / it['scale'] <= d2['y1'] - d2['y0'] - TITLE_SPACE:
                sheet_ok = f"{name} {orient}"
                break
        if sheet_ok:
            break
    return {'largest_scale_that_fits': f"1:{scale_ok}" if scale_ok else None,
            'smallest_sheet_at_this_scale': sheet_ok or 'none - even A0 is too small: use the scale above or split the drawing (match lines)'}


def layout(spec, base_dir='.'):
    """Shelf packing in reading order. Returns sheets -> placements, plus a fit report."""
    dr = drawable(spec)
    gut = spec.get('gutter', 12)
    aw, ah = dr['x1'] - dr['x0'], dr['y1'] - dr['y0']
    report, sheets = [], [[]]
    cx, cy_top, row_h = dr['x0'], dr['y1'], 0.0
    for idx, it in enumerate(spec['items']):
        w, h = item_size(it, base_dir)
        hh = h + TITLE_SPACE
        if w > aw or hh > ah:
            report.append({'item': it.get('title', idx), 'status': 'DOES NOT FIT', 'size_mm': [round(w, 1), round(h, 1)],
                           'advice': fit_advice(it, dr, base_dir)})
            continue
        if cx + w > dr['x1'] + 1e-6:              # new row
            cx, cy_top, row_h = dr['x0'], cy_top - row_h - gut, 0.0
        if cy_top - hh < dr['y0'] - 1e-6:          # new sheet
            sheets.append([])
            cx, cy_top, row_h = dr['x0'], dr['y1'], 0.0
        sheets[-1].append({'item': it, 'x': cx, 'y': cy_top - hh, 'w': w, 'h': h})
        report.append({'item': it.get('title', idx), 'status': 'FIT OK', 'size_mm': [round(w, 1), round(h, 1)],
                       'sheet': len(sheets)})
        cx += w + gut
        row_h = max(row_h, hh)
    return dr, sheets, report


def _text(msp, txt, x, y, h, layer, align=TextEntityAlignment.LEFT):
    msp.add_text(str(txt), height=h, dxfattribs={'layer': layer, 'style': 'Standard'}).set_placement((x, y), align=align)


def build(spec, base_dir, out_dxf):
    dr, sheets, report = layout(spec, base_dir)
    doc = ezdxf.new('R2018', setup=True)
    msp = doc.modelspace()
    for name, col, lw in (('SHEET-BORDER', 7, 70), ('SHEET-TB', 7, 35), ('SHEET-DWG', 7, 18), ('SHEET-FILL', 7, 0),
                          ('SHEET-TEXT', 7, 25), ('SHEET-FRAME', 8, 13)):
        doc.layers.add(name, color=col, lineweight=lw)
    fields = spec.get('title_block', {}).get('fields', {})
    n_sheets = len(sheets)
    for si, placements in enumerate(sheets):
        ox = si * (dr['W'] + 50)
        msp.add_lwpolyline([(ox, 0), (ox + dr['W'], 0), (ox + dr['W'], dr['H']), (ox, dr['H'])], close=True,
                           dxfattribs={'layer': 'SHEET-FRAME'})
        f0, f1, f2, f3 = dr['frame']
        msp.add_lwpolyline([(ox + f0, f1), (ox + f2, f1), (ox + f2, f3), (ox + f0, f3)], close=True,
                           dxfattribs={'layer': 'SHEET-BORDER'})
        t0, t1, t2, t3 = dr['tb']
        msp.add_line((ox + t0, t1), (ox + t0, t3), dxfattribs={'layer': 'SHEET-TB'})
        rows = [('PROJECT', fields.get('project', spec.get('project', ''))),
                ('SHEET TITLE', fields.get('sheet_title', '')),
                ('SHEET NO.', f"{fields.get('sheet_no', 'A-000')}" + (f"-{si+1}/{n_sheets}" if n_sheets > 1 else '')),
                ('SCALE', fields.get('scale', 'AS SHOWN')), ('DATE', fields.get('date', '')),
                ('DRAWN / CHECKED', fields.get('drawn', '')), ('REVISION', fields.get('rev', ''))]
        y = t1 + 8
        for label, val in reversed(rows):
            msp.add_line((ox + t0, y + 14), (ox + t2, y + 14), dxfattribs={'layer': 'SHEET-TB'})
            _text(msp, label, ox + t0 + 4, y + 9, 2.0, 'SHEET-TEXT')
            _text(msp, val, ox + t0 + 4, y + 3, 3.5, 'SHEET-TEXT')
            y += 18
        nx, ny = ox + (t0 + t2) / 2, t3 - 24
        msp.add_circle((nx, ny), 8, dxfattribs={'layer': 'SHEET-TB'})
        msp.add_lwpolyline([(nx, ny + 8), (nx - 3, ny - 4), (nx, ny - 1), (nx + 3, ny - 4)], close=True,
                           dxfattribs={'layer': 'SHEET-TB'})
        _text(msp, 'N', nx, ny + 13, 5, 'SHEET-TEXT', TextEntityAlignment.MIDDLE_CENTER)
        for pl in placements:
            it, x, y0, w, h = pl['item'], ox + pl['x'], pl['y'], pl['w'], pl['h']
            dy = y0 + TITLE_SPACE
            title = it.get('title', '')
            sc = f"  1:{it['scale']}" if it['type'] == 'dxf' else ''
            _text(msp, title + sc, x, y0 + 4, 4.0, 'SHEET-TEXT')
            msp.add_line((x, y0 + 2.5), (x + min(w, 120), y0 + 2.5), dxfattribs={'layer': 'SHEET-TEXT'})
            if it['type'] == 'dxf':
                _copy_dxf(doc, msp, it, base_dir, x, dy)
            elif it['type'] == 'text':
                mt = msp.add_mtext(it.get('text', ''), dxfattribs={'layer': 'SHEET-TEXT', 'char_height': it.get('text_h', 2.5),
                                                                    'width': w})
                mt.set_location((x, dy + h), attachment_point=1)
            elif it['type'] == 'image':
                path = os.path.abspath(_p(it['path'], base_dir))
                try:
                    import matplotlib.image as mpimg
                    img = mpimg.imread(path)
                    px = (img.shape[1], img.shape[0])
                except Exception:
                    px = (1000, 1000)
                idef = doc.add_image_def(filename=path, size_in_pixel=px)
                msp.add_image(idef, insert=(x, dy), size_in_units=(w, h), dxfattribs={'layer': 'SHEET-DWG'})
                msp.add_lwpolyline([(x, dy), (x + w, dy), (x + w, dy + h), (x, dy + h)], close=True,
                                   dxfattribs={'layer': 'SHEET-FRAME'})
            else:
                msp.add_lwpolyline([(x, dy), (x + w, dy), (x + w, dy + h), (x, dy + h)], close=True,
                                   dxfattribs={'layer': 'SHEET-FRAME'})
    doc.saveas(out_dxf)
    return dr, sheets, report


def _copy_dxf(doc, msp, it, base_dir, x, y):
    src = ezdxf.readfile(_p(it['dxf'], base_dir))
    x0, y0, x1, y1 = it['window']
    k = it.get('units_to_m', 1.0) * 1000.0 / it['scale']
    pats = it.get('layers', ['*'])

    def T(px, py):
        return (x + (px - x0) * k, y + (py - y0) * k)

    def inside(px, py):
        return x0 - 1e-6 <= px <= x1 + 1e-6 and y0 - 1e-6 <= py <= y1 + 1e-6

    ents = [e for e in src.modelspace() if _match(e.dxf.get('layer', '0'), pats)]
    for e in disassemble.recursive_decompose(ents):
        t = e.dxftype()
        if t in ('TEXT', 'MTEXT', 'ATTRIB'):
            ins = e.dxf.insert
            if inside(ins[0], ins[1]):
                txt = e.plain_text() if t == 'MTEXT' else e.dxf.text
                hgt = (e.dxf.get('char_height', 0.25) if t == 'MTEXT' else e.dxf.get('height', 0.25)) * k
                _text(msp, txt, *T(ins[0], ins[1]), max(hgt, 1.5), 'SHEET-TEXT')
            continue
        if t == 'HATCH':
            for p in ezdxf.path.from_hatch(e):
                pts = [T(v[0], v[1]) for v in p.flattening(0.01)]
                if len(pts) >= 3 and all(inside(v[0], v[1]) for v in p.control_vertices()):
                    h = msp.add_hatch(dxfattribs={'layer': 'SHEET-FILL'})
                    h.set_solid_fill()
                    h.paths.add_polyline_path(pts, is_closed=True)
            continue
        for prim in disassemble.to_primitives([e]):
            if prim.path is None:
                continue
            pts = [(v[0], v[1]) for v in prim.path.flattening(0.01)]
            if len(pts) < 2:
                continue
            if all(inside(*v) for v in pts):
                msp.add_lwpolyline([T(*v) for v in pts], dxfattribs={'layer': 'SHEET-DWG'})
                continue
            # clip line work that runs past the window (grid lines, long walls) instead of dropping it
            from shapely.geometry import LineString, box
            clipped = LineString(pts).intersection(box(x0, y0, x1, y1))
            for part in getattr(clipped, 'geoms', [clipped]):
                if part.geom_type == 'LineString' and part.length > 0:
                    msp.add_lwpolyline([T(*c) for c in part.coords], dxfattribs={'layer': 'SHEET-DWG'})


def preview(dxf_path, png_path):
    import matplotlib
    matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    doc = ezdxf.readfile(dxf_path)
    fig, ax = plt.subplots(figsize=(14, 6))
    style = {'SHEET-BORDER': (1.2, 'k'), 'SHEET-TB': (0.6, 'k'), 'SHEET-DWG': (0.3, '0.2'), 'SHEET-FRAME': (0.3, '0.6')}
    for e in doc.modelspace():
        lay = e.dxf.layer
        lw, c = style.get(lay, (0.4, 'k'))
        t = e.dxftype()
        if t == 'LWPOLYLINE':
            pts = [(p[0], p[1]) for p in e.get_points()]
            if e.closed:
                pts.append(pts[0])
            xs, ys = zip(*pts)
            ax.plot(xs, ys, lw=lw, c=c)
        elif t == 'LINE':
            ax.plot([e.dxf.start[0], e.dxf.end[0]], [e.dxf.start[1], e.dxf.end[1]], lw=lw, c=c)
        elif t == 'CIRCLE':
            ax.add_patch(plt.Circle((e.dxf.center[0], e.dxf.center[1]), e.dxf.radius, fill=False, lw=lw))
        elif t == 'HATCH':
            for p in ezdxf.path.from_hatch(e):
                pts = [(v[0], v[1]) for v in p.flattening(0.5)]
                if len(pts) > 2:
                    ax.fill(*zip(*pts), c='k', lw=0)
        elif t == 'TEXT':
            ax.text(e.dxf.insert[0], e.dxf.insert[1], e.dxf.text, fontsize=max(3, e.dxf.height * 0.9))
        elif t == 'MTEXT':
            ax.text(e.dxf.insert[0], e.dxf.insert[1], e.plain_text()[:80], fontsize=4, va='top')
        elif t == 'IMAGE':
            ins = e.dxf.insert
            ax.add_patch(plt.Rectangle((ins[0], ins[1]), e.dxf.u_pixel[0] * e.dxf.image_size[0],
                                       e.dxf.v_pixel[1] * e.dxf.image_size[1], fc='0.85', ec='0.5'))
    ax.set_aspect('equal')
    ax.axis('off')
    fig.tight_layout()
    fig.savefig(png_path, dpi=200)
    plt.close(fig)
    return png_path


def main(argv=None):
    for stream in (sys.stdout, sys.stderr):
        try:
            stream.reconfigure(errors='replace')
        except Exception:
            pass
    ap = argparse.ArgumentParser(description='master-architect sheet builder')
    ap.add_argument('spec')
    ap.add_argument('--out', default='sheets.dxf')
    ap.add_argument('--preview')
    a = ap.parse_args(argv)
    with open(a.spec, encoding='utf-8') as fh:
        spec = json.load(fh)
    base = os.path.dirname(os.path.abspath(a.spec))
    dr, sheets, report = build(spec, base, a.out)
    print(f"Sheet {spec.get('size', 'A1')} {spec.get('orientation', 'landscape')}: drawable "
          f"{dr['x1'] - dr['x0']:.0f} x {dr['y1'] - dr['y0']:.0f} mm, {len(sheets)} sheet(s)")
    for r in report:
        extra = f" advice={r['advice']}" if r.get('advice') else f" sheet {r.get('sheet')}"
        print(f"  {r['status']:13s} {r['item']}  {r['size_mm'][0]} x {r['size_mm'][1]} mm{extra}")
    if a.preview:
        preview(a.out, a.preview)
        print('preview:', a.preview)
    return dr, sheets, report


if __name__ == '__main__':
    main()
