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
  setup=P(164, [*[z for i, x in enumerate((48, 128, 208, 288)) for z in (blob([(x - 24, 92), (x - 24, 30), (x + 24, 30), (x + 24, 92)], ('#eaf5e4', '#cfe8bd', '#a5d184', '#6fae4a')[i], None), blob([(x - 26, 108), (x - 26, 28), (x + 26, 28), (x + 26, 108)], edge='#6f9fc2', w=2.4, open=True), tx(f'{i} drop' + ('' if i == 1 else 's'), x, 5))], *[sw(50 + i * 27, 128, 25, 20, c) for i, c in enumerate(('#ffffff', '#eaf5e4', '#d8ecc8', '#c0e0a8', '#a5d184', '#8ac263', '#6fae4a', '#4f9030', '#35701c'))], tx('0', 62, 152), tx('8', 278, 152), tx('your scale', 170, 153, 1)],
    'Four jars of pond water with 0, 1, 2 and 3 drops of plant food. The more drops, the greener the water. Above them lies a strip with nine steps from white to dark green, numbered from 0 to 8.'),
  puzzle=P(150, [sw(4, 8, 332, 36, '#8cc8e6'), B([(-110, -10), (-96, 30), (-50, 58), (10, 66), (70, 50), (106, 22), (114, -10)], 170, 40, 0, 1, '#f6f3e8', '#b9b09a', 2), *[z for x, y, f in ((110, 86, False), (150, 104, True), (190, 108, False), (230, 92, True)) for z in robin(x, y + 8, .34, f, '#3b4350', '#f6f3ee', '#f6f3ee')], ic('ship', 308, 34, 52), tx('50 metres deep', 170, 62, 2), tx('worth a war?', 170, 138, 2)],
    'A white island in the sea with birds on top. Under them stands: 50 metres deep. A ship is on its way. Above stands: worth a war?'))

# ---------- A3 Microbes at work ----------
def potof(x, y, k=1.0, cloth=True):
    return [B([(-38, 0), (-46, 32), (-34, 58), (34, 58), (46, 32), (38, 0)], x, y, 0, k, '#c9774a', '#7f4422', 2)] + ([B([(-38, 50), (-36, 60), (0, 67), (36, 60), (38, 50), (22, 54), (0, 52), (-22, 54)], x, y, 0, k, '#f4f6fb', '#8fa3bd', 1.8)] if cloth else [blob(oval(x, y + 58 * k, 34 * k, 6 * k, 0, 12), '#fffdf6', '#7f4422', 1.8)])
def doughglass(x, h, t, w=44):
    return [sw(x - w / 2 + 2, 30, w - 4, h, '#ecd3a2'), blob(oval(x, 30 + h, w / 2 - 2, 4, 0, 10), '#f6e6c4', '#c9a468', 1), *[blob(oval(x - 12 + (i * 11) % 26, 36 + (i * 9) % max(6, h - 8), 2.2, 2, 0, 6), '#fbf3e0', '#c9a468', .8) for i in range(int(h / 7))], ln([[x - w / 2, 126], [x - w / 2, 29], [x + w / 2, 29], [x + w / 2, 126]], 1, 2), ln([[x - w / 2 - 4, 52], [x + w / 2 + 4, 52]], 2, 2.2), tx(t, x, 12)]
pic('bio-g9-a3',
  scene=P(160, [gl(0, 340, 14, 5), *potof(76, 16, 1.05), *potof(262, 16, 1.05, False), blob([(150, 128), (158, 140), (172, 144), (162, 134), (162, 124), (170, 114), (156, 118)], '#f4dc8a', '#c9a23a', 1.4), ar(132, 56, 204, 56, 2, 3.2), tx('one night', 168, 76, 2), tx('milk and a spoon', 76, 114), tx('of curd', 76, 98), tx('all curd', 262, 98), tx('who works?', 168, 32, 1)],
    'A clay pot with a cloth over it in the evening, with milk and a spoon of curd. After one night, beside a crescent moon, the pot is full of curd. Between them stands: who works?'),
  setup=P(150, [*doughglass(40, 38, '0'), *doughglass(106, 50, '½'), *doughglass(172, 61, '1'), *doughglass(238, 74, '1½'), *doughglass(304, 26, '8'), tx('teaspoons of sugar', 138, 142, 1), tx('extra', 304, 142, 2)],
    'Five glasses with dough after one hour. A red tape marks where each dough began. With no sugar it has risen a little, with half, one and one and a half teaspoons more and more, and in the extra glass with 8 teaspoons hardly at all.'),
  puzzle=P(156, [*[z for i in range(3) for z in (sw(16, 34 + 30 * i, 92, 8, '#f0e3b8'), sw(16, 42 + 30 * i, 92, 5, '#7fae8a'), ln([[14, 54 + 30 * i], [14, 32 + 30 * i], [110, 32 + 30 * i], [110, 54 + 30 * i]], 1, 2))], tx('skin on top', 62, 14), sw(178, 32, 62, 86, '#cfe0b0'), ln([[176, 128], [176, 30], [242, 30], [242, 128]], 5, 3), L([(209, 128), (209, 48)], 0, 0, 0, 1, '#33425c', 3), L([(194, 60), (224, 60)], 0, 0, 0, 1, '#33425c', 4), *[blob(oval(x, y, 3, 3, 0, 7), '#ffffff', '#5f9fd0', 1.2) for x, y in ((188, 50), (198, 78), (226, 86), (190, 100), (230, 66), (216, 104))], tx('deep tank', 209, 14), ar(122, 74, 164, 74, 2, 3.2), blob(oval(298, 74, 31, 26, 0, 12), '#e9c27a', '#a8803f', 2), *[L([(x, y), (x + d, 74), (x, 148 - y)], 0, 0, 0, 1, '#c99a4a', 1.4) for x, y, d in ((284, 96, -6), (298, 99, 0), (312, 96, 6))], blob(oval(288, 84, 12, 9, 20, 9, .12, 2), '#7fae8a', '#4f7f5f', 1.4), tx('a melon', 298, 14), tx('1941', 62, 138, 2), tx('1944', 252, 144, 2)],
    'In 1941 the mould grows as a skin on top of flat dishes. In 1944 it grows in a deep tank with air bubbles and a stirrer. Beside it lies a melon with a green spot of mould.'))

# ---------- A4 Changing genes ----------
from biog9a04 import germ, ring
def pig(x, y, k=1.0):
    a = dict(x=x, y=y, k=k); c, e = '#f0b9b4', '#8a4a4a'
    return [B([(u - 4, 0), (u - 4, 14), (u + 5, 14), (u + 4, 0)], fill=c, edge=e, w=1.6 * k, **a) for u in (-20, -10, 12, 22)] + [B([(-30, 20), (-26, 34), (-4, 40), (20, 37), (30, 26), (26, 12), (0, 8), (-24, 10)], fill=c, edge=e, w=2 * k, **a), B([(24, 34), (40, 34), (46, 26), (46, 18), (36, 14), (26, 18)], fill=c, edge=e, w=2 * k, **a), B([(45, 27), (51, 26), (51, 18), (45, 17)], fill='#e59c98', edge=e, w=1.5 * k, **a), B([(28, 34), (27, 43), (36, 37)], fill='#e59c98', edge=e, w=1.4 * k, **a), B(oval(38, 27, 1.6, 1.6, 0, 6), fill='#1f2937', **a), L([(-30, 26), (-37, 30), (-33, 34), (-38, 37)], edge=e, w=1.8 * k, **a)]
