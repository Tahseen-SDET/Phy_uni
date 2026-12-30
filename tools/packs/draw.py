"""Small figure helpers shared by the packs. The first two work in a figure's own units; the rest draw in pixels
(P: a drawing W wide and H high, y up), which is easiest when a picture is made of drawings of real things (ic)."""
import math
from lib import DIAG

def arrow(a, b, label=None, c=1, at=None, dx=None, dy=None, dash=False, side=None, w=None):
    d = dict(arrow=[a, b], c=c)
    if label: d["label"] = label
    if at: d["at"] = at
    if dx is not None: d["dx"] = dx
    if dy is not None: d["dy"] = dy
    if dash: d["dash"] = True
    if side: d["side"] = side
    if w: d["w"] = w
    return d

def text(t, at, c=None, anchor=None, size=None):
    d = dict(text=t, at=at)
    if c: d["c"] = c
    if anchor: d["anchor"] = anchor
    if size: d["size"] = size
    return d

def set_topics(pack, by_outcome):
    """Mastery: count each problem's outcome towards a concept; outcomes not named use the pack's first concept."""
    def one(pr):
        if pr.get("type") == "multi":
            for q in pr["parts"]: one(q)
        elif pr.get("outcome") in by_outcome: pr["_topic"] = by_outcome[pr["outcome"]]
    for pr in pack["problems"] + pack["exit"] + [w["_turn"][1] for w in pack["workedExamples"] if w.get("_turn")] + [q for a in pack.get("additional", []) for q in a.get("problems", [])]: one(pr)

# ---------- drawing in pixels ----------
def P(H, items, alt, cap=None, W=340):
    out = []
    for i in items: out.extend(i) if isinstance(i, list) else out.append(i)
    return DIAG([0, 0, W, H], out, alt, caption=cap, w=W + 20, h=H + 20)
def ic(name, x, y, w, c=1, **k): return dict(icon=name, at=[x, y], w=w, c=c, **k)
def gl(x0=0, x1=340, y=8, c=4, w=3): return dict(line=[[x0, y], [x1, y]], c=c, w=w)
def ln(pts, c=4, w=2, **k): return dict(line=[list(p) for p in pts], c=c, w=w, **k)
def tx(t, x, y, c=None, a=None, s=None): return dict(text=t, at=[x, y], **({'c': c} if c else {}), **({'anchor': a} if a else {}), **({'size': s} if s else {}))
def big(t, x, y, s=20, c=None, a=None): return dict(tx(t, x, y, c, a), big=s)   # larger letters, for a formula
def ar(x1, y1, x2, y2, c=2, w=3, **k): return dict(arrow=[[x1, y1], [x2, y2]], c=c, w=w, **k)
def dim(x1, y1, x2, y2, t, tx_=0, ty=-14, c=3, a=None):
    """A measured length: a two-headed arrow with its label beside it."""
    mx, my = (x1 + x2) / 2, (y1 + y2) / 2
    return [ar(mx, my, x1, y1, c, 2), ar(mx, my, x2, y2, c, 2), tx(t, mx + tx_, my + ty, c, a)]
def box(x, y, w, h, c=4, fill=True, **k): return dict(box=[x, y, w, h], c=c, fill=fill, **k)
def dot(x, y, c=1, r=4.5, **k): return dict(dot=[x, y], c=c, r=r, **k)
def circ(x, y, r, c=1, fill=True, **k): return dict(circle=[x, y, r], c=c, fill=fill, **k)
def stairs(x, y, n, dx, dy, c=4):
    pts = [[x, y]]
    for i in range(n): pts += [[x + i * dx, y + (i + 1) * dy], [x + (i + 1) * dx, y + (i + 1) * dy]]
    return ln(pts + [[x + n * dx, y]], c, 2.5)
