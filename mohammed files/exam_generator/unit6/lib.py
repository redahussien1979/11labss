# -*- coding: utf-8 -*-
"""Shared helpers for the unit-6 practice exams (ministry-style layout)."""
import re, math, os, html
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
BOOK = os.environ.get('BOOK_PNG', '')   # folder with the book pages rendered at 250 dpi (p-01.png ...)
SCALE = 2          # book pages are rendered at 250 dpi (2125 px wide); crop boxes use half-size coords

# ------------------------------------------------------------------ text helpers
def m(s):
    s = re.sub(r'\^(\d+)', r'<sup>\1</sup>', s)
    return f'<bdi class="m" dir="ltr">{s}</bdi>'

def T(s):
    s = re.sub(r'<b>([a-z]\.)</b>', r'<bdi dir="rtl"><b>\1</b></bdi>', s)      # part labels keep their place in RTL text
    s = re.sub(r'\$([^$]+)\$ (cm²|cm|km|mm|m)(?![\w²])', r'$\1 \2$', s)     # keep '2 km' in reading order
    s = re.sub(r'\$(.+?)\$', lambda g: m(g.group(1)), s)
    s = s.replace('{{}}', '<span class="bl"></span>')
    s = s.replace('{{L}}', '<span class="bl long"></span>')
    return s

def strip(s):
    return re.sub(r'\$|\{\{L?\}\}|<[^>]+>', '', s)

# ------------------------------------------------------------------ crops of book figures
def crop(name, page, box, clean=True, thr=195):
    p = f'{HERE}/img/{name}.png'
    if not BOOK: return None          # reuse the saved crop
    im = Image.open(f'{BOOK}/p-{page:02d}.png').convert('RGB')
    b = tuple(int(round(v * SCALE)) for v in box)
    im = im.crop(b)
    if clean:
        px = im.load()
        for y in range(im.height):
            for x in range(im.width):
                r, g, bl = px[x, y]
                if max(r, g, bl) - min(r, g, bl) < 40 and min(r, g, bl) > thr:
                    px[x, y] = (255, 255, 255)
    im.save(p)
    return im.size

def make_crops(specs):
    for s in specs:
        name, page, x1, y1, x2, y2 = s[:6]
        clean = s[6] if len(s) > 6 else True
        crop(name, page, (x1, y1, x2, y2), clean)

def img(name, w=45):
    """book figure; width in mm"""
    return f'<img src="img/{name}.png" style="width:{w}mm">'

# ------------------------------------------------------------------ SVG helpers
BLUE = '#1565c0'
DEFS = ('<defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" '
        'orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 L3,5 z" fill="#1565c0"/></marker></defs>')

def svg(w, h, body, width_mm=None):
    ws = f' style="direction:ltr;width:{width_mm}mm;height:auto"' if width_mm else ' style="direction:ltr"'
    return f'<svg viewBox="0 0 {w} {h}" width="{w}" height="{h}"{ws}>{DEFS}{body}</svg>'

def line(x1, y1, x2, y2, color=BLUE, w=2, arrows=False, dash=False):
    mk = ' marker-end="url(#ah)" marker-start="url(#ah)"' if arrows else ''
    d = ' stroke-dasharray="5,4"' if dash else ''
    return (f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{color}" '
            f'stroke-width="{w}"{mk}{d}/>')

def text(x, y, s, size=15, italic=False, anchor='middle', color='#000', family='DejaVu Sans', bold=False):
    st = ' font-style="italic"' if italic else ''
    bd = ' font-weight="bold"' if bold else ''
    return (f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" text-anchor="{anchor}" '
            f'dominant-baseline="central" font-family="{family}" fill="{color}"{st}{bd}>{s}</text>')

def nm(x, y, s, size=17):
    return text(x, y, s, size=size, italic=True, family='FreeSerif')

def polar(cx, cy, deg, r):
    a = math.radians(deg)
    return cx + r * math.cos(a), cy - r * math.sin(a)

def lab(cx, cy, deg, r, s, size=15):
    x, y = polar(cx, cy, deg, r)
    return text(x, y, s, size=size)

def poly(pts, color=BLUE, w=2, fill='none'):
    d = ' '.join(f'{x:.1f},{y:.1f}' for x, y in pts)
    return f'<polygon points="{d}" fill="{fill}" stroke="{color}" stroke-width="{w}" stroke-linejoin="round"/>'