def dnaglass(x, h, t):
    return [sw(x - 17, 28, 34, 8 + h * 7, '#f1e3a8'), sw(x - 17, 36 + h * 7, 34, 3 + h * 4.2, '#e6ebf5'), *[L([(-12 + j * 7, 0), (-9 + j * 7, (2 + h * 3.6) * .5), (-13 + j * 7, 2 + h * 3.6)], x, 37 + h * 7, 0, 1, '#9aa6ba', 1.5) for j in range(4)], sw(x - 17, 39 + h * 11.2, 34, 8 + h * 7, '#d5e9f7'), ln([[x - 19, 136], [x - 19, 27], [x + 19, 27], [x + 19, 136]], 1, 2), tx(t, x, 12)]
pic('bio-g9-a4',
  scene=P(160, [gl(0, 340, 14, 5), *[z for x, y in ((36, 16), (106, 16), (70, 66)) for z in pig(x, y, .9)], tx('until 1982', 72, 132, 2), ar(146, 60, 190, 60, 2, 3.4), *germ(262, 82, 1.6), tx('since then', 262, 134, 2), tx('human insulin', 262, 32, 1)],
    'On the left three pigs, with the words: until 1982. An arrow leads to a bacterium with a ring of DNA in which an orange piece is set, with the words: since then, human insulin.'),
  setup=P(158, [*[z for i, x in enumerate((52, 126, 200, 274)) for z in dnaglass(x, i + 1, str(i + 1))], tx('spoons of banana juice', 164, 150, 1)],
    'Four narrow glasses with 1, 2, 3 and 4 spoons of yellow banana juice at the bottom. Above it lies a white, stringy layer, which is thicker the more juice there is, and above that the clear cold alcohol.'),
  puzzle=P(150, [sw(4, 20, 120, 46, '#8cc8e6'), blob(oval(64, 67, 50, 7, 0, 12), '#2f2f3a'), *germ(44, 42, .55, True, False), *germ(88, 42, .55, True, False), tx('eats oil', 64, 88), *[z for i in range(5) for z in (circ(176 + (i % 3) * 26 + (13 if i > 2 else 0), 110 if i < 3 else 82, 8, 3), ln([[176 + (i % 3) * 26 + (13 if i > 2 else 0) - 8, (110 if i < 3 else 82) - 16], [176 + (i % 3) * 26 + (13 if i > 2 else 0) + 8, (110 if i < 3 else 82) - 16]], 3, 6))], *[z for i in range(4) for z in (circ(278 + (i % 2) * 28, 110 if i < 2 else 82, 8, 2), ln([[270 + (i % 2) * 28, (110 if i < 2 else 82) - 16], [286 + (i % 2) * 28, (110 if i < 2 else 82) - 16]], 2, 6))], tx('5 say yes', 202, 42, 3), tx('4 say no', 292, 42, 2), tx('can a living thing be an invention?', 170, 138)],
    'A bacterium that eats oil swims under a dark film of oil. Beside it are nine judges: five say yes, four say no. Above stands: can a living thing be an invention?'))

# ---------- T2 A biology investigation of your own ----------
from biog9t02 import moong
def seeddish(x, y, roots, w=70):
    n = len(roots); return [sw(x - w / 2, y - 44, w, 42, '#eaf3fb'), sw(x - w / 2, y - 6, w, 8, '#f4f6fb'), *[z for i, r in enumerate(roots) for z in moong(x - w / 2 + (i + .5) * w / n, y + 2, .8, r, *(('#7fae4a', '#3f6f24') if r else ('#8a7a4a', '#5a4a2a')))], ln([[x - w / 2, y + 12], [x - w / 2, y - 45], [x + w / 2, y - 45], [x + w / 2, y + 12]], 1, 2)]
pic('bio-g9-t2',
  scene=P(164, [*seeddish(72, 66, [30, 24, 0, 33, 27], 104), *seeddish(262, 66, [12, 0, 17, 9, 26], 104), tx('plain water', 72, 8), tx('salt water', 262, 8), tx('5 seeds', 72, 90, 1), tx('5 seeds', 262, 90, 1), tx('She: salt stops them.', 92, 142, 3), tx('He: no difference!', 262, 142, 2), tx('who is right?', 168, 116, 1)],
    'Two dishes with five moong seeds each, one with plain water and one with salt water. The roots are of very different length in both. She says: salt stops them. He says: no difference. Who is right?'),
  setup=P(150, [*[z for x, rs, t in ((45, [33, 28, 36, 30], '0 g'), (128, [26, 22, 29, 20], '¼ g'), (211, [18, 0, 20, 15], '½ g'), (294, [12, 9, 0, 13], '¾ g')) for z in (*seeddish(x, 82, rs), tx(t, x, 22))], tx('salt in 100 mL of water', 170, 124, 1), tx('control', 45, 5, 2)],
    'Four dishes with moong seeds after three days, with 0, a quarter, a half and three quarters of a gram of salt in 100 millilitres. The more salt, the shorter the roots, and two seeds have not sprouted. The dish without salt is marked as the control.'),
  puzzle=P(160, [*[z for i, (t, c) in enumerate((('cider', '#e0b04a'), ('acid', '#dfe6ee'), ('vinegar', '#c98a5a'), ('sea water', '#8cc8e6'), ('spices', '#a5764a'), ('fruit', '#f2a93a'))) for x in [60 + (i % 3) * 110] for y in [98 if i < 3 else 26] for z in (*[w for d in (-22, 2) for w in (circ(x + d, y + 32, 7, 5), L([(-9, 0), (-8, 14), (0, 18), (8, 14), (9, 0)], x + d, y + 6, 0, 1, '#536b88', 3))], *(([blob(oval(x + 25, y + 16, 8, 8, 0, 9), '#f2a93a', '#b9741a', 1.6), blob(oval(x + 38, y + 14, 8, 6, 0, 9), '#f5dc4a', '#b99a1a', 1.6)]) if t == 'fruit' else [blob([(x + 22, y + 6), (x + 21, y + 24), (x + 25, y + 30), (x + 33, y + 30), (x + 37, y + 24), (x + 36, y + 6)], c, '#536b88', 1.6)]), tx(t, x, y - 10, 2 if t == 'fruit' else None))]],
    'Twelve sick sailors in six pairs. Each pair gets something different: cider, acid, vinegar, sea water, a paste of spices, or oranges and a lemon.'))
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

