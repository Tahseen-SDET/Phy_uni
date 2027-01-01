"""Grade 9 Biology, C7 Animal tissues (NCERT Class 9 Ch 3; CBSE experiment 5; ICSE 9 Basic Biology; IGCSE 2.1). Two concepts: tissues that cover,
connect and send messages; the three kinds of muscle.
Facts: about 5 litres of blood, 55 parts in 100 of it plasma; red cells live about 120 days; a third of a heart muscle cell is mitochondria;
72 beats a minute make about 3 thousand million beats in 80 years; messages run through the fastest nerves at about 100 m/s. Written with NCERT's
Chapter 3 (Exploration, 2026-27) at hand."""
from lib import *
from draw import P, ar, box, circ, dim, dot, gl, ic, ln, set_topics, tx
from bio import *
from math import cos, sin, pi

LIQUID = "Blood is a liquid, so it can't be a tissue."
NOREST = "The heart never rests, from birth to death."
WIRE = "Nerves are wires, and electric current from the brain runs through them as in a lamp."
SKN, SKNE, MUS, MUSE, BN, BNE, TEN = '#fbdcc8', '#c9805f', '#e07a70', '#8f2f2b', '#f4ecd2', '#9a8a5c', '#efe3cd'

# ---------- pictures ----------
def covers():
    """Five covering tissues, one beside another, each with its own shape."""
    it = []; X = [16, 112, 208, 304, 400]
    it += [z for i in range(3) for z in (blob([(X[0] + i * 22, 78), (X[0] + 11 + i * 22, 84), (X[0] + 22 + i * 22, 78), (X[0] + 11 + i * 22, 73)], SKN, SKNE, 1.5), blob(oval(X[0] + 11 + i * 22, 78.5, 4.4, 2.6, 0, 7), NUC, NUCE, 1))]
    for r in range(5):
        h = (13, 12, 10, 7, 5)[r]; y0 = 62 + sum((13, 12, 10, 7, 5)[:r]); n = (5, 5, 4, 4, 3)[r]; w = 66 / n
        it += [blob(roundbox(X[1] + i * w + .5, y0, w - 1, h - 1, 2.5), ('#f7c9ae', '#f9d3bc', '#fbdcc8', '#f3dfd0', '#e9dccf')[r], SKNE, 1.2) for i in range(n)] + ([blob(oval(X[1] + (i + .5) * w, y0 + h / 2, 3, 2.6, 0, 6), NUC, NUCE, .8) for i in range(n)] if r < 3 else [])
    it += [z for i in range(5) for z in (blob(roundbox(X[2] + i * 13.2, 64, 12.4, 34, 3), '#fde3d2', SKNE, 1.3), blob(oval(X[2] + 6.2 + i * 13.2, 72, 3.4, 4, 0, 7), NUC, NUCE, .9), blob(oval(X[2] + 4.5 + i * 13.2, 88, 2.2, 2.2, 0, 6), '#f4c542'), blob(oval(X[2] + 8.5 + i * 13.2, 93, 2.2, 2.2, 0, 6), '#f4c542'))] + [blob(oval(X[2] + a, b, 2.6, 2.6, 0, 6), '#f4c542', '#b98b12', .9) for a, b in ((12, 104), (30, 107), (50, 103), (40, 112))]
    it += [z for i in range(5) for z in (blob(roundbox(X[3] + i * 13.2, 64, 12.4, 30, 3), '#fde3d2', SKNE, 1.3), blob(oval(X[3] + 6.2 + i * 13.2, 74, 3.4, 4, 0, 7), NUC, NUCE, .9), *[blob([(X[3] + 2.5 + i * 13.2 + k * 3.6, 94), (X[3] + 3 + i * 13.2 + k * 3.6, 101), (X[3] + 5.5 + i * 13.2 + k * 3.6, 108)], edge=SKNE, w=1.3, open=True) for k in range(3)])]
    it += [z for i in range(5) for z in (blob(roundbox(X[4] + i * 13.2, 64, 12.4, 36, 3), '#fde3d2', SKNE, 1.3), blob(oval(X[4] + 6.2 + i * 13.2, 74, 3.4, 4, 0, 7), NUC, NUCE, .9), *[ln([[X[4] + 2 + i * 13.2 + k * 2.1, 100], [X[4] + 2 + i * 13.2 + k * 2.1, 105]], 2, 1.1) for k in range(5)])]
    for x, a, b, c in zip(X, ('one thin layer', 'many layers', 'glands', 'with hairs', 'with a brush'), ('lets things pass', 'protects', 'make juices', 'sense, or sweep', 'takes up food'), ('in the lungs', 'in the skin', 'in the stomach', 'in the windpipe', 'in the small gut')): it += [tx(a, x + 33, 42), tx(b, x + 33, 26, 1), tx(c, x + 33, 10, 3)]
    return P(126, it, "Five covering tissues. One thin layer of flat cells in the lungs. Many layers in the skin, flatter towards the outside. Tall cells full of yellow drops in glands. Tall cells with fine hairs in the nose and the windpipe. Tall cells with a dense brush in the small intestine.", W=484)
