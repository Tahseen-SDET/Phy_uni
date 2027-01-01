"""Drawings of living things for biology's figures and labelled diagrams, built from rounded shapes ("blob" in
src/app/engine/figure.js). Everything is in pixels, y up. The colours follow textbooks: green chloroplasts, orange mitochondria,
a violet nucleus. Numbers and names go outside the coloured parts, so they can be read in the light and the dark theme."""
from math import cos, pi, sin
WALL, WALLF, CYT, CYTE = '#6f9f45', '#cfe3ae', '#edf7dc', '#3f8f5f'
ACYT, ACYTE = '#fdeadd', '#d4835a'
VAC, VACE, NUC, NUCE, NUCL = '#cde5f8', '#7fb2dd', '#d6c4ef', '#8a68c4', '#8a68c4'
CHL, CHLE, MIT, MITE, ERC, GOL, VES, VESE, LYS, LYSE, RIB = '#7cc35e', '#3f7f32', '#f6b48d', '#c4653a', '#6d95d6', '#d99425', '#f8d27c', '#c98a1e', '#d99ab5', '#a8537a', '#4a5a78'

def blob(pts, color=None, edge=None, w=2, c=None, open=False):
    d = dict(blob=[[round(x, 1), round(y, 1)] for x, y in pts], w=w)
    if color: d['color'] = color
    if edge: d['edge'] = edge
    if c: d['c'] = c
    if open: d['open'] = True
    return d
def oval(x, y, rx, ry, rot=0, n=10, wob=0, seed=1):
    """Points round an oval, a little uneven with `wob`, so that it looks grown."""
    a = rot * pi / 180; out = []
    for i in range(n):
        t = 2 * pi * i / n; k = 1 + wob * sin(seed * 12.9 + i * 2.4); u, v = rx * k * cos(t), ry * k * sin(t); out.append((x + u * cos(a) - v * sin(a), y + u * sin(a) + v * cos(a)))
    return out
def turn(pts, x, y, rot=0, k=1, flip=False):
    a = rot * pi / 180; f = -1 if flip else 1
    return [(x + k * (f * u * cos(a) - v * sin(a)), y + k * (f * u * sin(a) + v * cos(a))) for u, v in pts]
def roundbox(x, y, w, h, r=10):
    """A box with rounded corners, as points for a blob."""
    q = r * .29; s = lambda a, b, n=3: [a + (b - a) * i / n for i in range(n + 1)]; e = min(r, w / 6, h / 6)
    X0, X1, Y0, Y1 = x + r, x + w - r, y + r, y + h - r; hx = [X0, X0 + e / 2, X1 - e / 2, X1] if X1 - X0 > e else [X0, X1]; hy = [Y0, Y0 + e / 2, Y1 - e / 2, Y1] if Y1 - Y0 > e else [Y0, Y1]
    return [(a, y) for a in hx] + [(x + w - q, y + q)] + [(x + w, b) for b in hy] + [(x + w - q, y + h - q)] + [(a, y + h) for a in reversed(hx)] + [(x + q, y + h - q)] + [(x, b) for b in reversed(hy)] + [(x + q, y + q)]

# ---------- the parts of a cell ----------
def nucleus(x, y, r=26, k=1.0):
    return [blob(oval(x, y, r, r * k, n=10, wob=.02), NUC, NUCE, 2.6), blob(oval(x + r * .22, y + r * .12, r * .32, r * .32, n=8), NUCL),
            blob([(x - r * .55, y + r * .3), (x - r * .25, y + r * .5), (x - r * .3, y + r * .05), (x - r * .6, y - r * .15)], edge=NUCE, w=1.4, open=True), blob([(x - r * .3, y - r * .5), (x, y - r * .35), (x + r * .3, y - r * .55)], edge=NUCE, w=1.4, open=True)]
