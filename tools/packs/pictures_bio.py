"""The pictures of the biology lessons: openings, equipment, exit questions, puzzles (see pictures.py)."""
from math import cos, pi, sin
from draw import P, ar, box, circ, dim, dot, gl, ic, ln, sw, tx
from pictures import pic
from bio import *

# ---------- C2 Inside the cell ----------
def pickle(x, y, k=1.0):
    """A jar of lemon pickle."""
    out = [blob(roundbox(x, y, 62 * k, 66 * k, 9), '#f3c65a', '#8a6a24', 2.6), blob(roundbox(x + 5 * k, y + 66 * k, 52 * k, 12 * k, 4), '#b5443f', '#7c2a27', 2)]
    for a, b, r in ((16, 16, 20), (40, 14, -30), (27, 34, 60), (47, 38, 10), (14, 46, -20), (34, 53, 30)): out += [blob(oval(x + a * k, y + b * k, 10 * k, 5.5 * k, r), '#e3a51e', '#9c6c10', 1.6)]
    return out
def face(x, y, k=1.0):
    """A head seen from the side, facing left, with the gland in the cheek."""
    p = [(30, 2), (26, 26), (8, 24), (0, 32), (3, 40), (-3, 45), (2, 50), (-9, 58), (1, 72), (4, 92), (26, 108), (54, 106), (72, 86), (72, 58), (60, 38), (62, 2)]
    return [blob([(x + a * k, y + b * k) for a, b in p], '#f0c29b', '#9c6a42', 2.4), blob([(x + a * k, y + b * k) for a, b in ((4, 94), (22, 112), (56, 112), (78, 90), (76, 58), (62, 50), (56, 72), (44, 88), (20, 92))], '#3a2f3f'), blob([(x + 3 * k, y + 45 * k), (x + 14 * k, y + 45 * k)], edge='#8a3b35', w=2, open=True), circ(x + 12 * k, y + 72 * k, 2.6, 5),
            blob(oval(x + 42 * k, y + 50 * k, 9 * k, 6 * k, 30), '#d98ab0', '#a8436f', 2)]
GX = face(112, 8, 1.06)
pic('bio-g9-c2',
  scene=P(152, [gl(0, 210, 8), *pickle(14, 11), *[blob([(84 + 6 * i, 34 + 16 * i), (92 + 6 * i, 40 + 16 * i), (88 + 6 * i, 48 + 16 * i), (96 + 6 * i, 54 + 16 * i)], edge='#c98a1e', w=2, open=True) for i in range(2)], *GX,
                ln([[166, 64], [222, 118]], 2, 1.6), ln([[162, 54], [224, 30]], 2, 1.6), blob(oval(276, 76, 58, 52, 0, 12, .03, 2), ACYT, ACYTE, 3), *nucleus(254, 84, 17), *golgi(292, 62, 80, .8, ves=False), sac(313, 92, 7), sac(318, 74, 7), *[dot(342 + 7 * (i % 2), 64 + 13 * i, 2, 2.8) for i in range(3)],
                tx('lemon pickle', 46, 96), tx('a gland in the cheek', 150, 138), tx('one of its cells', 280, 138)],
    'A jar of lemon pickle, and a head seen from the side that smells it. In its cheek lies a salivary gland. One cell of the gland is drawn large: it has a nucleus, a Golgi body and vesicles, and small dots of protein have left it on the right.'),
  setup=P(176, [gl(0, 340, 26, 5), box(14, 30, 104, 40, 5, False), ln([[18, 34], [114, 34]], 2, 4), tx('no folds', 66, 78), dim(14, 16, 118, 16, 'length of the box', 0, -15), box(190, 30, 104, 40, 5, False),
                blob([(194, 34), (208, 34), (210, 64), (214, 64), (216, 34), (229, 34), (231, 64), (235, 64), (237, 34), (250, 34), (252, 64), (256, 64), (258, 34), (271, 34), (273, 64), (277, 64), (279, 34), (290, 34)], edge='#c9602a', w=3.4, open=True), tx('4 folds', 242, 78),
                ln([[14, 138], [110, 138]], 2, 4), ln([[134, 138], [338, 138]], 2, 4), ic('ruler', 62, 112, 96), ic('ruler', 236, 112, 204), tx('pulled straight and measured:', 62, 160, None, 'start'), ic('scissors', 306, 160, 26)],
    'Two small boxes of the same size, seen from the side. In the left one a strip of paper lies flat. In the right one the strip goes up and down in four folds. Pulled straight and measured with a ruler, the folded strip is more than twice as long.'),
  puzzle=P(146, [blob(oval(74, 74, 62, 54, 0, 12, .03, 3), ACYT, ACYTE, 3), *nucleus(56, 84, 18), blob(roundbox(100, 50, 40, 20, 10), MIT, MITE, 2.4), blob(oval(118, 60, 5, 5), edge=MITE, w=1.8), blob(roundbox(152, 96, 40, 20, 10), MIT, MITE, 2.4), blob(oval(170, 106, 5, 5), edge=MITE, w=1.8),
                 ar(150, 92, 138, 78, 4, 2), ar(200, 74, 226, 74, 4, 3), blob(oval(284, 74, 54, 54, 0, 12, .03, 5), ACYT, ACYTE, 3), *nucleus(268, 84, 18), *mito(302, 52, 20, 1.1), *mito(300, 102, -30, 1.1), *mito(262, 46, 60, .9), tx('a small guest', 150, 128), tx('long ago', 74, 2, 4), tx('today', 284, 2, 4)],
    'Long ago a large cell takes in a small one, which has a ring of DNA of its own. Today the cell is full of mitochondria.'))

# ---------- C3 Into and out of cells ----------
def tumbler(x, y, w, h, level=.8, fill='#dcecf9'): return [sw(x + 1, y + 1, w - 2, h * level, fill), ln([[x, y + h], [x, y], [x + w, y], [x + w, y + h]], 5, 2.8)]
def raisin(x, y, r, fat=False):
    if fat: return [blob(oval(x, y, r, r * .95, 0, 12), '#9a5a78', '#5b2c44', 2), blob([(x - r * .5, y + r * .4), (x - r * .2, y + r * .6)], edge='#d9a9bf', w=2.4, open=True)]
    return [blob([(x + r * (.72 if i % 2 else 1) * cos(i * pi / 7), y + r * .8 * (.72 if i % 2 else 1) * sin(i * pi / 7)) for i in range(14)], '#6b3a52', '#40202f', 2), blob([(x - r * .5, y), (x, y + r * .2), (x + r * .5, y - r * .1)], edge='#40202f', w=1.5, open=True)]
def slice_(x, y, r, rot=0): return [blob(oval(x, y, r, r * .8, rot, 12), '#dff0c4', '#4f8a3a', 3.4), *[blob(oval(x + r * .42 * cos(a), y + r * .34 * sin(a), 3, 1.8, 0, 6), '#f6fbe8', '#9dbb78', 1) for a in (0, 1.05, 2.1, 3.15, 4.2, 5.25)]]
def chip(x, y, w=44, bend=0): return blob([(x, y), (x + w * .5, y - bend), (x + w, y), (x + w, y + 9), (x + w * .5, y + 9 - bend), (x, y + 9)], '#f4e2a6', '#b0903f', 1.8)
pic('bio-g9-c3',
  scene=P(154, [gl(0, 340, 18, 5), *tumbler(14, 21, 56, 76), *raisin(42, 34, 9), ar(78, 56, 98, 56, 5, 2.5), *tumbler(106, 21, 56, 76), *raisin(134, 41, 17, True), blob(oval(256, 30, 74, 8, 0, 14), '#cfe6f7', '#7fb2dd', 1.6),
                *slice_(212, 44, 21), *slice_(256, 48, 22, 10), *slice_(300, 44, 21, -8), *[sw(x, y, 4, 4, '#aeb8c8') for x, y in ((206, 60), (214, 52), (222, 62), (248, 66), (258, 58), (266, 66), (292, 60), (302, 54), (308, 62), (236, 76), (280, 76), (256, 82), (226, 84), (296, 86))],
                tx('evening', 42, 106), tx('morning', 134, 106), tx('a raisin in water', 88, 130), tx('salt on cucumber', 256, 130), tx('a puddle', 256, 0, 5)],
    'In the evening a small wrinkled raisin lies in a glass of water. In the morning it is fat and round. Beside it slices of cucumber with salt on them lie in a puddle.'),
  setup=P(184, [gl(0, 340, 18, 5), *[z for i in range(5) for z in (*tumbler(8 + i * 54, 21, 44, 64), chip(12 + i * 54, 30, 36, 0 if i < 2 else i - 1), chip(12 + i * 54, 42, 36, 0 if i < 2 else i - 1), tx(f'{i} g', 30 + i * 54, 96))], tx('salt in 100 mL', 138, 114, 5), ic('scale', 306, 19, 58), chip(284, 53, 44), chip(284, 63, 44), tx('weigh them', 306, 104), tx('before', 306, 88, 5), ic('clock', 28, 134, 30), tx('one hour in the water, then dry them and weigh again', 50, 146, None, 'start', 12)],
    'Five glasses of water with 0, 1, 2, 3 and 4 grams of salt in 100 millilitres. Chips of potato lie in each. In the strong salt water the chips bend. On the right chips lie on a kitchen scale. A clock shows that they stay in the water for an hour.'),
  puzzle=P(150, [sw(0, 8, 166, 104, '#d9eef9'), sw(174, 8, 166, 104, '#a9cfe6'), ic('fish', 84, 42, 74, 2), ic('fish', 258, 42, 74, 1), *salt([(184 + 15 * i, 20 + (i * 37) % 84) for i in range(10)], 2.6), ar(18, 84, 46, 72, 1, 3), ar(150, 84, 124, 72, 1, 3), ar(226, 78, 200, 92, 1, 3), ar(290, 78, 316, 92, 1, 3),
                 tx('river: almost no salt', 84, 122), tx('sea: 3.5% salt', 258, 122), tx('water comes in', 84, 92, 1), tx('water goes out', 258, 94, 1)],
    'Two fish. Round the one in the river there is almost no salt, and arrows show water coming into it. Round the one in the sea there is a lot of salt, and arrows show water leaving it.'))

# ---------- C10 Flowers and pollination ----------
def hive(x, y, c): return [blob(roundbox(x, y, 34, 26, 4), c, '#7c5a2a', 2), blob(roundbox(x - 3, y + 26, 40, 7, 3), '#d9c9a4', '#7c5a2a', 1.8), ln([[x + 9, y + 6], [x + 25, y + 6]], 5, 3)]
def blossom(x, y, r=6): return [blob(oval(x + r * cos(a), y + r * sin(a), r * .75, r * .75, 0, 6), '#fbe3ea', '#d98aa4', 1) for a in (.3, 1.56, 2.8, 4.1, 5.3)] + [blob(oval(x, y, r * .45, r * .45, 0, 6), POL)]
def apple_tree(x, y, pts): return [blob([(x - 6, y), (x - 4, y + 34), (x - 14, y + 52), (x + 12, y + 52), (x + 4, y + 34), (x + 6, y)], '#a9794a', '#6f4a26', 2), blob(oval(x, y + 76, 50, 36, 0, 13, .07, 2), '#a8d08a', '#4f8f3a', 2.4)] + [z for p in pts for z in blossom(*p)]
def cut_parts(x, y):
    """A hibiscus laid out from the outside to the inside: sepals, petals, the tube of stamens, the pistil."""
    it = []
    for i in range(5): it.append(blob([(x + i * 11, y), (x - 5 + i * 11, y + 14), (x + i * 11, y + 28), (x + 5 + i * 11, y + 14)], SEP, SEPE, 1.6))
    for i in range(5): it.append(blob([(x + 76 + i * 20, y - 2), (x + 66 + i * 20, y + 24), (x + 76 + i * 20, y + 42), (x + 86 + i * 20, y + 24)], PET, PETE, 1.8))
    a = x + 196; it += [blob([(a, y), (a - 2, y + 44), (a + 2, y + 44), (a + 4, y)], '#f6d3dc', PETE, 1.6)] + [blob(oval(a + 1 + s * (7 + (i % 2) * 3), y + 12 + i * 8, 3, 2.4, 0, 6), POL, POLE, 1) for i in range(5) for s in (-1, 1)]
    b = x + 244; it += [blob(oval(b, y + 9, 8, 10, 0, 9), OVA, OVAE, 2), blob([(b, y + 19), (b, y + 42)], edge='#8cb86a', w=3, open=True)] + [blob(oval(b + d, y + 46 - abs(d) * .3, 2.6, 2.6, 0, 6), '#c9375f') for d in (-9, -4.5, 0, 4.5, 9)]
    return it
