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
    q = r * .29; side = lambda a, b: [a + (b - a) * i / max(1, round((b - a) / (3.2 * r))) for i in range(max(1, round((b - a) / (3.2 * r))) + 1)]
    hx, hy = side(x + r, x + w - r), side(y + r, y + h - r)   # even steps along each side, so that the curve doesn't overshoot at the corners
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

def mito_cut(x, y, rx=68, ry=42):
    """A mitochondrion cut lengthwise: two membranes, the inner one in folds, DNA and ribosomes. Returns items and spots."""
    a, b = rx - 7, ry - 7; top, bot = [], []
    for i, u in enumerate((-.66, -.22, .22, .66)):
        h = b * (1 - u * u) ** .5; cx = x + a * u
        top += [(cx - 9, y + h), (cx - 4, y + h - 5), (cx - 3, y + 1), (cx + 3, y + 1), (cx + 4, y + h - 5), (cx + 9, y + h)]
    for u in (.44, 0, -.44):
        h = b * (1 - u * u) ** .5; cx = x + a * u
        bot += [(cx + 9, y - h), (cx + 4, y - h + 5), (cx + 3, y - 3), (cx - 3, y - 3), (cx - 4, y - h + 5), (cx - 9, y - h)]
    inner = top + [(x + a * .93, y + b * .3), (x + a, y - 2), (x + a * .86, y - b * .48)] + bot + [(x - a * .86, y - b * .48), (x - a, y - 2), (x - a * .93, y + b * .3)]
    it = [blob(oval(x, y, rx, ry, n=14), '#fbd9c2', MITE, 2.6), blob(inner, MIT, MITE, 2)]
    it += [blob(oval(x + a * .8, y - 4, 5.5, 4.5, n=7), edge=NUCE, w=2)] + [blob(oval(x + u, y + v, 1.7, 1.7, n=5), RIB, RIB, .6) for u, v in ((-47, 2), (-18, -14), (12, 12), (17, -18), (33, -9), (-34, -12))]
    return it, dict(outer=(x + rx * .8, y + ry * .6), inner=(x + a * .95, y + 7), dna=(x + a * .8 + 5, y - 4), ribo=(x + 33, y - 9), fold=(x - a * .22 - 3, y + 8))
def chloro_cut(x, y, rx=68, ry=42):
    """A chloroplast cut lengthwise: two membranes, piles of discs in the stroma, DNA and ribosomes. Returns items and spots."""
    it = [blob(oval(x, y, rx, ry, n=14), '#cfe9bd', CHLE, 2.6), blob(oval(x, y, rx - 7, ry - 7, n=14), '#e9f6dc', CHLE, 1.8)]
    piles = [(-30, 13), (4, 17), (36, 9), (-14, -15), (22, -17)]
    it += [blob([(x + a[0], y + a[1]), ((2 * x + a[0] + b[0]) / 2, (2 * y + a[1] + b[1]) / 2 + 1), (x + b[0], y + b[1])], edge=CHLE, w=1.6, open=True) for a, b in ((piles[0], piles[1]), (piles[1], piles[2]), (piles[3], piles[4]))]
    for u, v in piles: it += [blob(oval(x + u, y + v + k * 4.6, 10.5, 2.5, n=8), CHL, CHLE, 1.1) for k in (-1.5, -.5, .5, 1.5)]
    it += [blob(oval(x - 47, y - 5, 5.5, 4.5, n=7), edge=NUCE, w=2)] + [blob(oval(x + u, y + v, 1.7, 1.7, n=5), RIB, RIB, .6) for u, v in ((-35, -12), (4, -1), (46, -9), (-12, 3))]
    return it, dict(outer=(x - rx * .8, y + ry * .6), inner=(x - rx + 8.4, y + 7), dna=(x - 52, y - 5), ribo=(x - 35, y - 12), disc=(x + 22, y - 14), stroma=(x + 50, y - 3))
def name(t, x, y, to, a=None, gap=3):
    """A name with a thin line to the spot it belongs to. a: 'start' (the name is right of the line), 'end' (left) or middle."""
    dx = -gap if a == 'start' else gap if a == 'end' else 0
    return [dict(lead=[[x + dx, y + 4 if a else y], [round(to[0], 1), round(to[1], 1)]]), dict(text=t, at=[x, y], **({'anchor': a} if a else {}))]

