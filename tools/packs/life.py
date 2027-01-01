"""Drawings of whole living things for biology's Unit 4 (the variety of life): microbes, fungi, plants and animals.
Built from the rounded shapes of bio.py. Each takes a place (x, y), a size k (1 = about 80 wide) and often a turn in degrees; y goes up."""
from math import cos, pi, sin
from bio import blob, oval, turn, roundbox, NUC, NUCE, NUCL, CHL, CHLE, VAC, VACE

GREENL, GREENE, BARK, BARKE, BONE, BONEE = '#8cc870', '#3f7f32', '#a9825a', '#6b4a28', '#f6efdc', '#9a8a62'
def L(pts, x, y, rot=0, k=1.0, edge='#33415c', w=2, flip=False): return blob(turn(pts, x, y, rot, k, flip), edge=edge, w=max(1.1, w), open=True)
def B(pts, x, y, rot=0, k=1.0, fill=None, edge=None, w=2, flip=False): return blob(turn(pts, x, y, rot, k, flip), fill, edge, max(1, w))
def at(u, v, x, y, rot=0, k=1.0, flip=False): return turn([(u, v)], x, y, rot, k, flip)[0]
def thin(items, w=2.6): return [dict(i, w=min(w, i.get('w', 1))) for i in items]   # finer lines, for a drawing that is enlarged
def eye(u, v, x, y, rot, k, r=2.2, flip=False): p = at(u, v, x, y, rot, k, flip); return blob(oval(*p, max(1.3, r * k), max(1.3, r * k), 0, 6), '#1f2937')