# ---------- the open weeks of the year: revision from one page (see OPEN in pictures.py) ----------
from pictures import OPEN
from biog9c04 import cellm
from biog9c06 import stemcut
from biog9c08 import bone as longbone
def half_year():
    it = [*plant_in(10, 206, 84, 62, 1.0)[0], tx('plain water: firm', 54, 186, 1), *plant_in(118, 206, 84, 62, .62)[0], tx('salt water: limp', 160, 186, 2)]
    it += [*cellm(236, 236, 15, chromosome(232, 236, 6, MUM, False, 0, 3) + chromosome(240, 236, 6, DAD, False, 0, 3)), ar(254, 244, 276, 256, 3, 2.2), ar(254, 228, 276, 214, 2, 2.2)]
    it += [*[z for d in (0, 30) for z in cellm(292 + d, 260, 12, chromosome(289 + d, 260, 5, MUM, False, 0, 2.6) + chromosome(295 + d, 260, 5, DAD, False, 0, 2.6))], *[z for i, c in enumerate((MUM, DAD, MUM, DAD)) for z in cellm(284 + 18 * i, 212, 8, chromosome(284 + 18 * i, 212, 4, c, False, 0, 2.6))], tx('2 alike', 322, 280, 3), tx('4 halves', 312, 186, 2)]
    s_, k = stemcut(64, 90, 50); it += s_ + [tx('xylem: water up', 64, 16, 1), tx('phloem: sugar', 64, 0, 2)]
    it += [longbone(176, 128, 188, 64, 9), longbone(190, 58, 262, 52, 8), blob([(178, 124), (192, 108), (200, 84), (200, 60), (194, 66), (188, 92)], '#e08a80', '#a5433f', 1.8), blob([(174, 122), (166, 100), (170, 76), (184, 54), (178, 80)], '#f0b3ab', '#a5433f', 1.6), circ(188, 60, 5, 5), ar(214, 66, 204, 96, 3, 2.6)]
    return P(292, it + [tx('muscles only pull,', 290, 112), tx('so they work in pairs', 276, 94), tx('thin, wet, stained', 290, 30, 1), tx('then you see cells', 284, 12, 1)],
             'The first half of the year on one page. A plant cell in plain water is firm, and in salt water it is limp. One cell divides into two alike, or into four with half the chromosomes. A slice through a stem with its bundles: xylem carries water up, phloem carries sugar. An arm with two muscles that work in pairs.',
             'Units 1 and 2 on one page. Cover the words and explain each picture yourself.', W=348)
OPEN[('bio-g9', 15)] = half_year()
from biog9a03 import yeast
from biog9c19 import cloud_
from biog9c20 import bean, cow
def life_goes_on():
    it = [*yeast(34, 236, 1.5), ar(58, 236, 82, 236, 3, 2.4), *yeast(100, 240, 1.2, False), *yeast(122, 234, 1.0, False), tx('one parent: alike', 76, 200, 3)]
    fl, k = flower_cut(190, 208, .5); it += fl + [*bee(246, 272, .7, True), tx('two parents:', 292, 234, 2), tx('all differ', 292, 216, 2)]
    it += [*[z for i, (d, t) in enumerate(((rod(34, 124, .8, 20), 'no nucleus'), (slipper(104, 124, .62), 'one cell'), (mushroom(174, 108, .42), 'feeds on others'), (fern(246, 102, .32), 'makes its food'), (frog(312, 118, .5), 'moves and eats'))) for z in d]]
    for x, a, b in ((34, 'Monera', 'no nucleus'), (104, 'Protista', 'one cell'), (174, 'Fungi', 'soak it up'), (244, 'Plantae', 'make food'), (312, 'Animalia', 'eat, move')): it += [tx(a, x, 78), tx(b, x, 62, 1)]
    return P(292, it + [tx('kingdom, phylum, class, order, family, genus, species', 173, 32, 2), tx('each group lies inside the one before it', 173, 12)],
             'Units 3 and 4 on one page. A yeast cell buds: one parent, and the young ones are alike. A flower with a bee: two parents, and all the young ones differ. The five kingdoms, each with a small drawing: Monera without a nucleus, Protista of one cell, Fungi that soak up food, Plantae that make their food, Animalia that eat and move. The ranks from kingdom to species.',
             'Units 3 and 4 on one page. Cover the words and explain each picture yourself.', W=346)
OPEN[('bio-g9', 28)] = life_goes_on()
def round_again():
    it = [sw(4, 150, 338, 40, '#d9b98f'), cloud_(74, 264, .8), ar(108, 192, 108, 240, 1, 2.4), ar(40, 242, 40, 196, 1, 2.4), tx('water', 74, 222, 1), *bean(182, 190, .7), *cow(290, 212, .5), ar(210, 216, 252, 216, 3, 2.4), ar(296, 188, 296, 168, 2, 2.4), ar(262, 160, 204, 160, 2, 2.4), tx('carbon and nitrogen', 236, 262, 2), tx('go round and round', 236, 246, 2), tx('bacteria and fungi', 100, 164)]
    it += [*[z for x, y, a in ((28, 104, 20), (50, 92, -35), (70, 108, 60), (88, 92, 10)) for z in rod(x, y, .5, a)], tx('microbes: curd, biogas', 74, 62), tx('double until food ends', 74, 44, 1)]
    it += [*ring(180, 96, 18, 'gene'), ar(204, 96, 226, 96, 3, 2.4), *germ(266, 96, .9), tx('a moved gene', 226, 62), tx('same scissors, then glue', 244, 44, 2)]
    return P(290, it + [tx('change one, measure one, keep the rest, take many', 173, 12, 3)],
             'Unit 5 and how to investigate, on one page. Water rises to the clouds and falls again. Carbon and nitrogen go from a bean to a cow, into the soil and back. Bacteria double until the food ends. A ring of DNA with a moved gene goes into a bacterium. Below stands: change one, measure one, keep the rest, take many.',
             'Unit 5 on one page, and how to test an idea. Cover the words and explain each picture yourself.', W=346)
OPEN[('bio-g9', 29)] = round_again()
def whole_year():
    X, Y = (60, 173, 286), (186, 62); it = [*plant_in(X[0] - 37, Y[0] - 24, 74, 50, 1.0)[0]]
    it += [longbone(X[1] - 26, Y[0] + 30, X[1] - 12, Y[0] - 22, 8), longbone(X[1] - 10, Y[0] - 26, X[1] + 44, Y[0] - 22, 7), blob([(X[1] - 24, Y[0] + 26), (X[1] - 8, Y[0] + 10), (X[1], Y[0] - 20), (X[1] - 8, Y[0] - 10)], '#e08a80', '#a5433f', 1.6)]
    fl, k = flower_cut(X[2], Y[0] - 14, .42); it += fl
    it += [*beetle(X[0] - 26, Y[1] + 6, .5), *fern(X[0] + 24, Y[1] - 22, .36), cloud_(X[1] - 20, Y[1] + 24, .6), ar(X[1] + 10, Y[1] + 22, X[1] + 32, Y[1] - 2, 1, 2.6), ar(X[1] + 26, Y[1] - 16, X[1] - 14, Y[1] - 16, 2, 2.6), ar(X[1] - 30, Y[1] - 12, X[1] - 30, Y[1] + 8, 3, 2.6), *[z for i, r in enumerate((26, 18, 11)) for z in moong(X[2] - 26 + 26 * i, Y[1] + 14, .9, r)]]
    for (x, y), a, b in zip([(x, y) for y in Y for x in X], ('1. The living cell', '2. Tissues', '3. How life goes on', '4. Variety of life', '5. Cycles', '6. Doing biology'), ('', 'and movement', '', '', 'and biotechnology', '')): it += [tx(a, x, y - 46, 1)] + ([tx(b, x, y - 62, 1)] if b else [])
    return P(232, it, "The year's six units, each with a small drawing: the living cell, tissues and movement, how life goes on, the variety of life, cycles and biotechnology, and doing biology.",
             'The whole year on one page. For each unit, say the one idea you would teach a friend.', W=346)
OPEN[('bio-g9', 30)] = whole_year()
OPENS = [OPEN[('bio-g9', w)] for w in (15, 28, 29, 30)]