# ---------- cells in water (C3) ----------
RED, REDE, REDD = '#ef8d90', '#b23a4c', '#e5737f'
def plant_in(x, y, w, h, full=1.0):
    """A plain plant cell, its living part `full` times as wide as the wall allows (1 = it presses on the wall)."""
    cx, cy = x + w / 2, y + h / 2; a, b = (w / 2 - 4) * full, (h / 2 - 4) * full
    inner = roundbox(cx - a, cy - b, 2 * a, 2 * b, 8) if full > .94 else oval(cx, cy, a, b, 0, 12, .05, 4)
    bulge = lambda px, py: (px + (4 if px > cx else -4) * max(0, 1 - (2 * (py - cy) / h) ** 2) * (abs(px - cx) > w * .49), py + (4 if py > cy else -4) * max(0, 1 - (2 * (px - cx) / w) ** 2) * (abs(py - cy) > h * .49))
    wall = roundbox(x, y, w, h, 9) if full < 1 else [bulge(px, py) for px, py in [(x, y), (x + w * .25, y), (cx, y), (x + w * .75, y), (x + w, y), (x + w, y + h * .25), (x + w, cy), (x + w, y + h * .75), (x + w, y + h), (x + w * .75, y + h), (cx, y + h), (x + w * .25, y + h), (x, y + h), (x, y + h * .75), (x, cy), (x, y + h * .25)]]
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

# ---------- flowers (C10) ----------
PET, PETE, SEP, SEPE, POL, POLE, OVA, OVAE = '#f08aa4', '#a93c5f', '#9fd08a', '#4f8f3a', '#f4c542', '#b98b12', '#c9e6ae', '#5c8f3f'
def mirror(pts, x): return [(2 * x - a, b) for a, b in pts]
def flower_cut(x, y, k=1.0, petal=PET, edge=PETE):
    """A bisexual flower cut in half, its base at (x, y), 150 k high: sepals, petals, stamens, and a carpel opened to show its ovules."""
    f = lambda pts: [(x + a * k, y + b * k) for a, b in pts]; both = lambda pts: [f(pts), mirror(f(pts), x)]
    it = [blob(f([(0, -46), (1, -24), (0, 0)]), edge='#5c9a4a', w=7 * k, open=True), blob(f([(-26, 50), (-38, 108), (-20, 146), (0, 151), (20, 146), (38, 108), (26, 50), (0, 14)]), '#f8b9c8', edge, 1.8)]
    for p in both([(-5, 8), (-44, 24), (-84, 64), (-89, 110), (-66, 130), (-38, 98), (-12, 44)]): it.append(blob(p, petal, edge, 2.2))
    for p in both([(-5, 2), (-30, 2), (-54, 18), (-52, 32), (-30, 24), (-8, 14)]): it.append(blob(p, SEP, SEPE, 2))
    for p in both([(-8, 10), (-25, 54), (-33, 86)]) + both([(-5, 12), (-15, 60), (-17, 104)]): it.append(blob(p, edge='#b9cf7e', w=3.4 * k, open=True))
    for a, b in ((-34, 93), (34, 93), (-17, 111), (17, 111)): it += [blob(oval(x + (a - 4) * k, y + b * k, 4.6 * k, 8.5 * k, 8 if a < 0 else -8, 9), POL, POLE, 1.6), blob(oval(x + (a + 4) * k, y + b * k, 4.6 * k, 8.5 * k, 8 if a < 0 else -8, 9), POL, POLE, 1.6)]
    it += [blob(f([(-10, -4), (-15, 4), (0, 9), (15, 4), (10, -4), (0, -8)]), SEP, SEPE, 1.8), blob(f([(-3.5, 44), (-3, 80), (-3.5, 120), (3.5, 120), (3, 80), (3.5, 44)]), OVA, OVAE, 1.8), blob(oval(x, y + 27 * k, 15 * k, 20 * k, 0, 12), OVA, OVAE, 2.4), blob(oval(x, y + 26 * k, 9.5 * k, 14 * k, 0, 10), '#eef7df', OVAE, 1.2)]
    it += [blob(oval(x + a * k, y + b * k, 3.8 * k, 3.2 * k, 0, 7), '#fffdf2', '#8a6a24', 1.5) for a, b in ((-4.5, 19), (4.5, 19), (-4.5, 29), (4.5, 29))] + [blob(oval(x, y + 124 * k, 11 * k, 5.5 * k, 0, 10), '#d9e68a', '#7f9a2f', 2)]
    P_ = lambda a, b: (x + a * k, y + b * k)
    return it, dict(stigma=P_(5, 125), style=P_(1, 78), ovary=P_(11, 37), ovule=P_(5, 19), anther=P_(38, 94), filament=P_(27, 66), petal=P_(-72, 96), sepal=P_(-42, 20), base=P_(0, 0), anther2=P_(-38, 94), filament2=P_(-27, 62), petal2=P_(72, 84), sepal2=P_(42, 20))