pic('bio-g9-c10',
  scene=P(176, [gl(0, 340, 14, 5), *apple_tree(74, 16, [(44, 86), (66, 110), (92, 104), (108, 84), (78, 82), (56, 68), (96, 66)]), *apple_tree(196, 16, [(166, 86), (188, 110), (214, 104), (230, 84), (200, 82), (178, 68), (218, 66)]), *hive(268, 17, '#8fb6e6'), *hive(302, 17, '#f0c45a'), *hive(285, 51, '#e59a8f'),
                *bee(254, 116, .8, True), *bee(136, 128, .8, True), *bee(286, 130, .7, True), tx('apple trees in flower', 134, 150), tx('hives for rent', 296, 92)],
    'Two apple trees in full flower. Beside them stand three coloured beehives, and bees fly from the hives to the flowers.'),
  setup=P(210, [*cut_parts(28, 140), tx('sepals', 50, 120), tx('petals', 144, 120), tx('stamens', 224, 120), tx('pistil', 284, 120), tx('first: a hibiscus, taken apart', 170, 194),
                gl(0, 340, 12, 5), *blossom(56, 44, 11), *blossom(92, 62, 11), *blossom(30, 66, 10), blob([(56, 32), (58, 14)], edge='#5c9a4a', w=3, open=True), blob([(92, 50), (84, 14)], edge='#5c9a4a', w=3, open=True), blob([(30, 55), (40, 14)], edge='#5c9a4a', w=3, open=True), *bee(122, 84, .8, True), ic('sitter', 250, 13, 46), ic('stopwatch', 306, 20, 28), tx('then: count for ten minutes', 148, 94, None, 'start'), dim(104, 24, 222, 24, 'about 1 m', 0, 8)],
    'At the top the parts of a hibiscus flower lie in order: five sepals, five petals, the tube with the stamens, and the pistil with its five stigmas. Below, a child sits about a metre away from some flowers and counts the visitors for ten minutes with a stopwatch.'),
  puzzle=P(168, [blob([(176, 158), (196, 150), (204, 128), (190, 120), (176, 132), (162, 120), (148, 128), (156, 150)], '#fdfcf4', '#8aa070', 2), blob(oval(176, 134, 9, 8, 0, 9), '#f2eec8', '#8aa070', 1.6), blob([(176, 126), (182, 92), (178, 52), (188, 16)], edge='#a9bf86', w=4.5, open=True), blob(oval(188, 18, 4, 6, -20, 8), '#f2cf63', '#b98b12', 1.4),
                 blob([(84, 128), (54, 158), (26, 150), (38, 128), (70, 120)], '#c9b190', '#7a5f3a', 2), blob([(84, 124), (62, 98), (40, 98), (52, 116), (70, 122)], '#b89c78', '#7a5f3a', 2), blob(oval(92, 126, 22, 9, 4, 10), '#9a7f5c', '#5f4727', 2), blob(oval(116, 129, 7, 6.5, 0, 8), '#9a7f5c', '#5f4727', 1.8), blob([(122, 131), (134, 138), (144, 130), (138, 122), (132, 130), (137, 134)], edge='#5f4727', w=1.8, open=True),
                 dim(224, 20, 224, 128, 'nearly 30 cm', 46, 0), tx('nectar', 170, 8, 5, 'end'), ic('moon', 300, 128, 30)],
    'At night a pale moth with a rolled-up tongue flies towards a white orchid. From the flower hangs a thin tube, nearly 30 centimetres long, with nectar at its very bottom.'))

# ---------- C1 Cells, the units of life ----------
def shuttle(x, y, k=1.0):
    it = [blob(turn([(-26, 34), (-9, 0), (9, 0), (26, 34), (13, 38), (0, 35), (-13, 38)], x, y, -24, k), '#fbfbf7', '#8a93a8', 1.8)] + [blob(turn([(u * .36, 2), (u, 34)], x, y, -24, k), edge='#b9c0cf', w=1.4, open=True) for u in (-14, -5, 5, 14)]
    return it + [blob(turn([(-10, 1), (10, 1), (11, -7), (6, -15), (-6, -15), (-11, -7)], x, y, -24, k), '#e5c79a', '#8a5a33', 2), blob(turn([(-10.5, -2), (10.5, -2)], x, y, -24, k), edge='#3f8f5f', w=3, open=True)]
CM_, cm = microscope(190, 12, .62)
pic('bio-g9-c1',
  scene=P(160, [gl(0, 340, 12, 5), *shuttle(52, 64, 1.25), ar(98, 74, 128, 74, 4, 2.5), *CM_, *cork(262, 50, 70, 70, 5, 4), ln([[196, 70], [262, 120]], 2, 1.4), ln([[196, 68], [262, 50]], 2, 1.4), tx('a shuttlecock', 52, 126), tx('a thin slice of its cork', 190, 158 - 4), tx('what he saw', 297, 128)],
    'A shuttlecock with its round head of cork. A thin slice of the cork lies under a microscope. Beside it stands what can be seen: rows of small empty boxes with thick walls.'),
  setup=P(190, [blob(oval(176, 104, 118, 74, 0, 14, .05, 3), '#fdeadd', ACYTE, 2.2), blob(oval(150, 112, 18, 14, 0, 9), NUC, NUCE, 1.8), blob(roundbox(206, 84, 92, 66, 8), WALLF, WALL, 2.6), blob(roundbox(212, 90, 80, 54, 7), CYT, CYTE, 1.4), blob(oval(280, 124, 9, 8, 0, 8), NUC, NUCE, 1.4), blob(oval(110, 76, 30, 26, 0, 11, .05, 2), '#f9d7c6', ACYTE, 2), blob(oval(112, 78, 9, 8, 0, 8), NUC, NUCE, 1.4), blob(oval(170, 62, 13, 13, 0, 11), '#ef8d90', '#b23a4c', 1.8), blob(roundbox(236, 52, 6, 3.6, 1.6), '#bfe3cd', '#3f8f6a', 1.2),
      ic('ruler', 92, 6, 150), ic('scissors', 312, 16, 34), tx('cheek cell', 176, 158), tx('leaf cell', 252, 72 - 2, None, None), tx('liver', 110, 42), tx('blood', 170, 40), tx('bacterium', 246, 38, None, 'start'), tx('all to one scale: 2 mm for 1 µm', 176, 186 - 2)],
    'Paper cells in one scale, laid on one another: a large cheek cell, on it a green leaf cell, a liver cell, a small round red blood cell, and a bacterium no larger than a grain of rice. A ruler and scissors lie beside them.'),
  puzzle=P(160, [gl(0, 340, 14, 5), blob([(0, 15), (36, 76), (70, 52), (110, 118), (158, 60), (196, 96), (240, 40), (262, 15)], '#c9d3e0', '#8795ab', 2), blob([(92, 92), (110, 118), (126, 98), (118, 90), (108, 97), (100, 90)], '#ffffff', None), blob([(112, 15), (128, 30), (176, 34), (226, 28), (240, 15)], '#e9dcc3', '#a98f5f', 2), blob([(134, 24), (150, 29), (180, 30), (210, 27), (222, 21), (180, 18)], '#8fd0e6', '#3f8fb5', 1.6)]
      + [blob([(a, 36), (a - 7, 52), (a + 6, 68), (a - 3, 88), (a + 8, 104)], edge='#a9b9cc', w=3, open=True) for a in (152, 178, 204)] + [blob(oval(a, b, 3.2, 3.2, 0, 6), '#ffffff', '#3f8fb5', 1) for a, b in ((164, 25), (186, 24), (199, 26))] + [ic('person', 292, 15, 20), tx('a hot spring in the Puga Valley', 176, -4), tx('the first cell?', 272, 104)],
    'A hot spring steams in a bare valley, with snowy mountains behind it. A pale crust of minerals has grown round the pool. A person stands beside it.'))

# ---------- T1 Slides, drawings and sizes ----------
def big(_, x, y, s, c=5):
    """The letter h drawn as lines, so that it can have any height."""
    return [ln([[round(x + s * a, 1), round(y + s * b, 1)] for a, b in q], c, max(1.6, s * .1)) for q in (((-.22, 0), (-.22, 1)), ((-.22, .34), (-.16, .45), (-.06, .54), (.06, .56), (.16, .51), (.22, .4), (.24, .26), (.24, 0)))]
def viewof(x, y, r, items, c=5): return items + [circ(x, y, r, c, False, w=4)]
def inside(x, y, r, cols, rows, fill, edge, nuc):
    """Onion skin in a round window: lines cut off at the circle."""
    it = [blob(oval(x, y, r, r, 0, 18), fill, None)]; ch = 2 * r / rows; cw = 2 * r / cols
    for j in range(rows + 1):
        yy = y - r + j * ch; h = max(0, r * r - (yy - y) ** 2) ** .5
        if h > 2: it.append(blob([(x - h, yy), (x + h, yy)], edge=edge, w=1.5, open=True))
        for i in range(-1, cols + 1):
            xx = x - r + i * cw + (cw * .45 if j % 2 else 0)
            if j < rows and all((xx - x) ** 2 + (v - y) ** 2 < r * r for v in (yy, yy + ch)): it.append(blob([(xx, yy), (xx, yy + ch)], edge=edge, w=1.5, open=True))
            if nuc and (xx + cw * .6 - x) ** 2 + (yy + ch * .5 - y) ** 2 < (r - 5) ** 2: it.append(blob(oval(xx + cw * .6, yy + ch * .5, 2.8, 2.4, 0, 6), nuc))
    return it
