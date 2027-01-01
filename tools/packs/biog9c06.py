"""Grade 9 Biology, C6 Plant tissues (NCERT Class 9 Ch 3; CBSE experiment 5; ICSE 9 Basic Biology; IGCSE 8.1). Two concepts: tissues that cover,
fill and strengthen a plant; xylem and phloem, which carry water and food.
Facts: air pressure lifts water at most about 10 m; a leaf loses more than 90 in 100 parts of the water that reaches it; sap climbs at up to a
few metres an hour on a hot day; sugar moves at 0.3 to 1 m an hour. Written with NCERT's Chapter 3 (Exploration, 2026-27) at hand."""
from lib import *
from draw import P, ar, box, circ, dim, dot, gl, ic, ln, set_topics, tx
from bio import *

PUMP = "The roots pump the water up to the leaves."
BARKD = "Bark is only a dead coat, so a tree can spare it."
DEAD = "Dead cells are of no use to a plant."
EPI, PAR, PARE, COL, SCL, XY, XYE, PH, PHE = '#dff0c8', '#eef7dc', '#8dbb63', '#5f9a3c', '#b98b52', '#cfe3f7', '#3b78b8', '#f7cf8a', '#b9791b'

# ---------- pictures ----------
from math import cos, sin, pi
def bundle(cx, cy, a, k=1.0):
    """One bundle of the stem: food tubes outside, a thin growing layer, water tubes inside. a: its direction from the middle."""
    q = lambda r, t: (cx + r * k * cos(a) - t * k * sin(a), cy + r * k * sin(a) + t * k * cos(a)); it = []
    it += [blob([q(17, -9), q(21, 0), q(17, 9), q(5, 8), q(5, -8)], PH, PHE, 1.6), blob([q(4.5, -9), q(5.5, 0), q(4.5, 9), q(2, 9), q(3, 0), q(2, -9)], '#d9487d', None), blob([q(1, -9), q(1, 9), q(-10, 8), q(-21, 3), q(-21, -3), q(-10, -8)], '#e8f1fb', XYE, 1.6)]
    it += [blob(oval(*q(r, t), s * k, s * k, 0, 7), '#ffffff', XYE, 1.5) for r, t, s in ((-4, -4, 3.3), (-4, 4, 3.3), (-11, -2.6, 2.8), (-11.5, 3.4, 2.4), (-17, 0, 2))]
    it += [blob([q(22, -7), q(25, 0), q(22, 7), q(19.5, 6), q(22, 0), q(19.5, -6)], SCL, '#6b4a22', 1.2)]
    return it, q
def stemcut(x, y, R=86):
    it = [blob(oval(x, y, R, R, 0, 24), EPI, '#3f7f32', 3), blob(oval(x, y, R - 6, R - 6, 0, 24), '#b9d98f', None), blob(oval(x, y, R - 13, R - 13, 0, 24), PAR, None)]
    it += [blob(oval(x + (R - 9.5) * cos(i * pi / 24), y + (R - 9.5) * sin(i * pi / 24), 2.6, 2.6, 0, 6), '#eaf6d6', COL, 1.5) for i in range(48)]
    for i in range(-6, 7):
        for j in range(-6, 7):
            a, b = x + i * 12 + (6 if j % 2 else 0), y + j * 10.6
            if (a - x) ** 2 + (b - y) ** 2 < (R - 20) ** 2: it.append(blob(oval(a, b, 5.4, 5, 0, 7), None, '#b5d592', 1.1))
    spots = {}
    for i in range(8):
        a = i * pi / 4 + pi / 8; its, q = bundle(x + (R - 42) * cos(a), y + (R - 42) * sin(a), a, .92); it += its
        if i == 0: spots.update(phloem=q(12, -1), xylem=q(-6, 1), fibre=q(22.6, 0))
    it += [blob([(x + R * cos(a), y + R * sin(a)), (x + (R + 9) * cos(a), y + (R + 9) * sin(a)), (x + (R + 15) * cos(a + .05), y + (R + 15) * sin(a + .05))], edge='#3f7f32', w=1.8, open=True) for a in (.1, .9, 1.9, 2.7, 3.5, 4.4, 5.5)]
    spots.update(epidermis=(x + (R - 2) * cos(1.15), y + (R - 2) * sin(1.15)), corner=(x + (R - 9.5) * cos(-.39), y + (R - 9.5) * sin(-.39)), filling=(x + 4, y - 6)); return it, spots
S_, sp = stemcut(106, 112)
STEM = P(224, S_ + [z for t, yy, k in (('skin (epidermis)', 196, 'epidermis'), ('fibres, hard', 168, 'fibre'), ('food tubes: phloem', 142, 'phloem'), ('water tubes: xylem', 116, 'xylem'), ('bendy tissue', 76, 'corner'), ('filling tissue', 46, 'filling')) for z in name(t, 228, yy, sp[k], 'start')],
         "A slice through the stem of a sunflower. Outside is a skin with hairs. Under it lies a ring of bendy tissue. Eight bundles stand in a circle, each with hard fibres and orange food tubes on the outer side and blue water tubes on the inner side. The rest is filled with large round cells.", W=380)
