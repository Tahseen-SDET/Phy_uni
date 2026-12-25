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
