"""The pictures of the chemistry lessons: openings, equipment, exit questions, puzzles (see pictures.py)."""
from draw import P, ar, box, circ, dim, dot, gl, ic, ln, sw, tx
from pictures import pic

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
