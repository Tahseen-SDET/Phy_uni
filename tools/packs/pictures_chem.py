"""The pictures of the chemistry lessons: openings, equipment, exit questions, puzzles (see pictures.py)."""
import math
from draw import P, ar, big, box, circ, dim, dot, gl, ic, ln, shells, sw, tx
from pictures import OPEN, pic

MILK, MUD, CLEAR_, CHALK = '#f3ead2', '#b08256', '#cfe6f7', '#e3e6ec'

def glass(x, y, w, h, fill, level=0.8, layer=None, depth=0.14):
    """A glass w wide and h tall standing at y, filled with a colour; `layer` is the colour of what lies at the bottom."""
    out = [sw(x + 1, y + 1, w - 2, h * level, fill)]
    if layer: out += [sw(x + 1, y + 1, w - 2, h * depth, layer), ln([[x + 1, y + 1 + h * depth], [x + w - 1, y + 1 + h * depth]], 4, 1.2)]
    return out + [ln([[x, y + h], [x, y], [x + w, y], [x + w, y + h]], 4, 3), ln([[x, y + 1 + h * level], [x + w, y + 1 + h * level]], 4, 1.4)]

pic('chem-g9-w01',
  scene=P(148, [gl(0, 160, 20), gl(180, 340, 20), *glass(20, 23, 46, 74, MILK), *glass(94, 23, 46, 74, MUD), *glass(200, 23, 46, 74, MILK), *glass(274, 23, 46, 74, CLEAR_, layer=MUD),
                ic('moon', 20, 112, 24), tx('in the evening', 96, 124), ic('sun', 200, 110, 28), tx('in the morning', 276, 124), tx('milk', 43, 6, 4), tx('muddy water', 117, 6, 4), tx('milk', 223, 6, 4), tx('muddy water', 297, 6, 4)],
    'Two glasses in the evening, one of milk and one of brown muddy water. In the morning the milk looks the same. The muddy water is clear, with a brown layer at the bottom.'),
  worked={0: P(130, [gl(0, 340, 20), *glass(40, 23, 52, 76, CLEAR_), *glass(144, 23, 52, 76, MILK), *glass(248, 23, 52, 76, CLEAR_, layer=CHALK, depth=0.2), tx('A', 66, 116, 1, s=16), tx('B', 170, 116, 1, s=16), tx('C', 274, 116, 1, s=16),
                    tx('no beam', 66, 6, 4), tx('beam shows', 170, 6, 4), tx('a white layer', 274, 6, 4)],
    'Three jars after an hour. A is clear, and no beam can be seen. B is cloudy, and the beam shows. C is nearly clear, with a white layer at the bottom.')},
  setup=P(196, [gl(0, 340, 14), ln([[40, 17], [132, 17]], 4, 4), ln([[78, 21], [94, 21]], 2, 5), *glass(58, 24, 56, 110, MILK, level=0.5), ic('ruler', 128, 79, 110, rot=90, mid=True), dim(148, 25, 148, 79, 'depth', 24, 0, 1),
                circ(86, 172, 6, 4), ar(86, 162, 86, 142, 4, 2), tx('look straight down', 100, 174, 4, 'start'), tx('paper with a cross', 86, 2, 2),
                ic('torch', 206, 82, 40), *glass(262, 58, 46, 62, MILK, level=0.84), sw(263, 85, 44, 12, '#ffd24a'), gl(196, 330, 56, 4, 3), tx('in a dark room:', 262, 142, 4), tx('look from the side', 262, 36, 4)],
    'A tall glass of cloudy water stands on paper with a cross. An eye looks straight down into it, and a ruler beside it measures the depth of the water. On the right a torch shines through a glass of milky water, and its beam shows from the side.'),
  exit={'e5': P(126, [gl(0, 340, 10), *glass(96, 13, 60, 84, '#f7c9d4', level=0.82, layer='#c9587a', depth=0.24), ln([[106, 97], [106, 112], [146, 112], [146, 97]], 4, 3), box(110, 112, 32, 10, 4), tx('Shake well', 176, 72, 2, 'start'), tx('before use', 176, 54, 2, 'start')],
      'A bottle of pink cough syrup that has stood for a while. A darker layer lies at the bottom. The label says: shake well before use.')},
  puzzle=P(124, [sw(0, 2, 340, 58, '#bfe0f2'), ln([[0, 60], [340, 60]], 1, 2.5), ic('person', 150, 62, 96, 2, rot=90, mid=True), ic('sun', 296, 78, 40), tx('the Dead Sea: 34% salt', 170, 24, 1), tx('floating without swimming', 134, 104, 4)],
    'A person lies on the water of the Dead Sea and floats without swimming. The water is 34 per cent salt.'))

# ---------- C2 Solubility and crystals ----------
SYRUP = '#f3d9a4'
def mishri(x, y, s, n=5):
    """A thread with sugar crystals on it, hanging down from (x, y)."""
    out = [ln([[x, y], [x, y - 62]], 4, 1.6)]
    for i in range(n):
        cy = y - 22 - i * 9; k = s * (1 - 0.12 * abs(i - 2))
        for d in (-1, 1): out += [dict(area=[[x, cy + k * .5], [x + d * k, cy + k * .35], [x + d * k * 1.1, cy - k * .4], [x, cy - k * .5]], color='#fdfaf0'), ln([[x, cy + k * .5], [x + d * k, cy + k * .35], [x + d * k * 1.1, cy - k * .4], [x, cy - k * .5]], 4, 1.2)]
    return out
def jar(x, w=70, h=78, y=26, level=0.86): return [sw(x + 1.5, y + 1.5, w - 3, h * level, SYRUP), ln([[x, y + h], [x, y], [x + w, y], [x + w, y + h]], 4, 3), ln([[x - 8, y + h + 5], [x + w + 8, y + h + 5]], 4, 4)]
pic('chem-g9-c2',
  scene=P(150, [gl(0, 160, 23), gl(180, 340, 23), *jar(45), ln([[80, 107], [80, 44]], 4, 1.6), *jar(225), *mishri(260, 107, 11), tx('the first day', 80, 126), tx('a week later', 260, 126), tx('clear hot syrup', 80, 6, 4), tx('cold; nothing was added', 260, 6, 4)],
    'On the first day a bare thread hangs in a jar of clear hot syrup. A week later the syrup is cold, nothing was added, and large sugar crystals cover the thread.'),
  setup=P(176, [gl(0, 340, 14), ic('scale', 62, 15, 92), ic('dish', 62, 52, 58), dict(area=[[44, 66], [62, 80], [80, 66]], color='#f7f7f7'), ln([[44, 66], [62, 80], [80, 66]], 4, 1.5), tx('weigh the salt', 62, 122), tx('before and after', 62, 106, 4),
                *glass(150, 17, 46, 72, CLEAR_, level=0.62), ln([[184, 34], [204, 112]], 4, 3), tx('stir for two', 178, 146), tx('minutes', 178, 130), tx('20 to 100 g of water', 173, 0, 4),
                ic('dish', 282, 15, 74), *[dot(268 + 7 * i, 30, 4, 2.2) for i in range(5)], ic('sun', 262, 84, 28), tx('then two saucers:', 280, 146), tx('sun and shade', 280, 130), tx('crystals', 282, 0, 2)],
    'On the left a bowl of salt stands on a kitchen scale, weighed before and after. In the middle a glass of water is stirred with a spoon. On the right a saucer of the solution dries in the sun and leaves crystals.'),
  exit={'e5': P(128, [gl(0, 340, 10), *glass(70, 13, 62, 80, '#e8a53a', level=0.9), *glass(214, 13, 62, 80, '#e8a53a', level=0.9, layer='#f6ead0', depth=0.42), box(76, 95, 50, 11, 4), box(220, 95, 50, 11, 4), tx('in autumn', 101, 114), tx('in winter', 245, 114)],
      'A jar of honey in autumn, clear and golden. The same jar in winter: the lower part is filled with pale grains.')},
  puzzle=P(142, [dict(area=[[0, 0], [0, 142], [340, 142], [340, 0]], color='#3a2f3f'), dict(area=[[0, 0], [0, 22], [120, 14], [230, 24], [340, 12], [340, 0]], color='#241c28'),
                 dict(area=[[22, 16], [250, 112], [262, 98], [40, 6]], color='#e9eef6'), dict(area=[[150, 14], [312, 132], [326, 120], [172, 6]], color='#cfd9ea'), dict(area=[[60, 130], [300, 60], [296, 46], [52, 116]], color='#dbe4f1'),
                 dict(circle=[84, 66, 5], c=2, fill=True), ln([[84, 61], [84, 40]], 2, 7), ln([[84, 42], [79, 22]], 2, 4), ln([[84, 42], [89, 22]], 2, 4)],
    'A cave crossed by huge pale crystals, each many times longer than the person who stands among them.'))

# ---------- C5 Electrons and the nucleus ----------
def brick(x, y, w=34, h=20): return [box(x, y, w, h, 2), ln([[x, y + h / 2], [x + w, y + h / 2]], 2, 1.2)]
pic('chem-g9-c5',
  scene=P(170, [box(96, 20, 150, 104, 4), tx('board', 171, 68, 4), *[dot(12 + 11 * (i % 2), 34 + 20 * i, 1, 5) for i in range(5)],
                ar(24, 114, 326, 114, 1, 2), ar(24, 94, 326, 94, 1, 2), ar(24, 34, 326, 34, 1, 2), ln([[24, 54], [96, 54]], 1, 2), ar(214, 20, 238, 2, 1, 2), ln([[24, 74], [96, 74]], 1, 2), ar(96, 80, 30, 86, 2, 2),
                tx('seen from above', 171, 154, 4), tx('nearly all go straight on', 336, 134, 1, 'end'), tx('one comes back', 4, 134, 2, 'start')],
    'Seen from above, marbles roll under a large board. Most of them come out straight on the other side, one comes out sideways, and one comes back.'),
  setup=P(170, [gl(0, 340, 14), *[box(118, 14 + 11 * i, 34, 11, 1 + i % 3) for i in range(5)], *[box(296, 14 + 11 * i, 34, 11, 1 + (i + 1) % 3) for i in range(5)], ln([[108, 72], [340, 72]], 4, 6), tx('a large board', 224, 84, 4),
                box(212, 14, 26, 38, 2), dict(ellipse=[225, 52, 13, 4], c=2, fill=True), tx('tin', 225, 28, 2), dot(66, 21, 1, 7), ar(76, 21, 112, 21, 1, 3), dot(18, 21, 1, 7), dot(38, 21, 1, 7), tx('50 marbles', 42, 42, 1),
                dict(icon='hand', at=[42, 62], w=34, c=4), tx('look away as you roll', 74, 120), ar(135, 146, 118, 146, 3, 2), ar(270, 146, 330, 146, 3, 2), tx('gate: 60 cm wide', 202, 141, 3)],
    'Two stacks of books carry a large board. A tin stands hidden under it. Marbles are rolled from the left, through the gate 60 centimetres wide, while you look away.'),
  exit={'e3': P(140, [dict(ellipse=[170, 84, 160, 52], c=3, fill=True), dict(ellipse=[170, 84, 112, 34], c=1, fill=False), dot(170, 84, 2, 3), tx('the nucleus?', 170, 96, 2), ar(170, 22, 10, 22, 4, 2), ar(170, 22, 330, 22, 4, 2), tx('200 m', 170, 2, 4)],
      'A cricket stadium 200 metres wide stands for an atom, with a dot in the middle for its nucleus.')},
  puzzle=P(134, [box(20, 40, 300, 16, 2), ln([[44, 40], [44, 4]], 2, 6), ln([[296, 40], [296, 4]], 2, 6), dict(icon='hand', at=[170, 57], w=60, c=4), ar(118, 104, 118, 62, 1, 3), ar(228, 40, 228, 100, 2, 3), tx('you push down', 110, 84, 1, 'end'), tx('the table pushes up', 336, 104, 2, 'end')],
    'A hand rests on a table. An arrow shows the push of the hand downwards, and another the push of the table upwards.'))