# ---------- X1 Seeds and germination ----------
from biog9x01 import bean_out, bean_cut, L_, leafpair, roots
def cup(x, y, w=54, h=64, level=0, oil=False, paper=True):
    return ([sw(x - w / 2 + 2, y, w - 4, level, '#bcdcf0')] if level else []) + ([sw(x - w / 2 + 2, y + level, w - 4, 6, '#f0d080')] if oil else []) + ([sw(x - w / 2 + 2, y, w - 4, 9, '#e6ebf0')] if paper else []) + [ln([[x - w / 2, y + h], [x - w / 2 + 2, y], [x + w / 2 - 2, y], [x + w / 2, y + h]], 1, 2.2)]
def beans3(x, y, root=False): return [z for d in (-13, 0, 13) for z in ([L_([(x + d, y - 3), (x + d + 3, y - 9), (x + d + 1, y - 15)], '#c9a468', 2.4)] if root else []) + [blob(oval(x + d, y, 5.5, 4.5, 0, 8), '#7fae4a', '#3f6f24', 1.3)]]
pic('bio-g9-x1',
  scene=P(154, [gl(6, 334, 10), *bean_out(60, 44, .85), tx('in a tin: five years', 62, 92), tx('nothing', 62, 110, 2), ar(112, 46, 150, 46, 1), sw(168, 12, 156, 12, '#cfe0ee'), *bean_out(236, 50, .85), L_([(262, 40), (278, 34), (290, 24), (293, 14)], '#f4efdc', 7), L_([(262, 40), (278, 34), (290, 24), (293, 14)], '#b9a36a', 1.4), tx('on a wet cloth: three days', 244, 92), tx('something comes out', 244, 110, 3), tx('Was it alive in the tin?', 170, 138, 1)],
    'A dry bean in a tin: nothing happens for five years. The same kind of bean on a wet cloth: after three days something white comes out. Was it alive in the tin?'),
  setup=P(158, [gl(4, 250, 20, 5), *[z for i, (a, b, lv, oil, rt) in enumerate((('A', 'wet', 0, False, True), ('B', 'dry', 0, False, False), ('C', 'boiled + oil', 36, True, False))) for z in (*cup(40 + i * 82, 24, level=lv, oil=oil), *beans3(40 + i * 82, 42 if rt else 38, rt), tx(a, 40 + i * 82, 98, 1), tx(b, 40 + i * 82 + (4 if i == 2 else 0), 2))], box(268, 14, 74, 84, 5, False), *cup(305, 24, 48, 52), *beans3(305, 38), tx('D', 305, 110, 1), tx('in the fridge', 305, -2), tx('20 seeds in each cup', 122, 126, 2)],
    'Four cups with moong seeds on folded paper: A wet, B dry, C under boiled water with a layer of oil, D wet but in the fridge. Only in A roots have come out. Twenty seeds go into each cup.', W=348),
  puzzle=P(160, [blob([(4, 10), (40, 74), (66, 112), (92, 118), (150, 118), (174, 108), (204, 62), (226, 10)], '#dcb98a', '#9c7444', 2.4), blob([(70, 114), (70, 128), (84, 128), (84, 120), (104, 120), (104, 132), (122, 132), (122, 118)], '#c9a06c', '#8a6236', 1.8), tx('Masada, in the desert', 116, 148, 1), blob(oval(118, 62, 15, 7, 20), '#8a6236', '#5a3d1e', 2), ln([[109, 58], [127, 66]], 5, 1.2), tx('2000 years old', 118, 38), ar(232, 62, 262, 62, 2), blob([(284, 12), (278, 40), (322, 40), (316, 12)], '#c9764a', '#7c3f20', 2), blob([(300, 40), (296, 74), (288, 108), (300, 84), (306, 40)], '#7fbf4d', '#3f7f32', 1.8), tx('2005', 300, 126, 1)],
    'A rock in the desert with ruins, and in it a date stone, 2000 years old. In 2005 a green leaf grows from it in a pot.'))

# ---------- X2 Respiration ----------
from biog9x02 import flask, heatflasks
def sleeper(x, y, k=1.0):
    return [blob(roundbox(x, y, 118 * k, 12 * k, 5), '#c9a06c', '#7c5228', 2), blob(oval(x + 20 * k, y + 20 * k, 16 * k, 9 * k), '#eef2f7', '#9fb0cc', 1.6), blob(oval(x + 24 * k, y + 30 * k, 11 * k, 10 * k), '#d99a6c', '#8a5a34', 2), blob([(x + 13 * k, y + 32 * k), (x + 17 * k, y + 42 * k), (x + 27 * k, y + 42 * k), (x + 20 * k, y + 34 * k)], '#3a2a22', '#3a2a22', 1), blob([(x + 34 * k, y + 13 * k), (x + 36 * k, y + 32 * k), (x + 56 * k, y + 38 * k), (x + 84 * k, y + 32 * k), (x + 112 * k, y + 30 * k), (x + 116 * k, y + 13 * k)], '#7f9fd8', '#3f5f9c', 2)]
def heatwave(x, y): return [L_([(x + d, y), (x + d + 5, y + 8), (x + d - 2, y + 16), (x + d + 4, y + 25)], '#d8642f', 2.4) for d in (-16, 0, 16)]
def kolibri(x, y, k=1.0, flip=False):
    b = [(0, 0), (-6, 12), (-3, 24), (8, 30), (17, 24), (18, 12), (12, -2), (22, -24), (10, -14), (4, -10)]
    return [blob(turn([(8, 14), (30, 26), (54, 46), (36, 18), (18, 8)], x, y, 0, k, flip), '#a8cfe0', '#4f7f94', 1.6), blob(turn(b, x, y, 0, k, flip), '#3f9f74', '#1f5f44', 2), blob(turn([(-5, 20), (-2, 9), (7, 4), (4, 14)], x, y, 0, k, flip), '#d9445a', '#8a2436', 1.4), blob(turn([(-3, 24), (-30, 29), (-3, 21)], x, y, 0, k, flip), '#33425c', '#33425c', 1.2), *[blob(oval(x + (4 if not flip else -4) * k, y + 24 * k, 1.8, 1.8, n=6), '#ffffff', '#1f2a3a', 1)]]