L_STEM = P(224, S_, "A slice through the stem of a sunflower, with numbered places.", W=290)
SPN = [('epidermis', (222, 204), sp['epidermis'], 'the single layer on the very outside', 'It covers and protects.', ['skin']), ('phloem', (254, 152), sp['phloem'], 'the orange part of a bundle', 'Food travels here.', ['food tubes']), ('xylem', (262, 112), sp['xylem'], 'the blue part of a bundle, with wide holes', 'Water climbs here.', ['water tubes', 'wood']), ('parenchyma', (240, 40), sp['filling'], 'the large round cells in the middle', 'They fill the stem and store food.', ['filling tissue', 'pith'])]
def simple():
    it = []
    for i in range(4):                                                                   # parenchyma: round, thin, gaps
        for j in range(3): a, b = 24 + i * 24 + (12 if j % 2 else 0), 70 + j * 24; it += [blob(oval(a, b, 12, 11.5, 0, 9, .05, i + j), PAR, PARE, 1.5), blob(oval(a + 4, b + 3, 3, 3, 0, 6), NUCE)]
    for i in range(4):                                                                   # collenchyma: thick corners
        for j in range(3): a, b = 146 + i * 24 + (12 if j % 2 else 0), 70 + j * 21; it += [blob([(a + 12.6 * cos(t), b + 12.6 * sin(t)) for t in [k * pi / 3 + pi / 6 for k in range(6)]], '#dcefc0', COL, 1.4)] + [dict(blob=[[round(a + 13 * cos(k * pi / 3 + pi / 6) + u, 1), round(b + 13 * sin(k * pi / 3 + pi / 6) + v, 1)] for u, v in ((3.6, 0), (0, 3.6), (-3.6, 0), (0, -3.6))], w=1, color=COL) for k in range(6)]
    for i in range(4):                                                                   # sclerenchyma: thick walls all round, empty
        for j in range(3): a, b = 268 + i * 24 + (12 if j % 2 else 0), 70 + j * 22; it += [blob(oval(a, b, 12.4, 11.6, 0, 8), SCL, '#6b4a22', 1.4), blob(oval(a, b, 4, 3.6, 0, 7), '#fffaf0', '#6b4a22', 1.2)]
    return P(160, it + [tx('parenchyma', 66, 34), tx('thin walls, alive', 66, 17, 1), tx('fills and stores', 66, 1), tx('collenchyma', 188, 34), tx('thick corners, alive', 188, 17, 1), tx('bends, holds', 188, 1), tx('sclerenchyma', 310, 34), tx('thick walls, dead', 310, 17, 1), tx('hard, strong', 310, 1)],
             "Three simple tissues. Parenchyma has round living cells with thin walls and gaps. Collenchyma has living cells with thick corners. Sclerenchyma has dead cells with very thick walls and hardly any space inside.", W=372)
SIMPLE = simple()
def tubes(words=True):
    it = [blob(roundbox(60, 16, 34, 172, 4), '#e8f1fb', XYE, 3), *[blob([(61, y), (77, y - 6), (93, y)], edge=XYE, w=2.4, open=True) for y in range(32, 186, 14)], blob(roundbox(98, 16, 16, 172, 4), '#dfeaf6', XYE, 2), *[blob(oval(106, y, 2.4, 4, 0, 7), '#ffffff', XYE, 1.1) for y in range(34, 180, 22)], *[blob([(122 + k * 8, 16), (119 + k * 8, 60), (119 + k * 8, 140), (122 + k * 8, 188), (125 + k * 8, 140), (125 + k * 8, 60)], SCL, '#6b4a22', 1.2) for k in (0, 1)]]
    it += [ar(77, 40, 77, 96, 1, 4), ar(77, 110, 77, 166, 1, 4)]
    for y in (16, 74, 132): it += [blob(roundbox(226, y, 30, 56, 4), '#fdeecb', PHE, 2.2), blob(roundbox(259, y + 5, 15, 45, 4), '#fbdcae', PHE, 1.8), blob(oval(266.5, y + 26, 4.4, 5.6, 0, 8), NUC, NUCE, 1.4)]
    for y in (73, 131): it += [ln([[227, y], [255, y]], 2, 3.4, dash=True)]
    it += [ar(241, 176, 241, 142, 2, 4), ar(241, 62, 241, 28, 2, 4)]
    spots = dict(vessel=(66, 150), narrow=(106, 78), fibre=(130, 96), sieve=(231, 110), plate=(251, 74), companion=(270, 92))
    if words: it += [tx('XYLEM', 92, 198, 1), tx('PHLOEM', 248, 198, 2), *name('wide tube (vessel)', 48, 150, spots['vessel'], 'end'), *name('fibre', 152, 60, spots['fibre'], 'start'), *name('sieve tube', 212, 124, (228, 116), 'end'), *name('sieve plate', 292, 62, spots['plate'], 'start'), *name('companion cell', 292, 104, spots['companion'], 'start'), *name('narrow tube', 48, 78, spots['narrow'], 'end'), tx('water, minerals: up', 92, -2, 1), tx('food: where it is needed', 248, -2, 2)]
    return it, spots
TB_, tb = tubes()
TUBES = P(212, TB_, "Two kinds of pipes cut lengthwise. The xylem has a wide empty tube with thickened rings, a narrow tube and fibres, and water climbs in it. The phloem has a row of living cells with sieves between them, and beside each a small companion cell with a nucleus. Food moves in it.", W=392)
TL_, tl = tubes(False)
L_TUBES = P(212, TL_, "Two kinds of pipes of a plant cut lengthwise, with numbered parts.", W=330)
TBP = [('vessel', (22, 150), tl['vessel'], 'the wide empty tube with rings', 'Water climbs in it.', ['wide tube', 'xylem vessel']), ('fibre', (172, 50), tl['fibre'], 'the thin pointed cells beside the tubes', 'They make the wood strong.', ['xylem fibre', 'fibres']), ('sieve tube', (190, 128), tl['sieve'], 'the row of long living cells', 'Sugar flows through it.', ['sieve tubes']), ('sieve plate', (306, 52), tl['plate'], 'the wall with holes between two long cells', 'It lets the food through.', ['plate with holes', 'sieve']), ('companion cell', (310, 112), tl['companion'], 'the small cell with a nucleus beside the row', 'It does the housekeeping for its neighbour.', ['companion'])]
def leafskin():
    LEAFE_ = '#3f7f32'; it = [blob(roundbox(16, 130, 300, 5, 2), '#f5e79a', '#b59a2c', 1.2)] + [blob(roundbox(16 + i * 30, 112, 29, 17, 3), '#eef7dc', '#7fae55', 1.6) for i in range(10)]
    it += [z for i in range(20) for z in (blob(roundbox(17 + i * 15, 76, 13, 34, 5), '#bfe29b', LEAFE_, 1.3), blob(oval(20.5 + i * 15, 100, 2.4, 3.6, 0, 6), CHLE), blob(oval(26.5 + i * 15, 92, 2.4, 3.6, 0, 6), CHLE), blob(oval(20.5 + i * 15, 84, 2.4, 3.6, 0, 6), CHLE))]
    it += [blob(oval(30 + i * 34 + (14 if j else 0), 62 - j * 17, 12, 8, 0, 9, .1, i), '#d8eebd', LEAFE_, 1.3) for i in range(9) for j in (0, 1) if not (4 <= i <= 4 and j == 1)]
    it += [blob(roundbox(16 + i * 30, 20, 29, 15, 3), '#eef7dc', '#7fae55', 1.6) for i in range(10) if i != 5] + [blob([(166, 34), (176, 30), (178, 20), (168, 20)], '#8fd06a', LEAFE_, 1.6), blob([(195, 34), (185, 30), (183, 20), (193, 20)], '#8fd06a', LEAFE_, 1.6), ar(180.5, 26, 180.5, -2, 1, 3)]
    return P(150, it + [*name('wax (cuticle)', 330, 138, (300, 132), 'start'), *name('skin', 330, 114, (306, 120), 'start'), *name('green filling tissue', 330, 90, (306, 92), 'start'), *name('pore (stoma)', 330, 26, (186, 24), 'start'), tx('water leaves', 196, -6, 1, 'start')],
             "A slice through a leaf. On top is a thin layer of wax, then a clear skin, then tall green cells, then loose green cells with air spaces, and below another skin with a pore between two curved cells. Water leaves through the pore.", W=440)
