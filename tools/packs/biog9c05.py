"""Grade 9 Biology, C5 How plants grow (NCERT Class 9 Ch 3; ICSE 9 Basic Biology). Two concepts: where plants grow (meristems at the tips,
at the sides and at the joints); new plants from a few cells (differentiation, tissue culture, totipotency).
Facts: a young bean or maize root grows about 10 to 20 mm a day, all of it in the last few millimetres; one ring of wood a year where there
are seasons; F. C. Steward raised carrots from single cells in 1958; Sipra Guha Mukherjee and S. C. Maheshwari raised plants from the anthers of
Datura in Delhi in 1964. Written with NCERT's Chapter 3 (Exploration, 2026-27) at hand."""
from lib import *
from draw import P, ar, box, circ, dim, dot, gl, ic, ln, set_topics, tx
from bio import *

EVERY = "A plant grows everywhere at once, like a balloon that is blown up."
NAIL = "A nail in a tree trunk gets higher as the tree grows."
LOST = "A cell that has become wood or leaf has lost the rest of its plan."
ROOTC, ROOTE, DIVC, LEAF, LEAFE, STEMC, STEME, WOODC, WOODE, BARKC = '#f4e6c6', '#a58a4f', '#d9487d', '#9fd17f', '#3f7f32', '#b9dc94', '#4f8f3a', '#e0c08c', '#a9814a', '#8a5a34'

# ---------- pictures ----------
def zones(words=True):
    """The end of a root, much enlarged, with its three zones, lying on its side: tip at the right."""
    it = [blob([(14, 62), (150, 60), (280, 62), (330, 72), (352, 94), (330, 116), (280, 126), (150, 128), (14, 126)], ROOTC, ROOTE, 2.4), blob([(326, 70), (352, 74), (366, 94), (352, 114), (326, 118), (344, 94)], '#d8c08a', ROOTE, 1.8)]
    for r in range(4):                                                                  # rows of cells: long, middling, small
        y = 68 + r * 14.5
        it += [blob(roundbox(18 + i * 40, y, 38, 12.5, 3), '#eaf4ff', '#7fa6cc', 1.3) for i in range(3)] + [blob(oval(24 + i * 40, y + 6, 3, 3, 0, 6), NUCE) for i in range(3)]
        it += [blob(roundbox(142 + sum((28, 24, 20, 16)[:i]), y, (26, 22, 18, 14)[i], 12.5, 3), '#fdeec9', '#c79a3a', 1.3) for i in range(4)] + [blob(oval(142 + sum((28, 24, 20, 16)[:i]) + (26, 22, 18, 14)[i] / 2, y + 6, 3, 3, 0, 6), NUCE) for i in range(4)]
        n = 6 if r in (1, 2) else 5; it += [z for i in range(n) for z in (blob(roundbox(233 + i * 14.5, y, 13, 12.5, 2.5), '#f6c4d6', '#a02555', 1.3), blob(oval(239.5 + i * 14.5, y + 6, 4, 4, 0, 7), '#8e2a5c'))]
    for x in (26, 50, 76, 100, 122): it += [blob([(x, 61), (x - 3, 46), (x - 8, 34)], edge='#c9b27c', w=2, open=True), blob([(x, 127), (x - 3, 142), (x - 8, 154)], edge='#c9b27c', w=2, open=True)]
    if words: it += [tx('full-grown,', 74, 184), tx('with root hairs', 74, 168), tx('cells stretch', 184, 168), tx('cells divide', 278, 168, 2), tx('cap', 356, 130), ln([[138, 52], [138, 138]], 5, 1.4, dash=True), ln([[230, 52], [230, 138]], 5, 1.4, dash=True), ar(300, 36, 352, 36, 3, 2.6), tx('the tip moves on', 290, 31, 3, 'end')]
    return it
ZONES = P(200, zones(), "The end of a root, much enlarged and lying on its side. Just behind the cap at the tip are small cells with large nuclei, which divide. Behind them cells stretch. Farther back they are long and full-grown, and the root has hairs.", W=380)
def plant(x=0, pins=False):
    """A young plant with its growing places. Returns items and spots."""
    X = 150 + x; gy = 74; it = [gl(20 + x, 290 + x, gy, 5), blob([(X - 3, gy), (X - 5, 120), (X - 3, 170), (X - 2, 214), (X + 2, 214), (X + 3, 170), (X + 5, 120), (X + 3, gy)], STEMC, STEME, 2)]
    for y, s, l in ((120, -1, 1), (152, 1, .92), (182, -1, .78)):
        it += [blob([(X + s * 3, y), (X + s * 18 * l, y + 8), (X + s * 24 * l, y + 10)], edge=STEME, w=3, open=True), blob([(X + s * 22 * l, y + 9), (X + s * 44 * l, y + 26 * l), (X + s * 74 * l, y + 16), (X + s * 50 * l, y + 2)], LEAF, LEAFE, 2), blob(oval(X + s * 5.5, y + 8, 3.4, 5, s * -20, 8), '#d9487d', '#a02555', 1.2), blob(oval(X, y, 7.5, 3.2, 0, 8), STEMC, STEME, 1.6)]
    it += [blob([(X - 6, 210), (X - 12, 224), (X - 3, 226), (X, 236), (X + 3, 226), (X + 12, 224), (X + 6, 210)], LEAF, LEAFE, 1.8), blob(oval(X, 216, 3.8, 4.6, 0, 8), '#d9487d', '#a02555', 1.2)]
    for pts in ([(X, gy), (X - 2, 48), (X + 2, 24), (X, 6)], [(X - 1, 60), (X - 22, 48), (X - 40, 30)], [(X + 1, 52), (X + 24, 40), (X + 46, 24)]): it += [blob(pts, edge=ROOTE, w=6, open=True), blob(pts, edge=ROOTC, w=3, open=True), blob(oval(pts[-1][0], pts[-1][1], 3.6, 3.6, 0, 7), '#d9487d', '#a02555', 1.2)]
    return it, {'shoot tip': (X, 216), 'side bud': (X + 5.5, 160), 'joint': (X - 6, 120), 'between': (X + 3, 136), 'root tip': (X, 8), 'side root': (X + 46, 24)}