pic('bio-g9-x2',
  scene=P(158, [gl(4, 336, 12), *sleeper(18, 16), *heatwave(82, 62), tx('asleep', 76, 98), blob([(196, 14), (214, 34), (238, 56), (260, 62), (284, 54), (306, 34), (326, 14)], '#dcb04a', '#8a6508', 2.2), *[blob(oval(a, b, 5, 2.6, i * 37), '#f0cf7a', '#9c7610', 1.1) for i, (a, b) in enumerate(((222, 24), (240, 38), (258, 50), (276, 40), (292, 28), (256, 26), (238, 22), (274, 22), (306, 20)))], *heatwave(260, 68), tx('damp wheat', 262, 106), tx('70 watts, all night', 76, 116, 2), tx('so hot that it burns you', 250, 124, 2), tx('Where is the stove?', 168, 146, 1)],
    'A child asleep gives off heat, 70 watts, all night. A heap of damp wheat also gives off heat and is so hot inside that it burns you. Where is the stove?', W=344),
  setup=P(178, [*[dict(i, text='? °C') if '°C' in i.get('text', '') else i for i in heatflasks()['items']], tx('read at 0, 6, 12, 18 and 24 hours', 168, 166, 2)],
    'Two vacuum flasks closed with cotton wool, each with a thermometer in the seeds: one with sprouting moong, and one with boiled moong that has cooled. Read both at 0, 6, 12, 18 and 24 hours.'),
  puzzle=P(168, [*kolibri(80, 62, 1.25), blob([(14, 92), (26, 104), (38, 100), (40, 92), (36, 84), (24, 82)], '#e0567a', '#8a2436', 1.8), L_([(14, 92), (4, 84), (0, 70)], '#4f8f3a', 3), tx('by day: 40 °C', 92, 20), tx('1200 beats a minute', 92, 2, 2), L_([(196, 46), (250, 50), (322, 44)], '#7c5228', 5), blob([(250, 52), (240, 64), (242, 82), (252, 96), (266, 100), (278, 92), (280, 72), (272, 54), (276, 30), (262, 44)], '#3f8f6c', '#1f5f44', 2), blob([(262, 98), (274, 126), (268, 98)], '#33425c', '#33425c', 1), L_([(262, 90), (266, 87), (270, 90)], '#ffffff', 1.8), tx('at night: ?', 262, 14, 1), tx('food for a few hours', 92, 140), tx('12 hours of frost', 262, 142)],
    'A hummingbird at a flower by day: 40 degrees, 1200 heartbeats a minute, food for a few hours. At night it sits on a twig with its eyes closed, for 12 hours of frost. What does it do?', W=344))

# ---------- X4 What food is made of ----------
from biog9x04 import hexa, chain
def slice_(x, y, r, share, seed=1):
    """A slice of banana after iodine: the part that still holds starch is blue-black."""
    k = (share ** .5) if share else 0
    return [blob(oval(x, y, r, r, 0, 12, .03, seed), '#f0dfa0', '#b98f2e', 2.2)] + ([blob(oval(x, y, r * .9 * k, r * .9 * k, 20, 11, .08, seed), '#2a2d52', '#1c1e3a', 1)] if k else []) + [blob(oval(x + 5 * cos(a), y + 5 * sin(a), 1.8, 3, a * 57, 6), '#8a7440', '#8a7440', .8) for a in (.5, 2.6, 4.7)]
def shirt(x, y, k=1.0): return [blob([(x - 30 * k, y + 40 * k), (x - 12 * k, y + 52 * k), (x, y + 47 * k), (x + 12 * k, y + 52 * k), (x + 30 * k, y + 40 * k), (x + 38 * k, y + 22 * k), (x + 24 * k, y + 20 * k), (x + 22 * k, y), (x - 22 * k, y), (x - 24 * k, y + 20 * k), (x - 38 * k, y + 22 * k)], '#8fb4e6', '#3f6699', 2)]
def potato(x, y, k=1.0): return [blob(oval(x, y, 32 * k, 21 * k, 8, 12, .06, 4), '#c9a06c', '#7c5a34', 2)] + [blob(oval(x + a * k, y + b * k, 2, 1.5, n=6), '#7c5a34', '#7c5a34', .8) for a, b in ((-14, 6), (4, -7), (16, 5), (-4, 11))]
def cube(x, y, k=1.0): return [dict(line=[[x, y], [x + 30 * k, y], [x + 30 * k, y + 26 * k], [x, y + 26 * k], [x, y]], c=4, w=2), sw(x, y, 30 * k, 26 * k, '#fbfcfd'), dict(line=[[x, y + 26 * k], [x + 11 * k, y + 36 * k], [x + 41 * k, y + 36 * k], [x + 30 * k, y + 26 * k]], c=4, w=2), dict(line=[[x + 41 * k, y + 36 * k], [x + 41 * k, y + 10 * k], [x + 30 * k, y]], c=4, w=2)]
pic('bio-g9-x4',
  scene=P(166, [*potato(54, 92), tx('a potato', 54, 58), *shirt(168, 68), tx('a cotton shirt', 168, 52), *cube(266, 76), tx('a sugar cube', 286, 58), ar(70, 44, 130, 26, 4, 2.2), ar(168, 42, 168, 30, 4, 2.2), ar(272, 46, 208, 26, 4, 2.2), hexa(168, 14, 11), tx('the same small molecule', 262, 10, 2), tx('Which two can you eat, and why?', 168, 146, 1)],
    'A potato, a cotton shirt and a sugar cube. Arrows from all three lead to the same small molecule, a hexagon. Which two can you eat, and why?'),
  setup=P(158, [*[z for i, (d, s_) in enumerate(((0, .97), (2, .76), (4, .5), (6, .2))) for z in (*slice_(46 + 82 * i, 82, 30, s_, i + 2), tx(f'day {d}', 46 + 82 * i, 34, 1))], tx('a slice in iodine for one minute', 168, 134, 2), tx('blue-black: starch', 168, 10)],
    'Four slices of banana after one minute in iodine, on days 0, 2, 4 and 6. On day 0 the slice is blue-black almost all over, and on day 6 only a small patch in the middle.'),
  puzzle=P(168, [blob([(20, 48), (34, 22), (110, 22), (130, 50), (78, 46)], '#a8713f', '#5f3a1a', 2.2), *[ln([[x, 46], [x, 122]], 5, 2.6) for x in (52, 92)], blob([(54, 118), (84, 112), (88, 92), (80, 70), (54, 66), (62, 92)], '#f4efe0', '#9c8f6c', 1.6), blob([(94, 112), (118, 106), (121, 88), (114, 72), (94, 68), (101, 90)], '#f4efe0', '#9c8f6c', 1.6), L_([(2, 24), (24, 18), (48, 24), (74, 18), (102, 24), (134, 18), (150, 23)], '#3f8fdc', 3), tx('1747', 76, 142, 1), *[blob(oval(a, 116, 13, 9.5, 12, 10), '#f2d43f', '#9c8010', 1.8) for a in (186, 216)], tx('fresh: healthy', 276, 116, 3), ar(200, 100, 200, 78, 2), tx('heated for hours', 264, 90, 2), blob([(184, 22), (182, 54), (192, 60), (192, 70), (208, 70), (208, 60), (218, 54), (216, 22)], '#8a4f1c', '#4f2a0c', 2), tx('syrup: no use', 272, 44, 2)],
    'A sailing ship, 1747. Below it says: two lemons, healthy after six days. An arrow: heated for hours. A bottle with syrup: no use.'))