def flower_wind(x, y, k=1.0):
    """A flower for the wind: no petals, two green scales, anthers that hang out on thin threads, two feathery stigmas."""
    f = lambda pts: [(x + a * k, y + b * k) for a, b in pts]; it = [blob(f([(0, -46), (1, -24), (0, 0)]), edge='#5c9a4a', w=5 * k, open=True)]
    for s in (-1, 1):
        it += [blob(f([(0, -2), (s * 20, 16), (s * 22, 52), (s * 9, 82), (s * 5, 40)]), '#b6d894', SEPE, 2), blob(f([(s * 4, 14), (s * 34, 42), (s * 48, 14), (s * 50, -8)]), edge='#b9cf7e', w=2.4, open=True), blob(oval(x + (s * 50 - 4) * k, y - 22 * k, 4.4 * k, 15 * k, 0, 9), POL, POLE, 1.6), blob(oval(x + (s * 50 + 4) * k, y - 22 * k, 4.4 * k, 15 * k, 0, 9), POL, POLE, 1.6)]
        q = [(s * 2, 30), (s * 10, 66), (s * 26, 100), (s * 40, 118)]; it.append(blob(f(q), edge='#7f9a2f', w=2.6, open=True))
        for i in range(8):
            t = .34 + i * .09; a = s * (4 + 40 * t ** 1.5); b = 34 + 88 * t; it += [blob(f([(a, b), (a + s * 9, b + 3)]), edge='#7f9a2f', w=1.5, open=True), blob(f([(a, b), (a - s * 7, b + 8)]), edge='#7f9a2f', w=1.5, open=True)]
    it += [blob(oval(x, y + 20 * k, 9 * k, 14 * k, 0, 10), OVA, OVAE, 2.2)]
    return it, dict(stigma=(x + 31 * k, y + 106 * k), anther=(x + 50 * k, y - 24 * k), filament=(x - 41 * k, y + 32 * k), ovary=(x, y + 18 * k), scale=(x - 17 * k, y + 50 * k))
def bee(x, y, k=1.0, flip=False, pollen=True):
    m = (lambda p: mirror(p, x)) if flip else (lambda p: p); f = lambda pts: m([(x + a * k, y + b * k) for a, b in pts])
    it = [blob(f([(-3, 5), (-12, 20), (-1, 24), (5, 7)]), '#e8f0fb', '#8aa0c0', 1.4), blob(f([(-7, 4), (-21, 16), (-13, 22), (0, 7)]), '#e8f0fb', '#8aa0c0', 1.4), blob(oval(x, y, 15 * k, 9 * k, 0, 10), '#f2b632', '#7a5410', 1.8)]
    it += [blob(f([(u, 8), (u - 1, 0), (u, -8)]), edge='#4b3a1c', w=3.2 * k, open=True) for u in (-7, 0)] + [blob(m(oval(x + 15 * k, y + 1 * k, 6 * k, 6 * k, 0, 8)), '#4b3a1c'), blob(f([(18, 6), (24, 13)]), edge='#4b3a1c', w=1.6, open=True)]
    if pollen: it += [blob(m(oval(x - 1 * k, y - 11 * k, 5.5 * k, 3.8 * k, 0, 7)), '#f4d042', '#b98b12', 1.3)]
    return it