COVERS = covers()
def joins(names=True):
    it = []; X = [50, 146, 242, 338]
    for x, c in zip(X, ('#fbe9b8', '#efe6cf', '#dfeaf3', '#f6eee0')): it.append(blob(roundbox(x - 42, 48, 84, 78, 8), c, '#8d97a8', 1.5))
    it += [blob(oval(50 + a, 87 + b, 9, 7.4, r, 9), '#e06a6a', '#a83238', 1.3) for a, b, r in ((-26, 22, 0), (-8, 24, 20), (12, 26, -10), (-28, 4, 30), (20, 8, 0), (-14, -22, 10), (8, -26, 0), (28, -18, 20), (-32, -18, 0))] + [blob(oval(50 + a, 87 + b, 3.4, 2.6, r, 7), '#f0a5a5') for a, b, r in ((-26, 22, 0), (-8, 24, 20), (12, 26, -10), (-28, 4, 30), (20, 8, 0), (-14, -22, 10), (8, -26, 0), (28, -18, 20), (-32, -18, 0))]
    it += [blob(oval(46, 88, 12, 11.5, 0, 10, .06), '#efe9fb', '#7f6aa8', 1.5), blob(oval(43, 90, 5, 5.5, 20, 7), NUCE), blob(oval(49, 86, 4.4, 5, -20, 7), NUCE), *[blob(oval(50 + a, 87 + b, 2.6, 1.8, r, 6), '#b98bd0', '#6b4a8a', .8) for a, b, r in ((32, 24, 0), (30, -2, 40), (-4, -8, 10), (16, -10, 0))]]
    it += [z for a, b in ((-14, 12), (22, -16)) for z in (*[blob(oval(146 + a, 87 + b, r, r, 0, 12), None, '#b8a878', 1.1) for r in (26, 20, 14, 8)], blob(oval(146 + a, 87 + b, 4, 4, 0, 8), '#e06a6a', '#a83238', 1), *[blob(oval(146 + a + 17 * cos(k), 87 + b + 17 * sin(k), 3, 1.6, k * 57 + 90, 6), '#6b5a34') for k in (.2, 1.3, 2.4, 3.5, 4.6, 5.6)])]
    it = [z for z in it if not (z.get('blob') and any(x < 104 or x > 188 or y < 48 or y > 126 for x, y in z['blob']) and 100 < sum(p[0] for p in z['blob']) / len(z['blob']) < 192 and z.get('edge') == '#b8a878')]
    it += [z for a, b, n in ((-24, 20, 2), (8, 22, 1), (-10, -8, 2), (22, 0, 1), (2, -26, 2), (-28, -24, 1)) for z in (blob(oval(242 + a, 87 + b, 10 if n == 2 else 7, 6.5, 15, 9), '#ffffff', '#6f9fc2', 1.3), *[blob(oval(242 + a + (k * 8 - 4 if n == 2 else 0), 87 + b, 3.2, 3.8, 0, 7), '#8fb0d0', '#3b6a94', 1) for k in range(n)])]
    it += [blob([(298, y), (318, y + 3), (338, y), (358, y - 3), (378, y)], edge='#c9a979', w=3, open=True) for y in range(54, 124, 7)] + [blob(oval(338 + a, b, 6, 1.9, 4, 7), NUCE) for a, b in ((-20, 64), (14, 78), (-8, 92), (22, 106))]
    for x, a, b in zip(X, ('blood', 'bone', 'cartilage', 'tendon'), ('a liquid', 'hard', 'bendy', 'a rope')): it += [tx(a, x, 28), tx(b, x, 11, 1)]
    return P(132, it, "Four connecting tissues. Blood has red cells, a white cell and tiny platelets in yellow liquid. Bone has rings of hard substance round small blood vessels. Cartilage has single cells in a smooth jelly. A tendon is made of many parallel fibres.", W=390)
JOINS = joins()
def bloodview():
    it = [blob(oval(112, 92, 84, 78, 0, 18), '#fdf1cf', '#33415c', 3)]; R = [(-52, 34, 0), (-20, 52, 20), (22, 50, -10), (54, 26, 10), (58, -12, 0), (36, -46, 25), (-4, -58, 0), (-42, -42, 15), (-60, -4, -20), (-26, 16, 5), (26, -14, 0)]
    it += [z for a, b, r in R for z in (blob(oval(112 + a, 92 + b, 14, 12.4, r, 10), '#e06a6a', '#a83238', 1.6), blob(oval(112 + a, 92 + b, 5.6, 4.6, r, 8), '#f0a5a5'))]
    it += [blob(oval(104, 82, 19, 18, 0, 11, .06), '#efe9fb', '#7f6aa8', 2), blob(oval(98, 85, 8, 8.5, 20, 8), NUCE), blob(oval(108, 77, 7, 8, -20, 8), NUCE)] + [blob(oval(112 + a, 92 + b, 4, 2.8, r, 7), '#b98bd0', '#6b4a8a', 1) for a, b, r in ((4, 32, 0), (-36, -20, 30), (20, 20, 0), (10, -36, 40), (40, 6, 0))]
    return it
L_BLOOD = P(184, bloodview(), "Blood under the microscope, with four numbered things.", W=270)
BP = [('red blood cell', (26, 172), (82, 142), 'the many round pale-centred discs', 'They carry oxygen.', ['red cell', 'rbc', 'erythrocyte']), ('white blood cell', (226, 168), (116, 90), 'the large one with a dark nucleus', 'It fights germs.', ['white cell', 'wbc', 'leucocyte']), ('platelet', (240, 96), (153, 98), 'one of the tiny spots', 'They close a cut.', ['platelets', 'thrombocyte']), ('plasma', (224, 22), (154, 62), 'the yellow liquid in which all the others swim', 'It carries food, waste and warmth.', ['blood plasma', 'liquid'])]
def neuron(words=True):
    it = [blob([(64, 130), (76, 112), (100, 108), (112, 92), (100, 76), (76, 72), (62, 54), (54, 74), (34, 78), (30, 96), (40, 112), (52, 114)], '#fbe3a6', '#a9771c', 2.4)]
    for pts in ([(62, 56), (56, 36), (44, 24)], [(57, 38), (66, 26), (68, 14)], [(34, 82), (18, 74), (8, 60)], [(20, 75), (12, 80), (4, 80)], [(64, 128), (58, 148), (44, 160)], [(59, 146), (68, 158), (70, 170)], [(34, 104), (18, 114), (8, 128)]): it.append(blob(pts, edge='#a9771c', w=5, open=True)); it.append(blob(pts, edge='#fbe3a6', w=2.4, open=True))
    it += [blob(oval(68, 93, 15, 14, 0, 11), NUC, NUCE, 2), blob(oval(71, 95, 4.6, 4.6, 0, 7), NUCL), blob([(108, 92), (180, 90), (250, 94), (318, 92)], edge='#a9771c', w=6, open=True), blob([(108, 92), (180, 90), (250, 94), (318, 92)], edge='#fbe3a6', w=3, open=True)]
    it += [blob(oval(136 + i * 40, 91.5 + (1 if i in (2, 3) else 0), 17, 8, 0, 10), '#cfe0f5', '#5b82b8', 1.7) for i in range(5)]
    for dy in (-26, -9, 9, 26): it += [blob([(316, 92), (330, 92 + dy * .5), (346, 92 + dy)], edge='#a9771c', w=3.6, open=True), blob(oval(349, 92 + dy, 4.6, 4.2, 0, 7), '#f4c542', '#a9771c', 1.3)]
    sp = dict(body=(92, 98), nucleus=(66, 90), dendrite=(58, 146), axon=(197, 92), ends=(349, 101))
    if words: it += [*name('dendrites: take messages in', 92, 158, (62, 154), 'start'), *name('cell body, with the nucleus', 124, 128, (92, 102), 'start'), *name('axon: carries them on', 196, 52, (196, 86), 'middle'), *name('ends: pass them on', 322, 40, (347, 64), 'middle'), ar(116, 24, 236, 24, 2, 3), tx('the message runs this way', 176, 8, 2)]
    return it, sp