ONIONB = lambda x, y, r: [blob([(x - r * .2, y + r * 1.25), (x - r * .25, y + r * .9), (x - r, y + r * .2), (x - r * .85, y - r * .6), (x, y - r * .85), (x + r * .85, y - r * .6), (x + r, y + r * .2), (x + r * .25, y + r * .9), (x + r * .2, y + r * 1.25)], '#e9b7c9', '#a0507c', 2.2), blob([(x - r * .15, y + r), (x - r * .55, y + r * .1), (x - r * .3, y - r * .78)], edge='#c983a3', w=1.6, open=True), blob([(x + r * .15, y + r), (x + r * .55, y + r * .1), (x + r * .3, y - r * .78)], edge='#c983a3', w=1.6, open=True)]
pic('bio-g9-t1',
  scene=P(158, [*ONIONB(40, 84, 30), *viewof(128, 90, 40, [blob(oval(128, 90, 40, 40, 0, 16), '#3a3348', None)]), *viewof(218, 90, 40, inside(218, 90, 40, 2, 5, '#fbfbf9', '#d8d3da', None)), *viewof(308, 90, 40, inside(308, 90, 40, 2, 5, STAIN, STAINE, NUCS)), tx('an onion', 40, 26), tx('all of it', 128, 26), tx('a thin skin', 218, 26), tx('skin and dye', 308, 26), tx('what the microscope shows', 218, 146)],
    'An onion, and three round views through a microscope. With the whole onion there is only darkness. With a thin skin there are pale lines. With a thin skin and a red dye there are clear cells with dark nuclei.'),
  setup=P(150, [box(40, 24, 200, 72, 5, False), *[z for a, s in ((66, 11), (90, 15), (118, 20)) for z in big('h', a, 44, s)], *big('h', 212, 42, 34), blob(roundbox(52, 32, 180, 56, 6), edge='#8fb0d8', w=1.6), blob(oval(166, 50, 24, 22, 0, 12), '#cfe6f8', '#5b93c4', 2), blob([(154, 60), (162, 66), (172, 66)], edge='#ffffff', w=3, open=True), *big('h', 166, 38, 34, 1), ic('ruler', 282, 60, 78, rot=90, mid=True), blob([(196, 132), (182, 92), (178, 84)], edge='#8a93a8', w=5, open=True), tx('clear film', 74, 104, 1), tx('a drop over one letter', 140, 4), tx('a straw', 208, 130, None, 'start')],
    'A sheet of paper with the letter h in five sizes, covered with clear film. A round drop of water lies over one of them, and the letter looks larger through it. A straw has just let the drop fall. A ruler stands beside it.'),
  puzzle=P(134, [blob(roundbox(20, 66, 220, 14, 4), '#f0c45a', '#8a6508', 1.8), blob([(240, 67), (262, 73), (240, 79)], '#f3dfc0', '#8a6508', 1.6), *[blob([(a, 60), (a + 5, 86)], edge='#b8692d', w=3.4, open=True) for a in range(56, 196, 7)], dim(56, 50, 200, 50, '', 0, 0), tx('20 turns: 4 mm', 128, 30, 3), *viewof(314, 78, 36, [blob(oval(314, 78, 36, 36, 0, 16), STAIN, None), blob(roundbox(290, 82, 46, 15, 3), None, STAINE, 1.8), blob(oval(322, 90, 3.4, 3, 0, 6), NUCS), blob([(296, 48), (304, 108)], edge='#b8692d', w=7, open=True)]), tx('the same wire', 314, 24), tx('wire on a pencil', 128, 104)],
    'Thin copper wire is wound round a pencil, turn beside turn. Twenty turns are 4 millimetres long. In a round view through a microscope a piece of the same wire lies beside a cell.'))

# ---------- A1 The light microscope ----------
def leeu(x, y, k=1.0):
    """Leeuwenhoek's microscope: a small brass plate with one tiny lens, and a screw with a point for the object."""
    q = lambda pts: [(x + k * a, y + k * b) for a, b in pts]
    return [blob(q([(-17, -36), (17, -36), (19, 18), (12, 36), (-12, 36), (-19, 18)]), '#d9a441', '#8a6508', 2), blob(q(oval(0, 14, 4.2, 4.2, 0, 9)), '#dff1fb', '#33415c', 1.8), blob(q([(0, -66), (0, 2)]), edge='#8a6508', w=4, open=True), blob(q([(0, 2), (0, 11)]), edge='#33415c', w=2, open=True), blob(q([(-9, -66), (9, -66)]), edge='#8a6508', w=5, open=True)]
OM_, om = microscope(262, 12, .62)
def phone(x, y, w=150): return [blob(roundbox(x, y, w, 11, 4), '#33415c', '#1d2942', 1.6), blob(roundbox(x + 8, y + 9.5, w - 16, 2.4, 1), '#8fb6e6', None)]
pic('bio-g9-a1',
  scene=P(168, [gl(0, 340, 12, 5), *leeu(66, 82, 1.0), *OM_, tx('one tiny lens, 1675', 72, 128), tx('270 times, and sharp', 72, 146, 3), tx('two lenses', 262, 158 - 2), ln([[72, 96], [104, 100]], 5, 1.4), tx('lens', 108, 95, None, 'start')],
    "On the left Leeuwenhoek's microscope: a small brass plate with a lens as large as a pinhead, and a screw that holds the object in front of it. On the right a microscope of today with two sets of lenses."),
  setup=P(92, [gl(0, 340, 12, 5), *[blob(roundbox(70 + a, 14 + 4.4 * i, 34, 4, 1.5), '#e6c27a', '#8a6508', 1) for a in (0, 130) for i in range(6)], *phone(78, 41, 150), blob([(146, 41), (149, 34.5), (153, 33), (157, 34.5), (160, 41)], '#a9d3f3', '#3f8fdc', 1.6), blob(roundbox(114, 13, 78, 3, 1), '#ffffff', '#8a93a8', 1.2), *[ln([[126 + 9 * i, 16.5], [126 + 9 * i, 20]], 5, 1.4) for i in range(7)], tx('phone, screen up, camera down', 152, 64), tx('coins', 52, 22, None, 'end'), tx('drop', 165, 25, 1, 'start'), tx('fine marks on paper', 153, -10)],
    'A phone lies on two equal piles of coins, with its screen up and the camera on its back facing down. A tiny drop of water hangs on the lens. Under it lies a strip of paper with fine marks.'),
  puzzle=P(160, [blob(roundbox(16, 40, 140, 14, 3), GLASS, GLASSE, 2), blob(roundbox(186, 40, 140, 14, 3), GLASS, GLASSE, 2), blob([(54, 96), (118, 96), (110, 142), (62, 142)], '#c9d3e6', METALE, 2), blob([(66, 97), (86, 88), (106, 97)], '#dff1fb', GLASSE, 1.8), blob([(224, 76), (288, 76), (280, 142), (232, 142)], '#c9d3e6', METALE, 2), blob([(236, 77), (256, 68), (276, 77)], '#dff1fb', GLASSE, 1.8), blob([(220, 54), (226, 68), (234, 76), (278, 76), (286, 68), (292, 54)], '#f4dc8a', '#b98b12', 1.6),
      dot(86, 38, 2, 4), dot(256, 38, 2, 4), *[ln([[86, 38], [86 + a, 54], [86 + b, 92]], 2, 1.6) for a, b in ((-6, -16), (6, 16))], *[ln([[86, 38], [86 + a, 54], [86 + b, 72]], 2, 1.6) for a, b in ((-16, -58), (16, 58))], *[ln([[256, 38], [256 + a, 76]], 2, 1.6) for a in (-18, -7, 7, 18)], tx('air', 130, 74), tx('oil', 302, 62), tx('much light is lost', 86, 14), tx('nearly all of it arrives', 256, 14)],
    'Two strong lenses above a slide. On the left there is air between glass and lens: rays that leave the glass at a slant are bent outwards and miss the lens. On the right a drop of oil fills the gap, and the rays go straight on into the lens.'))

# ---------- C4 How cells divide ----------
def skincut(x, y, n):
    """A row of skin cells with a cut in it: day 1 open, day 4 half closed, day 8 whole."""
    it = []; W = 92; cols = 8; cw = W / cols
    for r in range(4):
        for c in range(cols):
            cx, cy = x - W / 2 + cw * (c + .5), y + 30 - r * 15; gap = {0: 1.9 - r * .35, 1: .95 - r * .3, 2: -1}[n]; off = abs(c - (cols - 1) / 2)
            if off < gap: continue
            new = n and off < 1.9 - r * .35; it.append(blob(roundbox(cx - cw / 2 + .6, cy - 7, cw - 1.2, 13.6, 4), '#f6b79c' if new else '#fbe3d8', '#c9805f', 1.3)); it.append(blob(oval(cx, cy, 2.1, 2.1, 0, 6), '#8b5bbd'))
    return it
def onionglass(x, y):
    return [blob([(x - 29, y + 51), (x - 28, y + 40), (x - 26, y + 14), (x - 25, y + 3), (x - 14, y + 2), (x + 14, y + 2), (x + 25, y + 3), (x + 26, y + 14), (x + 28, y + 40), (x + 29, y + 51), (x + 15, y + 51), (x - 15, y + 51)], '#cfe6f8', None), ln([[x - 31, y + 62], [x - 26, y], [x + 26, y], [x + 31, y + 62]], 1, 2.6), *[blob([(x + a, y + 52), (x + a * 1.2 + b, y + 52 - l * .5), (x + a * 1.35, y + 52 - l)], edge='#a8926a', w=2.6, open=True) for a, b, l in ((-12, -2, 24), (-4, 2, 38), (5, -2, 30), (13, 2, 20))],
            blob([(x - 4, y + 112), (x - 7, y + 100), (x - 33, y + 82), (x - 34, y + 64), (x - 14, y + 51), (x + 14, y + 51), (x + 34, y + 64), (x + 33, y + 82), (x + 7, y + 100), (x + 4, y + 112)], '#e9b7c9', '#a0507c', 2.2), blob([(x - 5, y + 100), (x - 19, y + 74), (x - 8, y + 53)], edge='#c983a3', w=1.6, open=True), blob([(x + 5, y + 100), (x + 19, y + 74), (x + 8, y + 53)], edge='#c983a3', w=1.6, open=True)]
def eggball(x, y, r, n):
    pts = {1: [(0, 0)], 2: [(-.5, 0), (.5, 0)], 4: [(-.45, .45), (.45, .45), (-.45, -.45), (.45, -.45)]}[n]; q = {1: .95, 2: .58, 4: .5}[n]
    return [blob(oval(x, y, r * 1.2, r * 1.2, 0, 14), '#eef3fb', '#9db4d6', 1.6)] + [z for a, b in pts for z in (blob(oval(x + a * r, y + b * r, r * q, r * q, 0, 11), '#fbe3d8', '#c9805f', 1.8), blob(oval(x + a * r, y + b * r, r * q * .3, r * q * .3, 0, 7), '#8b5bbd'))]
pic('bio-g9-c4',
  scene=P(134, [*skincut(58, 72, 0), *skincut(170, 72, 1), *skincut(282, 72, 2), ar(108, 78, 120, 78, 5, 2.2), ar(220, 78, 232, 78, 5, 2.2), tx('day 1: a cut', 58, 26), tx('day 4: new cells', 170, 26), tx('day 8: closed', 282, 26), tx('skin, seen from the side', 170, 118)],
    'Skin seen from the side, as rows of cells. On day 1 a cut goes through the rows. On day 4 darker new cells fill the lower part of the gap. On day 8 the gap is closed.'),
  setup=P(150, [gl(0, 300, 18, 5), *onionglass(110, 20), ic('ruler', 190, 50, 64, rot=90, mid=True), tx('roots', 46, 46, 1), ln([[62, 50], [90, 52]], 1, 1.4), tx('a ruler with mm', 216, 46, None, 'start')],
    'A small onion sits on a glass of water, so that only its bottom is wet. White roots grow down into the water. Beside the glass stands a ruler with millimetres.'),
  puzzle=P(160, [*eggball(40, 84, 24, 1), *eggball(118, 84, 24, 4), *eggball(214, 122, 20, 2), *eggball(214, 46, 20, 2), ar(72, 84, 86, 84, 5, 2.2), ar(150, 94, 184, 114, 5, 2.2), ar(150, 74, 184, 54, 5, 2.2), ar(242, 122, 268, 122, 5, 2.2), ar(242, 46, 268, 46, 5, 2.2), ic('person', 292, 122, 28, mid=True), ic('person', 292, 46, 28, mid=True), tx('one cell', 40, 34), tx('a few days old', 118, 34), tx('the ball falls in two', 130, 138)],
    'One fertilised egg divides into a small ball of cells. The ball falls into two parts, and each part goes on by itself. In the end there are two children.'))