def stand(x, y, h, reach=46, c=4): return [ln([[x - 18, y], [x + 26, y]], c, 5), ln([[x, y], [x, y + h]], c, 4), ln([[x, y + h - 6], [x + reach, y + h - 6]], c, 4)]
def pend(x, y, l, dx=0, c=2, r=8): return [ln([[x, y], [x + dx, y - l]], 4, 2), dict(circle=[x + dx, y - l - r, r], c=c, fill=True)]
def water(x, y, w, h): return box(x, y, w, h, 1)
def bench(x0, x1, y, c=4): return ln([[x0, y], [x1, y]], c, 5)
def ruler_up(x, y, h): return ic('ruler', x, y + h / 2, h, rot=90, mid=True)
def tick(x, y, t, c=4, h=7): return [ln([[x, y - h], [x, y + h]], c, 2), tx(t, x, y - h - 13, c)]
def sw(x, y, w, h, color): return dict(swatch=[x, y, w, h], color=color)
def wheel(x, y, r=14, c=4): return [circ(x, y, r, c), dot(x, y, c, 3)]

def shells(x, y, counts, label=None, r0=20, dr=12, e=1, c=4, core=2, r=3.6):
    """An atom as a shell diagram: circles for the shells, dots for the electrons (top, right, bottom, left, then pairs)."""
    from math import cos, pi, sin
    out = []
    for i, n in enumerate(counts):
        R = r0 + dr * i; out.append(circ(x, y, R, c, False))
        base = [90, -90][:n] if i == 0 else [a for k, a in enumerate((90, 0, -90, 180)) for a in ([a - 11, a + 11] if n > k + 4 else [a] if n > k else [])]
        out += [dot(x + R * cos(a * pi / 180), y + R * sin(a * pi / 180), e, r) for a in base]
    if label: out.append(tx(label, x, y - 5, core))
    return out

# Dot structures for figures: the same molecules and rules as in src/app/engine/lewis.js. Atoms as (symbol, x, y up), links as
# (atom, atom, shared pairs); each atom's lone pairs follow from its outer electrons.
OUTER = dict(H=1, Li=1, Be=2, B=3, C=4, N=5, O=6, F=7, Na=1, Mg=2, Al=3, Si=4, P=5, S=6, Cl=7, Ne=8, Ar=8, Xe=8)
DOTS = {
    'H2': ([('H', 0, 0), ('H', 1, 0)], [(0, 1, 1)]), 'F2': ([('F', 0, 0), ('F', 1, 0)], [(0, 1, 1)]), 'Cl2': ([('Cl', 0, 0), ('Cl', 1, 0)], [(0, 1, 1)]), 'O2': ([('O', 0, 0), ('O', 1, 0)], [(0, 1, 2)]), 'N2': ([('N', 0, 0), ('N', 1, 0)], [(0, 1, 3)]),
    'HF': ([('H', 0, 0), ('F', 1, 0)], [(0, 1, 1)]), 'HCl': ([('H', 0, 0), ('Cl', 1, 0)], [(0, 1, 1)]), 'H2O': ([('O', 0, 0), ('H', -.8, -.62), ('H', .8, -.62)], [(0, 1, 1), (0, 2, 1)]), 'NH3': ([('N', 0, 0), ('H', -1, 0), ('H', 1, 0), ('H', 0, -1)], [(0, 1, 1), (0, 2, 1), (0, 3, 1)]),
    'CH4': ([('C', 0, 0), ('H', 0, 1), ('H', 1, 0), ('H', 0, -1), ('H', -1, 0)], [(0, 1, 1), (0, 2, 1), (0, 3, 1), (0, 4, 1)]),
    'CCl4': ([('C', 0, 0), ('Cl', 0, 1), ('Cl', 1, 0), ('Cl', 0, -1), ('Cl', -1, 0)], [(0, 1, 1), (0, 2, 1), (0, 3, 1), (0, 4, 1)]),
    'C2H4': ([('C', 0, 0), ('C', 1, 0), ('H', -.7, .7), ('H', -.7, -.7), ('H', 1.7, .7), ('H', 1.7, -.7)], [(0, 1, 2), (0, 2, 1), (0, 3, 1), (1, 4, 1), (1, 5, 1)]),
    'CH3OH': ([('C', 0, 0), ('O', 1, 0), ('H', -1, 0), ('H', 0, 1), ('H', 0, -1), ('H', 1.8, -.62)], [(0, 1, 1), (0, 2, 1), (0, 3, 1), (0, 4, 1), (1, 5, 1)]), 'CO2': ([('O', -1, 0), ('C', 0, 0), ('O', 1, 0)], [(0, 1, 2), (1, 2, 2)]), 'BF3': ([('B', 0, 0), ('F', 0, 1), ('F', .87, -.5), ('F', -.87, -.5)], [(0, 1, 1), (0, 2, 1), (0, 3, 1)]),
    'PCl5': ([('P', 0, 0)] + [('Cl', math.cos(math.pi * (.5 + .4 * i)), math.sin(math.pi * (.5 + .4 * i))) for i in range(5)], [(0, i, 1) for i in range(1, 6)]), 'SF6': ([('S', 0, 0)] + [('F', math.cos(math.pi * (.5 + i / 3)), math.sin(math.pi * (.5 + i / 3))) for i in range(6)], [(0, i, 1) for i in range(1, 7)]),
}
def lone_dirs(atoms, links, i, n):
    """n directions (degrees) round atom i, as far as possible from its bonds and from each other."""
    used = [math.degrees(math.atan2(atoms[o][2] - atoms[i][2], atoms[o][1] - atoms[i][1])) for a, b, _ in links for o in ([b] if a == i else [a] if b == i else [])]
    gap = lambda a, b: abs((a - b + 540) % 360 - 180); out = []
    for _ in range(n): out.append(max((90, -90, 180, 0, 45, -45, -135, 135), key=lambda s: (round(min([gap(s, u) for u in used + out] or [180])), 0)))
    return out