def rt_mark(px, py, d1, d2, k=10, color='#d81b60'):
    """right-angle mark at (px,py) between unit direction vectors d1 and d2 (screen coords)"""
    a = (px + d1[0] * k, py + d1[1] * k)
    b = (px + d2[0] * k, py + d2[1] * k)
    c = (a[0] + d2[0] * k, a[1] + d2[1] * k)
    return (f'<path d="M{a[0]:.1f},{a[1]:.1f} L{c[0]:.1f},{c[1]:.1f} L{b[0]:.1f},{b[1]:.1f}" '
            f'fill="none" stroke="{color}" stroke-width="1.6"/>')

def par_tick(x, y, direction=1):
    s = 6 * direction
    return f'<path d="M{x-s},{y-6} L{x+s*0.9},{y} L{x-s},{y+6} z" fill="#e91e63"/>'

def arc(cx, cy, a1, a2, r, color='#555'):
    x1, y1 = polar(cx, cy, a1, r); x2, y2 = polar(cx, cy, a2, r)
    large = 1 if (a2 - a1) % 360 > 180 else 0
    return (f'<path d="M{x1:.1f},{y1:.1f} A{r},{r} 0 {large} 0 {x2:.1f},{y2:.1f}" fill="none" '
            f'stroke="{color}" stroke-width="1.4"/>')

# --- two parallel lines + transversal.  labels: dict position(1..8)->text ; positions follow the book:
#     top: 1 UL, 2 UR, 4 LL, 3 LR ; bottom: 5 UL, 6 UR, 8 LL, 7 LR
def fig_trans(acute=55, labels=None, names=('j', 'k', 't'), W=330, H=215, perp=None, gap=None):
    labels = labels if labels is not None else {i: str(i) for i in range(1, 9)}
    up = 180 - acute
    if gap is None:
        gap = 130 if any(len(str(v)) > 3 for v in labels.values()) else 80
    gap = min(gap, 190 * abs(math.tan(math.radians(up)))) if abs(math.cos(math.radians(up))) > 1e-9 else gap
    gap = max(gap, 80) if gap >= 80 else gap
    yj = 60 if gap > 80 else 70
    yk = yj + gap
    H = max(H, int(yk + 65))
    ux, uy = math.cos(math.radians(up)), -math.sin(math.radians(up))
    shift = -ux * (yk - yj) / (-uy)          # B.x - A.x
    ax = 165 - shift / 2
    A = (ax, yj)
    dt = (yk - yj) / (-uy)
    B = (A[0] - ux * dt, yk)
    s = [line(20, yj, 300, yj, arrows=True), line(20, yk, 300, yk, arrows=True),
         line(A[0] + ux * 60, A[1] + uy * 60, B[0] - ux * 55, B[1] - uy * 55, arrows=True),
         par_tick(255, yj), par_tick(255, yk),
         nm(316, yj, names[0]), nm(316, yk, names[1]),
         nm(A[0] + ux * 60 - 12, A[1] + uy * 60 + 2, names[2])]
    sm, bg = (up + 180) / 2, up / 2
    pos = {1: (A, sm, 24), 2: (A, bg, 20), 4: (A, bg + 180, 20), 3: (A, sm + 180, 24),
           5: (B, sm, 24), 6: (B, bg, 20), 8: (B, bg + 180, 20), 7: (B, sm + 180, 24)}
    for k, (c, d, r) in pos.items():
        if k in labels and labels[k] != '':
            s.append(lab(c[0], c[1], d, r + (38 if len(str(labels[k])) > 3 else 0), labels[k], size=12 if len(str(labels[k])) > 3 else 14))
    return svg(W, H, ''.join(s))