# ---------- X5 A balanced diet ----------
from biog9x05 import bowl
def packet(x, y, c, e, w=42, h=58, n=''): return [blob([(x - w / 2, y), (x - w / 2 + 2, y + h * .5), (x - w / 2, y + h), (x - w / 6, y + h - 3), (x + w / 6, y + h - 3), (x + w / 2, y + h), (x + w / 2 - 2, y + h * .5), (x + w / 2, y), (x + w / 6, y + 3), (x - w / 6, y + 3)], c, e, 2), sw(x - w / 2 + 7, y + 20, w - 14, 20, '#ffffff'), tx(n, x, y + 25)]
def hen(x, y, k=1.0, ill=False, flip=False):
    """A hen, standing on y; an ill one hangs its head and its wing, and its legs give way."""
    T = lambda p: turn(p, x, y, 0, k, flip)
    legs = [[(-4, 22), (-16, 10), (-6, 0), (4, 0)], [(8, 22), (22, 12), (18, 0), (28, 0)]] if ill else [[(-4, 22), (-5, 0), (5, 0)], [(8, 22), (9, 0), (19, 0)]]
    d = (16, -20) if ill else (0, 0)
    return [L_(T(l), '#c98a1e', 2.6) for l in legs] + [blob(T([(-44, 52), (-36, 36), (-22, 22), (2, 16), (22, 24), (30, 40), (30 + d[0] * .6, 56 + d[1]), (22 + d[0], 64 + d[1]), (10 + d[0] * .3, 52 + d[1] * .3), (-10, 44), (-28, 52)]), '#d99a5a', '#7c4f22', 2), blob(T([(-26, 42), (-20, 28), (-2, 24 if not ill else 12), (8, 32), (-6, 42)]), '#c07f3f', '#7c4f22', 1.5)] + [blob([(a, b) for a, b in T([(18 + d[0], 58 + d[1]), (16 + d[0], 70 + d[1]), (26 + d[0], 76 + d[1]), (34 + d[0], 68 + d[1]), (32 + d[0], 58 + d[1])])], '#d99a5a', '#7c4f22', 1.8), blob(T([(17 + d[0], 72 + d[1]), (18 + d[0], 80 + d[1]), (22 + d[0], 76 + d[1]), (25 + d[0], 82 + d[1]), (29 + d[0], 75 + d[1])]), '#d8434a', '#8a1f26', 1.4), blob(T([(34 + d[0], 69 + d[1]), (43 + d[0], 65 + d[1]), (34 + d[0], 62 + d[1])]), '#e8b23a', '#9c7210', 1.2)] + [blob(oval(*T([(28 + d[0], 69 + d[1])])[0], 1.8, 1.8, n=6), '#1d2a44', '#1d2a44', .6)]
pic('bio-g9-x5',
  scene=P(164, [*bowl(64, 66, '#4f8f3a', '#2f5f22', 42), L_([(36, 60), (48, 76), (62, 60), (76, 78), (92, 62)], '#7fbf5a', 3.2), tx('a bowl of greens', 64, 124), tx('3 mg of iron', 64, 10, 2), ar(116, 66, 156, 66, 1, 3), tx('?', 136, 90, 1), blob([(196, 30), (190, 62), (200, 92), (224, 98), (246, 90), (252, 62), (246, 30)], '#c9555c', '#8a2c33', 2.2), *[blob(oval(a, b, 8, 5.4, r_), '#e88a86', '#9c3a40', 1.3) for a, b, r_ in ((210, 48, 10), (232, 56, -20), (214, 72, 30), (236, 80, 0))], tx('your blood', 222, 124), tx('needs 1.5 mg a day', 222, 10, 2), tx('That should be enough. Yet …', 166, 148, 1)],
    'A bowl of greens with 3 milligrams of iron. An arrow with a question mark leads to the blood, which needs 1.5 milligrams a day. That should be enough. Yet …'),
  setup=P(162, [gl(4, 336, 58, 5), *[z for i, (c, e, v) in enumerate((('#e0a84a', '#8a6118', 24), ('#d8554a', '#8a2a22', 23), ('#c9a06c', '#7c5a34', 5), ('#f0d25a', '#9c8018', 4), ('#7a4f2f', '#43280f', 54))) for z in (*packet(36 + 67 * i, 62, c, e, 46, 62, f'{i + 1}'), blob([(36 + 67 * i - 6 - v * .34, 24), (36 + 67 * i, 26 + v * .48), (36 + 67 * i + 6 + v * .34, 24)], '#fbfcfd', '#8a97ab', 1.6))], tx('sugar in 100 g of each', 168, 8, 2), tx('number for 100 g, not for a portion', 168, 142, 1)],
    'Five packets with the numbers 1 to 5, and below each a small heap of sugar: the sugar in 100 grams of it. The heaps are of very different size.'),
  puzzle=P(168, [gl(4, 156, 22), gl(190, 340, 22), *hen(70, 24, .95, True), *hen(258, 24, .95), *[blob(oval(20 + 7 * i, 27 + 2 * (i % 2), 3.4, 1.7, i * 40), '#ffffff', '#9fa9b8', .9) for i in range(4)], *[blob(oval(304 + 7 * i, 27 + 2 * (i % 2), 3.4, 1.7, i * 40), '#c08a4a', '#7c5228', .9) for i in range(5)], tx('fine white rice', 78, 6), tx('cheap brown rice', 264, 6), tx('staggers', 78, 118, 2), tx('well again', 258, 126, 3), tx('Java, about 1890', 172, 150, 1)],
    'Java, about 1890. On the left a hen that gets fine white rice staggers and hangs its head. On the right a hen that gets cheap brown rice is well again.'))

# ---------- X6 Teeth and the gut ----------
def arch(x, y, k=1.0, up=True):
    """One row of 16 teeth seen from below or above; the kinds have their own colours."""
    out = []; C = {'I': '#fbfbf4', 'C': '#f7c9a0', 'P': '#cfe3f7', 'M': '#cdeccd'}; R = {'I': 4.3, 'C': 4.7, 'P': 5.3, 'M': 7}
    a = 7
    for q in 'IICPPMMM':
        r_ = R[q]; a += r_ * .88
        for s in (-1, 1):
            t = a / 81 * (pi / 2); X, Y = x + s * 46 * k * sin(t), y + (1 if up else -1) * 62 * k * cos(t)
            out += [blob(oval(X, Y, r_ * k, r_ * k * .95, n=8), C[q], '#6f7f96', 1.5)]
        a += r_ * .88
    return out
def giraffe(x, y):
    neck = [(x + 76, y + 104), (x + 64, y + 86), (x + 44, y + 58), (x + 26, y + 34), (x + 16, y + 22), (x + 27, y + 16), (x + 42, y + 30), (x + 64, y + 54), (x + 92, y + 78), (x + 112, y + 88)]
    it = [blob([(x + 72, y + 104), (x + 96, y + 116), (x + 130, y + 112), (x + 148, y + 100), (x + 146, y + 84), (x + 116, y + 76), (x + 92, y + 78)], '#e9b45c', '#8a5a1e', 2), blob(neck, '#e9b45c', '#8a5a1e', 2)]
    it += [L_([(x + 100, y + 80), (x + 88, y + 40), (x + 80, y)], '#d9a04a', 7), L_([(x + 140, y + 84), (x + 142, y + 40), (x + 144, y)], '#d9a04a', 7)]
    it += [blob([(x + 30, y + 30), (x + 18, y + 30), (x + 2, y + 12), (x - 3, y + 2), (x + 6, y - 1), (x + 18, y + 8), (x + 30, y + 18)], '#e9b45c', '#8a5a1e', 2), L_([(x + 26, y + 31), (x + 24, y + 40)], '#8a5a1e', 2.4), blob(oval(x + 17, y + 21, 1.9, 1.9, n=6), '#2a1c10', '#2a1c10', .8)]
    return it + [blob(oval(x + a, y + b, 6, 4.6, r_, 7, .12, i), '#b5722a', '#b5722a', .8) for i, (a, b, r_) in enumerate(((46, 46, 40), (60, 60, 30), (76, 78, 30), (94, 98, 0), (112, 92, 10), (128, 102, 0), (36, 34, 30)))]