P_, ps = plant()
PLACES = P(244, P_ + [z for t, y, k, a in (('tip of the shoot', 220, 'shoot tip', 's'), ('side bud', 172, 'side bud', 's'), ('stem between two joints', 136, 'between', 's'), ('joint', 108, 'joint', 'e'), ('tip of the root', 12, 'root tip', 'e'), ('tip of a side root', 34, 'side root', 's')) for z in name(t, 232 if a == 's' else 78, y, ps[k], 'start' if a == 's' else 'end')] + [tx('pink: here cells divide', 20, 236, 2, 'start')],
           "A young plant with its growing places marked in pink: the tip of the shoot, the side buds at the joints, and the tips of the root and of its side roots. Between two joints the stem has no pink spot.", W=390)
L_PLANT = P(244, P_, "A young plant with numbered parts.", W=330)
PP = [('shoot tip', (226, 222), ps['shoot tip'], 'the pink spot at the very top', 'Here the plant gets taller.', ['tip of the shoot', 'top bud', 'apical meristem']), ('side bud', (250, 176), ps['side bud'], 'a pink spot where a leaf meets the stem', 'A branch can grow from it.', ['lateral bud', 'bud', 'axillary bud']), ('node', (56, 104), ps['joint'], 'the thickened ring on the stem', 'Leaves and branches sit here.', ['joint']),
      ('internode', (250, 126), ps['between'], 'the smooth piece of stem between two rings', 'It has no buds of its own.', ['between two nodes', 'stem between two joints']), ('root tip', (70, 20), ps['root tip'], 'the pink spot at the very bottom', 'Here the plant gets deeper.', ['tip of the root', 'apical meristem of the root'])]
def trunk(x, y, k=1.0):
    R = [(76, BARKC), (67, '#e7a84d'), (57, '#d9487d')]; it = [blob(oval(x, y, r * k, r * k, 0, 18, .012, 3), c, '#5c3a1e' if r == 76 else None, 2) for r, c in R]
    rr, w = 54.0, []; 
    for i, d in enumerate((7, 9, 4, 8, 10, 8)): it.append(blob(oval(x, y, rr * k, rr * k, 0, 18, .012, 3), ('#e9cfa0', '#dcb987')[i % 2], WOODE, 1.5)); w.append(rr); rr -= d
    return it + [blob(oval(x, y, 2.6, 2.6, 0, 7), WOODE)], dict(bark=(x - 72 * k, y + 4), ring=(x + 40 * k, y + 40 * k), new=(x + 50 * k, y), old=(x - 2, y - 4), narrow=(x - 24 * k, y + 27 * k))
T_, ts = trunk(110, 96)
RINGS = P(190, T_ + [z for t, yy, k in (('bark', 168, 'bk'), ('growing ring', 138, 'ring'), ('newest wood', 96, 'new'), ('a dry year: narrow', 58, 'nr'), ('oldest wood', 26, 'old')) for z in name(t, 214, yy, dict(bk=(158, 152), ring=ts['ring'], new=ts['new'], nr=(139, 72), old=(110, 94))[k], 'start')],
          "A slice through a tree trunk. Outside is the bark. Inside it a thin pink ring of cells that divide. Then come six rings of wood, one for each year, the newest outside and the oldest in the middle. One of them is narrow.", W=350)
L_TRUNK = P(190, T_, "A slice through a tree trunk with four numbered places.", W=260)
TP = [('bark', (30, 172), (54, 142), 'the dark layer on the outside', 'It protects the tree.', []), ('growing ring', (222, 158), ts['ring'], 'the thin pink ring under the outer layers', 'Its cells divide, to the inside and to the outside.', ['lateral meristem', 'cambium', 'ring of dividing cells']), ('newest wood', (232, 96), ts['new'], 'the outermost ring of the pale part', 'It was made this year.', ['youngest wood', 'youngest ring', 'newest ring']), ('oldest wood', (216, 30), (111, 95), 'the very middle', 'It was made when the tree was as thin as a pencil.', ['oldest ring', 'first ring', 'centre'])]
def twocells():
    it = [blob(roundbox(40, 62, 62, 62, 8), '#fbdbe7', '#a02555', 2), blob(oval(71, 93, 21, 21, 0, 12), NUC, NUCE, 2.4), blob(oval(76, 97, 6, 6, 0, 8), NUCL), *[mito(a, b, r, .42)[0] for a, b, r in ((51, 72, 20), (91, 74, -30), (52, 113, 40), (92, 113, 10))], ar(122, 93, 158, 93, 5, 2.6)]
    its, _ = plant_cell(180, 44, 128, 96); return P(168, it + its + [tx('cell that divides', 71, 32), tx('small, full, large nucleus', 71, 14, 1), tx('full-grown leaf cell', 244, 24), tx('one job, no more dividing', 244, 6, 1), tx('takes on', 140, 120, 3), tx('a job', 140, 104, 3)],
             "On the left a small square cell with a thin wall, filled with jelly and a very large nucleus. An arrow leads to the right, to a large leaf cell with a thick wall, green chloroplasts and a big vacuole.", W=340)
CELLS2 = twocells()
def culture():
    X = [44, 134, 224, 318]; it = [blob([(30, 132), (58, 132), (54, 92), (44, 62), (34, 92)], '#f0913f', '#b55d16', 2), blob([(38, 132), (34, 148)], edge=LEAFE, w=3, open=True), blob([(50, 132), (55, 148)], edge=LEAFE, w=3, open=True), blob(oval(44, 104, 4, 4, 0, 8), '#ffffff', '#33415c', 1.6)]
    for x in X[1:3]: it += [blob(roundbox(x - 34, 72, 68, 26, 6), '#dff1fb', GLASSE, 2), blob(roundbox(x - 31, 74, 62, 8, 3), '#f2e2b8')]
    it += [blob(oval(134, 90, 15, 9, 0, 11, .14, 2), '#f6d9a0', '#b98b12', 1.8), blob(oval(224, 88, 12, 7, 0, 10, .14, 2), '#f6d9a0', '#b98b12', 1.6), *[blob([(224 + a, 92), (224 + a * 1.6, 112), (224 + a * 2.2, 122)], edge=LEAFE, w=3, open=True) for a in (-6, 0, 6)], *[blob(oval(224 + a * 2.2, 124, 6, 3.6, a * 6, 8), LEAF, LEAFE, 1.4) for a in (-6, 0, 6)]]
    it += [blob([(300, 62), (336, 62), (331, 88), (305, 88)], '#c9713f', '#7a3d17', 2), blob([(318, 88), (318, 112), (318, 130)], edge=LEAFE, w=3.4, open=True), *[blob(oval(318 + a, b, 11, 5, r, 9), LEAF, LEAFE, 1.6) for a, b, r in ((-12, 104, -25), (12, 112, 25), (-10, 124, -30), (9, 132, 35))]]
    it += [ar(66, 98, 92, 98, 5, 2.2), ar(174, 98, 184, 98, 5, 2.2), ar(264, 98, 290, 98, 5, 2.2)]
    return P(160, it + [z for x, a, b in zip(X, ('a few cells', 'a lump', 'shoots', 'a whole plant'), ('from a carrot', 'on sterile food', 'after weeks', 'in soil')) for z in (tx(a, x, 36), tx(b, x, 18, 1))], "Four steps. A few cells are taken from a carrot. On sterile food they divide into a lump without form. After weeks shoots grow from the lump. In soil it becomes a whole plant.", W=364)