# --- generic triangle from angles (A,B,C in degrees) with side AB on the bottom
def fig_triangle(A, B, C, names=('A', 'B', 'C'), angle_labels=None, side_labels=None, W=300, H=200,
                 extend=None, marks=None, base=200, ext_label=None, ext_angle=None):
    """Triangle with vertices: A bottom-left, B bottom-right, C apex. angles in degrees (A+B+C=180).
    angle_labels: tuple of 3 strings (or None) placed inside at A,B,C.
    side_labels: dict 'AB','BC','CA' -> text.  extend: 'B' draws the exterior ray beyond B (for exterior angle)."""
    assert abs(A + B + C - 180) < 1e-6
    ab = base
    # law of sines
    ca = ab * math.sin(math.radians(B)) / math.sin(math.radians(C))
    cx = ca * math.cos(math.radians(A)); cy = ca * math.sin(math.radians(A))
    pad = 40
    pts = {'A': (0, 0), 'B': (ab, 0), 'C': (cx, cy)}
    minx = min(p[0] for p in pts.values()); maxx = max(p[0] for p in pts.values())
    maxy = max(p[1] for p in pts.values())
    sc = min((W - 2 * pad - (50 if extend else 0)) / (maxx - minx), (H - 2 * pad) / maxy, 1.4)
    P = {k: (pad + (x - minx) * sc, H - pad + 0 - y * sc) for k, (x, y) in pts.items()}
    s = [poly([P['A'], P['B'], P['C']])]
    if extend:
        e = P[extend]
        d = {'B': (1, 0), 'A': (-1, 0)}[extend]
        s.append(line(e[0], e[1], e[0] + d[0] * 55, e[1], w=2, arrows=False))
        if ext_label: s.append(text(e[0] + d[0] * 68, e[1], ext_label, size=16, bold=True))
        if ext_angle: s.append(text(e[0] + d[0] * 30, e[1] - 14, ext_angle, size=13))
    off = {'A': (-14, 14), 'B': (14, 14), 'C': (0, -14)}
    for k in 'ABC':
        s.append(text(P[k][0] + off[k][0], P[k][1] + off[k][1], names['ABC'.index(k)], size=16, bold=True))
    if angle_labels:
        for k, L in zip('ABC', angle_labels):
            if L:
                x, y = P[k]
                others = [P[o] for o in 'ABC' if o != k]
                mx = (others[0][0] + others[1][0]) / 2 - x; my = (others[0][1] + others[1][1]) / 2 - y
                n = math.hypot(mx, my); mx /= n; my /= n
                dist = 30 if len(L) < 5 else 40
                s.append(text(x + mx * dist, y + my * dist, L, size=13))
    if side_labels:
        for k, L in side_labels.items():
            a, b = P[k[0]], P[k[1]]
            mx, my = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2
            dx, dy = b[0] - a[0], b[1] - a[1]
            n = math.hypot(dx, dy); nx, ny = dy / n, -dx / n
            cxm = sum(P[o][0] for o in 'ABC') / 3; cym = sum(P[o][1] for o in 'ABC') / 3
            if (mx + nx - cxm) ** 2 + (my + ny - cym) ** 2 < (mx - cxm) ** 2 + (my - cym) ** 2:
                nx, ny = -nx, -ny
            s.append(text(mx + nx * 14, my + ny * 14, L, size=14))
    return svg(W, H, ''.join(s))

# --- right triangle: legs a (horizontal), b (vertical); right angle at bottom-left
def fig_right(a, b, la=None, lb=None, lc=None, W=260, H=190, names=None, flip=False):
    pad = 34
    sc = min((W - 2 * pad) / a, (H - 2 * pad) / b)
    x0, y0 = pad, H - pad
    P0, Pa, Pb = (x0, y0), (x0 + a * sc, y0), (x0, y0 - b * sc)
    s = [poly([P0, Pa, Pb]), rt_mark(x0, y0, (1, 0), (0, -1))]
    if la: s.append(text((P0[0] + Pa[0]) / 2, y0 + 15, la))
    if lb: s.append(text(x0 - 16 - 3 * len(lb), (P0[1] + Pb[1]) / 2, lb))
    if lc:
        mx, my = (Pa[0] + Pb[0]) / 2, (Pa[1] + Pb[1]) / 2
        dx, dy = Pa[0] - Pb[0], Pa[1] - Pb[1]; n = math.hypot(dx, dy)
        s.append(text(mx + dy / n * 16 + 4 * len(lc) * 0.5, my + dx / n * 16, lc))
    if names:
        s.append(text(P0[0] - 10, P0[1] + 12, names[0], bold=True))
        s.append(text(Pa[0] + 10, Pa[1] + 12, names[1], bold=True))
        s.append(text(Pb[0] - 4, Pb[1] - 12, names[2], bold=True))
    return svg(W, H, ''.join(s))