def mito(x, y, rot=0, k=1.0):
    """A mitochondrion, 34 k long, with its folded inner membrane."""
    fold = [(-13, -3), (-9, 5), (-6, -4), (-2, 5), (1, -5), (5, 5), (8, -4), (12, 3)]
    return [blob(oval(x, y, 17 * k, 8.5 * k, rot, n=10), MIT, MITE, 2), blob(turn(fold, x, y, rot, k), edge=MITE, w=1.5, open=True)]
def chloro(x, y, rot=0, k=1.0):
    """A chloroplast, 36 k long, with its stacks."""
    out = [blob(oval(x, y, 18 * k, 10 * k, rot, n=10), CHL, CHLE, 2)]
    for u in (-9, 0, 9):
        for v in (-3, 0, 3): a, b = turn([(u - 3, v), (u + 3, v)], x, y, rot, k); out.append(dict(blob=[list(map(lambda q: round(q, 1), a)), list(map(lambda q: round(q, 1), b))], open=True, edge=CHLE, w=1.9))
    return out
def golgi(x, y, rot=0, k=1.0, ves=True):
    """A stack of four flat sacs, bent like a pile of bowls, with a few vesicles at its edge."""
    out = [blob(turn([(-17 + i * 1.6, -6 + i * 5), (-9, -9 + i * 5), (0, -10 + i * 5), (9, -9 + i * 5), (17 - i * 1.6, -6 + i * 5)], x, y, rot, k), edge=GOL, w=3.4, open=True) for i in range(4)]
    if ves: out += [blob(oval(*turn([p], x, y, rot, k)[0], 3.4 * k, 3.4 * k, n=6), VES, VESE, 1.4) for p in ((23, -2), (25, 7), (-22, 9))]
    return out
def er(x, y, rot=0, k=1.0, rough=True, n=4):
    """Folded endoplasmic reticulum; rough=True puts ribosomes on it."""
    out = []
    for i in range(n):
        pts = [(-16 + (i % 2) * 2, i * 6.5), (-6, i * 6.5 + 2.5), (4, i * 6.5), (15 - (i % 2) * 3, i * 6.5 + 1.5)]; out.append(blob(turn(pts, x, y, rot, k), edge=ERC, w=3, open=True))
        if rough: out += [dict(blob=[[round(a, 1), round(b, 1)] for a, b in oval(*turn([(u, i * 6.5 + 4.4)], x, y, rot, k)[0], 1.5, 1.5, n=4)], color=RIB) for u in (-12, -3, 6, 13)]
    return out
def sac(x, y, r, color=VES, edge=VESE, w=1.8): return blob(oval(x, y, r, r, n=8), color, edge, w)

def plant_cell(x, y, w, h):
    """A plant cell in its wall: a large vacuole, the nucleus at the edge, chloroplasts, mitochondria, ER and a Golgi body.
    Returns (items, where its parts are)."""
    vx, vy, vw, vh = x + w * .33, y + h * .2, w * .47, h * .6
    nx, ny = x + w * .175, y + h * .64
    it = [blob(roundbox(x, y, w, h, 12), WALLF, WALL, 3), blob(roundbox(x + 7, y + 7, w - 14, h - 14, 10), CYT, CYTE, 2.2),
          blob(oval(vx + vw / 2, vy + vh / 2, vw / 2, vh / 2, n=12, wob=.05, seed=2), VAC, VACE, 2)]
    it += nucleus(nx, ny, min(w, h) * .125)
    spots = [(x + w * .5, y + h * .895, 4), (x + w * .72, y + h * .89, -6), (x + w * .9, y + h * .6, 88), (x + w * .895, y + h * .32, 84), (x + w * .6, y + h * .1, 3), (x + w * .33, y + h * .105, -4)]
    for a, b, r in spots: it += chloro(a, b, r, .92)
    it += mito(x + w * .31, y + h * .88, 12, .8) + mito(x + w * .8, y + h * .12, -14, .8) + mito(x + w * .86, y + h * .8, -50, .8)
    it += er(x + w * .165, y + h * .36, 8, .8, n=3) + golgi(x + w * .2, y + h * .2, 20, .62)
    return it, dict(wall=(x + 3.5, y + h * .5), membrane=(x + w - 7, y + h * .46), vacuole=(vx + vw * .55, vy + vh * .5), nucleus=(nx, ny - 4), chloroplast=(x + w * .72, y + h * .89), mitochondrion=(x + w * .8, y + h * .12), er=(x + w * .2, y + h * .385), golgi=(x + w * .2, y + h * .2), cytoplasm=(x + w * .31, y + h * .3))