CULT = culture()

C5 = pack2("C5", year="bio-g9", sim="roottip", covers=["bio.meristems", "bio.new-plants"], prereq=["bio.mitosis", "bio.cell-types"], focus="the few places where a plant grows, and whole plants from a few cells",
  outcomes=["I can show where a plant grows in length and in thickness, and name the three kinds of growing tissue.",
            "I can describe a cell that divides, and how it takes on a shape and a job.",
            "I can work with measurements of growing plants: speeds, rings and graphs.",
            "I can explain how a whole plant can grow from a piece or from a few cells, and how people use this."],
  hook="Somebody carves a heart into the bark of a young mango tree, 1.5 m above the ground. At that time the tree is 4 m tall. Twenty years later it is 12 m tall, three times as high. How high above the ground is the heart now? And has it changed its shape?",
  reveal="It is still 1.5 m above the ground. A tree gets taller only at the tips of its branches. The trunk below never stretches: what is wood already stays as long as it is. But the heart has become wider, and its lines are pulled apart. Just under the bark lies a ring of cells that go on dividing, and it adds a new layer of wood every year. So a tree grows upwards in one place and outwards in another. You grow all over. A plant grows only at a few special spots, for as long as it lives. This week you find them.",
  core="A plant grows only where it has a **meristem**: a tissue whose cells go on dividing. At the **tips** of shoots and roots it makes the plant longer, in a **ring** in the stem it makes it thicker, and at the **joints** it lets cut grass grow again. New cells stretch and then take on a shape and a job. Most of them never divide again. But many keep the whole plan, and with the right food a whole plant can grow from a few of them.",
  chapter=[
    SEC("At the tips: longer",
        "Right behind the tip of a root lie small cells that divide day and night. The older ones are left behind, and there they **stretch** to ten times their length. This pushes the tip on through the soil. A few millimetres farther back they are full-grown and never move again. A **cap** of loose cells protects the tip. Cut off the last centimetre, and the root stops.\n\nThe tip of a shoot works in the same way. Such a growing tissue is called a **meristem**, and at the tips an **apical meristem**.",
        figure=ZONES),
    SEC("At the sides and at the joints",
        "In the stem of a tree a thin **ring** of dividing cells lies between bark and wood: the **lateral meristem**. It makes wood to the inside and new bark to the outside, so the trunk gets thicker. Where there are seasons, each year leaves one ring in the wood. Good years make wide rings, and dry years narrow ones.",
        figure=RINGS, after="Grasses have growing tissue at the lower end of each piece of stem, just above the **joint** or **node**: the **intercalary meristem**. A cow bites off the top, and the grass pushes up again from below. And where a leaf meets the stem there is a **side bud**. Cut off the top of a hedge, and these buds wake up. So it becomes bushy."),
    SEC("The growing places",
        "Between two nodes lies an **internode**. It has no buds, so a cutting without a node doesn't sprout.",
        figure=PLACES),
    SEC("Taking on a job",
        "A cell of a meristem is small. It has a thin wall, a large nucleus and dense jelly, and no large vacuole. Everything in it is ready for the next division. Then it stretches, takes on a shape and a job, and usually stops dividing. This is called **differentiation**. So **permanent tissues** arise: skin, filling tissue, wood.\n\nA disease shows what this order is worth. A bacterium in the soil can make cells of a stem divide without end, and a lump grows on the plant, a crown gall. Today scientists use the same bacterium to carry useful genes into plants.",
        figure=CELLS2),
    SEC("A whole plant from a few cells",
        "In 1958 F. C. Steward kept single cells of a carrot in a moving liquid with sugar and growth substances. They began to divide again, and became whole carrot plants. So these cells had kept the complete plan. This ability is called **totipotency**.\n\nIn Delhi Sipra Guha Mukherjee and S. C. Maheshwari raised plants from the anthers of a flower for the first time. Today **tissue culture** gives thousands of equal, healthy banana plants or orchids from one good plant.",
        figure=CULT)],
  points=["Plants grow only at meristems, where cells go on dividing.",
          "Apical: at the tips, longer. Lateral: in a ring, thicker. Intercalary: at the joints, grows again after cutting.",
          "Cells of a meristem are small, with thin walls, a large nucleus and no large vacuole.",
          "Differentiation: a cell takes on a shape and a job, and becomes part of a permanent tissue.",
          "Many plant cells keep the whole plan: a plant can grow from a few of them."],
  eqs=[("\\text{speed of growth} = \\frac{\\text{added length}}{\\text{time}}", "For a root in millimetres a day."),
       ("\\text{age of a tree} = \\text{number of rings}", "Where the year has a season of growth and one of rest.")],
  mis=[(EVERY, "Then ink marks on a root would all move apart. Only those near the tip do. A plant grows at a few places, and the rest stays as long as it is."),
       (NAIL, "The trunk never stretches. It only gets thicker, so the nail sinks into the wood, at the same height. A swing on a branch doesn't rise either."),
       (LOST, "It has only stopped using it. Every cell came from the first one by mitosis, with all the genes. Many plant cells can begin again.")],
  worked=[
    WX("How fast does a root grow?", "A bean root is 24 mm long on Monday at 9 o'clock and 60 mm on Thursday at 9 o'clock. How fast does it grow, in millimetres a day? And in micrometres a minute?",
       [STEP("plan", "Added length ÷ time. Then change the units: 1 mm = 1000 µm, and a day has 1440 minutes."),
        STEP("solve", "$60 - 24 = 36$ mm in 3 days, so $36 \\div 3 = 12$ mm a day."),
        STEP("solve", "$12\\,000 \\div 1440 = 8.3$ µm a minute."),
        STEP("check", "With a microscope you could see the tip move. With your eye you can't: 8 µm is a tenth of a hair.")],
       "12 mm a day, 8.3 µm a minute", slip="Dividing 60 by 3. The root was 24 mm long already: only what is added counts.", figure=P(112, [*[z for x, l, t in ((70, 24, 'Monday'), (210, 60, 'Thursday')) for z in (blob(oval(x, 92, 15, 10, 15, 11), '#e9d7a8', '#8a6b2f', 2), blob([(x, 84), (x + 1, 84 - l * .55), (x, 84 - l)], edge=ROOTE, w=7, open=True), blob([(x, 84), (x + 1, 84 - l * .55), (x, 84 - l + 1)], edge=ROOTC, w=4, open=True), dim(x + 20, 84, x + 20, 84 - l, '', 0, 0), tx(f'{l} mm', x + 27, 79 - l / 2, 3, 'start'), tx(t, x, 4))]], "A bean with a root 24 millimetres long on Monday, and the same bean with a root 60 millimetres long on Thursday.", W=300)),
    WX("Reading a tree stump", "On a stump you count 32 rings. From the middle to the bark the wood measures 19.2 cm. The last four rings together are only 0.8 cm wide. How wide is a ring on average? What does the end of the story tell you?",
       [STEP("plan", "Average = radius ÷ number of rings. Then compare with the last four."),
        STEP("solve", "$19.2 \\div 32 = 0.6$ cm a year."),
        STEP("solve", "Last four: $0.8 \\div 4 = 0.2$ cm a year, a third of the average."),
        STEP("check", "So the tree was 32 years old, and its last four years were poor: little rain, or too much shade from its neighbours. The rings alone can't tell which.")],
       "0.6 cm a year; only 0.2 cm in the last four"),
    WX("Which growing tissue?", "Name the meristem at work: (a) a lawn grows again after mowing, (b) a trunk tears the wire that somebody tied round it years ago, (c) a potato shoot in a dark cellar becomes 40 cm long, (d) a pruned rose makes three new branches.",
       [STEP("plan", "Ask: longer at the end, thicker, or again after a cut?"),
        STEP("solve", "(a) At the joints, low down: intercalary."),
        STEP("solve", "(b) Thicker: the ring in the stem, lateral."),
        STEP("solve", "(c) Longer at the end: the tip of the shoot, apical."),
        STEP("solve", "(d) Side buds at the nodes. Each has a tip of its own, so apical again."),
        STEP("check", "Three kinds, and each has its place. None of them lies in the middle of an internode.")],
       "Intercalary, lateral, apical, and apical meristems in the side buds"),
    WX("From one banana plant to many", "In a laboratory a shoot is cut into pieces every month, and each piece grows into 4 new shoots. How many shoots are there from one after 5 months? How many months does it take to get more than 10,000?",
       [STEP("plan", "Each month multiplies the number by 4."),
        STEP("solve", "$4 \\times 4 \\times 4 \\times 4 \\times 4 = 4^5 = 1024$."),
        STEP("solve", "$4^6 = 4096$ and $4^7 = 16\\,384$: in the seventh month."),
        STEP("check", "In a field one banana plant gives about ten side shoots in a year. So the laboratory is a thousand times faster, and all its plants are alike.")],
       "1024 after 5 months; more than 10,000 after 7",
       your_turn=(1, N(1, "o4", "One shoot becomes 4 every month. How many are there after 5 months?", 1024, "", "4*4*4*4*4",
           ["Month 1: 4. Month 2: 16.", "Go on multiplying by 4.", "64, 256, …", "1024."], "$4^5 = 1024$.")))],
  problems=[
    # ---- Day 1: where a plant grows ----
    D(1, LABEL(1, "o1", "Give each numbered part of the plant its name.", L_PLANT, PP,
      ["Two of the five are at the ends of the plant.", "Leaves sit at a node. What lies between two nodes?", "The pink spot between leaf and stem can become a branch.", "1 shoot tip, 2 side bud, 3 node, 4 internode, 5 root tip."], "1 shoot tip, 2 side bud, 3 node, 4 internode, 5 root tip.", extra=["root hair"])),
    D(1, C(1, "o1", "Which tissue makes a tree trunk thicker?", [("The apical meristem at its top", "It makes the tree taller."), ("*The lateral meristem under the bark", "Yes: a ring of cells that divide to both sides."), ("The bark, which swells in the rain", "Bark protects. It doesn't make wood."), ("The roots, which push wood upwards", "Wood never moves.")],
      ["Where is the newest wood of a tree?", "On the outside, just under the bark.", "So where must the cells lie that make it?", "In a ring between wood and bark: lateral meristem."], "The lateral meristem, a ring between bark and wood.")),
    D(1, O(1, "o2", "A new cell is made at the tip of a root. Put its story in order.", ["It comes from a division", "It stretches to many times its length", "It takes on a shape and a job", "It works for years and doesn't divide"],
      ["How does every cell begin?", "With a division.", "What happens just behind the place where cells divide?", "Cells stretch. Then they take on a job."], "Division, stretching, differentiation, work.")),
    D(1, N(1, "o3", "A shoot of bamboo is 1.20 m tall in the morning and 1.62 m tall exactly 24 hours later. How fast does it grow, in centimetres an hour?", 1.75, "cm/h", "(162-120)/24",
      ["How much was added?", "42 cm.", "In how many hours?", "$42 \\div 24 = 1.75$ cm an hour."], "$(162 - 120) \\div 24 = 1.75$ cm an hour.")),
    D(1, S(2, "o1", "Neel explains why grass grows again after mowing. Which line is wrong?", ["Mowing cuts off the top of each leaf and stem.", "The tip of a stem is where a bean plant grows.", "So the grass has to wait for new seeds.", "Grass has growing tissue low down, at its joints."], 2, "It needs no seeds: the tissue at the joints was not cut, and pushes the grass up again.",
      ["Does a lawn come back within a week?", "Yes, from the same plants.", "So is there any need for seeds?", "No. Line 3 is wrong."], "Line 3. The growing tissue at the joints is left, and goes on.")),
    D(1, X(3, "o1", "A gardener wants a bushy tulsi plant. He pinches off the tip of each shoot with his fingers. His daughter says: “But then it can't grow any more!” Who is right? Explain.",
      "Both have noticed something true. Without its tip a shoot doesn't get longer, because the apical meristem is gone. But at every node, where a leaf meets the stem, there is a side bud with a growing tip of its own. As long as the top is there, it holds these buds back. When it is pinched off, they wake up, and instead of one shoot two or more grow. So the plant stays lower and gets bushier. The gardener is right in what he does.",
      ["Says that the shoot itself stops getting longer, as its apical meristem is gone.", "Says that there are side buds at the nodes.", "Says that the side buds begin to grow when the tip is removed.", "Concludes that the plant becomes bushier, so the gardener is right."],
      ["What sits at the tip that he pinches off?", "The apical meristem.", "Are there other places on the stem with growing tissue?", "The side buds at the nodes. They wake up when the top is gone."],
      "The cut shoot stops, but the side buds at the nodes wake up and make branches. So the plant gets bushy.")),
    D(1, N(3, "o3", "The cells in a root tip are 0.02 mm long when they are made, and 0.2 mm when they are full-grown. The root grows 12 mm a day. How many cells must be added to each row of cells every day?", 60, "", "12/0.2",
      ["How long is a cell when it is full-grown?", "0.2 mm.", "The added 12 mm are made of full-grown cells.", "$12 \\div 0.2 = 60$ cells in each row, each day."], "$12 \\div 0.2 = 60$. So most of the growth is stretching: dividing alone would give only $60 \\times 0.02 = 1.2$ mm."), ch=True),
    # ---- Day 2: rings, cells, cultures ----
    D(2, LABEL(1, "o1", "A slice through a trunk. Name the numbered places.", L_TRUNK, TP,
      ["Begin on the outside: what protects the tree?", "The thin coloured ring is where cells divide.", "New wood is laid on the outside of the old.", "1 bark, 2 growing ring, 3 newest wood, 4 oldest wood."], "1 bark, 2 growing ring, 3 newest wood, 4 oldest wood.", extra=["root"])),
    D(2, C(2, "o2", "Why does a cell of a meristem have hardly any vacuole?", [("It is too young to need any water", "It is full of watery jelly."), ("A vacuole would be poison for its nucleus", "Full-grown cells have both."), ("*Its room is filled with what is needed for dividing", "Yes: nucleus, ribosomes, mitochondria. A big bag of water would also be in the way of a new wall."), ("It has given its vacuole to its neighbours", "Cells can't pass on a vacuole.")],
      ["What is this cell busy with, all day long?", "Dividing: copying DNA and building new jelly.", "What does it need for that?", "A large nucleus and many small parts. A bag of water would only be in the way."], "It is full of nucleus and jelly for the next division. The vacuole comes later, when it stretches.")),
    D(2, N(2, "o3", "A tree's trunk measures 157 cm round. Its rings are 5 mm wide on average. About how old is it? (Circumference = 2 × 3.14 × radius. Leave out the bark.)", 50, "", "157/(2*3.14)/0.5",
      ["First find the radius.", "$157 \\div 6.28 = 25$ cm.", "How many rings of 0.5 cm fit into it?", "$25 \\div 0.5 = 50$."], "Radius 25 cm, and $25 \\div 0.5 = 50$ rings: about 50 years.", tol=0.03)),
    D(2, C(2, "o4", "A farmer plants pieces of sugar cane. Some pieces are cut from the middle of an internode, and others have a node on them. Only the second kind sprouts. Why?", [("The first pieces are too dry", "Both kinds were cut from the same cane."), ("*At a node there is a bud with growing tissue", "Yes: an internode has none."), ("The first pieces have no roots yet", "The second ones had none either."), ("The node has more sugar in it", "Sugar feeds a shoot, but it can't begin one.")],
      ["What does a piece need to make a shoot?", "Cells that divide: a meristem.", "Where on a stem are they?", "In the buds at the nodes."], "Only a node has a bud with a meristem, from which a shoot can grow.")),
    D(2, N(2, "o4", "A laboratory raises orchids. From one shoot it gets 3 new ones every six weeks. How many are there after 30 weeks?", 243, "", "3*3*3*3*3",
      ["How many rounds of six weeks are in 30 weeks?", "5.", "Each round multiplies by 3.", "$3^5 = 243$."], "$30 \\div 6 = 5$ rounds, and $3^5 = 243$.")),
    ADV(2, X(3, "o4", "All banana plants from one laboratory are exact copies of one good plant. Name one great advantage for a farmer, and one great danger. Explain both.",
      "The advantage: all plants have the same good genes. They ripen at the same time, give equally good fruit and need the same care. They are also free of disease, because they grew on sterile food. The danger is the same fact from the other side. If a new disease comes that this one plant can't resist, then none of them can. The whole field may be lost at once. In a field with many different plants some would probably survive. This has really happened: in the 1950s a fungus destroyed the kind of banana that was grown nearly everywhere.",
      ["Says that the plants are all alike, with the same genes.", "Advantage: equal quality, same time of harvest, or free of disease.", "Danger: one disease can destroy all of them.", "Says that in a mixed field some plants would resist."],
      ["What do copies have in common?", "All their genes.", "Why is that good for harvesting?", "All are ripe at once. And what if a disease fits these genes?"],
      "All are equally good, and all are equally weak: one disease can take the whole field.")),
    D(2, X(3, "o3", "Two slices come from trees of one kind, both 20 cm thick. Slice A has 15 rings, slice B has 60. Describe the lives of the two trees. Which wood would you choose for a strong beam, and what else would you like to know before you decide?",
      "Tree A was 15 years old. Its rings are about 7 mm wide, so it grew fast: it had much light, water and room. Tree B was 60 years old, with rings of less than 2 mm. It grew slowly, perhaps in shade, in cold or on dry ground. In many trees slow growth gives denser and harder wood, so I would try B for the beam. But I can't be sure from the rings alone. I would like to weigh equal pieces of both, to compare their density, and bend two equal sticks until they break.",
      ["Gives the ages: 15 and 60 years.", "Compares the width of the rings: about 7 mm and about 2 mm (or a radius of 10 cm divided by the rings).", "Gives a reason for fast or slow growth: light, water, warmth or room.", "Suggests a test, such as density or bending, before deciding."],
      ["What does the number of rings tell you?", "The age.", "Same thickness, four times as many rings: what follows for their width?", "A quarter as wide. Strength has to be tested."],
      "A: 15 years, wide rings, fast. B: 60 years, narrow rings, slow. Test density and strength before you choose."), ch=True),
    # ---- Day 3: the model ----
    MODEL(N(1, "o3", "In the model choose 25 °C, a whole tip and 24 hours. How many millimetres has the whole root grown?", 9.6, "mm", "0.4*24",
      ["Set the three sliders.", "Read the green box at the top.", "It says: the root has grown … mm.", "9.6 mm."], "0.4 mm an hour for 24 hours: 9.6 mm.", tol=0.03)),
    MODEL(C(2, "o1", "Look at the bars for 24 hours and for 48 hours. What happens to gaps 5 to 9?", [("They get wider as well, but more slowly", "Read their bars again."), ("They shrink, because the tip needs their water", "They stay as they are."), ("*They stay 1 mm wide, however long you wait", "Yes: there the root is full-grown."), ("They disappear, because the ink fades", "The marks are still there.")],
      ["Move the time from 24 to 48 hours and watch the grey bars.", "Do they change?", "No. What does this say about that part of the root?", "It has stopped growing."], "Behind the growing zone nothing changes any more.")),
    D(3, N(2, "o3", "Now cut off the tip in the model. How many millimetres does the root grow in 48 hours?", 0, "mm", "0",
      ["Set “The tip” to cut off.", "Read the green box.", "The cells that divide were in the tip.", "0 mm."], "Without its apical meristem the root doesn't grow: 0 mm."), usesModel=True),
    D(3, C(2, "o3", "The graph shows the roots of two maize seedlings. One of them lost its tip on day 3. Which sentence is right?", [("Both roots grow equally fast all week", "Compare the two lines after day 3."), ("The cut root grows on, but at half the speed", "Its line is flat after the cut."), ("*The whole root grows about 11 mm a day, and the cut one stops", "Yes: from 6 to 72 mm in 6 days."), ("The cut root gets shorter every day after the cut", "It lost 6 mm once, and then it stays the same.")],
      ["What does a flat line mean?", "No growth.", "From which day on is one of the lines flat?", "From day 3, when the tip was cut. The other goes on with $66 \\div 6 = 11$ mm a day."], "$(72 - 6) \\div 6 = 11$ mm a day for the whole root. The other stops on day 3.", ), figure=PLOT((1, 7, "day", 1), (0, 80, "length of the root (mm)", 20), [dict(line=[[1, 6], [2, 17], [3, 28], [4, 39], [5, 50], [6, 61], [7, 72]], c=3, w=2.5), dict(points=[[1, 6], [2, 17], [3, 28], [4, 39], [5, 50], [6, 61], [7, 72]], c=3), dict(line=[[1, 7], [2, 18], [3, 29], [3.02, 23], [4, 23], [5, 23], [6, 23], [7, 23]], c=2, w=2.5), dict(points=[[1, 7], [2, 18], [4, 23], [5, 23], [6, 23], [7, 23]], c=2), dict(text="whole", at=[5.3, 66], c=3), dict(text="tip cut off", at=[5.4, 30], c=2)], "The length of two roots from day 1 to day 7. One line rises steadily from 6 to 72 millimetres. The other rises to 29 millimetres on day 3, drops to 23 when the tip is cut, and then stays flat.", w=350, h=230)),
    D(3, K(2, "o3", "Seedlings are kept at different temperatures, from 5 °C to 40 °C. Which graph shows the **growth of the root in a day**? Try it in the model.", "growth in a day (up) against temperature (across)", ["hump", "rising-line", "falling-curve", "flat"], "hump",
      "Yes: too cold, just right, too hot.", {"rising-line": "Look at 35 °C and 40 °C.", "falling-curve": "At 5 °C it doesn't grow at all.", "flat": "Temperature matters a lot."},
      ["Read the growth at 5, 15, 25 and 35 °C.", "0, more, most, and then?", "Less again.", "Up and then down: a hump."], "Growth rises up to about 27 °C and then falls: a hump.")),
    ADV(3, N(3, "o3", "At 25 °C the tip moves 0.4 mm an hour. The zone in which cells stretch is 5 mm long. About how many hours after it was made is a cell left behind, full-grown? Take it that the tip moves away from it at 0.2 mm an hour on average.", 25, "h", "5/0.2",
      ["The cell stays nearly where it is, and the tip moves away.", "It is full-grown when it lies 5 mm behind the tip.", "Time = distance ÷ speed.", "$5 \\div 0.2 = 25$ hours: about a day."], "$5 \\div 0.2 = 25$ hours.")),
    D(3, X(3, "o1", "In the model the first gap becomes more than 5 mm wide, although all gaps began with 1 mm. Gap 3 hardly reaches 1.3 mm. Explain why the gap nearest to the tip grows so much more than the third one.",
      "Every piece of the root grows only while it lies within the growing zone, about 5 mm behind the tip. The first gap begins right at the tip, so it stays in this zone for the longest time and goes on stretching until the tip has moved away from it. The third gap lay 3 to 4 mm behind the tip at the start, close to the end of the zone. It was left behind after a short time, and then it stopped. So it isn't a special kind of tissue that makes the difference, but the time that each piece spends in the growing zone.",
      ["Says that growth happens only within a few millimetres of the tip.", "Says that the first gap stays in this zone longest.", "Says that the third gap soon lies behind the zone and stops.", "Concludes that the time in the growing zone makes the difference."],
      ["How far behind the tip does the root still stretch?", "About 5 mm.", "Where did gap 1 lie at the start, and where gap 3?", "Gap 1 near the tip, gap 3 near the end of the zone. Which one leaves it first?"],
      "A piece stretches only while it is near the tip. Gap 1 stays there longest, and gap 3 is soon left behind."), ch=True, usesModel=True),
    # ---- Day 4: the investigation ----
    D(4, DATA(1, "o1", "Use your own table. By how many millimetres did the piece near the tip get longer, on average over your beans?", "mean", 0, 1, 9.0, "mm",
      ["Take the column “near the tip”.", "Add all its numbers.", "Divide by the number of beans.", "The average is {value} mm."], "The average is {value} mm. Compare it with the piece farther up, which hardly changed.", tol=0.06)),
    TOOL(C(2, "o3", "One of your five beans has not grown at all. Its root is brown and soft. What do you do with its value?", [("Leave it out and say nothing", "Then nobody can judge your decision."), ("Count it as zero, and take the average of five", "This bean has died. It tells you nothing about growth."), ("*Leave it out of the average, and write down why", "Yes: a good reason, and told openly."), ("Replace it with the average of the others", "An invented value looks real, and isn't.")],
      ["Is this bean an example of how roots grow?", "No: it is rotten.", "May you leave out a value?", "Yes, if there is a good reason and you write it down."], "Leave it out, with the reason in your notes.")),
    D(4, C(2, "o1", "Why do you mark the root with ink, and don't just measure its whole length each day?", [("Ink makes the root grow faster", "It shouldn't change anything."), ("*The whole length can't tell you where it grows", "Yes: the gaps show the place."), ("The whole length is too small for a ruler", "20 mm can be measured well."), ("Otherwise you would mix up the beans", "A number on the bag is enough for that.")],
      ["What is the question of this investigation?", "Where does a root grow?", "What does the whole length tell you?", "Only how much. The gaps tell you where."], "The marks show the place of the growth.")),
    D(4, X(2, "o4", "An elephant has torn a wide ring of bark off a tree, right down to the wood. Which growing tissue has been lost there, and why can't the tree simply heal the ring?",
      "Under the bark lies the lateral meristem, the thin ring of cells that divide. It comes off together with the bark. Without it no new bark and no new wood can be made at this place. The cells of the wood that is left are full-grown, and most of them are dead, so they can't divide. Only from the upper and lower edge, where some of the meristem is left, can new tissue creep slowly over the wound. A wide ring is too much for that.",
      ["Names the lateral meristem, or the growing ring under the bark.", "Says that no new bark or wood can be made without it.", "Says that wood cells are full-grown or dead and don't divide.", "Says that healing can start only at the edges."],
      ["What lies between bark and wood?", "The ring of cells that divide.", "What happens to it when the bark is torn off?", "It comes off, too. And can wood cells divide?"],
      "The lateral meristem is gone, and wood can't divide. New bark could come only from the edges.")),
    ADV(4, M("A teak tree was measured at breast height while it grew.",
      [N(2, "o3", "How many centimetres did its diameter grow each year on average, from year 10 to year 25?", 1.4, "cm", "(30-9)/15",
         ["How much thicker did it get?", "$30 - 9 = 21$ cm.", "In how many years?", "$21 \\div 15 = 1.4$ cm a year."], "$(30 - 9) \\div (25 - 10) = 1.4$ cm a year."),
       N(3, "o3", "How wide was one ring in this time, in millimetres?", 7, "mm", "14/2",
         ["A new ring lies all round the trunk.", "So each year it adds its width on both sides.", "Half of the added diameter: $1.4 \\div 2 = 0.7$ cm.", "7 mm."], "Each ring is counted twice in the diameter: $14 \\div 2 = 7$ mm.")],
      table=TABLE(["Age (years)", "5", "10", "15", "20", "25", "35"], [["Diameter (cm)", "4", "9", "16", "23", "30", "37"]]))),
    D(4, E(2, "o3", "A tree adds a ring of 4 mm a year. Estimate how many years it takes until its trunk is 1 m thick.", 125, "years", 1.4, ["How much does the diameter grow in a year?", "Twice the ring: 8 mm.", "1 m is 1000 mm.", "$1000 \\div 8 = 125$ years."], "$1000 \\div 8 = 125$ years.")),
    D(4, X(3, "o2", "You can grow a new money plant from a cutting. But nobody can grow a new cat from a piece of its tail, although the cells of the tail have all the genes of the cat. What could be the difference between plants and animals here? Use what you know about growing tissue.",
      "A plant keeps growing tissue all its life, at tips and nodes, and every cutting with a node carries some of it. Many of its full-grown cells can also begin to divide again, and make root, stem and leaf anew. An animal grows in another way. Its body is built once, before birth, and after that its cells keep to their job: a skin cell makes only skin. The genes for the other parts are still there, but they have been switched off firmly. So a piece of tail can heal, but it can't start from the beginning. Scientists have made whole animals from body cells only by putting the nucleus into an egg cell.",
      ["Says that plants keep meristems all their life.", "Says that many plant cells can divide again and form all parts.", "Says that animal cells keep to their job, or that other genes are switched off.", "Says that having all genes is not enough: they must be used."],
      ["What does a cutting with a node have that a piece of tail doesn't?", "Growing tissue that can make every part.", "Do cells of the tail lack the genes?", "No. But most of them are switched off for good."],
      "Plants keep growing tissue, and many of their cells can begin anew. Animal cells have the genes, too, but keep to their job."), ch=True)],
  exit=[
    C(1, "o1", "A nail is driven into a tree trunk 1 m above the ground. The tree grows 30 cm taller every year. How high is the nail after 10 years?", [("4 m", "The trunk doesn't stretch."), ("1.3 m", "Not even one year's growth moves it."), ("*1 m", "Yes: the tree grows at its tips."), ("It has come down to the ground", "Nothing pulls it down.")],
      ["Where does a tree get taller?", "At the tips of its branches.", "Is the trunk below stretched?", "No. So the nail stays at 1 m."], "Trees grow taller at their tips only: the nail stays at 1 m."),
    LABEL(2, "o1", "Somebody has labelled this plant. Two of the names have been mixed up. Which two?", L_PLANT, PP,
      ["Begin with the two ends of the plant.", "Then find the ring where the leaves sit.", "What is the smooth piece between two rings called?", "3 and 4 have been mixed up."], "3 is a node and 4 an internode: these two were mixed up.", ask="wrong", given=["shoot tip", "side bud", "internode", "node", "root tip"]),
    N(2, "o3", "A root is 15 mm long on day 2 and 51 mm on day 5. How fast does it grow, in millimetres a day?", 12, "mm/day", "(51-15)/3",
      ["How much was added?", "36 mm.", "In how many days?", "3 days: $36 \\div 3 = 12$."], "$(51 - 15) \\div 3 = 12$ mm a day."),
    C(2, "o2", "Which cell comes from a meristem?", [("Long, with a thick wall, and empty", "This is a full-grown cell of the wood."), ("Large and green, with a big vacuole", "This is a full-grown cell of a leaf."), ("Flat, with a layer of wax on it", "This is a cell of the skin of a leaf."), ("*Small, with a thin wall and a large nucleus", "Yes: ready for the next division.")],
      ["What is the job of a meristem?", "To divide.", "What does a cell need for that?", "A large nucleus and a thin wall."], "Small, thin wall, large nucleus, dense jelly."),
    X(2, "o4", "What does tissue culture mean, and why does it work? Give one use.",
      "In tissue culture a few cells or a small piece of a plant are put on sterile food with sugar and growth substances. The cells begin to divide, make a lump, and then shoots and roots. It works because each of these cells still has all the genes, the whole plan of the plant, and can use it again. In this way one gets thousands of equal and healthy plants from one good one, for example bananas, orchids or potatoes.",
      ["Says that a few cells or a small piece grow on sterile food.", "Says that the cells divide and form a whole plant.", "Gives the reason: every cell has the whole plan, or all genes.", "Names a use: many equal, healthy plants, or a rare plant saved."],
      ["What is put on the food?", "A few cells.", "What do they still have from the first cell of the plant?", "All the genes. So they can make every part."],
      "A few cells on sterile food become whole plants, because each has the complete plan. Use: many equal, healthy plants.")],
  prediction=PRED("hours", "A young root has ink marks, each **1 mm** from the next. It is warm, and the tip is whole. At the start the widest gap is 1 mm.",
      "The widest gap becomes more than 5 mm wide, and it is the one nearest to the tip. Farther up, every gap is still 1 mm. New cells are made right behind the tip and stretch within the first millimetres. What lies behind this zone is full-grown, and only the tip moves on.",
      "On the left is a root at the start and the same root after some hours. The black lines are ink marks. On the right a bar for each gap shows how wide it is now. The dashed line shows the 1 mm of the start.",
      frm=0, to=24, set={"temp": 25, "cut": 0}, question="Let it grow for **24 hours**. What happens to the widest gap between two marks?", caption="After a day: how wide is the widest gap?"),
  inv=INV("Where does a bean root grow?",
      "The piece of root: the 5 mm next to the tip, or the rest", "How many millimetres each piece gets longer in a day",
      ["Beans of one kind, all with straight roots of about 20 mm", "The same warmth and moisture", "The same ink, dabbed on thinly"],
      ["Soak ten beans overnight. Roll them in wet kitchen paper, and keep the roll in a bag in a warm place for two or three days, until the roots are about 20 mm long.", "Choose five beans with straight roots. Dry each root gently. With a thin waterproof pen or a thread dipped in ink put a mark every millimetre, beginning at the tip.", "Measure the piece from the tip to the fifth mark (5 mm) and the piece from there to the last mark.", "Roll them up again in wet paper, with the roots pointing down, for 24 hours.", "Measure both pieces again. Write down how much longer each has become.", "Take the average for the five beans."],
      "Wash your hands after you have touched the ink and the soaked beans. Don't eat them.",
      [("Bean", ""), ("Near the tip", "mm longer"), ("Farther up", "mm longer")],
      "Which piece has grown? Where exactly have the marks moved apart? Draw the root before and after, to scale. What would you expect if you cut off the last 3 mm of one root?"),
  sample=[[1, 9, 0], [2, 11, 1], [3, 8, 0], [4, 7, 0], [5, 10, 0]],
  vocab=[("Meristem", "A plant tissue whose cells go on dividing."), ("Apical meristem", "At the tips of shoots and roots. It makes them longer."), ("Lateral meristem", "A ring in the stem. It makes the stem thicker."), ("Intercalary meristem", "At the joints of grasses. It lets them grow again after cutting."),
         ("Node", "The joint of a stem, where leaves and buds sit."), ("Differentiation", "A cell takes on a shape and a job."), ("Tissue culture", "Growing plants from a few cells on sterile food."), ("Totipotency", "The power of one cell to become a whole plant.")],
  judge=J("A swing hangs from a thick branch, 2.5 m above the ground. The children hope that the swing will be higher when the tree has grown.",
      "Aman: “The tree gets 40 cm taller each year. So in five years the branch is at 4.5 m, and we need longer ropes.”",
      "Zoya: “The branch stays at 2.5 m. It will only get thicker, so we should loosen the ropes.”",
      "b", "Zoya is right. A tree gets taller only at its tips. The branch keeps its height, but the lateral meristem makes it thicker every year, and a tight rope would cut into the bark and stop the food on its way."),
  puzzle=("Some trees in the rainforest have hardly any rings, although they are hundreds of years old. In a country with cold winters, a tree may show two rings for one year now and then. And from rings of very old wood, people read which years were dry a thousand years before anybody measured rain. How do all three fit together?",
      "A ring isn't made by the calendar. It is made by a change: fast growth with wide cells in a good season, and then slow growth with narrow ones, or none at all. Where it is warm and wet all the year round, nothing changes, so there is no ring. If a late frost or a plague of caterpillars stops the growth for a few weeks in summer, the tree begins again, and one year leaves two rings. And since good years make wide rings and dry years narrow ones, all trees of a region carry the same pattern, like a bar code. One can lay the pattern of a living tree over that of an old beam, where the two overlap, and go back step by step. In this way people have joined rings for more than ten thousand years. So rings are less a clock than a diary. One must know the climate to read them."),
  additional=None,
  toolkit=("Repeat readings and averages", "One bean is no bean. It may be ill, or the best of a hundred. So take **several**, and use the **average**. Before you do, look at the single values. Do they lie close together? Then you can trust the average. Is one quite different? Look for the reason, in the bean and in your measuring. If you leave a value out, write down which one and why. And never choose the values that fit your idea best: that would be measuring your wishes."))

set_topics(C5, {"o1": "bio.meristems", "o2": "bio.meristems", "o3": "bio.meristems", "o4": "bio.new-plants"})
