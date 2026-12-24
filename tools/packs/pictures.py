"""Pictures that open, equip and close each week, kept apart from the lessons (23 December 2026 review of the year).

For every Grade 9 pack, by id:
  scene    beside Day 1's opening question. It sets the scene and must not give the answer away.
  setup    the equipment of Day 4's investigation, labelled.
  exit     {'e2': figure}: a picture of an exit question's situation (Day 5).
  puzzle   a picture for the week's open puzzle (Day 5).
  worked   {0: figure}: worked example 1, 2, … (Day 2), where it has no drawing of its own.
  idea     the main picture of a version 1 pack (the Extra weeks), under "The idea".
Coordinates are pixels, y up, in a drawing 340 wide unless W says otherwise: P(height, items, alt, caption).
"""
import math
from lib import PLOT
from draw import *

PICS = {}
def pic(pid, **k): PICS[pid] = k

# ---------- the main path ----------
pic('g9-t1',
  scene=P(150, [gl(), ic('person', 40, 9, 40), tx("“It's the music!”", 58, 134, 1), ic('speaker', 104, 9, 34), tx('♪ ♫', 136, 78, 4, s=18), ic('plant', 176, 9, 56), ic('girl', 290, 9, 44, 2), tx("“That's nonsense.”", 268, 134, 2)],
    "Ravi stands by a loudspeaker playing music to a tall plant and says: it's the music. Meena, on the other side, says: that's nonsense."),
  setup=P(196, [gl(), ln([[60, 8], [60, 190]], 4, 5), ruler_up(76, 10, 170), ic('ball', 140, 150, 26, 2), ar(140, 146, 140, 20, 2, 2.5), ar(196, 20, 196, 92, 1, 2.5), ic('ball', 196, 94, 26, 1), dict(line=[[88, 163], [126, 163]], c=2, w=1.5, dash=True), dict(line=[[88, 107], [182, 107]], c=1, w=1.5, dash=True), tx('drop height', 160, 166, 2, 'start'), tx('bounce height', 216, 104, 1, 'start'), ic('phone', 300, 9, 24), tx('film it', 300, 62, 4)],
    'A ruler stands against a wall. A ball is dropped from a height and bounces back to a lower one; a phone films it.', 'Read both heights at the bottom of the ball.'),
  worked={2: P(150, [gl(0, 340, 10), ic('bulb', 24, 48, 30), dict(line=[[24, 78], [292, 142]], c=2, w=1.6), dict(line=[[24, 78], [292, 26]], c=2, w=1.6), ln([[91, 66], [91, 94]], 1, 7), ln([[296, 14], [296, 146]], 4, 5), ln([[302, 26], [302, 142]], 1, 7), tx('8.0 cm', 91, 106, 1), tx('?', 318, 82, 1, 'start', 16), dim(24, 34, 91, 34, '25 cm', 0, -15), tx('wall, 100 cm away', 262, 18, 4, 'end')],
      'A lamp, an object 8.0 cm tall standing 25 cm from it, and a wall 100 cm from the lamp with a shadow of unknown height.')},
  exit={'e2': P(118, [bench(20, 320, 8), ic('cup', 100, 11, 74), ic('cup', 236, 11, 74), ln([[70, 16], [66, 66]], 2, 3), ln([[206, 16], [202, 66]], 2, 8), ic('thermometer', 104, 34, 13), ic('thermometer', 240, 34, 13), tx('thin wall', 98, 118, 2), tx('thick wall', 234, 118, 2)],
      'Two cups of tea on a bench with a thermometer in each: one has a thin wall, the other a thick wall.')})

pic('g9-a1',
  scene=P(150, [circ(280, 52, 50, 2), tx('Mars', 280, 48, 2), dict(line=[[20, 40], [120, 104], [214, 130], [330, 138]], c=1, w=2, dash=True, smooth=True), ic('spacecraft', 100, 92, 70, rot=24, mid=True), tx('nine months from Earth', 92, 22, 1), tx('?', 196, 138, 4, s=18)],
    'A spacecraft follows a long curved path towards the planet Mars.'),
  setup=P(120, [bench(10, 330, 8), ic('sheets', 130, 26, 150), ic('book', 130, 10, 170, 2), ic('book', 130, 81, 170, 2), ruler_up(242, 10, 100), dim(268, 30, 268, 80, 'height of the stack', 10, -4, 3, 'start')],
    'A stack of paper squeezed between two books on a table, with a ruler standing beside it to read the height of the stack.', W=400),
  exit={'e2': P(110, [gl(), ic('bus', 60, 9, 96), ar(114, 30, 170, 30, 1, label='54 km/h', at='mid'), dim(60, 88, 320, 88, 'how far in 10 s?', 0, 8)],
      'A bus moving to the right at 54 km/h, with an arrow for the distance it goes in 10 s.')})

pic('g9-w01',
  scene=P(110, [gl(), ic('house', 40, 9, 64), ic('house', 300, 9, 72, 2), tx('home', 40, 78, 1), tx('school', 300, 86, 2), ic('cyclist', 160, 9, 62), dim(76, 98, 262, 98, '2 km', 0, 8)],
    'A girl cycles between her home and her school, which are 2 km apart.'),
  setup=P(112, [gl(), ln([[8, 62], [70, 9]], 4, 5), ic('toycar', 34, 46, 32, 2, rot=-40, mid=True), *[z for i in range(6) for z in tick(90 + 45 * i, 8, ['start', '1 m', '2 m', '3 m', '4 m', '5 m'][i], 1)], ic('toycar', 160, 9, 34, 2), ar(184, 22, 214, 22, 2), ic('stopwatch', 296, 44, 36)],
    'A toy car rolls off a low ramp and past tape marks at the start and at 1, 2, 3, 4 and 5 m; a stopwatch times it.'),
  exit={'e2': P(150, [dict(line=[[60, 80], [280, 80]], c=4, w=1.6, dash=True), tx('start', 40, 76, 4), box(150, 66, 26, 28, 1), ar(120, 80, 120, 142, 1, label='9 m up', at='mid'), ar(214, 142, 214, 44, 2, label='14 m down', at='mid')],
      'A lift at its starting level, with an arrow 9 m up and then an arrow 14 m down.')})

pic('g9-w02',
  scene=P(132, [gl(0, 340, 74), gl(0, 340, 8), ic('car', 40, 75, 60), ar(76, 92, 116, 92, 1, label='20 m/s', at='mid'), dim(70, 64, 130, 64, 'stops in 40 m', 78, -4), ic('car', 40, 9, 60, 2), ar(76, 28, 150, 28, 2, label='40 m/s', at='mid'), tx('stops in ? m', 250, 26, 2)],
    'Two cars with the same brakes. One at 20 m/s stops in 40 m. The other, at 40 m/s, stops in an unknown distance.'),
  setup=P(140, [gl(), ln([[20, 110], [250, 14]], 4, 5), ln([[20, 8], [20, 110]], 4, 4), *[ln([[20 + 46 * i, 104 - 19.2 * i], [24 + 46 * i, 116 - 19.2 * i]], 1, 2) for i in range(5)], ic('ball', 80, 88, 20, 2), ar(96, 102, 134, 86, 2), tx('marks every 0.25 m', 200, 82, 1), ic('phone', 300, 9, 26), tx('slow-motion video', 282, 66, 4)],
    'A ball rolls down a gently sloping rail marked every 0.25 m, while a phone films it in slow motion.'))

pic('g9-w03',
  scene=P(100, [gl(), ln([[40, 8], [40, 74]], 1, 3), box(26, 62, 28, 18, 1), tx('stop', 40, 90, 1), ln([[306, 8], [306, 74]], 1, 3), box(292, 62, 28, 18, 1), tx('stop', 306, 90, 1), ic('bus', 160, 9, 100, 2), ar(214, 34, 262, 34, 2)],
    'A bus travels from one bus stop to the next.'),
  setup=P(120, [gl(), ln([[10, 76], [94, 9]], 4, 5), ic('toycar', 44, 58, 34, 2, rot=-38, mid=True), *[z for i in range(5) for z in tick(110 + 44 * i, 8, ['0', '0.5', '1.0', '1.5', '2.0 m'][i], 1)], ic('toycar', 176, 9, 36, 2), ar(200, 22, 232, 22, 2), ic('phone', 252, 56, 26), tx('film it side on', 192, 84, 4)],
    'A toy car runs down a ramp and along a floor marked every 0.5 m, filmed from the side by a phone.'))

pic('g9-t2',
  scene=P(110, [bench(10, 330, 8), ic('paper', 70, 11, 62), tx('one sheet', 70, 98, 1), ic('ruler', 226, 11, 170), tx('smallest division: 1 mm', 226, 50, 4), tx('how thick is a sheet?', 226, 84, 2)],
    'One sheet of homework paper beside a ruler whose smallest division is 1 mm.'),
  setup=P(120, [bench(10, 330, 8), ic('sheets', 120, 11, 150), ic('book', 120, 67, 160, 2), ruler_up(218, 11, 96), dim(242, 12, 242, 66, 'thickness of the pile', 10, -4, 3, 'start')],
    'A neat pile of paper pressed flat by a heavy book, with a ruler standing beside it.', W=380))

pic('g9-w33',
  scene=P(140, [water(10, 20, 320, 100), ln([[10, 20], [330, 20]], 3, 5), ln([[10, 120], [330, 120]], 3, 5), ic('rowboat', 90, 34, 44, 2, rot=90, mid=True), ar(90, 58, 90, 104, 2, label='4 m/s', at='mid', side='right'), ar(190, 70, 250, 70, 1, label='river, 3 m/s', at='mid'), tx('start', 60, 34, 4), tx('far bank', 296, 130, 3)],
    'Seen from above: a boat heads straight across a river at 4 m/s while the river flows along at 3 m/s.'),
  setup=P(150, [*[dict(line=[[20 + 20 * i, 10], [20 + 20 * i, 130]], cls='grid') for i in range(9)], *[dict(line=[[20, 10 + 20 * i], [180, 10 + 20 * i]], cls='grid') for i in range(7)], ar(40, 30, 120, 30, 1, label='4 N', at='mid', side='right'), ar(120, 30, 120, 90, 2, label='3 N', at='mid', side='right'), ar(40, 30, 120, 90, 3), ic('ruler', 72, 84, 118, rot=37, mid=True), tx('squared paper,', 262, 104, 4), tx('sharp pencil, ruler', 262, 88, 4), tx('measure the resultant', 262, 58, 3)],
    'Two forces, 4 N and 3 N, drawn tip to tail on squared paper; a ruler lies along the resultant to measure it.'),
  exit={'e4': P(126, [ln([[60, 120], [280, 120]], 4, 4), ln([[90, 120], [150, 62]], 1, 2), ln([[250, 120], [190, 62]], 1, 2), box(132, 8, 76, 54, 2), ln([[140, 16], [160, 40], [174, 26], [186, 38], [200, 16]], 3, 2), dot(190, 48, 2, 5), tx('two strings', 300, 92, 1)],
      'A framed picture hangs from two strings that slope outwards to a rail.')})

pic('g9-w08',
  scene=P(170, [gl(), ic('reacher', 170, 9, 60), dict(ellipse=[178, 140, 122, 20], c=4, w=1.6, dash=True), ln([[192, 140], [66, 134]], 1, 2), ic('ball', 58, 121, 24, 2), tx('let go here:', 60, 100, 2), tx('which way?', 60, 84, 2)],
    'A person whirls a ball on a string in a flat circle above the head.'),
  setup=P(120, [bench(10, 330, 8), circ(70, 62, 38, 1), dict(line=[[70, 62], [108, 62]], c=2, w=2), tx('radius', 80, 72, 2), dict(circle=[70, 62, 42], c=3, w=2), ln([[70, 20], [150, 20]], 3, 2), tx('string wrapped once round', 206, 34, 3), ic('ruler', 230, 60, 180), ln([[146, 88], [300, 88]], 3, 2.5), tx('then straightened and measured', 226, 102, 3)],
    'A string is wrapped once round a round object, then straightened along a ruler to measure the distance round it.'),
  exit={'e3': P(150, [ic('earth', 150, 75, 56, mid=True), dict(circle=[150, 75, 62], c=4, w=1.4), ic('satellite', 212, 75, 50, mid=True), dict(arc=[[150, 75], 120, 165, 62], c=1, head=True, w=3), tx('anticlockwise', 46, 128, 1)],
      'A satellite directly to the right of Earth, going round it anticlockwise.')})

pic('g9-w05',
  scene=P(110, [*[dot(x, y, 4, 1.8) for x, y in ((20, 90), (60, 30), (110, 96), (240, 20), (300, 90), (326, 40), (200, 100), (30, 56))], ic('spacecraft', 160, 56, 110, mid=True), tx('engines off', 160, 14, 2), ar(226, 56, 286, 56, 1, label='moving', at='mid')],
    'A spacecraft drifts among distant stars with its engines switched off.'),
  setup=P(176, [*stand(90, 8, 160, 80), ic('springbalance', 164, 56, 24), ic('weight', 160, 34, 28), tx('read it at eye level', 196, 104, 1, 'start'), tx('0.1 kg masses', 196, 46, 4, 'start'), dict(line=[[176, 100], [192, 104]], c=1, w=1.5)],
    'A spring balance hangs from a stand with a mass on its hook.'))

pic('g9-w06',
  scene=P(110, [gl(), ic('cart', 84, 9, 120), ic('horse', 192, 9, 110), ar(258, 60, 316, 60, 1, label='pull', at='mid'), ar(150, 84, 112, 84, 2, label='pull back', at='mid', side='right')],
    'A horse is harnessed to a cart.'),
  setup=P(92, [ln([[14, 20], [14, 72]], 4, 6), ln([[14, 46], [34, 46]], 4, 3), ic('springbalance', 86, 46, 24, 2, rot=90, mid=True), ic('springbalance', 184, 46, 24, 1, rot=-90, mid=True), ic('hand', 264, 46, 54, flip=True, mid=True), ar(292, 46, 330, 46, 1), tx('B', 86, 72, 2), tx('A', 184, 72, 1), tx('fixed end', 30, 6, 4), tx('pull', 310, 62, 1)],
    'Two spring balances hooked together, end to end. B is fixed at one end; a hand pulls A.'))

pic('g9-w04',
  scene=P(116, [gl(0, 340, 14), box(30, 24, 250, 64, 1), *[box(40 + 48 * i, 62, 36, 18, 4, False) for i in range(5)], *[circ(56 + 48 * i, 20, 6, 4) for i in range(5)], ic('walker', 140, 25, 30, 2), ar(166, 34, 212, 34, 2, label='1.5 m/s', at='mid'), ar(286, 56, 334, 56, 1), tx('30 m/s', 308, 70, 1)],
    'A person walks towards the front of a train at 1.5 m/s while the train moves at 30 m/s.'),
  setup=P(104, [gl(), ic('walker', 36, 9, 40, 1), ic('walker', 304, 9, 40, 2, flip=True), ar(64, 40, 106, 40, 1), ar(276, 40, 234, 40, 2), dim(36, 92, 304, 92, '20 m', 0, -16), ic('stopwatch', 170, 18, 34)],
    'Two walkers start 20 m apart and walk towards each other while a stopwatch runs.'),
  exit={'e5': P(104, [gl(0, 340, 12), box(40, 22, 220, 66, 1), *[circ(x, 18, 9, 4) for x in (84, 216)], ic('person', 150, 23, 26, 2), ln([[158, 72], [158, 88]], 4, 2), ar(330, 54, 270, 54, 1), tx('brakes', 300, 66, 1)],
      'A passenger stands in a bus that is braking sharply.')})

pic('g9-w07',
  scene=P(118, [gl(), ic('pusher', 92, 9, 72), ic('crate', 176, 9, 78), tx('push harder and harder…', 90, 110, 1), ar(222, 40, 268, 40, 1), tx('?', 286, 36, 2, s=18)],
    'A person pushes a heavy crate that has not moved yet.'),
  setup=P(130, [bench(10, 330, 30), box(50, 33, 80, 34, 2), ic('weight', 90, 67, 28), tx('block', 90, 46, 2), ln([[130, 50], [170, 50]], 4, 2), ic('springbalance', 210, 50, 24, 1, rot=-90, mid=True), ar(268, 50, 318, 50, 1), tx('steady pull', 290, 66, 1), tx('add masses', 34, 90, 4), tx('hold the balance level', 214, 14, 4)],
    'A wooden block with a mass on top is pulled steadily along a table by a level spring balance.'))

pic('g9-t3',
  scene=P(170, [ln([[20, 160], [320, 160]], 4, 6), *pend(60, 160, 26, 0), *pend(160, 160, 52, 0, 1), *pend(260, 160, 104, 0, 3), tx('0.20 m', 60, 96, 2), tx('0.90 s', 60, 80, 2), tx('0.40 m', 160, 68, 1), tx('1.27 s', 160, 52, 1), tx('0.80 m', 260, 18, 3), tx('1.79 s', 260, 2, 3)],
    'Three pendulums of lengths 0.20 m, 0.40 m and 0.80 m, with periods 0.90 s, 1.27 s and 1.79 s.'),
  setup=P(170, [*stand(40, 8, 156, 104), *pend(140, 158, 104, 26), dim(118, 158, 118, 46, 'length', -10, -4, 3, 'end'), tx('small heavy bob', 196, 36, 2, 'start'), ic('stopwatch', 268, 96, 42), tx('20 swings', 268, 82, 1)],
    'A pendulum hangs from a stand. Its length is measured to the centre of the bob, and a stopwatch times 20 swings.'))

pic('g9-w13',
  scene=P(130, [gl(), ic('person', 100, 9, 44, 1), ic('girl', 240, 9, 48, 2), tx('60 kg', 60, 60, 1, 'end'), tx('60 kg', 284, 60, 2, 'start'), dim(100, 122, 240, 122, '1 m', 0, -16), tx('?', 170, 48, 4, s=20)],
    'Two friends, each of mass 60 kg, stand 1 m apart.'),
  setup=P(104, [bench(10, 330, 8), ic('torch', 60, 24, 64), dict(line=[[92, 34], [240, 60]], c=2, w=1.2), dict(line=[[92, 34], [240, 10]], c=2, w=1.2), ic('phone', 252, 11, 30), tx('light meter', 288, 72, 1), dim(92, 86, 240, 86, '0.20 m to 0.80 m', 0, 8), tx('small lamp', 50, 56, 4)],
    'A small lamp shines at a phone used as a light meter, 0.20 m to 0.80 m away, in a dark room.'),
  exit={'e1': P(84, [water(0, 0, 340, 18), ic('ship', 70, 12, 110, 1), ic('ship', 270, 12, 110, 2), dim(70, 74, 270, 74, '200 m, centre to centre', 0, -16)],
      'Two ships afloat with their centres 200 m apart.')})

pic('g9-w15',
  scene=P(140, [dict(line=[[0, 22], [80, 14], [180, 20], [260, 12], [340, 20]], c=4, w=3, smooth=True), ic('reacher', 160, 18, 46, 4), ic('hammer', 206, 108, 44, rot=60, mid=True), ic('feather', 116, 108, 44, rot=80, mid=True), ar(206, 84, 206, 56, 2, 2), ar(116, 84, 116, 56, 2, 2), ic('earth', 300, 112, 34, mid=True), tx('on the Moon', 46, 126, 4)],
    'On the Moon, an astronaut lets go of a hammer and a feather at the same moment.'),
  setup=P(180, [gl(), ln([[50, 8], [50, 176]], 4, 5), *[z for i in range(5) for z in (ln([[50, 8 + 32 * (i + 1)], [62, 8 + 32 * (i + 1)]], 1, 2), tx(['0.40', '0.80', '1.20', '1.60', '2.00 m'][i], 68, 4 + 32 * (i + 1), 1, 'start'))], ic('cakecase', 170, 156, 54, 2), ar(170, 150, 170, 96, 2, 2.5), tx('let go, no push', 214, 160, 2, 'start'), ic('stopwatch', 266, 40, 44)],
    'Heights from 0.40 m to 2.00 m are marked on a wall; a paper cake case falls from one of them, timed with a stopwatch.'),
  exit={'e1': P(140, [ic('earth', 170, 70, 62, mid=True), dict(circle=[170, 70, 62], c=4, w=1.4), ic('satellite', 214, 114, 48, mid=True, rot=-45), dict(arc=[[170, 70], 60, 110, 62], c=1, w=3, head=True)],
      'A satellite in a circular orbit round Earth.')})

pic('g9-w09',
  scene=P(118, [gl(), ln([[0, 112], [340, 112]], 4, 2), ic('walker', 130, 9, 50), ic('box', 162, 26, 30, 2), ln([[152, 54], [160, 50]], 4, 2), ar(200, 54, 264, 54, 1, label='steady speed', at='mid'), tx('heavy bag', 176, 14, 2, 'start')],
    'A person carries a heavy bag along a flat corridor at a steady speed.'),
  setup=P(116, [gl(0, 150, 8), box(120, 4, 210, 8, 2), tx('carpet', 290, 22, 2), ln([[14, 74], [120, 12]], 4, 5), ic('toycar', 40, 70, 36, 1, rot=-30, mid=True), dim(14, 10, 14, 72, 'height', 8, -20, 3, 'start'), ic('toycar', 236, 13, 38, 1), dim(120, 50, 236, 50, 'distance rolled', 0, 8)],
    'A toy car is released from a measured height on a ramp and rolls onto a carpet until it stops.'),
  exit={'e1': P(88, [gl(), ic('crate', 60, 9, 54), ar(90, 32, 140, 32, 1, label='120 N', at='mid'), dict(box=[250, 9, 54, 45], c=4, fill=False), dim(60, 76, 277, 76, '3.0 m', 0, -16)],
      'A crate is pushed 3.0 m to the right by a 120 N force.'),
    'e3': P(100, [gl(), ic('table', 250, 9, 110), ic('box', 60, 9, 44, 2), dict(icon='box', at=[250, 60], w=44, c=2), ar(90, 52, 216, 90, 1), tx('8.0 kg', 56, 54, 2), dim(178, 10, 178, 60, '0.50 m', -8, -8, 3, 'end')],
      'An 8.0 kg bag of rice is lifted 0.50 m from the floor onto a table.')})