def dots(x, y, mol, D=52, big_=20, lines=False, lone=True, ends=True, r=3.1, cross=()):
    """A molecule as a dot structure, its first atom (or the C of CO2) near (x, y). lines: bonds as lines. ends=False leaves out the
    lone pairs of the outer atoms, for crowded ones. cross: the atoms (by number) whose electrons are drawn as crosses."""
    atoms, links = DOTS[mol] if isinstance(mol, str) else mol; out = []; at = [(x + a[1] * D, y + a[2] * D) for a in atoms]
    def el(px, py, x): return [ln([[px - r, py - r], [px + r, py + r]], 2, 2), ln([[px - r, py + r], [px + r, py - r]], 2, 2)] if x else [dot(px, py, 1, r)]
    def pair(px, py, ang, x=False, y=False): s, c = math.sin(ang) * 4.6, math.cos(ang) * 4.6; return el(px - s, py + c, x) + el(px + s, py - c, y)
    for a, b, n in links:
        (ax, ay), (bx, by) = at[a], at[b]; ang = math.atan2(by - ay, bx - ax); mx, my = (ax + bx) / 2, (ay + by) / 2
        for k in range(n):
            d = (k - (n - 1) / 2)
            if lines: o = d * 7; q = D * .2; out.append(ln([[mx - math.cos(ang) * q - math.sin(ang) * o, my - math.sin(ang) * q + math.cos(ang) * o], [mx + math.cos(ang) * q - math.sin(ang) * o, my + math.sin(ang) * q + math.cos(ang) * o]], 1, 2.4))
            else: out += pair(mx + math.cos(ang) * d * 8.6, my + math.sin(ang) * d * 8.6, ang, a in cross, b in cross)
    for i, (s, _, _) in enumerate(atoms):
        px, py = at[i]; out.append(big(s, px, py - big_ * .36, big_, None if s != 'H' else None))
        n = (OUTER[s] - sum(q for a, b, q in links if i in (a, b))) // 2
        if lone and (ends or i == 0 or sum(i in (a, b) for a, b, _ in links) > 1):
            for d in lone_dirs(atoms, links, i, n): a = math.radians(d); out += pair(px + math.cos(a) * big_ * .95, py + math.sin(a) * big_ * .95, a, i in cross, i in cross)
    return out