# ---------- A2 Seeing smaller still ----------
def tiles(x, y, n, s, rows):
    """A face as square tiles: n by n, with a letter for each shade."""
    C = {'.': '#e8edf5', 'h': '#4a3728', 's': '#e7b08a', 'e': '#3a2a22', 'm': '#b9574a', 't': '#7f9ae8', 'p': '#e5c04a', 'q': '#eaa0c0'}; k = s / n
    return [blob([(x + k * c, y + s - k * r), (x + k * c + k / 2, y + s - k * r), (x + k * (c + 1), y + s - k * r), (x + k * (c + 1), y + s - k * (r + .5)), (x + k * (c + 1), y + s - k * (r + 1)), (x + k * (c + .5), y + s - k * (r + 1)), (x + k * c, y + s - k * (r + 1)), (x + k * c, y + s - k * (r + .5))], C[ch]) for r, row in enumerate(rows) for c, ch in enumerate(row)]
pic('bio-g9-a2',
  scene=P(142, [box(12, 40, 84, 84, 5, False), *[z for i, (a, b) in enumerate([(c * 15 + 24, r * 19 + 58) for r in range(3) for c in range(5)]) for z in (blob(oval(a, b, 5, 6, 0, 8), '#e7b08a'), blob([(a - 7, b - 13), (a - 5, b - 7), (a + 5, b - 7), (a + 7, b - 13)], ['#7f9ae8', '#d98ab0', '#7bbf9a', '#e0b25a'][i * 7 % 4]), blob([(a - 5, b + 2), (a, b + 7), (a + 5, b + 2)], '#4a3728'))], circ(84, 96, 9, 2, False, w=2.4), ar(100, 82, 122, 82, 5, 2.2),
      blob(oval(168, 80, 27, 33, 0, 12), '#e7b08a'), blob([(140, 88), (146, 112), (168, 120), (190, 112), (196, 88), (182, 100), (154, 100)], '#4a3728'), blob(oval(158, 84, 3, 2.4, 0, 7), '#3a2a22'), blob(oval(178, 84, 3, 2.4, 0, 7), '#3a2a22'), blob([(158, 64), (168, 60), (178, 64)], edge='#b9574a', w=3, open=True), box(126, 40, 84, 84, 2, False), ar(214, 82, 236, 82, 5, 2.2),
      *tiles(240, 40, 6, 84, ['.hhhh.', 'hssssh', 'sesses', '.ssss.', '.smms.', 'ttsstt']), box(240, 40, 84, 84, 2, False), tx('the class', 54, 20), tx('larger', 168, 20), tx('larger still: only tiles', 272, 20)],
    'A photo of a school class with fifteen children. One face in the last row is enlarged, and can be recognised. Enlarged still more, it is nothing but a few coloured square tiles.'),
  setup=P(140, [gl(0, 340, 12, 5), ic('person', 44, 12, 62), blob(roundbox(302, 12, 12, 112, 2), '#dfe3ea', '#8d97a8', 1.6), blob(roundbox(292, 64, 9, 32, 1.5), '#ffffff', '#33415c', 1.6), ln([[62, 80], [290, 80]], 1, 1.4, dash=True), ar(66, 46, 108, 46, 3, 2.6), dim(58, 30, 290, 30, '', 0, 0), tx('distance', 246, 35, 3), tx('walk slowly', 112, 51, 3, 'start'), circ(200, 104, 25, 5), dot(194, 104, 5, 4), dot(206, 104, 5, 4), ln([[225, 102], [292, 84]], 5, 1.2), tx('two dots, or one?', 166, 112, None, 'end')],
    'A child stands at one end of a corridor and looks with one eye at a card on the wall. In a circle the card is shown enlarged, with two dots close together. The child walks slowly towards it.'),
  puzzle=P(150, [*[z for k in range(6) for z in (blob([(70 + 10 * a, 92 + 10 * b), (70 + 36 * a - 15 * b, 92 + 36 * b + 15 * a), (70 + 53 * a, 92 + 53 * b), (70 + 36 * a + 15 * b, 92 + 36 * b - 15 * a)], '#f3a6c4', '#c2487d', 1.6) for a, b in [((1, 0), (.5, .87), (-.5, .87), (-1, 0), (-.5, -.87), (.5, -.87))[k]])], blob(oval(70, 92, 19, 19, 0, 12), '#f4c542', '#b98b12', 1.8), *[dot(70 + a, 92 + b, 5, 2) for a, b in ((-9, 6), (8, 8), (0, -2), (-6, -11), (10, -7))],
      *tiles(212, 40, 7, 104, ['.q...q.', '.qq.qq.', '.qpppq.', 'qqpppqq', '.qpppq.', '.qq.qq.', '.q...q.']), box(212, 40, 104, 104, 5, False), ar(136, 92, 198, 92, 5, 2.2), tx('what you see', 70, 14), tx('what a bee sees', 264, 14)],
    'A pink flower with six petals and a yellow middle, as you see it. Beside it the same flower as a bee might see it from the same distance: a few coloured square tiles.'))

# ---------- C5 How plants grow ----------
def tree(x, y, h, w, r, mark=None):
    """A mango tree: trunk h tall to the crown, crown of radius r; a heart carved at height `mark`, as wide as the trunk allows."""
    it = [blob([(x - w, y), (x - w * .8, y + h * .6), (x - w * .7, y + h), (x + w * .7, y + h), (x + w * .8, y + h * .6), (x + w, y)], '#a9774a', '#5c3a1e', 2)]
    it += [blob(oval(x + a * r, y + h + b * r, r * c, r * c * .8, 0, 11, .08, i + 2), '#86c26a', '#3f7f32', 2) for i, (a, b, c) in enumerate(((-.7, .25, .55), (.7, .25, .55), (0, .75, .7), (-.35, .5, .6), (.35, .5, .6)))]
    if mark: k = w * .62; m = y + mark; it += [blob([(x, m - 5), (x - k, m + 2), (x - k * .6, m + 6), (x, m + 3), (x + k * .6, m + 6), (x + k, m + 2)], '#ffe3e3', '#b23a4c', 1.6)]
    return it
def beanroot(x, y, l, marks, gap0=5):
    """A bean with its root hanging down l long; ink marks at the given distances from the tip."""
    return [blob(oval(x, y + 9, 16, 10, 12, 11), '#e9d7a8', '#8a6b2f', 2), blob([(x, y), (x + 1, y - l * .5), (x, y - l)], edge='#a58a4f', w=8, open=True), blob([(x, y), (x + 1, y - l * .5), (x, y - l + 1)], edge='#f4e6c6', w=5, open=True), *[ln([[x - 4.5, y - l + m], [x + 4.5, y - l + m]], 5, 1.8) for m in marks]]
pic('bio-g9-c5',
  scene=P(170, [gl(0, 340, 14, 5), *tree(74, 14, 34, 7, 20, 20), *tree(232, 14, 78, 14, 36), ln([[40, 34], [300, 34]], 2, 1.3, dash=True), ic('person', 130, 14, 26), tx('1.5 m', 20, 30, 2), tx('today: 4 m', 74, -4), tx('in 20 years: 12 m', 232, -4), ar(118, 84, 164, 84, 5, 2.4), tx('and the heart?', 302, 56, 2)],
    'A young mango tree, 4 metres tall, with a heart carved into its trunk at a height of 1.5 metres. Beside it a child. To the right the same tree in 20 years, 12 metres tall, with a thicker trunk. A dashed line marks the height of 1.5 metres. Where is the heart now?'),
  setup=P(150, [*beanroot(60, 116, 46, [5, 10, 15, 20, 25, 30, 35]), *beanroot(160, 116, 84, [17, 34, 46, 55, 61, 66, 71]), ar(92, 84, 122, 84, 5, 2.4), dim(182, 32, 182, 78, '', 0, 0), tx('near the tip', 190, 50, 2, 'start'), dim(182, 80, 182, 103, '', 0, 0), tx('farther up', 190, 88, 1, 'start'), tx('marks 1 mm apart', 60, 10), tx('a day later', 160, 10), ic('ruler', 300, 40, 70, rot=90, mid=True)],
    'A bean with a straight root and thin ink marks on it, one millimetre apart. Beside it the same bean a day later: the marks near the tip have moved far apart, and those farther up have not. A ruler stands beside them.'),
  puzzle=P(158, [*[z for x, rr, t, a in ((58, (52, 46, 40, 34, 28, 22, 16, 10), 'cold winters', 'one ring a year'), (174, (), 'warm and wet', 'hardly any ring'), (290, (52, 49, 41, 38, 27, 22, 20, 11), 'dry and wet years', 'narrow and wide')) for z in (blob(oval(x, 92, 54, 54, 0, 16, .012, 2), '#e9cfa0', '#8a5a34', 4), *[blob(oval(x, 92, r, r, 0, 16, .012, 2), None, '#a9814a', 1.6) for r in rr], tx(t, x, 20), tx(a, x, 2, 1))]],
    'Three slices of wood. The first, from a place with cold winters, has even rings. The second, from a place that is always warm and wet, has hardly any. The third has narrow and wide rings from dry and wet years.'))

# ---------- C6 Plant tissues ----------
def palm(x, y, h):
    return [blob([(x - 6, y), (x - 2, y + h * .5), (x + 3, y + h), (x + 9, y + h), (x + 5, y + h * .5), (x + 5, y)], '#b98b5e', '#6b4a22', 1.8), *[blob([(x + 6, y + h), (x + 6 + a * .6, y + h + b), (x + 6 + a, y + h + c)], edge='#3f7f32', w=6, open=True) for a, b, c in ((-34, 12, -4), (34, 12, -4), (-24, 24, 16), (24, 24, 16), (2, 20, 32))], *[blob(oval(x + 6 + a, y + h - 4 + b, 5, 5.6, 0, 8), '#8fae4a', '#4f6b1e', 1.4) for a, b in ((-6, 0), (5, -2), (0, 5))]]