# ---------- C12 Writing chemical formulae ----------
def packet(x, y, line, w=88, h=74, c=1): return [box(x, y, w, h, c), ln([[x, y + h - 16], [x + w, y + h - 16]], c, 1.5), tx(line, x + w / 2, y + h - 12, 4), big('CaCO₃', x + w / 2, y + 22, 19)]
def purse(x, y): return [dict(ellipse=[x, y, 24, 14], c=4, fill=True), ln([[x - 14, y + 4], [x - 4, y - 5], [x + 6, y + 5], [x + 15, y - 4]], 4, 1.2)]
pic('chem-g9-c12',
  scene=P(124, [gl(0, 340, 14), *packet(16, 16, 'एंटासिड', c=1), *packet(126, 16, '制酸剤', c=2), *packet(236, 16, 'antiácido', c=3), tx('Delhi', 60, 104), tx('Tokyo', 170, 104), tx('São Paulo', 280, 104)],
    'Three packets of antacid tablets from Delhi, Tokyo and Sao Paulo, printed in three languages. On each of them is the same formula, CaCO3.'),
  setup=P(170, [gl(0, 340, 14), ic('scale', 82, 15, 104), *purse(58, 66), *purse(106, 66), *purse(82, 86), tx('packets that are all alike', 82, 126), tx('weigh 1, 2, 3, 4, 5', 82, 108, 4),
                *[dict(icon='coin', at=[212 + 34 * i, 58], w=30, c=2) for i in range(2)], *[dict(icon='coin', at=[206 + 27 * i, 24], w=22, c=1) for i in range(3)], tx('large: L', 282, 68, 2, 'start'), tx('small: S', 292, 30, 1, 'start'), tx('the secret formula: L₂S₃?', 252, 126), ],
    'Packets of folded paper stand on a kitchen scale. Beside it are two large coins, called L, and three small ones, called S. The secret formula might be L2S3.'),
  exit={'e5': P(142, [gl(0, 340, 10), box(116, 12, 108, 96, 1), box(146, 108, 48, 16, 4), box(119, 28, 102, 58, 4, False), tx('milk of', 170, 75, 4), tx('magnesia', 170, 57, 4), big('MgOH₂', 170, 36, 18, 2), tx('misprinted!', 240, 40, 2, 'start')],
      'A bottle of milk of magnesia. The formula on its label is misprinted as MgOH2.')},
  puzzle=P(128, [tx('Dalton, 1808', 78, 108), circ(62, 66, 17, 1), dot(62, 66, 1, 3), circ(97, 66, 17, 2), big('HO', 78, 18, 18), tx('today', 258, 108), circ(258, 74, 19, 2), circ(235, 52, 12, 1), circ(281, 52, 12, 1), big('H₂O', 258, 18, 18), tx('or', 168, 60, 4)],
    'Two drawings of a water molecule. Dalton drew one hydrogen and one oxygen atom side by side, HO. Today it is one oxygen atom with two hydrogen atoms, H2O.'))

# ---------- T1 Working safely and measuring in a chemistry lab ----------
def bottle(x, y, w=54, h=84, fill=CLEAR_, label=True):
    """A bottle with its base at y and its middle at x."""
    n = w * 0.36
    return [sw(x - w / 2 + 1, y + 1, w - 2, h * 0.52, fill), ln([[x - n / 2, y + h], [x - n / 2, y + h * 0.8], [x - w / 2, y + h * 0.66], [x - w / 2, y], [x + w / 2, y], [x + w / 2, y + h * 0.66], [x + n / 2, y + h * 0.8], [x + n / 2, y + h]], 4, 3),
            ln([[x - n / 2 - 2, y + h + 3], [x + n / 2 + 2, y + h + 3]], 4, 7)] + ([box(x - w / 2 + 5, y + h * 0.16, w - 10, h * 0.3, 4)] if label else [])
from chemg9t01 import scale_up
pic('chem-g9-t1',
  scene=P(134, [gl(0, 340, 24), *bottle(110, 26, label=False), *bottle(230, 26, label=False), big('?', 110, 38, 22, 2), big('?', 230, 38, 22, 2), tx('one is water', 110, 5, 4), tx('one burns skin', 230, 5, 4)],
    'Two bottles without labels stand side by side. Both hold a clear, colourless liquid. One is water and one burns skin.'),
  setup=P(170, [gl(0, 340, 14), ic('scale', 90, 15, 116), sw(63, 63, 54, 44, CLEAR_), ln([[62, 130], [62, 62], [118, 62], [118, 130]], 4, 3), ln([[118, 116], [134, 112], [134, 86], [118, 80]], 4, 3), *[ln([[62, 74 + 11 * i], [70, 74 + 11 * i]], 4, 1.4) for i in range(5)],
                circ(268, 107, 12, 4, False), dot(263, 107, 4, 5), ar(250, 107, 142, 107, 2, 2.5), tx('eye at the level', 226, 126, 2), tx('press zero with the', 246, 62), tx('empty jug on it', 246, 46), tx('1 g of water = 1 mL', 246, 22, 1)],
    'A jug of water stands on a kitchen scale that was set to zero with the empty jug on it. An eye looks at the water from exactly its own height.'),
  exit={'e3': P(170, scale_up(130, 12, 66, 144, 4, 24, 10, 5, 17), 'Part of a measuring cylinder with the numbers 10 and 20 and five spaces between them. The bottom of the curve is half-way between the third and the fourth mark above 10.')},
  puzzle=P(128, [gl(0, 340, 14), ic('book', 110, 58, 96, 4), ln([[44, 104], [44, 16], [176, 16], [176, 104]], 4, 8), tx('a box lined with lead', 110, 112), tx('notebooks, 1890s', 110, 38, 1), big('130 years', 258, 78, 18, 1), tx('of the 1600 that', 258, 52), tx('take away half', 258, 36)],
    'Old notebooks lie in a box lined with lead. They are 130 years old. Half of the radium on them would be gone after 1600 years.'))

# ---------- C3 Distillation and paper chromatography ----------
from chemg9c03 import strip, BLUE as B_, PINK as P_, YELLOW as Y_, GREEN as G_
pic('chem-g9-c3',
  scene=P(140, [box(10, 30, 188, 96, 4, False), tx('Pay', 22, 104, 4, 'start'), ln([[46, 104], [186, 104]], 4, 1.2), tx('CHEQUE', 104, 40, 4), big('₹1000', 62, 66, 20, 4), ar(100, 74, 122, 74, 2, 2.5), big('₹7000', 158, 66, 20, 2),
                ic('glasswater', 272, 14, 60), sw(262, 46, 20, 84, '#fffdf4'), ln([[262, 46], [282, 46], [282, 130], [262, 130], [262, 46]], 4, 1.6), dict(circle=[272, 94, 3.6], c=4, fill=True), gl(214, 336, 12), tx('both inks are black', 104, 8), tx('one strip, one glass', 274, -4)],
    'A cheque on which 1000 rupees has been changed to 7000 with a second black pen. Beside it a strip of paper with a black dot hangs in a glass of water.'),
  setup=P(176, [gl(0, 340, 14), *[z for i in range(3) for z in (sw(22 + 62 * i, 17, 42, 14, CLEAR_), *strip(34 + 62 * i, 24, 18, 124, [('', [((.86, B_), (.5, P_))[k] for k in range(2)] if i else [])], front=(0, .45, .85)[i], base=.16), ln([[21 + 62 * i, 100], [21 + 62 * i, 16], [65 + 62 * i, 16], [65 + 62 * i, 100]], 4, 2.6), ln([[14 + 62 * i, 150], [72 + 62 * i, 150]], 2, 4))], dict(circle=[43, 44, 3.4], c=4, fill=True),
                tx('dot 2 cm up,', 270, 142), tx('water 1 cm deep', 270, 126), tx('mark the front', 270, 100, 1), tx('at once', 270, 84, 1), tx('measure to the', 270, 58, 2), tx('middle of a patch', 270, 42, 2)],
    'Three strips hang in glasses with a little water. On the first is only the dot, above the water. On the second the water has climbed half-way, on the third nearly to the top, and two colours have come apart.'),
  exit={'e3': P(176, [*strip(60, 24, 60, 144, [('7.5 cm', [(.6, '#cf3b3b')])], front=.75, base=.1), *strip(220, 24, 60, 144, [('11.0 cm', [])], front=.97, base=.1), tx('4.5 cm', 54, 90, 2, 'end'), tx('?', 250, 92, 2)],
      'Two strips. On the first the water has climbed 7.5 centimetres and a red patch 4.5. On the second the water has climbed 11 centimetres, and the place of the red patch is asked for.')},
  puzzle=P(138, [ic('sun', 34, 92, 44), dict(area=[[90, 16], [90, 52], [270, 52], [270, 16]], color='#a9d3f3'), ln([[90, 84], [90, 14], [270, 14], [270, 84]], 4, 4), ln([[84, 86], [180, 70], [276, 86]], 2, 4), dict(circle=[180, 80, 7], c=4, fill=True), box(166, 20, 28, 26, 4), sw(168, 21, 24, 12, CLEAR_), dot(180, 60, 1, 3), dot(180, 50, 1, 3), *[ar(116 + 32 * i, 56, 116 + 32 * i, 70, 1, 1.8) for i in (0, 4)], tx('sea water', 124, 30, 1), tx('a sheet, a pebble, a cup', 180, 112)],
    'A pot of sea water stands in the sun. A sheet is stretched over it with a pebble in the middle. Under the pebble stands an empty cup, into which drops fall.'))

# ---------- C4 Separating what does not dissolve ----------
from chemg9c04 import funnel, OIL, WATER as W_
def tube_(x, y, h, w, layers):
    """A test tube standing at (x, y): layers from the bottom, (part of the height, colour)."""
    out, at = [], y + 1
    for part, c in layers: out.append(sw(x - w / 2 + 1, at, w - 2, h * part, c)); at += h * part
    return out + [ln([[x - w / 2, y + h], [x - w / 2, y + 6], [x - w / 4, y], [x + w / 4, y], [x + w / 2, y + 6], [x + w / 2, y + h]], 4, 2.6)]
pic('chem-g9-c4',
  scene=P(150, [dict(ellipse=[150, 78, 30, 52], c=3, fill=False), dict(area=[[150 + 26 * c, 78 + 50 * d] for c, d in ((1, 0), (.87, .5), (.5, .87), (0, 1), (-.5, .87), (-.87, .5), (-1, 0), (-.87, -.5), (-.5, -.87), (0, -1), (.5, -.87), (.87, -.5))], color='#fdfaf0'), dot(150, 84, 4, 3), dot(150, 72, 4, 3),
                ln([[28, 92], [70, 80], [150, 84], [230, 76], [272, 92]], 4, 1.8), ln([[28, 64], [70, 76], [150, 72], [230, 80], [272, 64]], 4, 1.8), ln([[28, 100], [28, 56]], 2, 8), ln([[272, 100], [272, 56]], 2, 8), ar(18, 78, 0, 78, 1, 3), ar(282, 78, 300, 78, 1, 3), ln([[150, 98], [150, 122]], 2, 6), tx('pull', 14, 112, 1), tx('a disc of paper', 186, 126, 4, 'start'), tx('blood', 112, 126, 2, 'end'), ln([[116, 124], [146, 112]], 2, 1.4), tx('two bits of wood and a string', 150, 6)],
    'A disc of paper hangs on a string between two bits of wood. When the string is pulled, the disc spins. A thin tube of blood is fixed to it.'),
  setup=P(170, [gl(0, 340, 24), *[z for i in (0, 1) for z in (sw(41 + 88 * i, 25, 48, 104, ('#c4a283', W_)[i]), *([sw(41 + 88 * i, 25, 48, 52, '#a9784c')] if i else []), ln([[52 + 88 * i, 160], [52 + 88 * i, 150], [40 + 88 * i, 138], [40 + 88 * i, 24], [90 + 88 * i, 24], [90 + 88 * i, 138], [78 + 88 * i, 150], [78 + 88 * i, 160]], 4, 3), sw(80 + 88 * i, 40, 7, 92, '#ffffff'), *[ln([[80 + 88 * i, 126 - 12 * k], [87 + 88 * i, 126 - 12 * k]], 4, 1.3) for k in range(7)])],
                ar(190, 77, 190, 129, 1, 2), ar(190, 129, 190, 77, 1, 2), tx('clear depth', 198, 98, 1, 'start'), tx('without alum', 65, 6), tx('with alum', 153, 6), ic('clock', 292, 116, 30), tx('every 5 minutes', 280, 148), tx('stir for a minute,', 270, 62), tx('then leave it alone', 270, 46)],
    'Two bottles of muddy water, each with a strip of marks. Without alum the water is brown all through. With alum the upper part is clear, and its depth is measured every five minutes.'),
  exit={'e2': P(150, [gl(0, 340, 18), *tube_(110, 20, 112, 36, [(.84, '#d6706c')]), *tube_(230, 20, 112, 36, [(.38, '#b3322f'), (.46, '#f4dc8e')]), tx('standing: 4 hours', 110, 2), tx('spinning: 3 minutes', 230, 2), tx('plasma', 256, 92, 4, 'start'), tx('red cells', 256, 40, 2, 'start'), ar(142, 74, 200, 74, 4, 2.5)],
      'Two tubes of blood. In the first it is red all through. In the second, after spinning, the red cells lie at the bottom and clear yellow plasma above them.')},
  puzzle=P(146, [gl(0, 340, 12), sw(49, 14, 62, 74, '#f7f3e6'), ln([[66, 124], [66, 112], [48, 98], [48, 13], [112, 13], [112, 98], [94, 112], [94, 124]], 4, 3), big('?', 80, 42, 30, 2), tx('milk, 4% fat', 80, -4),
                ar(136, 54, 196, 54, 4, 3), sw(222, 14, 96, 40, '#f6dd7a'), ln([[222, 14], [318, 14], [318, 54], [222, 54], [222, 14]], 4, 2.6), tx('butter', 270, 28), tx('500 g, 82% fat', 270, 66)],
    'A bottle of milk with 4 per cent fat, with a question mark on it, beside a pack of 500 grams of butter with 82 per cent fat.'))

