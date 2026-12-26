# -*- coding: utf-8 -*-
"""Transformation maths + figures for unit 6. Every answer in the lessons is computed with these functions."""
from fractions import Fraction as F
import itertools, math
from lib import *

# ---------------------------------------------------------------- maths (exact)
def tr(a, b): return lambda p: (p[0] + a, p[1] + b)
rx = lambda p: (p[0], -p[1])
ry = lambda p: (-p[0], p[1])
def cw(deg, c=(0, 0)):
    """clockwise rotation about c"""
    n = (deg // 90) % 4; assert deg % 90 == 0
    def f(p):
        x, y = p[0] - c[0], p[1] - c[1]
        for _ in range(n): x, y = y, -x
        return (x + c[0], y + c[1])
    return f
def ccw(deg, c=(0, 0)): return cw((360 - deg % 360) % 360, c)
def dil(k, c=(0, 0)): return lambda p: (c[0] + F(k) * (p[0] - c[0]), c[1] + F(k) * (p[1] - c[1]))
def seq(*fs):
    def g(p):
        for f in fs: p = f(p)
        return p
    return g
def d2(p, q): return (p[0] - q[0]) ** 2 + (p[1] - q[1]) ** 2
def area(P):
    return abs(sum(F(P[i][0]) * P[(i + 1) % len(P)][1] - F(P[(i + 1) % len(P)][0]) * P[i][1] for i in range(len(P)))) / 2

# ---------------------------------------------------------------- formatting
def fr(a, b): return f'<span class="fr"><span>{a}</span><span>{b}</span></span>'
def n(v):
    v = F(v); s = '−' if v < 0 else ''; v = abs(v)
    if v.denominator == 1: return s + str(v.numerator)
    if v.denominator in (2, 4, 5, 10, 20): return s + f'{float(v):g}'
    return s + fr(v.numerator, v.denominator)
def c(p): return f'({n(p[0])}, {n(p[1])})'
def pt(name, p): return f'${name}{c(p)}$'
def pts(names, P, prime=False):
    q = '′' if prime else ''
    return ' و '.join(pt(a + q, p) for a, p in zip(names, P))
def term(v, k):
    return v if k == 0 else f'{v} {"+" if k > 0 else "−"} {n(abs(k))}'
def rule(a, b): return f'$(x, y) → ({term("x", a)}, {term("y", b)})$'
def u(k):
    k = abs(k)
    return {1: 'وحدة واحدة', 2: 'وحدتين'}.get(k, f'${k}$ وحدات' if k <= 10 else f'${k}$ وحدة')
def words(a, b):
    r = []
    if a: r.append(u(a) + (' لليمين' if a > 0 else ' لليسار'))
    if b: r.append(u(b) + (' لأعلى' if b > 0 else ' لأسفل'))
    return ' و '.join(r).replace(' و و', ' وو')
def ov(s): return f'<span class="ov">{s}</span>'
def ray(s): return f'<span class="ray">{s}</span>'
def space(mm): return f'<span class="space" style="height:{mm}mm"></span>'
def tab(head, rows, d='ltr'):
    f = lambda s: T(s)
    return (f'<table class="t" dir="{d}"><tr>' + ''.join(f'<th>{f(h)}</th>' for h in head) + '</tr>' +
            ''.join('<tr>' + ''.join(f'<td>{f(x)}</td>' for x in r) + '</tr>' for r in rows) + '</table>')
def pics(*items): return '<div class="pics" dir="ltr">' + ''.join(f'<div>{T(i)}</div>' for i in items) + '</div>'

# ---------------------------------------------------------------- coordinate plane
GREEN = '#1b8a3a'
def plane(x0, x1, y0, y1, polys=(), pts_=(), mm=57, extra='', lab_step=None):
    """polys: (points, names, colour[, closed]) ; pts_: (x, y, name, colour)"""
    U = 22; L_, Tp = 14, 16
    W = (x1 - x0) * U + 2 * L_ + 8; H = (y1 - y0) * U + 2 * Tp
    X = lambda x: L_ + (float(x) - x0) * U
    Y = lambda y: Tp + (y1 - float(y)) * U
    st = lab_step or (1 if max(x1 - x0, y1 - y0) <= 13 else 2)
    fs = 12 * max(1, W / 330)
    def tx(x, y, s, size, anchor='middle', col='#000', bold=False, fam='DejaVu Sans', it=False):
        return (f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size:.1f}" text-anchor="{anchor}" dominant-baseline="central" '
                f'font-family="{fam}" fill="{col}"{" font-weight=%sbold%s" % (chr(34), chr(34)) if bold else " font-weight=%snormal%s" % (chr(34), chr(34))}'
                f'{" font-style=%sitalic%s" % (chr(34), chr(34)) if it else ""} stroke="#fff" stroke-width="3" paint-order="stroke">{s}</text>')
    s = []
    for i in range(x0, x1 + 1): s.append(line(X(i), Y(y0), X(i), Y(y1), color='#a9cdec', w=1))
    for j in range(y0, y1 + 1): s.append(line(X(x0), Y(j), X(x1), Y(j), color='#a9cdec', w=1))
    s.append(line(X(x0) - 6, Y(0), X(x1) + 7, Y(0), color='#222', w=1.7)); s.append(line(X(0), Y(y0) + 6, X(0), Y(y1) - 7, color='#222', w=1.7))
    for i in range(x0, x1 + 1):
        if i and i != -1 and i % st == 0: s.append(tx(X(i), Y(0) + 11, n(i), fs))
    for j in range(y0, y1 + 1):
        if j and j % st == 0: s.append(tx(X(0) - 5, Y(j), n(j), fs, 'end'))
    s.append(tx(X(0) - 8, Y(0) + 11, 'O', fs, it=True))
    s.append(tx(X(x1) + 12, Y(0) + (-9 if x1 % st == 0 else 0), 'x', 13, it=True, fam='FreeSerif')); s.append(tx(X(0) + 9, Y(y1) - 8, 'y', 13, it=True, fam='FreeSerif'))
    s.append(extra(X, Y) if callable(extra) else extra)
    late = []
    for pl in polys:
        P, names, col = pl[:3]
        for p in P: assert x0 <= p[0] <= x1 and y0 <= p[1] <= y1, ('outside grid', p)
        s.append(poly([(X(a), Y(b)) for a, b in P], color=col, w=2.4))
        mx = sum(X(p[0]) for p in P) / len(P); my = sum(Y(p[1]) for p in P) / len(P)
        for p, nm_ in zip(P, names):
            px, py = X(p[0]), Y(p[1]); s.append(f'<circle cx="{px:.1f}" cy="{py:.1f}" r="3.4" fill="{col}"/>')
            dx, dy = px - mx, py - my; h = math.hypot(dx, dy) or 1
            late.append(tx(px + dx / h * 15, py + dy / h * 14, nm_, 15, col=col, bold=True))
    for (a, b, nm_, col) in pts_:
        assert x0 <= a <= x1 and y0 <= b <= y1
        s.append(f'<circle cx="{X(a):.1f}" cy="{Y(b):.1f}" r="3.8" fill="{col}"/>'); late.append(tx(X(a) + 11, Y(b) - 11, nm_, 15, col=col, bold=True))
    return svg(W, H, ''.join(s + late), width_mm=mm)