pic('bio-g9-c6',
  scene=P(176, [gl(0, 340, 14, 5), *palm(70, 14, 110), ic('person', 118, 14, 15), dim(26, 14, 26, 124, '', 0, 0), tx('25 m', 20, 64, 3, 'end'), blob(roundbox(222, 15, 8, 43, 1), '#a9c4f5', None), ln([[221, 15], [221, 124]], 1, 2), ln([[231, 15], [231, 124]], 1, 2), blob(roundbox(208, 124, 38, 20, 4), '#8d97a8', '#33415c', 2), dim(252, 14, 252, 58, '', 0, 0), tx('10 m, no more', 260, 32, 1, 'start'), tx('the best pump', 228, 152), tx('a palm', 74, -4), ar(76, 30, 76, 94, 1, 2.6)],
    'A coconut palm 25 metres tall, with coconuts at its top and a person at its foot. An arrow shows that water climbs in it. Beside it stands a pipe just as tall with a pump at its top: the pump has lifted the water only 10 metres.'),
  setup=P(150, [blob([(62, 58), (66, 12), (134, 12), (138, 58)], edge='#3f6deb', w=2.6, open=True), blob(roundbox(67, 13, 66, 26, 2), '#d9646e'), *[z for i, x in enumerate((76, 88, 100, 112, 124)) for z in (blob([(x, 16), (x + (i - 2) * 2, 70), (x + (i - 2) * 5, 118)], edge='#8cbf5a', w=5, open=True), blob(oval(x + (i - 2) * 5, 124, 9, 6, 0, 8), '#7cc35e', '#3f7f32', 1.5))], tx('five equal stalks', 100, -6), ln([[214, 20], [214, 118]], 3, 8), ln([[214, 20], [214, 70]], 2, 4), dim(232, 20, 232, 70, '', 0, 0), tx('height', 240, 40, 2, 'start'), *[ln([[206, y], [222, y]], 5, 1.2) for y in (70, 82, 94, 106)], tx('cut from the top down', 228, -6), ic('stopwatch', 300, 80, 44, mid=True)],
    'Five equal stalks with leaves stand in a glass of red water. One has been taken out and cut across from the top down, until the colour is found. The height of the colour is measured from the lower end. A stopwatch shows the time.'),
  puzzle=P(168, [gl(0, 340, 14, 5), blob([(54, 14), (60, 90), (120, 90), (126, 14)], '#a9774a', '#5c3a1e', 2.4), blob([(74, 14), (76, 60), (90, 70), (104, 60), (106, 14)], '#3a2a1c', '#5c3a1e', 2), ic('person', 90, 15, 19), *[blob(oval(90 + a, 116 + b, 26, 20, 0, 10, .08, i), '#86c26a', '#3f7f32', 2) for i, (a, b) in enumerate(((-30, 0), (30, 0), (0, 14)))], *[blob(oval(90 + a, 110 + b, 4.5, 5.5, 0, 7), '#e08a1f', '#8a4b0a', 1.2) for a, b in ((-34, 2), (-8, 14), (18, 4), (36, 8))],
      blob([(236, 14), (238, 96), (260, 96), (262, 14)], '#a9774a', '#5c3a1e', 2.4), blob([(236.5, 46), (237, 58), (261, 58), (261.5, 46)], '#f0dcb4', '#a9814a', 1.6), *[blob(oval(249 + a, 116 + b, 22, 17, 0, 10, .1, i + 4), '#cdb07a', '#8a7434', 2) for i, (a, b) in enumerate(((-24, 0), (24, 0), (0, 14)))], *name('a ring without bark', 290, 74, (258, 52), 'middle'), tx('hollow, and green', 90, -6, 3), tx('dead after two years', 249, -6, 2)],
    'On the left an old tree whose trunk is hollow, so that a child can stand in it. Its crown is green and full of fruit. On the right a slim tree with a narrow ring of bark missing all round. Its leaves are brown.'))

# ---------- C7 Animal tissues ----------
def fist(x, y, k=1.0, flip=False):
    """A closed fist from the side."""
    f = -1 if flip else 1; q = lambda pts: [(x + f * k * a, y + k * b) for a, b in pts]
    return [blob(q([(-46, -12), (-14, -14), (2, -22), (26, -20), (34, -4), (32, 16), (20, 24), (-4, 24), (-16, 14), (-46, 12)]), '#e7b08a', '#8a5a34', 2.2), *[blob(q([(a, 22), (a + 3, 8), (a, -4)]), edge='#8a5a34', w=1.6, open=True) for a in (4, 14, 24)], blob(q([(-4, -14), (8, -8), (22, -8), (24, -15), (10, -19)]), '#dba07a', '#8a5a34', 1.8)]
def heart2(x, y, k=1.0):
    q = lambda pts: [(x + k * a, y + k * b) for a, b in pts]
    return [blob(q([(10, 26), (12, 44), (24, 46), (26, 34)]), None, '#3f6deb', 7, open=True), blob(q([(-4, 24), (-6, 46), (-22, 48), (-30, 40)]), None, '#b23a4c', 8, open=True), blob(q([(0, -38), (-26, -16), (-36, 8), (-24, 28), (-4, 26), (8, 30), (30, 24), (34, 2), (22, -20)]), '#e0655c', '#8f2f2b', 2.4), blob(q([(-2, 24), (-10, 2), (-2, -26)]), edge='#8f2f2b', w=1.8, open=True)]
pic('bio-g9-c7',
  scene=P(164, [*fist(74, 86, 1.0), *heart2(236, 82, .9), *[blob([(122, 88 + a), (130, 88 + a * 1.7)], edge='#c0455a', w=2.4, open=True) for a in (-18, 18)], ln([[120, 88], [132, 88]], 2, 2.4), *[blob([(284 + i * 7, 64 - i * 3), (290 + i * 8, 86), (284 + i * 7, 108 + i * 3)], edge='#c0455a', w=2.2, open=True) for i in range(2)], tx('one minute: tired', 74, 32, 2), tx('eighty years: never', 236, 24, 3), tx('your fist', 74, 146), tx('your heart', 236, 146)],
    'A clenched fist beside a beating heart. Under the fist stands: one minute, tired. Under the heart stands: eighty years, never.'),
  setup=P(140, [box(20, 26, 190, 10, 5, False), *fist(96, 58, .95), blob(oval(118, 62, 9, 9, 0, 9), '#7f9ae8', '#3f5aa8', 1.8), ic('stopwatch', 250, 74, 50, mid=True), blob(roundbox(290, 36, 46, 76, 3), None, '#8d97a8', 1.8), *[tx(t, 313, 93 - i * 21) for i, t in enumerate(('42', '38', '35'))], tx('squeeze and let go', 110, 4), tx('20 s each', 250, 30), tx('count', 313, 18)],
    'A hand lies on a table and squeezes a soft ball. A stopwatch shows rounds of 20 seconds. A helper writes the counts on paper: 42, 38, 35 and so on.'),
  puzzle=P(146, [blob(roundbox(206, 30, 118, 76, 8), '#cfe6f8', '#5b93c4', 2), *[blob(roundbox(a, b, 20, 18, 3), '#f2f9fe', '#9cc4e4', 1.5) for a, b in ((214, 84), (250, 92), (292, 88), (300, 36))], blob([(16, 78), (70, 84), (130, 78), (190, 72), (230, 74), (252, 76), (252, 54), (226, 52), (190, 54), (130, 46), (70, 42), (16, 48)], '#e7b08a', '#8a5a34', 2.2), *[blob([(250, 74 - i * 6), (276, 76 - i * 7), (290, 74 - i * 7), (290, 69.5 - i * 7), (274, 70 - i * 7), (250, 69 - i * 5)], '#e7b08a', '#8a5a34', 1.8) for i in range(4)],
      blob([(40, 62), (70, 74), (110, 70), (140, 63), (110, 56), (70, 52)], '#e0655c', '#8f2f2b', 1.8), blob([(138, 63), (200, 63), (262, 64)], edge='#fff6e0', w=4, open=True), blob([(138, 63), (200, 63), (262, 64)], edge='#c9a979', w=1.4, open=True), tx('warm muscle', 88, 92, 2), tx('long tendon', 170, 30), ln([[170, 42], [186, 61]], 5, 1.4), tx('ice-cold water', 264, 12, 1)],
    'A forearm with a hand in ice water. The muscle that moves the fingers sits in the forearm, outside the water. A long tendon leads from it to the fingers.'))

# ---------- C8 Bones, muscles and joints ----------
def ant(x, y, k=1.0):
    q = lambda pts: [(x + k * a, y + k * b) for a, b in pts]; C, E = '#8a4b2f', '#4a2413'
    return [*[blob(q([(a, 12), (a + d * .5, 20), (a + d, 0)]), edge=E, w=2.2, open=True) for a, d in ((-4, -14), (0, -2), (4, 12), (8, 20))], blob(q([(-34, 14), (-26, 24), (-12, 20), (-8, 12), (-14, 5), (-28, 6)]), C, E, 1.8), blob(q([(-8, 12), (0, 18), (10, 15), (12, 10), (4, 7), (-4, 8)]), C, E, 1.8), blob(q([(12, 12), (16, 20), (26, 19), (29, 12), (22, 7), (14, 8)]), C, E, 1.8), blob(q([(24, 18), (32, 28), (40, 26)]), edge=E, w=1.8, open=True), blob(oval(*q([(23, 14)])[0], 1.8 * k, 1.8 * k, 0, 6), '#ffffff')]
pic('bio-g9-c8',
  scene=P(168, [blob([(58, 150), (92, 150), (94, 104), (88, 66), (60, 62), (54, 104)], '#f0c9a8', '#a8693f', 2), blob([(58, 86), (110, 88), (196, 84), (198, 66), (110, 62), (62, 60)], '#f0c9a8', '#a8693f', 2), blob(oval(208, 75, 13, 12, 0, 10), '#f0c9a8', '#a8693f', 2), blob([(84, 140), (98, 122), (99, 108), (92, 88), (84, 104), (80, 124)], '#e0655c', '#8f2f2b', 2), blob([(92, 90), (98, 78)], edge='#fff6e0', w=4, open=True), blob([(200, 66), (192, 50), (190, 24), (206, 14), (222, 24), (222, 50), (214, 66)], '#e9d7a8', '#8a6b2f', 2.2), tx('5 kg', 180, 34, None, 'end'), ar(244, 62, 244, 20, 1, 3.6), tx('50 N', 252, 34, 1, 'start'), ar(122, 100, 122, 146, 2, 4.4), tx('how many newtons?', 132, 126, 2, 'start')],
    'A bent arm holds a bag of rice of 5 kilograms with the forearm level. The bag pulls down with 50 newtons. A red arrow at the muscle of the upper arm points up, with a question: how many newtons?'),
  setup=P(150, [blob([(34, 84), (118, 88), (118, 64), (34, 62)], '#f0c9a8', '#a8693f', 2), blob([(112, 88), (152, 130), (168, 116), (126, 66), (112, 64)], '#f0c9a8', '#a8693f', 2), blob(oval(118, 76, 15, 14, 0, 11), '#f0c9a8', '#a8693f', 2), blob([(118 + 46 * cos(t * pi / 180), 76 + 46 * sin(t * pi / 180)) for t in range(0, 181, 15)], edge='#3f6deb', w=2.2, open=True), *[ln([[round(118 + 46 * cos(t * pi / 180), 1), round(76 + 46 * sin(t * pi / 180), 1)], [round(118 + 40 * cos(t * pi / 180), 1), round(76 + 40 * sin(t * pi / 180), 1)]], 1, 1.3) for t in range(0, 181, 15)], ln([[36, 76], [118, 76], [162, 122]], 2, 3), dot(118, 76, 2, 4), tx('centre on the axis of the joint', 150, 36), ln([[118, 46], [118, 70]], 5, 1.3), tx('arms along', 186, 104, 2, 'start'), tx('the two bones', 186, 88, 2, 'start'), tx('read the angle', 70, 134, 1)],
    'An arm seen from the side with a large paper protractor. Its centre lies on the elbow. Two strips follow the upper arm and the forearm, and the angle between them is read.'),
  puzzle=P(146, [gl(0, 340, 14, 5), *ant(52, 14, 1.0), blob([(32, 42), (30, 74), (58, 80), (78, 70), (74, 44)], '#b9c0cc', '#5b6579', 2), tx('50 times its weight', 62, 94), tx('a real ant', 52, -6), *ant(236, 14, 2.3), tx('as large as a dog?', 236, -6, 2), tx('?', 236, 84, 2)],
    'On the left a small ant carries a stone fifty times as heavy as itself. On the right the same ant drawn as large as a dog, with a question mark.'))

