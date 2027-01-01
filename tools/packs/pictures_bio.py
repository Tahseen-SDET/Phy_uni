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

# ---------- C12 Human reproduction ----------
def frog(x, y, k=1.0):
    q = lambda pts: [(x + k * a, y + k * b) for a, b in pts]; C, E = '#7fb24e', '#456f25'
    return [blob(q([(-34, 4), (-48, 12), (-50, 24), (-32, 26), (-22, 16)]), C, E, 1.8), blob(q([(-34, 8), (-30, 28), (-8, 38), (14, 36), (32, 30), (36, 20), (26, 10), (4, 6), (-16, 4)]), C, E, 2), blob(q([(14, 10), (18, -2), (28, -4)]), edge=E, w=5 * k, open=True), blob(q([(-30, 4), (-14, -4), (2, -2)]), edge=E, w=5 * k, open=True), blob(oval(*q([(20, 38)])[0], 7 * k, 7 * k, 0, 9), C, E, 1.6), blob(oval(*q([(21, 39)])[0], 3 * k, 3.4 * k, 0, 7), '#22301a'), blob(q([(22, 20), (30, 22), (35, 25)]), edge=E, w=1.6, open=True)]
DATES = (('4 Jan', ''), ('1 Feb', ''), ('3 Mar', ''), ('30 Mar', ''), ('28 Apr', ''), ('26 May', ''), ('24 Jun', ''))
pic('bio-g9-c12',
  scene=P(150, [blob([(4, 60), (50, 64), (110, 60), (176, 64), (176, 14), (4, 14)], '#cfe6f8', '#6f9fc2', 1.5), *frog(54, 62, .95), *[z for i in range(40) for x, y in ((92 + (i % 8) * 10 + (i // 8 % 2) * 5, 22 + (i // 8) * 8.4),) for z in (blob(oval(x, y, 4.8, 4.6, 0, 7), '#f2f7ee', '#8fa6b5', .9), blob(oval(x, y, 1.9, 1.9, 0, 5), '#2f3a46'))], tx('5000 eggs in one spring', 92, -4), blob(roundbox(226, 22, 92, 92, 7), None, '#8d97a8', 1.8), ln([[226, 94], [318, 94]], 5, 1.4), *[blob(oval(240 + (i % 7) * 10.6, 82 - (i // 7) * 14, 2.3, 2.3, 0, 6), '#b9c3d3') for i in range(28) if i != 13], blob(oval(240 + 6 * 10.6, 68, 7, 7, 0, 10), '#ffe08a', '#a9823a', 1.6), tx('one month', 272, 100), tx('one egg', 272, -4, 2)],
    'On the left a frog in a pond beside a clump of spawn: 5000 eggs in one spring. On the right a calendar page with one egg: one in a month.'),
  setup=P(146, [*[z for i, (d, _) in enumerate(DATES) for z in (blob(roundbox(8 + i * 52, 54, 44, 44, 6), '#fdeef0', '#c0647a', 1.6), blob(roundbox(8 + i * 52, 88, 44, 10, 3), '#d9435a', None), tx(d, 30 + i * 52, 106))], *[z for i in range(6) for z in (blob([(32 + i * 52, 50), (56 + i * 52, 36), (80 + i * 52, 50)], c=1, w=1.8, open=True), tx('? days', 56 + i * 52, 20, 1))], *[tx(str(i + 1), 30 + i * 52, 66) for i in range(7)], tx('first days of seven periods, of somebody who doesn’t exist', 186, 130)],
    'Seven calendar leaves in a row with the first days of seven periods: 4 January, 1 February, 3 March, 30 March, 28 April, 26 May and 24 June. Between them stands: how many days?', W=376),
  puzzle=P(178, [*[ln([p, q_], 5, 1.3) for p, q_ in (((170, 26), (170, 62)), ((170, 74), (118, 104)), ((170, 74), (222, 104)), ((118, 116), (84, 146)), ((118, 116), (146, 146)), ((222, 116), (222, 146)))], *[z for x, y, m in ((170, 18, 1), (170, 68, 0), (118, 110, 0), (222, 110, 1), (84, 152, 0), (146, 152, 1), (222, 152, 0)) for z in (blob(oval(x, y, 15, 11.5, 0, 11), '#f4c542' if not m else '#cfd9ef', '#7a5a12' if not m else '#4f6fb8', 1.8), *[blob([(x + a, y + 10), (x + a + 1.5, y), (x + a, y - 10)], edge='#4a3410' if not m else '#3b5590', w=2.6, open=True) for a in (-5, 4)])], tx('the drone', 200, 12, None, 'start'), tx('1 parent', 44, 62, 1, 'end'), tx('2', 44, 104, 1, 'end'), tx('3', 44, 146, 1, 'end'), tx('mother only', 198, 62, 2, 'start'), tx('his grandfather', 246, 104, 2, 'start')],
    'The family tree of a drone. At the bottom is the drone. Above him is his only parent, a queen. She has a mother and a father, and above them are three more. Queens are yellow and drones are blue.', W=370))

# ---------- C13 Pregnancy and reproductive health ----------
from biog9c13 import unborn
pic('bio-g9-c13',
  scene=P(150, [blob(oval(56, 74, 2, 2, 0, 7), '#8a5a12'), blob(oval(56, 74, 17, 17, 0, 12), None, '#8d97a8', 1.4), ln([[69, 62], [82, 48]], 5, 3), tx('you, on the first day', 62, 112), tx('0.1 mm', 62, 20, 1), ar(112, 74, 182, 74, 2, 3.4), tx('38 weeks', 147, 86, 2), tx('how?', 147, 52, 2), *unborn(262, 78, 118, 1.04)[0], tx('you, at birth', 262, -2), tx('51 cm, 3.4 kg', 262, -18, 1)],
    'On the left a tiny dot under a magnifying glass: you on the first day, 0.1 millimetres. An arrow over 38 weeks leads to a curled-up baby of 51 centimetres and 3.4 kilograms.'),
  setup=P(156, [gl(4, 330, 14, 5), *[z for x, wet in ((96, False), (230, True)) for z in (blob([(x - 27, 74), (x - 31, 102), (x - 20, 126), (x + 20, 126), (x + 31, 102), (x + 27, 74), (x + 10, 62), (x - 10, 62)], '#cfe6f8' if wet else None, '#7f9ab8', 1.8), ln([[x - 20, 126], [x + 20, 126]], 1, 4), blob(oval(x, 90 if wet else 80, 13, 17, 0, 11), '#f3dcc0', '#a8845a', 1.8))], ar(96, 56, 96, 24, 2, 3.2), ar(230, 56, 230, 24, 2, 3.2), ln([[30, 14], [30, 128]], 1, 3), *[ln([[24, 14 + i * 19], [30, 14 + i * 19]], 1, 1.5) for i in range(7)], tx('without water', 96, 136), tx('in water', 230, 136, 1), tx('from which height does the shell crack?', 176, -6, 2)],
    'Two closed bags over a table, each with a boiled egg in it, one without water and one full of water. Both fall. A ruler beside them shows the height.'),
  puzzle=P(168, [gl(4, 330, 14, 5), blob([(86, 20), (60, 24), (28, 18), (26, 12), (60, 12), (96, 12)], '#c98a52', '#7d4f28', 1.8), blob([(84, 18), (80, 54), (92, 92), (112, 118), (126, 124), (134, 112), (128, 84), (132, 52), (124, 24), (108, 14)], '#c98a52', '#7d4f28', 2), blob([(98, 12), (106, 20), (134, 18), (158, 14), (158, 8), (120, 6)], '#c98a52', '#7d4f28', 1.8), blob([(118, 118), (126, 134), (142, 140), (156, 130), (150, 122), (136, 116)], '#c98a52', '#7d4f28', 1.8), *[blob([(a, 136), (a - 5, 154), (a + 2, 158), (a + 6, 138)], '#c98a52', '#7d4f28', 1.6) for a in (126, 135)], dot(145, 131, 5, 1.8), blob([(128, 92), (142, 84), (144, 76)], edge='#7d4f28', w=5, open=True), blob([(112, 56), (122, 64), (134, 58), (132, 38), (120, 34), (112, 42)], '#e0ae7c', '#7d4f28', 1.6), blob(oval(124, 47, 3.4, 2.6, 20, 7), '#f08aa4', '#a93c5f', 1),
      ln([[128, 48], [196, 84]], 5, 1.2), blob(oval(234, 88, 40, 36, 0, 14), '#fbe3d0', '#8d97a8', 1.6), blob(turn([(-20, 4), (-10, 12), (6, 12), (20, 4), (22, -4), (8, -9), (-10, -8), (-20, -4)], 236, 88, 18), '#f3a0a8', '#b0505c', 1.8), dot(220, 88, 5, 1.6), tx('after 33 days: 2 cm, under 1 g', 236, 36, 2), tx('in the pouch for eight months', 236, 20, 1)],
    'A kangaroo with its pouch. A tiny pink young one in the pouch is shown enlarged: after 33 days it is 2 centimetres long and weighs less than a gram. It stays in the pouch for eight months.'))