def blank(x0, x1, y0, y1, need=(), mm=57):
    """empty grid for the pupil. `need`: every point (original + image) that has to fit."""
    for p in need: assert x0 <= p[0] <= x1 and y0 <= p[1] <= y1, ('grid too small', p)
    return plane(x0, x1, y0, y1, mm=mm)

# ---------------------------------------------------------------- question helpers
class Q:
    """wraps a Lesson: options are placed with a balanced a/b/c/d cycle; all distractors must differ from the answer"""
    def __init__(self, L, order): self.L, self.it = L, itertools.cycle(order)
    def _put(self, t, right, wrong, why, ref, lv, fig):
        assert right not in wrong and len(set(wrong)) == 3, (t, right, wrong)
        i = next(self.it); o = list(wrong); o.insert(i, right)
        self.L.mcq(t, o, i, why, fig=fig, ref=f'إضافي – {ref}', level=lv)
    def P(self, t, right, wrong, why, ref='GCSE', lv='متوسط', fig=None, name=''):
        """answer is a point"""
        w = []
        for p in wrong:
            if tuple(p) != tuple(right) and tuple(p) not in w: w.append(tuple(p))
        self._put(t, pt(name, right), [pt(name, p) for p in w[:3]], why, ref, lv, fig)
    def N(self, t, right, wrong, why, ref='GCSE', lv='متوسط', fig=None, f='{}'):
        """answer is a number"""
        w = []
        for v in wrong:
            if v != right and v not in w: w.append(v)
        self._put(t, f'${f.format(n(right))}$', [f'${f.format(n(v))}$' for v in w[:3]], why, ref, lv, fig)
    def T(self, t, right, wrong, why, ref='GCSE', lv='متوسط', fig=None): self._put(t, right, wrong, why, ref, lv, fig)
    def R(self, t, right, wrong, why, ref='GCSE', lv='متوسط', fig=None):
        """answer is a translation rule (a, b)"""
        assert right not in wrong
        self._put(t, rule(*right), [rule(*w) for w in wrong], why, ref, lv, fig)