# ---------- C9 Reproduction with one parent ----------
def banana_plant(x, y, k=1.0, c='#8cc870'):
    """A banana plant with its base at (x, y), about 90 k high."""
    L = lambda a, l, r: blob(turn([(0, 0), (l * .25, 7), (l * .6, 8), (l, -2), (l * .6, -7), (l * .25, -6)], x + k * a, y + 52 * k, r, k), c, '#3f7f32', 1.6)
    return [blob([(x - 7 * k, y), (x - 5 * k, y + 52 * k), (x + 5 * k, y + 52 * k), (x + 7 * k, y)], '#b7cf7a', '#6f8f3a', 1.8), *[L(a, l, r) for a, l, r in ((-2, 44, 160), (2, 44, 20), (-1, 42, 128), (1, 42, 52), (0, 38, 90))]]
pic('bio-g9-c9',
  scene=P(158, [gl(4, 206, 24, 5), *banana_plant(70, 24, 1.15), *banana_plant(122, 24, .55), *banana_plant(28, 24, .42), blob([(70, 20), (96, 8), (120, 20)], edge='#8a5f34', w=5, open=True), blob([(66, 20), (48, 10), (30, 20)], edge='#8a5f34', w=5, open=True), tx('mother', 76, -2), tx('shoots', 134, -2, 3),
      blob(oval(286, 88, 44, 42, 0, 14), '#fff3c4', '#d9b02f', 5), blob(oval(286, 88, 30, 28, 0, 12), '#fffbe6', '#e6cf7a', 1.4), *[blob([(286, 88), (286 + 24 * cos(a), 88 + 22 * sin(a))], edge='#c9a84a', w=1.2, open=True) for a in (.5, 2.6, 4.7)], *[blob(oval(286 + 13 * cos(a), 88 + 12 * sin(a), 2, 2, 0, 6), '#4a3212') for a in (.2, .9, 2.2, 3, 4.3, 5.1)], tx('a banana cut across', 286, 30), tx('no seed you could sow', 286, 12, 2)],
    'On the left a tall banana plant with two small shoots that grow from its underground stem. On the right a banana cut across, with only tiny dark dots where seeds should be.'),
  setup=P(154, [*[z for i, x in enumerate((48, 128, 208, 288)) for z in (blob([(x - 24, 76), (x - 21, 18), (x + 21, 18), (x + 24, 76)], edge='#6f9fc2', w=2.4, open=True), blob([(x - 22.6, 58), (x - 20.6, 19.5), (x + 20.6, 19.5), (x + 22.6, 58)], '#cfe6f8', None), blob([(x - 4, 24), (x, 70), (x + 4, 104)], edge='#5f9a45', w=5, open=True), *[dot(x - 3.5 + .09 * (h - 24), h, 2, 4) for h in ((), (40,), (32, 46), (29, 40, 51))[i]], *[blob([(x - 3, h), (x - 3 + d, h - 6), (x - 3 + 1.5 * d, h - 13)], edge='#b98a3a', w=1.7, open=True) for h in ((), (40,), (32, 46), (29, 40, 51))[i] for d in (-8, 8)], dot(x + 2, 84, 2, 4), blob(turn([(0, 0), (9, 9), (22, 10), (34, 0), (22, -9), (9, -7)], x + 2, 84, 30), '#8cc870', '#3f7f32', 1.5), blob(turn([(0, 0), (9, 9), (22, 10), (34, 0), (22, -9), (9, -7)], x + 4, 104, 100), '#8cc870', '#3f7f32', 1.5), tx(('no joint', '1 joint', '2 joints', '3 joints')[i], x, -4))]],
    'Four glasses with water. In each stands a cutting of a money plant. The first has no joint under water and no roots. The others have one, two and three joints under water, and roots grow from each joint.'),
  puzzle=P(160, [*[z for x, t, u, big in ((58, 'Brazil', '1820', 1), (168, 'a branch,', 'a branch …', 0), (284, 'your garden', 'last year', 2)) for z in (blob([(x - 5, 30), (x - 4, 74), (x + 4, 74), (x + 5, 30)], '#a9825a', '#6b4a28', 1.8), blob(oval(x, 102, 36, 31, 0, 11, .05, big + 2), '#7bb860', '#3f7f32', 2), *[blob(oval(x + a, 102 + b, 7, 6.6, 0, 9), '#f39a2e', '#b3620e', 1.3) for a, b in ((-18, 6), (4, 16), (17, -4), (-5, -12))], tx(t, x, 12), tx(u, x, -4, 1))], ar(98, 104, 128, 104, 2, 3), ar(208, 104, 244, 104, 2, 3), tx('always a piece of the one before', 170, 148, 2)],
    'Three orange trees in a row, joined by arrows: the first in Brazil in 1820, then many grafted branches, and the last one in your garden, planted last year. Above them stands: always a piece of the one before.'))

# ---------- C11 From flower to seed ----------
def winged(x, y, k=1.0, l=34):
    """A paper seed with two wings of length l, its clip below."""
    q = lambda pts: [(x + k * a, y + k * b) for a, b in pts]
    return [blob(q([(-1, 0), (-3, 4), (-l, 11), (-l, 2), (-4, -4)]), '#dfe9fb', '#4f6fb8', 1.6), blob(q([(1, 0), (3, 4), (l, 11), (l, 2), (4, -4)]), '#c9daf8', '#4f6fb8', 1.6), blob(q([(-4, 0), (4, 0), (3, -34), (-3, -34)]), '#dfe9fb', '#4f6fb8', 1.6), blob(q([(-3, -28), (-3, -42), (3, -42), (3, -30)]), edge='#5b6579', w=1.8, open=True)]
pic('bio-g9-c11',
  scene=P(156, [blob([(8, 96), (24, 98), (40, 98)], edge='#4f8f3a', w=6, open=True), blob([(38, 98), (62, 118), (120, 126), (190, 124), (246, 112), (276, 98), (290, 90), (246, 82), (190, 72), (120, 70), (62, 78)], '#9fcf74', '#4f8f3a', 2.4), blob([(54, 98), (76, 111), (124, 118), (190, 116), (238, 106), (260, 97), (238, 88), (190, 80), (124, 78), (76, 85)], '#dff0c4', '#7fae57', 1.5), *[blob(oval(80 + i * 27, 98 + (7 if i in (2, 5) else 0), 4 if i in (2, 5) else 12.5, 3 if i in (2, 5) else 12, 0, 10), '#e9e2b4' if i in (2, 5) else '#7fbf4d', '#8a7a3a' if i in (2, 5) else '#3f7f32', 1.6) for i in range(7)], ln([[134, 102], [150, 46]], 5, 1.4), ln([[215, 102], [196, 46]], 5, 1.4), tx('what is missing here?', 172, 30, 2), tx('a pea pod, opened', 172, 138)],
    'An opened pea pod with five round green peas. In two places between them there is only a tiny flat dot. An arrow asks: what is missing here?'),
  setup=P(172, [gl(4, 320, 12, 5), ln([[28, 12], [28, 150]], 1, 2), *[ln([[24, y], [32, y]], 1, 1.6) for y in (12, 150)], tx('2 m', 36, 80, 1, 'start'), *[z for i, l in enumerate((16, 24, 32, 40)) for z in (*winged(92 + i * 70, 124 - i * 2, .8, l), tx(f'{4 + 2 * i} cm', 92 + i * 70, 62))], ic('stopwatch', 112, 32, 34, mid=True), tx('three falls each', 214, 26, 2)],
    'Four paper seeds with two wings each. The wings are 4, 6, 8 and 10 centimetres long. Each falls three times from a height of 2 metres, and a stopwatch takes the time.'),
  puzzle=P(158, [*[z for x, c, e, r in ((52, '#e2604e', '#a5322a', 22), (182, '#b9c96a', '#7c8c2f', 14), (224, '#d9b85a', '#94772a', 12), (264, '#a9c27a', '#688a3a', 13)) for z in (blob(oval(x, 76, r, r * .95, 0, 12, .03), c, e, 2), blob([(x, 76 + r * .9), (x + 2, 76 + r * 1.3)], edge='#6b4a28', w=2.4, open=True), blob(turn([(0, 0), (6, 5), (14, 3), (8, -2)], x + 2, 76 + r * 1.2, 15), '#8cc870', '#3f7f32', 1.3))], *[blob(oval(x, 75, 2.8, 4.4, r, 7), '#5e3a17', '#3a230c', 1) for x, r in ((48, 20), (57, -20))], ar(86, 76, 150, 76, 2, 3.2), tx('sow its pips', 118, 90, 2), tx('sweet', 52, 30), tx('sour, sour, sour', 224, 30), tx('the same pips, and each tree is different', 158, 128, 1)],
    'On the left a large sweet red apple with two pips. An arrow, sow its pips, leads to three smaller apples in different colours. Under them stands: sour, sour, sour.'))

# ---------- C14 Naming and sorting living things ----------
from life import *
def seeds_(x, y, kind):
    """A little heap of one kind of dal."""
    f = {'moong': ('#7fa04a', '#4f6a26', 3.6, 2.8), 'split': ('#f2c84a', '#a8801a', 3.8, 2.2), 'rajma': ('#9a3f34', '#5a1f1a', 6.2, 3.8), 'chana': ('#f0dcae', '#a5854a', 5, 4.6), 'urad': ('#4b4b58', '#8a8aa0', 3.6, 2.8), 'masoor': ('#e8824a', '#a84f1f', 3.8, 1.9)}[kind]
    return [blob(oval(x + a, y + b, f[2], f[3], r, 8), f[0], f[1], 1.2) for a, b, r in ((-9, 0, 10), (0, 1, -20), (9, 0, 30), (-4, 6, 40), (5, 6, -10))]