LSKIN = leafskin()

C6 = pack2("C6", year="bio-g9", sim="stem", covers=["bio.plant-tissues", "bio.xylem-phloem"], prereq=["bio.meristems", "bio.cell-types", "bio.diffusion"], focus="what a plant is built of, and how water and food travel in it",
  outcomes=["I can match the tissues that cover, fill and strengthen a plant with what they do.",
            "I can explain how water climbs in the xylem and how food travels in the phloem.",
            "I can recognise the tissues in a slice of a stem, a root or a leaf.",
            "I can work with measurements of water and food in a plant."],
  hook="Stand under a coconut palm 25 m tall. Up there hang coconuts full of water, and every day the leaves give off many litres more. All of it has come from the ground. But a palm has no heart and no pump. And the best pump in the world, standing at the top, could suck water up only 10 m. How does the water get up there?",
  reveal="The leaves pull it. Water leaves them through tiny pores, and each drop that goes drags the next one after it. In the narrow tubes of the wood the water forms thin threads, from the roots to the leaves. Water holds on to water so strongly that such a thread doesn't tear, even in a tall tree. A pump at the top works in another way: it takes the air away, and the pressure of the air below pushes the water up. That reaches only 10 m. The palm needs no such push. The sun does the work, and the plant only has to provide the tubes. This week you look into them.",
  core="A plant is built of a few kinds of tissue. A **skin** covers it. **Filling** tissue stores food and makes it. Two **strengthening** tissues hold it up, one that bends and one that is hard. And two kinds of pipes run from the roots to the leaves. In the **xylem**, the wood, water climbs, pulled by the leaves. In the **phloem**, the inner bark, food travels to wherever it is needed.",
  chapter=[
    SEC("A skin with pores",
        "The **epidermis** is a single layer of flat cells, close together without gaps. On leaves and young stems it is covered with wax, the **cuticle**, which keeps water in. Desert plants have a thick one, and plants under water hardly any. In roots some of its cells grow out into long **root hairs** and take up water.\n\nA leaf must let carbon dioxide in. For this its skin has pores, the **stomata**. Two curved cells open and close each of them. Water vapour leaves through the same pores: this is **transpiration**.",
        figure=LSKIN),
    SEC("Filling, bending, hard",
        "Three **simple tissues** each have one kind of cell. **Parenchyma** fills the plant. Its cells are alive, with thin walls and gaps of air between them. They store food, and in green parts they make it. In water plants large air spaces let them float. **Collenchyma** holds young parts up and still lets them bend: the corners of its cells are thick. You know it as the strings in a stalk of coriander. **Sclerenchyma** is hard. Its walls are thick with **lignin**, and most of its cells are dead. Coconut fibre and walnut shells are made of it.",
        figure=SIMPLE),
    SEC("Two kinds of pipes",
        "**Xylem** and **phloem** are **complex tissues**: several kinds of cells work together. In the xylem the pipes are dead and empty. Wide **vessels** and narrow **tracheids** carry water and minerals up, and fibres make the wood strong. In the phloem the pipes are alive. Long cells form a **sieve tube**, with holes in the walls between them. They have lost their nucleus, so a **companion cell** beside each one does the work of a cell for both.",
        figure=TUBES),
    SEC("What drives them",
        "Water is **pulled** up. The sun dries the leaves, and the threads of water in the xylem move on. At night they nearly stand still.\n\nFood is **pushed**. Where leaves load sugar into the phloem, water follows by osmosis, and the pressure drives the juice to places that use sugar: roots, fruits, young leaves. So it can go down or up."),
    SEC("In a slice",
        "In the stem of a sunflower the pipes stand in bundles in a circle, phloem outside and xylem inside. Between them lies the growing layer that you know from last week. In a tree the bundles have joined into rings: wood inside, and the phloem in the **inner bark**. There the skin is soon torn by the growing trunk, and **cork** takes its place: dead cells that keep out water, air and germs. So every plant has three systems: one covers, one fills and holds, one carries.",
        figure=STEM)],
  points=["Epidermis covers, with a waxy cuticle. Stomata let gases in and water vapour out.",
          "Parenchyma fills and stores; collenchyma holds and bends; sclerenchyma is hard and mostly dead.",
          "Xylem: dead, empty tubes; water and minerals go up, pulled by the leaves.",
          "Phloem: living sieve tubes with companion cells; food goes wherever it is needed.",
          "Simple tissue: one kind of cell. Complex tissue: several kinds."],
  eqs=[("\\text{speed} = \\frac{\\text{height climbed}}{\\text{time}}", "For coloured water in a stalk, in centimetres a minute or an hour."),
       ("\\text{water given off} = \\text{loss in mass}", "1 mL of water has a mass of 1 g.")],
  mis=[(PUMP, "Roots take water in, and push a little. But most of the work is done at the top: the leaves pull. Cut off the leaves, and the stream nearly stops."),
       (BARKD, "Its outer side is dead, but its inner side is the phloem, the food line to the roots. A tree that loses a ring of bark all round will die."),
       (DEAD, "A water pipe has to be empty. The cells of the xylem die on purpose and leave their hard walls behind. Dead wood holds up every tree.")],
  worked=[
    WX("How fast does the water climb?", "A white flower with a stem 24 cm long is put into blue ink. After 40 minutes the blue reaches the petals. How fast did the water climb, in centimetres a minute? How long would it need, at this speed, to reach the top of a palm 25 m tall?",
       [STEP("plan", "Speed = height ÷ time. Then time = height ÷ speed."),
        STEP("solve", "$24 \\div 40 = 0.6$ cm a minute."),
        STEP("solve", "$25\\,\\text{m} = 2500$ cm, and $2500 \\div 0.6 = 4167$ minutes, which is about 69 hours."),
        STEP("check", "Nearly three days. In a tree on a hot day water climbs faster, up to some metres in an hour, because thousands of leaves pull.")],
       "0.6 cm a minute; about 69 hours", slip="Multiplying 25 by 0.6. First change metres into centimetres, then divide.",
       figure=P(132, [*[z for x, c, t in ((80, '#ffffff', 'start'), (210, '#a9c4f5', 'after 40 min')) for z in (blob([(x - 17, 46), (x - 15, 12), (x + 15, 12), (x + 17, 46)], edge='#3f6deb', w=2.4, open=True), blob(roundbox(x - 15, 13, 30, 24, 2), '#7f9ae8'), blob([(x, 16), (x + 1, 60), (x, 98)], edge='#4f8f3a', w=4, open=True), *[blob(oval(x + 11 * cos(k * 1.05), 108 + 11 * sin(k * 1.05), 7, 5, k * 60, 8), c, '#8a93a8', 1.5) for k in range(6)], blob(oval(x, 108, 5, 5, 0, 8), '#f4c542', '#b98b12', 1.4), tx(t, x, -4))], dim(112, 16, 112, 98, '', 0, 0), tx('24 cm', 119, 54, 3, 'start')], "A white flower stands in blue ink at the start. After 40 minutes its petals are blue. The stem is 24 centimetres long.", W=290)),
    WX("Which tissue is it?", "Four cells under the microscope. A: flat, close together, with wax. B: round, thin wall, full of starch. C: thick walls all round, empty. D: long, alive, without a nucleus, with holes at its ends. Name the tissues.",
       [STEP("plan", "Look at three things: the wall, whether it is alive, and what is inside."),
        STEP("solve", "A covers and keeps water in: epidermis."),
        STEP("solve", "B stores food: parenchyma."),
        STEP("solve", "C is hard and dead: sclerenchyma."),
        STEP("solve", "D has sieves at its ends: a sieve tube of the phloem."),
        STEP("check", "Each shape fits its job. From the shape you can guess the job, and the other way round.")],
       "Epidermis, parenchyma, sclerenchyma, phloem"),
    WX("How much does a plant drink?", "A potted tulsi weighs 1850 g in the morning. Its pot is tied up in a plastic bag, so that only the leaves are free. After 10 hours it weighs 1730 g. It has 80 leaves of about 12 cm² each. How much water did it give off in an hour, and how much from each square centimetre of leaf?",
       [STEP("plan", "The loss in mass is water. Divide by the hours, then by the area of the leaves."),
        STEP("solve", "$1850 - 1730 = 120$ g, and $120 \\div 10 = 12$ g an hour, which is 12 mL."),
        STEP("solve", "Area: $80 \\times 12 = 960$ cm². $12 \\div 960 = 0.0125$ g an hour from each cm²."),
        STEP("check", "The bag round the pot matters. Without it water from the soil would be counted as well.")],
       "12 mL an hour; 0.0125 g an hour from each cm²"),
    WX("A ring of bark", "A farmer takes a ring of bark 2 cm wide off a branch that bears small mangoes. Some weeks later the mangoes on this branch are larger than all the others. Explain this. Why doesn't he do the same with the trunk?",
       [STEP("plan", "What has he cut: the xylem or the phloem? Where does the food want to go?"),
        STEP("solve", "The ring takes away the inner bark, the phloem. The wood stays, so the leaves still get water."),
        STEP("solve", "The leaves of the branch make sugar. It can't leave the branch any more, so it all goes to its own fruits."),
        STEP("solve", "On the trunk the same cut would starve the roots, and the tree would die."),
        STEP("check", "One branch can be spared: the roots get their food from all the others.")],
       "The sugar stays in the branch and goes into its fruits. On the trunk the roots would starve",
       your_turn=(1, C(1, "o2", "Which tissue does the farmer take away with the ring of bark?", [("The xylem, which carries water", "It is the wood, and it stays."), ("*The phloem, which carries food", "Yes: it is the inner side of the bark."), ("The epidermis of the leaves", "They aren't touched.")],
           ["What lies in the inner bark?", "One of the two kinds of pipes.", "The leaves stay green. So which pipe still works?", "The xylem. So the phloem is gone."], "The phloem lies in the inner bark.")))],
  problems=[
    # ---- Day 1: covering, filling, strengthening ----
    D(1, C(1, "o1", "Which tissue makes a stalk of coriander bend without breaking?", [("Sclerenchyma, with thick dead walls", "That would make it hard, like a stick."), ("Xylem, with its empty tubes", "It carries water."), ("*Collenchyma, with thick corners", "Yes: strong, alive and bendy."), ("Epidermis, with its layer of wax", "It covers, but it can't hold a stalk.")],
      ["The stalk is soft and doesn't break.", "Which strengthening tissue is alive?", "The one with thick corners only.", "Collenchyma."], "Collenchyma: living cells with thick corners.")),
    D(1, LABEL(2, "o3", "A slice through the stem of a sunflower. Name the numbered tissues.", L_STEM, SPN,
      ["Begin on the very outside.", "Each bundle has two parts. The water tubes are wide and lie on the inner side.", "The large round cells fill the rest.", "1 epidermis, 2 phloem, 3 xylem, 4 parenchyma."], "1 epidermis, 2 phloem, 3 xylem, 4 parenchyma.", extra=["sclerenchyma"])),
    D(1, C(1, "o1", "Why is the epidermis of a leaf covered with wax?", [("*So that less water gets lost", "Yes: water can't pass through wax."), ("So that the leaf shines and draws insects", "Flowers do that, with their petals."), ("So that more light gets in", "Wax lets light pass, but it adds none."), ("So that the leaf is hard to bend", "The layer is far too thin for that.")],
      ["What happens to a wet cloth in the sun?", "It dries.", "And if you wrap it in wax paper?", "The water stays inside."], "Wax keeps the water in.")),
    D(1, S(2, "o1", "Diya has written about the filling tissue of a potato. Which line is wrong?", ["Its cells are called parenchyma.", "They have thin walls and are alive.", "They are full of grains of starch.", "They are dead, so they can't sprout."], 3, "They are alive. A dead potato rots and doesn't sprout.",
      ["Two of the lines can't both be true.", "Compare lines 2 and 4.", "Does a potato sprout in spring?", "Yes: so its cells are alive, and line 4 is wrong."], "Line 4: parenchyma is a living tissue.")),
    D(1, N(1, "o4", "A leaf has 250 stomata on each square millimetre of its lower side. This side measures 20 cm². How many stomata are there, in all? (1 cm² = 100 mm²)", 500000, "", "250*20*100",
      ["How many square millimetres are 20 cm²?", "2000 mm².", "$250 \\times 2000$.", "500,000."], "$250 \\times 2000 = 500\\,000$ stomata on one leaf.")),
    D(1, X(3, "o1", "A cactus in the desert has a thick cuticle. Hydrilla, a plant that lives under water, has nearly none. Why would it be bad for each of them to have the skin of the other?",
      "The cactus would dry out. In the hot, dry air water would pass through a thin skin all day, and it rains very seldom. Hydrilla has no such trouble: there is water all round it. But it has to take carbon dioxide, oxygen and minerals out of the water, through its whole surface. A thick layer of wax would shut them out, and the plant would starve. So the same skin can be a help in one place and a harm in another.",
      ["Says that the cactus would lose too much water with a thin skin.", "Says that Hydrilla is in no danger of drying out.", "Says that Hydrilla takes up gases or minerals through its surface.", "Says that wax would stop them."],
      ["What is the greatest danger in a desert?", "To dry out.", "Does a plant under water have this danger?", "No. But what does it have to take in through its skin?"],
      "The cactus would dry out. Hydrilla takes gases and minerals through its whole surface, and wax would shut them out.")),
    D(1, N(3, "o4", "A tree has 200,000 leaves. Each gives off 0.5 mL of water an hour while the sun shines, 10 hours a day. How many full buckets of 15 litres is that in a day?", 66.7, "", "200000*0.5*10/1000/15",
      ["One leaf in a day: $0.5 \\times 10 = 5$ mL.", "All leaves: 1,000,000 mL.", "That is 1000 litres.", "$1000 \\div 15 = 67$ buckets."], "$200\\,000 \\times 5\\,\\text{mL} = 1000$ L, and $1000 \\div 15 = 67$ buckets. All of it has climbed through the wood."), ch=True),
    # ---- Day 2: the pipes ----
    D(2, LABEL(2, "o2", "Two kinds of pipes, cut lengthwise. Name the parts.", L_TUBES, TBP,
      ["On the left is the xylem, on the right the phloem.", "Which tube is wide and empty?", "On the right there is a row of long cells with holes between them, and small cells beside them.", "1 vessel, 2 fibre, 3 sieve tube, 4 sieve plate, 5 companion cell."], "1 vessel, 2 fibre, 3 sieve tube, 4 sieve plate, 5 companion cell.", extra=["root hair"])),
    D(2, N(1, "o4", "Red water climbs 18 cm in a stalk of celery in 45 minutes. How fast is that, in centimetres a minute?", 0.4, "cm/min", "18/45",
      ["Speed = height ÷ time.", "$18 \\div 45$.", "Less than one.", "0.4 cm a minute."], "$18 \\div 45 = 0.4$ cm a minute.")),
    D(2, C(2, "o2", "Why must the vessels of the xylem be dead to do their work?", [("Dead cells are stronger than living ones", "A wall is as strong with a living cell inside."), ("*A living cell would fill the pipe and block the water", "Yes: only an empty pipe lets much water through."), ("Living cells would drink the water", "They need very little of it."), ("Water would kill living cells in any case", "Every living cell is full of water.")],
      ["What is inside a living cell?", "Jelly, a nucleus, vacuoles.", "What would that do to water that wants to pass?", "It would be in its way."], "The pipe has to be empty.")),
    D(2, O(2, "o2", "Follow the water. Put the places in order.", ["Soil", "Root hair", "Xylem of the root", "Xylem of the stem", "Leaf", "Air"],
      ["Where does the water come from?", "From the soil. Which cells take it in?", "Root hairs. Then it reaches the pipes.", "Soil, root hair, xylem of root and stem, leaf, air."], "Soil, root hair, xylem of the root, xylem of the stem, leaf, air.")),
    D(2, C(2, "o2", "In spring a tree without leaves sends sugar from its trunk to its buds. In which tissue, and which way?", [("In the xylem, because up is always xylem", "Xylem mostly carries water and minerals."), ("*In the phloem, upwards this time", "Yes: phloem brings food wherever it is needed."), ("In the phloem, downwards as always", "The buds are at the top."), ("In the bark's outer side, like water on a wall", "That side is dead and dry.")],
      ["Which tissue carries food?", "Phloem.", "Where is the food needed in spring?", "At the top, in the buds. Can phloem carry it up?"], "Phloem carries food from where it is stored to where it is needed, so it can go up as well.")),
    ADV(2, X(3, "o2", "A greenfly pushes its thin beak into a stem and begins to drink sugar water. Scientists cut the fly off, and leave the beak in. For hours drops of sugar water come out of it by themselves. What does this tell you about the juice in the phloem? What would you expect if the beak were in the xylem on a sunny day?",
      "The beak has hit a sieve tube. The juice comes out by itself, so it must be under pressure, like water in a hose. The fly doesn't even have to suck. This fits the idea that food is pushed through the phloem. In the xylem it is the other way round. On a sunny day the leaves pull at the water, so there is less pressure inside than outside. No drop would come out. Air would even be sucked in through the beak.",
      ["Says that the beak is in the phloem, or in a sieve tube.", "Says that the juice is under pressure, because it comes out by itself.", "Says that in the xylem the water is pulled.", "Says that nothing would come out there, or air would go in."],
      ["Does anybody suck after the fly has gone?", "No, and still it flows.", "So what must there be inside the tube?", "Pressure. And what drives the water in the xylem: a push or a pull?"],
      "The phloem juice is under pressure. In the xylem the water is pulled, so nothing would come out, and air might go in.")),
    D(2, X(3, "o2", "People say: “Water can be sucked up only 10 m high.” Yet there are trees over 100 m tall. Show that both are true.",
      "A pump at the top takes the air out of a pipe. Then the pressure of the air outside pushes the water up. This pressure can hold up about 10 m of water, and no pump can make it larger. A tree doesn't work with air pressure. Its pipes are extremely narrow and completely full, without a bubble. Water molecules hold on to each other, and to the walls. So the water forms long threads, and when it leaves at the top, the whole thread is pulled up. If air gets in and the thread breaks, the pipe is lost, and the tree uses others.",
      ["Says that a pump uses the pressure of the air, which lifts only 10 m.", "Says that in a tree the water is pulled from above by the leaves.", "Says that water holds together, so the thread doesn't tear.", "Mentions narrow pipes, or that no air may get in."],
      ["What pushes the water up when a pump sucks?", "The air outside, and it has a limit.", "And what moves the water in a tree?", "The leaves pull. What has to hold, so that pulling works?"],
      "A pump relies on air pressure, which lifts 10 m. In a tree the leaves pull, and the thread of water holds together."), ch=True),
    # ---- Day 3: the model ----
    MODEL(N(1, "o4", "In the model choose 100 leaves, full sun and a whole stem. How many millilitres of water climb in an hour?", 200, "mL/h", "100*2",
      ["Set leaves to 100 and sunlight to 100%.", "Read the blue bar.", "Each leaf gives off 2 mL an hour.", "200 mL an hour."], "$100 \\times 2 = 200$ mL an hour.")),
    MODEL(C(2, "o2", "Take away a **ring of bark** in the model. What changes?", [("The water for the leaves stops, and the sugar goes on", "Look at the blue bar."), ("Both streams stop", "The blue bar hasn't changed."), ("*The sugar for the roots stops, and the water goes on", "Yes: the phloem is in the bark, the xylem in the wood."), ("Nothing, because bark is dead", "Read the orange bar.")],
      ["Compare the two bars before and after.", "Which of them falls to zero?", "The orange one.", "Sugar travels in the bark, and water in the wood."], "Without the inner bark no sugar reaches the roots. Water climbs as before.")),
    D(3, N(2, "o4", "Choose 200 leaves and a whole stem. Put the sunlight at 100% and then at 0%. How many times as much water climbs in full sun as in the dark?", 10, "", "400/40",
      ["Read the blue bar in full sun.", "400 mL an hour.", "And in the dark?", "40 mL an hour: $400 \\div 40 = 10$."], "$400 \\div 40 = 10$ times."), usesModel=True),
    D(3, C(2, "o4", "The graph shows how much water a sunflower takes up and how much it gives off during one day. What can you read from it?", [("It gives off the most water at midnight", "Look where the curves are low."), ("It takes up water only when it is dark", "The blue curve is high at noon."), ("*At noon it gives off more than it takes up", "Yes: in the evening it catches up."), ("Both are equal at every hour", "Between 10 and 16 o'clock one curve lies above the other.")],
      ["Which curve is higher at noon?", "The one for water given off.", "What happens to a plant that loses more than it gets?", "It wilts a little. When do the curves change places?"], "At noon more is given off than taken up. In the evening it is the other way round, and the plant recovers.", ), figure=PLOT((0, 24, "hour of the day", 4), (0, 60, "water (mL per hour)", 20), [dict(line=[[0, 4], [5, 4], [7, 12], [9, 30], [11, 48], [13, 54], [15, 47], [17, 28], [19, 10], [21, 4], [24, 4]], c=2, w=2.5, smooth=True), dict(line=[[0, 8], [5, 6], [7, 9], [9, 22], [11, 37], [13, 45], [15, 46], [17, 38], [19, 22], [21, 13], [24, 8]], c=1, w=2.5, smooth=True), dict(text="given off", at=[7.6, 49], c=2), dict(text="taken up", at=[20.4, 32], c=1)], "Water against the hour of the day. The water given off rises to 54 millilitres an hour at 13 o'clock. The water taken up rises more slowly, to 46 at 15 o'clock, and stays above the other curve in the evening.", w=350, h=230)),
    D(3, K(2, "o4", "A plant stands in a bag that leaves only its leaves free, in steady sunshine. Which graph shows its **mass** during the day?", "mass of pot and plant (up) against time (across)", ["falling-line", "rising-line", "flat", "hump"], "falling-line",
      "Yes: equal amounts of water leave every hour.", {"rising-line": "It would have to take something in. The sugar it makes weighs far less than the water it loses.", "flat": "Then no water would be given off.", "hump": "It can't first gain and then lose."},
      ["What leaves through the stomata?", "Water, and it has mass.", "In steady sun, is it the same amount every hour?", "Yes: so the mass falls in a straight line."], "Steady loss of water: a straight line that falls.")),
    ADV(3, N(3, "o4", "In the model a tree with 200 leaves stands in full sun. The bark carries 4 g of sugar an hour to the roots. Each leaf makes 0.05 g an hour. What share of all the sugar made reaches the roots, in per cent?", 40, "%", "4/(200*0.05)*100",
      ["How much do all leaves make in an hour?", "$200 \\times 0.05 = 10$ g.", "How much of it goes down?", "$4 \\div 10 = 0.4$: 40%."], "$4 \\div 10 = 40$%. The leaves use some themselves, and some goes to buds and fruits.")),
    D(3, X(3, "o2", "In the model the leaves stay green after a ring of bark is cut out, and they wilt within hours if the wood is cut. In real life a ringed tree often dies only after one or two years. Explain the order of events in both cases.",
      "If the wood is cut, the leaves get no water. In the sun they lose what they have within hours, close their pores and wilt. If the ring of bark is cut out, the water goes on climbing, so the leaves stay green and make sugar. But the sugar can't reach the roots. They live on what they have stored for a while, often for a whole season or longer. When the stores are used up, the roots die. Then they can take up no more water, and only now the leaves wilt, too. So the tree dies of hunger at its lower end.",
      ["Cut wood: no water, so the leaves wilt within hours.", "Ring of bark: water still climbs, so the leaves stay green.", "The roots get no sugar and live on their stores.", "When the roots die, no water comes up, and the whole tree dies."],
      ["What do the leaves miss in each case?", "Water, or nothing at first.", "And what do the roots miss in the second case?", "Sugar. How long can they live on their stores?"],
      "No wood: no water, and wilting within hours. No bark: the roots starve slowly, and when they die, the water stops, too."), ch=True, usesModel=True),
    # ---- Day 4: the investigation ----
    D(4, DATA(2, "o4", "Use your own table. Plot the height of the colour against the time, and draw the best straight line. How fast did the water climb, in centimetres a minute?", "slope", 0, 1, 0.3, "cm/min",
      ["Time goes across, height goes up.", "Take two points on the line, far from each other.", "Rise ÷ run: centimetres ÷ minutes.", "The gradient is {value} cm a minute."], "The gradient is {value} cm a minute.", tol=0.1)),
    D(4, C(2, "o3", "You cut the coloured stalk across. The colour isn't everywhere, but only in a row of small dots. What are the dots?", [("Holes that the ink has burned into the stalk", "Food colour burns nothing."), ("*The xylem of the bundles, cut across", "Yes: the water climbs only in these pipes."), ("Parenchyma that has stored the colour", "Filling tissue lies between the dots."), ("The phloem, which carries sugar", "Water climbs in the other kind of pipe.")],
      ["What do pipes look like when you cut them across?", "Like small circles or dots.", "Which pipes carry water upwards?", "The xylem."], "Each dot is the xylem of one bundle.")),
    TOOL(C(2, "o4", "To find the height of the colour you have to cut a stalk open, so each stalk gives only one value. How do you plan the experiment?", [("Cut one stalk and guess the other values", "Guessed values are worth nothing."), ("Use one stalk, and put it back into the ink after the cut", "A cut stalk no longer carries the water in the same way."), ("*Put five equal stalks in at once, and take one out every ten minutes", "Yes: equal stalks, equal start, and five values."), ("Put five stalks in, one after another, on five days", "Warmth and light would differ from day to day.")],
      ["How many values do you need for a line?", "At least four or five.", "How do you get them, if each costs one stalk?", "Five stalks. And what has to be equal for all of them?"], "Five equal stalks start together, and every ten minutes one is taken out.")),
    D(4, X(2, "o4", "Your friend does the same experiment, but she has pulled all the leaves off her stalks. Her colour climbs much more slowly. What does this show? What else could be the reason?",
      "It shows that the leaves pull the water up. Without them little water leaves at the top, so little follows from below. This fits with what the chapter says. But the two experiments may differ in other things, too. Her room may have been cooler or darker, her stalks older, or the cut ends may have been squeezed or dried out, so that air got into the tubes. To be sure, one should put stalks with and without leaves into the same glass at the same time.",
      ["Says that leaves pull the water, because it leaves through them.", "Says that without leaves little water follows.", "Names another possible reason: warmth, light, age, or air in the tubes.", "Suggests comparing both at the same time under the same conditions."],
      ["Where does the water leave the stalk?", "Through the leaves.", "What follows when they are gone?", "A weaker pull. But were all other things equal?"],
      "The leaves pull. But to be sure, both kinds of stalks have to stand in one glass at the same time.")),
    ADV(4, M("A gardener measures how much water four equal branches take up in an hour. Some of their leaves are covered with grease, which closes the stomata.",
      [C(2, "o1", "What do the results say about the stomata of this plant?", [("They are all on the upper side", "Grease on the upper side hardly matters."), ("*Most of them are on the lower side", "Yes: closing the lower side stops nearly everything."), ("They are equally many on both sides", "Then B and C would be equal.")],
         ["Compare B and C with A.", "Which side matters more?", "The lower one: 12 falls to 2.", "So most of the pores are there."], "Grease below stops most of the water: most stomata are on the lower side."),
       N(3, "o4", "What share of the water leaves through the lower side, in per cent? Use A and C.", 83.3, "%", "(12-2)/12*100",
         ["How much goes missing when the lower side is closed?", "$12 - 2 = 10$ mL.", "Divide by the whole.", "$10 \\div 12 = 83$%."], "$(12 - 2) \\div 12 = 83$%.")],
      table=TABLE(["Branch", "Grease on the leaves", "Water (mL an hour)"], [["A", "none", "12"], ["B", "upper side", "11"], ["C", "lower side", "2"], ["D", "both sides", "1"]]))),
    D(4, C(1, "o1", "Which part of a plant gives strong, tough threads for mats and ropes?", [("Parenchyma of a potato", "It is soft and crumbles."), ("Epidermis of an onion", "It is thin and tears."), ("*Sclerenchyma of a coconut husk", "Yes: long dead cells with thick walls."), ("Phloem from the bark of a young shoot", "Its tubes are soft and alive.")],
      ["A rope has to be strong and must not rot quickly.", "Which cells have thick walls with lignin?", "Sclerenchyma.", "It is in the husk of a coconut, in jute and in hemp."], "Fibres of sclerenchyma, as in the husk of a coconut.")),
    D(4, X(3, "o3", "You are given a slice of a young stem and a slice of a young root, both without names. In the stem the bundles stand in a circle. In the root the xylem forms a star in the middle, with phloem between its arms. Explain how each pattern fits the forces that act on a stem and on a root.",
      "The wind bends a stem to all sides. When it bends, one side is stretched and the other pressed, and the middle hardly feels anything. So strong tissue is of most use near the outside, like the steel in a pillar or the wall of a pipe. The bundles with their fibres stand just there. A root isn't bent but pulled, like a rope, when the wind shakes the plant. For a rope it is best to have the strong threads together in the middle. There the xylem lies. And outside the root has room for the tissue that takes up water.",
      ["Says that a stem is bent, by wind or its own weight.", "Says that strong tissue near the outside resists bending.", "Says that a root is pulled.", "Says that a strong core in the middle fits pulling, as in a rope."],
      ["What does the wind do to a stem?", "It bends it. Where is the strain greatest?", "Near the outside.", "And what happens to a root when the plant is shaken? It is pulled."],
      "A stem is bent, so its strength stands near the outside. A root is pulled, so its strength lies in the middle."), ch=True)],
  exit=[
    C(1, "o1", "Which tissue is made of dead cells with very thick walls?", [("Parenchyma", "Thin walls, alive."), ("Collenchyma", "Thick corners, alive."), ("*Sclerenchyma", "Yes."), ("Epidermis", "Flat living cells with wax on them.")],
      ["Which of them is hard, like a nutshell?", "One with lignin in its walls.", "Most of its cells are dead.", "Sclerenchyma."], "Sclerenchyma: thick walls with lignin, mostly dead."),
    LABEL(2, "o3", "Somebody has labelled this slice of a stem. Two of the names have been mixed up. Which two?", L_STEM, SPN,
      ["Where are the wide, empty tubes?", "On the inner side of each bundle: they carry water.", "And the part towards the outside?", "2 and 3 have been mixed up."], "2 is the phloem and 3 the xylem: these two were mixed up.", ask="wrong", given=["epidermis", "xylem", "phloem", "parenchyma"]),
    C(2, "o2", "What moves water to the top of a tall tree?", [("A pump in the roots", "Roots push only a little."), ("Living cells that lift it from one to the next", "The pipes are dead and empty."), ("*The pull of the leaves, which give off water", "Yes: the thread of water is pulled up."), ("The pressure of the soil on the roots", "The soil doesn't press water up.")],
      ["Where does most of the water go in the end?", "Out of the leaves.", "What happens to the thread of water behind it?", "It is pulled up."], "Water leaves the leaves and pulls the rest after it."),
    N(2, "o4", "Colour climbs 21 cm in a stalk in 70 minutes. How fast is this, in centimetres a minute?", 0.3, "cm/min", "21/70",
      ["Height ÷ time.", "$21 \\div 70$.", "0.3.", "0.3 cm a minute."], "$21 \\div 70 = 0.3$ cm a minute."),
    X(2, "o2", "Compare xylem and phloem. What do they carry, which way, and what are their tubes like?",
      "The xylem carries water and minerals from the roots up to the leaves. Its tubes are dead and empty, with strong walls. The phloem carries food, mainly sugar, from the leaves to all parts that need it, so it can go down or up. Its sieve tubes are alive, have holes in the walls between the cells, and are looked after by companion cells. Water is pulled through the xylem, and food is pushed through the phloem.",
      ["Xylem: water and minerals, upwards.", "Phloem: food or sugar, to wherever it is needed.", "Xylem tubes are dead and empty.", "Phloem tubes are alive, with sieves or companion cells."],
      ["Which of them is the wood?", "The xylem, with water.", "Which one lies in the inner bark?", "The phloem, with food. Which tubes are alive?"],
      "Xylem: water and minerals, up, dead empty tubes. Phloem: food, to where it is needed, living tubes with sieves.")],
  prediction=PRED("cut", "A young tree with 120 leaves stands in the sun. Its stem is whole. **1.8 g** of sugar reach the roots every hour.",
      "No sugar reaches the roots any more. It travels in the inner side of the bark, the phloem, and that is gone. The water doesn't notice anything: it climbs in the wood, the xylem. So the leaves stay green, and the tree looks healthy for a long time. But its roots are starving, and in the end the whole tree dies.",
      "On the left is the tree with its two streams: blue drops of water climb in the wood, and orange sugar goes down in the inner bark. On the right is a slice through the stem. The two bars say how much water climbs and how much sugar reaches the roots.",
      frm=0, to=1, set={"sun": 80, "leaves": 120}, question="Now **a ring of bark** is cut out all round the stem. What happens to the sugar that reaches the roots?", caption="Without a ring of bark: how much sugar reaches the roots?"),
  inv=INV("How fast does water climb in a stalk?",
      "Time in the coloured water: 10, 20, 30, 40 and 50 minutes", "Height that the colour has reached",
      ["Stalks of one kind and thickness, all with leaves", "The same coloured water, 3 cm deep", "The same warm, bright place"],
      ["Take five fresh stalks with leaves, all about equally thick: celery, spring onion, balsam or coriander. White flowers on long stems will do, too.", "Mix a lot of food colour or ink into a glass of water, until it is dark.", "Cut 1 cm off the lower end of each stalk under water, and put all five into the glass at once. Start the clock.", "After 10 minutes take out one stalk. Rinse it, and cut it across every centimetre, from the top down, until you find coloured dots. Measure this height from the lower end.", "Do the same with the next stalk after 20 minutes, and so on.", "Plot the height against the time."],
      "An adult helps with the knife: cut away from your fingers. Ink and food colour stain clothes. Don't eat the stalks.",
      [("Time", "min"), ("Height of the colour", "cm")],
      "Do your points lie on a straight line? Its gradient is the speed of the water. Look at the cut end with a magnifying glass: where are the coloured dots?"),
  sample=[[10, 3], [20, 6.5], [30, 9], [40, 12.5], [50, 15]],
  vocab=[("Epidermis", "The skin of a plant, one layer of cells."), ("Stoma (plural stomata)", "A pore in the skin of a leaf, between two curved cells."), ("Parenchyma", "Living filling tissue with thin walls. It stores food."), ("Collenchyma", "Living tissue with thick corners. It holds and bends."),
         ("Sclerenchyma", "Hard tissue with thick walls, mostly dead."), ("Xylem", "The wood: it carries water and minerals up."), ("Phloem", "The inner bark: it carries food."), ("Transpiration", "The loss of water vapour from the leaves.")],
  judge=J("In a dry spring a gardener plants a young tree. It has a lot of leaves and only a small clump of roots. He wonders whether he should cut off some of the leaves.",
      "Aman: “No! The leaves make the food. The more leaves, the faster the roots will grow.”",
      "Zoya: “Yes. The leaves pull more water than these few roots can bring. Without some of them the tree loses less.”",
      "b", "Zoya is right for the first weeks. Each leaf gives off water, and the small roots can't keep up, so the tree would wilt, close its pores and make no food at all. Later, when the roots have grown, Aman's leaves are welcome."),
  puzzle=("In many villages stands an old tree whose trunk is hollow. A child can stand inside. Rot has eaten all the wood in the middle, and yet the tree is green and bears fruit every year. Another tree is healthy, but a goat has eaten its bark in a narrow ring all round. It is dead after two years. Why does one survive such a huge hole, and the other die of a scratch?",
      "A trunk isn't alive all through. The wood in the middle is the oldest. Its pipes were closed long ago, and it only helps to hold the tree up. The water climbs in the youngest rings, on the outside. So rot in the middle costs the tree some strength, but no water, and a hollow pipe is nearly as stiff as a full pillar. Food travels in a layer not much thicker than a coin, just under the outer bark. Here, too, lies the growing ring that makes new wood and new bark. The goat took both of them, all round. So not the size of a wound decides, but which tissue it cuts through. That is why gardeners wrap young trunks, and why a narrow bridge of bark over the wound can save a tree."),
  additional=None,
  toolkit=("Planning an investigation", "Sometimes measuring destroys the thing that you measure: a stalk that you cut open, a match that you burn, an egg that you crack. Then you can't follow one thing through time. The way out is to take **many equal ones**, start them **all together**, and take out **one after another**. Each gives one point of the graph. So choose them as equal as you can, and mix them before you begin, so that the best ones don't all come at the end."))

set_topics(C6, {"o1": "bio.plant-tissues", "o2": "bio.xylem-phloem", "o3": "bio.plant-tissues", "o4": "bio.xylem-phloem"})
