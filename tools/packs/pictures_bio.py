"""The pictures of the biology lessons: openings, equipment, exit questions, puzzles (see pictures.py)."""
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
    """A hibiscus laid out from the outside to the inside: sepals, petals, the tube of stamens, the carpel."""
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
  setup=P(210, [*cut_parts(28, 140), tx('sepals', 50, 120), tx('petals', 144, 120), tx('stamens', 224, 120), tx('carpel', 284, 120), tx('first: a hibiscus, taken apart', 170, 194),
                gl(0, 340, 12, 5), *blossom(56, 44, 11), *blossom(92, 62, 11), *blossom(30, 66, 10), blob([(56, 32), (58, 14)], edge='#5c9a4a', w=3, open=True), blob([(92, 50), (84, 14)], edge='#5c9a4a', w=3, open=True), blob([(30, 55), (40, 14)], edge='#5c9a4a', w=3, open=True), *bee(122, 84, .8, True), ic('sitter', 250, 13, 46), ic('stopwatch', 306, 20, 28), tx('then: count for ten minutes', 148, 94, None, 'start'), dim(104, 24, 222, 24, 'about 1 m', 0, 8)],
    'At the top the parts of a hibiscus flower lie in order: five sepals, five petals, the tube with the stamens, and the carpel with its five stigmas. Below, a child sits about a metre away from some flowers and counts the visitors for ten minutes with a stopwatch.'),
  puzzle=P(168, [blob([(176, 158), (196, 150), (204, 128), (190, 120), (176, 132), (162, 120), (148, 128), (156, 150)], '#fdfcf4', '#8aa070', 2), blob(oval(176, 134, 9, 8, 0, 9), '#f2eec8', '#8aa070', 1.6), blob([(176, 126), (182, 92), (178, 52), (188, 16)], edge='#a9bf86', w=4.5, open=True), blob(oval(188, 18, 4, 6, -20, 8), '#f2cf63', '#b98b12', 1.4),
                 blob([(84, 128), (54, 158), (26, 150), (38, 128), (70, 120)], '#c9b190', '#7a5f3a', 2), blob([(84, 124), (62, 98), (40, 98), (52, 116), (70, 122)], '#b89c78', '#7a5f3a', 2), blob(oval(92, 126, 22, 9, 4, 10), '#9a7f5c', '#5f4727', 2), blob(oval(116, 129, 7, 6.5, 0, 8), '#9a7f5c', '#5f4727', 1.8), blob([(122, 131), (134, 138), (144, 130), (138, 122), (132, 130), (137, 134)], edge='#5f4727', w=1.8, open=True),
                 dim(224, 20, 224, 128, 'nearly 30 cm', 46, 0), tx('nectar', 170, 8, 5, 'end'), ic('moon', 300, 128, 30)],
    'At night a pale moth with a rolled-up tongue flies towards a white orchid. From the flower hangs a thin tube, nearly 30 centimetres long, with nectar at its very bottom.'))