pic('g9-w11',
  scene=P(140, [gl(0, 340, 8), box(30, 9, 90, 12, 2), ic('nail', 75, 21, 9), ic('hammer', 92, 122, 64, rot=20, mid=True), ar(75, 104, 75, 78, 2, 2.5), tx('raised high', 36, 140, 2), box(220, 9, 90, 12, 2), ic('nail', 265, 21, 9), ic('hammer', 226, 82, 64, rot=60, mid=True, flip=False), dict(arc=[[196, 56], 70, 20, 74], c=1, w=2.5, head=True), tx('swung fast', 300, 116, 1)],
    'A hammer held high above a nail, and a hammer swung fast at a nail.'),
  setup=P(140, [gl(), stairs(90, 8, 6, 34, 18), ic('walker', 176, 62, 40), ruler_up(72, 8, 116), dim(52, 8, 52, 62, 'height risen', -8, -4, 3, 'end'), dict(line=[[52, 62], [160, 62]], c=3, w=1.4, dash=True)],
    'A person climbs a staircase; a tape measure held upright gives the height of the step reached.', W=360),
  worked={0: P(56, [gl(), ic('ball', 60, 12, 26, 2), ar(80, 25, 170, 25, 1, label='30 m/s', at='mid'), tx('0.16 kg', 60, 48, 2)], 'A 0.16 kg cricket ball moving at 30 m/s.'),
    2: P(84, [gl(), ic('cyclist', 60, 9, 66), ar(98, 34, 136, 34, 1, label='5.0 m/s', at='mid'), ic('cyclist', 220, 9, 66), ar(258, 34, 330, 34, 1, label='10 m/s', at='mid')], 'The same cyclist at 5.0 m/s, and then at 10 m/s.'),
    3: P(84, [gl(), ic('runner', 90, 9, 50), ar(124, 40, 184, 40, 1, label='v = ?', at='mid'), tx('60 kg, 2700 J', 250, 34, 4)], 'A 60 kg sprinter with 2700 J of kinetic energy and an unknown speed.')},
  exit={'e2': P(150, [gl(), box(60, 9, 90, 130, 4), box(78, 92, 46, 34, 1, False), ln([[70, 90], [166, 90]], 4, 4), ic('shortplant', 156, 92, 30, 2), dim(200, 9, 200, 90, '6.0 m', 10, -4, 3, 'start'), dict(line=[[166, 90], [206, 90]], c=3, w=1.4, dash=True), tx('0.50 kg', 176, 118, 2, 'start')],
      'A flowerpot on a windowsill 6.0 m above the ground.')})

pic('g9-w10',
  scene=P(130, [gl(), dict(line=[[6, 20], [60, 108], [110, 30], [160, 74], [206, 24], [252, 60], [300, 16], [336, 14]], c=4, w=4, smooth=True), *[ln([[x, 8], [x, y]], 4, 1.4) for x, y in ((60, 108), (110, 30), (160, 74), (206, 24), (252, 60))], ic('coaster', 60, 110, 44), tx('first hill', 118, 116, 1), tx('later hills', 210, 88, 2)],
    'A roller coaster with a car at the top of its first and highest hill; the later hills are lower.'),
  setup=P(120, [gl(), ln([[14, 80], [130, 9]], 4, 5), ic('toycar', 46, 72, 36, 1, rot=-31, mid=True), dim(12, 9, 12, 80, '', 0, 0, 3), tx('starting height', 74, 90, 3, 'start'), *tick(180, 8, '', 2, 10), *tick(270, 8, '', 2, 10), dim(180, 40, 270, 40, '0.50 m timing zone', 0, 8, 2), ic('toycar', 212, 9, 36, 1), ic('stopwatch', 312, 50, 34)],
    'A toy car runs down a ramp and across a marked 0.50 m timing zone at the bottom, timed with a stopwatch.'),
  worked={0: P(140, [gl(), ic('tree', 90, 9, 96), ic('apple', 150, 104, 20), ar(150, 100, 150, 12, 2, 2.5), dim(190, 9, 190, 104, '2.5 m', 10, -4, 3, 'start')], 'An apple falls 2.5 m from the branch of a tree.'),
    1: P(150, [gl(), ic('ball', 100, 128, 22, 2), dict(circle=[100, 88, 11], c=2, w=1.5), ar(100, 126, 100, 102, 2, 2), dim(150, 9, 150, 139, '5.0 m', 8, 34, 3, 'start'), dim(230, 9, 230, 88, '3.0 m', 10, -4, 1, 'start'), dict(line=[[112, 88], [236, 88]], c=1, w=1.4, dash=True)], 'A ball dropped from 5.0 m, shown again as it passes a point 3.0 m above the ground.'),
    2: P(120, [dict(line=[[10, 100], [60, 96], [150, 40], [230, 10], [330, 8]], c=4, w=4, smooth=True), ic('sledge', 44, 100, 40, 1), ic('sledge', 280, 11, 40, 1), ar(304, 26, 336, 26, 1), tx('9.0 m/s', 306, 40, 1), dim(110, 8, 110, 98, '6.0 m', -8, -20, 3, 'end')], 'A sledge starts at rest at the top of a hill 6.0 m high and reaches the bottom at 9.0 m/s.'),
    3: P(150, [ln([[110, 144], [230, 144]], 4, 5), *pend(170, 144, 108, 0, 1), dict(line=[[170, 144], [240, 62]], c=4, w=1.5, dash=True), dict(circle=[246, 56, 8], c=1), ar(178, 28, 226, 28, 2, label='2.0 m/s', at='mid', side='right'), dim(290, 28, 290, 56, 'h = ?', 10, -4, 3, 'start'), dict(line=[[256, 56], [296, 56]], c=3, w=1.4, dash=True)], 'A pendulum bob passes its lowest point at 2.0 m/s and swings up to an unknown height h.')},
  exit={'e2': P(120, [gl(), box(40, 9, 40, 92, 4), dot(92, 98, 2, 7), ar(92, 90, 92, 14, 2, 2.5), dim(140, 9, 140, 100, '1.8 m', 10, -4, 3, 'start')], 'A stone falls 1.8 m from the top of a wall.')})

pic('g9-w12',
  scene=P(150, [gl(), stairs(20, 8, 5, 24, 20), stairs(190, 8, 5, 24, 20), ic('walker', 88, 70, 36, 1), ic('runner', 268, 90, 44, 2), ic('stopwatch', 24, 100, 30), tx('20 s', 60, 118, 1), ic('stopwatch', 204, 100, 30, 2), tx('8 s', 238, 138, 2)],
    'Two students climb the same height of stairs. One walks up in 20 s; the other runs up in 8 s.'),
  setup=P(140, [gl(), stairs(100, 8, 6, 34, 18), ic('walker', 188, 62, 40, 1), ln([[96, 40], [300, 148]], 4, 2.5), ic('stopwatch', 40, 54, 44), tx('partner calls', 44, 38, 4), tx('the times', 44, 21, 4), dim(322, 8, 322, 62, 'height', 8, -4, 3, 'start')],
    'A student walks briskly up a staircase, holding the rail, while a partner with a stopwatch calls the times.', W=370),
  worked={0: P(142, [gl(), stairs(60, 8, 5, 30, 20), ic('runner', 166, 89, 40, 2), dim(230, 8, 230, 108, '4.0 m', 10, -4, 3, 'start'), ic('stopwatch', 300, 40, 40), tx('8.0 s', 300, 26, 1), tx('50 kg', 108, 116, 2)], 'A 50 kg student runs up stairs 4.0 m high in 8.0 s.'),
    1: P(80, [bench(20, 320, 8), ic('kettle', 80, 11, 70), tx('2.0 kW', 80, 74, 1), ic('clock', 180, 12, 46), tx('6 minutes', 220, 34, 4, 'start')], 'A 2.0 kW kettle and a clock showing 6 minutes.'),
    2: P(150, [ln([[40, 140], [180, 140]], 4, 5), box(50, 112, 46, 26, 1, label='motor'), circ(140, 124, 12, 4), ln([[96, 126], [140, 136]], 4, 2), ln([[152, 124], [152, 60]], 4, 2), ic('weight', 152, 30, 34), tx('20 kg', 196, 44, 4), gl(), dim(240, 9, 240, 124, '6.0 m in 5.0 s', 10, -4, 3, 'start')], 'An electric motor lifts a 20 kg load through 6.0 m in 5.0 s.'),
    3: P(150, [gl(), ln([[70, 8], [70, 142]], 4, 7), ln([[40, 138], [230, 138]], 4, 6), ln([[200, 138], [200, 70]], 4, 2), ic('crate', 200, 30, 48), tx('500 kg', 246, 48, 2), dim(300, 9, 300, 134, '12 m', -8, -4, 3, 'end')], 'A crane lifts a 500 kg load through 12 m.')},
  exit={'e3': P(140, [ln([[40, 130], [180, 130]], 4, 5), box(46, 104, 62, 24, 1, label='600 W'), circ(146, 114, 12, 4), ln([[108, 118], [146, 126]], 4, 2), ln([[158, 114], [158, 56]], 4, 2), ic('weight', 158, 22, 38), tx('300 kg', 206, 38, 4), dim(256, 9, 256, 114, '10 m', 10, -4, 3, 'start'), gl()], 'A 600 W motor lifts a 300 kg load through 10 m.')})

pic('g9-a6',
  scene=P(150, [gl(), box(66, 9, 40, 60, 4, False), dict(coil=[[86, 9], [86, 46]], n=6, r=12, c=1), ic('ball', 86, 47, 26, 2), box(226, 9, 40, 60, 4, False), dict(coil=[[246, 9], [246, 28]], n=6, r=12, c=1), ic('ball', 246, 29, 26, 2), tx('squashed a little', 86, 86, 1), tx('squashed twice as far', 246, 86, 1), ar(86, 100, 86, 128, 2, 2), ar(246, 100, 246, 128, 2, 2), tx('how high?', 280, 130, 2, 'start')],
    'Two toy launchers. In one the spring is squashed a little; in the other, twice as far.', W=350),
  setup=P(180, [*stand(80, 8, 166, 60), dict(coil=[[134, 166], [134, 88]], n=9, r=10, c=1), ic('weight', 131, 46, 32), ruler_up(176, 30, 136), dict(line=[[134, 88], [168, 88]], c=2, w=1.6), tx('read this end,', 206, 96, 2, 'start'), tx('at eye level', 206, 80, 2, 'start'), tx('1.0 N at a time', 52, 40, 4, 'end')],
    'A spring hangs from a clamp stand with a load on it and a ruler upright close behind.', W=370),
  exit={'e1': P(150, [ln([[40, 140], [300, 140]], 4, 5), dict(coil=[[90, 140], [90, 60]], n=9, r=10, c=1), dict(coil=[[210, 140], [210, 44]], n=9, r=10, c=1), box(190, 14, 40, 28, 2, label='4.5 N'), dim(126, 140, 126, 60, '15.0 cm', 8, -4, 3, 'start'), dim(250, 140, 250, 44, '18.0 cm', 8, -4, 3, 'start')], 'A spring 15.0 cm long, and the same spring 18.0 cm long with a 4.5 N load on it.')})

pic('g9-c12',
  scene=P(150, [ic('earth', 60, 78, 80, mid=True), ln([[40, 26], [320, 122]], 4, 5), ln([[116, 44], [104, 24], [128, 24], [116, 44]], 2, 3), tx('fulcrum', 116, 8, 2), ic('person', 300, 116, 14, 2), tx('Archimedes', 268, 146, 2), tx('a very long lever', 262, 62, 4)],
    'A cartoon of Archimedes at the far end of a very long lever with the Earth at its short end.'),
  setup=P(132, [gl(20, 320), ln([[170, 60], [156, 9], [184, 9], [170, 60]], 2, 3), ic('ruler', 170, 66, 290, mid=True), ln([[112, 60], [112, 48]], 4, 2), ic('weight', 110, 14, 28), tx('4.0 N', 74, 26, 4), ic('springbalance', 262, 34, 17, 1, rot=180, mid=True), tx('pull down', 276, 26, 1, 'start'), dim(112, 90, 170, 90, '10 cm', 0, 8), dim(170, 90, 262, 90, 'effort arm', 0, 8, 1)],
    'A metre rule balanced on a pivot at its middle, with a 4.0 N load 10 cm from the pivot and a spring balance pulling down on the other side.'),
  exit={'e3': P(124, [gl(20, 330, 32), ln([[30, 60], [320, 60]], 4, 6), ln([[78, 56], [66, 33], [90, 33], [78, 56]], 2, 3), ic('crate', 40, 63, 34, 1), tx('900 N', 40, 100, 1), ar(306, 116, 306, 66, 2, label='effort ?', at='start'), dim(40, 20, 78, 20, '0.20 m', -8, -17), dim(78, 20, 306, 20, '1.2 m', 0, -17, 1)], 'A lever with a 900 N load 0.20 m from the fulcrum and an effort 1.2 m from it.')})

pic('g9-c13',
  scene=P(130, [gl(), ic('lorry', 276, 9, 126, 1), ln([[40, 10], [216, 48]], 4, 6), ic('barrel', 150, 36, 42), ic('pusher', 92, 16, 40, 2), ic('pusher', 62, 10, 40, 1), dim(60, 116, 214, 116, 'plank 4.0 m', 0, 7), tx('1.0 m up', 306, 84, 3)],
    'Two workers roll a barrel up a plank onto a lorry.'),
  setup=P(128, [gl(), ln([[30, 9], [280, 92], [280, 9]], 4, 4), ic('trolley', 130, 44, 48, 1, rot=18), ln([[154, 61], [180, 71]], 4, 2), ic('springbalance', 208, 84, 17, 2, rot=-72, mid=True), tx('balance along the slope', 176, 118, 2), dim(300, 9, 300, 92, 'height', 8, -4, 3, 'start')],
    'A trolley is pulled up a ramp by a spring balance held along the slope; the height of the top can be changed.', W=370),
  exit={'e3': P(110, [gl(), ln([[40, 9], [280, 80], [280, 9]], 4, 4), ic('crate', 150, 43, 36, 1, rot=16), tx('800 N', 116, 78, 1), ar(172, 64, 212, 76, 2, label='effort ?', at='mid'), dim(300, 9, 300, 80, '1.2 m', 8, -4, 3, 'start'), tx('4.0 m long', 190, 20, 3)], 'An 800 N crate on a smooth ramp 4.0 m long that rises 1.2 m.', W=360)})

pic('g9-a7',
  scene=P(130, [gl(), ic('chair', 130, 9, 62), ic('sitter', 146, 13, 74, 1), ar(230, 40, 230, 104, 2, label='stand up?', at='mid', side='right')],
    'A person sits upright on a chair with feet flat on the floor.'),
  setup=P(120, [gl(20, 320), ln([[140, 56], [122, 9], [158, 9], [140, 56]], 2, 3), ic('ruler', 180, 63, 290, mid=True), ln([[78, 56], [78, 46]], 4, 2), ic('weight', 76, 10, 28), tx('2.0 N', 44, 20, 4), dot(180, 72, 3, 5), tx('centre of gravity', 204, 90, 3), dim(140, 104, 180, 104, '', 0, 0, 3), dim(78, 104, 140, 104, '', 0, 0, 2)],
    'A metre rule on a pivot placed away from its centre of gravity, balanced by a 2.0 N load hung on the shorter side.'),
  exit={'e1': P(110, [ic('spanner', 170, 56, 210, mid=True), circ(94, 56, 9, 4), tx('nut', 66, 52, 4), ar(262, 104, 262, 64, 2, label='25 N', at='start'), dim(94, 26, 262, 26, '0.30 m', 0, -16)], 'A spanner on a nut, with a 25 N force at right angles to it 0.30 m from the nut.'),
    'e2': P(110, [gl(20, 320), ln([[170, 64], [154, 9], [186, 9], [170, 64]], 4, 3), ln([[40, 68], [300, 68]], 4, 6), ln([[90, 68], [90, 52]], 4, 2), box(70, 26, 40, 26, 1, label='8.0 N'), ln([[250, 68], [250, 52]], 4, 2), box(230, 26, 40, 26, 2, label='5.0 N'), dim(90, 88, 170, 88, '0.25 m', 0, 8, 1), dim(170, 88, 250, 88, '?', 0, 8, 2)], 'A beam on a pivot with an 8.0 N weight 0.25 m to the left and a 5.0 N weight at an unknown distance to the right.')})

pic('g9-a8',
  scene=P(130, [ln([[0, 14], [340, 84]], 4, 5), ic('cyclist', 170, 52, 90, 1, rot=12), ar(224, 104, 272, 114, 1), tx('steep hill, low gear', 250, 26, 4)],
    'A cyclist climbs a steep hill in a low gear.'),
  setup=P(140, [gl(), ic('bicycle', 142, 9, 150), *tick(98, 8, '', 2, 9), *tick(300, 8, '', 2, 9), dim(98, 124, 300, 124, 'distance for one turn of the pedals', 0, 7, 3), dict(line=[[98, 14], [98, 118]], c=2, w=1.4, dash=True), dict(line=[[300, 14], [300, 118]], c=2, w=1.4, dash=True), tx('mark the', 260, 44, 2), tx('ground', 260, 28, 2)],
    'A bicycle beside two marks on the ground that show how far it rolls for one turn of the pedals.'),
  exit={'e2': P(164, [dict(gear=[92, 82, 24, 12, 0], c=1), dict(gear=[189, 82, 72, 36, 5], c=2), tx('12 teeth', 60, 134, 1), tx('driver', 60, 118, 1), tx('36 teeth', 290, 134, 2, 'start')], 'A gear with 12 teeth drives a gear with 36 teeth.', W=380),
    'e1': P(160, [circ(120, 100, 54, 4, False), circ(120, 100, 14, 1), ln([[106, 100], [106, 34]], 4, 2), box(84, 8, 44, 26, 1, label='250 N'), ar(174, 100, 174, 56, 2, label='effort ?', at='end'), tx('wheel radius 0.45 m', 260, 136, 4), tx('axle radius 0.090 m', 260, 118, 1)], 'A windlass: a wheel of radius 0.45 m on an axle of radius 0.090 m, lifting a 250 N load.')})

pic('g9-w34',
  scene=P(140, [ln([[20, 130], [100, 130]], 4, 5), *pend(60, 130, 74, 24), dict(line=[[60, 130], [36, 56]], c=4, w=1.4, dash=True), dict(circle=[33, 48, 8], c=2), ic('stopwatch', 158, 40, 46, 1), ic('stopwatch', 226, 40, 46, 2), ic('stopwatch', 294, 40, 46, 3), tx('1.42 s', 158, 24, 1), tx('1.47 s', 226, 24, 2), tx('1.38 s', 294, 24, 3)],
    'A swinging pendulum and three stopwatches that read 1.42 s, 1.47 s and 1.38 s for the same swing.'),
  setup=P(170, [ruler_up(150, 40, 126), ic('hand', 116, 40, 58, mid=True), ic('hand', 184, 160, 54, 2, flip=True, mid=True), tx('friend lets go', 222, 156, 2, 'start'), tx('catch it here', 78, 14, 1), ar(196, 116, 196, 76, 4, 2.5), tx('read the distance', 214, 60, 3, 'start'), tx('at your thumb', 214, 44, 3, 'start')],
    'A friend holds a ruler upright with its zero between your open finger and thumb, then lets go for you to catch it.'),
  worked={0: P(70, [ln([[30, 34], [310, 34]], 4, 2), *[z for i in range(5) for z in (ln([[50 + 60 * i, 29], [50 + 60 * i, 39]], 4, 1.6), tx(['4.8', '5.0', '5.2', '5.4', '5.6 cm'][i], 50 + 60 * i, 12, 4))], *[dot(50 + 300 * (v - 4.8), 48, 2) for v in (5.0, 5.2, 5.4, 5.6)]], 'The four readings, 5.0, 5.2, 5.4 and 5.6 cm, as dots above a scale.'),
    2: P(92, [ln([[30, 24], [320, 24]], 4, 2), *[z for i in range(5) for z in (ln([[50 + 60 * i, 19], [50 + 60 * i, 29]], 4, 1.6), tx(['2.5', '2.6', '2.7', '2.8', '2.9'][i], 50 + 60 * i, 4, 4))], ln([[80, 50], [200, 50]], 1, 3), dot(140, 50, 1), ln([[182, 78], [278, 78]], 2, 3), dot(230, 78, 2), tx('group 1', 40, 46, 1), tx('group 2', 140, 74, 2)], 'Two density results drawn as ranges on one scale: 2.55 to 2.75 and 2.72 to 2.88 g/cm³.'),
    3: P(150, [ruler_up(110, 26, 120), ic('hand', 76, 80, 56, mid=True), dim(150, 80, 150, 140, '20 cm', 10, -4, 3, 'start'), tx('caught here', 60, 48, 1)], 'A falling ruler caught between finger and thumb after it has fallen 20 cm.')},
  exit={'e2': P(66, [ln([[30, 30], [310, 30]], 4, 2), *[z for i in range(6) for z in (ln([[50 + 48 * i, 25], [50 + 48 * i, 35]], 4, 1.6), tx(['19', '20', '21', '22', '23', '24 cm'][i], 50 + 48 * i, 8, 4))], dot(98, 44, 2), dot(194, 44, 2), dot(194, 56, 2), dot(290, 44, 2)], 'Four readings as dots above a scale: 20, 22, 22 and 24 cm.')})