def grains(pts, r=2.6): return [blob(oval(x, y, r, r, n=6), '#e0a91b', '#8a6508', 1) for x, y in pts]

# ---------- a microscope, slides and what one sees on them (C1, T1, A1, A2) ----------
METAL, METALE, DARKB, GLASS, GLASSE = '#8fa0bd', '#33415c', '#4b5d80', '#d3e9f7', '#6f9fc2'
STAIN, STAINE, NUCS = '#fbeaf2', '#a0507c', '#b03a78'      # onion skin in safranin
BLUEC, BLUEE, NUCB = '#c3d9f4', '#5b86bf', '#2b4f92'       # cheek cells in methylene blue
def microscope(x, y, k=1.0, low=0):
    """A light microscope seen from the side, its base at (x, y), 228 k high. low: how far the tube is turned down. Returns items and spots."""
    q = lambda pts: [(x + k * a, y + k * b) for a, b in pts]; L = low
    it = [blob(q([(-70, 2), (-66, 18), (0, 24), (66, 18), (72, 2), (0, 0)]), DARKB, METALE, 2), blob(q([(34, 18), (58, 34), (76, 84), (70, 142), (38, 184), (8, 190), (8, 172), (30, 164), (46, 134), (48, 88), (32, 42), (14, 22)]), '#7d90b5', METALE, 2)]
    it += [blob(q(roundbox(-18, 24, 32, 15, 4)), '#2b3a59', METALE, 1.6), blob(q(oval(-2, 40, 8, 6, 0, 9)), '#ffe27a', '#b98b12', 1.6)]
    it += [blob(q(roundbox(-54, 82, 106, 9, 3)), '#3b4a6b', METALE, 1.4), blob(q(roundbox(-14, 68, 25, 12, 3)), METAL, METALE, 1.6), blob(q(roundbox(-26, 91, 50, 3.6, 1.5)), GLASS, GLASSE, 1), blob(q([(-46, 94), (-34, 97), (-20, 94.5)]), edge=METALE, w=2.6, open=True), blob(q([(44, 94), (32, 97), (18, 94.5)]), edge=METALE, w=2.6, open=True)]
    it += [blob(q(roundbox(-13, 142 - L, 24, 56, 4)), DARKB, METALE, 1.6), blob(q(roundbox(-10, 194 - L, 18, 24, 4)), '#2b3a59', METALE, 1.6), blob(q(roundbox(-14, 216 - L, 26, 8, 3)), '#1d2942', METALE, 1.2)]
    it += [blob(q(turn(roundbox(-5, -26, 10, 20, 3), -12, 136 - L, -42)), '#dbe3f0', METALE, 1.3), blob(q(turn(roundbox(-5, -24, 10, 18, 3), 11, 136 - L, 42)), '#dbe3f0', METALE, 1.3), blob(q(roundbox(-7, 101 - L, 13, 28, 3)), '#dbe3f0', METALE, 1.5), blob(q(roundbox(-7, 117 - L, 13, 5, 2)), '#e6c229', None), blob(q(oval(-1, 136 - L, 23, 9, 0, 12)), METAL, METALE, 1.8)]
    it += [blob(q(oval(60, 70, 13, 13, 0, 12)), METAL, METALE, 2), blob(q(oval(60, 70, 6.5, 6.5, 0, 9)), '#dbe3f0', METALE, 1.5)]
    S = dict(eyepiece=(0, 220 - L), tube=(6, 178 - L), nosepiece=(16, 137 - L), objective=(3, 110 - L), clip=(-38, 96), slide=(20, 92.8), stage=(-48, 86), diaphragm=(-8, 73), lamp=(-4, 41), base=(-50, 10), arm=(70, 120), coarse=(70, 75), fine=(61, 70))
    return it, {n: (x + k * a, y + k * b) for n, (a, b) in S.items()}