def limb(p, w): return [L_(p, '#7f8ea5', w + 2), L_(p, '#eef2f7', w - 2)]
pic('bio-g9-x6',
  scene=P(176, [gl(112, 340, 12), blob([(108, 12), (112, 3), (136, 0), (168, 3), (172, 12)], '#8fc4ec', '#3f8fdc', 1.6), *giraffe(140, 14), ar(176, 74, 206, 108, 1, 3.4), tx('2 m up!', 160, 112, 1), blob(oval(30, 60, 12, 12, n=10), '#d99a6c', '#8a5a34', 2), blob([(42, 54), (44, 68), (66, 84), (78, 76), (62, 58)], '#4f9f8c', '#236a5a', 2), L_([(70, 78), (76, 106), (80, 132)], '#3f5f9c', 9), ln([[92, 44], [92, 140]], 5, 3), ln([[8, 46], [60, 46]], 5, 3), tx('lying, feet up', 52, 26), tx('and it still goes down', 82, 160, 2), tx('a giraffe drinks', 268, 160, 2)],
    'On the left somebody lies with the feet up on a wall, so that the mouth is lower than the stomach, and can still swallow. On the right a giraffe drinks with its head far below its body: the water goes two metres up.', W=348),
  setup=P(196, [*arch(74, 116, 1.05), *arch(74, 76, 1.05, False), ln([[74, 190], [74, 150]], 4, 1.2), ln([[74, 126], [74, 98]], 4, 1.2), ln([[74, 94], [74, 66]], 4, 1.2), ln([[74, 42], [74, 2]], 4, 1.2), tx('upper', 74, 138), tx('lower', 74, 54), *[z for i, (c, t) in enumerate((('#fbfbf4', '2 incisors'), ('#f7c9a0', '1 canine'), ('#cfe3f7', '2 premolars'), ('#cdeccd', '3 molars'))) for z in (sw(152, 158 - 20 * i, 13, 13, c), dict(line=[[152, 158 - 20 * i], [165, 158 - 20 * i], [165, 171 - 20 * i], [152, 171 - 20 * i], [152, 158 - 20 * i]], c=4, w=1.4), tx(t, 172, 165 - 20 * i, None, 'start'))], *[blob(oval(168 + 42 * i + 5 * j - 4 * i, 42 + 4 * j, 10, 10, n=9), '#f08a3a', '#a8501a', 1.5) for i in range(4) for j in range(i + 1)], tx('1, 2, 3, 4 slices: how many chews?', 234, 14, 2)],
    'The teeth of an adult from below and above, each kind in its own colour: in each quarter 2 incisors, 1 canine, 2 premolars, 3 molars. Beside them 1, 2, 3 and 4 slices of carrot: how many chews do they take?', W=348),
  puzzle=P(172, [*[dot(a, b, 4, 1.8) for a, b in ((20, 150), (60, 20), (320, 140), (300, 24), (190, 160), (244, 12), (16, 76))], blob([(104, 52), (96, 84), (110, 104), (140, 108), (160, 98), (164, 70), (156, 46), (128, 40)], '#eef2f7', '#7f8ea5', 2.2), *limb([(112, 50), (92, 30), (74, 36)], 13), *limb([(144, 46), (146, 22), (128, 10)], 13), *limb([(104, 90), (78, 84), (70, 66)], 11), *limb([(160, 90), (190, 100), (206, 118)], 11), blob(oval(132, 126, 21, 20, n=12), '#f4f7fa', '#7f8ea5', 2.2), blob(oval(136, 125, 14, 13, n=12), '#d99a6c', '#8a5a34', 1.6), blob(oval(141, 128, 1.7, 1.7, n=6), '#1d2a44', '#1d2a44', .6), L_([(140, 119), (146, 118), (149, 121)], '#7c3a2a', 1.8), blob([(196, 112), (214, 124), (226, 142), (216, 148), (202, 136), (190, 122)], '#c9d6e6', '#5b6f8f', 1.8), blob(oval(180, 122, 6, 5, 0, 8), '#e0a93a', '#8a6508', 1.4), blob(oval(166, 126, 4, 3.4, 0, 8), '#e0a93a', '#8a6508', 1.2), tx('1961', 280, 112, 1), tx('no weight here', 270, 82), tx('Will he choke?', 270, 60, 2)],
    '1961: an astronaut floats without weight and squeezes apple sauce from a tube towards his mouth. Will he choke?'))

# ---------- X7 Enzymes ----------
from biog9x02 import flask as flask_
def flame(x, y, k=1.0): return [blob([(x, y), (x - 9 * k, y + 10 * k), (x - 6 * k, y + 22 * k), (x, y + 36 * k), (x + 7 * k, y + 22 * k), (x + 9 * k, y + 10 * k)], '#e0782f', '#a8481a', 1.8), blob([(x, y + 3 * k), (x - 4 * k, y + 10 * k), (x, y + 22 * k), (x + 4 * k, y + 10 * k)], '#f7c04a', '#d98a1e', 1)]
def siam(x, y, k=1.0, baby=False):
    """A cat sitting, seen from the side; the cool parts are dark, in a newborn one nothing is."""
    B, D, E_ = '#f4e9d6', ('#f4e9d6' if baby else '#5f4230'), '#6f5842'
    T = lambda p: turn(p, x, y, 0, k)
    it = [L_(T([(-30, 8), (-52, 10), (-60, 24), (-52, 38)]), E_, 10 * k), L_(T([(-30, 8), (-52, 10), (-60, 24), (-52, 38)]), D, 7 * k)]
    it += [blob(T([(-34, 2), (-38, 22), (-26, 48), (-4, 62), (14, 60), (20, 36), (20, 2), (0, 0)]), B, E_, 2), blob(T([(8, 2), (10, 22), (18, 22), (24, 2)]), B, E_, 1.6), blob(T([(6, 0), (6, 9), (26, 9), (28, 0)]), D, E_, 1.6), blob(T([(-34, 0), (-34, 9), (-8, 9), (-6, 0)]), D, E_, 1.6)]
    it += [blob(T([(-2, 86), (-4, 104), (10, 94)]), D, E_, 1.6), blob(T([(20, 94), (30, 104), (32, 86)]), D, E_, 1.6), blob(T([(-8, 74), (-4, 90), (12, 96), (28, 92), (36, 76), (28, 62), (10, 58), (-4, 62)]), B, E_, 2)]
    if not baby: it += [blob(T([(10, 62), (8, 76), (18, 84), (30, 78), (34, 68), (26, 60)]), D, D, 1)]
    return it + [blob(oval(x + a * k, y + 78 * k, 2.6 * k, 3.2 * k, n=7), '#4f9fe0', '#1d2a44', 1.2) for a in (8, 26)] + [blob(oval(x + 21 * k, y + 69 * k, 2.4 * k, 1.8 * k, n=6), '#e0a0a0' if baby else '#2a1a10', '#2a1a10', .8)]