pic('g9-w22',
  scene=P(150, [gl(), ic('house', 60, 9, 60, 1), ic('house', 120, 9, 50, 2), ic('house', 290, 9, 62, 3), *[ln([[210 + 10 * a, 112 + 10 * b], [210 + 30 * a, 112 + 30 * b]], 2, 3) for a, b in ((1, 0), (.7, .7), (0, 1), (-.7, .7), (-1, 0), (-.7, -.7), (0, -1), (.7, -.7))], ic('person', 200, 9, 18, 4), tx('flash…', 138, 120, 2), tx('…BANG!', 292, 100, 2)],
    'A firework bursts high above the rooftops while a person watches from the ground.'),
  setup=P(106, [gl(20, 330), ic('slinky', 180, 10, 220), ic('hand', 40, 30, 50, mid=True), ic('hand', 318, 30, 50, 2, flip=True, mid=True), ar(20, 72, 62, 72, 2, 2.5), tx('one sharp push', 72, 68, 2, 'start'), dim(70, 92, 290, 92, '2.0 m', 0, 8)],
    'A slinky stretched 2.0 m along a smooth floor between two hands; one hand gives it a sharp push.'),
  exit={'e2': P(100, [ic('speaker', 30, 22, 40), dict(line=[[60 + 4 * i, 50 + 24 * __import__('math').sin(i * 4 / 90 * 2 * __import__('math').pi)] for i in range(68)], c=1, w=2.5), dim(82.5, 88, 172.5, 88, 'λ = 0.68 m', 0, 8), tx('500 Hz', 30, 6, 4)], 'A loudspeaker sends out a 500 Hz sound wave whose wavelength is marked as 0.68 m.')})

pic('g9-w23',
  scene=P(140, [water(0, 20, 340, 78), dict(line=[[0, 24], [70, 16], [150, 26], [240, 14], [340, 22]], c=4, w=4, smooth=True), ic('ship', 170, 92, 110, 2), dim(240, 22, 240, 92, 'how deep?', 10, -4, 3, 'start'), tx('seabed', 40, 4, 4)],
    'A survey ship floats on the sea, far above the seabed.'),
  setup=P(120, [gl(), ic('person', 50, 9, 40, 1), tx('clap!', 88, 76, 2), box(290, 9, 26, 104, 4), tx('tall wall', 262, 100, 4), dim(70, 56, 288, 56, '20 m to 60 m', 0, 8), ic('phone', 104, 9, 20), tx('timer', 136, 20, 1)],
    'A person claps at a measured distance, from 20 m to 60 m, in front of a tall wall; a phone times the echo.'),
  exit={'e3': P(120, [water(0, 18, 340, 78), gl(0, 340, 16), ic('ship', 110, 90, 90, 2), ar(100, 86, 100, 22, 1, 2.5), ar(124, 22, 124, 86, 2, 2.5), dim(240, 18, 240, 92, '3000 m', 10, -4, 3, 'start')], 'A ship sends a sonar pulse down to the seabed 3000 m below, and it returns.')})

pic('g9-c16',
  scene=P(140, [ic('sun', 60, 112, 50, mid=True), dict(line=[[0, 30], [170, 30], [204, 6]], c=2, w=4), water(190, 6, 150, 18), ic('person', 100, 31, 26, 1), tx('hot sand', 60, 14, 2), tx('cool sea', 290, 38, 1), ar(280, 70, 190, 70, 1, label='breeze', at='mid')],
    'A beach at noon under a hot Sun: hot sand, a cool sea, and a breeze blowing in from the water.'),
  setup=P(140, [bench(10, 330, 8), ic('lamp', 170, 92, 70, 2), ic('dish', 90, 11, 96), ic('dishwater', 250, 11, 96), ic('thermometer', 90, 16, 14), ic('thermometer', 250, 16, 14), tx('dry sand', 32, 48, 2), tx('water', 306, 48, 1)],
    'A dish of dry sand and an identical dish of water under one lamp, with a thermometer in each.'),
  exit={'e4': P(140, [ic('earth', 240, 70, 116, mid=True), ar(20, 60, 181, 60, 2, 2), ar(20, 80, 181, 80, 2, 2), ar(20, 106, 193, 106, 2, 2), ar(20, 126, 221, 126, 2, 2), tx('near the equator', 88, 66, 4), tx('near a pole', 88, 112, 4), tx('two equal beams of sunlight', 88, 26, 2)], 'Parallel beams of sunlight reach the Earth near the equator and near the poles.')})

pic('g9-w35',
  scene=P(110, [bench(10, 330, 8), ic('glasswater', 90, 11, 56), ic('glasswater', 250, 11, 56), ic('icecube', 90, 16, 16), ic('icecube', 250, 16, 16), ic('thermometer', 130, 11, 13), ic('thermometer', 290, 11, 13), tx('hot', 90, 88, 2), tx('cold', 250, 88, 1), tx('a lump of sugar in each', 170, 104, 4)],
    'A glass of hot water and a glass of cold water, each with a lump of sugar in it.'),
  setup=P(130, [bench(10, 330, 8), ic('beaker', 90, 11, 66), ic('thermometer', 80, 24, 14), ln([[104, 24], [122, 104]], 3, 4), tx('stirrer', 146, 100, 3), tx('100 mL', 90, 122, 1), ic('scale', 200, 11, 66, 2), tx('5.0 g sugar', 200, 56, 2), ic('stopwatch', 296, 12, 44)],
    'A beaker holding 100 mL of water, a thermometer and a stirrer, with a balance for 5.0 g of sugar and a stopwatch.'),
  worked={2: P(110, [bench(10, 330, 8), ic('beaker', 90, 11, 46), ic('beaker', 240, 11, 80), tx('100 mL', 90, 66, 1), tx('5.0 g sugar', 90, 82, 2), tx('250 mL', 240, 96, 1), tx('? g', 304, 44, 2)], 'A small beaker with 100 mL of water and 5.0 g of sugar, and a big one with 250 mL and an unknown mass of sugar.'),
    3: P(120, [ln([[20, 112], [320, 112]], 4, 5), *[z for i in range(6) for z in pend(45 + 50 * i, 112, 22 + 12 * i, 0, 1, 6)], tx('six lengths, three timings each', 170, 6, 4)], 'Six pendulums of different lengths in a row.')},
  exit={'e2': P(140, [ln([[30, 132], [310, 132]], 4, 5), ln([[80, 132], [80, 60]], 2, 2), ln([[170, 132], [170, 72]], 2, 5), ln([[260, 132], [260, 82]], 2, 9), ic('weight', 78, 24, 30), ic('weight', 168, 36, 30), ic('weight', 258, 46, 30), tx('thin', 110, 100, 2), tx('thick', 296, 104, 2)], 'Three rubber bands, from thin to thick, each stretched by the same load.')})

pic('g9-w36',
  scene=P(130, [gl(), ic('cakecase', 90, 92, 56, 1), ic('cakecase', 240, 92, 56, 2), ic('cakecase', 240, 99, 56, 2), ar(90, 84, 90, 48, 1, 2.5), ar(240, 84, 240, 34, 2, 2.5), tx('one case', 90, 12 + 14, 1), tx('two, stacked', 240, 12 + 6, 2)],
    'One paper cake case falling beside a stack of two.'),
  setup=P(180, [gl(), ln([[60, 8], [60, 176]], 4, 5), dict(line=[[60, 88], [214, 88]], c=1, w=1.6, dash=True), tx('1.00 m mark', 222, 84, 1, 'start'), tx('drop from 2 m', 222, 160, 2, 'start'), ic('cakecase', 150, 154, 56, 2), ic('cakecase', 150, 161, 56, 2), ar(150, 148, 150, 98, 2, 2.5), dim(100, 9, 100, 88, 'last metre', 8, -4, 3, 'start'), ic('phone', 300, 9, 28), tx('film it', 300, 66, 4)],
    'A stack of cake cases is dropped from 2 m beside a wall marked at 1.00 m, and filmed over the last metre.'),
  worked={0: P(160, [gl(), ln([[60, 8], [60, 156]], 4, 5), dict(line=[[60, 110], [230, 110]], c=1, w=1.6, dash=True), *[ic('cakecase', 150, 116 + 7 * i, 56, 2) for i in range(3)], ar(150, 108, 150, 20, 2), dim(82, 9, 82, 110, '1.00 m', 8, -4, 3, 'start'), tx('three cases', 196, 132, 2, 'start'), ic('stopwatch', 280, 40, 40), tx('0.44 s', 280, 26, 1)],
      'A stack of three cake cases falls the last 1.00 m to the floor in 0.44 s.'),
    3: P(72, [ln([[20, 28], [320, 28]], 4, 2), *[z for i in range(5) for z in (ln([[40 + 65 * i, 23], [40 + 65 * i, 33]], 4, 1.6), tx(['2.9', '3.0', '3.1', '3.2', '3.3 m/s'][i], 40 + 65 * i, 8, 4))], ln([[79, 48], [196, 48]], 2, 3), dot(137.5, 48, 2), dot(235, 48, 1), tx('measured', 137, 60, 2), tx('predicted', 235, 60, 1)],
      'A scale of speed from 2.9 to 3.3 m/s. The measured value, 3.05 m/s, is drawn with its uncertainty; the predicted value, 3.20 m/s, is a dot to the right of that range.')},
  exit={'e2': PLOT((0, 6, 'number of cases', 1), (0, 14, 'v² (m²/s²)', 2), [dict(line=[[0, 0], [6, 12]], c=1), dict(points=[[1, 2.1], [2, 3.9], [3, 6.1], [4, 7.9], [5, 10.1]], c=2)], 'A straight-line graph of v² against the number of cases, through the origin, rising 2.0 m²/s² for each case.')})

# ---------- the Additional units ----------
def crown(x, y, k=1, c=2):
    """A crown whose base stands at (x, y)."""
    q = [(-26, 0), (-32, 34), (-17, 18), (0, 40), (17, 18), (32, 34), (26, 0), (-26, 0)]
    return [dict(area=[[x + a * k, y + b * k] for a, b in q], c=c), ln([[x + a * k, y + b * k] for a, b in q], c, 2.5), *[circ(x + a * k, y + (b + 3) * k, 3 * k, c) for a, b in ((-32, 34), (0, 40), (32, 34))], ln([[x - 25 * k, y + 7 * k], [x + 25 * k, y + 7 * k]], c, 1.8)]