pic('bio-g9-c14',
  scene=P(150, [gl(0, 340, 12, 5), *robin(60, 40, 1, False, '#4b4038', '#3a3330', '#3a3330', '#b5532f'), *robin(170, 40, .92, False, '#8a7a52', '#ef8a3a', '#f3ece0'), *robin(286, 42, 1.12, False, '#5f6670', '#c9532f', '#c9532f'), tx('Delhi', 56, 92), tx('London', 168, 92), tx('New York', 284, 100), tx('“a robin”', 56, 110, 2), tx('“a robin”', 168, 110, 2), tx('“a robin”', 284, 118, 2)],
    'Three songbirds side by side, and above each of them stands: a robin. The one in Delhi is black with a rusty patch under its tail. The one in London is brown with an orange breast. The one in New York is larger and grey, with a brick-red breast.'),
  setup=P(200, [*seeds_(36, 20, 'moong'), *seeds_(90, 20, 'urad'), *seeds_(144, 20, 'rajma'), *seeds_(198, 20, 'chana'), *seeds_(252, 20, 'split'), *seeds_(306, 20, 'masoor'), tx('split, with a flat side?', 168, 184, 1), ln([[168, 178], [168, 168]], 5, 2), ln([[90, 168], [279, 168]], 5, 2), tx('no', 98, 174, 2, 'end'), tx('yes', 266, 174, 3, 'start'), ln([[90, 168], [90, 156]], 5, 2), ln([[279, 168], [279, 100]], 5, 2),
      tx('longer than 1 cm?', 90, 142, 1), ln([[90, 136], [90, 126]], 5, 2), ln([[63, 126], [171, 126]], 5, 2), ln([[171, 126], [171, 112]], 5, 2), tx('yes', 178, 114, 3, 'start'), tx('round?', 171, 94, 1), ln([[171, 89], [171, 82]], 5, 2), ln([[144, 82], [198, 82]], 5, 2), ln([[144, 82], [144, 36]], 5, 2), ln([[198, 82], [198, 36]], 5, 2), tx('no', 138, 66, 2, 'end'), tx('yes', 204, 66, 3, 'start'), ln([[63, 126], [63, 112]], 5, 2), tx('no', 57, 114, 2, 'end'), tx('black?', 63, 94, 1), ln([[63, 89], [63, 82]], 5, 2), ln([[36, 82], [90, 82]], 5, 2), ln([[36, 82], [36, 36]], 5, 2), ln([[90, 82], [90, 36]], 5, 2), tx('no', 30, 66, 2, 'end'), tx('yes', 96, 66, 3, 'start'), tx('red?', 279, 86, 1), ln([[279, 80], [279, 70]], 5, 2), ln([[252, 70], [306, 70]], 5, 2), ln([[252, 70], [252, 36]], 5, 2), ln([[306, 70], [306, 36]], 5, 2), tx('no', 246, 54, 2, 'end'), tx('yes', 312, 54, 3, 'start')],
    'A key for dals with questions: split, with a flat side? longer than 1 cm? black? round? red? Each answer, yes or no, leads on along a line, until a small heap of one kind of dal is reached.'),
  puzzle=P(128, [sw(4, 0, 332, 34, '#bfe0ef'), *platypus(164, 66, 1.35), tx('fur', 130, 108), tx('a beak?', 262, 92, 2), ln([[256, 86], [248, 70]], 2, 1.6), tx('webbed feet', 190, 12), tx('lays eggs', 46, 104, 2), tx('gives milk', 46, 86, 2)],
    'A platypus: brown fur, a flat tail, webbed feet and a broad grey beak. Beside it stands: lays eggs, gives milk.'))

# ---------- C15 Bacteria, protists, fungi and viruses ----------
pic('bio-g9-c15',
  scene=P(180, [sw(150, 8, 186, 62, '#a9d8ea'), sw(4, 8, 146, 66, '#cfe0a8'), blob([(150, 70), (190, 74), (240, 69), (290, 74), (336, 71)], edge='#3f8fb5', w=2.4, open=True), ic('tree', 48, 74, 54), ic('person', 118, 74, 26), *[blob(oval(x, y, 2.6, 2.6, 0, 6), '#2f8f6f') for x, y in scatter(26, 160, 36, 330, 64, 4)], circ(262, 122, 34, 5, False, w=3), *chain(262, 130, .62, 5), *chlamy(248, 110, .55, 20), *chlamy(278, 108, .5, -30), ln([[290, 60], [276, 89]], 5, 1.5), tx('one breath from here', 62, 150, 3), tx('and one from here', 262, 166, 1), tx('sea water', 243, 18)],
    'A tree and a person stand on the shore. Tiny green dots float in the water. A round view shows them enlarged: chains of green bacteria and green single cells. Beside the tree stands: one breath from here. Beside the round view stands: and one from here.'),
  setup=P(150, [*[z for i, x in enumerate((46, 128, 210, 292)) for z in (blob(roundbox(x - 32, 34, 64, 84, 8), None, '#7fa9cf', 2.2), blob(roundbox(x - 26, 112, 52, 7, 2), '#7fa9cf', None), blob([(x - 22, 46), (x - 22, 84), (x - 25, 96), (x - 12, 103), (x, 100), (x + 12, 103), (x + 25, 96), (x + 22, 84), (x + 22, 46)], '#f2dcb2', '#b9783a', 2), *[blob(oval(x - 13 + (k * 17) % 28, 54 + (k * 13) % 40, 4 + k % 3, 3.6 + k % 3, 0, 8, .1, k + 1), '#7fa58f', '#3f6b55', 1) for k in range((0, 2, 5, 8)[i])], tx(('no water', '1 spoon', '2 spoons', '3 spoons')[i], x, 14))], tx('closed, and never opened again', 170, 134, 2)],
    'Four clear bags, each with a slice of bread. They got no water, one, two and three spoons. The more water, the more mould covers the bread. Above them stands: closed, and never opened again.'),
  puzzle=P(150, [sw(4, 0, 332, 50, '#d9b98f'), *[z for x, k, dead in ((34, .62, 0), (92, .6, 1), (148, .66, 1), (204, .6, 1), (262, .62, 1), (312, .58, 0)) for z in ([dict(i, color='#b7a58c', edge='#7c6a52') if dead and i.get('color') == '#4f9a5a' else i for i in pine(x, 50, k)])], *[L(p, 0, 0, 0, 1, '#f6efdc', 2) for p in ([(86, 46), (116, 30), (150, 46), (182, 26), (206, 46), (236, 28), (264, 46)], [(104, 16), (150, 24), (196, 12), (250, 20)], [(70, 30), (100, 34)], [(240, 30), (284, 24)])], tx('what kills them?', 176, 134, 2)],
    'A row of firs. The four in the middle are brown and dead. Under the ground pale threads run from root to root.'))

# ---------- C16 The plant kingdom ----------
def redwood(x, y, k=1.0):
    return [B([(-7, 0), (-4.5, 60), (-2, 150), (2, 150), (4.5, 60), (7, 0)], x, y, 0, k, '#a8623a', '#6b3a1c', 1.8)] + [B([(-w, v), (-w * .5, v + 9), (0, v + 17), (w * .5, v + 9), (w, v), (0, v + 3)], x, y, 0, k, '#4f9a5a', '#2c6a3a', 1.3) for v, w in ((52, 26), (66, 28), (80, 26), (94, 23), (108, 20), (122, 16), (136, 11))]
pic('bio-g9-c16',
  scene=P(190, [gl(0, 340, 12, 5), *redwood(252, 14, 1.06), ic('person', 206, 14, 7), dim(304, 14, 304, 173, '', 0, 0), tx('116 m', 300, 180, 3), sw(18, 14, 96, 46, '#c9a27e'), *[ln([[18, y], [114, y]], 5, 1) for y in (29, 45)], *moss(40, 60, .5, 3), *moss(68, 60, .5, 3), *moss(94, 60, .5, 3), tx('moss on a wall:', 66, 130), tx('2 cm', 66, 114, 3), tx('a redwood', 186, 178)],
    'On the left a wall with a cushion of moss on top: 2 cm high. On the right a redwood tree, 116 m high, with a tiny person beside it.'),
  setup=P(170, [sw(4, 16, 332, 84, '#dcebc2'), dict(line=[[90, 20], [230, 20], [256, 86], [116, 86], [90, 20]], c=2, w=3), *[dot(a, b, 2, 4) for a, b in ((90, 20), (230, 20), (256, 86), (116, 86))], *mustard(140, 44, .4), *moss(184, 30, .45, 3, False), *frond(214, 40, .5, 80, 7), *[L([(198 + d, 62), (197 + 1.6 * d, 84)], 0, 0, 0, 1, '#5f9a45', 1.8) for d in (-6, -2, 2, 6)], *mustard(160, 70, .34), tx('1 m', 160, 4, 2), tx('1 m', 262, 44, 2, 'start'), ic('girl', 48, 20, 40), tx('what grows in this square?', 190, 150), tx('A, B, C, D …', 190, 132, 1)],
    'A child stands beside a square of string that lies on a meadow, one metre by one metre. In the square grow different plants: two with yellow flowers, moss, a fern and a tuft of grass.'),
  puzzle=P(206, [sw(4, 6, 332, 26, '#3b3b44'), sw(4, 32, 332, 24, '#c9a77a'), sw(4, 56, 332, 14, '#a9d8ea'), *[z for x, h, k in ((54, 74, .5), (138, 84, .56), (286, 78, .52)) for z in ([B([(-5, 0), (-3.5, h), (3.5, h), (5, 0)], x, 64, 0, 1, '#a8794a', '#6b4a28', 1.6)] + [f for r in (-8, 28, 62, 92, 122, 156, 190) for f in frond(x, 64 + h, k, r, 6)])], B([(0, 0), (70, 8), (72, 16), (2, 9)], 186, 58, 0, 1, '#a8794a', '#6b4a28', 1.6), tx('coal', 170, 14)],
    'A swamp with tall tree ferns. A fallen trunk lies in the water. Under the mud lies a black layer of coal.'))

# ---------- C17 Animals without a backbone ----------
def woodlouse(x, y, k=1.0): return [L([(a, -6), (a - 1, -14)], x, y, 0, k, '#4b5563', 1.6) for a in range(-18, 19, 6)] + [L([(22, 0), (32, 6), (36, 2)], x, y, 0, k, '#4b5563', 1.5), B([(-24, -4), (-18, 8), (0, 13), (18, 8), (25, -2), (18, -7), (-16, -7)], x, y, 0, k, '#9aa5b5', '#4b5563', 2), *[L([(a, -6), (a + 2, 9 - abs(a) * .12)], x, y, 0, k, '#4b5563', 1.3) for a in (-14, -7, 0, 7, 14)]]
pic('bio-g9-c17',
  scene=P(168, [z for i in range(20) for x, y in [(22 + (i % 10) * 33, 112 if i < 10 else 54)] for z in ((beetle(x, y, .44, 90, ('#c0455a', '#3f7f9a', '#8a6a2a', '#4f8f3a')[i % 4], i % 3 == 0) if i < 13 else spider(x, y, .36) if i == 13 else crab(x, y, .4) if i == 14 else snail(x, y - 3, .32) if i == 15 else earthworm(x, y, .33) if i == 16 else jelly(x, y + 4, .4) if i == 17 else starfish(x, y, .42) if i == 18 else carp(x, y, .34)))] + [tx('all kinds of animals, as if they were only 20', 170, 148), box(303, 34, 33, 40, 2, False), tx('only this one has a backbone', 336, 12, 2, 'end')],
    'Twenty small animals stand for all kinds of animals: thirteen insects, a spider, a crab, a snail, a worm, a jellyfish, a starfish and, in a frame, one fish. Under it stands: only this one has a backbone.'),
  setup=P(176, [sw(4, 6, 332, 48, '#b98a5a'), B([(-62, -14), (-54, 12), (-18, 24), (30, 20), (60, 4), (58, -16), (10, -22), (-40, -22)], 104, 108, 24, 1, '#b8b2a6', '#7a7468', 2.4), blob([(228, 148), (200, 130), (164, 108)], edge='#8a5f34', w=5, open=True), *woodlouse(70, 58, .8), *earthworm(128, 46, .5), *beetle(180, 62, .5, 0, '#4b5563', False), *centipede(232, 46, .55), *snail(290, 62, .5), tx('lifted with a stick,', 332, 130, 2, 'end'), tx('away from you', 332, 113, 2, 'end')],
    'A flat stone is lifted on one side with a stick. Under it, on the damp soil, are a woodlouse, an earthworm, a beetle, a centipede and a snail.'),
  puzzle=P(178, [sw(4, 6, 332, 126, '#a9d8ea'), B([(-96, -62), (-52, 0), (-30, 14), (30, 14), (52, 0), (96, -62)], 170, 70, 0, 1, '#8a7a70', '#5a4a42', 2), *[z for s in (-1, 1) for z in (B([(s * 52, 2), (s * 60, 30), (s * 56, 58), (s * 36, 60), (s * 30, 36), (s * 32, 16)], 170, 70, 0, 1, '#fdf6e6', '#c9b98a', 2), *hydra(170 + s * 46, 129, .2, False), *hydra(170 + s * 56, 126, .17, False))], blob([(118, 131), (126, 138), (134, 131)], '#8cc870', '#3f7f32', 1.5), blob([(206, 131), (214, 138), (222, 131)], '#8cc870', '#3f7f32', 1.5), tx('an island of white lime', 170, 160), tx('an old volcano, sunk', 170, 46, None), tx('built by', 42, 108, 1), tx('animals', 42, 92, 1), ln([[68, 102], [106, 104]], 1, 1.6)],
    'A cut through an island in the deep sea. An old volcano has sunk below the water. On its edge stand thick walls of white lime, built by tiny animals with arms. On top of them there is a little green land.'))