N_, ns = neuron()
NEURON = P(180, N_, "A nerve cell. On the left is its cell body with the nucleus and short branches, the dendrites, which take messages in. A long fibre, the axon, wrapped in short sleeves, leads to the right. It ends in several small knobs, which pass the message on.", W=390)
NL_, _ = neuron(False)
L_NEURON = P(180, NL_, "A nerve cell with numbered parts.", W=372)
NP_ = [('dendrites', (104, 164), ns['dendrite'], 'the short branches round the thick part', 'They take messages in.', ['dendrite', 'short branches']), ('nucleus', (120, 142), ns['nucleus'], 'the round body in the thick part', 'It steers the cell.', []), ('axon', (196, 48), ns['axon'], 'the long thin fibre in the middle', 'The message runs along it.', ['nerve fibre', 'long fibre']), ('axon terminals', (318, 148), ns['ends'], 'the small knobs at the far end', 'They hand the message to the next cell.', ['ends', 'terminals', 'end knobs', 'axon terminal'])]
def three(words=True):
    it = []
    for i in range(3): it += [blob(roundbox(10, 62 + i * 24, 104, 18, 6), MUS, MUSE, 1.8), *[ln([[16 + k * 8, 63 + i * 24], [16 + k * 8, 79 + i * 24]], 2 if k % 2 else 5, 1) for k in range(12)], *[blob(oval(24 + k * 26, 62 + i * 24 + (3 if k % 2 else 15), 6, 2.4, 0, 7), NUC, NUCE, 1) for k in range(4)]]
    for r in range(3):
        y = 72 + r * 24; x = 138 + (8 if r % 2 else 0)
        it += [blob([(x, y - 7), (x + 30, y - 8), (x + 52, y - 15), (x + 56, y - 8), (x + 40, y), (x + 58, y + 9), (x + 50, y + 13), (x + 28, y + 7), (x, y + 7)], MUS, MUSE, 1.7), blob([(x + 57, y - 9), (x + 74, y - 8), (x + 96, y - 7), (x + 96, y + 6), (x + 72, y + 7), (x + 58, y + 10), (x + 62, y)], '#e88b82', MUSE, 1.7), *[ln([[x + 6 + k * 7, y - 6], [x + 6 + k * 7, y + 6]], 5, .8) for k in range(4)], *[ln([[x + 68 + k * 7, y - 6], [x + 68 + k * 7, y + 5]], 5, .8) for k in range(4)], blob(oval(x + 32, y, 5.5, 4.2, 0, 7), NUC, NUCE, 1), blob(oval(x + 80, y, 5.5, 4.2, 0, 7), NUC, NUCE, 1), ln([[x + 57.5, y - 11], [x + 58.5, y + 11]], 5, 2.4)]
    for r in range(4):
        for k in range(2):
            x, y = 292 + k * 54 + (24 if r % 2 else 0), 66 + r * 17
            if x < 362: it += [blob([(x - 28, y), (x - 12, y + 7), (x, y + 8.5), (x + 12, y + 7), (x + 28, y), (x + 12, y - 7), (x, y - 8.5), (x - 12, y - 7)], '#eda098', MUSE, 1.6), blob(oval(x, y, 6.5, 2.8, 0, 7), NUC, NUCE, 1)]
    return P(144, it + [tx('on bones', 62, 40), tx('many nuclei', 62, 23, 1), tx('at will; it tires', 62, 6, 3), tx('in the heart', 188, 40), tx('branched', 188, 23, 1), tx('by itself; never tires', 188, 6, 3), tx('in gut and vessels', 322, 40), tx('no stripes', 322, 23, 1), tx('by itself; slow', 322, 6, 3)],
             "Three kinds of muscle. On bones: long striped fibres with many nuclei. In the heart: striped cells that branch and hold together, with one nucleus each. In the gut and in blood vessels: pointed cells without stripes, with one nucleus each.", W=392)
THREE3 = three()