def animal_cell(x, y, w, h):
    """An animal cell: no wall, no chloroplasts, small vacuoles only."""
    cx, cy = x + w / 2, y + h / 2
    it = [blob(oval(cx, cy, w / 2, h / 2, n=14, wob=.045, seed=3), ACYT, ACYTE, 3)]
    nx, ny = x + w * .46, y + h * .52; it += nucleus(nx, ny, min(w, h) * .17)
    it += er(x + w * .68, y + h * .46, 78, .95, n=4) + er(x + w * .27, y + h * .36, 30, .7, rough=False, n=3) + golgi(x + w * .6, y + h * .2, -8, .8)
    it += mito(x + w * .28, y + h * .74, 24) + mito(x + w * .83, y + h * .68, -60) + mito(x + w * .36, y + h * .17, -18) + [sac(x + w * .58, y + h * .83, 7, LYS, LYSE), sac(x + w * .15, y + h * .52, 7.5, VAC, VACE), sac(x + w * .45, y + h * .86, 5.5, VAC, VACE)]
    return it, dict(membrane=(x + w * .985, y + h * .49), nucleus=(nx, ny - 5), nucleolus=(nx + min(w, h) * .037, ny + min(w, h) * .02), mitochondrion=(x + w * .28, y + h * .74), er=(x + w * .655, y + h * .52), ser=(x + w * .25, y + h * .41), golgi=(x + w * .6, y + h * .2), lysosome=(x + w * .58, y + h * .83), vacuole=(x + w * .15, y + h * .52), cytoplasm=(x + w * .74, y + h * .84))
def bacterium(x, y, w, h):
    it = [blob(roundbox(x, y, w, h, h * .48), '#dfe7ef', '#6d7f96', 3.4), blob(roundbox(x + 6, y + 6, w - 12, h - 12, h * .4), '#f4f0df', '#a98f3f', 2)]
    a, b = x + w * .45, y + h * .5; it.append(blob([(a - 24, b - 4), (a - 12, b + 9), (a, b - 6), (a + 13, b + 9), (a + 24, b - 2), (a + 10, b - 11), (a - 3, b + 3), (a - 15, b - 11)], edge=NUCE, w=2.4))
    it += [blob(oval(x + w * .8, y + h * .6, 5, 5, n=7), edge=NUCE, w=2)] + [dict(blob=[[round(p, 1), round(q, 1)] for p, q in oval(x + w * u, y + h * v, 1.6, 1.6, n=4)], color=RIB) for u, v in ((.2, .3), (.17, .62), (.62, .25), (.7, .75), (.3, .78), (.88, .4), (.55, .8))]
    it.append(blob([(x + 2, y + h * .5), (x - 14, y + h * .62), (x - 26, y + h * .4), (x - 42, y + h * .6)], edge='#6d7f96', w=2.2, open=True))
    return it, dict(wall=(x + w * .5, y + h - 1), membrane=(x + w * .7, y + 7), dna=(a + 6, b + 4), ribosome=(x + w * .7, y + h * .75), plasmid=(x + w * .8 + 5, y + h * .6), flagellum=(x - 26, y + h * .42))