# ---------- C18 Animals with a backbone ----------
def purple(x, y, k=1.0):
    e = '#4a2f5c'; return [B([(-34, -14), (-46, -18), (-52, -22), (-36, -24), (-22, -18)], x, y, 0, k, '#7a5a94', e, 1.8), B([(-36, -8), (-30, 12), (-8, 24), (16, 20), (32, 8), (44, 2), (43, -4), (30, -10), (14, -20), (-16, -22)], x, y, 0, k, '#8f6bab', e, 2.2), B([(10, -14), (16, -24), (28, -26), (22, -20), (20, -12)], x, y, 0, k, '#7a5a94', e, 1.8), B([(40, 3), (50, 1), (49, -4), (42, -4)], x, y, 0, k, '#e9d6ef', e, 1.5), blob(oval(x + 28 * k, y + 4 * k, 2.2 * k, 2.2 * k, 0, 6), '#111827'), L([(-20, 8), (-6, 13), (8, 11)], x, y, 0, k, '#a98bc4', 2)]
def toes(x, y, k, c, e):
    """A foot with three toes in front and one behind, seen from above."""
    return [B([(-5, 0), (-4, 34), (4, 34), (5, 0)], x, y, 0, k, c, e, 1.8)] + [z for a, l in ((130, 15), (228, 40), (312, 40), (270, 48)) for z in ([B(turn([(0, -5), (l * .5, -4.6), (l, -2.6), (l, 2.6), (l * .5, 4.6), (0, 5)], 0, 0, a), x, y, 0, k, c, e, 1.8), B(turn([(l - 2, -2.8), (l + 11, 0), (l - 2, 2.8)], 0, 0, a), x, y, 0, k, '#4b4038', e, 1.2)])]
pic('bio-g9-c18',
  scene=P(160, [sw(4, 8, 332, 84, '#a9d8ea'), sw(4, 8, 128, 98, '#cfe0a8'), *[blob(oval(a, b, r, r * .7, 0, 8), '#cfe0a8', '#7f9a5a', 1.6) for a, b, r in ((278, 40, 7), (290, 52, 5), (270, 56, 4))], dim(136, 36, 264, 36, '3000 km of sea', 0, -16), *purple(66, 124, .72), *frog(284, 92, .42), tx('India, 2003', 62, 60, None), tx('the Seychelles', 284, 118), tx('relatives?', 198, 76, 2)],
    'A purple, round frog with a pointed nose sits on the coast of India. Beyond 3000 kilometres of sea lie the small islands of the Seychelles with a tiny green frog. Between them stands: relatives?'),
  setup=P(172, [box(20, 20, 130, 130, 5, False), ln([[85, 20], [85, 150]], 5, 2.4), ln([[20, 85], [150, 85]], 5, 2.4), *sparrow(52, 112, .5), *robin(120, 118, .46, True, '#4b5563', '#9aa5b5', '#9aa5b5'), blob([(24, 62), (70, 54), (140, 64)], edge='#8a5f34', w=4, open=True), *sparrow(112, 72, .42, True), ic('girl', 204, 20, 50), ic('stopwatch', 282, 74, 32, mid=True), tx('ten minutes,', 282, 44), tx('at the same hour', 282, 28), tx('five days', 282, 126, 2)],
    'A child stands at a window and counts the birds outside: two sparrows and a grey one. A stopwatch shows ten minutes, and beside it stands: at the same hour, five days.'),
  puzzle=P(160, [*toes(86, 92, 1.0, '#e6b85a', '#8a6418'), *toes(252, 96, 1.15, '#8fa36a', '#4b5a2c'), tx('the foot of a hen', 86, 14), tx('the foot of a dinosaur', 252, 14), tx('?', 168, 80, 2)],
    'Two feet side by side: that of a hen and that of a small dinosaur. Both have three long toes with claws in front and a short one.'))

# ---------- C19 The water, carbon and oxygen cycles ----------
pic('bio-g9-c19',
  scene=P(160, [gl(0, 340, 14, 5), ic('glasswater', 70, 16, 44), blob(oval(150, 22, 40, 6, 0, 12), '#e9d3a8', '#a8834a', 1.8), blob(oval(150, 26, 33, 4.4, 0, 12), '#f2e0ba', '#a8834a', 1.2), *[blob(oval(136 + i * 14, 26.5, 3, 1.2, 0, 6), '#b98a4a') for i in range(3)], tx('how old is this water?', 78, 100, 1), tx('where was this carbon', 222, 72, 2), tx('a year ago?', 222, 55, 2), B([(-34, -8), (-38, 4), (-26, 12), (-16, 20), (0, 22), (12, 16), (26, 16), (38, 4), (34, -8), (0, -11)], 262, 128, 0, .9, '#e6edf6', '#8fa3bd', 1.8), ic('lorry', 292, 16, 66)],
    'A glass of water and a roti on a table. Beside the glass stands: how old is this water? Beside the roti: where was this carbon a year ago? A cloud and a lorry are on the right.'),
  setup=P(170, [*[z for i, x in enumerate((36, 103, 170, 237, 304)) for z in (L([(0, 130), (0, 148)], x, 0, 0, 1, '#8a5f34', 4), blob([(x - 4, 130), (x - 24, 112), (x - 27, 72), (x - 12, 42), (x + 12, 42), (x + 27, 72), (x + 24, 112), (x + 4, 130)], None, '#7fa9cf', 2), L([(0, 130), (1, 90), (-1, 62)], x, 0, 0, 1, '#8a5f34', 2.4), *[B([(0, 0), (8, 6), (19, 5), (23, -2), (12, -5)], x + (1 if s > 0 else -1), v, 0 if s > 0 else 180, .7, '#8cc870', '#3f7f32', 1.1) for k, (v, s) in enumerate(((116, 1), (108, -1), (98, 1), (90, -1), (80, 1), (72, -1), (64, 1), (60, -1))) if k < 2 * i], *([blob([(x - 12, 46), (x - 9, 46 + 3 * i), (x + 9, 46 + 3 * i), (x + 12, 46), (x, 41)], '#a9d3f3', '#3f8fdc', 1.3)] if i else []), tx(str(10 * i), x, 22))], tx('leaves in the bag', 170, 5, 1), ln([[10, 150], [330, 150]], 5, 3)],
    'Five twigs hang from a branch, each in a clear bag. The first has no leaves, the others 10, 20, 30 and 40. The more leaves, the more water has collected at the bottom of the bag.'),
  puzzle=P(150, [sw(4, 8, 332, 54, '#8cc8e6'), blob([(214, 8), (222, 74), (246, 100), (290, 110), (336, 104), (336, 8)], '#c9a77a', '#8a5f34', 2), B([(-50, -18), (-40, 14), (-10, 24), (26, 18), (48, -14), (0, -22)], 296, 122, 0, .78, '#f4f9fd', '#8fb6d6', 1.8), B([(-34, -16), (-28, 14), (0, 20), (26, 12), (34, -14), (0, -26)], 78, 62, 0, 1, '#f4f9fd', '#8fb6d6', 1.8), tx('ice that swims', 78, 104), tx('ice on land', 212, 132), ar(232, 104, 214, 70, 1, 2.6), tx('4 mm a year', 156, 76, 2), ar(156, 50, 156, 68, 2, 2.4), tx('?', 156, 24, 2)],
    'A piece of ice swims in the sea, and a large mass of ice lies on the land. An arrow shows the sea rising by 4 millimetres a year.'))

# ---------- C20 The nitrogen cycle and our footprint ----------
from biog9c20 import bean, cow
pic('bio-g9-c20',
  scene=P(160, [gl(0, 340, 14, 5), ic('person', 52, 16, 30), L([(0, 0), (-1, 20), (1, 42)], 262, 16, 0, 1, '#9aa83a', 3), *[B([(0, 0), (10, 8), (24, 6), (26, 0), (14, -4)], 262, 16 + v, 0 if s > 0 else 180, .8, '#e6de7a', '#9a8f2a', 1.4) for v, s in ((14, 1), (22, -1), (34, 1), (40, -1))], *[z for a, b in ((92, 128), (136, 110), (176, 138), (216, 116), (300, 132), (30, 132), (322, 96), (112, 82), (190, 84)) for z in (blob(oval(a - 4, b, 5, 5, 0, 8), '#9db8ea', '#4f6fb8', 1.3), blob(oval(a + 4, b, 5, 5, 0, 8), '#9db8ea', '#4f6fb8', 1.3))], tx('78% nitrogen', 156, 58, 1), tx('and both are short of it', 156, 40, 2)],
    'A person and a small yellow plant stand among many pairs of blue balls, the nitrogen of the air. Between them stands: 78% nitrogen, and both are short of it.'),
  setup=P(164, [*[z for i, x in enumerate((48, 128, 208, 288)) for z in (blob([(x - 24, 92), (x - 24, 30), (x + 24, 30), (x + 24, 92)], ('#eaf5e4', '#cfe8bd', '#a5d184', '#6fae4a')[i], None), blob([(x - 26, 108), (x - 26, 28), (x + 26, 28), (x + 26, 108)], edge='#6f9fc2', w=2.4, open=True), tx(f'{i} drop' + ('' if i == 1 else 's'), x, 10))], *[sw(50 + i * 27, 128, 25, 20, c) for i, c in enumerate(('#ffffff', '#eaf5e4', '#d8ecc8', '#c0e0a8', '#a5d184', '#8ac263', '#6fae4a', '#4f9030', '#35701c'))], tx('0', 62, 152), tx('8', 278, 152), tx('your scale', 170, 153, 1)],
    'Four jars of pond water with 0, 1, 2 and 3 drops of plant food. The more drops, the greener the water. Above them lies a strip with nine steps from white to dark green, numbered from 0 to 8.'),
  puzzle=P(150, [sw(4, 8, 332, 36, '#8cc8e6'), B([(-110, -10), (-96, 30), (-50, 58), (10, 66), (70, 50), (106, 22), (114, -10)], 170, 40, 0, 1, '#f6f3e8', '#b9b09a', 2), *[z for x, y, f in ((110, 86, False), (150, 104, True), (190, 108, False), (230, 92, True)) for z in robin(x, y + 8, .34, f, '#3b4350', '#f6f3ee', '#f6f3ee')], ic('ship', 308, 34, 52), tx('50 metres deep', 170, 62, 2), tx('worth a war?', 170, 138, 2)],
    'A white island in the sea with birds on top. Under them stands: 50 metres deep. A ship is on its way. Above stands: worth a war?'))