pic('bio-g9-x7',
  scene=P(172, [blob([(62, 128), (74, 132), (100, 124), (112, 96), (100, 64), (72, 50), (44, 52), (34, 58), (44, 70), (64, 78), (72, 98), (66, 114)], '#e98f86', '#9c463f', 2.6), L_([(66, 128), (62, 146)], '#9c463f', 9), *[blob(oval(a, b, 6, 4.6, r_, 7), '#fbf6e4', '#b9ab7c', 1.2) for a, b, r_ in ((86, 102, 20), (94, 86, -20), (80, 74, 10), (64, 64, 0))], tx('your stomach', 72, 36), tx('37 °C, 3 hours', 72, 18, 3), *flask_(250, 62, .86, '#f1e6c4', .5), *[blob(oval(a, b, 5, 4, r_, 7), '#fbf6e4', '#b9ab7c', 1.2) for a, b, r_ in ((240, 76, 10), (256, 72, -20), (262, 84, 30))], ln([[214, 60], [286, 60]], 5, 3.4), *flame(250, 38, .56), *flame(232, 38, .44), *flame(268, 38, .44), tx('a chemist, with acid', 250, 24), tx('100 °C, a whole day', 250, 6, 2), tx('the same piece of paneer', 166, 160, 1)],
    'The same piece of paneer twice. In the stomach it is dissolved at 37 degrees in 3 hours. A chemist boils it with acid in a flask over a flame, at 100 degrees, for a whole day.', W=340),
  setup=P(174, [*[z for x, c, t, n, cs in ((62, '#f6d9c9', '37 °C', 'warm bath', ('#22264f', '#6a5f7f', '#c98a3a', '#c98a3a')), (174, '#cfe3f5', '20 °C', 'cool bath', ('#22264f', '#22264f', '#3d3f72', '#6a5f7f')), (286, '#f6d9c9', '37 °C', 'boiled spit', ('#22264f',) * 4)) for z in (
      sw(x - 42, 74, 84, 34, c), ln([[x - 44, 120], [x - 42, 73], [x + 42, 73], [x + 44, 120]], 5, 2.6), blob([(x - 17, 124), (x - 14, 82), (x + 14, 82), (x + 17, 124)], '#f4f1e2', '#8aa0c0', 2), tx(t, x, 136, 1), tx(n, x, 156, 2 if n == 'boiled spit' else None), *[blob(oval(x - 33 + 22 * i, 44, 8.5, 7, 0, 9), q, '#8aa0c0', 1.4) for i, q in enumerate(cs)])], box(6, 30, 334, 28, 4, False), tx('a drop into iodine every half minute', 172, 10)],
    'Three cups with starch water and spit: one in a warm bath of 37 degrees, one in a cool bath of 20 degrees, and one with boiled spit in a warm bath. Below each a row of iodine drops: in the warm cup they soon stay brown, in the cool one later, and with boiled spit they stay blue-black.', W=348),
  puzzle=P(168, [gl(8, 332, 16), *siam(62, 16, .62, True), ar(104, 54, 136, 54, 1, 3), *siam(214, 16, 1.12), tx('newborn', 62, 100), tx('grown up', 290, 136), tx('ears, nose,', 300, 104, 2), tx('paws, tail', 300, 86, 2), tx('Why just there?', 84, 146, 1)],
    'A newborn Siamese kitten is nearly white all over. The grown cat has dark ears, a dark nose, dark paws and a dark tail. Why just there?'))

# ---------- X8 Digestion and absorption ----------
def fan(x, y, n, h=62):
    """Kitchen paper folded like a fan, hanging into water."""
    w = 7; X0 = x - n * w / 2 * 1.2; pts = []
    for i in range(2 * n + 1): pts += [[round(X0 + i * w * .6, 1), y + (h if i % 2 else 0)]]
    return [ln([[X0 + i * w * .6 * 2, y], [X0 + i * w * .6 * 2, y + h]], 4, 2.6) for i in range(n + 1)] + [ln([[X0 + i * w * 1.2, y + (h if i % 2 else 0)], [X0 + (i + 1) * w * 1.2, y + (h if i % 2 else 0)]], 4, 2.6) for i in range(n)]
def loaf(x, y, k=1.0): return [blob(turn([(-46, 2), (-50, 22), (-40, 40), (-10, 48), (26, 46), (46, 34), (50, 16), (44, 2), (0, -2)], x, y, 0, k), '#d99a4a', '#8a5418', 2.2)] + [L_(turn([(a, 42), (a + 10, 26)], x, y, 0, k), '#f3d29a', 4) for a in (-28, -8, 12)]
def bulb(x, y, k=1.0): return [blob(turn([(-4, 48), (-8, 34), (-22, 20), (-22, 6), (-10, -2), (10, -2), (22, 6), (22, 20), (8, 34), (4, 48)], x, y, 0, k), '#c98a4a', '#7c4a1e', 2), *[L_(turn([(a * .3, 40), (a, 18), (a * .6, 2)], x, y, 0, k), '#9c6430', 1.4) for a in (-12, 0, 12)], *[L_(turn([(a, -2), (a * 1.5, -10)], x, y, 0, k), '#e9dcc0', 2) for a in (-8, -2, 4, 9)]]
pic('bio-g9-x8',
  scene=P(176, [blob([(12, 92), (12, 124), (140, 124), (146, 108), (140, 92)], '#f4bdb2', '#b5625a', 2.2), blob(oval(140, 108, 7, 16, n=10), '#d98a7f', '#b5625a', 1.8), tx('if it were smooth', 78, 142), tx('3 m', 78, 78), sw(62, 36, 34, 22, '#9fc4ec'), dict(line=[[62, 36], [96, 36], [96, 58], [62, 58], [62, 36]], c=1, w=2), tx('a small towel', 78, 20, 1), ar(160, 84, 194, 84, 2, 3), tx('really', 177, 100, 2), blob([(x0 + f * (x1 - x0), y0 + f * (y1 - y0)) for (x0, y0), (x1, y1) in zip(((206, 42), (246, 120), (334, 120), (312, 42)), ((246, 120), (334, 120), (312, 42), (206, 42))) for f in (.03, .5, .97)], '#f2e3c6', '#a8834a', 2.2), *[ln([[222 + 12 * i, 50 + 22 * i], [310 + 7 * i, 50 + 22 * i]], 4, 1) for i in (1, 2)], *[box(236 + 30 * c + 9 * r_, 54 + 22 * r_, 14, 9, 1, True) for c in range(3) for r_ in range(3)], tx('the floor of a classroom', 262, 142, 2), tx('How does it fit inside you?', 170, 166, 1)],
    'If three metres of gut were smooth, its inside could be covered with a small towel. Really it would cover the floor of a classroom. How does it fit inside you?'),
  setup=P(166, [*[z for i in range(4) for z in (sw(44 + 82 * i - 27, 24, 54, 34, '#bcdcf0'), *fan(44 + 82 * i, 30, i + 1, 64), ln([[44 + 82 * i - 29, 84], [44 + 82 * i - 27, 22], [44 + 82 * i + 27, 22], [44 + 82 * i + 29, 84]], 1, 2.4), tx(f'{i + 1}' + (' piece' if i == 0 else ' pieces'), 44 + 82 * i, 112, 1))], tx('10 seconds in, 10 seconds to drip', 168, 140, 2), tx('the same glass, 100 mL of water', 168, 6)],
    'Four glasses of the same size with 100 millilitres of water. In them hang strips of 1, 2, 3 and 4 pieces of kitchen paper, folded like a fan. Each stays in the water for 10 seconds and drips for 10 seconds.'),
  puzzle=P(162, [*bulb(70, 52, 1.05), *bulb(108, 48, .8), *bulb(38, 48, .75), tx('winter 1944: no bread', 82, 136, 1), tx('tulip bulbs to eat', 76, 26), tx('better!', 76, 8, 3), ar(150, 76, 190, 76, 4, 3), *loaf(258, 52, 1.05), tx('spring 1945', 258, 136, 1), tx('white bread again', 258, 26), tx('ill again', 258, 8, 2)],
    'Winter 1944: there is no bread, and people eat tulip bulbs. The sick children get better. Spring 1945: there is white bread again, and they fall ill again.'))