# ---------- microbes ----------
def rod(x, y, k=1.0, rot=0, c='#dfe7ef', e='#5f7390'): return [B(oval(0, 0, 16, 7, 0, 10), x, y, rot, k, c, e, 1.9 * k), L([(-8, 0), (-3, 2.5), (2, -2.5), (8, .5)], x, y, rot, k, NUCE, 1.6 * k)]
def balls(x, y, k=1.0, n=5, rot=0, e='#5f7390'): return [B(oval(i * 11 - (n - 1) * 5.5, 2 * sin(i * 2), 6, 6, 0, 8), x, y, rot, k, '#dfe7ef', e, 1.8 * k) for i in range(n)]
def spiral(x, y, k=1.0, rot=0, e='#5f7390'): return [L([(-26, -4), (-19, 5), (-11, -5), (-3, 5), (5, -5), (13, 5), (21, -5), (27, 2)], x, y, rot, k, e, 4 * k)]
def chain(x, y, k=1.0, n=7, rot=0):
    """A thread of blue-green bacteria."""
    return [B(roundbox(i * 11 - n * 5.5, -6, 10.5, 12, 4), x, y, rot, k, '#8fd0c0' if i != n // 2 else '#e9f2c9', '#2f8073', 1.5 * k) for i in range(n)]
SLIP = [(-41, 3), (-34, 12), (-12, 16), (14, 15), (34, 9), (42, 0), (35, -9), (14, -13), (-2, -11), (-10, -5), (-18, -9), (-34, -8)]
def slipper(x, y, k=1.0, rot=0, flip=False):
    """Paramecium, the slipper animalcule."""
    hair = [(-41, 3), (-36, 10.5), (-26, 14), (-14, 16), (-2, 16.4), (10, 15.6), (22, 13), (33, 9.6), (40, 4), (41, -4), (33, -10), (22, -12.6), (10, -13), (-26, -9.6), (-36, -7)]
    it = [L([(a, b), (a * 1.1, b * 1.42)], x, y, rot, k, '#7a8f4a', 1.3 * k, flip) for a, b in hair] + [B(SLIP, x, y, rot, k, '#eef4d6', '#7a8f4a', 2.2 * k, flip), B(oval(6, 2, 11, 6.5, 10, 9), x, y, rot, k, NUC, NUCE, 1.6 * k, flip), B(oval(-7, 5, 3.2, 3, 0, 7), x, y, rot, k, NUCL, None, 1, flip)]
    it += [z for u in (-27, 28) for z in ([B(oval(u, 2, 4.2, 4.2, 0, 8), x, y, rot, k, '#d9ecfa', VACE, 1.5 * k, flip)] + [L([(u + 5 * cos(a), 2 + 5 * sin(a)), (u + 8.5 * cos(a), 2 + 8.5 * sin(a))], x, y, rot, k, VACE, 1.2 * k, flip) for a in (.5, 1.57, 2.6, 3.7, 4.7, 5.8)])]
    return it + [B(oval(a, b, 2.5, 2.5, 0, 6), x, y, rot, k, '#c7b36a', None, 1, flip) for a, b in ((-13, 0), (18, -7), (14, 9), (-2, -6))]
def slip_spots(x, y, k=1.0, rot=0): return {n: at(*p, x, y, rot, k) for n, p in dict(cilia=(-20, 19), nucleus=(7, 2), pump=(28, 2), mouth=(-10, -4.5), food=(18, -7)).items()}
def euglena(x, y, k=1.0, rot=0, flip=False):
    it = [L([(36, 3), (46, 10), (56, 2), (66, 11), (78, 5)], x, y, rot, k, '#5f8f3a', 1.8 * k, flip), B([(37, 4), (26, 12), (4, 14), (-20, 9), (-36, 2), (-46, -3), (-34, -4), (-16, -9), (6, -12), (28, -8), (38, -1)], x, y, rot, k, '#dff0c4', '#5f8f3a', 2.2 * k, flip)]
    it += [B(oval(a, b, 8.5, 4, r, 8), x, y, rot, k, CHL, CHLE, 1.3 * k, flip) for a, b, r in ((14, 7, -8), (-5, 8, 6), (-20, 2, 10), (16, -6, 8), (-4, -6, -8))]
    return it + [B(oval(4, .6, 6, 4.4, 0, 8), x, y, rot, k, NUC, NUCE, 1.4 * k, flip), B(oval(29, 3.4, 3.4, 3, 0, 7), x, y, rot, k, '#d4402e', None, 1, flip)]
def eug_spots(x, y, k=1.0, rot=0): return {n: at(*p, x, y, rot, k) for n, p in dict(whip=(62, 7), eyespot=(29, 3.4), green=(-5, 8), nucleus=(4, .6)).items()}
def amoeba(x, y, k=1.0, rot=0):
    it = [B([(-34, 2), (-26, 14), (-10, 12), (-4, 28), (5, 30), (8, 15), (22, 16), (38, 24), (44, 17), (28, 4), (32, -10), (20, -18), (6, -13), (-4, -26), (-14, -24), (-14, -10), (-30, -8)], x, y, rot, k, '#e9e2f6', '#8a78b8', 2.2 * k)]
    return it + [B(oval(6, 0, 7.5, 6.5, 0, 9), x, y, rot, k, NUC, NUCE, 1.6 * k), B(oval(-14, 2, 5.5, 5.5, 0, 8), x, y, rot, k, '#d9ecfa', VACE, 1.5 * k), B(oval(20, 8, 4.6, 3.6, 20, 7), x, y, rot, k, '#a9cf7a', '#5f8f3a', 1.2 * k), *[B(oval(a, b, 1.5, 1.5, 0, 5), x, y, rot, k, '#8a78b8') for a, b in ((-4, 9), (14, -9), (-20, -3), (0, 20), (-8, -16))]]
def amo_spots(x, y, k=1.0, rot=0): return {n: at(*p, x, y, rot, k) for n, p in dict(foot=(38, 20), nucleus=(6, 0), pump=(-14, 2), food=(20, 8)).items()}
def diatom(x, y, k=1.0, rot=0): return [B([(-34, 0), (-18, 7.5), (0, 9), (18, 7.5), (34, 0), (18, -7.5), (0, -9), (-18, -7.5)], x, y, rot, k, '#f3e6b0', '#a5832a', 1.9 * k), L([(-30, 0), (30, 0)], x, y, rot, k, '#a5832a', 1.2 * k), *[L([(u, -6.5 + abs(u) * .1), (u, 6.5 - abs(u) * .1)], x, y, rot, k, '#c9a544', 1 * k) for u in (-22, -14, -6, 6, 14, 22)]]
def chlamy(x, y, k=1.0, rot=0): return [*[L([(0, 13), (s * 5, 22), (s * 2, 29), (s * 9, 37)], x, y, rot, k, '#5f8f3a', 1.7 * k) for s in (-1, 1)], B(oval(0, 0, 12, 14, 0, 10), x, y, rot, k, '#e3f3cb', '#5f8f3a', 2 * k), B([(-9, 4), (-8, -8), (0, -11), (8, -8), (9, 4), (4, -2), (-4, -2)], x, y, rot, k, CHL, CHLE, 1.4 * k), B(oval(5, 6, 2.4, 2, 0, 6), x, y, rot, k, '#d4402e')]
def phage(x, y, k=1.0, rot=0):
    """A virus that attacks bacteria: a head with DNA, a tail and thin legs."""
    hx = [(0, 44), (14, 36), (14, 18), (0, 10), (-14, 18), (-14, 36)]
    return [dict(line=[[round(a, 1), round(b, 1)] for a, b in turn(hx + [hx[0]], x, y, rot, k)], c=5, w=max(1.4, 2 * k)), L([(-7, 22), (-2, 34), (3, 21), (8, 33)], x, y, rot, k, '#c0455a', 2 * k), B(roundbox(-4, -16, 8, 26, 2), x, y, rot, k, '#cfd8ea', '#4f6fb8', 1.6 * k), *[L([(-4, v), (4, v)], x, y, rot, k, '#4f6fb8', 1 * k) for v in (-10, -4, 2)], *[L([(s * 2, -15), (s * 15, -4), (s * 22, -24)], x, y, rot, k, '#4f6fb8', 1.7 * k) for s in (-1, 1)], *[L([(s * 2, -15), (s * 8, -8), (s * 11, -24)], x, y, rot, k, '#4f6fb8', 1.7 * k) for s in (-1, 1)]]
def spiky(x, y, k=1.0, c='#f1c8b0', e='#b25a35'): return [*[z for i in range(12) for z in (L([(13 * cos(i * pi / 6), 13 * sin(i * pi / 6)), (20 * cos(i * pi / 6), 20 * sin(i * pi / 6))], x, y, 0, k, e, 1.8 * k), B(oval(20.5 * cos(i * pi / 6), 20.5 * sin(i * pi / 6), 2.6, 2.6, 0, 6), x, y, 0, k, e))], B(oval(0, 0, 14, 14, 0, 11), x, y, 0, k, c, e, 2 * k), L([(-7, 2), (-2, 6), (2, -5), (7, 3)], x, y, 0, k, '#c0455a', 2 * k)]

# ---------- fungi and lichens ----------
def mushroom(x, y, k=1.0, cap='#d9824a', threads=True):
    """A mushroom with its foot at (x, y), 78 k high, and the threads it grows from."""
    it = [L(p, x, y, 0, k, '#b9a88a', 2 * k) for p in ([(0, 1), (-14, -8), (-34, -10), (-52, -20)], [(0, 1), (-6, -14), (-24, -22), (-36, -32)], [(1, 1), (5, -16), (2, -30)], [(2, 1), (16, -9), (36, -12), (54, -22)], [(2, 1), (14, -18), (30, -30)])] if threads else []
    return it + [B([(-8, 0), (-6, 22), (-6, 48), (6, 48), (6, 22), (8, 0), (0, -3)], x, y, 0, k, '#f8efdc', '#a58a5a', 2 * k), B([(-34, 44), (-22, 40), (0, 38), (22, 40), (34, 44), (18, 51), (0, 52), (-18, 51)], x, y, 0, k, '#e9cfae', '#8a5a33', 1.6 * k), *[L([(u * .5, 48), (u, 41.5)], x, y, 0, k, '#a5764a', 1.2 * k) for u in (-26, -18, -9, 0, 9, 18, 26)], B([(-36, 45), (-32, 62), (-16, 74), (0, 78), (16, 74), (32, 62), (36, 45), (18, 50), (0, 51), (-18, 50)], x, y, 0, k, cap, '#8a4a20', 2.2 * k), *[B(oval(a, b, 3.6, 2.8, 0, 7), x, y, 0, k, '#f8efdc') for a, b in ((-15, 62), (4, 67), (19, 58))], B([(-8, 31), (-10, 27), (0, 25), (10, 27), (8, 31)], x, y, 0, k, '#f8efdc', '#a58a5a', 1.4 * k)]
def lichen(x, y, k=1.0):
    """A leafy lichen on a stone, its middle at (x, y)."""
    it = []
    for i in range(9): a = i * 2 * pi / 9; it.append(B([(8 * cos(a - .3), 7 * sin(a - .3)), (30 * cos(a - .28), 21 * sin(a - .28)), (37 * cos(a - .05), 26 * sin(a - .05)), (33 * cos(a + .2), 24 * sin(a + .2)), (8 * cos(a + .3), 7 * sin(a + .3))], x, y, 0, k, '#c9d8b0' if i % 2 else '#b9cf9a', '#7f9a6a', 1.5 * k))
    return it + [B(oval(0, 0, 15, 10.5, 0, 10), x, y, 0, k, '#c2d4a6', '#7f9a6a', 1.3 * k), *[B(oval(a, b, 4, 2.8, 0, 7), x, y, 0, k, '#e0a05a', '#9a6a2a', 1.2 * k) for a, b in ((-5, 2), (6, 4), (3, -5))]]

# ---------- plants ----------
def spirogyra(x, y, k=1.0, rot=0, n=3):
    it = [B(roundbox(-n * 17 + i * 34, -8, 33, 16, 3), x, y, rot, k, '#edf7dc', '#6f9f45', 1.9 * k) for i in range(n)]
    return it + [L([(-n * 17 + i * 34 + 3 + j * 4.5, (5 if j % 2 else -5)) for j in range(7)], x, y, rot, k, '#4f9f3a', 2.6 * k) for i in range(n)]
def moss(x, y, k=1.0, n=3, fruit=True):
    """A cushion of moss with its base at (x, y): leafy stems, threads for roots, and capsules on thin stalks."""
    it = []
    for i in range(n):
        u = (i - (n - 1) / 2) * 20; it += [L([(u + d * .4, 0), (u + d * .8, -6), (u + d, -13)], x, y, 0, k, '#a5824a', 1.3 * k) for d in (-6, 0, 6)]
        if fruit and i % 2 == 0: it += [L([(u, 26), (u + 1, 44), (u + 3, 58)], x, y, 0, k, '#b8692d', 1.8 * k), B(oval(u + 5, 62, 4, 7.5, -30, 9), x, y, 0, k, '#d9924a', '#8a5a23', 1.4 * k)]
        for j in range(6):
            for s in (-1, 1): it.append(B([(u, 2 + j * 4.4), (u + s * 6, 4 + j * 4.6), (u + s * (12 - j * .7), 9 + j * 4.8), (u + s * 5, 8 + j * 4.4)], x, y, 0, k, '#7fbf5a', GREENE, 1.1 * k))
        it.append(B([(u - 3, 26), (u, 36), (u + 3, 26)], x, y, 0, k, '#7fbf5a', GREENE, 1.1 * k))
    return it
def frond(x, y, k=1.0, rot=90, n=9, c='#6fb552', dots=False):
    """A fern leaf from its foot at (x, y), 100 k long."""
    it = [L([(0, 0), (50, 3), (100, 0)], x, y, rot, k, '#4f7f34', 2.6 * k)]
    for i in range(n):
        u = 22 + i * 76 / n; l = 26 * (1 - (i / n) ** 1.6) + 4; b = 3 * (1 - ((u - 50) / 50) ** 2)
        for s in (-1, 1):
            it.append(B([(u - 2, b), (u + 2 + l * .3, b + s * l * .5), (u + 5 + l * .35, b + s * l), (u + 5, b + s * l * .45)], x, y, rot, k, c, GREENE, 1.1 * k))
            if dots and l > 12: it += [B(oval(u + 3 + l * .12 * j, b + s * l * (.22 + .2 * j), 1.5, 1.5, 0, 5), x, y, rot, k, '#7a4a1e') for j in range(3)]
    return it
def fern(x, y, k=1.0):
    """A whole fern: leaves, a rolled young leaf, the stem under the ground and its roots. Ground at y."""
    it = [L([(d * .2 + a, -14), (d * .7 + a, -24), (d + a, -36)], x, y, 0, k, '#a5824a', 1.5 * k) for a in (-16, 0, 14) for d in (-7, 2, 9)] + [B([(-28, -8), (-10, -5), (12, -7), (28, -12), (14, -17), (-10, -15), (-28, -16)], x, y, 0, k, '#a5764a', '#6b4a28', 1.8 * k)]
    it += frond(*at(-14, -7, x, y, 0, k), .95 * k, 122) + frond(*at(8, -8, x, y, 0, k), 1.0 * k, 66) + frond(*at(-3, -7, x, y, 0, k), .82 * k, 94)
    return it + [L([(20, -9), (30, 14), (42, 26), (50, 20), (46, 12), (41, 17)], x, y, 0, k, '#7fbf5a', 3.2 * k)]
def cone(x, y, k=1.0, rot=0):
    """A ripe pine cone, its stalk at the top, 46 k long."""
    it = [B([(0, 24), (13, 14), (17, -2), (10, -18), (0, -24), (-10, -18), (-17, -2), (-13, 14)], x, y, rot, k, '#8f5f34', '#5a3a1a', 1.8 * k)]
    for r, (v, n, w) in enumerate(((14, 2, 9), (5, 3, 9.5), (-5, 3, 9), (-14, 2, 8))): it += [B([(u - w / 2, v), (u, v + 5), (u + w / 2, v), (u, v - 6)], x, y, rot, k, '#c9945a', '#5a3a1a', 1.2 * k) for i in range(n) for u in [(i - (n - 1) / 2) * w * 1.08]]
    return it
def pine(x, y, k=1.0):
    """A pine tree with its foot at (x, y), 116 k high."""
    it = [B([(-5, 0), (-3.5, 40), (-1.5, 100), (1.5, 100), (3.5, 40), (5, 0)], x, y, 0, k, BARK, BARKE, 1.8 * k)]
    for v, w, h in ((22, 42, 34), (46, 34, 30), (68, 25, 26), (88, 15, 26)): it.append(dict(blob=[[round(a, 1), round(b, 1)] for a, b in turn([(-w, v), (-w * .55, v + h * .32), (0, v + h), (w * .55, v + h * .32), (w, v), (w * .5, v + 3), (0, v - 2), (-w * .5, v + 3)], x, y, 0, k)], color='#4f9a5a', edge='#2c6a3a', w=max(1.1, 1.8 * k)))
    return it + [z for u, v in ((-26, 24), (20, 26), (-14, 50)) for z in [B([(u, v), (u + 3, v - 5), (u, v - 11), (u - 3, v - 5)], x, y, 0, k, '#b9803f', '#5a3a1a', 1.1 * k)]]
def twig(x, y, k=1.0, rot=0):
    """A twig of pine with needles."""
    return [L([(0, 0), (30, 3), (62, 0)], x, y, rot, k, '#8a5f34', 4 * k), *[L([(u, 2), (u + 14, 2 + s * 20)], x, y, rot, k, '#3f8f4f', 1.8 * k) for u in range(8, 62, 5) for s in (-1, 1)], *[L([(62, 0), (62 + 22 * cos(a), 22 * sin(a))], x, y, rot, k, '#3f8f4f', 1.8 * k) for a in (-.6, -.3, 0, .3, .6)]]
def mustard(x, y, k=1.0):
    """A mustard plant with its foot at (x, y): roots, leaves, yellow flowers and pods, 110 k high."""
    it = [L([(0, 0), (1, -16), (-1, -34)], x, y, 0, k, '#c9a468', 2.4 * k), *[L([(0, v), (s * 8, v - 5), (s * 16, v - 12)], x, y, 0, k, '#c9a468', 1.5 * k) for v, s in ((-5, 1), (-9, -1), (-15, 1), (-20, -1))], L([(0, 0), (2, 40), (0, 84)], x, y, 0, k, '#4f8f3a', 3.2 * k), L([(2, 40), (14, 56), (22, 78)], x, y, 0, k, '#4f8f3a', 2.4 * k), L([(1, 50), (-12, 64), (-20, 82)], x, y, 0, k, '#4f8f3a', 2.4 * k)]
    for v, s, l in ((8, 1, 34), (14, -1, 36), (26, 1, 26), (32, -1, 24)): it.append(B([(0, v), (s * l * .35, v + 9), (s * l * .8, v + 10), (s * l, v + 2), (s * l * .7, v - 3), (s * l * .35, v)], x, y, 0, k, GREENL, GREENE, 1.4 * k))
    for u, v in ((0, 90), (23, 82), (-21, 86), (8, 84), (-8, 82), (29, 90), (-27, 78), (3, 98)): it += [B(oval(u + 4 * cos(a), v + 4 * sin(a), 3.6, 3.6, 0, 6), x, y, 0, k, '#f7d13d', '#c99a12', .9 * k) for a in (.8, 2.35, 3.9, 5.5)] + [B(oval(u, v, 1.6, 1.6, 0, 5), x, y, 0, k, '#b9801a')]
    return it + [L([(a, b), (a + s * 9, b + 9)], x, y, 0, k, '#7fa33a', 2.6 * k) for a, b, s in ((1, 62, 1), (1, 70, -1), (16, 60, 1), (-14, 66, -1))]

# ---------- animals without a backbone ----------
def sponge(x, y, k=1.0):
    """A tube sponge, its foot at (x, y), 74 k high."""
    it = []
    for u, h, w in ((-20, 52, 12), (18, 60, 12), (0, 74, 15)):
        it += [B([(u * .5 - w * .6, 0), (u - w, h * .45), (u - w * .9, h), (u + w * .9, h), (u + w, h * .45), (u * .5 + w * .6, 0)], x, y, 0, k, '#f2b65a', '#a8701a', 2 * k), B(oval(u, h, w * .9, 4.5, 0, 10), x, y, 0, k, '#7a4a12', '#a8701a', 1.6 * k)]
        it += [B(oval(u + (w * .5) * (((i * 5) % 3) - 1), h * .22 + i * h * .115, 1.7, 1.7, 0, 5), x, y, 0, k, '#a8701a') for i in range(6)]
    return it
def hydra(x, y, k=1.0, bud=True):
    it = [L([(0, 44), (s * a, 56 + b), (s * c, 62 + d), (s * e, 50 + f)], x, y, 0, k, '#d98a6a', 3 * k) for s, a, b, c, d, e, f in ((1, 8, 2, 20, 6, 34, 2), (-1, 8, 3, 20, 10, 34, 12), (1, 4, 12, 14, 22, 18, 34), (-1, 4, 12, 10, 24, 6, 42), (1, 11, -6, 26, -10, 36, -16), (-1, 11, -6, 25, -6, 37, -14))]
    if bud: it += [*[L([(20, 24), (28, 30), (34 + d, 38 + e)], x, y, 0, k, '#d98a6a', 1.8 * k) for d, e in ((4, -6), (4, 4), (-5, 7))], B([(6, 12), (14, 16), (25, 26), (19, 30), (10, 24), (5, 20)], x, y, 0, k, '#f3bfa3', '#b2603a', 1.7 * k)]
    return it + [B([(-7, 0), (-6, 14), (-8, 32), (-7, 46), (0, 51), (7, 46), (8, 32), (6, 14), (7, 0), (0, -3)], x, y, 0, k, '#f3bfa3', '#b2603a', 2 * k)]
def jelly(x, y, k=1.0):
    """A jellyfish, the top of its bell at (x, y + 30 k)."""
    it = [L([(u, -2), (u + 5, -16), (u - 4, -30), (u + 4, -46)], x, y, 0, k, '#b98ad0', 1.9 * k) for u in (-28, -19, 19, 28)] + [L([(u, 0), (u + 6, -14), (u - 3, -26), (u + 2, -36)], x, y, 0, k, '#a06bc0', 3.4 * k) for u in (-7, 7)]
    return it + [B([(-36, 0), (-32, 18), (-16, 30), (0, 33), (16, 30), (32, 18), (36, 0), (24, 4), (12, -1), (0, 4), (-12, -1), (-24, 4)], x, y, 0, k, '#e6d3f4', '#8a5fb0', 2.1 * k), *[B(oval(u, 16, 5.5, 4, 0, 8), x, y, 0, k, '#cfa8e6', '#8a5fb0', 1.1 * k) for u in (-15, 0, 15)]]
def flatworm(x, y, k=1.0, rot=0): return [B([(40, 0), (33, 6), (29, 14), (22, 9), (4, 10), (-20, 8), (-40, 0), (-20, -8), (4, -10), (22, -9), (29, -14), (33, -6)], x, y, rot, k, '#b9a58a', '#6b5638', 2 * k), *[z for s in (-1, 1) for z in (B(oval(28, s * 4.5, 3.2, 2.5, 0, 7), x, y, rot, k, '#fffdf2', None), B(oval(28.6, s * 4, 1.5, 1.5, 0, 5), x, y, rot, k, '#1f2937'))], L([(-26, 0), (-8, 2), (12, 0)], x, y, rot, k, '#8a7350', 1.6 * k)]
def roundworm(x, y, k=1.0, rot=0): return [L([(-42, -4), (-28, 9), (-12, 3), (2, -9), (18, -5), (30, 8), (43, 3)], x, y, rot, k, '#b0707c', 7.6 * k), L([(-41, -3.5), (-28, 9), (-12, 3), (2, -9), (18, -5), (30, 8), (42, 3)], x, y, rot, k, '#f3d3d6', 4.8 * k)]
WORM = [(-46, -2), (-34, 8), (-20, 7), (-6, -2), (8, -7), (22, -3), (36, 7), (47, 6)]
def earthworm(x, y, k=1.0, rot=0):
    from math import hypot
    it = [L(WORM, x, y, rot, k, '#8a3f3a', 12.5 * k), L(WORM, x, y, rot, k, '#d98a7f', 9.4 * k)]
    def cr(t):
        i = min(int(t), len(WORM) - 2); f = t - i; P = lambda j: WORM[max(0, min(len(WORM) - 1, j))]; a, b, c, d = P(i - 1), P(i), P(i + 1), P(i + 2)
        g = lambda q: .5 * (2 * b[q] + (c[q] - a[q]) * f + (2 * a[q] - 5 * b[q] + 4 * c[q] - d[q]) * f * f + (3 * b[q] - a[q] - 3 * c[q] + d[q]) * f ** 3); return g(0), g(1)
    for j in range(1, 27):
        t = j * 7 / 27; (a, b), (c, d) = cr(t - .04), cr(min(6.999, t + .04)); h = hypot(c - a, d - b) or 1; nx, ny = -(d - b) / h, (c - a) / h; m = ((a + c) / 2, (b + d) / 2)
        it.append(L([(m[0] - nx * 4.6, m[1] - ny * 4.6), (m[0] + nx * 4.6, m[1] + ny * 4.6)], x, y, rot, k, '#a8564c', 1.1 * k))
    p, q = cr(4.9), cr(5.6); return it + [L([p, ((p[0] + q[0]) / 2, (p[1] + q[1]) / 2 - .4), q], x, y, rot, k, '#c96a5c', 11 * k)]
def grasshopper(x, y, k=1.0, flip=False):
    """Seen from the side, the head on the right: three parts, six legs, wings, feelers."""
    G, E = '#a9cf5a', '#5f7f22'; a = dict(x=x, y=y, k=k, flip=flip)
    it = [L([(16, -4), (22, -12), (20, -22), (25, -23)], edge=E, w=2.2 * k, **a), L([(8, -5), (6, -14), (11, -22), (16, -22)], edge=E, w=2.2 * k, **a)]
    it += [B([(-4, 6), (-30, 3), (-52, 0), (-50, -5), (-28, -8), (-2, -7)], fill='#c6df86', edge=E, w=1.9 * k, **a), *[L([(u, 3.5 - (-u - 10) * .05), (u - 1, -7 + (-u - 10) * .06)], edge=E, w=1.1 * k, **a) for u in (-12, -20, -28, -36, -44)]]
    it += [B([(6, 8), (-20, 10), (-50, 7), (-56, 3), (-30, 2), (4, 2)], fill='#8db548', edge=E, w=1.7 * k, **a), B([(-6, 8), (-2, 10), (16, 9), (19, 0), (14, -7), (-4, -7)], fill=G, edge=E, w=1.9 * k, **a), B([(17, 9), (24, 14), (33, 9), (34, -2), (28, -10), (20, -7), (17, 0)], fill=G, edge=E, w=1.9 * k, **a), B(oval(28, 5, 3.6, 4.4, 0, 8), fill='#5a3a1a', edge=None, **a)]
    return it + [L([(28, 12), (38, 22), (52, 27)], edge=E, w=1.6 * k, **a), L([(26, 13), (32, 25), (43, 33)], edge=E, w=1.6 * k, **a), B([(0, -5), (-12, 8), (-28, 20), (-32, 17), (-18, 2), (-4, -8)], fill=G, edge=E, w=1.8 * k, **a), L([(-30, 18), (-38, 0), (-44, -22), (-38, -23)], edge=E, w=2.4 * k, **a)]
def hop_spots(x, y, k=1.0): return {n: at(*p, x, y, 0, k) for n, p in dict(head=(22, 3), thorax=(6, 2), abdomen=(-36, -3.5), wing=(-34, 6.5), feeler=(42, 23.5), leg=(-41, -12), eye=(28, 5)).items()}
def beetle(x, y, k=1.0, rot=90, c='#c0455a', spots=True):
    """Seen from above, the head towards rot."""
    it = [L([(u, s * 9), (u + v, s * 20), (u + v * 1.5, s * 25)], x, y, rot, k, '#33261a', 2 * k) for u, v in ((12, 8), (2, 0), (-9, -8)) for s in (-1, 1)] + [L([(27, s * 3), (34, s * 9), (40, s * 9)], x, y, rot, k, '#33261a', 1.5 * k) for s in (-1, 1)]
    it += [B(oval(24, 0, 6, 7, 0, 9), x, y, rot, k, '#4b3a1c', '#33261a', 1.4 * k), B([(19, 9), (22, 0), (19, -9), (11, -12), (10, 0), (11, 12)], x, y, rot, k, '#6a4a2a', '#33261a', 1.5 * k), B([(11, 11), (12, 0), (11, -11), (-6, -15), (-24, -8), (-28, 0), (-24, 8), (-6, 15)], x, y, rot, k, c, '#5a1a26' if c == '#c0455a' else '#33261a', 1.8 * k), L([(11, 0), (-28, 0)], x, y, rot, k, '#33261a', 1.4 * k)]
    return it + ([B(oval(u, s * v, 2.8, 2.8, 0, 6), x, y, rot, k, '#1f2937') for u, v in ((4, 6), (-8, 8), (-18, 5)) for s in (-1, 1)] if spots else [])
def spider(x, y, k=1.0, rot=90):
    it = [L([(6, s * 4), (u * .6, s * 19), (u, s * 28), (u * 1.25, s * 38)], x, y, rot, k, '#4b3a1c', 2 * k) for u in (32, 14, -12, -32) for s in (-1, 1)]
    return it + [B(oval(-15, 0, 16, 13, 0, 11), x, y, rot, k, '#9a7650', '#4b3a1c', 1.8 * k), B(oval(8, 0, 9.5, 8.5, 0, 9), x, y, rot, k, '#7a5a38', '#4b3a1c', 1.7 * k), *[L([(-22 + i * 7, -5), (-20 + i * 7, 0), (-22 + i * 7, 5)], x, y, rot, k, '#4b3a1c', 1.3 * k) for i in range(3)], *[B(oval(14, v, 1.4, 1.4, 0, 5), x, y, rot, k, '#fffdf2') for v in (-3.6, 0, 3.6)]]
def crab(x, y, k=1.0):
    it = [L([(s * 20, 2 - i * 5), (s * (34 + i), 6 - i * 7), (s * (42 - i * 2), -8 - i * 6)], x, y, 0, k, '#a8431f', 2.8 * k) for i in range(4) for s in (-1, 1)] + [L([(s * 19, 10), (s * 34, 16), (s * 33, 25)], x, y, 0, k, '#a8431f', 4 * k) for s in (-1, 1)]
    it += [B([(s * 33, 23), (s * 25, 32), (s * 28, 43), (s * 32, 35), (s * 38, 43), (s * 41, 31)], x, y, 0, k, '#ef8d5a', '#a8431f', 1.8 * k) for s in (-1, 1)] + [L([(s * 6, 14), (s * 7, 21)], x, y, 0, k, '#a8431f', 1.8 * k) for s in (-1, 1)]
    return it + [B([(-26, 4), (-20, 15), (0, 18), (20, 15), (26, 4), (16, -12), (0, -15), (-16, -12)], x, y, 0, k, '#ef8d5a', '#a8431f', 2 * k), *[B(oval(s * 7, 22.5, 2.6, 2.6, 0, 6), x, y, 0, k, '#1f2937') for s in (-1, 1)]]
def centipede(x, y, k=1.0, rot=0):
    n = 13; P = [(-42 + i * 7, 5 * sin(i * .75)) for i in range(n)]
    return [L([(a, b), (a - 3, b + s * 9), (a - 7, b + s * 13)], x, y, rot, k, '#8a4a20', 1.5 * k) for a, b in P[:-1] for s in (-1, 1)] + [L([(P[-1][0] + 3, P[-1][1] + s * 2), (P[-1][0] + 11, P[-1][1] + s * 7), (P[-1][0] + 18, P[-1][1] + s * 6)], x, y, rot, k, '#8a4a20', 1.5 * k) for s in (-1, 1)] + [B(oval(a, b, 4.8, 5 if i < n - 1 else 5.6, 0, 8), x, y, rot, k, '#d9924a' if i % 2 else '#c9803a', '#7a3f16', 1.4 * k) for i, (a, b) in enumerate(P)]
def snail(x, y, k=1.0, flip=False):
    a = dict(x=x, y=y, k=k, flip=flip)
    it = [L([(36, 8), (40, 20)], edge='#8a6a3a', w=2.2 * k, **a), L([(40, 7), (47, 17)], edge='#8a6a3a', w=2.2 * k, **a), B(oval(40, 21, 2, 2, 0, 6), fill='#1f2937', **a), B(oval(48, 18, 2, 2, 0, 6), fill='#1f2937', **a), B([(-46, -14), (-26, -8), (6, -6), (24, 0), (34, 10), (42, 8), (43, -2), (34, -13), (8, -16), (-26, -16)], fill='#e6cfa3', edge='#8a6a3a', w=2 * k, **a)]
    sp = [(cos(t) * (21 - 2.1 * t), 12 + sin(t) * (20 - 2.0 * t)) for t in [i * .62 - .9 for i in range(15)]]
    return it + [B(oval(-2, 11, 23, 21, 0, 12), fill='#c98a5a', edge='#7a4a1e', w=2.2 * k, **a), L([(u - 2, v) for u, v in sp], edge='#7a4a1e', w=2 * k, **a)]
def starfish(x, y, k=1.0, c='#f0a04a', e='#a85c12'):
    R = lambda i: (34, 9.5)[i % 2]; P = [(R(i) * cos(pi / 2 + i * pi / 5) * (1 if i % 2 else 1), R(i) * sin(pi / 2 + i * pi / 5)) for i in range(10)]; Q = []
    for i in range(10):
        a = pi / 2 + i * pi / 5
        Q += [(34 * cos(a - .1), 34 * sin(a - .1)), (35.5 * cos(a), 35.5 * sin(a)), (34 * cos(a + .1), 34 * sin(a + .1))] if i % 2 == 0 else [P[i]]
    return [B(Q, x, y, 0, k, c, e, 2 * k), *[B(oval(r * cos(pi / 2 + i * 2 * pi / 5), r * sin(pi / 2 + i * 2 * pi / 5), 1.6, 1.6, 0, 5), x, y, 0, k, '#fdf3dc') for i in range(5) for r in (9, 16, 23, 29)], B(oval(0, 0, 2, 2, 0, 5), x, y, 0, k, '#fdf3dc')]

# ---------- animals with a backbone ----------
def carp(x, y, k=1.0, flip=False, c='#9fc3e6', e='#3f6a9a'):
    a = dict(x=x, y=y, k=k, flip=flip)
    it = [B([(-34, 0), (-52, 15), (-46, 0), (-52, -15)], fill='#7fabd6', edge=e, w=1.8 * k, **a), B([(-16, 13), (-6, 25), (12, 22), (16, 14)], fill='#7fabd6', edge=e, w=1.7 * k, **a), B([(-12, -12), (-16, -21), (-4, -14)], fill='#7fabd6', edge=e, w=1.5 * k, **a), B([(42, 1), (32, 10), (12, 16), (-12, 13), (-36, 3), (-36, -3), (-12, -12), (12, -15), (32, -9)], fill=c, edge=e, w=2.1 * k, **a)]
    it += [L([(u, v), (u - 3, v - 3), (u, v - 6)], edge='#6b97c4', w=1.1 * k, **a) for u, v in ((10, 9), (0, 9), (-10, 8), (5, 2), (-5, 2), (-15, 3), (10, -4), (0, -5), (-10, -4), (-22, 2))]
    return it + [L([(23, 11), (18, 1), (23, -10)], edge=e, w=1.9 * k, **a), B([(13, -2), (4, -9), (13, -8)], fill='#7fabd6', edge=e, w=1.3 * k, **a), B(oval(31, 4, 3.2, 3.2, 0, 7), fill='#fffdf2', edge=e, w=1.1 * k, **a), B(oval(31.5, 4, 1.5, 1.5, 0, 5), fill='#1f2937', **a)]
def frog(x, y, k=1.0, flip=False):
    G, E = '#8fc25a', '#4a7322'; a = dict(x=x, y=y, k=k, flip=flip)
    it = [B([(-34, -18), (-16, -18), (-4, -16), (-12, -12), (-30, -13), (-44, -16)], fill=G, edge=E, w=1.7 * k, **a), B([(-40, -12), (-28, 2), (-10, 18), (8, 24), (20, 28), (30, 24), (42, 14), (40, 6), (26, 0), (20, -8), (6, -14), (-20, -17)], fill=G, edge=E, w=2.1 * k, **a), B([(38, 7), (24, 1), (18, -7), (8, -11), (20, -2), (28, 5)], fill='#e9f3cf', edge=None, **a)]
    it += [B([(-36, -12), (-30, 0), (-16, 4), (-6, -4), (-10, -13), (-24, -17)], fill='#7fb24a', edge=E, w=1.8 * k, **a), B([(14, -4), (20, -14), (22, -19), (34, -19), (28, -15), (24, -6)], fill=G, edge=E, w=1.7 * k, **a), B(oval(25, 26, 6, 6, 0, 9), fill=G, edge=E, w=1.7 * k, **a), B(oval(26.5, 26.5, 3, 3, 0, 7), fill='#1f2937', **a), L([(41, 10), (31, 8), (24, 10)], edge=E, w=1.5 * k, **a)]
    return it + [B(oval(u, v, 2.6, 2, 0, 6), fill='#5f8f2f', **a) for u, v in ((-6, 12), (6, 16), (-16, 6), (4, 6))]
def lizard(x, y, k=1.0, flip=False):
    G, E = '#c9b56a', '#7a6426'; a = dict(x=x, y=y, k=k, flip=flip)
    legs = [[(18, -3), (22, -11), (17, -15), (26, -16)], [(-8, -4), (-14, -11), (-9, -15), (-18, -16)], [(24, -2), (32, -9), (29, -15), (38, -16)], [(-2, -5), (-3, -11), (2, -15), (8, -16)]]
    return [*[L(p, edge=E, w=4.2 * k, **a) for p in legs], *[L(p, edge=G, w=2.4 * k, **a) for p in legs], B([(50, 4), (44, 11), (34, 10), (24, 6), (4, 7), (-14, 4), (-36, -6), (-58, -4), (-66, 4), (-56, -1), (-36, -1), (-16, -6), (6, -8), (26, -5), (40, -1)], fill=G, edge=E, w=1.9 * k, **a), *[L([(u, v), (u + 1, v - 6)], edge='#9a8238', w=1.5 * k, **a) for u, v in ((20, 4), (11, 5), (2, 5), (-7, 4), (-16, 2), (-26, -2))], B(oval(42, 6.5, 1.9, 1.9, 0, 6), fill='#1f2937', **a), L([(50, 3.6), (40, 2.4)], edge=E, w=1.2 * k, **a)]
def sparrow(x, y, k=1.0, flip=False):
    a = dict(x=x, y=y, k=k, flip=flip)
    it = [L([(u, -14), (u + 1, -24), (u + 7, -25)], edge='#a5743a', w=1.9 * k, **a) for u in (2, 10)] + [L([(u + 1, -24), (u - 4, -25)], edge='#a5743a', w=1.6 * k, **a) for u in (2, 10)]
    it += [B([(-22, 2), (-46, -4), (-50, -10), (-42, -12), (-18, -8)], fill='#8a6440', edge='#5a3a1a', w=1.7 * k, **a), B([(-26, 0), (-10, 12), (8, 18), (14, 28), (26, 31), (35, 24), (34, 14), (30, 0), (16, -13), (-6, -14), (-22, -8)], fill='#e9dcc3', edge='#5a3a1a', w=2 * k, **a), B([(12, 24), (16, 30), (27, 32), (34, 25), (26, 22), (18, 18)], fill='#9a6a42', edge=None, **a), B([(34, 24), (45, 20), (34, 18)], fill='#d9a441', edge='#8a5a1a', w=1.3 * k, **a), B([(12, 10), (-2, 13), (-26, 2), (-36, -4), (-14, -7), (4, -5), (13, 2)], fill='#a9774a', edge='#5a3a1a', w=1.7 * k, **a)]
    return it + [L([(4, 6), (-10, 4), (-24, -1)], edge='#5a3a1a', w=1.4 * k, **a), L([(4, 1), (-8, -1), (-20, -4)], edge='#5a3a1a', w=1.4 * k, **a), B(oval(27, 23.5, 1.9, 1.9, 0, 6), fill='#1f2937', **a), B([(30, 16), (34, 12), (29, 8), (25, 13)], fill='#3b2f2a', edge=None, **a)]
def tiger(x, y, k=1.0, flip=False, stripes=True, c='#f0a24a', e='#7a4512', mane=False):
    """A cat seen from the side, its feet at y - 26 k. Without stripes and in grey it is a house cat."""
    a = dict(x=x, y=y, k=k, flip=flip)
    leg = lambda u, d=0: B([(u - 5, 2), (u - 5 + d, -12), (u - 4 + d, -24), (u + 5 + d, -25), (u + 4 + d, -12), (u + 6, 2)], fill=c, edge=e, w=1.8 * k, **a)
    it = [L([(-38, 8), (-54, 6), (-60, 18), (-54, 27)], edge=e, w=6.4 * k, **a), L([(-38, 8), (-54, 6), (-60, 18), (-54, 27)], edge=c, w=3.8 * k, **a), leg(-24, -3), leg(20, 2), B([(-40, 8), (-30, 15), (-4, 13), (18, 17), (30, 12), (28, -4), (12, -8), (-12, -6), (-32, -7), (-41, -2)], fill=c, edge=e, w=2 * k, **a), leg(-33), leg(12)]
    if mane: it.append(B(oval(36, 19, 22, 21, 0, 14, .06), fill='#a8692e', edge='#6b3f16', w=2 * k, **a))
    it += [B([(27, 29), (28, 37), (35, 32)], fill=c, edge=e, w=1.6 * k, **a), B([(41, 32), (47, 37), (47, 28)], fill=c, edge=e, w=1.6 * k, **a), B([(22, 18), (26, 29), (38, 33), (49, 28), (53, 18), (48, 9), (36, 6), (26, 9)], fill=c, edge=e, w=2 * k, **a), B([(38, 15), (46, 17), (53, 15), (48, 9), (40, 8)], fill='#fdf3dc', edge=None, **a), B([(46, 18), (50, 18), (48.5, 15)], fill='#7a3b35', edge=None, **a)]
    if stripes: it += [L(p, edge='#3a2410', w=2.3 * k, **a) for p in ([(-30, 14), (-28, 5)], [(-20, 13), (-19, 2)], [(-10, 12), (-10, 3)], [(1, 13), (0, 2)], [(11, 15), (9, 4)], [(36, 32), (36, 26)], [(42, 31), (41, 26)], [(25, 21), (30, 21)], [(-33, -11), (-27, -12)], [(13, -11), (19, -12)])]
    return it + [B(oval(u, 22, 1.8, 2, 0, 6), fill='#1f2937', **a) for u in (35, 46)]
def whale(x, y, k=1.0, flip=False):
    a = dict(x=x, y=y, k=k, flip=flip)
    return [B([(-36, 2), (-50, 20), (-60, 21), (-52, 9), (-60, -2), (-48, 2)], fill='#6f8fb5', edge='#33517a', w=1.9 * k, **a), B([(52, 4), (44, 18), (20, 24), (-6, 19), (-34, 7), (-44, 4), (-34, -2), (-6, -11), (24, -16), (46, -10)], fill='#6f8fb5', edge='#33517a', w=2.1 * k, **a), B([(51, 1), (34, -2), (8, -7), (-6, -11), (24, -16), (46, -10)], fill='#dfe9f5', edge=None, **a), *[L([(44 - i * 9, -3 - i * 1.3), (30 - i * 8, -7 - i * 1.3)], edge='#8aa5c6', w=1.2 * k, **a) for i in range(4)], B([(18, -4), (6, -20), (0, -20), (8, -4)], fill='#5d7ca3', edge='#33517a', w=1.6 * k, **a), B(oval(36, 5, 2, 2, 0, 6), fill='#1f2937', **a), L([(20, 25), (19, 35), (11, 41)], edge='#7fb2dd', w=2 * k, **a), L([(20, 25), (22, 35), (30, 41)], edge='#7fb2dd', w=2 * k, **a)]
def shark(x, y, k=1.0, flip=False):
    a = dict(x=x, y=y, k=k, flip=flip)
    return [B([(-38, 2), (-60, 23), (-53, 3), (-58, -11), (-44, -2)], fill='#a5b2c2', edge='#4b5b70', w=1.9 * k, **a), B([(2, 13), (-4, 31), (-10, 30), (-12, 11)], fill='#a5b2c2', edge='#4b5b70', w=1.8 * k, **a), B([(56, 4), (40, 11), (14, 15), (-14, 11), (-42, 3), (-42, -2), (-14, -7), (14, -9), (38, -6)], fill='#a5b2c2', edge='#4b5b70', w=2 * k, **a), B([(50, 2), (38, -6), (14, -9), (-14, -7), (10, -3), (34, 0)], fill='#eef2f6', edge=None, **a), B([(14, -6), (0, -22), (-5, -21), (2, -7)], fill='#94a2b4', edge='#4b5b70', w=1.6 * k, **a), *[L([(22 - i * 4, 6), (20 - i * 4, -3)], edge='#4b5b70', w=1.3 * k, **a) for i in range(5)], B(oval(42, 5.5, 1.8, 1.8, 0, 6), fill='#1f2937', **a), L([(46, -2.5), (38, -2.5)], edge='#4b5b70', w=1.4 * k, **a)]
def bat_(x, y, k=1.0):
    it = [B([(s * 5, 6), (s * 20, 20), (s * 44, 24), (s * 56, 10), (s * 50, 2), (s * 44, 6), (s * 36, -6), (s * 28, 2), (s * 18, -9), (s * 6, -6)], x, y, 0, k, '#8f7a9a', '#4b3a5c', 1.9 * k) for s in (-1, 1)] + [L([(s * 20, 19), (s * a, b)], x, y, 0, k, '#4b3a5c', 1.3 * k) for s in (-1, 1) for a, b in ((44, 5), (29, 1), (19, -7))]
    return it + [B(oval(0, -1, 8, 13, 0, 10), x, y, 0, k, '#6f5a7c', '#4b3a5c', 1.8 * k), *[B([(s * 2, 17), (s * 8, 27), (s * 9, 15)], x, y, 0, k, '#6f5a7c', '#4b3a5c', 1.5 * k) for s in (-1, 1)], B(oval(0, 13, 8, 7, 0, 9), x, y, 0, k, '#6f5a7c', '#4b3a5c', 1.7 * k), *[B(oval(s * 3, 14, 1.4, 1.4, 0, 5), x, y, 0, k, '#fffdf2') for s in (-1, 1)]]
def snake(x, y, k=1.0, flip=False):
    a = dict(x=x, y=y, k=k, flip=flip); P = [(-54, -8), (-44, 2), (-30, -2), (-20, -12), (-6, -10), (4, 2), (18, 3), (26, -7), (38, -6), (44, 6), (42, 18)]
    return [L(P, edge='#4b5a22', w=9.5 * k, **a), L(P, edge='#a5b55a', w=6.4 * k, **a), B([(38, 16), (38, 26), (44, 32), (52, 31), (54, 26), (48, 18)], fill='#a5b55a', edge='#4b5a22', w=1.8 * k, **a), L([(54, 27), (62, 28), (66, 31)], edge='#c0455a', w=1.3 * k, **a), B(oval(47, 27.5, 1.7, 1.7, 0, 6), fill='#1f2937', **a), *[L([(u, v + 1.6), (u + 3, v - 1.6)], edge='#6b7a2c', w=1.6 * k, **a) for u, v in ((-45, 0), (-34, 0), (-21, -11), (-8, -11), (6, 2), (17, 3), (30, -7))]]
def robin(x, y, k=1.0, flip=False, back='#8a6440', breast='#e07a3a', belly='#f3ece0', vent=None):
    """A songbird: Indian, European and American robin differ only in their colours here."""
    a = dict(x=x, y=y, k=k, flip=flip); e = '#3a2a1a'
    it = [L([(u, -14), (u + 1, -26), (u + 8, -27)], edge='#6b5a4a', w=1.9 * k, **a) for u in (3, 11)] + [B([(-20, 2), (-44, 8), (-50, 4), (-44, -1), (-18, -7)], fill=back, edge=e, w=1.7 * k, **a), B([(-24, 0), (-10, 11), (8, 18), (14, 29), (26, 32), (35, 25), (34, 14), (31, 0), (17, -13), (-6, -14), (-21, -8)], fill=belly, edge=e, w=2 * k, **a)]
    it += [B([(34, 20), (35, 12), (31, 0), (20, -8), (12, -4), (14, 8), (20, 19), (28, 22)], fill=breast, edge=None, **a), B([(34, 25), (26, 32), (14, 29), (8, 18), (-10, 11), (-24, 0), (-14, 2), (4, 6), (15, 14), (22, 22), (30, 22)], fill=back, edge=None, **a)]
    if vent: it.append(B([(-20, -8), (-6, -13), (4, -14), (-4, -8), (-16, -4)], fill=vent, edge=None, **a))
    return it + [B([(6, 9), (-6, 10), (-24, 2), (-32, -3), (-12, -5), (4, -2)], fill=back, edge=e, w=1.6 * k, **a), B([(34, 25), (44, 21), (34, 19)], fill='#4b4038', edge=e, w=1.2 * k, **a), B(oval(27, 24.5, 1.9, 1.9, 0, 6), fill='#111827', **a)]
def platypus(x, y, k=1.0):
    a = dict(x=x, y=y, k=k); e = '#4a2f18'
    return [B([(-34, -4), (-60, -2), (-66, -10), (-56, -16), (-32, -12)], fill='#8a5f3a', edge=e, w=2 * k, **a), B([(-38, -6), (-26, 10), (-2, 17), (22, 14), (38, 6), (42, -4), (32, -13), (4, -17), (-26, -15)], fill='#a9774a', edge=e, w=2.2 * k, **a), B([(38, 5), (52, 3), (66, 0), (68, -5), (54, -8), (40, -7)], fill='#4b5563', edge='#1f2937', w=2 * k, **a), B(oval(61, -.5, 1.6, 1.2, 0, 5), fill='#cbd5e1', **a), B(oval(32, 4, 2, 2, 0, 6), fill='#111827', **a),
            *[B([(u, -12), (u - 4, -20), (u - 10, -27), (u, -25), (u + 8, -28), (u + 7, -20), (u + 8, -12)], fill='#8a5f3a', edge=e, w=1.7 * k, **a) for u in (20, -18)], *[L([(u, v), (u - 6, v - 2)], edge='#7a5230', w=1.3 * k, **a) for u, v in ((-10, 8), (4, 10), (16, 6), (-18, 1), (-4, 1), (10, -1), (22, -3), (-10, -7), (6, -9))]]