# ---------- A1 Fractional distillation and column chromatography ----------
pic('chem-g9-a1',
  scene=P(176, [gl(0, 340, 12), ic('barrel', 40, 14, 56, 4), tx('crude oil', 40, 76), ar(74, 40, 122, 40, 2, 4), sw(130, 13, 42, 146, '#dfe6f1'), ln([[130, 13], [130, 160], [172, 160], [172, 13]], 4, 3.4), big('?', 151, 78, 28, 2),
                *[z for i, (n, i_, w) in enumerate((('tar', None, 0), ('diesel', 'lorry', 54), ('jet fuel', None, 0), ('petrol', 'car', 48), ('cooking gas', 'flame', 15))) for z in (ar(174, 24 + 32 * i, 204, 24 + 32 * i, 4, 2), tx(n, 210, 20 + 32 * i, 4, 'start'), *([ic(i_, 312, 14 + 32 * i, w)] if i_ else []))]],
    'A barrel of crude oil goes into a tall tower. Out of it, from the bottom up, come tar, diesel, jet fuel, petrol and cooking gas.'),
  setup=P(170, [gl(0, 340, 14), *[z for k, (x, n) in enumerate(((44, 'rwrwwrrwwrwrrwwrwrwrrwrw'), (136, 'r.rw.r.rr.w.r..wr..r.w..'), (226, '..r...r.w.r....r...r....'))) for z in (box(x - 36, 16, 72, 92, 4, False), *[(dict(dot=[x - 24 + 16 * (j % 4), 28 + 14 * (j // 4)], c=2, r=5) if b == 'r' else dict(circle=[x - 24 + 16 * (j % 4), 28 + 14 * (j // 4), 5], c=4, fill=False)) for j, b in enumerate(n) if b != '.'], tx(('start', 'step 1', 'step 2')[k], x, 0))],
                ar(82, 62, 98, 62, 4, 2.5), ar(173, 62, 188, 62, 4, 2.5), tx('red moves up with 1, 2, 3, 4', 130, 146, 2), tx('white only with 1, 2', 130, 128, 4), box(286, 54, 40, 40, 4, False), *[dot(296 + 20 * a, 64 + 20 * b, 4, 3.2) for a in (0, 1) for b in (0, 1)], tx('one throw', 306, 34), tx('a bean', 306, 18)],
    'Three boxes of beans. At the start there are as many red as white ones. After step 1 there are eight red and four white. After step 2 there are five red and one white. A die decides which beans move up.'),
  exit={'e4': P(150, [*[z for i, (x, y) in enumerate(((70, 60), (240, 60))) for z in (sw(x - 15, 27, 30, 96, '#fbf9f2'), ln([[x - 15, 140], [x - 15, 26], [x, 14], [x + 15, 26], [x + 15, 140]], 4, 2.8), ln([[x, 14], [x, 4]], 4, 4))], sw(56, 60, 28, 12, '#e8862a'), sw(56, 84, 28, 12, '#d8b400'), sw(226, 40, 28, 12, '#d8b400'), tx('0.50 of the', 92, 64, 2, 'start'), tx("solvent's speed", 92, 48, 2, 'start'), tx('0.30', 92, 88, 4, 'start'), tx('later', 262, 90, 4, 'start')],
      'A silica column with two bands. The lower one moves at 0.50 of the speed of the solvent, the upper one at 0.30. Later the first has left, and the second is near the end.')},
  puzzle=P(160, [gl(0, 200, 10), dict(area=[[16 + 7 * i, 62 + 36 * math.sin(math.pi * (i / 18) ** 0.8)] for i in range(19)] + [[142 - 7 * i, 62 - 36 * math.sin(math.pi * ((18 - i) / 18) ** 0.8)] for i in range(19)], color='#57a65c'), ln([[2, 62], [138, 62]], 4, 2), *[ln([[34 + 20 * i, 62], [48 + 20 * i, 62 + d * 22]], 4, 1.3) for i in range(4) for d in (-1, 1)], tx('only green?', 82, 122),
                sw(236, 16, 40, 122, '#fbf9f2'), sw(236, 118, 40, 9, '#d8b400'), sw(236, 98, 40, 10, '#7cb342'), sw(236, 82, 40, 11, '#2f8f6a'), sw(236, 34, 40, 10, '#e8b23a'), ln([[236, 152], [236, 15], [256, 4], [276, 15], [276, 152]], 4, 3), tx('yellow', 284, 118, 4, 'start'), tx('two greens', 284, 92, 4, 'start'), tx('yellow', 284, 36, 4, 'start'), ar(158, 66, 222, 66, 4, 3)],
    'A green leaf, and beside it a glass column packed with chalk. The juice of the leaf has come apart into bands: yellow, two different greens, and another yellow.'))

# ---------- A2 How the electron, proton and neutron were found ----------
def packets(xs, y, t): return [z for x, n in zip(xs, t) for z in (box(x - 23, y, 46, 30, 4), ln([[x - 23, y + 30], [x, y + 16], [x + 23, y + 30]], 4, 1.8), tx(n, x, y - 14, 1))]
pic('chem-g9-a2',
  scene=P(166, [ln([[20, 70], [90, 70], [246, 18], [262, 26], [262, 142], [246, 150], [90, 98], [20, 98], [20, 70]], 4, 3), ln([[34, 78], [40, 90], [46, 78], [52, 90]], 2, 2.6), tx('a glowing wire', 14, 112, 2, 'start'), tx('nothing,', 184, 88, 4), tx('not even air', 184, 72, 4), big('?', 140, 76, 24, 2), sw(266, 34, 8, 100, '#9fd0a5'), *[ln([[x, 50], [x, 100]], 2, 4) for x in (292, 302, 312)], ln([[290, 103], [314, 103]], 2, 4), ic('ball', 326, 108, 13, 2), tx('a cricket match', 292, 6, 1)],
      'An old television tube from the side: a glass bottle with a glowing wire at its narrow end and a cricket match on the screen at its broad end. Between them there is nothing to be seen.'),
  setup=P(170, [gl(0, 340, 14), ic('scale', 84, 15, 112), box(62, 61, 46, 30, 4), ln([[62, 91], [85, 77], [108, 91]], 4, 1.8), tx('? coins', 85, 102, 2), *packets((202, 252, 302), 44, ('9.2 g', '15.4 g', '6.2 g')), tx('five packets, never opened', 246, 94, 4), tx('zero with an empty packet', 246, 118, 1)],
      'A paper packet with an unknown number of coins stands on a kitchen scale. Three more packets lie beside it, marked 9.2, 15.4 and 6.2 grams.'),
  exit={'e3': P(130, [ln([[30, 26], [310, 26], [318, 64], [310, 102], [30, 102], [22, 64], [30, 26]], 4, 2.4), ln([[170, 32], [170, 54]], 4, 7), ln([[170, 60], [170, 70]], 4, 7), ln([[170, 76], [170, 98]], 4, 7), tx('−', 170, 108, 1), ar(182, 86, 296, 86, 1, 2.6), tx('cathode rays', 240, 40, 1), ar(162, 57, 46, 57, 2, 2.6), tx('canal rays', 102, 80, 2)],
      'A tube with a cathode in the middle that has holes. Cathode rays fly to the right, canal rays through the holes to the left.')},
  puzzle=P(150, [tx('20 cm of lead', 80, 134, 4), sw(44, 22, 72, 100, '#8f9bb0'), *[ar(6, y, 40, y, 4, 2) for y in (42, 72, 102)], *[ar(120, y, 154, y, 4, 2) for y in (42, 72, 102)], tx('20 cm of wax', 256, 134, 4), sw(220, 22, 72, 100, '#f6ecd2'), *[ar(182, y, 216, y, 4, 2) for y in (42, 72, 102)], ar(296, 72, 330, 72, 4, 2), tx('neutrons', 170, 2, 1)],
      'Three neutron rays go through a thick block of lead and all come out again. Three go into an equally thick block of wax and only one comes out.'))

# ---------- C6 Bohr's atom: protons, neutrons and shells ----------
def spiral(x, y, r, turns=3.2, n=90): return [ln([[x + r * (1 - i / n) * math.cos(2 * math.pi * turns * i / n), y + r * (1 - i / n) * math.sin(2 * math.pi * turns * i / n)] for i in range(n + 1)], 1, 1.8)]
def beads(x, y, r, n=17): return [z for i in range(n) for a in (math.pi + math.pi * i / (n - 1),) for z in (dict(ellipse=[x + r * math.cos(a), y + .8 * r * math.sin(a), 5.6, 5.6], c=2, fill=True), dict(dot=[x + r * math.cos(a), y + .8 * r * math.sin(a)], c=2, r=1.6))]
def coins(x, y, n): return [z for i in range(n) for z in (dict(ellipse=[x + 21 * (i % 5), y + 15 * (i // 5), 9, 6], c=2, fill=True),)]
pic('chem-g9-c6',
  scene=P(160, [*beads(86, 122, 62), tx('4000 years old, and still gold', 90, 40, 2), *spiral(258, 92, 52), dot(258, 92, 2, 7), dot(310, 92, 1, 5), tx('should collapse at once', 258, 14, 1)],
      'On the left a string of gold beads, 4000 years old. On the right an electron that spirals into a nucleus, as the old physics said it should.'),
  setup=P(178, [gl(0, 340, 14), ic('scale', 86, 15, 120), *coins(48, 72, 4), dot(140, 71, 4, 2), dot(132, 69, 4, 2), tx('helium-4: 4 coins, 2 seeds', 106, 98, 4), *coins(232, 34, 10), *[dot(236 + 12 * i, 68, 4, 2) for i in range(5)], tx('boron-10', 274, 84, 4), tx('coin: proton or neutron', 252, 152, 2), tx('sesame seed: electron', 252, 132, 4)],
      'Four coins and two sesame seeds lie on a kitchen scale: a model of helium-4. Beside it ten coins and five seeds: boron-10.'),
  exit={'e2': P(120, [box(118, 14, 104, 90, 3), big('Fe', 184, 42, 40), big('56', 138, 78, 18, 2), big('26', 138, 26, 18, 1)], 'The symbol of an iron atom: Fe with 56 at the top left and 26 at the bottom left.')},
  puzzle=P(136, [*[z for i, n in enumerate(range(40, 47)) for z in ((box(12 + 46 * i, 62, 40, 44, 1 if n != 43 else 2, n != 43), big(str(n), 32 + 46 * i, 78, 17, 1 if n != 43 else 2)))], *[tx(s, 32 + 46 * i, 46, 4) for i, s in enumerate(('Zr', 'Nb', 'Mo', '?', 'Ru', 'Rh', 'Pd'))], tx('nobody has seen number 43', 170, 118, 2), tx('Moseley, 1913', 170, 16, 4)],
      'A row of seven seats, numbered 40 to 46, with the symbols of elements. The seat number 43 is empty.'))

# ---------- C7 Electron shells and valency ----------
pic('chem-g9-c7',
  scene=P(172, [*shells(82, 100, [2, 8], 'Ne', 24, 22, 1, 4, 2, 4.4), tx('number 10: does nothing', 82, 6, 4), *shells(256, 100, [2, 8, 1], 'Na', 20, 17, 1, 4, 2, 4), tx('number 11: burns on water', 256, 6, 2), ic('flame', 326, 116, 24, 2)],
      'Two atoms side by side. Neon, number 10, has two full shells. Sodium, number 11, has the same two shells and one lonely electron in a third.'),
  setup=P(190, [*[dict(circle=[92, 96, 26 * k], c=4, fill=False, dash=True) for k in (1, 2, 3)], dot(92, 96, 2, 5), *[circ(92 + 26 * math.cos(math.pi * i / 3), 96 + 26 * math.sin(math.pi * i / 3), 12, 2) for i in range(6)], *[circ(92 + 52 * math.cos(math.pi * i / 6 + .1), 96 + 52 * math.sin(math.pi * i / 6 + .1), 12, 1) for i in range(12)], tx('ring 1: 6 coins', 190, 146, 2, 'start'), tx('ring 2: 12 coins', 190, 122, 1, 'start'), tx('ring 3: how many?', 190, 98, 4, 'start'), tx('middles on the line,', 190, 60, None, 'start'), tx('each touching the next', 190, 44, None, 'start')],
      'Circles drawn round a point, one, two and three coin widths away. Six coins fit on the first and twelve on the second.'),
  exit={'e1': P(150, [*shells(100, 78, [0, 0, 0], 'Si', 24, 20, 1, 4, 2, 4.4), tx('number 14', 190, 92, 2, 'start'), tx('14 electrons to place', 190, 70, 1, 'start')], 'A silicon nucleus with three empty shells, and 14 electrons to place.')},
  puzzle=P(150, [gl(0, 340, 32), ln([[60, 124], [60, 34], [130, 34], [130, 124]], 4, 3), sw(62, 36, 66, 74, '#cfe6f7'), circ(95, 98, 9, 2), ar(170, 98, 110, 98, 2, 2.4), tx('one small bubble is left', 176, 93, 2, 'start'), ln([[74, 60], [90, 60]], 4, 3), ln([[100, 60], [116, 60]], 4, 3), tx('ϟ', 95, 55, 2), tx('Cavendish, 1785', 176, 40, 4, 'start')],
      'A glass vessel in which electric sparks jump through a gas. One small bubble of gas is left at the top.'))

# ---------- A3 Light from atoms ----------
from chemg9a03 import lines as spectral, rain, H_, HE
pic('chem-g9-a3',
  scene=P(170, [dict(area=[[0, 0], [0, 170], [340, 170], [340, 0]], color='#1c2740'), dict(ellipse=[84, 104, 43, 43], c=2, fill=False), dict(area=[[84 + 40 * math.cos(i * math.pi / 18), 104 + 40 * math.sin(i * math.pi / 18)] for i in range(36)], color='#0a0f1c'), *[dict(area=[[84 + 40 * math.cos(a), 104 + 40 * math.sin(a)], [84 + 58 * math.cos(a + .08), 104 + 58 * math.sin(a + .08)], [84 + 40 * math.cos(a + .2), 104 + 40 * math.sin(a + .2)]], color='#ff7a4d') for a in (.3, 1.9, 3.6, 5.1)], *spectral(176, 88, 150, 34, (434, 486, 588, 656)), ar(246 + 14.5, 58, 246 + 14.5, 84, 2, 2.6), big('?', 246 + 14.5, 34, 22, 2)],
      'The dark Sun during an eclipse, with red flames at its edge. Beside it the lines of their light: violet, blue-green, red, and a yellow one with a question mark.'),
  setup=P(184, [gl(0, 340, 12), dict(ellipse=[150, 18, 74, 6], c=4, fill=True), sw(164, 15, 14, 6, '#ffffff'), ln([[70, 134], [330, 134]], 1, 3), ic('phone', 172, 140, 22), ar(172, 132, 172, 28, 4, 2.4), ar(172, 24, 226, 130, 2, 2), ar(172, 24, 206, 130, 4, 2), *[sw(206 + 2 * i, 129, 2.4, 6, c) for i, c in enumerate(('#5b3fd0', '#2f63d8', '#19a7a0', '#3d9a45', '#8fc031', '#d8b400', '#e8862a', '#e0552a', '#cf3b3b', '#b22a2a'))], tx('phone behind a small hole', 6, 156, 4, 'start'), tx('red edge', 236, 114, 2, 'start'), tx('CD with a small window', 232, 26, 4, 'start'), ar(84, 40, 84, 131, 1, 1.8), ar(84, 110, 84, 27, 1, 1.8), tx('height', 78, 78, 1, 'end')],
      'A phone lamp shines through a small hole in a sheet of paper straight down on a CD. The CD sends light back up at an angle, and a small rainbow appears on the underside of the paper.'),
  exit={'e2': P(116, [tx('A', 20, 78, 4), *spectral(40, 66, 290, 34, H_), tx('B', 20, 26, 4), *spectral(40, 14, 290, 34, sorted(H_ + HE))], 'Two line spectra. A has four lines: two violet, one blue-green, one red. B has the same four and seven more, among them a bright yellow one.')},
  puzzle=P(140, [gl(0, 340, 16), dict(area=[[0, 16], [0, 140], [340, 140], [340, 16]], color='#4a3d18'), dict(area=[[40, 120], [4, 16], [336, 16], [300, 120]], color='#e2ab2c'), *[z for i, c in enumerate(('#241c10', '#241c10', '#ffd65c')) for z in (dict(area=[[26 + 106 * i, 24], [26 + 106 * i, 40], [44 + 106 * i, 42], [54 + 106 * i, 56], [84 + 106 * i, 56], [96 + 106 * i, 42], [108 + 106 * i, 38], [108 + 106 * i, 24]], color=c), dict(area=[[40 + 106 * i + 9 * math.cos(k * .5), 23 + 9 * math.sin(k * .5)] for k in range(13)], color='#15110a'), dict(area=[[92 + 106 * i + 9 * math.cos(k * .5), 23 + 9 * math.sin(k * .5)] for k in range(13)], color='#15110a'))], *[big(t, 66 + 106 * i, 70, 15) for i, t in enumerate(('red?', 'blue?', 'white?'))]],
      'Three cars under a yellow street lamp. The first two, which are red and blue by day, look black. The third, which is white, looks yellow.'))

# ---------- C8 Isotopes and isobars ----------
import random as _r
_r.seed(8)
_peas = [(40 + 120 * _r.random(), 44 + 26 * _r.random(), i % 3 == 0) for i in range(34)]
pic('chem-g9-c8',
  scene=P(170, [box(20, 40, 96, 110, 1), tx('17', 34, 126, 1), big('Cl', 68, 84, 38, 1), tx('35.5', 68, 56, 2), tx('chlorine in the table', 68, 16, 4), ar(124, 96, 166, 96, 4, 2.6), circ(228, 94, 54, 4), tx('17 protons', 228, 98, 2), tx('18.5 neutrons?', 228, 80, 1), tx('half a neutron?', 228, 16, 2), big('?', 310, 84, 38, 2)],
      'The box of chlorine from a table of the elements, with 17 and 35.5. Beside it a nucleus with 17 protons and 18.5 neutrons, and a question mark.'),
  setup=P(176, [gl(0, 340, 14), ln([[24, 80], [40, 36], [160, 36], [176, 80]], 4, 4), *[circ(x, y, 8 if b else 5, 4 if b else 2) for x, y, b in sorted(_peas, key=lambda p: -p[1])], box(66, 14, 68, 20, 4), tx('30 g', 100, 20, 1), tx('100 chickpeas', 100, 96, 4), circ(216, 130, 8, 4), tx('large: kabuli chana', 232, 126, None, 'start'), circ(216, 104, 5, 2), tx('small: kala chana', 232, 100, None, 'start'), tx('always 100 in all', 212, 66, 4, 'start'), tx('change the share', 212, 46, 4, 'start')],
      'A bowl with large pale and small brown chickpeas on a kitchen scale that shows 30 grams.'),
  exit={'e3': P(170, [ln([[40, 34], [310, 34]], 4, 2.6), box(90, 34, 50, 108, 1), box(210, 34, 50, 12, 2), tx('90 atoms', 115, 150, 1), tx('10 atoms', 235, 54, 2), tx('mass 20', 115, 14), tx('mass 22', 235, 14)], 'Two bars: 90 atoms with the mass 20 and 10 atoms with the mass 22.')},
  puzzle=P(160, [gl(0, 340, 12), *[z for x in (60, 210) for z in (sw(x + 2, 16, 76, 92, '#cfe6f7'), ln([[x, 134], [x, 14], [x + 80, 14], [x + 80, 134]], 4, 3))], sw(85, 86, 30, 26, '#f4faff'), ln([[85, 86], [115, 86], [115, 112], [85, 112], [85, 86]], 1, 2.4), sw(235, 17, 30, 26, '#f4faff'), ln([[235, 17], [265, 17], [265, 43], [235, 43], [235, 17]], 2, 2.4), tx('floats', 100, 142, 1), tx('sinks', 250, 142, 2)],
      'Two glasses of water, each with an ice cube. In the first the ice floats, in the second it lies on the bottom.'))


# ---------- C9 The laws of chemical combination ----------
def bigflask(x, y, h=100, r=34, fill='#f4e3a6', level=.5):
    """A conical flask h tall standing at y, its middle at x."""
    lv = h * .62 * level; k = r - (r - 9) * level
    return [dict(area=[[x - r, y + 1], [x - k, y + lv], [x + k, y + lv], [x + r, y + 1]], color=fill), ln([[x - 9, y + h], [x - 9, y + h * .62], [x - r, y], [x + r, y], [x + 9, y + h * .62], [x + 9, y + h]], 4, 2.6)]
pic('chem-g9-c9',
  scene=P(160, [gl(0, 340, 20), ic('candle', 60, 22, 14), tx('1 gram', 60, 122, 2), ar(110, 66, 160, 66, 4, 3), tx('10 minutes', 135, 82, 4), dict(ellipse=[220, 25, 24, 5], c=4, fill=True), tx('a little wax', 220, 4, 4), big('?', 220, 74, 40, 2), tx('where is the rest?', 278, 120, 1)],
      'A birthday candle of one gram burns. Ten minutes later only a flat puddle of wax is left, and a question mark stands above it.'),
  setup=P(176, [gl(0, 340, 12), ic('scale', 128, 13, 150), dict(area=[[74, 76], [58, 122], [150, 122], [134, 76]], color='#f7f0cf'), ln([[58, 128], [74, 74], [134, 74], [150, 128]], 4, 3), sw(160, 74, 40, 4, '#ffffff'), ln([[158, 73], [202, 73]], 4, 1.6), dict(area=[[164, 77], [180, 92], [196, 77]], color='#ffffff'), ln([[164, 77], [180, 92], [196, 77]], 4, 1.4), tx('300 mL of vinegar', 104, 142, 2), tx('soda on paper', 212, 86, 1, 'start'), tx('both on the scale,', 212, 52, 4, 'start'), tx('before and after', 212, 34, 4, 'start'), *[circ(84 + 12 * i, 112 - 6 * (i % 2), 2.4, 4, False) for i in range(5)]],
      'A kitchen scale carries a wide bowl of vinegar and beside it a small heap of baking soda on a piece of paper.'),
  exit={'e2': P(130, [gl(0, 340, 18), ic('nail', 80, 66, 14, rot=90, mid=True), tx('new', 80, 26, 4), ic('nail', 250, 66, 14, rot=90, mid=True), *[dict(ellipse=[205 + 13 * i, 66 + 5 * math.sin(i * 2.1), 7, 5], c=2, fill=True) for i in range(8)], tx('a month in the rain', 250, 26, 2), ar(144, 66, 184, 66, 4, 3)], 'A new nail, and the same nail after a month in the rain, covered with rust.')},
  puzzle=P(228, [gl(0, 340, 12), *[z for x, h, t, u in ((74, 60, '2.3 kg', '90.7 kg of soil'), (252, 128, '77 kg', '60 g less soil')) for z in (ic('tree', x, 58, h), dict(area=[[x - 34, 56], [x - 26, 15], [x + 26, 15], [x + 34, 56]], color='#8a6440'), ln([[x - 36, 58], [x - 27, 14], [x + 27, 14], [x + 36, 58]], 4, 2.6), tx(t, x - 38 - h * .2, 58 + h * .62, 3, 'end'), tx(u, x, -4, 4))], ar(128, 40, 196, 40, 4, 3), tx('5 years', 162, 50, 4), tx('only rain water', 162, 20, 1)],
      'A small willow in a pot of soil. Five years later it is a large tree in the same pot, and almost no soil is missing.'))

# ---------- C10 Covalent bonds and molecules ----------
def rice(x, y, h=44): return [ln([[x, y], [x + d * .35, y + h * .6], [x + d, y + h * (1 - abs(d) / 60)]], 3, 2) for d in (-13, -6, 1, 7, 14)] + [dot(x + 14 + i, y + h * (1 - 14 / 60) - 5 * i, 2, 1.8) for i in range(3)]
def scat(i, k=0): v = math.sin(i * 12.9898 + k * 78.233 + 1.7) * 43758.5453; return v - math.floor(v)
def pairn(x, y, r=8): return [circ(x - r * .8, y, r, 1), circ(x + r * .8, y, r, 1), tx('N', x - r * .8, y - 4, s=11), tx('N', x + r * .8, y - 4, s=11)]
def chain(x, y, n, d=30):
    """A chain of n carbon balls with all its hydrogen balls."""
    at = [(x + i * d, y) for i in range(n)]; h = [(x - d * .72, y), (x + (n - 1) * d + d * .72, y)] + [(px, y + s * d * .72) for px, _ in at for s in (-1, 1)]
    return [ln([[x - d * .72, y], [x + (n - 1) * d + d * .72, y]], 4, 2.4), *[ln([[px, y - d * .72], [px, y + d * .72]], 4, 2.4) for px, _ in at], *[circ(a, b, 5.5, 2) for a, b in h], *[circ(a, b, 10, 4) for a, b in at]]
pic('chem-g9-c10',
  scene=P(176, [gl(0, 340, 18), sw(0, 19, 220, 10, '#bfe0f2'), *[rice(26 + 36 * i, 22) for i in range(6)], *[z for x, y in ((40, 150), (104, 124), (166, 156), (226, 128), (292, 152), (60, 98), (150, 92), (300, 112)) for z in pairn(x, y)], dict(area=[[256, 20], [250, 74], [262, 82], [310, 82], [322, 74], [316, 20]], color='#e8dcc0'), ln([[256, 20], [250, 74], [262, 82], [310, 82], [322, 74], [316, 20], [256, 20]], 4, 2.2), big('N', 286, 52, 24, 2), tx('for sale', 286, 27, 2)],
      'Rice plants in a wet field. The air above them is full of nitrogen molecules, pairs of N atoms. Beside the field stands a sack with nitrogen for sale.'),
  setup=P(150, [*chain(42, 88, 1), *chain(122, 88, 2), *chain(238, 88, 3), tx('1 carbon', 42, 34, 4), tx('2 carbon', 137, 34, 4), tx('3 carbon', 268, 34, 4), tx('dark balls: 4 sticks each', 90, 138, 4), tx('light balls: 1 stick each', 256, 138, 2), tx('count the light balls each time', 170, 8, 1)],
      'Models from clay balls and toothpicks. One dark ball with four light balls on sticks, then two dark balls in a row, then three, each with light balls on all free sticks.'),
  puzzle=P(180, [*[ln([[170 + 13 * math.cos(a), 92 + 13 * math.sin(a)], [170 + 38 * math.cos(a), 92 + 38 * math.sin(a)]], 1, 3) for a in (.5, 2.2, 3.7, 5.2)], *[z for a in (.5, 2.2, 3.7, 5.2) for q in (-.75, 0, .75) for z in (ln([[170 + 50 * math.cos(a) + 12 * math.cos(a + q * 1.5), 92 + 50 * math.sin(a) + 12 * math.sin(a + q * 1.5)], [170 + 84 * math.cos(a + q * .8), 92 + 78 * math.sin(a + q * .8)]], 1, 2.4),)], *[z for a in (.5, 2.2, 3.7, 5.2) for z in (circ(170 + 50 * math.cos(a), 92 + 50 * math.sin(a), 12, 4), tx('C', 170 + 50 * math.cos(a), 88 + 50 * math.sin(a)))], circ(170, 92, 13, 2), tx('C', 170, 88), tx('and so on', 292, 92, 4), tx('and so on', 44, 92, 4), big('?', 318, 130, 26, 2)],
      'A carbon atom joined to four others, each of which has three more bonds that lead outwards. Beside it the words: and so on, and a question mark.'))

# ---------- A4 Lewis structures and the octet rule ----------
def tilt(cx, cy, a, l=58, w=21, c=2):
    """A balloon whose knot is at (cx, cy), pointing at a degrees."""
    q = math.radians(a); ux, uy = math.cos(q), math.sin(q); pts = []
    for i in range(25):
        t = 2 * math.pi * i / 24; u = l * .56 + l * .46 * math.cos(t); v = w * math.sin(t) * (1 + .18 * math.cos(t)); pts.append([cx + u * ux - v * uy, cy + u * uy + v * ux])
    return [dict(area=pts, color='#e9a08c' if c == 2 else '#9db9ee'), ln(pts + [pts[0]], c, 1.8), ln([[cx, cy], [cx + ux * l * .12, cy + uy * l * .12]], 4, 2.4)]
pic('chem-g9-a4',
  scene=P(170, [gl(0, 340, 16), circ(104, 76, 48, 2), *[dot(104 + 40 * scat(i, 1) ** .5 * math.cos(6.28 * scat(i, 2)), 76 + 40 * scat(i, 1) ** .5 * math.sin(6.28 * scat(i, 2)), 2, 3) for i in range(18)], circ(236, 76, 48, 4, False), *[dot(236 + 40 * scat(i, 5) ** .5 * math.cos(6.28 * scat(i, 6)), 76 + 40 * scat(i, 5) ** .5 * math.sin(6.28 * scat(i, 6)), 4, 2.4) for i in range(14)], ln([[150, 86], [190, 86]], 4, 2.6), ln([[150, 66], [190, 66]], 4, 2.6), ln([[170, 66], [170, 86]], 1, 4), tx('dark red gas', 104, 136, 2), tx('xenon', 236, 136, 4), tx('thin glass wall', 170, 0, 1), ar(170, 14, 170, 62, 1, 1.8), big('?', 170, 102, 26, 2), tx('Vancouver, 1962', 170, 154, 4)],
      'Two glass bulbs joined by a tube with a thin glass wall in it. One bulb holds a dark red gas, the other xenon, which has no colour.'),
  setup=P(190, [*tilt(104, 100, 90), *tilt(104, 100, 205, c=1), *tilt(104, 100, 335), *tilt(104, 100, 270, 40, 17, 1), dot(104, 100, 4, 4), ln([[150, 150], [122, 108], [160, 92]], 3, 3), tx('strip of card', 166, 152, 3, 'start'), dict(area=[[210 + 54 + 54 * math.cos(math.pi * i / 20), 34 + 54 * math.sin(math.pi * i / 20)] for i in range(21)], color='#e6ecf7'), ln([[210, 34], *[[264 + 54 * math.cos(math.pi * (20 - i) / 20), 34 + 54 * math.sin(math.pi * (20 - i) / 20)] for i in range(21)], [210, 34]], 4, 2), *[ln([[264 + 54 * math.cos(math.pi * i / 6), 34 + 54 * math.sin(math.pi * i / 6)], [264 + 46 * math.cos(math.pi * i / 6), 34 + 46 * math.sin(math.pi * i / 6)]], 4, 1.8) for i in range(1, 6)], tx('protractor', 264, 14, 4), tx('4 balloons, tied at the knots', 104, 12, 2)],
      'Four balloons of the same size tied together at their knots, pointing away from each other. A folded strip of card is opened along two of them. A protractor lies beside them.'),
  puzzle=P(170, [*[z for x, col, wa in ((96, '#efe0c4', '#d8ecfa'), (244, '#a4561f', '#f7d9c8')) for z in (sw(x - 46, 18, 92, 74, wa), ln([[x - 48, 116], [x - 48, 16], [x + 48, 16], [x + 48, 116]], 4, 3), sw(x - 13, 30, 26, 100, col), ln([[x - 13, 130], [x - 13, 34], [x - 8, 28], [x + 8, 28], [x + 13, 34], [x + 13, 130], [x - 13, 130]], 4, 2.4))], ic('icecube', 66, 72, 18), ic('icecube', 128, 66, 18), tx('in ice', 96, 146, 1), tx('in hot water', 244, 146, 2), tx('one and the same tube', 170, 0, 4)],
      'The same sealed tube twice. In a glass with ice its gas is almost colourless. In a glass of hot water it is dark brown.'))

# ---------- C11 Ions and ionic compounds ----------
pic('chem-g9-c11',
  scene=P(156, [gl(0, 340, 20), sw(18, 22, 74, 34, '#cfe6f7'), ln([[16, 78], [16, 21], [94, 21], [94, 78]], 4, 3), box(42, 50, 24, 18, 4), ic('flame', 54, 68, 24, 2), tx('sodium', 55, 4, 4), big('+', 114, 48, 26), dict(area=[[136, 22], [136, 88], [206, 88], [206, 22]], color='#d9e6a8'), ln([[136, 100], [136, 21], [206, 21], [206, 100], [136, 100]], 4, 3), tx('chlorine', 171, 4, 3), ar(218, 56, 252, 56, 4, 3), dict(area=[[266, 21], [272, 82], [316, 82], [322, 21]], color='#f3f6fb'), ln([[266, 21], [272, 82], [316, 82], [322, 21], [266, 21]], 4, 2.6), ln([[270, 82], [276, 98], [312, 98], [318, 82]], 4, 2.6), *[dot(282 + 12 * i, 90, 4, 1.8) for i in range(3)], tx('on your table', 294, 4, 1), tx('burns in water', 54, 112, 2), tx('a poison gas', 171, 112, 2), big('?', 294, 112, 24, 2)],
      'A piece of sodium burns on water. A jar holds yellow-green chlorine, a poisonous gas. An arrow leads from the two to a salt shaker, with a question mark.'),
  setup=P(198, [gl(0, 340, 10), sw(42, 12, 76, 62, '#d6eafa'), ln([[40, 98], [40, 11], [120, 11], [120, 98]], 4, 3), ln([[28, 104], [132, 104]], 2, 5), *[z for x in (62, 98) for z in (ln([[x, 128], [x, 34]], 4, 5), ln([[x, 34], [x, 26]], 1, 2.4), ln([[x, 128], [x, 134]], 1, 2.4))], ln([[62, 134], [62, 164], [176, 164]], 3, 2.4), ln([[98, 134], [98, 148], [156, 148], [156, 70], [186, 70]], 3, 2.4), box(178, 154, 52, 20, 2), box(234, 154, 52, 20, 2), tx('2 × 1.5 V', 232, 180), ln([[288, 164], [316, 164], [316, 76]], 3, 2.4), circ(286, 74, 30, 1, False), tx('mA', 286, 70, 1), ln([[186, 70], [256, 74]], 3, 2.4), tx('3 cm', 80, 112, 2), tx('water and', 128, 52, 1, 'start'), tx('baking soda', 128, 35, 1, 'start'), tx('pencil leads', 164, 108, 4, 'start'), tx('10 seconds only', 268, 22, 2)],
      'Two pencils stick through a card on a glass of water, 3 cm apart. Wires lead from their upper points to two small cells and a meter that shows milliamperes.'),
  exit={'e3': P(140, [gl(0, 340, 16), ic('burner', 66, 18, 62), ln([[34, 92], [40, 90], [92, 90], [98, 92]], 4, 4), dict(area=[[42, 92], [54, 102], [78, 102], [90, 92]], color='#f3f6fb'), ln([[42, 92], [54, 102], [78, 102], [90, 92]], 4, 1.6), tx('salt', 66, 112, 1), tx('kitchen stove: about 500 °C', 128, 84, 4, 'start'), tx('still solid', 128, 58, 2, 'start')], 'A little salt in a pan over a flame at about 500 °C. It is still solid.')},
  puzzle=P(168, [gl(0, 340, 84), gl(0, 340, 6), ic('lorry', 58, 87, 84), *[dot(112 + 8 * i, 90 + 3 * (i % 3), 4, 1.8) for i in range(6)], tx('icy road', 60, 150, 1), ic('tree', 250, 86, 56), *[dot(228 + 9 * i, 89, 4, 1.8) for i in range(5)], tx('palm', 306, 116, 3), ic('kettle', 60, 9, 48), tx('boiling water', 132, 38, 2, 'start'), box(262, 34, 30, 40, 1), ln([[277, 34], [277, 12], [306, 12]], 4, 2.4), tx('drip', 312, 50, 1)],
      'Four uses of salt: a lorry spreads it on an icy road, it lies at the foot of a palm, it goes into boiling water, and it is in a drip.'))

# ---------- C13 Molecular mass and formula unit mass ----------
pic('chem-g9-c13',
  scene=P(170, [gl(0, 340, 16), dict(area=[[46, 18], [38, 122], [52, 134], [128, 134], [142, 122], [134, 18]], color='#eef3fb'), ln([[46, 18], [38, 122], [52, 134], [128, 134], [142, 122], [134, 18], [46, 18]], 4, 2.6), tx('UREA', 90, 112, 1), big('46', 90, 72, 34, 2), tx('% nitrogen', 90, 47, 2), tx('50 kg', 90, 26, 4), *[rice(188 + 36 * i, 18, 52) for i in range(4)], tx('how can they know?', 240, 126, 4), big('?', 240, 88, 30, 2)],
      'A sack of urea, 50 kg, with a large 46 per cent nitrogen printed on it. Beside it stand rice plants and a question mark.'),
  setup=P(170, [gl(0, 340, 14), *[z for x, h in ((56, 20), (150, 14)) for z in (dict(ellipse=[x, 26, 40, 6], c=4, fill=True), *[dict(area=[[x - 28 + 11 * i, 30], [x - 23 + 11 * i, 30 + h * (.7 + .3 * (i % 2))], [x - 17 + 11 * i, 30]], color='#e6f1fb' if h > 15 else '#f4f4f4') for i in range(5)], *[ln([[x - 28 + 11 * i, 30], [x - 23 + 11 * i, 30 + h * (.7 + .3 * (i % 2))], [x - 17 + 11 * i, 30]], 4, 1.4) for i in range(5)])], ar(98, 40, 112, 40, 4, 2.4), tx('clear crystals', 56, 66, 1), tx('white, crumbly', 156, 66, 4), ic('sun', 106, 118, 34), tx('warm and dry,', 200, 146, 2, 'start'), tx('below 30 °C', 200, 128, 2, 'start'), ic('scale', 276, 15, 84), tx('weigh every day', 276, 78, 1)],
      'Clear washing soda crystals on a plate. After some days in a warm, dry place they are white and crumbly. A kitchen scale stands beside them.'),
  exit={'e4': P(124, [circ(110, 66, 34, 2), circ(66, 40, 14, 1), circ(154, 40, 14, 1), tx('O 16', 110, 62), tx('H 1', 66, 36), tx('H 1', 154, 36), tx('two of three atoms', 206, 84, 1, 'start'), tx('are hydrogen', 206, 66, 1, 'start'), tx('and by mass?', 206, 40, 2, 'start')], 'A water molecule: a large oxygen atom with 16 and two small hydrogen atoms with 1 each. Two of three atoms are hydrogen. And by mass?')},
  puzzle=P(170, [gl(0, 340, 16), *[z for x, t in ((66, 'harmless'), (170, 'poison'), (274, 'ripens bananas')) for z in (dict(area=[[x - 24, 18], [x - 24, 104], [x - 12, 118], [x + 12, 118], [x + 24, 104], [x + 24, 18]], color='#dfe7f5'), ln([[x - 24, 18], [x - 24, 104], [x - 12, 118], [x + 12, 118], [x + 24, 104], [x + 24, 18], [x - 24, 18]], 4, 2.6), box(x - 7, 118, 14, 12, 4), big('28', x, 56, 24, 2), tx(t, x, 144, 4))]],
      'Three gas cylinders, and on each the number 28. One gas is harmless, one is a poison, and one ripens bananas.'))

# ---------- A5 Metallic bonding ----------
pic('chem-g9-a5',
  scene=P(176, [gl(0, 340, 24), ic('hammer', 66, 84, 74, rot=-30, mid=True), dict(area=[[20, 26], [20, 30], [130, 30], [130, 26]], color='#c7ced9'), ln([[20, 26], [20, 30], [130, 30], [130, 26], [20, 26]], 4, 1.4), tx('silver: thinner and thinner', 80, 6, 4), ic('hammer', 236, 84, 74, rot=-30, mid=True), *[dict(area=[[196 + 15 * i, 26], [200 + 15 * i, 36 + 5 * (i % 3)], [208 + 15 * i, 28]], color='#f0f4fa') for i in range(8)], *[ln([[196 + 15 * i, 26], [200 + 15 * i, 36 + 5 * (i % 3)], [208 + 15 * i, 28], [196 + 15 * i, 26]], 4, 1.4) for i in range(8)], tx('salt: powder', 252, 6, 2), tx('the same blow', 170, 160, 1)],
      'A hammer beats a piece of silver into a thin sheet. The same hammer breaks a salt crystal into small pieces.'),
  setup=P(176, [gl(0, 340, 14), box(18, 60, 96, 96, 4), tx('30 cm', 66, 162, 1), tx('foil', 66, 104, 4), tx('900 cm²', 66, 42, 1), ar(124, 100, 160, 100, 4, 2.6), tx('fold', 142, 112, 4), ic('scale', 236, 16, 116), box(200, 78, 72, 16, 4), tx('1, 2, 3, 4, 5 sheets', 236, 104, 2), ic('scissors', 306, 140, 38)],
      'A sheet of aluminium foil, 30 cm by 30 cm, is folded to a small packet and laid on a kitchen scale. One to five sheets are weighed together.'),
  exit={'e5': P(130, [gl(0, 340, 14), ln([[24, 24], [60, 92], [84, 34], [112, 96], [146, 26]], 2, 6), tx('copper wire', 84, 112, 2), ln([[196, 28], [244, 60]], 4, 13), ln([[262, 60], [310, 30]], 4, 13), tx('chalk', 252, 112, 4)], 'A copper wire that has been bent to and fro several times, and a stick of chalk in two pieces.')},
  puzzle=P(170, [gl(0, 340, 14), ln([[56, 150], [56, 20], [136, 20], [136, 150]], 4, 3), sw(58, 22, 76, 84, '#e4eefb'), ln([[80, 160], [80, 50], [112, 50], [112, 160]], 3, 2.4), circ(96, 50, 11, 4), tx('mercury', 96, 28, 4), tx('liquid helium', 146, 72, 1, 'start'), tx('−269 °C', 146, 52, 1, 'start'), circ(262, 116, 34, 3, False), big('? Ω', 262, 108, 22, 2), tx('Leiden, 1911', 262, 28, 4)],
      'A drop of frozen mercury in a vessel of liquid helium at minus 269 degrees. Two wires lead out to a meter for the resistance, which shows a question mark.'))

# ---------- T2 A chemistry investigation of your own ----------
def fizzglass(x, y, w, h, c, n=7): return [sw(x - w / 2 + 2, y + 2, w - 4, h * .78, c), ln([[x - w / 2, y + h], [x - w / 2, y], [x + w / 2, y], [x + w / 2, y + h]], 4, 3), dict(ellipse=[x, y + 6, w * .24, 4], c=4, fill=True), *[circ(x - w * .34 + w * .68 * scat(i, x), y + 16 + h * .54 * scat(i, x + 9), 2.4, 4, False) for i in range(n)]]
pic('chem-g9-t2',
  scene=P(168, [gl(0, 340, 18), *fizzglass(86, 20, 66, 88, '#cfe6f7', 5), *fizzglass(250, 20, 66, 88, '#fbe0cf', 12), tx('cold water', 86, 4, 1), tx('warm water', 250, 4, 2), ic('stopwatch', 168, 48, 44), tx('twice as fast?', 168, 134, 2), tx('says who?', 168, 116, 4)],
      'Two glasses with a fizzing tablet, one with cold and one with warm water. Between them a stopwatch, and the question: twice as fast?'),
  setup=P(170, [gl(0, 340, 14), *fizzglass(86, 16, 76, 96, '#d6eafa', 9), ic('thermometer', 146, 18, 13), ic('stopwatch', 206, 18, 54), tx('200 mL', 86, 122, 1), tx('one whole tablet', 86, 140, 4), box(256, 18, 70, 96, 4, False), *[ln([[262, 98 - 14 * i], [320, 98 - 14 * i]], 4, 1.4) for i in range(6)], tx('°C', 276, 102, 1, s=11), tx('s', 306, 102, 2, s=11), tx('write it down at once', 252, 126, 2)],
      'A glass with 200 mL of water and one fizzing tablet, a thermometer, a stopwatch, and a sheet with a table for the readings.'),
  exit={'e3': P(150, [ln([[60, 134], [60, 26], [300, 26]], 4, 2.4), *[dot(x, y, 2, 5) for x, y in ((84, 122), (128, 86), (172, 68), (216, 50), (260, 45))], tx('which line would you draw?', 180, 6, 4)], 'Five points that fall steeply at first and then more gently, between two axes, without a line.')},
  puzzle=P(166, [gl(0, 340, 18), *[z for x, c, t, s in ((62, '#d6eafa', 'Oslo, laboratory', '60 s'), (170, '#fbe0cf', 'Mombasa', '38 s'), (278, '#cfe0f7', 'a hut in Nepal', '95 s')) for z in (*fizzglass(x, 20, 52, 66, c, 6), big(s, x, 104, 22, 2), tx(t, x, 4, 4))], tx('the same tablet, no mistake', 170, 142, 1)],
      'Three glasses with the same kind of tablet. In a laboratory in Oslo it takes 60 seconds, in Mombasa 38 seconds, and in a hut in Nepal 95 seconds.'))

# ========== the lessons for ICSE and IGCSE ==========
def gls_(x, y, c, w=52, h=60): return [sw(x - w / 2 + 2, y + 2, w - 4, h * .72, c), ln([[x - w / 2, y + h], [x - w / 2, y], [x + w / 2, y], [x + w / 2, y + h]], 4, 2.8)]
def fl(x, y, h, c1, c2): return [dict(area=[[x, y], [x - h * .3, y + h * .55], [x - h * .24, y + h], [x + h * .24, y + h], [x + h * .3, y + h * .55]][::-1], color=c1), dict(area=[[x, y + h * .3], [x - h * .15, y + h * .65], [x - h * .13, y + h], [x + h * .13, y + h], [x + h * .15, y + h * .65]][::-1], color=c2)]
def pan(x, y, w=92, c=None): return [*([sw(x - w / 2 + 4, y + 2, w - 8, 9, c)] if c else []), ln([[x - w / 2, y + 20], [x - w / 2 + 4, y], [x + w / 2 - 4, y], [x + w / 2, y + 20]], 4, 3.4), ln([[x + w / 2, y + 16], [x + w / 2 + 22, y + 20]], 4, 5)]
def bowl(x, y, w, h, c): return [dict(area=[[x - w * .42, y + h * .72], [x - w * .26, y + 3], [x + w * .26, y + 3], [x + w * .42, y + h * .72]], color=c), ln([[x - w / 2, y + h], [x - w * .28, y], [x + w * .28, y], [x + w / 2, y + h]], 4, 3)]

# ---------- X2 Balancing equations ----------
pic('chem-g9-x2',
  scene=P(172, [gl(0, 340, 18), *[z for x, c, k in ((86, 1, '#e4e9f1'), (250, 2, '#3a3f4a')) for z in (box(x - 44, 20, 88, 16, 4), *[z for i in range(3) for z in fl(x - 24 + 24 * i, 36, 27, *(('#3f7fe0', '#a8d0ff') if c == 1 else ('#f0a31c', '#ffe27a')))], sw(x - 34, 66, 68, 40, k), ln([[x - 36, 108], [x - 36, 64], [x + 36, 64], [x + 36, 108]], 4, 3), ln([[x - 46, 100], [x - 36, 100]], 4, 5), ln([[x + 36, 100], [x + 46, 100]], 4, 5))],
                tx('air holes clean', 86, 134, 1), tx('air holes blocked', 250, 134, 2), tx('blue flame', 86, 0, 1), tx('yellow flame, black pot', 250, 0, 2), tx('the same gas', 168, 156, 4)],
      'Two burners with the same gas. With clean air holes the flame is blue and the pot stays bright. With blocked air holes the flame is yellow and the pot is black.'),
  setup=P(178, [gl(0, 340, 14), ic('scale', 150, 16, 150), *bowl(122, 78, 100, 50, '#f1e6b4'), *[circ(98 + 48 * scat(i, 3), 118 + 18 * scat(i, 7), 3, 4, False) for i in range(9)], sw(188, 80, 26, 20, '#ffffff'), ln([[186, 108], [186, 78], [216, 78], [216, 108]], 4, 2.6), tx('vinegar', 122, 152, 1), tx('30 g of soda', 222, 120, 4), tx('weigh both,', 286, 92, 2), tx('before and after', 286, 74, 2)],
      'A large open bowl of vinegar and a cup with 30 g of baking soda stand together on a kitchen scale. It foams. Both are weighed before and after.'),
  exit={'e3': P(136, [gl(0, 340, 14), *gls_(70, 16, '#d6eafa'), *gls_(150, 16, '#d6eafa'), big('+', 110, 44, 22), ar(188, 48, 224, 48, 4, 2.6), *gls_(268, 16, '#eef2f7'), tx('AgNO₃ (aq)', 66, 84, None), tx('NaCl (aq)', 154, 84, None), tx('AgCl (s)', 268, 84, 2), big('?', 268, 34, 24, 2)], 'Two clear solutions, silver nitrate and sodium chloride, are poured together. What does the glass with silver chloride, a solid, look like?')},
  puzzle=P(186, [gl(0, 340, 14), ic('rocket', 62, 16, 64), tx('upper stage', 62, 0, 4), box(126, 36, 40, 26, 1), tx('hydrogen', 146, 70, 1), tx('1 kg', 146, 44, 1), box(196, 36, 40, 104, 2), tx('oxygen', 216, 148, 2), tx('5 kg', 216, 82, 2), dict(line=[[266, 36], [306, 36], [306, 166], [266, 166], [266, 36]], c=4, w=2, dash=True), tx('8 kg', 286, 98, 4), tx('in the tanks', 182, 0, 3), tx('the equation', 286, 0, 4)],
      'A rocket. For each kilogram of hydrogen its tanks hold 5 kilograms of oxygen. The equation asks for 8 kilograms.'))

# ---------- X3 Kinds of reaction ----------
pic('chem-g9-x3',
  scene=P(170, [gl(0, 340, 18), *[z for x, c, a, b, k in ((56, '#a5632a', 'sugar', 'brown', 2), (162, '#e6eaf1', 'salt', 'white', 4), (268, '#e6eaf1', 'baking soda', 'white', 4)) for z in (box(x - 30, 20, 60, 10, 4), *[ic('flame', x - 16 + 16 * i, 32, 16, 2) for i in range(3)], *pan(x, 56, 70, c), tx(a, x, 100, 1), tx(b, x, 0, k))], tx('is it still the same substance?', 170, 134, 3)],
      'Three pans over a flame. Sugar has turned brown. Salt and baking soda are as white as before. Is it still the same substance?'),
  setup=P(180, [gl(0, 340, 14), box(34, 16, 60, 10, 4), *[ic('flame', 48 + 16 * i, 28, 16, 2) for i in range(3)], *pan(64, 50, 78, '#e6eaf1'), ln([[70, 60], [96, 116]], 2, 6), tx('stir ten minutes', 74, 132, 4), ar(132, 48, 152, 48, 4, 2.4), ic('scale', 198, 16, 80), *pan(198, 50, 66, '#e6eaf1'), tx('weigh when cool', 200, 90, 1), *gls_(306, 16, '#c2412f', 46), tx('turmeric', 306, 104, 2), tx('turns red', 306, 86, 2)],
      'Baking soda is stirred in a pan over a small flame, weighed when it has cooled, and tested with turmeric, which turns red.'),
  exit={'e1': P(130, [gl(0, 340, 14), ic('candle', 60, 16, 28), tx('a candle', 60, 0, 4), dict(ellipse=[170, 22, 44, 6], c=4, fill=True), tx('melted wax', 170, 0, 1), sw(272, 16, 16, 18, '#f3ead2'), ln([[272, 34], [272, 16], [288, 16], [288, 34], [272, 34]], 4, 2.2), ic('flame', 280, 34, 24, 2), tx('burning wax', 280, 0, 2)], 'A candle, a pool of melted wax, and a burning candle.')},
  puzzle=P(176, [gl(0, 340, 56), *[z for i, (c, t) in enumerate((('#8a4b2a', 'earth brown'), ('#c0392b', 'earth red'), ('#d9a62e', 'ochre'), ('#5d7f4e', 'earth green'))) for z in (sw(8 + 40 * i, 60, 36, 60, c),)], tx('2000 years old', 86, 136, 3), tx('earth and stone', 86, 38, 4), sw(194, 60, 38, 60, '#2e2e33'), tx('white lead', 213, 136, 2), tx('now black', 213, 38, 2), dict(area=[[262, 60], [262, 92], [296, 122], [330, 92], [330, 60]], color='#6fae95'), ln([[258, 90], [296, 124], [334, 90]], 4, 3), tx('copper roof', 296, 136, 2), tx('now green', 296, 38, 2)],
      'Paints of brown, red, yellow and green earth, two thousand years old and still fresh. White lead that has turned black. A copper roof that has turned green.'))

# ---------- X4 Heat in reactions ----------
def bag(x, y, c, k): return [dict(area=[[x - 34, y], [x - 40, y + 46], [x + 40, y + 46], [x + 34, y]], color=c), ln([[x - 34, y], [x - 40, y + 46], [x + 40, y + 46], [x + 34, y], [x - 34, y]], k, 2.6)]
pic('chem-g9-x4',
  scene=P(172, [gl(0, 340, 16), *bag(84, 60, '#ffd3bd', 2), tx('warm', 84, 78, 2), *[ln([[60 + 24 * i, 116], [64 + 24 * i, 126], [56 + 24 * i, 136], [60 + 24 * i, 148]], 2, 2.4) for i in range(3)], tx('for eight hours', 84, 38, 2), *bag(256, 60, '#cfe6f7', 1), tx('ice cold', 256, 78, 1), *[ar(228 + 28 * i, 146, 228 + 28 * i, 116, 1, 2.4) for i in range(3)], tx('within seconds', 256, 38, 1), tx('no battery, no plug', 170, 0, 4)],
      'Two bags. One is warm for eight hours, and heat rises from it. The other gets ice cold within seconds, and heat flows into it. Neither has a battery or a plug.'),
  setup=P(184, [gl(0, 340, 14), sw(44, 18, 62, 62, '#d6eafa'), ln([[36, 140], [42, 16], [108, 16], [114, 140]], 4, 3.4), *[circ(x, y, 3, 4, False) for x, y in ((52, 30), (60, 46), (54, 62), (66, 72), (98, 34), (102, 52), (96, 68), (62, 88), (72, 94), (96, 90), (88, 98))], ic('thermometer', 80, 26, 22), tx('tall cup', 76, 0, 4), tx('100 mL water', 128, 60, 1, 'start'), tx('+ 10 g citric acid', 128, 42, 1, 'start'), box(230, 100, 64, 22, 4), tx('2 to 10 g', 262, 106, 2), ar(228, 110, 128, 124, 2, 2.6), tx('baking soda', 262, 132, 2), tx('write down the lowest reading', 236, 164, 3)],
      'A tall cup with 100 mL of water and 10 g of citric acid, with a thermometer in it. 2 to 10 g of baking soda are tipped in. The lowest reading is written down.'),
  exit={'e5': P(128, [gl(0, 340, 14), ic('sheets', 70, 16, 64), tx('paper in the air:', 70, 104, 4), tx('nothing', 70, 86, 4), ar(128, 46, 168, 46, 4, 2.6), tx('a match', 148, 60, 3), ic('flame', 236, 16, 56, 2), tx('burns, gives heat', 236, 104, 2)], 'Paper lies in the air and nothing happens. After a match it burns and gives heat.')},
  puzzle=P(172, [gl(0, 340, 16), *[ln([[44 + 18 * i, 22], [44 + 18 * i, 76]], 2, 12) for i in range(3)], ln([[62, 80], [70, 100], [84, 104]], 4, 2.4), tx('dynamite', 62, 130, 2), big('5 kJ/g', 62, 146, 18, 2), dict(area=[[214, 17], [214, 58], [300, 58], [300, 17]], color='#f7e08a'), ln([[214, 17], [214, 58], [300, 58], [300, 17], [214, 17]], 4, 2.4), tx('butter', 257, 130, 1), big('30 kJ/g', 257, 146, 18, 1), tx('blows up', 62, 0, 2), tx('doesn’t', 257, 0, 1)],
      'Three sticks of dynamite with 5 kilojoules in each gram, and a block of butter with 30. The dynamite blows up, the butter doesn’t.'))

# ---------- X8 The periodic table ----------
def kard(x, y, s, m, k=4): return [box(x, y, 46, 40, k, False), big(s, x + 23, y + 17, 17, k), tx(m, x + 23, y + 3)]
pic('chem-g9-x8',
  scene=P(186, [*[z for x, y, s, m in ((70, 134, 'B', '11'), (122, 134, 'C', '12'), (174, 134, 'N', '14'), (70, 88, 'Al', '27'), (122, 88, 'Si', '28'), (174, 88, 'P', '31'), (174, 42, 'As', '75')) for z in kard(x, y, s, m)], *[z for x in (70, 122) for z in (dict(line=[[x, 42], [x + 46, 42], [x + 46, 82], [x, 82], [x, 42]], c=2, w=2.2, dash=True), big('?', x + 23, 52, 22, 2))], tx('two are', 236, 66, 2, 'start'), tx('missing here', 236, 48, 2, 'start'), tx('St Petersburg, 1871', 146, 14, 4), ic('person', 288, 92, 34)],
      'Cards with elements: boron, carbon, nitrogen, below them aluminium, silicon and phosphorus, and in the third row only arsenic. Two places in front of it are empty, with question marks. A man says: two are missing here.'),
  setup=P(150, [gl(0, 340, 32), *[z for i, (n, w) in enumerate((('5', 60), ('6', 64), ('8', 72), ('9', 76))) for z in (ic('shoe', 44 + 84 * i, 34, w, 1 if i % 2 else 2), tx('size ' + n, 44 + 84 * i, 14))], ic('ruler', 100, 96, 150), tx('measure the inner sole', 262, 100, 4), tx('size 7 stays in the cupboard: predict it', 170, 132, 2)],
      'Shoes of the sizes 5, 6, 8 and 9 in a row, and a ruler. Size 7 stays in the cupboard, and its length is to be predicted.'),
  exit={'e3': P(140, [*shells(80, 70, [2, 8, 3], '', 26, 17, 1, 4, 2, 4), tx('2, 8, 3', 176, 84, 1, 'start'), tx('period: ?', 176, 60, 2, 'start'), tx('group: ?', 176, 38, 2, 'start')], 'The shells of an atom with 2, 8 and 3 electrons. Its period and its group are asked for.')},
  puzzle=P(180, [circ(56, 104, 40, 3), ln([[6, 90], [106, 118]], 2, 3), tx('far away', 56, 40, 4), *[box(132 + 22 * i, 142, 19, 19, 4, False) for i in (0, 7)], *[box(132 + 22 * i, 120 - 22 * j, 19, 19, 1 if i < 2 else 2 if i == 6 else 3 if i == 7 else 4, False) for j in range(3) for i in range(8)], tx('⊙', 141, 146, 4), tx('△', 141, 124, 1), tx('◇', 163, 124, 1), tx('☆', 295, 102, 3), tx('2', 322, 146, 3), tx('8', 322, 124, 3), tx('8', 322, 102, 3), tx('18?', 326, 80, 3), tx('Would their rows be the same?', 216, 44, 2)],
      'A planet with a ring, and a table that its people have made, with strange signs. Would their rows of 2, 8, 8 and 18 be the same as ours?'))

# ---------- X9 Families of elements ----------
def bottle(x, y, w, h, c): return [sw(x - w / 2 + 2, y + 2, w - 4, h * .7, c), ln([[x - w * .2, y + h + 14], [x - w * .2, y + h], [x - w / 2, y + h - 12], [x - w / 2, y], [x + w / 2, y], [x + w / 2, y + h - 12], [x + w * .2, y + h], [x + w * .2, y + h + 14]], 4, 3), box(x - w * .24, y + h + 14, w * .48, 9, 4)]
pic('chem-g9-x9',
  scene=P(178, [gl(0, 340, 16), *bottle(82, 18, 84, 92, '#f4e3a6'), box(50, 22, 64, 22, 4), tx('sodium', 82, 28), tx('in oil', 82, 62, 4), tx('keep away from water!', 82, 158, 2), dict(area=[[206, 18], [206, 96], [216, 110], [240, 110], [250, 96], [250, 18]], color='#dfe7f5'), ln([[206, 18], [206, 96], [216, 110], [240, 110], [250, 96], [250, 18], [206, 18]], 4, 2.8), tx('He', 228, 56, 1), ln([[228, 110], [228, 120], [262, 120], [286, 100]], 4, 2.4), ic('balloon', 296, 84, 36), tx('helium: harmless', 252, 158, 1)],
      'A bottle with a lump of sodium under oil, marked: keep away from water. Beside it a cylinder of helium fills a balloon, marked: harmless.'),
  setup=P(178, [gl(0, 340, 14), sw(56, 18, 70, 66, '#4d63b8'), ln([[54, 108], [54, 16], [128, 16], [128, 108]], 4, 3), tx('100 mL water', 91, 0, 4), tx('+ rice water', 170, 40, 4), ln([[74, 164], [74, 136]], 2, 8), ln([[74, 136], [74, 126]], 2, 3), dot(74, 118, 2, 3.6), tx('iodine', 40, 150, 2), ln([[110, 164], [110, 136]], 1, 8), ln([[110, 136], [110, 126]], 1, 3), dot(110, 118, 1, 3.6), tx('vitamin C', 152, 150, 1), ar(214, 60, 240, 60, 4, 2.6), sw(258, 18, 60, 66, '#e9f2fa'), ln([[256, 108], [256, 16], [320, 16], [320, 108]], 4, 3), tx('blue is gone:', 286, 134, 3), tx('stop counting', 286, 116, 3)],
      'A glass of water with rice water and drops of iodine is dark blue. Vitamin C is added drop by drop until the blue is gone.'),
  exit={'e3': P(130, [gl(0, 340, 14), ic('bulb', 80, 18, 56), tx('argon', 80, 104, 1), ic('bulb', 250, 18, 56), ic('flame', 250, 56, 18, 2), tx('oxygen?', 250, 104, 2)], 'Two light bulbs. One is filled with argon. In the other there is oxygen, and the wire burns.')},
  puzzle=P(176, [gl(0, 340, 14), *[z for x, a, m, c in ((90, 'from the air', '1.2572 g', 2), (250, 'from ammonia', '1.2505 g', 1)) for z in (circ(x, 108, 26, c), ln([[x, 134], [x, 146]], 4, 7), ic('scale', x, 16, 92), tx('N₂', x, 104, c), tx(a, x, 156, c), tx(m, x, 60, None))], big('?', 170, 82, 34, 3)],
      'Two flasks with a litre of nitrogen on scales. The one from the air weighs 1.2572 grams, the one from ammonia 1.2505 grams. Why?'))

# ---------- X13 Oxidation and reduction ----------
def ringlet(x, y, c): return [dict(area=[[x + 34 * math.cos(math.pi * i / 6) + 5.4 * math.cos(math.pi * j / 6), y + 12 * math.sin(math.pi * i / 6) + 5.4 * math.sin(math.pi * j / 6)] for j in range(12)], color=c) for i in range(12)]
pic('chem-g9-x13',
  scene=P(172, [gl(0, 340, 16), *ringlet(60, 74, '#3a3a42'), tx('black silver', 60, 40), ar(106, 74, 128, 74, 4, 2.6), *bowl(190, 20, 108, 62, '#d6eafa'), ln([[164, 34], [216, 34]], 4, 5), *ringlet(190, 50, '#8f98a8'), *[ln([[172 + 18 * i, 92], [176 + 18 * i, 102], [168 + 18 * i, 112], [172 + 18 * i, 122]], 4, 2) for i in range(3)], tx('foil, soda, hot water', 190, 138, 4), ar(250, 74, 270, 74, 4, 2.6), tx('five', 304, 92, 3), tx('minutes', 304, 74, 3), tx('and it shines', 298, 48, 3)],
      'A black silver anklet is laid on aluminium foil in a bowl with soda and hot water. After five minutes it shines.'),
  setup=P(190, [gl(0, 340, 12), *[z for x, r, n in ((66, 10, '1 g'), (170, 28, '3 g'), (274, 46, '5 g')) for z in (sw(x - 44, 16, 88, 14, '#cfe6f7'), ln([[x - 46, 40], [x - 44, 14], [x + 44, 14], [x + 46, 40]], 4, 3), sw(x - 20, 28, 40, r, '#cfe6f7'), ln([[x - 22, 22], [x - 22, 146], [x + 22, 146], [x + 22, 22]], 4, 3), *[ln([[x - 16 + 5 * i, 122 + 6 * (i % 3)], [x - 6 + 4 * i, 140 - 5 * (i % 3)]], 2, 2) for i in range(6)], ln([[x + 26, 28 + r], [x + 38, 28 + r]], 1, 2.4), tx(n, x, 156, 2))], tx('steel wool in jars, upside down: the water rises', 170, 176, 4)],
      'Three jars stand upside down in dishes of water, with 1, 3 and 5 grams of steel wool at the top. The more steel wool, the higher the water has risen in the jar.'),
  exit={'e3': P(118, [circ(90, 62, 32, 2), big('Mg', 90, 54, 20, 2), circ(250, 62, 32, 1), big('Cu²⁺', 250, 54, 20, 1), ar(128, 62, 212, 62, 4, 2.8), tx('2 electrons', 170, 74, 4), tx('the agent: which one?', 170, 6, 3)], 'A magnesium atom gives two electrons to a copper ion. Which one is the reducing agent?')},
  puzzle=P(190, [gl(0, 340, 16), dict(area=[[70, 18], [74, 150], [98, 150], [102, 18]], color='#6d6f78'), ln([[70, 18], [74, 150], [98, 150], [102, 18]], 4, 2.6), box(68, 150, 36, 10, 4), box(74, 160, 24, 10, 4), tx('1600 years', 158, 124, 3), tx('hardly any rust', 162, 106, 3), tx('Delhi', 86, 0, 4), dict(area=[[256, 18], [258, 150], [270, 150], [272, 18]], color='#a5521f'), ln([[256, 18], [258, 150], [270, 150], [272, 18]], 2, 2.4), tx('one monsoon', 292, 160, 2), tx('modern steel, no paint', 256, 0, 2)],
      'The iron pillar of Delhi, 1600 years old with hardly any rust. Beside it a modern steel pole without paint, rusty after one monsoon.'))

# ---------- the open weeks of the year: revision from one page (see OPEN in pictures.py) ----------
from chemg9a05 import ions as metal_ions, sea
from chemg9c11 import lattice
def gls(x, y, c, w=40, h=50, spots=()): return [sw(x - w / 2 + 1, y + 1, w - 2, h * .74, c), ln([[x - w / 2, y + h], [x - w / 2, y], [x + w / 2, y], [x + w / 2, y + h]], 4, 2.6), *[dot(x + a, y + b, 4, 2) for a, b in spots]]
OPEN[('chem-g9', 13)] = P(300, [
        *gls(30, 226, CLEAR_), *gls(84, 226, MILK, spots=((-10, 10), (2, 24), (10, 14), (-6, 30), (12, 32))), *gls(138, 226, '#e8dcc6', spots=((-12, 4), (-5, 5), (2, 4), (9, 5), (14, 4), (-8, 9), (5, 9))), tx('solution', 30, 206, 1), tx('colloid', 84, 206, 4), tx('suspension', 142, 206, 2),
        ln([[206, 282], [206, 218], [336, 218]], 4, 2), ln([[206, 226], [246, 236], [290, 256], [330, 282]], 1, 2.8, smooth=True), tx('dissolved in 100 g', 212, 286, 4, 'start'), tx('temperature', 280, 200, 4), tx('cooling gives crystals', 270, 180, 1),
        circ(56, 112, 12, 2), dot(56, 112, 2, 4), *[ar(6, 112 + d, 150, 112 + d * (1 if abs(d) > 20 else 1), 1, 1.8) for d in (34, -34)], ar(6, 116, 40, 116, 1, 1.8), ln([[42, 117], [30, 140]], 1, 1.8), ar(38, 124, 26, 146, 1, 1.8), tx('nearly all pass, a few', 80, 54, 4), tx('come back: a nucleus', 80, 36, 4),
        *shells(250, 108, [2, 8, 1], '11+', 16, 15, 1, 4, 2, 3.4), tx('2, 8, 1: valency 1', 250, 36, 1), tx('protons decide which element', 250, 16, 2)],
      'The first half of the year on one page. Three glasses: a clear solution, a milky colloid, a suspension with a layer at the bottom. A solubility curve that rises with the temperature. Rays that pass a nucleus, and one that comes back. A sodium atom with 2, 8 and 1 electrons.',
      'Units 1 and 2 on one page. Cover the words and explain each picture yourself.', W=344)
def h2(x, y): return [circ(x - 6, y, 8, 1), circ(x + 6, y, 8, 1), tx('H', x - 6, y - 4, s=11), tx('H', x + 6, y - 4, s=11)]
def o2(x, y): return [circ(x - 9, y, 11, 2), circ(x + 9, y, 11, 2), tx('O', x - 9, y - 4), tx('O', x + 9, y - 4)]
def h2o(x, y): return [circ(x, y + 3, 11, 2), circ(x - 12, y - 7, 8, 1), circ(x + 12, y - 7, 8, 1), tx('O', x, y - 1), tx('H', x - 12, y - 11, s=11), tx('H', x + 12, y - 11, s=11)]
OPEN[('chem-g9', 22)] = P(220, [
        *h2(30, 176), *h2(30, 148), tx('+', 62, 158), *o2(96, 162), ar(128, 162, 164, 162, 3, 3), *h2o(196, 164), *h2o(246, 164), big('2 H₂ + O₂ → 2 H₂O', 140, 108, 22), tx('4 H, 2 O', 60, 86, 1), tx('4 H, 2 O', 212, 86, 1), tx('the same', 288, 104, 3, 'start'),
        box(10, 4, 156, 62, 3, False), tx('may change:', 88, 44, 3), tx('number in front', 88, 20, 3), box(178, 4, 156, 62, 2, False), tx('never change:', 256, 44, 2), tx('small numbers', 256, 20, 2)],
      'Two hydrogen molecules and one oxygen molecule become two water molecules. Written: 2 H2 + O2 gives 2 H2O, with 4 H and 2 O on both sides. You may change the number in front, and never the small numbers inside.',
      'Balancing an equation on one page. Cover the words and explain each step yourself.', W=344)
OPEN[('chem-g9', 23)] = P(306, [
        circ(40, 262, 24, 1, False), circ(72, 262, 24, 1, False), tx('H', 30, 258), tx('H', 82, 258), dot(56, 268, 1, 3.4), dot(56, 256, 1, 3.4), tx('shared pair', 56, 220, 1), tx('covalent', 56, 202, 1),
        *lattice(140, 238, 4, 3, 22, 7, 10, 11), tx('plus beside minus', 174, 206, 2), tx('ionic', 174, 188, 2),
        sw(252, 226, 86, 60, '#dbe7fb'), *sea(256, 230, 78, 52, 14, 5), *metal_ions(262, 236, 3, 3, 26, 20, 7), tx('free electrons', 296, 206, 3), tx('metallic', 296, 188, 3),
        big('Al³⁺', 34, 138, 19), big('O²⁻', 104, 138, 19), ar(46, 132, 92, 112, 2, 2), ar(92, 132, 46, 112, 1, 2), big('Al₂O₃', 68, 86, 22, 3), tx('the charges cancel', 68, 62, 4),
        big('H₂O', 214, 138, 20), tx('2 × 1 + 16 = 18 u', 236, 114, 1), tx('oxygen: 16 of 18, 89%', 244, 92, 2), tx('and in every glass the same', 250, 70, 4),
        tx('mass before = mass after: atoms only change partners', 172, 24, 3)],
      'How atoms join, on one page. Hydrogen atoms with a shared pair; plus and minus ions in a lattice; metal ions in a sea of free electrons. The formula of aluminium oxide from its charges. The molecular mass of water, 18 u, and the share of oxygen, 89 per cent. Mass before equals mass after.',
      'Unit 3 on one page. Cover the words and explain each picture yourself.', W=346)
OPEN[('chem-g9', 24)] = P(250, [
        *gls(56, 168, CLEAR_, 50, 60), ic('icecube', 56, 184, 18), tx('1. Mixtures', 60, 146, 1), tx('and solutions', 60, 128, 1),
        *shells(172, 200, [2, 8, 1], None, 12, 12, 1, 4, 2, 3), tx('2. Inside', 172, 146, 2), tx('the atom', 172, 128, 2),
        *h2o(286, 200), circ(286, 203, 34, 4, False), tx('3. How atoms', 286, 146, 3), tx('join', 286, 128, 3),
        ic('beaker', 70, 42, 44), ic('stopwatch', 130, 46, 38), ic('scale', 200, 42, 60), tx('4. Doing chemistry', 134, 18, 4), tx('Which idea would you', 286, 78, 4), tx('teach a friend?', 286, 60, 4)],
      "The year's four units, each with a small drawing: mixtures and solutions, inside the atom, how atoms join, and doing chemistry.",
      'The whole year on one page. For each unit, say the one idea you would teach a friend.', W=346)