# --- coordinate grid.  points: list of (x, y, label or None) ; segs: list of ((x1,y1),(x2,y2))
def fig_grid(x0, x1, y0, y1, points=(), segs=(), unit=22, nums=True, dashed=(), name_pts=True, W=None, H=None):
    padl, padt = 26, 18
    gw = (x1 - x0) * unit; gh = (y1 - y0) * unit
    W = gw + padl + 20; H = gh + padt + 22
    X = lambda x: padl + (x - x0) * unit
    Y = lambda y: padt + (y1 - y) * unit
    s = []
    for i in range(x0, x1 + 1):
        s.append(line(X(i), Y(y0), X(i), Y(y1), color='#9ec9ee', w=1))
    for j in range(y0, y1 + 1):
        s.append(line(X(x0), Y(j), X(x1), Y(j), color='#9ec9ee', w=1))
    ax = line(X(x0) - 6, Y(0), X(x1) + 8, Y(0), color='#000', w=1.6, arrows=False) if y0 <= 0 <= y1 else ''
    ay = line(X(0), Y(y0) + 6, X(0), Y(y1) - 8, color='#000', w=1.6) if x0 <= 0 <= x1 else ''
    s += [ax, ay]
    if nums:
        for i in range(x0, x1 + 1):
            if i != 0 and y0 <= 0 <= y1:
                s.append(text(X(i), Y(0) + 10, str(i), size=9))
        for j in range(y0, y1 + 1):
            if j != 0 and x0 <= 0 <= x1:
                s.append(text(X(0) - 9, Y(j), str(j), size=9))
    if y0 <= 0 <= y1 and x0 <= 0 <= x1:
        s.append(text(X(0) - 8, Y(0) + 9, 'O', size=10, italic=True))
        s.append(text(X(x1) + 12, Y(0), 'x', size=12, italic=True, family='FreeSerif'))
        s.append(text(X(0) + 9, Y(y1) - 6, 'y', size=12, italic=True, family='FreeSerif'))
    for (p, q) in segs:
        s.append(line(X(p[0]), Y(p[1]), X(q[0]), Y(q[1]), color=BLUE, w=2.2))
    for (p, q) in dashed:
        s.append(line(X(p[0]), Y(p[1]), X(q[0]), Y(q[1]), color='#c62828', w=1.6, dash=True))
    for (x, y, L) in points:
        s.append(f'<circle cx="{X(x):.1f}" cy="{Y(y):.1f}" r="3.6" fill="#c62828"/>')
        if L:
            s.append(text(X(x) + 4, Y(y) - 12, L, size=12, bold=True, anchor='start'))
    return svg(W, H, ''.join(s))

# ------------------------------------------------------------------ item builders
def tagspan(ref, kind):
    cls = {'book': 'tbook', 'hot': 'thot', 'new': 'tnew'}[kind]
    ref = re.sub(r'\((\w)\)', r'<bdi dir="ltr">(\1)</bdi>', ref)
    return f'<span class="tag {cls}">[{ref}]</span>'

