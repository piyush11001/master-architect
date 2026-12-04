"""Diff MALL-R8 entities in the live drawing (DXF copy) against the R8 LISP outputs.
Writes diff_r8.json with added / deleted entity summaries."""
import re, json, sys, collections
import ezdxf
from ezdxf import bbox

SP = "<WORK_DIR>"
LSPS = ["<PROJECT_DIR>/MALL_R8_seven_stairs_set.lsp", "<PROJECT_DIR>/MALL_R8_multiplex_sheets.lsp"]
Q = 20.0  # mm tolerance


def tokenize(s):
    i, n = 0, len(s)
    while i < n:
        c = s[i]
        if c in " \t\r\n":
            i += 1
        elif c == ';':
            while i < n and s[i] != '\n':
                i += 1
        elif c in "()'":
            yield c; i += 1
        elif c == '"':
            j = i + 1; buf = []
            while s[j] != '"':
                if s[j] == '\\':
                    buf.append(s[j + 1]); j += 2
                else:
                    buf.append(s[j]); j += 1
            yield ('S', ''.join(buf)); i = j + 1
        else:
            j = i
            while j < n and s[j] not in " \t\r\n()'\";":
                j += 1
            yield ('A', s[i:j]); i = j


def read_forms(s):
    stack = [[]]
    for t in tokenize(s):
        if t == '(':
            stack.append([])
        elif t == ')':
            f = stack.pop(); stack[-1].append(f)
        elif t == "'":
            continue
        else:
            stack[-1].append(t)
    return stack[0]


def val(t):
    if isinstance(t, tuple):
        if t[0] == 'S':
            return t[1]
        try:
            return float(t[1])
        except ValueError:
            return t[1]
    return [val(x) for x in t]


def r(v):
    return int(round(v / Q))


def key_poly(layer, pts):
    pts = [(r(p[0]), r(p[1])) for p in pts]
    return ('PL', layer, tuple(sorted(set(pts))))


def lisp_keys():
    keys = collections.Counter(); info = {}
    for f in LSPS:
        forms = read_forms(open(f, encoding='utf-8', errors='ignore').read())
        for fm in forms:
            if not isinstance(fm, list) or not fm or not isinstance(fm[0], tuple):
                continue
            name = fm[0][1]
            args = [val(a) for a in fm[1:]]
            k = None
            if name == 'P':
                k = key_poly(args[0], args[2])
            elif name == 'H':
                loops = args[1]
                k = ('H', args[0], tuple(sorted(key_poly('', lp)[2] for lp in loops)))
            elif name == 'C':
                k = ('C', args[0], r(args[1]), r(args[2]), r(args[3]))
            elif name == 'AR':
                k = ('A', args[0], r(args[1]), r(args[2]), r(args[3]))
            elif name == 'TX':
                k = ('T', args[0], r(args[1]), r(args[2]), args[4])
            elif name == 'IN':
                k = ('I', args[0], args[1], r(args[2]), r(args[3]))
            if k:
                keys[k] += 1; info[k] = (name, args[0])
    return keys, info


def dxf_key(e):
    t = e.dxftype(); L = e.dxf.layer
    if t == 'LWPOLYLINE':
        return key_poly(L, [p[:2] for p in e.get_points('xy')])
    if t == 'HATCH':
        loops = []
        for p in e.paths:
            if hasattr(p, 'vertices'):
                loops.append(key_poly('', [v[:2] for v in p.vertices])[2])
            else:
                return ('H?', L, e.dxf.handle)
        return ('H', L, tuple(sorted(loops)))
    if t == 'CIRCLE':
        c = e.dxf.center; return ('C', L, r(c.x), r(c.y), r(e.dxf.radius))
    if t == 'ARC':
        c = e.dxf.center; return ('A', L, r(c.x), r(c.y), r(e.dxf.radius))
    if t == 'TEXT':
        p = e.dxf.align_point if e.dxf.hasattr('align_point') else e.dxf.insert
        return ('T', L, r(p.x), r(p.y), e.dxf.text)
    if t == 'INSERT':
        p = e.dxf.insert; return ('I', L, e.dxf.name, r(p.x), r(p.y))
    return (t, L, e.dxf.handle)


def main():
    lk, info = lisp_keys()
    doc = ezdxf.readfile(SP + 'cad/current.dxf')
    msp = doc.modelspace()
    ents = [e for e in msp if e.dxf.layer.startswith('MALL-R8') or e.dxf.layer == '0']
    dk = collections.Counter(); byk = collections.defaultdict(list)
    for e in ents:
        k = dxf_key(e); dk[k] += 1; byk[k].append(e)
    added = []
    for k, n in dk.items():
        extra = n - lk.get(k, 0)
        if extra > 0:
            for e in byk[k][:extra]:
                try:
                    b = bbox.extents([e], fast=True)
                    bb = [round(b.extmin.x), round(b.extmin.y), round(b.extmax.x), round(b.extmax.y)]
                except Exception:
                    bb = None
                added.append({'h': e.dxf.handle, 't': e.dxftype(), 'l': e.dxf.layer, 'bb': bb,
                              'txt': e.dxf.text if e.dxftype() == 'TEXT' else (e.dxf.name if e.dxftype() == 'INSERT' else '')})
    deleted = []
    for k, n in lk.items():
        miss = n - dk.get(k, 0)
        if miss > 0:
            pts = None
            if k[0] == 'PL':
                xs = [p[0] * Q for p in k[2]]; ys = [p[1] * Q for p in k[2]]
                pts = [min(xs), min(ys), max(xs), max(ys)]
            elif k[0] in ('C', 'A', 'T'):
                pts = [k[2] * Q, k[3] * Q]
            elif k[0] == 'I':
                pts = [k[3] * Q, k[4] * Q]
            elif k[0] == 'H':
                xs = [p[0] * Q for lp in k[2] for p in lp]; ys = [p[1] * Q for lp in k[2] for p in lp]
                pts = [min(xs), min(ys), max(xs), max(ys)] if xs else None
            deleted.append({'k': k[0], 'l': k[1], 'n': miss, 'at': pts, 'txt': k[4] if k[0] == 'T' else (k[2] if k[0] == 'I' else '')})
    json.dump({'added': added, 'deleted': deleted}, open(SP + 'diff_r8.json', 'w'), default=str)
    print('lisp keys', sum(lk.values()), 'dxf R8+0 ents', len(ents))
    print('added', len(added), collections.Counter((a['t'], a['l']) for a in added).most_common(25))
    print('deleted', len(deleted), collections.Counter((d['k'], d['l']) for d in deleted).most_common(25))


if __name__ == '__main__':
    main()