def cap(x0, x1, top, r, c=1, base=0):
    """The curved ground of a round Earth (or a lens-shaped cap): its highest point is `top`, its radius r, and it is cut off at `base`."""
    m = (x0 + x1) / 2; pts = [[x0 + (x1 - x0) * i / 24, top - r + max(0, r * r - (x0 + (x1 - x0) * i / 24 - m) ** 2) ** 0.5] for i in range(25)]
    return [dict(area=[[x0, base]] + [[x, max(base, y)] for x, y in pts] + [[x1, base]], c=c), ln([[x, y] for x, y in pts if y >= base], c, 3)]

# ---------- light (X17, X18) ----------
def mir(x1, y1, x2, y2, c=4, n=None):
    """A plane mirror from (x1, y1) to (x2, y2), with short strokes on its back. The back is on the left as you go along it."""
    L = ((x2 - x1) ** 2 + (y2 - y1) ** 2) ** 0.5; ux, uy = (x2 - x1) / L, (y2 - y1) / L; n = n or max(3, round(L / 16))
    out = [ln([[x1, y1], [x2, y2]], c, 4)]
    for i in range(n):
        s = (i + 0.5) * L / n; x, y = x1 + ux * s, y1 + uy * s
        out.append(ln([[x, y], [x - uy * 7 - ux * 5, y + ux * 7 - uy * 5]], c, 1.5))
    return out
def ray(pts, c=1, w=2.5):
    """A ray of light through the points, with an arrowhead in the middle of each part."""
    out = []
    for (x1, y1), (x2, y2) in zip(pts, pts[1:]):
        mx, my = x1 + (x2 - x1) * 0.56, y1 + (y2 - y1) * 0.56
        out += [ar(x1, y1, mx, my, c, w), ln([[mx, my], [x2, y2]], c, w)]
    return out

# ---------- circuits (X20, X21) ----------
HALF = dict(cell=5, battery=14, lamp=12, res=20, var=20, A=12, V=12, open=14, closed=14, diode=11, heater=20)
def part(kind, x, y, up=False, label=None, c=None, off=None):
    """The symbol of a part in the middle of a wire at (x, y); up=True on a wire that runs up. Cells: the long line (plus) is on the
    right, or at the top. A diode points to the right, or up. label goes above the part, or to its right (off: how far)."""
    T = (lambda u, v: [x - v, y + u]) if up else (lambda u, v: [x + u, y + v]); L = lambda pts, col, w=2.5: ln([T(*p) for p in pts], col, w)
    if kind in ('cell', 'battery'):
        out = [z for d in ([0] if kind == 'cell' else [-9, 9]) for z in (L([[d - 5, -8], [d - 5, 8]], 4, 5), L([[d + 5, -15], [d + 5, 15]], 4, 2.5))] + ([ln([T(-4, 0), T(4, 0)], 4, 1.5, dash=True)] if kind == 'battery' else [])
        r = 18
    elif kind == 'lamp': k = 8.5; out = [circ(x, y, 12, c or 3), ln([[x - k, y - k], [x + k, y + k]], c or 3, 2), ln([[x - k, y + k], [x + k, y - k]], c or 3, 2)]; r = 14
    elif kind in ('A', 'V'): out = [circ(x, y, 12, c or 1), tx(kind, x, y - 5, c or 1)]; r = 14
    elif kind in ('res', 'var', 'heater'):
        out = [box(x - (8 if up else 20), y - (20 if up else 8), 16 if up else 40, 40 if up else 16, c or 2)]; r = 10
        if kind == 'var': a, b = T(-20, -15), T(20, 16); out.append(ar(a[0], a[1], b[0], b[1], 4, 2)); r = 18
    elif kind in ('open', 'closed'): a, b = T(-14, 0), T(14, 0); e = T(9, 13) if kind == 'open' else b; out = [dot(a[0], a[1], 4, 3), dot(b[0], b[1], 4, 3), ln([a, e], 4, 2.5)]; r = 14
    elif kind == 'diode': out = [dict(area=[T(-9, -9), T(-9, 9), T(9, 0)], c=c or 2, solid=True), L([[-9, -9], [-9, 9], [9, 0], [-9, -9]], c or 2, 2), L([[9, -9], [9, 9]], c or 2, 3)]; r = 12
    if label: out.append(tx(label, x + (off or r + 6), y - 5, c or 4, 'start') if up else tx(label, x, y + (off if off is not None else r + 4), c or 4))
    return out