def brickwork(x, y, w, h, cols, rows, fill=STAIN, edge=STAINE, nuc=NUCS, seed=1, shift=.45, lw=1.8):
    """Onion skin: long cells in rows, each with a nucleus near its wall; cut off at the edges of the box (x, y, w, h)."""
    cw, ch = w / cols, h / rows; it = [dict(swatch=[round(x, 1), round(y, 1), round(w, 1), round(h, 1)], color=fill)]
    for r in range(rows + 1): it.append(blob([(x, y + r * ch), (x + w, y + r * ch)], edge=edge, w=lw, open=True))
    for r in range(rows):
        off = shift * cw if r % 2 else 0
        for c in range(cols + 1):
            vx = x + c * cw + off
            if x - .1 <= vx <= x + w + .1: it.append(blob([(vx, y + r * ch), (vx, y + (r + 1) * ch)], edge=edge, w=lw, open=True))
            a = 1 + .5 * sin(seed * 7 + r * 5 + c * 3); nx = vx - cw + cw * (.3 + .25 * a); ny = y + (r + .25 + .2 * a) * ch
            if nuc and x + 7 < nx < x + w - 7: it.append(blob(oval(nx, ny, min(4, ch * .2), min(3.4, ch * .17), 0, 7), nuc))
    return it
def cheek(x, y, r, seed=1, fill=BLUEC, edge=BLUEE, nuc=NUCB):
    """One flat cell from the inside of a cheek, folded and uneven."""
    return [blob(oval(x, y, r, r * .84, 40 * seed % 90, 10, .1, seed), fill, edge, max(1, r * .05)), blob(oval(x + r * .08, y - r * .05, r * .17, r * .14, 20, 8), nuc)]
def cork(x, y, w, h, cols=11, rows=6):
    """Empty boxes with thick walls, row above row."""
    cw, ch = w / cols, h / rows; it = [dict(swatch=[round(x, 1), round(y, 1), round(w, 1), round(h, 1)], color='#8a5a33')]
    for r in range(rows):
        for c in range(cols):
            j = 1 + .12 * sin(r * 5 + c * 7); a, b = cw * .8 * j, ch * .72; it.append(blob(roundbox(x + c * cw + (cw - a) / 2, y + r * ch + (ch - b) / 2, a, b, min(a, b) * .28), '#f3e3c6', None))
    return it
def lens(x, y, h, c=GLASS, e='#3f6deb'): return blob([(x, y - h), (x + h * .11, y - h * .5), (x + h * .15, y), (x + h * .11, y + h * .5), (x, y + h), (x - h * .11, y + h * .5), (x - h * .15, y), (x - h * .11, y - h * .5)], c, e, 2)

# ---------- chromosomes and cells that divide (C4) ----------
MUM, DAD = '#d9487d', '#3f6deb'
def chromosome(x, y, l=20, c=MUM, twin=False, rot=0, w=5.5):
    """A chromosome 2 l long: one thread, or two copies that hold together in the middle."""
    arm = lambda s: blob(turn([(s * l * .34, -l), (s * l * .12, -l * .45), (0, 0), (s * l * .12, l * .45), (s * l * .34, l)], x, y, rot), edge=c, w=w, open=True)
    return ([arm(1), arm(-1)] if twin else [blob(turn([(l * .12, -l), (0, 0), (l * .12, l)], x, y, rot), edge=c, w=w, open=True)]) + [blob(oval(x, y, w * .5, w * .5, 0, 6), '#33415c')]
def thread(x, y, l=18, c=MUM, rot=0, w=2.2): return blob(turn([((6 if i % 2 else -6) * (0 if i in (0, 8) else 1), -l + i * l / 4) for i in range(9)], x, y, rot), edge=c, w=w, open=True)
def waist(x, y, d, rx, ry, k):
    """A cell that is pinched in two along x: k from 0 (whole) to 1 (nearly parted)."""
    L = lambda a: min(-8, -d + a * rx); R = lambda a: max(8, d + a * rx); w = ry * (.14 + .86 * (1 - k))
    P = [(L(-1), 0), (L(-.72), -.7 * ry), (L(-.25), -.98 * ry), (L(.3), -.88 * ry), (0, -w), (R(-.3), -.88 * ry), (R(.25), -.98 * ry), (R(.72), -.7 * ry), (R(1), 0), (R(.72), .7 * ry), (R(.25), .98 * ry), (R(-.3), .88 * ry), (0, w), (L(.3), .88 * ry), (L(-.25), .98 * ry), (L(-.72), .7 * ry)]
    return blob([(x + a, y + b) for a, b in P], ACYT, ACYTE, 2.6)