class Lesson:
    def __init__(self, num, title, pages, intro=''):
        self.num, self.title, self.pages, self.intro = num, title, pages, intro
        self.q1 = []          # MCQ html blocks
        self.q2 = []          # written html blocks
        self.n_mcq = 0
        self.marks2 = 0
        self.stats = dict(book=0, hot=0, new_mcq=0, new_ess=0)
        self._mcq_checked = []

    # -- multiple choice (always an added question: has answer)
    def mcq(self, text_, opts, ans, why, fig=None, ref='إضافي', level='متوسط'):
        assert len(opts) == 4 and 0 <= ans < 4, text_
        assert len(set(strip(o) for o in opts)) == 4, ('duplicate options', text_, opts)
        let = 'abcd'
        longest = max(len(strip(o)) for o in opts)
        cols = 'c4' if longest <= 14 else ('c2' if longest <= 30 else 'c1')
        if not any(re.search('[\u0600-\u06ff]', strip(x)) for x in opts): cols += ' lat'
        o = ''.join(f'<div class="opt"><bdi class="let" dir="ltr">{let[k]})</bdi> <span class="ot">{T(x)}</span></div>'
                    for k, x in enumerate(opts))
        f = f'<div class="fig">{fig}</div>' if fig else ''
        tag = tagspan(f'{ref} – {level}', 'new')
        a = (f'<div class="ans"><b>{let[ans]}) </b>{T(opts[ans])}'
             f'<div class="why">{T(why)}</div></div>')
        h = (f'<div class="item" data-kind="mcq"><div class="row"><div class="qt"><span class="qn"></span> '
             f'{T(text_)} {tag}</div>{f}</div><div class="opts {cols}" dir="{'ltr' if 'lat' in cols else 'rtl'}">{o}</div>{a}</div>')
        self.q1.append(h); self.n_mcq += 1; self.stats['new_mcq'] += 1

    def _ess(self, kind, text_, ref, marks, lines, fig, answer, level=None, extra='', wide=False):
        assert marks >= 1
        if kind in ('hot', 'new'):
            assert answer, text_
        else:
            assert not answer
        tag = tagspan(ref if not level else f'{ref} – {level}', kind)
        mk = f'<span class="mk">({marks_ar(marks)})</span>'
        dl = '<div class="dl"></div>' * lines
        a = f'<div class="ans">{T(answer)}</div>' if answer else ''
        star = '<span class="star">★</span> ' if kind == 'hot' else ''
        if fig and wide:
            body = (f'<div class="qt"><span class="qn"></span> {star}{T(text_)} {tag} {mk}</div>'
                    f'<div class="figc">{fig}</div>{extra}{dl}')
        else:
            f = f'<div class="fig">{fig}</div>' if fig else ''
            body = (f'<div class="row"><div class="qcol"><div class="qt"><span class="qn"></span> {star}{T(text_)} '
                    f'{tag} {mk}</div>{extra}{dl}</div>{f}</div>')
        h = f'<div class="item" data-kind="{kind}">{body}{a}</div>'
        self.q2.append(h)
        self.marks2 += marks
        self.stats['book' if kind == 'book' else ('hot' if kind == 'hot' else 'new_ess')] += 1

    def book(self, text_, ref, marks=2, lines=2, fig=None, extra='', wide=False):
        self._ess('book', text_, ref, marks, lines, fig, None, extra=extra, wide=wide)

    def hot(self, text_, ref, answer, marks=3, lines=3, fig=None, extra='', wide=False):
        self._ess('hot', text_, ref, marks, lines, fig, answer, extra=extra, wide=wide)

    def new(self, text_, answer, level='متوسط', ref='إضافي', marks=2, lines=3, fig=None, extra='', wide=False):
        self._ess('new', text_, ref, marks, lines, fig, answer, level=level, extra=extra, wide=wide)

    def group(self, intro, fig, subs, ref, fig_wide=False):
        """subs: list of (text, marks, lines, suffix_ref).  Each sub is a numbered book question sharing `fig`."""
        f = f'<div class="fig">{fig}</div>' if fig else ''
        head = (f'<div class="row ginto"><div class="qt gintro">{T(intro)}</div>{f}</div>' if intro or fig else '')
        body = ''
        for (t, mk, ln, r) in subs:
            tag = tagspan(f'{ref} {r}'.strip(), 'book')
            body += (f'<div class="sub"><div class="qt"><span class="qn"></span> {T(t)} {tag} '
                     f'<span class="mk">({marks_ar(mk)})</span></div>' + '<div class="dl"></div>' * ln + '</div>')
            self.marks2 += mk; self.stats['book'] += 1
        self.q2.append(f'<div class="item grp" data-kind="book">{head}{body}</div>')

    def book_intro(self, text_):
        """a plain instruction line that sticks to the next block"""
        self.q2.append(f'<div class="item instr2" data-keep="1">{T(text_)}</div>')


def marks_ar(n):
    return {1: 'درجة واحدة', 2: 'درجتان'}.get(n, f'{n} درجات')

# --- m ∥ n cut by p (angle with parallels = 50 by default), q ⟂ p at lower intersection; labels 1..8 as in the book
def fig_perp(ang=50, W=360, H=225):
    ym, yn = 55, 160
    Q = (160, yn)
    P = (Q[0] + (yn - ym) / math.tan(math.radians(ang)), ym)
    d = lambda deg: (math.cos(math.radians(deg)), -math.sin(math.radians(deg)))
    p, q = d(ang), d(ang + 90)
    s = [line(20, ym, 335, ym, arrows=True), line(20, yn, 335, yn, arrows=True),
         par_tick(300, ym), par_tick(300, yn),
         line(P[0] + p[0] * 50, P[1] + p[1] * 50, Q[0] - p[0] * 50, Q[1] - p[1] * 50, arrows=True),
         line(Q[0] + q[0] * 85, Q[1] + q[1] * 85, Q[0] - q[0] * 85, Q[1] - q[1] * 85, arrows=True),
         nm(347, ym, 'm'), nm(347, yn, 'n'),
         nm(P[0] + p[0] * 50 + 12, P[1] + p[1] * 50 + 4, 'p'),
         nm(Q[0] + q[0] * 85 - 6, Q[1] + q[1] * 85 - 10, 'q')]
    a = (Q[0] + p[0] * 11, Q[1] + p[1] * 11); b = (Q[0] + q[0] * 11, Q[1] + q[1] * 11)
    c = (a[0] + q[0] * 11, a[1] + q[1] * 11)
    s.append(f'<path d="M{a[0]:.1f},{a[1]:.1f} L{c[0]:.1f},{c[1]:.1f} L{b[0]:.1f},{b[1]:.1f}" fill="none" stroke="#d81b60" stroke-width="1.6"/>')
    s += [lab(*P, ang / 2, 24, 1), lab(*P, ang + (180 - ang) / 2, 20, 2), lab(*P, 180 + ang / 2, 24, 3), lab(*P, 360 - (180 - ang) / 2, 20, 4),
          lab(*Q, ang / 2, 26, 5), lab(*Q, ang + 90 + (90 - ang) / 2, 28, 6), lab(*Q, 180 + ang / 2, 26, 7), lab(*Q, 270 + (90 - ang) / 2 + ang / 2 - ang / 2, 28, 8)]
    return svg(W, H, ''.join(s))