def wired(p, q, *parts):
    """A straight wire from p to q (across or up) with parts on it: (how far along, 0 to 1, kind, label, options)."""
    up = p[0] == q[0]; i = 1 if up else 0; a, b = sorted((p, q), key=lambda k: k[i]); L = b[i] - a[i]; at = a[i]; out = []
    for f, kind, *rest in sorted(parts, key=lambda k: k[0]):
        m = a[i] + f * L; h = HALF[kind]; out.append(ln([[a[0], at], [a[0], m - h]] if up else [[at, a[1]], [m - h, a[1]]], 4, 2.2)); at = m + h
        out += part(kind, a[0] if up else m, m if up else a[1], up, rest[0] if rest else None, **(rest[1] if len(rest) > 1 else {}))
    return out + [ln([[a[0], at], b] if up else [[at, a[1]], b], 4, 2.2)]
def loop(x0, y0, x1, y1, top=(), bottom=(), left=(), right=()):
    """A circuit drawn as a rectangle, with parts on its four sides."""
    return wired([x0, y1], [x1, y1], *top) + wired([x0, y0], [x1, y0], *bottom) + wired([x0, y0], [x0, y1], *left) + wired([x1, y0], [x1, y1], *right)
def beside(xa, xb, y, y2, kind, label=None, c=None):
    """A meter joined to both sides of a part: from (xa, y) and (xb, y) on the wire to a second wire at the height y2."""
    return [dot(xa, y, 4, 3), dot(xb, y, 4, 3), ln([[xa, y], [xa, y2]], 4, 2.2), ln([[xb, y], [xb, y2]], 4, 2.2), *wired([xa, y2], [xb, y2], (0.5, kind, label, dict(c=c)))]

# ---------- fluids (X1 to X4) ----------
def cyl(x, y, w, h, lo, hi, step, level, c=1, unit='cm³', num=True, minor=0):
    """A measuring cylinder standing at (x, y): a scale from lo to hi, liquid up to `level`. minor: small marks between."""
    Y = lambda v: y + 8 + (v - lo) / (hi - lo) * h
    out = [box(x, y + 8, w, Y(level) - y - 8, c), ln([[x, y + h + 22], [x, y + 8], [x + w, y + 8], [x + w, y + h + 22]], 4, 2.5), ln([[x - 2, y + 4], [x + w + 2, y + 4]], 4, 5)]
    n = round((hi - lo) / step)
    for i in range(n + 1):
        v = lo + i * step; out.append(ln([[x, Y(v)], [x + 11, Y(v)]], 4, 1.8))
        if num: out.append(tx(f'{v:g}', x - 6, Y(v) - 5, 4, 'end'))
        for k in range(1, minor):
            if i < n: out.append(ln([[x, Y(v + step * k / minor)], [x + 6, Y(v + step * k / minor)]], 4, 1))
    if num and unit: out.append(tx(unit, x - 6, y + h + 20, 4, 'end'))
    return out
def tank(x, y, w, h, level, c=1):
    """An open tank with liquid up to `level` above its floor."""
    return [box(x, y, w, level, c), ln([[x, y + h], [x, y], [x + w, y], [x + w, y + h]], 4, 3)]