def name(t, x, y, to, a=None, c=5, gap=3):
    """A name with a thin line to the spot it belongs to. a: 'start' (the name is right of the line), 'end' (left) or middle."""
    dx = -gap if a == 'start' else gap if a == 'end' else 0
    return [dict(line=[[x + dx, y + 4 if a else y], [round(to[0], 1), round(to[1], 1)]], c=c, w=1.5), dict(text=t, at=[x, y], **({'anchor': a} if a else {})), dict(dot=[round(to[0], 1), round(to[1], 1)], c=c, r=2.4)]

# ---------- cells in water (C3) ----------
RED, REDE, REDD = '#ef8d90', '#b23a4c', '#e5737f'
def plant_in(x, y, w, h, full=1.0):
    """A plain plant cell, its living part `full` times as wide as the wall allows (1 = it presses on the wall)."""
    cx, cy = x + w / 2, y + h / 2; a, b = (w / 2 - 6) * full, (h / 2 - 6) * full
    inner = roundbox(cx - a, cy - b, 2 * a, 2 * b, 8) if full > .97 else oval(cx, cy, a, b, 0, 12, .05, 4)
    wall = roundbox(x, y, w, h, 9) if full < 1 else [(px + (3 if px > cx else -3) * (abs(py - cy) < h * .3), py + (3 if py > cy else -3) * (abs(px - cx) < w * .3)) for px, py in roundbox(x, y, w, h, 9)]
    it = [blob(wall, WALLF, WALL, 3), blob(inner, CYT, CYTE, 2), blob(oval(cx + a * .12, cy, a * .62, b * .62, 0, 12, .04, 2), VAC, VACE, 1.8)] + nucleus(cx - a * .72, cy + b * .22, min(w, h) * .085)
    return it, dict(wall=(x + w * .75, y + h - 2), membrane=(cx + a * .97, cy + b * .1), vacuole=(cx + a * .2, cy - b * .1), nucleus=(cx - a * .72, cy + b * .2), gap=(x + w * .1, y + h * .13))
def red_cell(x, y, r, state='even'):
    """A red blood cell: 'even', 'swollen', 'burst' or 'shrunk'."""
    if state == 'swollen': return [blob(oval(x, y, r * 1.18, r * 1.16, 0, 12), RED, REDE, 2.4)]
    if state == 'shrunk': return [blob([(x + r * (.62 if i % 2 else .92) * cos(i * pi / 9), y + r * (.6 if i % 2 else .88) * sin(i * pi / 9)) for i in range(18)], RED, REDE, 2.4)]
    if state == 'burst':
        out = [blob([(x + r * k * cos(a), y + r * k * sin(a)) for k, a in ((1.05, t), (1.25, t + .25), (1.1, t + .5))], edge=REDE, w=2.6, open=True) for t in (0, 1.05, 2.1, 3.15, 4.2, 5.25)]
        return out + [blob(oval(x + r * u, y + r * v, 2, 2, n=5), REDD) for u, v in ((.1, .2), (-.4, .1), (.5, -.3), (-.2, -.5), (.3, .7), (-.7, .5), (.9, .2), (-.9, -.3), (1.4, .5), (-1.4, .3), (.2, -1.3), (-.6, 1.3), (1.2, -.8))]
    return [blob(oval(x, y, r, r * .92, 0, 12), RED, REDE, 2.4), blob(oval(x, y, r * .48, r * .4, 0, 10), REDD)]
def salt(pts, s=3): return [dict(swatch=[round(x - s, 1), round(y - s, 1), 2 * s, 2 * s], color='#7d8797') for x, y in pts]
def drops(pts, r=3): return [blob(oval(x, y, r, r, n=6), '#3f8fdc') for x, y in pts]
def scatter(n, x0, y0, x1, y1, seed=1):
    f = lambda v: v - int(v // 1)
    return [(x0 + (x1 - x0) * f(abs(sin(i * 12.9898 + seed * 78.233)) * 43758.5453), y0 + (y1 - y0) * f(abs(sin(i * 39.425 + seed * 11.135)) * 24634.6345)) for i in range(n)]