C7 = pack2("C7", year="bio-g9", sim="muscles", covers=["bio.animal-tissues", "bio.muscle"], prereq=["bio.cell-types", "bio.organelles"], focus="the four groups of tissue in your body, and three kinds of muscle",
  outcomes=["I can match covering tissues and connecting tissues with their places and jobs.",
            "I can tell the three kinds of muscle apart, by their cells and by their work.",
            "I can describe a nerve cell, and work out how fast a message travels.",
            "I can work with measurements of blood, heart and muscle."],
  hook="Open and close your fist as fast and as hard as you can, for one minute. Your hand burns, and soon it hardly obeys. Now put a finger on your neck and feel your pulse. Your heart has clenched itself like a fist about 72 times in the same minute. It did so yesterday, all night long, and it will go on for eighty years: three thousand million times. Why does your hand tire so soon, and your heart never?",
  reveal="It isn't made of the same muscle. Muscle on bones is built for strong, fast work at your command. It uses up its energy faster than the blood can bring more, and then it has to stop. Heart muscle is built for work without end. A third of each of its cells is filled with mitochondria, and blood vessels run past every single cell. And it has a trick: after every beat it rests for a moment longer than it pulled. In a whole day it rests for about sixteen hours, in tiny pieces. There is a third kind of muscle, too, in your gut. This week you meet the tissues that you are built of.",
  core="Your body is built of four groups of tissue. **Covering** tissue (epithelium) lines every surface, inside and outside. **Connecting** tissue holds, carries and supports: blood, bone, cartilage, tendons. **Muscle** tissue moves: striped and at will on the bones, striped and by itself in the heart, smooth and slow in the gut. **Nervous** tissue sends messages through long thin cells. In each of them the shape of the cells fits their work.",
  chapter=[
    SEC("Covering: epithelium",
        "**Epithelium** covers the body and lines everything that is hollow in it. Its cells lie close together, so that germs can't slip in and water can't get out. Where gases have to pass, as in the lungs, it is a single layer of cells as thin as foil. Where it is rubbed, as in the skin and the mouth, it has many layers, and the outer ones wear off. Tall cells in **glands** make juices such as saliva, sweat and mucus. In the small intestine they carry a dense brush and take up food. In the nose, on the tongue and in the ear some carry fine hairs and notice smells, tastes and sounds.",
        figure=COVERS),
    SEC("Connecting: from blood to bone",
        "In **connective tissue** the cells lie apart, and something fills the space between them: the **matrix**. In **blood** it is a liquid, the **plasma**. In it swim **red cells**. They are red with haemoglobin, a substance with iron that takes up oxygen, and they are replaced after about four months. **White cells** fight germs, and **platelets** close a cut. In **bone** the matrix is hard with calcium and phosphorus. In **cartilage** it is a firm jelly: it keeps your ears and nose in shape and cushions the ends of your bones. **Tendons** are ropes that tie muscle to bone, and **ligaments** tie bone to bone.",
        figure=JOINS),
    SEC("Moving: three kinds of muscle",
        "**Skeletal muscle** sits on the bones. Its fibres are long, striped and have many nuclei. It works **at will**: it is **voluntary**. It is strong and fast, and it tires. **Cardiac muscle** is found only in the heart. It is striped and branched, beats by itself and never tires. **Smooth muscle** has pointed cells without stripes. In the gut it pushes the food on, slowly and by itself. In the walls of blood vessels it makes them narrow or wide, so that more blood flows where it is needed. The last two are **involuntary**: you can't command them.",
        figure=THREE3),
    SEC("Sending messages: nervous tissue",
        "A **neuron**, or nerve cell, has a **cell body** with a nucleus. Short branches, the **dendrites**, take messages in. One long fibre, the **axon**, carries them on to its **terminals**, where the next cell takes over. The longest axons reach from your back to your toes. The fastest carry a message at about 100 m/s. So brain and muscle can work together. When you run, your brain tells the legs to pull, and it also makes the heart beat faster, without asking you.",
        figure=NEURON)],
  points=["Epithelium covers and lines. Thin where things pass, many layers where it is rubbed.",
          "Connective tissue has cells in a matrix: liquid in blood, hard in bone, firm jelly in cartilage.",
          "Skeletal muscle: striped, at will, tires. Cardiac: striped, branched, never tires. Smooth: no stripes, slow.",
          "Neuron: dendrites take in, the axon carries on, the terminals pass on.",
          "Tendons tie muscle to bone; ligaments tie bone to bone."],
  eqs=[("\\text{time of a message} = \\frac{\\text{length of the nerve}}{\\text{speed}}", "In the fastest nerves about 100 m/s."),
       ("\\text{beats in a day} = \\text{beats in a minute} \\times 60 \\times 24", "")],
  mis=[(LIQUID, "A tissue is a group of cells that work together, and blood is full of them: about five million red cells in one cubic millimetre. Its liquid is the matrix, like the hard substance in bone."),
       (NOREST, "It rests after every beat, for longer than the beat itself. Added up that makes about sixteen hours a day. That is one reason why it never tires."),
       (WIRE, "A message in a nerve is a wave of tiny changes along the membrane, which the cell makes itself. It runs at 100 m/s at best. The signal in a wire is more than a million times faster.")],
  worked=[
    WX("From toe to brain", "You step on a thorn. The message runs 1.6 m from your foot to your brain, at 20 m/s. How long does it take? The command to pull the foot back runs the same way at 80 m/s. How long does that take?",
       [STEP("plan", "Time = distance ÷ speed, once for each way."),
        STEP("solve", "Up: $1.6 \\div 20 = 0.08$ s."),
        STEP("solve", "Down: $1.6 \\div 80 = 0.02$ s."),
        STEP("check", "Together 0.1 s, and the brain needs some time of its own. In truth the foot moves even sooner: a short cut through the spinal cord gives the command before the brain knows.")],
       "0.08 s up and 0.02 s down", slip="Multiplying distance and speed. Metres times metres per second is no time.",
       figure=P(162, [gl(0, 300, 12, 5), ic('person', 70, 12, 60), blob([(71, 138), (71, 84), (74, 44), (76, 16)], edge='#d9a514', w=3.4, open=True), dot(76, 15, 2, 4), dot(71, 138, 1, 4), dim(112, 14, 112, 142, '', 0, 0), tx('1.6 m', 119, 56, 3, 'start'), tx('thorn', 20, 20, 2), ln([[36, 24], [66, 18]], 2, 1.4), tx('up: 20 m/s', 180, 76, None, 'start'), tx('down: 80 m/s', 180, 50, None, 'start')], "A person has stepped on a thorn. A yellow line shows the nerve from the foot to the brain, 1.6 metres long. Messages go up at 20 metres a second and come down at 80.", W=300)),
    WX("How much of it is red?", "A grown person has 5.0 litres of blood. 45 parts in 100 are cells, and the rest is plasma. How much plasma is that? One cubic millimetre of blood has 5 million red cells. How many red cells are there in all?",
       [STEP("plan", "Plasma: 55% of the volume. Cells: number in 1 mm³ × number of cubic millimetres."),
        STEP("solve", "$5.0 \\times 0.55 = 2.75$ litres of plasma."),
        STEP("solve", "$5.0$ litres are 5,000,000 mm³. $5\\,000\\,000 \\times 5\\,000\\,000 = 2.5 \\times 10^{13}$."),
        STEP("check", "25 million million: most of the 30 million million cells of the body are red blood cells.")],
       "2.75 litres of plasma; $2.5 \\times 10^{13}$ red cells"),
    WX("Which tissue is it?", "Somebody describes four tissues from the body. A: cells in a firm jelly, in the tip of the nose. B: pointed cells without stripes, in the wall of a blood vessel. C: a single layer of cells as thin as foil, in the lungs. D: long striped fibres with many nuclei. Name them.",
       [STEP("plan", "Ask which group it belongs to: covering, connecting, muscle or nerve. Then look at the details."),
        STEP("solve", "A: cells apart, with a matrix: connective tissue. Firm jelly: cartilage."),
        STEP("solve", "B: no stripes, pointed: smooth muscle. It makes the vessel narrower or wider."),
        STEP("solve", "C: one thin layer: covering tissue for exchange."),
        STEP("solve", "D: striped, many nuclei: skeletal muscle."),
        STEP("check", "The place fits each time. That is a good test.")],
       "Cartilage, smooth muscle, thin epithelium, skeletal muscle"),
    WX("How long does a heart rest?", "A heart beats 75 times a minute. In each beat its large chambers pull for 0.3 s. How long does one beat last in all? How many hours a day do the chambers rest?",
       [STEP("plan", "Time for one beat = 60 s ÷ number of beats. Rest = this time minus the pull."),
        STEP("solve", "$60 \\div 75 = 0.8$ s for one beat, so the rest is $0.8 - 0.3 = 0.5$ s."),
        STEP("solve", "Share of rest: $0.5 \\div 0.8 = 0.625$. In a day: $0.625 \\times 24 = 15$ hours."),
        STEP("check", "So it works for 9 hours and rests for 15, like somebody with a good job. Only its breaks are half a second long.")],
       "0.8 s; about 15 hours of rest a day",
       your_turn=(1, N(1, "o4", "A heart beats 75 times a minute. How long does one beat last, in seconds?", 0.8, "s", "60/75",
           ["A minute has 60 seconds.", "They are shared by 75 beats.", "$60 \\div 75$.", "0.8 s."], "$60 \\div 75 = 0.8$ s.")))],
  problems=[
    # ---- Day 1: covering and connecting ----
    D(1, C(1, "o1", "Why is the covering tissue in the lungs only one thin layer?", [("There is no room for more in the chest", "The lungs fill a large part of it."), ("Nothing ever rubs against it", "True, but that isn't the reason why it has to be thin."), ("*So that oxygen can pass through it quickly", "Yes: the shorter the way, the faster the diffusion."), ("Thick layers would be too heavy", "Their mass would hardly matter.")],
      ["What has to get from the air into the blood?", "Oxygen.", "How does it get there?", "By diffusion, and that is fast only over very short distances."], "Oxygen passes by diffusion, so the way must be as short as possible.")),
    D(1, LABEL(1, "o1", "Blood under the microscope. Name the four numbered things.", L_BLOOD, BP,
      ["Which ones are the most?", "Only one of them has a nucleus.", "The tiny spots close a wound.", "1 red blood cell, 2 white blood cell, 3 platelet, 4 plasma."], "1 red blood cell, 2 white blood cell, 3 platelet, 4 plasma.", extra=["neuron"])),
    D(1, S(2, "o1", "Rehan compares four connecting tissues. Which line is wrong?", ["In blood the matrix is a liquid.", "In bone it is hard with minerals.", "A tendon ties a bone to a bone.", "Cartilage keeps your ear in shape."], 2, "A tendon ties a muscle to a bone. Ligaments tie bone to bone.",
      ["Two kinds of rope: one for muscles, one for bones only.", "Feel the back of your heel: what does this rope tie together?", "The calf muscle and the heel bone.", "So line 3 is wrong."], "Line 3: that is a ligament. A tendon ties muscle to bone.")),
    D(1, N(1, "o4", "A child has 3.2 litres of blood. 55% of it is plasma. How many litres of plasma is that?", 1.76, "L", "3.2*0.55",
      ["55% means 55 out of 100.", "$3.2 \\times 0.55$.", "A little more than half.", "1.76 litres."], "$3.2 \\times 0.55 = 1.76$ L.")),
    D(1, C(2, "o1", "You bend your ear, and it springs back. A broken leg needs six weeks to heal. What makes the difference between these two tissues?", [("An ear has no cells in it at all", "Both have living cells."), ("*The matrix: firm jelly or hard minerals", "Yes: cartilage bends, bone doesn't."), ("Bone is a muscle, and an ear is skin", "Both belong to the connecting tissues."), ("An ear is smaller, so it can't break", "A small bone in your ear or finger can break, too.")],
      ["To which group do bone and cartilage belong?", "Both are connective tissue: cells in a matrix.", "What is the matrix in each of them like?", "A firm jelly, or hard with calcium."], "Cartilage has a firm, bendy matrix, and bone a hard one with minerals.")),
    D(1, X(3, "o1", "The skin on the soles of your feet is rubbed all day long. The lining of your small intestine has to take up food. Describe how the covering tissue of each place should be built, and why one of them couldn't do the job of the other.",
      "The sole needs many layers of cells. The outer ones are flat, dead and tough, and wear off without harm, while new ones grow from below. The lining of the small intestine should be one single layer, because food has to pass through it into the blood. Its cells are tall and carry a brush of tiny folds, which makes their surface much larger. If the gut had the thick layers of the sole, hardly any food would get through. If the sole had the single layer of the gut, it would be rubbed through after a few steps.",
      ["Sole: many layers, and the outer ones wear off and are replaced.", "Gut: a single layer, so that food can pass.", "Gut: a brush or folds make the surface larger.", "Says why they can't be exchanged."],
      ["What must the sole stand, and what must the gut let through?", "Rubbing, and food.", "How many layers fit each of these?", "Many, and one. And what makes a surface larger?"],
      "Sole: many layers that wear off. Gut: one layer with a brush. Exchanged, one would be rubbed through and the other let nothing pass.")),
    D(1, N(3, "o4", "A red blood cell lives about 120 days. A person has $2.5 \\times 10^{13}$ of them. How many millions of new red cells have to be made every second?", 2.41, "", "2.5e13/(120*24*3600)/1e6",
      ["In 120 days all of them are replaced once.", "How many seconds are 120 days? $120 \\times 86\\,400 = 10.4$ million.", "$2.5 \\times 10^{13} \\div 1.04 \\times 10^7$.", "2.4 million in every second."], "$2.5 \\times 10^{13} \\div (120 \\times 86\\,400) = 2.4 \\times 10^6$: more than two million a second, in the marrow of your bones.", tol=0.04), ch=True),
    # ---- Day 2: muscle and nerve ----
    D(2, LABEL(2, "o3", "A nerve cell. Give each numbered part its name.", L_NEURON, NP_,
      ["On which side does the message come in?", "On the side with the short branches.", "Which part is the longest?", "1 dendrites, 2 nucleus, 3 axon, 4 axon terminals."], "1 dendrites, 2 nucleus, 3 axon, 4 axon terminals.", extra=["platelet"])),
    D(2, C(1, "o2", "Which of these is moved by smooth muscle?", [("Your fingers when you write", "Skeletal muscle, at will."), ("Your eyelid when you wink", "Skeletal muscle, too."), ("The blood when it leaves the heart", "Cardiac muscle does that."), ("*The food in your gut after lunch", "Yes: slowly, and without your command.")],
      ["Which of the four can you neither start nor stop?", "The heart and the gut.", "And the heart has a muscle of its own.", "So it is the gut."], "Smooth muscle in the wall of the gut pushes the food on.")),
    D(2, O(2, "o3", "You see a ball and catch it. Put the steps in order.", ["Light reaches the eye", "Nerve cells carry the message to the brain", "The brain decides", "Nerve cells carry a command to the arm", "Muscles in the arm pull"],
      ["Which step comes before the brain can know anything?", "The eye, and then a nerve.", "What follows the decision?", "A command, and then the muscle pulls."], "Eye, nerve, brain, nerve, muscle.")),
    D(2, N(1, "o3", "A message runs from the brain to the hand, 0.9 m, at 60 m/s. How many milliseconds does it take?", 15, "ms", "0.9/60*1000",
      ["Time = distance ÷ speed.", "$0.9 \\div 60 = 0.015$ s.", "1 s has 1000 ms.", "15 ms."], "$0.9 \\div 60 = 0.015$ s = 15 ms.")),
    D(2, C(2, "o2", "A cell from a muscle is striped and branched, and has one nucleus. Where does it come from, and can its owner command it?", [("From the arm, and it works at will", "Arm muscle has long fibres with many nuclei."), ("*From the heart, and it works by itself", "Yes: striped and branched is found only there."), ("From the stomach, and it works by itself", "Smooth muscle has no stripes."), ("From the tongue, and it works at will", "The tongue is skeletal muscle.")],
      ["Which kinds of muscle are striped?", "Those on bones and the one in the heart.", "Which of them is branched, with one nucleus?", "Heart muscle. Can you stop your heart at will?"], "Cardiac muscle: only in the heart, and involuntary.")),
    ADV(2, X(3, "o2", "Chicken has white meat on its breast and dark meat on its legs. Chickens walk and stand all day, but fly only for a few seconds when they are frightened. Pigeons fly for hours, and their breast is dark. Dark meat has much more blood and many more mitochondria. Explain the pattern.",
      "Muscle that has to work for a long time needs a steady flow of oxygen, and mitochondria that use it to free energy. Both make the meat dark. A chicken's legs work all day, so they are dark. Its breast moves the wings, and that only for a few seconds. For such a short burst a muscle can live on the energy it has stored, so it can do with little blood. It is white and tires quickly. A pigeon flies for hours with the same muscle, so there it must be dark. What decides isn't the kind of bird or the place on the body, but how long the muscle works.",
      ["Says that long work needs much oxygen, blood and mitochondria.", "Chicken's legs work all day, so they are dark.", "Chicken's breast works only in short bursts, so it is white and tires.", "Pigeon's breast works for hours, so it is dark."],
      ["Which muscles of a chicken work all day?", "Its legs.", "What does a muscle need if it works for hours?", "Oxygen all the time, and mitochondria. That makes it dark."],
      "Muscles that work for long are full of blood and mitochondria, and dark. Those for short bursts are white.")),
    D(2, X(3, "o3", "There is an illness in which the sleeves round the axons are destroyed bit by bit. The axons themselves are still there at first. Patients have trouble with walking and seeing. What could the sleeves be good for? Use the comparison with a bare wire and a covered one, and say where it fits and where it doesn't.",
      "The sleeves seem to be needed for a fast and safe message, because without them the message arrives late, weak or not at all. Then the muscles get their commands at the wrong time, and walking becomes difficult. This fits the comparison: a covered wire loses no current to the side. But a nerve isn't a wire. The message is not a current from a battery but a wave that the membrane makes itself. With sleeves it can jump from gap to gap, and this makes it up to a hundred times faster. Without them it has to creep along every bit of the axon.",
      ["Says that the sleeves make the message faster or safer.", "Links the trouble with walking or seeing to late or lost messages.", "Comparison fits: the cover stops losses to the side.", "Comparison doesn't fit: the cell makes the wave itself, or it is far slower than in a wire."],
      ["What still works: the axon or the message?", "The axon is there, but the message is late or lost.", "So what do the sleeves do for the message?", "They keep it together and make it fast. What is different from a wire?"],
      "The sleeves make the message fast and safe. As with a covered wire nothing is lost to the side, but the wave is made by the cell itself."), ch=True),
    # ---- Day 3: the model ----
    MODEL(N(1, "o4", "In the model choose the muscle on a bone, and an effort of 100%. What percentage of its strength is left after 60 seconds?", 47, "%", "25+75*0.2946",
      ["Set the muscle, the effort and the time.", "Read the green box at the top.", "“After 60 s: …% of its strength.”", "47%."], "About 47% is left: less than half.", tol=0.03)),
    MODEL(C(2, "o2", "Now choose the muscle **in the heart**, and look at the graph. What is the heart doing for most of the time?", [("It pulls with full strength", "The curve reaches 60% and only for a short time."), ("*It rests: the curve lies on zero", "Yes: about two thirds of the time."), ("It pulls a little all the time", "Look between the peaks."), ("It gets weaker from beat to beat", "All peaks are equally high.")],
      ["Look at the time between two peaks.", "How high is the curve there?", "Zero: no pull.", "Compare the width of a peak with the gap beside it."], "A third of the time it pulls, and two thirds it rests.")),
    D(3, N(2, "o4", "Go back to the muscle on a bone. Set the time to 60 s and compare an effort of 100% with one of 40%. By how many percentage points more strength is left with the gentle pull?", 40, "", "87-47",
      ["With 100% effort: 47% is left.", "Now set 40%, and read again.", "About 87%.", "$87 - 47 = 40$."], "$87 - 47 = 40$ percentage points: a gentle pull hardly tires a muscle.", tol=0.08), usesModel=True),
    D(3, C(2, "o4", "The graph shows the pulse of a runner before, during and after a run. What can you read from it?", [("The heart stops for a moment after the run", "The curve never comes near zero."), ("The pulse is highest at the very start", "It climbs during the first minutes."), ("*It takes about 6 minutes after the run to come down", "Yes: from minute 12 to about minute 18."), ("The pulse during the run is 75 a minute", "That is the pulse at rest.")],
      ["When does the run begin and end?", "The curve rises from minute 2 and falls from minute 12.", "When does it reach the old value again?", "At about minute 18."], "The pulse falls from 160 back to 75 between minutes 12 and 18.", ), figure=PLOT((0, 20, "time (min)", 4), (0, 200, "pulse (beats a minute)", 50), [dict(line=[[0, 75], [2, 75], [3, 115], [4.5, 145], [7, 158], [12, 162], [13, 130], [14.5, 102], [16, 86], [18, 76], [20, 75]], c=2, w=2.5, smooth=True), dict(text="run", at=[7, 178], c=5)], "The pulse of a runner against time. It is 75 beats a minute at rest, rises to 160 during a run from minute 2 to minute 12, and is back at 75 at about minute 18.", w=350, h=230)),
    D(3, K(2, "o4", "You squeeze a ball as hard as you can, again and again, for two minutes. Which graph shows the **strength of your grip**?", "strength of the grip (up) against time (across)", ["falling-curve", "flat", "rising-line", "falling-line"], "falling-curve",
      "Yes: it falls fast at first, and then more slowly.", {"flat": "That would be the heart.", "rising-line": "Training helps over weeks, and not within two minutes.", "falling-line": "Then your grip would be zero after a while. But a little always remains."},
      ["Look at the red curve in the model at 100% effort.", "Does it fall?", "Yes, and it gets flatter.", "It levels off above zero."], "It falls fast at first and then levels off.")),
    ADV(3, N(3, "o4", "Smooth muscle in the small intestine pushes the food on by 2 cm a minute. The small intestine is 6 m long. How many hours does the food need?", 5, "h", "600/2/60",
      ["Change 6 m to centimetres.", "600 cm.", "$600 \\div 2 = 300$ minutes.", "$300 \\div 60 = 5$ hours."], "$600 \\div 2 = 300$ min = 5 h. Slow work, but steady.")),
    D(3, X(3, "o2", "Imagine that your heart were made of the muscle that sits on your bones, and your arms were made of smooth muscle. Use the three graphs of the model to describe your day.",
      "My heart would get tired. At full effort less than half of its strength would be left after one minute, so the blood would flow more and more weakly, and I would faint. It would also wait for my command, so I would have to think of every beat and could never sleep. My arms would be weak and slow. Smooth muscle pulls with about a quarter of the strength and needs several seconds for one pull. And it doesn't obey, so my arms would rise and sink in slow waves whether I wanted it or not. I couldn't write or catch a ball. Each kind of muscle is good only for its own work.",
      ["Heart: it would tire within minutes.", "Heart: it would need a command for each beat.", "Arms: weak and slow.", "Arms: they wouldn't obey my will."],
      ["What does the graph of the muscle on a bone do after a minute?", "It has fallen below half.", "What does a voluntary muscle wait for?", "A command. And how fast and strong is smooth muscle?"],
      "The heart would tire and wait for commands. The arms would be weak and slow, and wouldn't obey."), ch=True, usesModel=True),
    # ---- Day 4: the investigation ----
    D(4, DATA(2, "o4", "Use your own table. Plot the squeezes in 20 seconds against the number of the round, and draw the best straight line. What is its gradient, in squeezes for each round? (The line falls, so the gradient is negative.)", "slope", 0, 1, -3.4, "",
      ["Rounds go across, squeezes go up.", "Take two points on the line, far from each other.", "Rise ÷ run. The rise is a fall, so put a minus in front.", "The gradient is {value}: so many fewer in each round."], "The gradient is {value}: in each round you manage that many fewer squeezes.", tol=0.1)),
    D(4, C(2, "o2", "After the last round you rest for two minutes and try again. You manage nearly as many squeezes as in the first round. What has happened in the two minutes?", [("New and stronger muscle cells have grown in your hand", "That takes days."), ("*The blood has brought new oxygen and sugar", "Yes: the muscle has filled its stores again."), ("The muscle has become smooth muscle", "One kind never turns into another."), ("The heart has lent its strength to the hand", "It only pumps the blood.")],
      ["What does a tired muscle lack?", "Energy, and oxygen to free it.", "Who brings them?", "The blood."], "The blood brings new oxygen and sugar, and takes away what has piled up.")),
    TOOL(C(2, "o4", "Your friend does the test right after you and gets fewer squeezes. She says: “So your hand is stronger than mine.” What would make the comparison fair?", [("She should try harder the next time", "That can't be measured."), ("You should both use your left hands only", "Good to fix, but it isn't enough by itself."), ("*Same ball, same hand, and each of you on three days", "Yes: then one bad day doesn't decide."), ("She should get ten squeezes as a present", "Then the numbers mean nothing.")],
      ["What could differ between the two tests, besides your strength?", "The ball, the hand, the counting, and how rested each of you was.", "How do you make them equal?", "Fix them, and repeat on several days."], "Keep everything else equal, and repeat, so that one bad day doesn't decide.")),
    D(4, X(2, "o1", "A cut on your finger bleeds, then a crust forms, and the skin round it turns red and warm. Explain what three parts of the blood are doing there.",
      "The red cells flow out at first, and that is why blood is red. The platelets stick to the edges of the cut and to each other, and together with substances from the plasma they make a net of threads. Red cells are caught in it, and it dries to a crust: the cut is closed. Then more blood flows to the place, so it becomes red and warm. With it come white cells. They leave the vessels and eat the germs that got in through the cut.",
      ["Platelets close the cut, or make the blood clot.", "Red cells give the colour, or are caught in the clot.", "White cells fight the germs.", "Redness and warmth come from more blood flowing there."],
      ["Who closes the hole?", "The platelets.", "Why does the place turn red and warm?", "More blood flows there. Who comes with it, to fight the germs?"],
      "Platelets close the cut, red cells are caught in the crust, and white cells come with the extra blood and fight germs.")),
    ADV(4, M("The same person lies, walks and runs. Look at how the blood is shared out.",
      [N(2, "o4", "How many times as much blood flows through the muscles in running as in lying?", 10, "", "12.5/1.25",
         ["Read the row “muscles”.", "1.25 and 12.5 litres a minute.", "$12.5 \\div 1.25$.", "10 times."], "$12.5 \\div 1.25 = 10$ times."),
       C(3, "o2", "Which muscle changes the width of the vessels, so that the blood goes where it is needed?", [("Skeletal muscle, at the command of the will", "Have you ever ordered a vessel to open?"), ("*Smooth muscle in the walls of the vessels", "Yes: it works by itself."), ("Cardiac muscle that sits in each vessel", "It is found only in the heart.")],
         ["Where is smooth muscle found?", "In the walls of hollow things: gut, bladder, vessels.", "Do you notice how your vessels change?", "No: it is involuntary."], "Smooth muscle makes the vessels of the gut narrow and those of the muscles wide.")],
      table=TABLE(["Blood in litres a minute", "Lying", "Walking", "Running"], [["Muscles", "1.25", "4.5", "12.5"], ["Gut and kidneys", "2.5", "2.0", "1.0"], ["Brain", "0.75", "0.75", "0.75"], ["Everything else", "0.5", "0.75", "0.75"]]))),
    D(4, E(1, "o4", "A heart beats about 70 times a minute. Estimate how many times it beats in a year, in millions.", 36.8, "", 1.4, ["70 × 60 is about 4000 in an hour.", "× 24 is about 100,000 in a day.", "× 365: about 36 million.", "So about 37 million."], "$70 \\times 60 \\times 24 \\times 365 = 36.8$ million.")),
    D(4, X(3, "o1", "Blood and bone look as different as water and stone. Yet they belong to one group of tissues. Explain what they have in common, and how this one plan can give such different things. Use cartilage as a third example.",
      "In all three the cells don't touch each other. They are scattered in a substance that lies between them, the matrix, and they connect or support other parts of the body. Only the matrix differs. In blood it is a liquid, so the cells can be carried to every place. In bone it is filled with calcium and phosphorus, so it is hard and can bear weight. In cartilage it is a firm jelly, so it bends and springs back. So it isn't the cells that decide whether a connecting tissue flows, bends or stands firm, but what lies between them. In bone and cartilage the cells make this matrix themselves.",
      ["Common: cells lie apart in a matrix.", "Common: they connect, support or carry.", "The matrix is liquid in blood and hard in bone.", "The matrix is a firm jelly in cartilage, so it bends."],
      ["Do the cells in these tissues touch each other?", "No. What lies between them?", "The matrix. Is it the same in all three?", "Liquid, hard, firm jelly."],
      "All have cells scattered in a matrix. It is liquid in blood, hard in bone, a firm jelly in cartilage."), ch=True)],
  exit=[
    C(1, "o1", "Which tissue ties a muscle to a bone?", [("A ligament", "It ties bone to bone."), ("Cartilage", "It cushions and keeps a shape."), ("*A tendon", "Yes."), ("Epithelium", "It covers.")],
      ["Feel the back of your heel.", "This rope ties the calf muscle to the heel.", "Is it a ligament or a tendon?", "A tendon."], "Tendon: muscle to bone. Ligament: bone to bone."),
    LABEL(2, "o3", "Somebody has labelled this nerve cell. Two of the names have been mixed up. Which two?", L_NEURON, NP_,
      ["Start where the message comes in.", "The short branches are the dendrites.", "So what stands at number 1, and what should be at the far end?", "1 and 4 have been mixed up."], "1 are the dendrites and 4 the axon terminals: these two were mixed up.", ask="wrong", given=["axon terminals", "nucleus", "axon", "dendrites"]),
    C(2, "o2", "Which row describes the muscle in the wall of the stomach?", [("Striped, many nuclei, at will", "That is muscle on bones."), ("Striped, branched, by itself", "That is heart muscle."), ("*No stripes, pointed cells, by itself", "Yes: smooth muscle."), ("No stripes, many nuclei, at will", "There is no such muscle.")],
      ["Can you command your stomach?", "No: so it is involuntary.", "Is it the heart?", "No. So it is smooth muscle, without stripes."], "Smooth muscle: pointed cells, no stripes, involuntary."),
    N(2, "o3", "A message runs 1.2 m through a nerve in 0.03 s. How fast is it, in metres a second?", 40, "m/s", "1.2/0.03",
      ["Speed = distance ÷ time.", "$1.2 \\div 0.03$.", "That is the same as $120 \\div 3$.", "40 m/s."], "$1.2 \\div 0.03 = 40$ m/s."),
    X(2, "o4", "Your hand tires within a minute of hard squeezing, and your heart beats all your life. Give two reasons for the difference.",
      "First, the heart rests after every beat for longer than it pulls, so its cells can get ready again. When I squeeze hard all the time, the hand has no such break. Second, heart muscle is built for lasting work. About a third of its cells is mitochondria, and it has very many blood vessels, so it gets oxygen all the time. The muscles of the hand use up their energy faster than the blood can bring more.",
      ["The heart rests between its beats.", "Heart muscle has very many mitochondria.", "Heart muscle has a rich supply of blood or oxygen.", "The hand uses energy faster than the blood can bring it."],
      ["What does the heart do between two beats?", "It rests.", "What does a cell need for work without end?", "Energy all the time: mitochondria and oxygen."],
      "The heart rests between beats, and its cells have far more mitochondria and blood.")],
  prediction=PRED("t", "A muscle on a bone begins to pull as hard as it can: **100%** of its strength.",
      "Less than half is left: about 47%. A muscle that pulls with full force uses up its stores within seconds. Then it lives on what the blood brings, and that is not enough for a full pull. With a gentle pull of 40% it would still have most of its strength. And the heart? Choose it, and look: after a minute it is as strong as at the start.",
      "On the left you see the cells of the muscle under a microscope, while they pull and let go. On the right is the strength of the pull against time. The red dot shows the time that you have chosen.",
      frm=0, to=60, set={"kind": 0, "effort": 100}, question="It goes on pulling for **60 seconds**. What happens to its strength?", caption="After a minute of pulling as hard as it can: how much is left?"),
  inv=INV("How fast does your hand tire?",
      "Number of the round: six rounds of 20 seconds, without a break", "Squeezes that you manage in each round",
      ["The same soft ball or folded cloth", "The same hand, held at the same height", "Each squeeze as full as the first one"],
      ["Sit down, and lay your arm on a table with the palm up. Take a soft ball, a rolled-up sock or a clothes peg into your hand.", "A helper has a clock with seconds, paper and pencil.", "Squeeze and let go as fast and as fully as you can. Your helper counts, and writes down the number every 20 seconds, for six rounds without a break.", "Rest for two minutes. Do one more round, and write this number down separately.", "Shake out your hand. If you like, do it all again with the other hand.", "Plot the squeezes against the number of the round."],
      "Stop as soon as it hurts. Don't do this if your hand or arm is injured.",
      [("Round", ""), ("Squeezes in 20 s", "")],
      "How steep is the line? By how many squeezes did you fall from the first round to the last? How many came back after the rest? What would the same graph look like for your heart?"),
  sample=[[1, 42], [2, 38], [3, 35], [4, 31], [5, 28], [6, 25]],
  vocab=[("Epithelium", "Tissue that covers the body and lines its hollow parts."), ("Connective tissue", "Cells in a matrix that connect, carry or support."), ("Matrix", "What lies between the cells of a connective tissue."), ("Tendon", "A rope that ties muscle to bone. A ligament ties bone to bone."),
         ("Voluntary", "At will. Involuntary: by itself."), ("Cardiac muscle", "The muscle of the heart. It never tires."), ("Smooth muscle", "Muscle without stripes, in the gut and in vessels."), ("Neuron", "A nerve cell, with dendrites and one long axon.")],
  judge=J("A footballer has torn a ligament in his knee. The doctor says that this takes months to heal, longer than a broken bone.",
      "Aman: “That makes sense. Bone has many blood vessels, and a ligament has very few. Healing needs food and oxygen from the blood.”",
      "Zoya: “That can't be right. Bone is hard, and a ligament is soft. Soft things heal faster, as skin does.”",
      "a", "Aman is right. What decides isn't how hard a tissue is, but how well the blood supplies it. Skin and bone have many vessels. Ligaments, tendons and cartilage have hardly any, so new building material arrives slowly."),
  puzzle=("Put your hand into ice-cold water, and you notice it at once. Keep it there for a while, and your fingers become clumsy: you can hardly close a button. The muscles that move your fingers are mostly not in the hand at all but in your forearm, which stayed dry and warm. So what has become slow?",
      "Several things, and not the muscle. First, the message. A nerve makes its wave by moving tiny particles through its membrane, and in the cold all such movements are slower. A nerve that carries a message at 50 m/s at body temperature may reach only 15 m/s at 10 °C. Second, the feeling in the fingertips fades, so your brain doesn't learn how firmly you hold the button. Third, the long tendons slide from the forearm to the fingers in sheaths with a slippery liquid, and this liquid becomes thick in the cold, like honey. So you have a strong, warm motor, but slow messages, hardly any feeling, and stiff ropes. That is why people who work in the cold wear gloves even if their hands don't freeze. And it shows how many tissues take part in closing one button."),
  additional=None,
  toolkit=("Errors and uncertainty", "When you test **yourself**, you are the instrument, and you aren't always the same. You may be tired, or you want to win, or you know what should come out. Three things help. **Fix the rules before you begin**: what counts as a full squeeze? **Let somebody else count.** And **repeat on another day**. Then say how far your values lie apart. “About 40, between 36 and 43” is more honest than “40”, and it is worth more."))

set_topics(C7, {"o1": "bio.animal-tissues", "o2": "bio.muscle", "o3": "bio.animal-tissues", "o4": "bio.muscle"})