# ------------------------------------------------------------------ proof tables / simple figures
def pf(rows, head=('العبارات', 'المبررات')):
    """two-column proof table. rows: list of (statement, reason); '' makes a blank cell to fill in."""
    h = f'<tr><th>{head[0]}</th><th>{head[1]}</th></tr>'
    b = ''.join(f'<tr><td>{T(s)}</td><td>{T(r)}</td></tr>' for s, r in rows)
    return f'<table class="pf" dir="rtl">{h}{b}</table>'

def pfhead(given, prove):
    return f'<div class="pfhead">المعطيات: {T(given)}<br>المطلوب إثباته: {T(prove)}</div>'

def fig_seg(pts, ticks=(), W=330, H=70, brace=None):
    """collinear points on a horizontal segment. pts: [(name, x)] with x in 20..W-20. brace: [(i, j, text)] labels above."""
    y = 28
    s = [line(pts[0][1], y, pts[-1][1], y, w=2.2)]
    for n_, x in pts:
        s.append(f'<circle cx="{x}" cy="{y}" r="3.6" fill="#c62828"/>')
        s.append(text(x, y + 20, n_, size=16, bold=True))
    for i, j, t in (brace or []):
        xm = (pts[i][1] + pts[j][1]) / 2
        s.append(text(xm, y - 14, t, size=14))
    return svg(W, H, ''.join(s))

def fig_cross(labels, a1=30, a2=115, W=300, H=190, names=None):
    """two intersecting lines; labels keys: 'top','left','bottom','right' -> text; the region 'top' lies between a1 and a2"""
    cx, cy = W / 2, H / 2
    s = []
    for a in (a1, a2):
        p, q = polar(cx, cy, a, 88), polar(cx, cy, a + 180, 88)
        s.append(line(p[0], p[1], q[0], q[1], arrows=True))
    mid = {'top': (a1 + a2) / 2, 'left': (a2 + a1 + 180) / 2, 'bottom': (a1 + a2) / 2 + 180, 'right': (a2 + a1 + 180) / 2 + 180}
    for k, t in labels.items():
        s.append(lab(cx, cy, mid[k], 28 if len(str(t)) < 5 else 62, t, size=13))
    return svg(W, H, ''.join(s))

def fig_rays(rays, arcs=(), W=300, H=170, cx=None, cy=None, R=100):
    """rays from one point O. rays: [(name, deg)], arcs: [(deg_from, deg_to, text, radius)]"""
    cx = cx if cx is not None else W / 2
    cy = cy if cy is not None else H - 22
    s = []
    for n_, d in rays:
        x, y = polar(cx, cy, d, R)
        s.append(line(cx, cy, x, y, w=2.2))
        tx, ty = polar(cx, cy, d, R + 14)
        s.append(text(tx, ty, n_, size=16, bold=True))
    for a, b, t, r in arcs:
        s.append(arc(cx, cy, a, b, r))
        x, y = polar(cx, cy, (a + b) / 2, r + 40)
        s.append(text(x, y, t, size=12))
    s.append(text(cx, cy + 14, 'O', size=16, bold=True))
    return svg(W, H, ''.join(s))

def gopts(v, idx, cands, fmt='{}°'):
    """3 distinct distractors (from cands, in order) + the correct value v inserted at position idx"""
    out = []
    for c in cands:
        if c != v and c not in out and c > 0:
            out.append(c)
    out = out[:3]
    assert len(out) == 3, (v, cands)
    out.insert(idx, v)
    return [fmt.format(x) for x in out]