pic('g9-x1',
  scene=P(170, [gl(), ln([[170, 8], [170, 146]], 4, 4), ln([[84, 146], [256, 146]], 4, 4), ln([[84, 146], [50, 74]], 4, 1.6), ln([[84, 146], [118, 74]], 4, 1.6), ln([[256, 146], [222, 74]], 4, 1.6), ln([[256, 146], [290, 74]], 4, 1.6), ln([[44, 74], [124, 74]], 4, 4), ln([[216, 74], [296, 74]], 4, 4),
      *crown(84, 77, 0.9), box(226, 77, 28, 14, 2), box(256, 77, 28, 14, 2), box(241, 91, 28, 14, 2), tx('the crown', 84, 50, 2), tx('1000 g of pure gold', 256, 50, 2), tx('?', 84, 124, 2, s=18)],
    'A crown on one side of a balance and three small gold bars on the other. The balance is level: both have a mass of 1000 grams.'),
  setup=P(180, [bench(0, 350, 8), *cyl(70, 14, 40, 110, 0, 100, 20, 40, minor=2, unit=''), *cyl(196, 14, 40, 110, 0, 100, 20, 61, minor=2, unit=''), tx('cm³', 44, 84, 4, 'end'), *[circ(204 + 12 * (k % 3), 30 + 11 * (k // 3), 5.5, 2) for k in range(9)], tx('before', 90, 166, 1), tx('with 10 marbles', 216, 166, 2), ar(262, 70, 262, 92, 2), tx('rise = volume', 256, 112, 2, 'start'), ic('scale', 316, 11, 62), ic('cup', 316, 34, 34, 2), tx('mass', 318, 66, 4)],
    'Two measuring cylinders, before and after ten marbles go in: the water rises from 40 to about 61 cubic centimetres. Beside them a cup stands on a kitchen balance.', W=360),
  exit={'e2': P(158, [*cyl(80, 0, 40, 112, 38, 46, 2, 40, minor=2), *cyl(230, 0, 40, 112, 38, 46, 2, 43, minor=2), circ(250, 40, 9, 2, False, w=4), ln([[250, 31], [250, 12]], 2, 4), ln([[250, 14], [258, 14]], 2, 3), ln([[250, 20], [257, 20]], 2, 3), dict(line=[[250, 49], [250, 150]], c=2, w=1.2, dash=True), tx('the key', 288, 40, 2, 'start'), tx('25.5 g', 288, 24, 2, 'start')], 'Two measuring cylinders. The water stands at 40 cubic centimetres in the first, and at 43 in the second, where a key hangs under water.')},
  puzzle=P(136, [gl(), box(70, 9, 130, 72, 3), ln([[118, 81], [118, 94], [152, 94], [152, 81]], 4, 4), ln([[96, 9], [96, 81]], 3, 1.6), ln([[174, 9], [174, 81]], 3, 1.6), dim(70, 108, 200, 108, '50 cm', 0, 8), dim(212, 9, 212, 81, '35 cm', 10, -4, 3, 'start'), tx('15 cm deep', 135, 38, 3), ic('runner', 304, 9, 46, 4), tx('?', 304, 104, 4, s=18)],
    'A suitcase 50 centimetres wide, 35 centimetres tall and 15 centimetres deep, and a running thief.'))

pic('g9-x2',
  scene=P(216, [gl(), dict(area=[[146, 9], [139, 45], [146, 82], [193, 82], [200, 45], [193, 9]], c=2), ln([[146, 9], [139, 45], [146, 82], [193, 82], [200, 45], [193, 9], [146, 9]], 2, 3), ln([[142, 28], [197, 28]], 2, 2), ln([[142, 64], [197, 64]], 2, 2), ln([[166, 82], [166, 206]], 1, 2), ln([[173, 82], [173, 206]], 1, 2), ln([[166, 206], [158, 214]], 1, 2), ln([[173, 206], [181, 214]], 1, 2), ln([[206, 8], [206, 190]], 4, 2.5), ln([[226, 8], [226, 190]], 4, 2.5), *[ln([[206, 20 + 16 * k], [226, 20 + 16 * k]], 4, 1.6) for k in range(11)], ic('reacher', 222, 132, 30, 1, flip=True), dim(122, 84, 122, 206, '10 m', -10, -4, 3, 'end'), tx('full of water', 130, 40, 2, 'end'), tx('one jug', 252, 176, 1, 'start'), tx('of water', 252, 160, 1, 'start')],
    'A barrel full of water with a thin pipe 10 metres tall fixed into its lid. A person on a ladder is about to pour one jug of water into the top of the pipe.'),
  setup=P(196, [bench(0, 360, 8), *tank(26, 12, 120, 130, 108), dict(line=[[86, 58], [86, 172], [100, 184], [212, 184], [226, 172], [226, 60], [240, 44], [262, 44], [276, 60], [276, 160]], c=4, w=6, smooth=False), dict(area=[[70, 40], [102, 40], [90, 60], [82, 60]], c=2), ln([[70, 40], [102, 40]], 2, 4), dict(line=[[226, 92], [226, 60], [240, 44], [262, 44], [276, 60], [276, 128]], c=1, w=4), dim(54, 40, 54, 120, '', 0, 0), tx('depth', 34, 128, 3, 'start'), dict(line=[[226, 92], [312, 92]], c=2, w=1.4, dash=True), dict(line=[[276, 128], [312, 128]], c=2, w=1.4, dash=True), dim(304, 92, 304, 128, 'read this', 8, -4, 2, 'start'), tx('funnel', 86, 22, 2), tx('coloured water', 262, 22, 1)],
    'A funnel covered with a balloon skin hangs in a bucket of water. A plastic tube joins it to a U-shaped tube of coloured water, whose two levels stand at different heights.', W=370),
  exit={'e3': P(190, [gl(0, 350), ln([[60, 8], [76, 130]], 4, 3), ln([[120, 8], [104, 130]], 4, 3), box(50, 130, 80, 44, 1), dict(line=[[90, 130], [90, 24], [250, 24], [250, 40]], c=1, w=4), box(236, 40, 90, 60, 4, False), ln([[230, 100], [281, 132], [332, 100]], 4, 3), dict(line=[[250, 40], [250, 54], [268, 54], [268, 48]], c=1, w=4), tx('tap', 282, 48, 1, 'start'), dict(line=[[130, 150], [196, 150]], c=3, w=1.4, dash=True), dict(line=[[196, 51], [236, 51]], c=3, w=1.4, dash=True), dim(196, 51, 196, 150, '25 m', -10, -4, 3, 'end')], 'A water tower with its water 25 metres above a kitchen tap in a house.', W=350)},
  puzzle=P(160, [box(0, 0, 340, 104, 1), dict(line=[[0, 104], [340, 104]], c=1, w=2.5), ic('sitter', 160, 4, 46, 2), dict(line=[[167, 58], [180, 62], [184, 70], [184, 140]], c=3, w=3.5), tx('a long reed', 192, 128, 3, 'start'), dim(110, 30, 110, 104, '2.0 m', -10, -4, 4, 'end'), ic('plant', 296, 104, 36, 3), ar(214, 34, 188, 34, 2), tx('the water presses', 220, 30, 2, 'start')],
    'A boy sits under the surface of a pond with a long reed in his mouth that reaches the air. His chest is 2 metres down, and an arrow shows the water pressing on it.'))

pic('g9-x3',
  scene=P(150, [dict(area=[[128, 46], [212, 46], [204, 136], [136, 136]], c=1), ln([[128, 46], [136, 140], [204, 140], [212, 46]], 4, 3), box(116, 38, 108, 7, 2), tx('card', 234, 38, 2, 'start'), tx('water', 170, 88, 1), tx('a glass, upside down', 224, 124, 4, 'start'), tx('What holds it up?', 170, 12, 2)],
    'A glass full of water, held upside down. Only a piece of card covers its mouth, and the water stays in.'),
  setup=P(190, [gl(0, 350), stairs(40, 8, 9, 28, 18), ic('walker', 110, 63, 28, 1), dim(326, 8, 326, 170, '', 0, 0), tx('height', 318, 180, 3, 'end'), ic('phone', 60, 110, 30), tx('1009.02 hPa', 84, 142, 2, 'start'), tx('at the bottom', 84, 126, 2, 'start')],
    'A person climbs a flight of stairs. A phone shows the air pressure at the bottom, 1009.02 hectopascals, and the height climbed is marked at the side.', W=350),
  exit={'e3': P(170, [gl(), box(196, 9, 62, 154, 4, False), box(204, 104, 46, 52, 1), box(204, 14, 46, 52, 1, False, dash=True), ar(227, 70, 227, 100, 2), ic('person', 227, 108, 16, 1), tx('1003.0 hPa', 268, 124, 1, 'start'), tx('1009.0 hPa', 268, 34, 1, 'start'), dim(180, 14, 180, 104, '?', -10, -4, 3, 'end')], 'A lift goes up inside a building. At the bottom the pressure is 1009.0 hectopascals and at the top 1003.0.')},
  puzzle=P(170, [circ(170, 84, 78, 1, False, dash=True), ic('earth', 170, 84, 136, mid=True), tx('air', 268, 146, 1), ln([[258, 144], [232, 128]], 1, 1.6), ln([[170, 84], [218, 84]], 2, 2.5), tx('6400 km', 196, 92, 2), tx('10 tonnes above', 8, 24, 3, 'start'), tx('each square metre', 8, 8, 3, 'start')],
    'The Earth with a thin layer of air around it, not to scale. Its radius is 6400 kilometres.'))

pic('g9-x4',
  scene=P(160, [box(0, 0, 340, 60, 1), dict(line=[[0, 60], [340, 60]], c=1, w=2.5), ic('puller', 104, 6, 62, 2, flip=True), dict(ellipse=[172, 34, 26, 18], c=4, w=2.5, fill=True), tx('easy', 172, 72, 3), dict(ellipse=[270, 104, 26, 18], c=4, w=2.5, fill=True), ar(270, 86, 270, 64, 2), tx('heavy!', 270, 132, 2), dict(line=[[200, 44], [242, 86]], c=4, w=2, dash=True)],
    'A person stands in a river and lifts a big stone. Under the water it is easy to lift; above the water it is heavy.'),
  setup=P(176, [bench(0, 340, 8), *tank(60, 12, 170, 130, 104), box(120, 46, 56, 96, 4, False), box(120, 46, 56, 34, 3), *[ln([[120, 46 + 10 * k], [120 + (14 if k % 2 == 0 else 8), 46 + 10 * k]], 2, 1.8) for k in range(1, 9)], dim(194, 46, 194, 116, 'read this', 46, -4, 2, 'start'), dict(line=[[176, 46], [198, 46]], c=2, w=1.4, dash=True), tx('sand', 148, 58, 3), tx('a jar with a scale', 148, 152, 4), tx('water', 90, 24, 1), ic('scale', 294, 11, 66), tx('then weigh it', 294, 46, 4)],
    'A jar with some sand in it floats upright in a bucket. A scale on its side shows how deep its bottom is. A kitchen balance stands beside the bucket.'),
  puzzle=P(136, [*tank(10, 0, 150, 110, 74), ic('rowboat', 80, 62, 92, 2), dict(ellipse=[80, 88, 11, 8], c=4, w=2.5, fill=True), *tank(190, 0, 150, 110, 74), ic('rowboat', 280, 66, 92, 2), dict(ellipse=[212, 12, 11, 8], c=4, w=2.5, fill=True), tx('before', 85, 118, 4), tx('after', 265, 118, 4), tx('level?', 212, 80, 1)],
    'Before: a boat with a heavy stone in it floats in a small pool. After: the stone lies on the bottom and the boat floats without it.'))

pic('g9-x5',
  scene=P(132, [gl(), ic('ball', 74, 74, 18, 2), ar(88, 83, 146, 83, 2, label='25 m/s', at='mid'), ic('pusher', 246, 9, 82, 1, flip=True), ar(206, 120, 250, 120, 1), tx('hands pull back', 262, 120, 1, 'start')],
    'A cricket ball flies towards a fielder, who holds out her hands. An arrow shows that she pulls them back as the ball arrives.', W=370),
  setup=P(196, [gl(), ln([[52, 8], [52, 190]], 4, 5), ruler_up(68, 10, 170), ic('ball', 132, 150, 26, 2), ar(132, 146, 132, 42, 2, 2.5), ar(244, 40, 244, 90, 1, 2.5), ic('ball', 244, 94, 26, 1), tx('v₁, down', 142, 60, 2, 'start'), tx('v₂, up', 254, 60, 1, 'start'), dict(line=[[80, 163], [118, 163]], c=2, w=1.5, dash=True), dict(line=[[80, 107], [230, 107]], c=1, w=1.5, dash=True), tx('drop height', 152, 166, 2, 'start'), tx('bounce height', 264, 108, 1, 'start'), ic('phone', 372, 9, 24), tx('film it', 372, 62, 4)],
    'A ball is dropped beside a ruler on a wall and bounces back to a lower height, filmed by a phone. Its velocity is v1 downwards before the bounce and v2 upwards after it.', 'The velocity turns round, so the change in momentum is m(v₁ + v₂).', W=400),
  exit={'e3': P(96, [gl(), box(300, 9, 16, 70, 4), ic('ball', 90, 52, 20, 1), ar(106, 62, 160, 62, 1, label='3.0 m/s', at='mid'), ic('ball', 256, 12, 20, 2), ar(240, 22, 190, 22, 2, label='2.0 m/s', at='mid', side='right'), tx('0.40 kg', 52, 62, 1)], 'A 0.40 kilogram ball rolls right to a barrier at 3.0 metres per second and rolls back at 2.0 metres per second.')},
  puzzle=P(150, [gl(0, 380), ln([[110, 140], [118, 100], [132, 74], [118, 48], [110, 22]], 1, 4), tx('bedsheet', 112, 150, 1), circ(118, 74, 8, 2), ar(30, 74, 92, 74, 2, label='15 m/s', at='mid'), box(340, 9, 16, 126, 4), tx('wall', 348, 146, 4), circ(329, 74, 8, 2), ar(262, 74, 302, 74, 2, label='3 m/s', at='mid')],
    'On the left an egg flies at 15 metres per second into a hanging bedsheet, which bulges. On the right an egg moves at 3 metres per second into a wall.', W=380))

pic('g9-x6',
  scene=P(128, [box(0, 0, 340, 12, 1), ic('person', 186, 12, 40, 1), ic('box', 214, 44, 20, 2), tx('smooth ice', 186, 122, 4), ic('tree', 26, 12, 52), tx('shore', 26, 96, 3), dim(56, 24, 160, 24, '20 m', 0, 14)],
    'A person with a bag stands still in the middle of a sheet of smooth ice. The shore, with a tree, is 20 metres away.'),
  setup=P(124, [gl(), ic('toycar', 128, 9, 64, 1), ic('toycar', 220, 9, 64, 2, flip=True), ln([[160, 14], [168, 34], [174, 14], [180, 34], [188, 14]], 3, 3), tx('A', 128, 52, 1), tx('B', 220, 76, 2), ic('coin', 208, 39, 16, 2), ic('coin', 208, 45, 16, 2), ic('coin', 230, 39, 16, 2), ar(94, 24, 44, 24, 1), ar(254, 24, 304, 24, 2), tx('bent card', 174, 104, 3), dict(line=[[174, 92], [174, 40]], c=3, w=1.5, dash=True), tx('coins', 262, 52, 2)],
    'Two toy cars stand back to back with a bent strip of card squeezed between them. Coins are taped to car B. Arrows show the cars moving apart.'),
  exit={'e4': P(118, [gl(), ic('skater', 150, 9, 54, 1), ic('ball', 236, 62, 18, 2), ar(250, 71, 318, 71, 2, label='10 m/s', at='mid'), tx('4.0 kg', 236, 98, 2), tx('50 kg', 150, 112, 1), ar(112, 54, 66, 54, 1, label='?', at='mid', side='right')], 'A 50 kilogram skater has thrown a 4.0 kilogram ball to the right at 10 metres per second; her own speed to the left is unknown.')},
  puzzle=P(128, [box(0, 0, 380, 12, 1), ic('person', 196, 12, 40, 1), ic('box', 292, 56, 22, 2), ar(306, 66, 360, 66, 2, label='7.0 m/s', at='mid'), tx('4.0 kg', 292, 98, 2), ar(170, 66, 128, 66, 1, label='?', at='mid', side='right'), tx('56 kg', 196, 118, 1), ic('tree', 28, 12, 52), tx('shore', 28, 96, 3), dim(60, 26, 170, 26, '20 m', 0, 14)],
    'A person on the ice has thrown a 4 kilogram bag away from the shore at 7 metres per second and slides towards the shore, 20 metres away.', W=380))

# ---------- the Extra weeks: a picture on every day but Day 3, which has its animation ----------
def cylinder_drop(x, y): return ic('cylinder', x, y, 32)

pic('g9-w14',
  scene=P(140, [dict(line=[[0, 22], [90, 14], [190, 20], [340, 14]], c=4, w=3, smooth=True), ic('reacher', 170, 18, 46, 1), ic('hammer', 216, 110, 44, rot=60, mid=True), ic('feather', 126, 110, 44, rot=80, mid=True), ic('earth', 306, 112, 34, mid=True), tx('on the Moon', 46, 126, 4)],
    'An astronaut on the Moon holds a hammer and a feather, ready to drop them.'),
  idea=P(150, [gl(0, 160), gl(180, 340), ic('person', 60, 9, 46), ic('person', 240, 9, 46), ar(100, 116, 100, 30, 2, label='490 N', at='mid'), ar(280, 78, 280, 64, 2), tx('80 N', 308, 68, 2), tx('Earth', 60, 124, 1), tx('Moon', 240, 124, 1), tx('50 kg', 136, 16 + 8, 4), tx('50 kg', 316, 24, 4)],
    'The same 50 kg person on Earth and on the Moon. The weight arrow is 490 N long on Earth and only 80 N on the Moon; the mass is the same.', 'The same mass, a different weight.'),
  worked={1: P(150, [box(10, 20, 90, 120, 4), water(100, 6, 230, 16), ic('person', 78, 141 - 1, 0.1), dot(112, 136, 2, 6), ar(112, 128, 112, 28, 2, 2.5), tx('3.0 s', 134, 80, 2, 'start'), dim(230, 22, 230, 138, 'how high?', 10, -4, 3, 'start')], 'A stone dropped from a cliff hits the sea 3.0 s later.')},
  setup=P(170, [gl(), ruler_up(60, 9, 150), circ(196, 146, 7, 2, False, w=3), ln([[196, 139], [196, 120]], 2, 3.5), ln([[196, 126], [204, 126]], 2, 3), tx('keys', 228, 142, 2), ar(196, 112, 196, 30, 2, 2.5), box(166, 9, 60, 8, 1), tx('tray', 246, 16, 1), dim(96, 18, 96, 120, 'drop height', 8, 26, 3, 'start'), ic('phone', 300, 9, 30), tx('two-click', 300, 94, 4), tx('timer', 300, 78, 4)],
    'Keys are dropped onto a tray from a measured height beside an upright ruler; a phone times the fall.'),
  exit={'e3': P(130, [ic('skydiver', 150, 62, 84, 2, mid=True), ar(150, 88, 150, 122, 1, 3, label='air resistance', at='mid', side='right'), ar(150, 38, 150, 4, 2, 3, label='weight', at='mid'), tx('steady speed', 60, 60, 4)], 'A skydiver falling at a steady terminal velocity, with her weight down and air resistance up.')})

pic('g9-w16',
  scene=P(190, [ic('earth', 170, 50, 100, mid=True), ic('reacher', 170, 98, 26, 2), ar(184, 158, 184, 186, 2), tx('back down again…', 90, 162, 1), tx('…or never?', 256, 162, 2)],
    'A person on the Earth throws a ball straight up.'),
  idea=P(170, [ic('earth', 90, 60, 88, mid=True), dict(line=[[100, 104], [118, 126], [136, 104]], c=1, w=2, smooth=True, dash=True), dict(line=[[90, 105], [140, 146], [230, 164], [330, 168]], c=2, w=2.5, smooth=True), tx('too slow: falls back', 200, 100, 1), tx('11.2 km/s or more: never returns', 240, 134, 2)],
    'Two launches from Earth. The slow one curves back to the ground; at 11.2 km/s or more the path never returns.'),
  worked={1: P(120, [ic('moon', 90, 60, 84, mid=True), ic('rocket', 148, 72, 22, 2, rot=-70, mid=True), ar(170, 80, 240, 104, 2), tx('GM and R are both smaller', 236, 40, 4), tx('v = ?', 262, 112, 2)], 'A rocket leaving the Moon at an unknown escape velocity.')},
  setup=P(112, [*[z for x, r, n, c in ((18, 5, 'Moon', 4), (70, 7, 'Mercury', 4), (124, 9, 'Mars', 2), (172, 15, 'Venus', 2), (224, 16, 'Earth', 1), (298, 38, 'Jupiter', 3)) for z in (circ(x, 66, r, c), tx(n, x, 6, c))]],
    'The Moon, Mercury, Mars, Venus, Earth and Jupiter in order of size (not to scale).', 'Not to scale: Jupiter is really 11 times as wide as Earth.'),
  exit={'e3': P(150, [ic('earth', 60, 62, 110, mid=True), ic('satellite', 160, 98, 40, 1), ic('satellite', 260, 84, 100, 2), tx('2 kg probe', 160, 126, 1), tx('2000 kg probe', 262, 126, 2)], 'A 2 kg probe and a 2000 kg probe on their way out from Earth.')})

pic('g9-w17',
  scene=P(110, [bench(10, 330, 8), ic('apple', 90, 11, 46), ic('knife', 90, 64, 110), tx('sharp', 90, 100, 1), ic('apple', 250, 11, 46), box(196, 62, 110, 14, 2), tx('blunt', 250, 100, 2)],
    'A sharp knife and a blunt one, each about to cut an apple.'),
  idea=P(130, [box(20, 8, 120, 26, 4), box(200, 8, 120, 26, 4), ic('pin', 80, 27, 30), box(230, 35, 60, 26, 1), ar(80, 114, 80, 72, 2, label='20 N', at='mid'), ar(260, 114, 260, 68, 2, label='20 N', at='mid'),  tx('small area, big pressure', 82, -8, 1), tx('big area, small pressure', 262, -8, 1)],
    'The same 20 N push on a pin, whose point has a tiny area, and on a block with a large area.', 'The same push: the smaller the area, the bigger the pressure.'),
  worked={1: P(130, [bench(20, 320, 8), ic('cylinder', 90, 11, 34), ic('cylinder', 230, 11, 34), box(217, 76, 25, 14, 1), dot(230, 32, 2, 8), dict(line=[[108, 74], [212, 74]], c=3, w=1.4, dash=True), dict(line=[[248, 89], [270, 89]], c=3, w=1.4, dash=True), tx('+40 cm³', 292, 84, 3), tx('before', 90, 124, 4), tx('stone in', 230, 124, 2)], 'A stone lowered into a measuring cylinder raises the water by 40 cubic centimetres.'),
    2: P(120, [gl(), ic('elephant', 90, 9, 130), ic('heel', 262, 9, 84), tx('50 000 N on four feet', 90, 110, 1), tx('600 N on 1 cm²', 262, 80, 2)], 'An elephant standing on four feet, and one stiletto heel.')},
  setup=P(120, [bench(10, 330, 8), circ(40, 20, 9, 2), circ(68, 24, 13, 2), circ(106, 29, 18, 2), tx('modelling clay', 74, 62, 2), ic('cylinder', 180, 11, 34), tx('volume', 180, 116, 1), ic('scale', 272, 11, 84), circ(272, 60, 12, 2), tx('mass', 272, 84, 3)],
    'Pieces of modelling clay of different sizes, a measuring cylinder for their volumes and a kitchen balance for their masses.'),
  exit={'e4': P(120, [box(60, 8, 220, 24, 4), ic('pin', 170, 24, 44, 2), ar(170, 114, 170, 80, 1, label='20 N', at='mid'), tx('point: 0.5 mm²', 250, 48, 2)], 'A drawing pin pushed into a board with 20 N; its point has an area of 0.5 square millimetres.')})

pic('g9-w18',
  scene=P(130, [water(0, 8, 340, 70), ic('ship', 110, 52, 140, 2), ic('nail', 280, 9, 12), tx('thousands of tonnes', 110, 124, 2), tx('a few grams', 280, 92, 4)],
    'A huge steel ship floats on the sea while a small steel nail lies on the bottom.'),
  idea=P(150, [water(20, 8, 300, 84), box(120, 50, 100, 62, 2), ar(150, 80, 150, 18, 2, 3.5), tx('weight', 160, 26, 2, 'start'), ar(190, 80, 190, 142, 1, 3.5, label='upthrust', at='end'), tx('water', 70, 64, 1), tx('pushed aside', 70, 48, 1), dict(line=[[120, 92], [220, 92]], c=1, w=1.6, dash=True)],
    'A floating block with equal arrows: its weight down and the upthrust up. The upthrust is the weight of the water pushed aside.', 'It sinks until the upthrust equals its weight.'),
  worked={0: P(140, [water(20, 8, 300, 116), ic('skydiver', 120, 40, 76, 3, mid=True), dim(230, 40, 230, 124, '10 m', 10, -4, 3, 'start')], 'A diver 10 m below the surface of a lake.'),
    1: P(130, [box(50, 20, 34, 56, 1), box(230, 20, 86, 56, 1), box(50, 14, 266, 14, 1), ln([[52, 76], [82, 76]], 4, 6), ln([[232, 76], [314, 76]], 4, 6), ar(67, 122, 67, 82, 2, label='200 N', at='start'), ic('car', 273, 80, 74, 2), tx('2 cm²', 24, 46, 1), tx('100 cm²', 196, 46, 1)], 'A hydraulic jack: 200 N on a 2 square centimetre piston lifts a car on a 100 square centimetre piston.')},
  setup=P(180, [ln([[60, 172], [200, 172]], 4, 5), ic('springbalance', 134, 78, 22), box(116, 34, 32, 46, 2), tx('sealed can', 182, 64, 2, 'start'), *[ln([[116, y], [124, y]], 4, 1.5) for y in (42, 50, 58, 66, 74)], ln([[78, 60], [90, 6], [176, 6], [188, 60]], 4, 3), dict(area=[[81, 46], [90, 8], [176, 8], [185, 46]], c=1), tx('water', 208, 24, 1, 'start'), tx('read the newton-meter', 160, 130, 3, 'start')],
    'A sealed can hangs from a newton-meter and is lowered into a bucket of water, one mark at a time.'),
  exit={'e2': P(130, [box(50, 20, 40, 56, 1), box(220, 20, 96, 56, 1), box(50, 14, 266, 14, 1), ln([[52, 76], [88, 76]], 4, 6), ln([[222, 76], [314, 76]], 4, 6), ar(70, 122, 70, 82, 2, label='100 N', at='start'), ar(268, 82, 268, 124, 3, label='? N', at='mid'), tx('10 cm²', 22, 46, 1), tx('400 cm²', 184, 46, 1)], 'A hydraulic press with a 10 square centimetre input piston pushed with 100 N and a 400 square centimetre output piston.')})

pic('g9-w19',
  scene=P(120, [gl(), ln([[10, 40], [120, 40]], 3, 14), ic('hand', 104, 54, 50, rot=0, mid=True), dict(line=[[130, 42], [200, 60], [270, 50], [330, 12]], c=1, w=4, smooth=True), dict(line=[[130, 38], [190, 50], [250, 40], [300, 10]], c=1, w=2, smooth=True), tx('garden hose', 52, 74, 3), tx('thumb over the end', 150, 98, 2)],
    'A thumb over the end of a garden hose, with water spraying a long way.'),
  idea=P(130, [ln([[10, 110], [120, 110], [170, 84], [330, 84]], 4, 4), ln([[10, 20], [120, 20], [170, 46], [330, 46]], 4, 4), *[ar(30, y, 66, y, 1, 2.5) for y in (40, 65, 90)], *[ar(200, y, 290, y, 2, 2.5) for y in (57, 73)], tx('wide: slow', 66, 120, 1), tx('narrow: fast', 250, 96, 2)],
    'Water flows slowly along the wide part of a pipe and quickly along the narrow part.', 'The same volume passes every point each second.'),
  worked={1: P(120, [ln([[10, 104], [130, 104], [170, 76], [330, 76]], 4, 4), ln([[10, 16], [130, 16], [170, 44], [330, 44]], 4, 4), ar(30, 60, 80, 60, 1), tx('1.5 m/s', 56, 74, 1), tx('6 cm²', 56, 36, 1), ar(200, 60, 280, 60, 2), tx('? m/s', 306, 56, 2), tx('2 cm²', 250, 26, 2)], 'A pipe narrows from 6 to 2 square centimetres. Water enters at 1.5 m/s.'),
    2: P(130, [ln([[10, 120], [120, 120], [170, 90], [330, 90]], 3, 5), ln([[10, 10], [120, 10], [170, 40], [330, 40]], 3, 5), ar(40, 65, 90, 65, 1), ar(210, 65, 290, 65, 2), tx('20 m wide, 0.5 m/s', 78, 90, 1), tx('gorge: 8 m wide', 254, 104, 2)], 'Seen from above, a river 20 m wide enters a gorge 8 m wide.')},
  setup=P(110, [ln([[20, 70], [320, 58]], 4, 3), ln([[20, 34], [320, 22]], 4, 3), dict(area=[[20, 66], [320, 54], [320, 26], [20, 38]], c=1), box(150, 48, 60, 14, 2), box(150, 26, 60, 10, 2), tx('blocks narrow the channel', 180, 90, 2), dot(110, 50, 3, 4), ar(116, 50, 146, 48, 3, 2), tx('scrap of paper', 76, 14, 3), ic('stopwatch', 292, 66, 30)],
    'A sloping channel of water narrowed by blocks; a floating scrap of paper is timed along it.'),
  exit={'e4': P(120, [ln([[10, 104], [130, 104], [170, 80], [330, 80]], 4, 4), ln([[10, 16], [130, 16], [170, 40], [330, 40]], 4, 4), ar(30, 60, 76, 60, 1), tx('0.8 m/s', 54, 74, 1), tx('10 cm²', 54, 36, 1), ar(200, 60, 270, 60, 2), tx('? m/s', 298, 56, 2), tx('4 cm²', 250, 22, 2)], 'A pipe narrows from 10 to 4 square centimetres. Water enters at 0.8 m/s.')})

pic('g9-w20',
  scene=P(140, [ln([[20, 124], [100, 124]], 4, 5), dict(ellipse=[118, 124, 24, 8], c=4, fill=True), dict(line=[[122, 118], [123, 60], [121, 20]], c=2, w=12), tx('honey: slowly', 76, 60, 2, 'end'), ln([[200, 124], [270, 124]], 4, 5), dict(ellipse=[288, 124, 24, 8], c=4, fill=True), *[ic('drop', 292 + d, y, 12) for d, y in ((0, 90), (4, 66), (-4, 44), (3, 22))], tx('water: fast', 268, 60, 1, 'end')],
    'Honey pours slowly off one spoon in a thick stream while water runs quickly off another.'),
  idea=P(130, [ln([[20, 12], [320, 12]], 4, 5), *[ar(60, 30 + 20 * i, 90 + 42 * i, 30 + 20 * i, 1, 2.5) for i in range(5)], tx('top layer moves fastest', 180, 130, 1), tx('layer touching the bottom hardly moves', 226, 26, 2, None, 11)],
    'Layers of a liquid flowing over a surface: each layer drags on the next, so the lowest hardly moves and the top moves fastest.', 'Each layer drags on its neighbours: that is viscosity.'),
  worked={0: P(150, [water(110, 6, 120, 140), dot(170, 76, 4, 12), ar(170, 62, 170, 14, 2, 3), tx('weight 0.050 N', 100, 34, 2, 'end'), ar(160, 90, 160, 110, 1, 3), ar(180, 90, 180, 134, 3, 3), tx('upthrust 0.006 N', 100, 104, 1, 'end'), tx('drag ?', 240, 116, 3, 'start')], 'A ball bearing falling steadily through oil: its weight 0.050 N down, upthrust 0.006 N and an unknown drag up.')},
  setup=P(180, [gl(), box(100, 9, 60, 160, 1), ln([[96, 100], [164, 100]], 2, 2.5), ln([[96, 40], [164, 40]], 2, 2.5), dim(184, 40, 184, 100, '10 cm', 10, -4, 2, 'start'), dot(130, 150, 4, 8), ar(130, 140, 130, 112, 4, 2.5), tx('washing-up liquid', 90, 20, 1, 'end'), ic('stopwatch', 290, 40, 44)],
    'A tall tube of washing-up liquid with two marks 10 cm apart low down; a ball falls through it and is timed between the marks.'),
  exit={'e2': P(150, [water(110, 6, 120, 140), dot(170, 76, 4, 12), ar(170, 62, 170, 14, 2, 3), tx('weight 0.10 N', 100, 34, 2, 'end'), ar(160, 90, 160, 112, 1, 3), ar(180, 90, 180, 132, 3, 3), tx('upthrust 0.03 N', 100, 104, 1, 'end'), tx('drag ?', 240, 116, 3, 'start')], 'A ball falling at terminal velocity: weight 0.10 N down, upthrust 0.03 N and an unknown drag up.')})

def swing(x, y, l, dx, c=1):
    import math
    h = math.sqrt(l * l - dx * dx)
    return [ln([[x - 6, y], [x - 6 + dx, y - h]], 4, 2), ln([[x + 6, y], [x + 6 + dx, y - h]], 4, 2), ln([[x - 16 + dx, y - h], [x + 16 + dx, y - h]], 2, 4), ic('sitter', x + 3 + dx, y - h - 27, 32, c)]
pic('g9-w21',
  scene=P(170, [gl(), ln([[80, 8], [110, 160], [230, 160], [260, 8]], 4, 5), swing(170, 160, 104, 50), dict(line=[[170, 160], [120, 70]], c=4, w=1.4, dash=True), tx('pushed higher:', 318, 120, 2), tx('longer, shorter', 318, 104, 2), tx('or the same time?', 318, 88, 2)],
    'A child on a swing, high at one side of the swing.', W=390),
  idea=PLOT((0, 4, 'time (s)', 1), (-10, 10, 'displacement (cm)', 5), [dict(curve='8*cos(180*x)', c=1), dict(arrow=[[0, 9.2], [2, 9.2]], c=2, w=2), dict(text='one period', at=[2.9, 8.6], c=2)], 'A graph of a swinging object against time: a smooth wave that repeats every 2 s.', 'Simple harmonic motion: the same time for every swing.'),
  worked={1: P(150, [ln([[60, 142], [280, 142]], 4, 5), dict(coil=[[130, 142], [130, 70]], n=8, r=10, c=1), ic('weight', 128, 32, 34), tx('0.10 kg', 78, 46, 4), ar(180, 50, 180, 82, 2, 2.5), ar(180, 50, 180, 18, 2, 2.5), tx('k = 40 N/m', 240, 104, 1), tx('up and down', 236, 46, 2)], 'A 0.10 kg mass bobbing up and down on a spring of spring constant 40 N/m.')},
  setup=P(170, [*stand(40, 8, 156, 104), *pend(140, 158, 104, 40), dim(116, 158, 116, 48, 'length', -10, -4, 3, 'end'), tx('pull it a little', 206, 60, 2, 'start'), tx('to one side', 206, 44, 2, 'start'), ic('stopwatch', 282, 104, 42), tx('10 swings', 282, 90, 1)],
    'A pendulum hangs from a stand; its length is measured to the middle of the bob, and a stopwatch times 10 swings.'),
  exit={'e3': P(150, [ln([[40, 142], [300, 142]], 4, 5), dict(coil=[[100, 142], [100, 78]], n=8, r=10, c=1), ic('weight', 98, 42, 32), dict(coil=[[230, 142], [230, 56]], n=8, r=10, c=1), ic('weight', 228, 20, 32), tx('pulled 1 cm', 100, 24, 1), tx('pulled 3 cm', 230, 2, 2)], 'The same mass on a spring pulled down 1 cm, and pulled down 3 cm.')})

pic('g9-w24',
  scene=P(170, [gl(), ln([[14, 8], [50, 160], [280, 160], [316, 8]], 4, 5), swing(200, 160, 104, 20), ic('pusher', 112, 9, 66, 2), ar(152, 60, 184, 60, 2, 2.5), tx('small pushes', 116, 98, 2)],
    'One child gives small pushes to another on a swing.'),
  idea=PLOT((0, 2, 'driving frequency (Hz)', 0.5), (0, 10, 'size of the swing (cm)', 2), [dict(curve='1/sqrt((1-x^2)^2+0.012*x^2)', c=1), dict(line=[[1, 0], [1, 9.6]], c=2, dash=True), dict(text='natural frequency', at=[1.5, 8.4], c=2)], 'A graph of the size of a swing against driving frequency: small everywhere except for a tall peak at the natural frequency.', 'Resonance: big swings when the pushes match the natural frequency.'),
  worked={2: P(130, [box(130, 8, 60, 78, 1, False), ln([[130, 86], [148, 104], [148, 122]], 1, 2), ln([[190, 86], [172, 104], [172, 122]], 1, 2), water(130, 8, 60, 20), ar(80, 118, 140, 122, 2, 2.5), tx('blow', 60, 114, 2), dim(210, 28, 210, 122, '0.20 m of air', 10, -4, 3, 'start')], 'Someone blows across the top of a bottle holding a column of air 0.20 m long.')},
  setup=P(170, [ic('hand', 90, 146, 60, mid=True), ar(150, 156, 180, 156, 2, 2.5), ar(150, 156, 120, 156, 2, 2.5), tx('2 cm side to side', 196, 152, 2, 'start'), *pend(122, 144, 104, 30), ic('ruler', 160, 8, 180), tx('0.5 m of string', 98, 90, 4, 'end'), tx('measure the swing', 160, -10, 1), ic('phone', 290, 60, 26), tx('metronome', 290, 120 - 4, 4)],
    'A hand shakes the top of a string pendulum from side to side in time with a metronome app, above a ruler.'),
  exit={'e4': P(130, [bench(30, 310, 8), ic('girl', 80, 11, 44, 2), dict(line=[[108, 92], [120, 98], [132, 86], [144, 98], [156, 86], [168, 98], [180, 90]], c=1, w=2), tx('one steady note', 144, 114, 1), ln([[230, 11], [262, 11]], 1, 3), ln([[246, 11], [246, 44]], 1, 3), dict(line=[[224, 90], [230, 54], [246, 44], [262, 54], [268, 90]], c=1, w=3), tx('wine glass', 282, 104, 1)], 'A singer holds a steady note beside a wine glass.')})

pic('g9-w25',
  scene=P(110, [gl(), box(20, 14, 170, 46, 1), ln([[14, 60], [196, 60]], 4, 5), ln([[36, 14], [30, 8]], 4, 4), ln([[174, 14], [180, 8]], 4, 4), tx('bath: 40 °C', 104, 82, 1), ic('cup', 280, 11, 40, 2), dict(line=[[270, 50], [274, 58], [270, 66]], c=2, w=2), dict(line=[[282, 50], [286, 58], [282, 66]], c=2, w=2), tx('cup: 100 °C', 280, 82, 2)],
    'A bath full of warm water at 40 °C and a small cup of boiling water at 100 °C.'),
  idea=P(150, [bench(10, 330, 30), ic('beaker', 90, 33, 60), box(220, 33, 56, 56, 2), ic('thermometer', 98, 44, 14), ic('thermometer', 256, 60, 14), tx('1 kg water', 90, 14, 1), tx('1 kg copper', 248, 14, 2), tx('+1 °C', 134, 90, 1), tx('+11 °C', 302, 104, 2), tx('the same energy, 4200 J, given to each', 170, 146, 4)],
    'Equal masses of water and copper given the same 4200 J: the water warms by 1 °C and the copper by about 11 °C.', 'Water has a much bigger specific heat capacity.'),
  worked={0: P(100, [bench(20, 320, 8), ic('kettle', 90, 11, 84), tx('1.5 kg of water', 190, 62, 1, 'start'), tx('20 °C → 100 °C', 190, 42, 2, 'start')], 'A kettle heats 1.5 kg of water from 20 °C to 100 °C.')},
  setup=P(110, [bench(10, 330, 8), ic('microwave', 90, 11, 130), ic('cup', 200, 11, 40), tx('200 g', 200, 52, 1), ic('thermometer', 250, 11, 14), ic('stopwatch', 302, 12, 40), tx('10 s to 50 s', 300, 84, 4)],
    'A microwave oven, a cup of 200 g of cold water, a thermometer and a timer.'),
  exit={'e4': P(120, [ic('sun', 170, 96, 46, mid=True), bench(10, 330, 8), ic('dishwater', 80, 11, 100), ic('dish', 260, 11, 100), ar(140, 84, 104, 50, 2, 2.5), ar(200, 84, 236, 50, 2, 2.5), tx('water', 24, 56, 1), tx('dry sand', 306, 56, 2)], 'Equal masses of water and dry sand in dishes under the same sunshine.')})

pic('g9-w26',
  scene=P(110, [bench(10, 330, 8), ic('glasswater', 90, 11, 60), ic('icecube', 80, 40, 20), ic('icecube', 100, 34, 20), ic('glasswater', 250, 11, 60), tx('ice at 0 °C added', 90, 98, 1), tx('water at 0 °C added', 250, 98, 2)],
    'Two drinks: one cooled with ice at 0 °C, the other with water at 0 °C.'),
  idea=PLOT((0, 30, 'energy supplied', 5), (-20, 120, 'temperature (°C)', 20), [dict(line=[[0, -20], [2, 0]], c=1, w=3), dict(line=[[2, 0], [9, 0]], c=2, w=3), dict(line=[[9, 0], [16, 100]], c=1, w=3), dict(line=[[16, 100], [27, 100]], c=2, w=3), dict(line=[[27, 100], [29, 118]], c=1, w=3), dict(text='melting', at=[5.6, 8], c=2), dict(text='boiling', at=[21.5, 107], c=2), dict(text='water warms', at=[17, 46], c=1)], 'A heating curve for ice: the temperature rises, stays flat at 0 °C while the ice melts, rises to 100 °C, and stays flat while the water boils.', 'Flat parts: the energy changes the state, not the temperature. (Not to scale.)'),
  worked={2: P(90, [ic('icecube', 50, 14, 44), ar(84, 34, 120, 34, 2, 2.5), ic('beaker', 170, 10, 50), ar(208, 34, 244, 34, 2, 2.5), ic('beaker', 292, 10, 50), ic('thermometer', 292, 14, 12), tx('ice, 0 °C', 50, -8, 1), tx('water, 0 °C', 170, -8, 1), tx('water, 20 °C', 292, -8, 2), tx('melt', 102, 46, 2), tx('warm', 226, 46, 2)], 'Ice at 0 °C melts into water at 0 °C, which then warms to 20 °C.')},
  setup=P(110, [bench(10, 330, 8), *[z for i, (n, m) in enumerate(((1, '20 g'), (2, '60 g'), (3, '100 g'))) for z in [ic('glass', 50 + 70 * i, 11, 44), *[ic('icecube', 42 + 70 * i + 14 * (j % 2), 13 + 15 * (j // 2), 15) for j in range(n)], tx(m, 50 + 70 * i, 76, 1)]], ic('scale', 256, 11, 60), ic('stopwatch', 314, 12, 34)],
    'Identical cups holding 20 g, 60 g and 100 g of ice, with a balance and a stopwatch.'),
  exit={'e1': P(80, [bench(20, 320, 8), ic('icecube', 90, 11, 56), tx('2 kg of ice at 0 °C', 90, 78, 1), ar(136, 36, 206, 36, 2), tx('334 000 J for each kg', 234, 54, 2), box(220, 11, 90, 8, 1), tx('water, 0 °C', 265, 30, 1)], 'Two kilograms of ice at 0 °C melting into water at 0 °C.')})

pic('g9-w27',
  scene=P(90, [gl(0, 340, 14), *[box(6 + 34 * i, 14, 20, 8, 4) for i in range(10)], ln([[0, 30], [160, 30]], 1, 9), ln([[172, 30], [340, 30]], 1, 9), ar(166, 74, 166, 40, 2, 2.5, label='a small gap', at='start')],
    'Two lengths of railway track end to end with a small gap between them.'),
  idea=P(120, [*[dot(30 + 22 * i, 30 + 22 * j, 1, 7) for i in range(5) for j in range(3)], *[dot(200 + 27 * i, 24 + 27 * j, 2, 7) for i in range(5) for j in range(3)], tx('cold: close together', 74, 104, 1), tx('hot: further apart', 254, 104, 2)],
    'Particles in a cold solid close together, and in the same solid when hot, vibrating more and a little further apart.', 'The particles don\'t grow; the spaces between them do.'),
  worked={0: P(80, [ln([[20, 30], [280, 30]], 1, 10), ln([[280, 30], [292, 30]], 2, 10), dim(20, 56, 280, 56, '25 m, warmed by 30 °C', 0, 7), tx('how much longer?', 268, 10, 2)], 'A 25 m steel rail that grows a little when it warms by 30 °C.'),
    2: P(120, [ln([[20, 84], [150, 84]], 2, 8), ln([[20, 76], [150, 76]], 1, 8), tx('brass', 84, 98, 2), tx('steel', 84, 54, 1), tx('cold', 84, 20, 4), ar(164, 80, 196, 80, 4, 2.5), tx('heat', 180, 92, 4), box(210, 40, 114, 60, 4, False), tx('which way', 267, 74, 4), tx('will it bend?', 267, 58, 4)], 'A strip of brass bonded to steel is straight when cold; which way does it bend when heated?')},
  setup=P(170, [gl(), ln([[70, 64], [84, 10], [236, 10], [250, 64]], 4, 3), dict(area=[[74, 50], [84, 12], [236, 12], [246, 50]], c=1), box(136, 16, 48, 72, 2), ln([[160, 88], [160, 160]], 4, 6), ln([[160, 88], [160, 124]], 2, 4), tx('coloured water', 60, 100, 2, None), dim(186, 90, 186, 124, 'height in the straw', 10, -4, 3, 'start'), ic('thermometer', 214, 18, 14), tx('warm water bath', 300, 24, 1)],
    'A small bottle of coloured water with a straw through its cap stands in a bowl of warm water with a thermometer.', W=360),
  exit={'e3': P(80, [box(10, 20, 96, 26, 4), box(116, 20, 96, 26, 4), box(222, 20, 96, 26, 4), gl(0, 330, 16), ar(111, 72, 111, 50, 2, 2.5), ar(217, 72, 217, 50, 2, 2.5), tx('gaps', 164, 66, 2)], 'Concrete paving slabs with a small gap between each one and the next.')})

pic('g9-w28',
  scene=P(110, [gl(), ic('bucket', 60, 9, 60, 2), tx('1 kg, 80 °C', 60, 92, 2), tx('+', 122, 38, 4, None, 22), ic('bucket', 184, 9, 60, 1), tx('1 kg, 20 °C', 184, 92, 1), ar(226, 42, 262, 42, 4, 2.5), tx('? °C', 300, 38, 3, None, 18)],
    'A bucket of 1 kg of water at 80 °C mixed with a bucket of 1 kg of water at 20 °C.'),
  idea=P(130, [box(30, 14, 70, 90, 2), box(240, 14, 70, 90, 1), ar(110, 60, 228, 60, 2, 5), tx('energy flows', 170, 78, 2), tx('hot', 65, 116, 2), tx('cold', 275, 116, 1), tx('until both are at the same temperature', 170, -4, 4)],
    'Energy flows from the hot water to the cold water until both reach the same temperature.', 'Energy lost by the hot = energy gained by the cold.'),
  worked={1: P(130, [bench(20, 320, 8), ic('beaker', 120, 11, 90), box(100, 24, 40, 24, 2), tx('iron 100 °C', 120, 120, 2), tx('0.5 kg', 58, 34, 2, 'end'), tx('water 1.0 kg, 20 °C', 180, 50, 1, 'start')], 'A 0.5 kg iron block at 100 °C dropped into 1.0 kg of water at 20 °C.')},
  setup=P(120, [bench(10, 330, 8), ic('kettle', 50, 11, 66, 2), tx('hot, about 50 °C', 60, 88, 2), ar(94, 44, 126, 44, 2, 2.5), ic('cup', 164, 11, 60), ic('thermometer', 162, 22, 14), tx('200 g cold', 172, 112, 1), ic('scale', 260, 11, 70), tx('weigh the hot water', 268, 54, 3)],
    'Hot water is weighed and poured into an insulated cup holding 200 g of cold water with a thermometer in it.', W=350),
  exit={'e1': P(110, [gl(), ic('bucket', 60, 9, 72, 2), tx('3 kg, 50 °C', 60, 100, 2), tx('+', 126, 38, 4, None, 22), ic('bucket', 184, 9, 46, 1), tx('1 kg, 10 °C', 184, 80, 1), ar(226, 42, 262, 42, 4, 2.5), tx('? °C', 300, 38, 3, None, 18)], 'Three kilograms of water at 50 °C mixed with one kilogram at 10 °C.')})

pic('g9-w29',
  scene=P(130, [bench(60, 280, 8), ic('glasswater', 170, 11, 92), ln([[214, 126], [178, 88]], 2, 6), ln([[172, 86], [150, 24]], 2, 6), tx('a straw in water', 70, 100, 2)],
    'A straw standing in a glass of water looks bent at the surface of the water.'),
  idea=P(150, [ln([[10, 74], [150, 74]], 4, 5), dict(line=[[80, 74], [80, 142]], c=4, w=1.4, dash=True), ar(26, 134, 78, 78, 2, 2.5), ar(82, 78, 134, 134, 2, 2.5), tx('reflection', 80, 52, 2), box(190, 10, 140, 64, 1), dict(line=[[260, 10], [260, 142]], c=4, w=1.4, dash=True), ar(206, 136, 258, 78, 2, 2.5), ar(260, 74, 282, 14, 2, 2.5), tx('refraction', 226, 50, 2), tx('water', 310, 24, 1)],
    'Left: a ray reflects from a mirror at the angle it arrived. Right: a ray bends towards the normal as it enters water.', 'Reflection: equal angles. Refraction: the ray bends where its speed changes.'),
  worked={0: P(120, [ln([[60, 14], [280, 14]], 4, 6), dict(line=[[170, 14], [170, 112]], c=4, w=1.4, dash=True), ar(114, 94, 168, 18, 2, 2.5), dict(arc=[[170, 14], 90, 125, 40], c=1), tx('35°', 152, 72, 1), tx('normal', 200, 104, 4), tx('?', 200, 60, 2, None, 16)], 'A ray meets a mirror at 35° to the normal.'),
    2: P(130, [dict(line=[[10, 60], [330, 60]], c=4, w=1.4), ic('lens', 200, 60, 18, mid=True), ar(50, 60, 50, 96, 2, 3), tx('object', 50, 110, 2), dot(165, 60, 3, 3.5), dot(235, 60, 3, 3.5), tx('F', 165, 44, 3), tx('F', 235, 44, 3), dim(50, 22, 200, 22, '30 cm', 0, -16)], 'An object 30 cm from a converging lens whose focal points F are marked 10 cm each side.')},
  setup=P(110, [bench(10, 330, 8), ic('torch', 50, 36, 64), ln([[86, 30], [86, 72]], 2, 4), ic('lens', 180, 20, 14), ln([[290, 11], [290, 90]], 4, 6), dim(86, 96, 180, 96, 'u', 0, 7), dim(180, 96, 290, 96, 'v', 0, 7, 1), tx('lens', 180, 8 - 14, 1), tx('white card', 290, 8 - 14, 4), tx('cut-out shape', 78, 8 - 14, 2)],
    'A torch behind a cut-out shape, a converging lens at distance u from it, and a white card at distance v beyond the lens.'),
  exit={'e1': P(120, [ln([[60, 14], [280, 14]], 4, 6), dict(line=[[170, 14], [170, 112]], c=4, w=1.4, dash=True), ar(130, 100, 168, 18, 2, 2.5), dict(arc=[[170, 14], 90, 115, 46], c=1), tx('25°', 156, 82, 1), tx('normal', 200, 104, 4), tx('?', 200, 60, 2, None, 16)], 'A ray meets a mirror at an angle of incidence of 25°.')})

pic('g9-w30',
  scene=P(140, [ln([[250, 8], [250, 134]], 4, 7), ic('balloon', 220, 30, 50, 2, mid=False), ic('girl', 110, 9, 54, 1), tx('rubbed on hair', 96, 128, 1), tx('sticks to', 262, 80, 2, 'start'), tx('the wall', 262, 64, 2, 'start')],
    'A balloon that was rubbed on hair sticks to a wall.'),
  idea=P(120, [circ(50, 76, 18, 2, label='+'), circ(110, 76, 18, 2, label='+'), ar(30, 76, 6, 76, 2), ar(130, 76, 154, 76, 2), tx('like charges repel', 80, 36, 2), circ(220, 76, 18, 2, label='+'), circ(300, 76, 18, 1, label='−'), ar(240, 76, 256, 76, 3), ar(280, 76, 264, 76, 3), tx('unlike charges attract', 256, 36, 3)],
    'Two positive charges push each other apart; a positive and a negative charge pull together.'),
  worked={1: P(90, [circ(80, 56, 16, 2, label='2 µC'), circ(260, 56, 16, 2, label='2 µC'), ar(62, 56, 26, 56, 2), ar(278, 56, 314, 56, 2), dim(80, 20, 260, 20, '0.3 m', 0, -16)], 'Two charges of 2 microcoulombs each, 0.3 m apart, pushing each other away.')},
  setup=P(160, [ln([[30, 152], [250, 152]], 4, 5), ln([[110, 152], [84, 88]], 4, 1.6), ic('balloon', 78, 58 - 36, 40, 1), dict(line=[[110, 152], [110, 40]], c=4, w=1.4, dash=True), ic('balloon', 190, 26, 40, 2), ic('ruler', 170, 0, 200), tx('hangs freely', 40, 116, 1), tx('hold it at measured', 270, 100, 2), tx('separations', 270, 84, 2)],
    'A charged balloon hanging from a thread is pushed aside by a second charged balloon held at measured distances above a ruler.'),
  exit={'e1': P(90, [circ(90, 56, 14, 2, label=''), tx('1 µC', 90, 78, 2), circ(250, 56, 18, 2, label=''), tx('4 µC', 250, 82, 2), tx('+', 90, 51, 2, None, 16), tx('+', 250, 51, 2, None, 16), dim(90, 22, 250, 22, '0.2 m', 0, -16)], 'Charges of 1 and 4 microcoulombs, 0.2 m apart.')})

def circuit(x, y, w, h, cx, rx, r='', meter=None):
    """A series circuit in the standard symbols: a cell at cx in the top wire (long plate +, on the right, so the current
    runs clockwise), a resistor at rx in the bottom wire and, if asked, an ammeter at that height in the left one."""
    left = [[cx - 4, y + h], [x, y + h]]
    wires = [ln(left + [[x, meter + 13]], 4, 2), ln([[x, meter - 13], [x, y], [rx - 24, y]], 4, 2), circ(x, meter, 13, 1), tx('A', x, meter - 5, 1)] if meter else [ln(left + [[x, y], [rx - 24, y]], 4, 2)]
    return wires + [ln([[rx + 24, y], [x + w, y], [x + w, y + h], [cx + 4, y + h]], 4, 2), ln([[cx - 4, y + h - 8], [cx - 4, y + h + 8]], 1, 6), ln([[cx + 4, y + h - 15], [cx + 4, y + h + 15]], 1, 2.5),
                    tx('+', cx + 13, y + h + 6, 1), box(rx - 24, y - 9, 48, 18, 2), *([tx(r, rx, y - 28, 2)] if r else [])]
pic('g9-w31',
  scene=P(170, [ic('battery', 60, 108, 60), ln([[92, 120], [281, 120]], 2, 2), ic('bulb', 290, 112, 26), tx('thin wire', 180, 132, 2), ln([[290, 112], [290, 96], [18, 96], [18, 120], [28, 120]], 4, 1.6),
    ic('battery', 60, 26, 60), ln([[92, 38], [281, 38]], 2, 8), ic('bulb', 290, 30, 26), tx('thick wire', 180, 54, 2), ln([[290, 30], [290, 14], [18, 14], [18, 38], [28, 38]], 4, 1.6)],
    'A thin wire and a thick wire of the same metal and length, each joining a battery to a bulb. A second wire completes each circuit.'),
  idea=P(146, [*circuit(60, 30, 220, 80, 170, 170, '', 70), ar(100, 110, 134, 110, 3, 2.5), tx('cell: pushes the charges', 170, 134, 1), tx('resistor: resists the flow', 170, 4, 2), tx('ammeter', 18, 66, 1), tx('current', 118, 92, 3)],
    'A circuit: a cell pushes charge round a loop through a resistor, and an ammeter measures the current.', 'More push, more current; more resistance, less current.', W=330),
  worked={1: P(146, [*circuit(80, 30, 180, 76, 170, 170, '4 Ω'), tx('12 V', 170, 130, 1), ar(104, 106, 138, 106, 3, 2.5), tx('I = ?', 118, 88, 3)], 'A 12 V battery connected to a 4 ohm resistor.')},
  setup=P(150, [ic('battery', 90, 100, 60), ic('battery', 152, 100, 60), tx('1 to 4 cells', 120, 136, 1), ln([[60, 112], [40, 112], [40, 40], [104, 40]], 4, 2), ln([[184, 112], [290, 112], [290, 40], [250, 40]], 4, 2), box(104, 30, 60, 20, 2, label='100 Ω'), ln([[164, 40], [226, 40]], 4, 2), circ(238, 40, 13, 1), tx('A', 238, 35, 1), circ(134, 76, 13, 3), tx('V', 134, 71, 3), ln([[94, 40], [94, 76], [121, 76]], 3, 1.6), ln([[174, 40], [174, 76], [147, 76]], 3, 1.6), tx('current', 238, 8, 1), tx('voltage', 212, 72, 3)],
    'A battery pack joined to a 100 ohm resistor, with one meter in line for the current and another across the resistor for the voltage.'),
  exit={'e1': P(146, [*circuit(80, 30, 180, 76, 170, 170, '6 Ω'), tx('12 V', 170, 130, 1), ar(104, 106, 138, 106, 3, 2.5), tx('I = ?', 118, 88, 3)], 'A 12 V battery connected to a 6 ohm resistor.')})

pic('g9-w32',
  scene=P(110, [gl(), ic('heater', 70, 9, 110, 2), tx('2 kW heater', 70, 98, 2), ic('bulb', 280, 9, 46), tx('10 W LED bulb', 280, 90, 1), ic('clock', 184, 40, 38), tx('1 hour each', 184, 20, 4)],
    'A 2 kW heater and a 10 W LED bulb, each on for one hour.'),
  idea=P(120, [box(70, 70, 230, 26, 2), box(70, 24, 6, 26, 1), tx('heater', 60, 78, 2, 'end'), tx('LED', 60, 32, 1, 'end'), tx('2 kW × 1 h = 2 kWh', 184, 78, 2), tx('0.01 kWh (really thinner than this)', 88, 32, 1, 'start'), tx('energy used in one hour', 180, 108, 4)],
    'Bars for the energy used in one hour: 2 kWh for the heater and only 0.01 kWh for the LED bulb.', 'Energy = power × time.'),
  worked={0: P(100, [bench(20, 320, 8), ic('kettle', 90, 11, 84), tx('230 V, 10 A', 200, 56, 1, 'start'), tx('power = ?', 200, 36, 2, 'start')], 'A kettle that runs on 230 V and draws 10 A.'),
    2: P(110, [gl(), ic('heater', 90, 9, 110, 2), tx('2 kW', 90, 98, 2), ic('clock', 200, 24, 44), tx('3 hours a day, 30 days', 236, 82, 4), tx('₹8 per kWh', 286, 40, 1)], 'A 2 kW heater used for 3 hours a day for 30 days at 8 rupees a unit.')},
  setup=P(130, [bench(10, 330, 8), ic('kettle', 80, 11, 90), box(160, 40, 50, 60, 1), box(168, 74, 34, 16, 4), tx('0.05 kWh', 186, 112, 1), dict(line=[[118, 16], [146, 18], [160, 52]], c=4, w=3, smooth=True), tx('energy meter', 206, 22, 1), ic('beaker', 290, 11, 60), tx('0.5 to 1.5 L', 290, 78, 3)],
    'A kettle plugged into an energy meter, with a jug to measure 0.5 to 1.5 litres of water.', W=350),
  exit={'e3': P(110, [bench(20, 320, 8), ic('microwave', 90, 11, 130), tx('3 kW oven', 90, 98, 2), ic('clock', 200, 14, 44), tx('4 hours', 200, 74, 4), tx('₹7 per kWh', 280, 40, 1)], 'A 3 kW oven that runs for 4 hours at 7 rupees a unit.')})

# ---------- the open weeks: the year so far on one page, to revise from (shown by weekPack.js, kept in g9-order.json) ----------
OPEN = {
 16: P(236, [ic('earth', 52, 184, 72, mid=True), ic('moon', 206, 184, 34, mid=True), ar(92, 184, 128, 184, 3), ar(186, 184, 150, 184, 3), tx('every mass pulls every other', 130, 132, 3), tx('mass: kg', 284, 196, 4), tx('weight = mg: N', 284, 178, 2),
        ic('earth', 52, 66, 44, mid=True), dict(circle=[52, 66, 42], c=4, w=1.4), ic('satellite', 94, 66, 32, mid=True), dict(arc=[[52, 66], 15, 70, 42], c=1, w=3, head=True), tx('orbit: always falling,', 62, 2, 1), tx('always missing', 62, -14, 1),
        ic('skydiver', 236, 62, 74, 2, mid=True), ar(236, 80, 236, 114, 1), ar(236, 44, 236, 10, 2), tx('terminal velocity:', 250, 2 - 8, 4), tx('the two forces are equal', 250, -22, 4)],
      "Gravitation on one page. The Earth and Moon pull on each other. Mass is in kilograms and weight, mg, in newtons. A satellite in orbit is always falling and always missing. A skydiver at terminal velocity has equal forces up and down.",
      "Weeks 14 and 15 on one page. Cover the words and explain each picture yourself."),
 27: P(262, [ln([[10, 206], [150, 206]], 4, 5), ln([[44, 202], [34, 182], [54, 182], [44, 202]], 4, 2.5), ic('crate', 22, 209, 26), ar(144, 248, 144, 210, 2), tx('effort × effort arm', 80, 166, 4), tx('equals load × load arm', 80, 150, 4),
        ln([[206, 250], [258, 250]], 4, 4), ln([[222, 249], [222, 206]], 4, 1.8), ln([[244, 206], [244, 224]], 4, 1.8), wheel(233, 206, 11), ar(244, 220, 244, 246, 2, 2.5), ic('weight', 231, 162, 24), ln([[233, 206], [233, 190]], 4, 2), tx('two strands:', 300, 212, 4), tx('half the effort', 300, 196, 4),
        ln([[10, 72], [140, 110], [140, 72], [10, 72]], 4, 3), ic('barrel', 72, 102, 22, mid=True), tx('longer slope,', 76, 54, 4), tx('smaller effort', 76, 38, 4),
        dict(gear=[200, 92, 16, 10, 0], c=1), dict(gear=[240, 92, 24, 15, 192], c=2), tx('bigger gear:', 314, 96, 4), tx('slower turn', 314, 80, 4),
        ic('spanner', 82, 4, 120, mid=True), circ(38, 4, 6, 4), ar(134, 32, 134, 10, 2), tx('moment = force × distance', 80, -28, 4), tx('No machine gives out', 262, 30, 3), tx('more work than you put in.', 262, 14, 3)],
      "Machines on one page: a lever, where effort times effort arm equals load times load arm; a movable pulley with two strands, which halves the effort; a ramp, where a longer slope needs a smaller effort; two gears, where the bigger one turns more slowly; and a spanner, where the moment is force times distance. No machine gives out more work than is put in.",
      "Weeks 22 to 25 on one page. Cover the words and explain each picture yourself.", W=350),
 32: P(226, [ic('speaker', 20, 160, 30), dict(line=[[44 + 3 * i, 180 + 18 * __import__('math').sin(i * 3 / 60 * 2 * __import__('math').pi)] for i in range(51)], c=1, w=2.5), dim(59, 212, 119, 212, 'λ', 0, 6), tx('v = f λ', 118, 146, 1), ic('girl', 226, 150, 26, 2), box(318, 150, 16, 64, 4), ar(246, 200, 314, 200, 3, 2.5), ar(314, 180, 246, 180, 2, 2.5), tx('echo: there and back', 276, 134, 2),
        ic('sun', 28, 84, 44, mid=True), *[sw(60 + 14 * k, 74, 14, 20, c) for k, c in enumerate(["#e5383b", "#f3722c", "#f9c74f", "#43aa8b", "#3a86ff", "#4f46e5", "#8b2fc9"])], tx('radio ← visible → gamma', 96, 104, 4), tx('all at 3 × 10⁸ m/s', 96, 54, 4),
        ln([[190, 60], [268, 60]], 2, 5), ln([[268, 56], [344, 56]], 1, 5), ar(226, 66, 226, 106, 2, 2.5), ar(312, 72, 246, 72, 1, 2.5), tx('land warms first:', 268, 36, 2), tx('a sea breeze blows in', 268, 20, 1),
        ic('stopwatch', 24, -14, 34), ic('ruler', 98, -8, 84), tx('change one thing, measure one, keep the rest the same', 180, -34, 3)],
      "Weeks 28 to 31 on one page: a sound wave with its wavelength, and speed equals frequency times wavelength; an echo that goes there and back; sunlight's spectrum, from radio through visible to gamma, all at 3 times 10 to the 8 metres per second; a sea breeze blowing in to warm land; and a fair test, which changes one thing, measures one and keeps the rest the same.",
      "Weeks 28 to 31 on one page. Cover the words and explain each picture yourself.", W=350),
 34: P(250, [ar(20, 150, 20, 246, 4, 2), ar(20, 150, 160, 150, 4, 2), dict(area=[[20, 150], [20, 170], [130, 226], [130, 150]], c=3), ln([[20, 170], [130, 226]], 1, 3), tx('v', 8, 236, 4), tx('t', 156, 134, 4), tx('slope = acceleration', 92, 238, 1), tx('area = displacement', 84, 162, 3),
        ar(196, 160, 290, 160, 1), ar(290, 160, 290, 222, 2), ar(196, 160, 290, 222, 3), tx('4', 244, 144, 1), tx('3', 302, 186, 2), tx('5', 234, 200, 3), tx('add vectors tip to tail', 252, 124, 4),
        circ(70, 50, 42, 4, False), ic('ball', 112, 50, 18, 2, mid=True), ar(112, 60, 112, 104, 1), ar(102, 50, 76, 50, 2, 2.5), tx('steady speed,', 70, -10, 4), tx('changing velocity', 70, -26, 4),
        ic('car', 206, 40, 52), ar(236, 54, 316, 54, 1), tx('v = u + at', 258, 84, 1), tx('v² = u² + 2as', 258, 18, 1), tx('s = ut + ½at²', 258, 0, 1)],
      "Motion on one page: a velocity–time graph whose slope is the acceleration and whose area is the displacement; vectors added tip to tail, 4 and 3 at right angles making 5; a ball in a circle, with a steady speed but a changing velocity; and a car with the equations of motion.",
      "Weeks 3 to 8 on one page. Cover the words and explain each picture yourself.", W=340),
 35: P(250, [gl(0, 160, 160), ic('crate', 82, 161, 46), ar(108, 192, 156, 192, 1), ar(56, 168, 28, 168, 2, 2.5), tx('resultant = ma', 84, 224, 4), tx('friction', 34, 180, 2), tx('push', 134, 200, 1),
        ln([[196, 160], [340, 160]], 4, 3), ic('cart', 230, 161, 58), ic('horse', 294, 161, 60), tx('pushes come in pairs', 268, 224, 4), tx('equal, opposite, on two objects', 268, 140, 4),
        dict(line=[[4, 26], [40, 96], [80, 30], [118, 62], [152, 24]], c=4, w=4, smooth=True), ic('coaster', 40, 97, 32), tx('mgh becomes ½mv²', 80, 2, 3), tx('total stays the same', 80, -14, 3),
        stairs(196, 22, 4, 16, 16), ic('runner', 236, 70, 24, 2), tx('power = work ÷ time', 246, 2, 2), ln([[286, 112], [334, 112]], 4, 4), dict(coil=[[310, 112], [310, 58]], n=7, r=7, c=1), ic('weight', 309, 32, 20), tx('F = kx', 300, -14, 1)],
      "Forces and energy on one page: a crate whose resultant force is mass times acceleration; a horse and cart, whose pulls are equal, opposite and on two objects; a roller coaster, where gravitational energy becomes kinetic while the total stays the same; a runner on stairs, where power is work divided by time; and a spring, where force is k times x.",
      "Weeks 9 to 12 and 17 to 21 on one page. Cover the words and explain each picture yourself.", W=346),
 36: P(300, [z for i, (icon, w, a, b) in enumerate((('plant', 34, 'How physics', 'works'), ('cyclist', 50, 'Describing', 'motion'), ('ruler', 74, 'Measuring,', 'vectors, circles'), ('pusher', 40, 'Forces and', 'the three laws'), ('earth', 48, 'Gravitation', ''), ('coaster', 62, 'Work and', 'energy'), ('barrel', 44, 'Machines and', 'turning forces'), ('speaker', 32, "Sound and the", "Sun's energy"), ('stopwatch', 40, 'Investigating', ''))) for z in (
        ic(icon, 60 + 115 * (i % 3), 240 - 108 * (i // 3), w, 1 + i % 3), tx(f'{i + 1}. {a}', 60 + 115 * (i % 3), 222 - 108 * (i // 3), 1 + i % 3), tx(b, 60 + 115 * (i % 3), 206 - 108 * (i // 3), 1 + i % 3) if b else tx('', 60, 0))],
      "The year's nine units, each with a small drawing: how physics works, describing motion, measuring, vectors and circles, forces and the three laws, gravitation, work and energy, machines and turning forces, sound and the Sun's energy, and investigating.",
      "The whole year on one page. For each unit, say the one idea you would teach a friend.", W=350),
}

# ---------- heat (X7 to X12) ----------
def syringe(x, y, L, fill, c=1):
    """A syringe lying down: its closed tip at x, a barrel L long, air in it up to `fill`, then the plunger."""
    return [box(x, y, fill, 34, c), ln([[x + L, y - 2], [x, y - 2], [x, y + 36], [x + L, y + 36]], 4, 3), ln([[x - 14, y + 17], [x, y + 17]], 4, 5), box(x + fill, y, 8, 34, 4), ln([[x + fill + 8, y + 17], [x + L + 34, y + 17]], 4, 4), ln([[x + L + 34, y - 2], [x + L + 34, y + 36]], 4, 5)]

pic('g9-x7',
  scene=P(130, [syringe(70, 72, 150, 104), ic('hand', 34, 66, 44, 2), ar(300, 89, 262, 89, 2, 5), tx('push', 300, 104, 2), tx('air', 122, 84, 1), syringe(70, 10, 150, 42, 2), tx('it springs back', 296, 52, 1), ar(262, 38, 306, 38, 1, 3)],
    'A syringe with a finger over its closed end. First the air fills most of it. Then the plunger is pushed in and the air has much less room; an arrow shows that the plunger springs back.', W=350),
  setup=P(196, [gl(0, 340, 8), ic('scale', 170, 9, 96), box(157, 52, 26, 60, 1), ln([[155, 128], [155, 50], [185, 50], [185, 128]], 4, 3), box(157, 112, 26, 7, 4), ln([[170, 119], [170, 152]], 4, 4), ln([[152, 152], [188, 152]], 4, 5), ar(170, 190, 170, 158, 2, 4), tx('push slowly', 184, 174, 2, 'start'), tx('read the volume', 200, 84, 1, 'start'), ln([[196, 88], [186, 88]], 1, 1.6), tx('read the push, in kg', 226, 26, 4, 'start'), tx('clay', 146, 50, 4, 'end')],
    'A syringe stands upright on a kitchen balance, its tip closed with clay. A hand pushes the plunger down. The volume is read on the syringe and the push on the balance.'),
  exit={'e2': P(120, [ln([[190, 108], [14, 108], [14, 70], [190, 70]], 4, 3), box(16, 72, 90, 34, 1), box(106, 70, 9, 38, 4), ln([[115, 89], [220, 89]], 4, 4), tx('50 cm³ at 120 kPa', 280, 84, 1), ln([[190, 48], [14, 48], [14, 10], [190, 10]], 4, 3), box(16, 12, 135, 34, 2), box(151, 10, 9, 38, 4), ln([[160, 29], [220, 29]], 4, 4), tx('75 cm³ at ?', 280, 24, 2)],
      'A cylinder with 50 cubic centimetres of gas at 120 kilopascals, and below it the same cylinder when the piston has moved and the gas fills 75 cubic centimetres.')},
  puzzle=P(130, [ic('person', 50, 9, 40), ic('girl', 290, 9, 44, 2), dict(line=[[84, 58], [140, 108], [190, 96], [262, 88]], c=1, w=2, dash=True, smooth=True), *[dot(x, y, 1, 3) for x, y in [(100, 76), (124, 96), (150, 114), (178, 100), (208, 92), (238, 92)]], tx('1500 years ago', 4, 107, 4, 'start'), tx('today', 290, 106, 2), tx('the winds mix the air', 170, 40, 1), gl()],
    'A person who lived 1500 years ago breathes out, and the winds carry the molecules around the world until a girl breathes some of them in today.'))

pic('g9-x8',
  scene=P(130, [bench(0, 340, 8), ic('cup', 86, 9, 74), tx('tea, 80 °C', 72, 84, 2), ln([[252, 20], [284, 74]], 4, 3), *[ln([[284 + a * 7, 76 + b * 7], [284 + a * 24, 76 + b * 24]], 2, 2) for a, b in [(1, 0), (0.7, 0.7), (0, 1), (-0.7, 0.7), (-1, 0.1), (0.8, -0.5)]], tx('spark, 1000 °C', 280, 112, 2), tx('Which', 180, 60, 4), tx('burns you?', 180, 42, 4)],
    'A cup of tea at 80 degrees and a sparkler whose sparks are at 1000 degrees.'),
  setup=P(170, [bench(0, 340, 8), ic('kettle', 104, 9, 124), ic('thermometer', 196, 12, 15), tx('stir, then read', 208, 96, 2, 'start'), ic('stopwatch', 290, 12, 44), tx('10 s at a time', 290, 78, 4), tx('1.0 kg of water', 104, 124, 1), tx('switch off at the wall', 104, 152, 2)],
    'An electric kettle with one kilogram of water, a thermometer and a stopwatch. The kettle is switched on for ten seconds at a time.'),
  exit={'e4': P(120, [bench(0, 340, 8), ic('cup', 90, 9, 74), ic('ball', 250, 10, 40, 4), tx('tea, 80 °C', 90, 86, 1), tx('metal, 80 °C', 250, 86, 4), tx('equal masses', 170, 108, 3)],
      'A cup of tea and a metal ball of the same mass, both at 80 degrees.')},
  puzzle=P(170, [ln([[20, 150], [104, 150], [110, 14]], 4, 4), box(112, 12, 200, 12, 1), dict(line=[[60, 154], [100, 154], [116, 140], [124, 30]], c=1, w=8, smooth=True), dim(200, 24, 200, 150, '100 m', 12, -4, 3, 'start'), tx('? °C', 60, 166, 1), tx('? °C warmer', 268, 36, 2)],
    'A waterfall 100 metres high. Is the water at the bottom warmer than at the top?'))

pic('g9-x9',
  scene=P(150, [box(0, 92, 340, 16, 4), box(0, 0, 340, 92, 1), ic('walker', 74, 108, 24), tx('ice', 200, 96, 4), ic('fish', 120, 40, 60, 2), ic('fish', 246, 22, 48, 3, flip=True), tx('How warm is it down here?', 190, 74, 2)],
    'A person walks on the ice of a frozen lake while two fish swim in the water below.'),
  setup=P(150, [bench(0, 340, 8), *[z for i, (h, f) in enumerate([(28, 30), (42, 46), (56, 61)]) for z in (box(36 + 96 * i, 12, 54, h, 1), dict(box=[36 + 96 * i, 12, 54, f], c=2, fill=False, dash=True), ln([[36 + 96 * i, 92], [36 + 96 * i, 12], [90 + 96 * i, 12], [90 + 96 * i, 92]], 4, 2.5))], tx('water', 63, 104, 1), tx('ice next morning', 176, 104, 2), ln([[196, 100], [184, 60]], 2, 1.5), ic('icecube', 300, 104, 30), tx('freezer overnight', 270, 138, 4)],
    'Three straight plastic cups with different amounts of water. Dashed boxes show how far the ice reaches the next morning: a little higher than the water.'),
  exit={'e3': P(140, [box(20, 96, 300, 14, 4), box(20, 12, 300, 84, 1), tx('ice', 170, 98, 4), tx('? °C', 170, 72, 1), tx('? °C', 170, 20, 1), ic('fish', 80, 34, 52, 2), tx('air: −10 °C', 170, 124, 3)],
      'A frozen lake with ice on top. The temperatures just under the ice and at the bottom are asked for.')},
  puzzle=P(140, [dict(line=[[round(92 + 50 * math.cos(math.radians(a)), 1), round(70 + 50 * math.sin(math.radians(a)), 1)] for a in range(28, 333, 8)], c=4, w=12), tx('gap?', 158, 66, 2, 'start'), box(226, 20, 100, 100, 4), circ(276, 70, 22, 1), tx('hole?', 276, 66, 1)],
    'A steel ring with a gap, like the letter C, and a metal plate with a round hole. Both are heated.'))

pic('g9-x10',
  scene=P(140, [box(0, 0, 150, 26, 1), ln([[150, 0], [150, 30], [340, 30]], 4, 4), ic('girl', 206, 31, 46), *[ic('drop', x, y, 8) for x, y in [(186, 60), (226, 74), (190, 96), (228, 44)]], ic('sun', 300, 82, 50), tx('40 °C', 262, 118, 2), ar(60, 92, 160, 92, 1, 3), ar(60, 74, 150, 74, 1, 3), tx('breeze', 84, 104, 1), tx('Brr!', 206, 130, 1)],
    'A wet girl stands beside a swimming pool in the hot sun. A breeze blows and she shivers.'),
  setup=P(170, [gl(0, 340, 8), ln([[20, 150], [320, 150]], 4, 3), box(96, 78, 56, 66, 1), box(236, 78, 56, 66, 1), ln([[96, 148], [152, 148]], 4, 3), ln([[236, 148], [292, 148]], 4, 3), circ(34, 100, 24, 4, False), ln([[34, 76], [34, 10]], 4, 4), ln([[20, 88], [48, 112]], 4, 3), ln([[20, 112], [48, 88]], 4, 3), ar(62, 108, 90, 108, 1, 3), ar(62, 94, 90, 94, 1, 3), ln([[196, 10], [196, 144]], 2, 6), tx('fan', 34, 130, 4), tx('screen', 196, 154, 2), tx('weigh both', 124, 50, 3), tx('every 5 min', 124, 32, 3), tx('no wind', 264, 50, 3)],
    'Two equal wet cloths hang from a line. A fan blows on the first. A screen keeps the wind away from the second.'),
  puzzle=P(130, [box(0, 0, 340, 14, 4), *[ln([[x, 14], [x + 9, 26], [x + 18, 14]], 3, 2) for x in range(40, 300, 16)], ic('dishwater', 110, 26, 84), ic('dishwater', 224, 26, 84), tx('straw', 24, 26, 3), ic('moon', 300, 84, 34), tx('air: 5 °C, dry', 90, 104, 1), tx('ice by morning?', 190, 74, 2)],
    'Two shallow dishes of water stand on straw under a clear night sky. The air is at 5 degrees and dry.'))

pic('g9-x11',
  scene=P(140, [box(30, 8, 90, 122, 2), dot(108, 66, 4, 5), tx('wood', 75, 90, 2), ln([[210, 8], [210, 84], [262, 84], [262, 66]], 4, 9), ln([[222, 96], [240, 96]], 4, 6), ln([[231, 84], [231, 96]], 4, 4), tx('metal', 290, 90, 4), tx('both: 15 °C', 168, 120, 1), ic('hand', 170, 44, 48), tx('Which feels', 290, 44, 2), tx('colder?', 290, 26, 2)],
    'A wooden door and a metal tap in the same cold room, both at 15 degrees, and a hand that touches them.'),
  setup=P(170, [bench(0, 340, 8), *tank(90, 11, 70, 62, 44), ln([[128, 22], [214, 150]], 4, 6), *[dot(128 + 86 * f, 22 + 128 * f + 7, 2, 5) for f in (0.46, 0.57, 0.68, 0.79, 0.9)], tx('butter and a mustard seed', 224, 82, 2, 'start'), tx('hot water', 84, 34, 1, 'end'), tx('6 cm', 196, 146, 2, 'end'), tx('2 cm', 152, 88, 2, 'end'), ic('stopwatch', 306, 12, 40)],
    'A long steel spoon stands in hot water. Small dabs of butter, each with a mustard seed, are stuck along its handle at 2 to 6 centimetres.', W=400),
  exit={'e4': P(120, [bench(0, 340, 8), ic('icecube', 90, 10, 56), box(200, 9, 84, 74, 2), ic('icecube', 242, 16, 56), tx('in the open', 90, 82, 1), tx('in a woollen blanket', 242, 98, 2), ic('sun', 24, 74, 36)],
      'A block of ice in the open and another one wrapped in a woollen blanket on a hot day.')},
  puzzle=P(130, [box(0, 0, 340, 24, 4), dict(box=[30, 24, 120, 12], c=2, fill=True), dict(ellipse=[90, 48, 54, 12], c=1, w=2.5, fill=True), tx('foam under', 90, 68, 2), dict(ellipse=[250, 36, 54, 12], c=1, w=2.5, fill=True), dict(box=[190, 49, 120, 12], c=2, fill=True), tx('foam over', 250, 70, 2), tx('cold ground', 170, 5, 4), tx('Which keeps you warmer?', 170, 104, 1)],
    'A sleeper on a foam mat, and a sleeper on the bare ground with the foam on top.'))

pic('g9-x12',
  scene=P(150, [gl(0, 340, 8), ic('car', 70, 9, 100, 1), ic('car', 250, 9, 100, 2), ic('tree', 296, 9, 96), tx('frost', 70, 58, 1), tx('none', 226, 58, 2), ic('moon', 30, 112, 26), ar(70, 74, 70, 132, 2, 2.5), ar(236, 76, 252, 104, 2, 2.5), ar(266, 100, 252, 72, 2, 2.5), tx('open sky', 116, 128, 4)],
    'Two cars on a clear winter night. The one under the open sky has frost on its roof. The one under a tree has none.', W=350),
  setup=P(150, [gl(0, 340, 8), ic('sun', 40, 92, 52), *[z for i in range(3) for z in (box(110 + 82 * i, 10, 42, 62, 4, False), *([box(110 + 82 * i, 10, 42 * (i * 2) / 4, 62, 2)] if i else []), ln([[106 + 82 * i, 74], [156 + 82 * i, 74]], 4, 4), ic('thermometer', 131 + 82 * i, 66, 9))], tx('0 quarters', 131, 132, 4), tx('2 quarters', 213, 132, 4), tx('all 4', 295, 132, 4), ar(70, 90, 100, 70, 2, 2.5)],
    'Cans covered in foil stand in the sun, each with a thermometer in its lid. None, two quarters or all of the side is covered in dull black paper.'),
  puzzle=P(140, [circ(84, 70, 44, 1), circ(256, 70, 44, 2), circ(256, 70, 56, 2, False, dash=True), tx('no blanket', 84, 66, 1), tx('thick air', 256, 66, 2), ar(136, 96, 168, 112, 3, 2.5), ar(204, 96, 174, 112, 3, 2.5), tx('238 W out', 170, 122, 3), tx('?', 170, 60, 4, s=20)],
    'Two planets that give out the same 238 watts from each square metre. One has no greenhouse gases, the other a thick air.'))

# ---------- energy and waves (X13 to X16) ----------
pic('g9-x13',
  scene=P(150, [box(14, 8, 128, 118, 2), box(198, 8, 128, 118, 1), ic('bulb', 78, 44, 40, 2), ic('bulb', 262, 44, 40, 1), tx('old bulb: 60 W', 78, 20, 2), tx('LED: 8 W', 262, 20, 1), *[ln([[78 + 30 * a, 70 + 30 * b], [78 + 42 * a, 70 + 42 * b]], 2, 2.5) for a, b in ((-1, 0), (1, 0), (-.7, .7), (.7, .7), (0, 1.05))], *[ln([[262 + 30 * a, 70 + 30 * b], [262 + 42 * a, 70 + 42 * b]], 1, 2.5) for a, b in ((-1, 0), (1, 0), (-.7, .7), (.7, .7), (0, 1.05))], tx('equally bright', 170, 134, 3)],
    'Two rooms, equally bright. One is lit by an old 60 watt bulb and the other by an 8 watt LED.'),
  setup=P(186, [gl(0, 340, 8), ln([[64, 8], [64, 168]], 4, 3), *[t for k in range(0, 6) for t in (ln([[64, 10 + 30 * k], [76, 10 + 30 * k]], 4, 2), tx(str(20 * k), 56, (13 if k == 0 else 5) + 30 * k, 4, 'end'))], tx('cm', 64, 176, 4), ic('ball', 104, 160, 14, 2), ln([[108, 158], [132, 10], [148, 90], [156, 118], [164, 118], [172, 90], [188, 10], [200, 64], [208, 84], [216, 64], [228, 10]], 2, 2, dash=True), tx('100', 128, 156, 2), tx('72', 160, 126, 2), tx('52', 208, 94, 2), ic('phone', 300, 70, 30), tx('film it in', 300, 54, 1), tx('slow motion', 300, 38, 1)],
    'A ball dropped beside a scale on the wall. It bounces to 72 and then to 52 centimetres, and a phone films it.'),
  exit={'e2': P(120, [box(10, 20, 90, 75, 1), box(100, 26, 130, 69, 2), box(100, 21.5, 130, 4.5, 3), box(100, 20, 130, 1.5, 4), tx('1500 J', 55, 54, 1), tx('thermal, 1380 J', 165, 56, 2), tx('moving air, 90 J', 236, 26, 3, 'start'), tx('sound, ?', 236, 8, 4, 'start'), ar(231, 60, 246, 60, 2, 4), dim(4, 20, 4, 95, '', 0, 0, 1), tx('75 mm', 10, 104, 1, 'start')],
      'A Sankey diagram of a hair dryer. 1500 joules go in through an arrow 75 millimetres wide. 1380 joules are thermal, 90 are kinetic energy of the air, and the rest is sound.', W=350)},
  puzzle=P(140, [box(10, 8, 320, 124, 4, False), box(60, 10, 70, 104, 1), ln([[60, 114], [28, 100], [28, 10]], 1, 3), tx('cold', 95, 60, 1), ar(24, 60, 56, 60, 1, 3), ar(134, 60, 176, 60, 2, 3), tx('warm air at', 226, 66, 2), tx('the back', 226, 50, 2), ic('sun', 296, 96, 30), tx('Is the kitchen cooler?', 226, 24, 3)],
    'A fridge with its door open in a closed kitchen. Cold air comes out at the front and warm air at the back.'))

pic('g9-x14',
  scene=P(160, [*[z for y, lab, a, c, v in ((112, 'power', 187, 1, '55%'), (52, 'energy', 99, 1, '29%')) for z in (box(70, y, 340 * .75, 34, 2), box(70, y, a * .75, 34, c), tx(lab, 62, y + 11, 4, 'end'), tx(v, 70 + a * .375, y + 11, c))], tx('no fossil fuel', 92, 22, 1, 'start'), tx('coal, oil and gas', 232, 22, 2, 'start'), box(74, 20, 12, 12, 1), box(214, 20, 12, 12, 2)],
    "India's electricity in two bars. By power, 55 percent of the stations use no fossil fuel. By energy, they made only 29 percent."),
  setup=P(170, [box(20, 22, 170, 130, 4, False), box(38, 96, 134, 34, 1), tx('01452.6', 105, 106, 1, s=20), tx('kWh', 105, 76, 4), circ(105, 48, 18, 4, False), ln([[92, 48], [118, 48]], 2, 3), ic('girl', 236, 14, 60), ic('clock', 304, 100, 40), tx('look, never', 304, 60, 2), tx('touch', 304, 44, 2), tx('every 3 h', 304, 146, 3)],
    'An electricity meter that shows 1452.6 kilowatt-hours. A girl reads it every three hours and does not touch it.'),
  exit={'e4': P(130, [gl(0, 340, 8), *[z for x in (50, 120, 190) for z in (ln([[x, 9], [x, 78]], 4, 4), ln([[x, 78], [x, 112]], 1, 4), ln([[x, 78], [x + 28, 60]], 1, 4), ln([[x, 78], [x - 28, 60]], 1, 4))], tx('50 MW', 278, 84, 1), tx('30% on average', 278, 62, 3), tx('24 h', 278, 40, 4)],
      'Three wind turbines. The label says 50 megawatts, and they reach 30 percent of it on average.')},
  puzzle=P(130, [box(6, 44, 86, 46, 2), box(128, 44, 86, 46, 1), box(250, 44, 86, 46, 3), tx('lasers', 49, 70, 2), tx('fuel grain', 171, 70, 1), tx('heat', 293, 70, 3), tx('? MJ', 49, 52, 2), tx('8.6 MJ', 293, 52, 3), ar(92, 67, 126, 67, 1, 4), ar(214, 67, 248, 67, 3, 4), tx('2.08 MJ of light', 110, 104, 1), tx('What went in at the very start?', 171, 16, 4)],
    'Lasers send 2.08 megajoules of light on to a grain of fuel, which gives 8.6 megajoules of heat. What the lasers took from the grid is not shown.'))

pic('g9-x15',
  scene=P(130, [box(0, 6, 340, 40, 1), *[dict(ellipse=[70, 46, 22 * k, 5.5 * k], c=1, w=2.5) for k in (1, 2, 3)], ic('ball', 70, 88, 18, 4), ar(70, 86, 70, 62, 2, 3), tx('splash', 116, 98, 2), dict(ellipse=[284, 48, 14, 5], c=3, fill=True), ar(284, 58, 284, 82, 3, 3), ar(284, 40, 284, 16, 3, 3), tx('leaf', 284, 90, 3), ar(150, 66, 238, 66, 1, 4), tx('What travels?', 194, 78, 1)],
    'A stone falls into a pond. Rings spread out towards a leaf, which bobs up and down.'),
  setup=P(170, [gl(0, 340, 8), dict(area=[[40, 24], [300, 24], [300, 52], [220, 54], [150, 62], [100, 74], [60, 66], [40, 62]], c=1), ln([[40, 92], [40, 24], [300, 24], [300, 92]], 4, 4), ar(104, 88, 172, 88, 2, 4), tx('one wave, to and fro', 176, 100, 2), dim(40, 126, 300, 126, '40 cm', 0, 8), ic('ruler', 320, 60, 70, rot=90, mid=True), tx('depth', 268, 34, 1), ic('stopwatch', 20, 110, 32)],
    'A flat tray with a little water. One wave runs to and fro along its 40 centimetres, and a ruler shows the depth.', W=350),
  exit={'e1': PLOT((0, 20, "distance (cm)", 2), (-4, 4, "height (cm)", 2), [dict(curve="3*sin(360*x/8)", c=1, w=3)], 'A graph of a wave: height against distance. Crests at 2, 10 and 18 centimetres, troughs at 6 and 14 centimetres.'),
        'e4': P(140, [box(0, 0, 340, 140, 1), dict(area=[[150, 0], [340, 0], [340, 140], [230, 140]], c=2), ln([[150, 0], [230, 140]], 4, 3), *[ln([[x, 6], [x, 134]], 1, 2.5) for x in (24, 60, 96, 132)], ar(60, 70, 120, 70, 2, 4), tx('deep', 40, 116, 1), tx('shallow', 290, 116, 2), tx('?', 262, 58, 2, s=20)],
        'Ripples in deep water run to the right towards a slanting border with shallow water.')},
  puzzle=P(130, [*[ic('sitter' if abs(i - 4) > 1 else 'person', 24 + 36 * i, 10, 26 if abs(i - 4) > 1 else 24, 1 + (i % 3)) for i in range(9)], ar(210, 108, 280, 108, 2, 4), tx('once round: 400 m in 40 s', 120, 104, 2)],
    'A row of spectators. Those in the middle stand, the others sit, and the wave runs to the right.'))

pic('g9-x16',
  scene=P(130, [ic('earth', 36, 30, 56), tx('Earth', 36, 12, 1), ic('satellite', 300, 40, 50), tx('Voyager 1', 300, 100, 4), ar(76, 74, 250, 74, 1, 3.5), ar(76, 44, 250, 44, 3, 3.5), tx('radio: 1 day', 160, 82, 1), tx('gamma: ?', 160, 24, 3)],
    'A radio wave and a gamma ray leave the Earth together for the probe Voyager 1. The radio wave needs one day.'),
  setup=P(170, [box(20, 14, 240, 140, 4, False), box(206, 26, 44, 116, 4), dict(ellipse=[112, 30, 84, 8], c=4, fill=True), box(40, 38, 144, 18, 2), *[dot(x, 50, 3, 7) for x in (62, 112, 162)], dim(62, 78, 112, 78, '', 0, 0), dim(112, 78, 162, 78, '6 cm', -26, 8), tx('melted spots', 112, 118, 3), tx('2450', 228, 92, 4), tx('MHz', 228, 76, 4), ic('stopwatch', 300, 100, 34), tx('20 s', 300, 84, 1), tx('no turning', 302, 50, 2), tx('plate', 302, 34, 2)],
    'A bar of chocolate lies still in a microwave oven. After 20 seconds it has melted spots about 6 centimetres apart. The label says 2450 megahertz.', W=350),
  exit={'e4': P(130, [*cap(70, 270, 10, 700, 3), ic('satellite', 170, 92, 40), ic('person', 120, 4, 20), ic('house', 214, 2, 30), ar(126, 34, 158, 88, 2, 3), ar(182, 88, 210, 40, 3, 3), dim(262, 10, 262, 104, '550 km', 36, -6)],
        'A satellite 550 kilometres above the ground. A signal goes up from a person and down to a house.')},
  puzzle=P(140, [box(16, 20, 120, 108, 4, False), *[circ(34 + 14 * i, 36 + 14 * j, 3.4, 4) for i in range(7) for j in range(6)], tx('holes: 1.5 mm', 76, 2, 4), ln([[170 + 1.5 * i, 96 + 20 * math.sin(i / 100 * 6.283)] for i in range(100)], 2, 3, smooth=True), dim(170, 58, 320, 58, 'microwave: 122 mm', 0, -16, 2), ar(170, 14, 320, 14, 3, 3), tx('light: 0.0005 mm', 245, 22, 3)],
    'The metal sheet in the door of a microwave oven has holes 1.5 millimetres wide. A microwave is 122 millimetres long, a wave of light 0.0005 millimetres.', W=350))

# ---------- light (X17, X18) ----------
pic('g9-x17',
  scene=P(130, [gl(0, 340, 8), ic('lorry', 84, 9, 130, 2), box(30, 72, 92, 22, 4, False), tx('ECNALUBMA', 76, 78, 2), ic('car', 260, 9, 90, 1), ar(150, 84, 214, 60, 3, 3), box(206, 92, 116, 26, 1), tx('AMBULANCE', 264, 100, 1), tx('in his mirror', 264, 74, 1)],
    'An ambulance with its name painted back to front drives behind a car. In the car’s mirror the word is the right way round.'),
  setup=P(170, [mir(310, 24, 30, 24), ln([[170, 24], [170, 160]], 4, 2, dash=True), tx('normal', 176, 150, 4, 'start'), *[ln([[170, 24], [170 - 130 * math.sin(math.radians(a)), 24 + 130 * math.cos(math.radians(a))]], 4, 1.2) for a in (20, 30, 40, 50, 60)], ray([[70.4, 142.7], [170, 24], [269.6, 142.7]], 2), ic('torch', 58, 144, 40, rot=-50, mid=True), dot(233, 99, 3, 5), dot(258, 129, 3, 5), tx('two dots', 268, 92, 3, 'start'), tx('mirror', 306, 2, 4)],
    'A narrow beam from a torch follows a line at 40 degrees to the normal and is reflected by a mirror. Two dots mark the reflected beam.'),
  exit={'e3': P(150, [gl(0, 340, 8), ic('girl', 60, 9, 56), mir(200, 134, 200, 74), dim(110, 9, 110, 138, '1.56 m', 30, -4), tx('mirror: ?', 262, 100, 2), tx('2.0 m or 3.0 m away', 262, 24, 1)],
        'A girl 1.56 metres tall in front of a mirror that hangs on a wall.')},
  puzzle=P(150, [mir(60, 40, 170, 140), mir(170, 140, 280, 40), circ(170, 44, 24, 3), dot(161, 48, 4, 3), ln([[174, 48], [184, 48]], 4, 3), circ(170, 118, 13, 2), tx('?', 170, 113, 4), tx('you, winking', 170, 4, 3), tx('90°', 170, 88, 4)],
    'A winking face looks into the corner of two mirrors at right angles.'))

def bowl(x, y, R, a=26, up=True, c=4):
    """A curved mirror seen from the side, lying like a bowl with its lowest (or, upside down, highest) point at (x, y)."""
    return dict(arc=[[x, y + R], 270 - a, 270 + a, R], c=c, w=4) if up else dict(arc=[[x, y - R], 90 - a, 90 + a, R], c=c, w=4)
pic('g9-x18',
  scene=P(150, [dict(ellipse=[70, 78, 40, 54], c=4, w=3, fill=True), ln([[70, 24], [70, 2]], 4, 7), dict(ellipse=[230, 78, 40, 54], c=4, w=3, fill=True), ln([[230, 24], [230, 2]], 4, 7), dict(area=[[62, 98], [62, 72], [70, 62], [78, 72], [78, 98]], c=3), dict(area=[[208, 44], [208, 92], [230, 116], [252, 92], [252, 44]], c=2), tx('far', 120, 78, 3, 'start'), tx('close', 280, 78, 2, 'start')],
    'The hollow side of a spoon, twice. A finger far away shows small and upside down. A finger very close shows large and upright.'),
  setup=P(170, [gl(0, 340, 8), dict(arc=[[180, 84], -30, 30, 130], c=4, w=5), ln([[310, 84], [310, 10]], 4, 3), ic('bulb', 120, 60, 34, 3), ln([[120, 62], [120, 10]], 4, 3), box(36, 40, 8, 90, 1), ray([[132, 84], [305, 116], [46, 74]], 2), ray([[132, 84], [306, 60], [46, 74]], 2), dim(120, 146, 310, 146, 'object: 30 cm', 0, 8, 3), dim(40, 24, 310, 24, 'sharp image: ?', 0, 7, 1), tx('card', 30, 136, 1)],
    'A bright lamp stands in front of a hollow mirror. Farther away a white card catches its sharp image.', W=345),
  exit={'e3': P(140, [dict(area=[[40, 26], [300, 40], [290, 116], [60, 126]], c=1), ln([[40, 26], [300, 40], [290, 116], [60, 126], [40, 26]], 4, 5), ic('car', 176, 60, 50, 2), ln([[60, 40], [150, 84]], 4, 2), ln([[280, 44], [206, 84]], 4, 2), tx('closer than they appear', 172, 6, 2)],
        'A car seen small in a side mirror, with the words: closer than they appear.')},
  puzzle=P(150, [bowl(170, 10, 190, 40), dict(arc=[[170, -76], 50, 82, 190], c=4, w=4), dict(arc=[[170, -76], 98, 130, 190], c=4, w=4), dict(ellipse=[170, 18, 16, 5], c=2, fill=True), dict(ellipse=[170, 120, 16, 5], c=3, dash=True), ray([[164, 22], [112, 100], [112, 22], [166, 116]], 1), tx('coin', 206, 30, 2), tx('floating coin?', 170, 132, 3)],
    'Two hollow mirrors lie on each other like closed bowls, with a coin at the bottom. Above the hole in the upper mirror a coin seems to float.'))

# ---------- electricity and magnetism (X19 to X22) ----------
def sgn(x, y, s, c=None): return tx(s, x, y, c or (2 if s == '+' else 1), s=17)
pic('g9-x19',
  scene=P(150, [box(250, 6, 80, 136, 4), tx('wall', 292, 124, 4), ic('balloon', 214, 30, 62, 1), *[sgn(x, y, '−') for x, y in ((230, 106), (232, 90), (222, 120))], sgn(262, 104, '+'), sgn(262, 82, '+'), sgn(314, 104, '−'), sgn(314, 82, '−'), ic('girl', 70, 6, 50), tx('rubbed on her hair', 104, 128, 3), ar(120, 90, 172, 90, 3, 3)],
    'A girl has rubbed a balloon on her hair. It sticks to a wall that nobody has rubbed. In the wall the positive charges are nearest to the balloon.'),
  setup=P(150, [bench(0, 340, 10), *[box(110 + (i * 29) % 130, 13 + (i % 2) * 2, 8, 3, 2) for i in range(9)], box(96, 84, 150, 16, 1), *[ln([[100 + 9 * i, 84], [100 + 9 * i, 62]], 1, 3) for i in range(17)], *[box(118 + 32 * i, 52, 8, 8, 2) for i in range(4)], dim(270, 18, 270, 62, '1 cm', 28, -5), ic('hand', 60, 70, 50), tx('5 to 25 rubs', 170, 116, 1), tx('bits, 5 mm', 60, 30, 2), ic('stopwatch', 312, 100, 30), tx('3 s', 312, 84, 4)],
    'A comb that has been rubbed is held one centimetre above small bits of paper. Some of them hang on its teeth.'),
  exit={'e2': P(130, [ln([[60, 124], [300, 124]], 4, 4), ln([[200, 124], [236, 58]], 4, 1.5), circ(241, 46, 14, 4), tx('?', 241, 41, 4), box(60, 38, 110, 14, 2), *[sgn(76 + 26 * i, 40, '+') for i in range(4)], ar(186, 46, 214, 46, 3, 3), ln([[200, 124], [200, 70]], 4, 1, dash=True)],
        'A ball on a thread swings away from a positive rod.')},
  puzzle=P(150, [box(120, 120, 60, 14, 4), box(160, 104, 14, 18, 4), ln([[167 + 0.0052 * max(0, 96 - y) ** 2, y] for y in range(104, 4, -6)], 1, 6), box(214, 66, 110, 14, 1), *[sgn(230 + 26 * i, 68, '−') for i in range(4)], tx('comb', 268, 94, 1), tx('water', 136, 40, 1), box(10, 66, 90, 14, 2), *[sgn(24 + 22 * i, 68, '+') for i in range(4)], tx('glass rod', 54, 94, 2), tx('and now?', 54, 44, 2)],
    'A thin stream of water from a tap bends towards a negative comb. On the other side a positive glass rod waits.'))

pic('g9-x20',
  scene=P(150, [ln([[10, 130], [330, 130]], 4, 4), ln([[60, 130], [60, 70]], 4, 2.5), box(44, 40, 32, 34, 4), dot(60, 57, 2, 5), ln([[260, 130], [260, 96]], 4, 2.5), ic('bulb', 260, 52, 32), ln([[60, 122], [260, 122]], 1, 6), *[dot(76 + 20 * i, 122, 3, 4) for i in range(10)], ar(118, 104, 190, 104, 3, 3), tx('switch', 60, 20, 4), tx('lamp', 260, 20, 4), tx('0.07 mm in a second', 156, 84, 3), tx('at once!', 306, 74, 2)],
    'A switch by the door and a lamp on the ceiling, joined by a wire full of electrons, which move 0.07 millimetres in a second.'),
  setup=P(170, [gl(0, 340, 8), *[z for k in range(4) for z in (box(100, 12 + 26 * k, 90, 6, 4), box(104, 18 + 26 * k, 82, 9, 1), box(98, 27 + 26 * k, 94, 9, 2))], tx('coin', 74, 104, 2, 'end'), tx('wet paper', 74, 70, 1, 'end'), tx('foil', 74, 34, 4, 'end'), ln([[146, 116], [146, 134], [262, 134], [262, 112]], 2, 2), ln([[100, 14], [84, 14], [84, 156], [294, 156], [294, 112]], 1, 2), box(244, 44, 70, 68, 4, False), box(252, 80, 54, 24, 1), tx('2.10', 279, 87, 1), tx('V', 279, 56, 4)],
    'A pile of coins, wet paper and foil. A multimeter between the lowest foil and the highest coin shows 2.10 volts.'),
  exit={'e1': P(140, [*loop(40, 24, 310, 110, top=[(0.18, 'lamp', '1'), (0.42, 'lamp', '2'), (0.64, 'open'), (0.86, 'lamp', '3')], bottom=[(0.5, 'battery')])],
        'A battery with three lamps in series. An open switch lies between the second and the third lamp.', W=350)},
  puzzle=P(140, [ln([[0, 96], [340, 96]], 4, 4), ln([[0, 40], [340, 40]], 4, 4), tx('11 000 V', 40, 106, 2), *[z for x in (110,) for z in (dict(ellipse=[x, 114, 18, 9], c=4, fill=True), circ(x + 17, 122, 6, 4), ln([[x - 4, 106], [x - 4, 97]], 4, 2), ln([[x + 5, 106], [x + 5, 97]], 4, 2))], tx('fine', 110, 74, 3), dict(ellipse=[246, 68, 9, 18], c=2, fill=True), dict(area=[[246, 74], [222, 96], [236, 66]], c=2), dict(area=[[246, 62], [272, 40], [256, 70]], c=2), tx('touches both', 300, 64, 2)],
    'A crow sits on one power line. A larger bird touches two lines with its wings.'))

pic('g9-x21',
  scene=P(150, [gl(0, 340, 8), box(170, 10, 130, 84, 4), box(186, 88, 98, 10, 4), *[ln([[188 + 94 * (i % 2 == 0) - 0, 28 + 12 * i], [188 + 94 * (i % 2), 28 + 12 * i]], 2, 4) for i in range(5)], *[ln([[188 + 94 * (i % 2), 28 + 12 * i], [188 + 94 * (i % 2), 40 + 12 * i]], 2, 4) for i in range(4)], ln([[170, 24], [120, 14], [70, 40], [50, 90]], 1, 7), box(30, 90, 40, 34, 4), dot(43, 107, 4, 3), dot(57, 107, 4, 3), tx('glows', 235, 104, 2), tx('stays cool', 116, 44, 1), tx('4 A everywhere', 130, 130, 3)],
    'A toaster whose wire glows. The thick cable from the socket stays cool, although the same 4 amperes run through both.'),
  setup=P(150, [box(10, 14, 230, 118, 4, False), box(36, 66, 180, 8, 4), *[z for i in range(6) for z in (ln([[36 + 30 * i, 58], [36 + 30 * i, 64]], 4, 1.5), tx(str(2 * i), 36 + 30 * i, 42, 4))], tx('cm', 228, 42, 4), tx('pencil line, 2 mm wide', 122, 18, 4), ln([[36, 72], [30, 112], [150, 146], [284, 146], [284, 112]], 1, 2.5), ln([[156, 72], [166, 116], [270, 128], [270, 112]], 2, 2.5), box(252, 40, 74, 72, 4, False), box(260, 80, 58, 24, 1), tx('11.8', 289, 87, 1), tx('kΩ', 289, 56, 4)],
    'A pencil line with marks every 2 centimetres. The probes of a multimeter touch it at 0 and at 8 centimetres, and it shows 11.8 kilohms.'),
  exit={'e3': PLOT((-4, 4, "voltage (V)", 2), (-0.2, 0.4, "current (A)", 0.2), [dict(line=[[-4, 0], [0.7, 0], [3.7, 0.4]], c=1, w=3)], 'A graph of current against voltage. For negative voltages the current is zero. From about 0.7 volts on it rises steeply.')},
  puzzle=P(140, [*wired([40, 104], [300, 104]), ln([[40, 24], [40, 104]], 4, 2.2), ln([[300, 24], [300, 104]], 4, 2.2), ln([[40, 24], [130, 24]], 4, 2.2), ln([[210, 24], [300, 24]], 4, 2.2), tx('230 V', 170, 19, 4), ic('bulb', 110, 84, 32), ic('bulb', 230, 84, 32), tx('60 W', 110, 62, 1), tx('100 W', 230, 62, 2), tx('?', 170, 116, 3, s=20)],
    'A 60 watt bulb and a 100 watt bulb are joined one after the other to 230 volts.', W=345))

pic('g9-x22',
  scene=P(160, [ic('earth', 84, 10, 130), box(76, 44, 16, 32, 2), box(76, 76, 16, 32, 1), tx('?', 60, 86, 1, s=20), tx('?', 60, 54, 2, s=20), circ(250, 78, 46, 4, False), dict(area=[[250, 116], [243, 78], [257, 78]], c=2, solid=True), dict(area=[[250, 40], [243, 78], [257, 78]], c=1, solid=True), tx('N', 270, 100, 2), tx('S', 270, 48, 1), tx('north', 250, 130, 4), tx('a compass', 250, 12, 4)],
    'A compass needle with its north pole pointing north. Beside it is the Earth with a bar magnet inside, whose poles are marked with question marks.'),
  setup=P(170, [box(80, 104, 160, 12, 4), box(74, 98, 8, 24, 4), *[ln([[110 + 11 * i, 98], [116 + 11 * i, 122]], 2, 4) for i in range(10)], ln([[110, 98], [142, 76], [142, 46], [132, 46]], 2, 2.5), ln([[215, 122], [216, 142], [56, 142], [56, 46], [66, 46]], 2, 2.5), box(66, 36, 66, 20, 1), tx('1.5 V', 99, 41, 1), *[z for k in range(4) for z in (dict(ellipse=[238 + (k % 2) * 7, 92 - 17 * k, 4, 9], c=3, w=2.5),)], *[dict(ellipse=[206 + (i * 23) % 100, 14 + (i % 3) * 5, 9, 4], c=3, w=2) for i in range(9)], tx('10 turns, then 20 ...', 290, 126, 2), tx('clips', 290, 60, 3), tx('3 s only', 99, 18, 2)],
    'A nail with a coil of ten turns, joined to a 1.5 volt cell. Paper clips hang from its tip, and more lie below.', W=350),
  exit={'e2': P(130, [*[ln([[10, 65 + 7 * k], [90, 65 + 7 * k], [330, 65 + 22 * k]], 3, 2) for k in (-2, -1, 0, 1, 2)], *[ar(50, 65 + 7 * k, 56, 65 + 7 * k, 3, 2.2) for k in (-2, -1, 0, 1, 2)], *[z for n, x in (('A', 40), ('B', 180), ('C', 310)) for z in (ln([[x, 18], [x, 112]], 2, 1.2, dash=True), tx(n, x, 2, 2))]],
        'Five field lines that are close together at A, farther apart at B and farthest apart at C.')},
  puzzle=P(140, [box(30, 88, 120, 22, 4), box(79, 24, 22, 62, 4), box(200, 88, 120, 22, 4), box(249, 24, 22, 62, 4), tx('in your hand', 90, 6, 3), tx('in your hand', 260, 6, 3), tx('sticks', 90, 118, 1), tx('falls off', 260, 118, 2)],
    'Two bars held like a letter T. On the left the upright bar sticks to the middle of the other. On the right it falls off.', W=350))

# ---------- space (X23, X24) ----------
from g9x23 import moonface
pic('g9-x23',
  scene=P(140, [dict(ellipse=[170, 74, 140, 50], c=4, w=1.5), ic('sun', 182, 54, 40), ic('earth', 44, 64, 20), ic('earth', 296, 64, 20), ln([[66, 74], [160, 74]], 1, 1.5, dash=True), ln([[204, 74], [284, 74]], 2, 1.5, dash=True), tx('July', 100, 56, 1), tx('January', 250, 56, 2), tx('152', 112, 80, 1), tx('147', 246, 80, 2), tx('million km', 170, 32, 4), tx('colder in Delhi?', 270, 8, 2)],
    'The Earth’s path round the Sun. In January it is 147 million kilometres away, in July 152 million.'),
  setup=P(160, [gl(0, 340, 14), dict(area=[[272, 14], [280, 28], [296, 34], [312, 28], [320, 14]], c=2, solid=True), *moonface(72, 128, 13, 0.19), ic('person', 130, 15, 26), ln([[137, 54], [280, 26]], 2, 1.5, dash=True), ln([[124, 66], [81, 118]], 1, 1.5, dash=True), dict(arc=[[132, 60], -13, 126, 34], c=3), tx('count the fists', 200, 112, 3), tx('one fist: 10°', 208, 94, 4), tx('the Sun has set', 270, 44, 2), tx('Moon', 34, 122, 1)],
    'After sunset a person measures the angle between the place where the Sun has set and the Moon, in fists at arm’s length.'),
  exit={'e2': P(110, [*moonface(170, 56, 40, 0.25), tx('tonight', 256, 50, 4)], 'The Moon with its right half lit.')},
  puzzle=P(150, [dict(area=[[0, 0], [0, 34], [60, 44], [170, 48], [280, 44], [340, 34], [340, 0]], c=4), ic('person', 170, 48, 24, 1), dict(area=[[196, 47], [202, 66], [216, 74], [230, 66], [236, 47]], c=1), ic('earth', 170, 116, 30), ln([[170, 102], [170, 86]], 3, 1.5, dash=True), ic('sun', 32, 100, 34), tx('your station', 280, 60, 1), tx('the Earth', 226, 126, 3)],
    'A person stands beside a station on the Moon and looks up at the Earth.'))

pic('g9-x24',
  scene=P(140, [circ(64, 76, 44, 2), *[ar(64 + 50 * math.cos(math.radians(a)), 76 + 50 * math.sin(math.radians(a)), 64 + 62 * math.cos(math.radians(a)), 76 + 62 * math.sin(math.radians(a)), 2, 3) for a in range(0, 360, 45)], tx('a star', 64, 71, 2), ar(140, 76, 236, 76, 3, 4), tx('iron', 188, 88, 3), ic('girl', 276, 14, 48), tx('4 g in you', 276, 128, 3), tx('how did it get here?', 188, 44, 4)],
    'A star that blows up sends out its atoms. An arrow leads to a girl who has four grams of iron in her blood.'),
  setup=P(170, [circ(70, 84, 34, 1), circ(236, 84, 68, 1), *[z for cx, k in ((70, 1), (236, 2)) for z in (dot(cx - 14 * k, 84, 2, 6), *[dot(cx - 14 * k + dx * k, 84 + dy * k, 4, 4) for dx, dy in ((9, 10), (18, -8), (26, 14), (34, -4))])], ar(116, 84, 156, 84, 3, 4), tx('home', 52, 30, 2), ln([[56, 78], [53, 44]], 2, 1.2, dash=True), tx('blow', 136, 96, 3), tx('twice as wide', 236, 158, 1)],
    'A small balloon with a home dot and four other dots. Beside it is the same balloon, twice as wide, with all of the dots farther apart.'),
  exit={'e4': P(110, [*[z for y in (66, 18) for z in [sw(20 + (a - 400) * 0.9, y, (b - a) * 0.9 + 0.6, 24, c) for c, a, b in (('#5b3fa8', 400, 440), ('#3f63c9', 440, 490), ('#3f9e8f', 490, 520), ('#55a84f', 520, 560), ('#d9c93a', 560, 590), ('#e58a2e', 590, 630), ('#cc4438', 630, 700))]], sw(108.5, 66, 3, 24, '#14161f'), sw(122, 18, 3, 24, '#14161f'), tx('500 nm', 110, 96, 4), tx('515 nm', 123, 2, 4), tx('here', 312, 74, 4), tx('galaxy', 318, 26, 4)],
        'Two coloured bands. A dark line at 500 nanometres in the first is at 515 nanometres in the light of the galaxy.', W=350)},
  puzzle=P(140, [dict(area=[[0, 30], [340, 30], [340, 138], [0, 138]], color='#1c2236'), *[sw((37 * i * i + 53 * i) % 330 + 5, 38 + (61 * i + 17 * i * i) % 94, 1.6 + (i % 3) * 0.8, 1.6 + (i % 3) * 0.8, '#f6e7a6') for i in range(46)], ic('person', 60, 4, 22), tx('Why isn’t it bright everywhere?', 210, 10, 2)],
    'A person looks up at a dark sky with some stars.'))
