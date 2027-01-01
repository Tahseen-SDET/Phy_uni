"""Grade 9 Biology, C4 How cells divide (NCERT Class 9 Ch 2 and 11; CBSE Science Advanced Ch 9; ICSE 10 Cell division; IGCSE 17.2 and
17.3). Two concepts: mitosis, one cell becomes two equal ones; meiosis, half the number for eggs and sperm.
Facts: people have 46 chromosomes, onion 16, pea 14, potato 48, mango 40, dog 78; 23 pairs can be dealt out in 2^23 = 8,388,608 ways; in a
growing root tip about one cell in ten is seen dividing. An onion's roots grow about 5 to 10 mm a day. Written with NCERT's Chapters 2 and 11
(Exploration, 2026-27) at hand."""
from lib import *
from draw import P, ar, box, circ, dim, dot, gl, ic, ln, set_topics, tx
from bio import *

LARGER = "You grow because your cells get larger and larger."
HALVES = "When a cell divides, each new cell gets half of the chromosomes."
BADONLY = "Cells should never stop dividing: the more, the better."

# ---------- pictures ----------
SKIN_, SKINE_ = ACYT, ACYTE
def cellm(x, y, r, items, ry=None): return [blob(oval(x, y, r, ry or r, 0, 14), SKIN_, SKINE_, 2.2)] + items
def set4(x, y, twin=False, k=1.0, spread=1.0):
    """Two pairs: a long and a short one, from the mother (pink) and from the father (blue)."""
    return [z for c, l, a, b, rot in ((MUM, 12, -13, 9, 12), (DAD, 12, 11, -8, -16), (MUM, 7, 13, 13, 30), (DAD, 7, -12, -13, -24)) for z in chromosome(x + a * k * spread, y + b * k * spread, l * k, c, twin, rot, 4.2 * k)]
def coil():
    it = [blob(oval(64, 92, 46, 42, 0, 14), NUC, NUCE, 2.6), *[thread(64 + a, 92 + b, 17, c, r, 2) for a, b, c, r in ((-18, 8, MUM, 20), (14, 14, DAD, -35), (-6, -16, DAD, 80), (20, -12, MUM, 10))], ar(122, 92, 154, 92, 5, 2.4)]
    it += chromosome(196, 92, 36, MUM, True, 0, 13) + [ar(240, 92, 272, 92, 5, 2.4)]
    hel = lambda ph, c: blob([(290 + i * 11, 92 + 13 * ((1, .55, -.3, -.95, -.95, -.3, .55, 1)[(i + ph) % 8])) for i in range(9)], edge=c, w=3.4, open=True)
    it += [*[blob([(290 + i * 11, 92 + 13 * (1, .55, -.3, -.95, -.95, -.3, .55, 1)[i % 8]), (290 + i * 11, 92 + 13 * (1, .55, -.3, -.95, -.95, -.3, .55, 1)[(i + 4) % 8])], edge='#9a8f6a', w=1.6, open=True) for i in range(9)], hel(0, MUM), hel(4, '#8b5bbd')]
    return P(168, it + [tx('in the nucleus:', 64, 28), tx('46 long threads', 64, 11), tx('wound up before', 196, 28), tx('it divides: a chromosome', 196, 11), tx('the thread is DNA', 334, 28), tx('with all the genes', 334, 11)],
             "On the left a nucleus with long thin threads. In the middle one thread, copied and wound up tightly: a chromosome in the shape of an X. On the right a piece of the thread, very much enlarged: the twisted ladder of DNA.", W=400)
COIL = coil()
def mit(n, x, y):
    if n == 1: return cellm(x, y, 34, set4(x, y, True, .78, 1.45))
    if n == 2: return cellm(x, y, 34, [z for i, (c, l) in enumerate(((MUM, 9), (DAD, 9), (MUM, 5), (DAD, 5))) for z in chromosome(x, y + 21 - (0, 15, 27, 37)[i] * 1.12, l * .78, c, True, 90, 3.4)] + [ln([[x - 27, y], [x - 5, y + 12]], 4, .9), ln([[x - 27, y], [x - 5, y - 10]], 4, .9), ln([[x + 27, y], [x + 5, y + 12]], 4, .9), ln([[x + 27, y], [x + 5, y - 10]], 4, .9)])
    if n == 3: return cellm(x, y, 38, [z for s in (-1, 1) for i, (c, l) in enumerate(((MUM, 9), (DAD, 9), (MUM, 5), (DAD, 5))) for z in chromosome(x + s * (18 - (i % 2) * 2), y + 20 - i * 13, l * .78, c, False, 90 - s * 24 * (1 if i < 2 else -1) * (0 if i in (1, 2) else 1), 3.4)], 33)
    return [waist(x, y, 20, 24, 27, .92)] + [z for s in (-1, 1) for z in set4(x + s * 22, y, False, .62)]
def mitosis():
    X = [42, 128, 218, 322]; it = [z for i in range(4) for z in mit(i + 1, X[i], 92)]
    it += [ar(79, 92, 91, 92, 5, 2), ar(165, 92, 177, 92, 5, 2), ar(259, 92, 272, 92, 5, 2)]
    for x, a, b in zip(X, ('1 copied', '2 lined up', '3 parted', '4 two cells'), ('4 in all', 'in the middle', 'pulled apart', '4 in each')): it += [tx(a, x, 34), tx(b, x, 16, 1)]
    return P(140, it, "Mitosis in four pictures, for a cell with four chromosomes: two from the mother, in pink, and two from the father, in blue. First each is copied. Then all line up in the middle. Then the two copies of each are pulled apart. At last there are two cells with four chromosomes each.", W=372)
MIT = mitosis()
def pairs2(x, y, k=1.0): return [z for c, l, a, b in ((MUM, 11, -6, 11), (DAD, 11, 6, 11), (MUM, 6.5, -5, -14), (DAD, 6.5, 5, -14)) for z in chromosome(x + a * k * 1.25, y + b * k, l * k, c, True, 0, 3.4 * k)]
def meiosis():
    it = cellm(40, 104, 34, pairs2(40, 104)) + [ar(80, 104, 98, 104, 5, 2)]
    it += cellm(134, 142, 26, chromosome(127, 144, 11, MUM, True, 8, 3.4) + chromosome(144, 138, 6.5, DAD, True, -14, 3.4)) + cellm(134, 66, 26, chromosome(127, 64, 11, DAD, True, 8, 3.4) + chromosome(144, 70, 6.5, MUM, True, -14, 3.4)) + [ar(166, 142, 184, 142, 5, 2), ar(166, 66, 184, 66, 5, 2)]
    for y, a, b in ((162, MUM, DAD), (123, MUM, DAD), (85, DAD, MUM), (46, DAD, MUM)): it += cellm(214, y, 20, chromosome(208, y, 9.5, a, False, 8, 3.4) + chromosome(221, y - 2, 5.5, b, False, -10, 3.4), 17.5)
    return P(184, it + [tx('partners', 40, 54), tx('side by side', 40, 37), tx('1st division:', 134, 22), tx('partners part', 134, 6), tx('2nd:', 214, 12), tx('copies part', 214, -4), tx('egg or sperm cells,', 246, 110, None, 'start'), tx('2 chromosomes each:', 246, 93, 1, 'start'), tx('half the number', 246, 76, 1, 'start')],
             "Meiosis for a cell with four chromosomes. First the copied chromosomes lie side by side with their partners. In the first division the partners part, and there are two cells. In the second division the copies part. In the end there are four cells with two chromosomes each, half the number.", W=390)
MEI = meiosis()
def circle():
    it = [*cellm(50, 138, 22, []), *cellm(50, 54, 22, []), blob(oval(156, 138, 18, 18, 0, 12), SKIN_, MUM, 2.4), blob(oval(150, 54, 9, 7, 0, 9), '#dfe7ff', DAD, 2.2), blob([(159, 54), (168, 58), (176, 51), (184, 55)], edge=DAD, w=2, open=True), ar(78, 138, 132, 138, 2, 2.4), ar(78, 54, 134, 54, 2, 2.4), ar(178, 130, 210, 110, 5, 2.4), ar(188, 62, 210, 84, 5, 2.4), *cellm(238, 97, 22, []), ar(264, 97, 312, 97, 3, 2.4)]
    it += [z for a, b in ((-12, 11), (12, 11), (-12, -11), (12, -11), (0, 0)) for z in cellm(346 + a * 1.25, 97 + b * 1.15, 11, [dot(346 + a * 1.25, 97 + b * 1.15, 4, 2.6)])]
    return P(190, it + [tx('46', 50, 133), tx('46', 50, 49), tx('23', 156, 133), tx('23', 168, 30), tx('46', 238, 92), tx('mother', 50, 168), tx('father', 50, 12), tx('egg', 156, 168), tx('sperm', 156, 12), tx('meiosis', 106, 146, 2), tx('meiosis', 106, 62, 2), tx('fertilised egg', 238, 58), tx('mitosis', 287, 105, 3), tx('all your cells: 46', 346, 48)],
             "The number of chromosomes through a human life. Mother and father have 46 in each cell. By meiosis they make an egg and sperm with 23. Together they make 46 again in the fertilised egg. By mitosis it becomes all the cells of the child, with 46 each.", W=410)
CIRC = circle()
def dish(x, heap):
    it = [blob(roundbox(x - 66, 43, 132, 40, 7), GLASS, None), ln([[x - 67, 84], [x - 67, 42], [x + 67, 42], [x + 67, 84]], 1, 2.6)]; f, e, n = ('#f3b6a2', '#a33a2a', '#7a2230') if heap else (SKIN_, SKINE_, NUCE)
    pts = [(x - 50 + i * 20, 54) for i in range(6)] + ([(x - 32 + i * 16, 69) for i in range(5)] + [(x - 20 + i * 15, 83) for i in range(4)] + [(x - 8 + i * 15, 96) for i in range(2)] if heap else [])
    return it + [z for i, (a, b) in enumerate(pts) for z in (blob(oval(a, b, 10.4, 7.4, 0, 9, .12 if heap else .03, i + 1), f, e, 1.6), blob(oval(a, b, 3.4, 2.8, 0, 6), n))]
STOP = P(124, dish(80, False) + dish(238, True) + [tx('healthy: they touch', 80, 20), tx('and stop', 80, 4), tx('cancer: they go on', 238, 20), tx('and pile up', 238, 4)], "Two dishes with cells, seen from the side. On the left healthy cells form one flat layer and have stopped dividing. On the right cancer cells have gone on dividing and lie in a heap.", W=320)
def rootcells(words=False):
    """Five cells of an onion's root tip, as they look under the microscope."""
    X = [40, 108, 176, 244, 312]; it = []
    for i, x in enumerate(X):
        it.append(blob(roundbox(x - 32, 44, 64, 92, 8), '#fdf0f6', STAINE, 2.2)); c = '#8e2a5c'
        if i == 0: it += [blob(oval(x, 90, 18, 18, 0, 12), '#eec3da', '#8e2a5c', 2), blob(oval(x + 5, 94, 4.5, 4.5, 0, 7), '#8e2a5c')]
        if i == 1: it += [blob(turn([(-9, -4), (-3, 3), (3, -3), (9, 4)], x + a, 90 + b, r), edge=c, w=3.6, open=True) for a, b, r in ((-9, 12, 30), (9, 11, 110), (-10, -3, 80), (8, -3, 10), (0, -14, 150), (0, 3, 60))]
        if i == 2: it += [blob([(x + a - 5, 90 + s * 13), (x + a - 1, 90 + s * 3), (x + a + 4, 90 + s * 12)], edge=c, w=3.4, open=True) for a in (-19, -6, 7, 20) for s in (1, -1)]
        if i == 3: it += [blob([(x + a - 5, 90 + s * 13), (x + a, 90 + s * 24), (x + a + 5, 90 + s * 13)], edge=c, w=3.4, open=True) for s in (1, -1) for a in (-15, -5, 5, 15)]
        if i == 4: it += [blob(oval(x, 90 + s * 24, 14, 9, 0, 10, .08), '#d98ab0', c, 2) for s in (1, -1)] + [blob([(x - 30, 90), (x, 90), (x + 30, 90)], edge=STAINE, w=2.4, open=True)]
    return it
L_ROOT = P(168, rootcells(), "Five cells from the tip of an onion root under the microscope, each with a number.", W=352)
RPIN = [('not dividing', (40, 20), (40, 80), 'a whole round nucleus with a smooth edge', 'Most cells in a photo look like this one.', ['resting', 'no division']), ('threads wind up', (108, 20), (108, 82), 'short thick threads, lying in a tangle', 'The nucleus has lost its edge.', ['chromosomes appear', 'coiling up']), ('lined up', (176, 20), (176, 84), 'all in one row across the middle', 'Now they are ready to be parted.', ['in the middle', 'line up']),
        ('copies part', (244, 20), (244, 74), 'two groups of V shapes, moving up and down', 'Each V is pulled at its middle.', ['parting', 'pulled apart']), ('two new nuclei', (312, 20), (312, 74), 'two small nuclei and a new wall between them', 'Soon there are two cells.', ['two nuclei', 'two cells'])]

C4 = pack2("C4", year="bio-g9", sim="divide", covers=["bio.mitosis", "bio.meiosis"], prereq=["bio.cell-theory", "bio.cell-types"], focus="how one cell becomes two equal ones, and how eggs and sperm get half",
  outcomes=["I can describe how a cell divides by mitosis, and say what it is good for.",
            "I can explain why eggs and sperm are made by meiosis, with half the number of chromosomes.",
            "I can work out numbers of cells and of chromosomes after divisions.",
            "I can say what happens when division goes wrong or doesn't stop, and how people use dividing cells."],
  hook="You cut your finger. A week later the gap has closed, and after a month you can hardly find the place. New skin has grown where there was none. It is skin, and not bone or hair, and even the fine lines of your fingerprint are back. Where did the new cells come from? And how did they know what to become?",
  reveal="They came from the skin cells at the edge of the cut. Each of them split in two, and the new ones split again, until they touched and the gap was full. Before a cell splits, it copies its whole DNA, all 46 threads of it, and gives each half one complete set. So every new cell carries the same plan as the old one, and lives among skin cells that tell it to stay skin. This kind of division is called mitosis. You began as one single cell, and nearly everything else in you was made in this way. But there is one job for which it would be quite wrong.",
  core="Your cells carry their DNA in **46 chromosomes**, 23 from your mother and 23 from your father. Before a cell divides, it copies them all. In **mitosis** the copies are shared out, and **two cells with 46** each arise, both like the first. This is how you grow and heal. In **meiosis** the cell divides twice, and **four cells with 23** each arise, all different. These are the eggs and the sperm. An egg and a sperm together make 46 again.",
  chapter=[
    SEC("Threads in the nucleus",
        "The DNA in a nucleus is not one single thread. In people there are 46 of them, in an onion 16, in a mango tree 40. Each one is a **chromosome**. It carries hundreds of **genes**, the instructions for building proteins. Most of the time the threads are long, thin and impossible to see. Before a cell divides they wind up tightly, and then a microscope shows them as little rods. In Kolkata Arun Kumar Sharma found ways to make the chromosomes of plants clear enough to count. Botanists in many countries took over his methods.\n\nThey come in **pairs**: one partner from the mother, one from the father.",
        figure=COIL),
    SEC("Mitosis: two cells like the first",
        "First every chromosome is **copied**. The two copies hold together in the middle, like an X. Then the chromosomes **line up** in the middle of the cell. Thin fibres take hold of them and **pull the copies apart**, one to each side. At last the cell itself is pinched in two. A plant cell, with its stiff wall, builds a new wall across instead.\n\nEach new cell has all the chromosomes of the old one. Mitosis is for **growing**, for **healing** and for replacing worn cells. The outer layer of your skin is new about every four weeks.",
        figure=MIT),
    SEC("Meiosis: half for the next generation",
        "If an egg and a sperm had 46 chromosomes each, their child would have 92, and its children 184. So they need half. In **meiosis** a cell copies its chromosomes once and then divides **twice**. First the partners of each pair part, then the copies. **Four cells** with half the number arise.\n\nThis happens only in ovaries and testes, and in the ovaries and anthers of flowers. Which partner goes to which side is left to chance. So no two eggs are alike, and brothers and sisters differ.",
        figure=MEI),
    SEC("Once round",
        "Egg and sperm join, and the number is whole again. From then on mitosis takes over.",
        figure=CIRC),
    SEC("When it goes wrong",
        "Healthy cells know when to stop. In a dish they divide until they **touch** each other. Cells that have lost this brake go on and on. They form a lump, a **tumour**. If its cells also wander into other parts of the body, it is **cancer**.\n\nIn meiosis a pair may fail to part. Then an egg has 24 chromosomes, and the child 47. This is how Down syndrome comes about.",
        figure=STOP,
        after="Division is useful outside the body, too. In a dish with warm, clean food, cells from a human or a plant go on dividing: a **cell culture**. People test medicines on them, and grow new skin for burns.")],
  points=["Chromosomes are threads of DNA with genes. People have 46, in 23 pairs.",
          "Mitosis: copied once, divided once. Two cells, full number, all alike. For growth and healing.",
          "Meiosis: copied once, divided twice. Four cells, half the number, all different. For eggs and sperm.",
          "Egg and sperm together make the full number again.",
          "Cells that don't stop dividing form a tumour."],
  eqs=[("N = 2^n", "One cell has become $N$ cells after $n$ rounds of mitosis."),
       ("23 + 23 = 46", "Egg and sperm, and the first cell of a child.")],
  mis=[(LARGER, "A child's cells are about as large as an adult's. You grow because you get more of them. A large cell would starve: its surface couldn't feed so much inside."),
       (HALVES, "Then after a few divisions nothing would be left. In mitosis every chromosome is copied first, so each new cell gets a complete set. Only eggs and sperm get half."),
       (BADONLY, "Healthy tissue needs a brake. Cells stop when they touch, and old or damaged ones take themselves apart. Without the brake they form a tumour.")],
  worked=[
    WX("From one to many", "A fertilised egg divides once a day at first. How many cells are there after 5 days? After how many days are there more than 1000?",
       [STEP("plan", "Every round doubles the number. So multiply by 2 for each day."),
        STEP("solve", "$2 \\times 2 \\times 2 \\times 2 \\times 2 = 2^5 = 32$ cells."),
        STEP("solve", "Go on doubling: 64, 128, 256, 512, 1024. That is day 10."),
        STEP("check", "Ten doublings make about a thousand. Twenty make about a million. That is a handy rule.")],
       "32 cells; more than 1000 after 10 days", slip="Counting 2 × 5 = 10. Every cell divides, not only the first one.",
       figure=P(128, [z for i, pts in enumerate([[(0, 0)], [(0, 17), (0, -17)], [(-12, 13), (12, 13), (-12, -13), (12, -13)], [(-12, 36), (12, 36), (-12, 12), (12, 12), (-12, -12), (12, -12), (-12, -36), (12, -36)]]) for a, b in pts for z in cellm(40 + i * 92 + a, 72 + b, (17, 15, 11.5, 11.5)[i], [blob(oval(40 + i * 92 + a, 72 + b, 4, 4, 0, 7), NUCE)])] + [ar(68 + i * 92, 72, 98 + i * 92, 72, 5, 2.2) for i in range(3)] + [tx(t, 40 + i * 92, 6) for i, t in enumerate(('start', 'day 1', 'day 2', 'day 3'))],
                "One cell at the start, two after one day, four after two days, eight after three days. Every cell divides each time.", W=360)),
    WX("Counting chromosomes", "A cell in a dog's skin has 78 chromosomes. How many has a new skin cell, a sperm cell, and a fertilised egg?",
       [STEP("plan", "Ask of each cell: was it made by mitosis, by meiosis, or by joining?"),
        STEP("solve", "New skin cell: mitosis, so the same number: 78."),
        STEP("solve", "Sperm cell: meiosis, so half: 39."),
        STEP("solve", "Fertilised egg: egg and sperm join: $39 + 39 = 78$."),
        STEP("check", "The number comes back in every generation. So all dogs have 78.")],
       "78, 39 and 78", slip="Halving for the skin cell too. Copying comes first, so mitosis keeps the number."),
    WX("Which division?", "Say which kind of division is at work: (a) a lizard grows a new tail, (b) pollen is made in an anther, (c) a potato sends out a shoot, (d) the lining of your gut is renewed.",
       [STEP("plan", "Are cells for a new generation being made, which will join with others? Then it is meiosis. In all other cases it is mitosis."),
        STEP("solve", "(a) Repair of the body: mitosis."),
        STEP("solve", "(b) Pollen carries the plant's male cells: meiosis."),
        STEP("solve", "(c) A shoot of the same plant: mitosis. The new plant is a copy of the old one."),
        STEP("solve", "(d) Worn cells are replaced: mitosis."),
        STEP("check", "Only one in four is meiosis. That is typical: a body needs it in one place only.")],
       "Only (b) is meiosis"),
    WX("How long does it take?", "In a photo of an onion's root tip you count 200 cells. 18 of them are dividing. A cell of this root goes through its whole life, from one division to the next, in 20 hours. About how long does the dividing itself take?",
       [STEP("plan", "If a cell spends a tenth of its life dividing, then about a tenth of the cells are caught at it. So compare the shares."),
        STEP("solve", "Share: $18 \\div 200 = 0.09$, which is 9%."),
        STEP("solve", "$0.09 \\times 20 = 1.8$ hours."),
        STEP("check", "For most of its life a cell doesn't divide. It grows, works and copies its DNA. So a small share is what we expect.")],
       "About 1.8 hours",
       your_turn=(1, N(2, "o3", "Of 200 cells 18 are dividing. What share is this, in per cent?", 9, "%", "18/200*100",
           ["Divide the part by the whole.", "$18 \\div 200 = 0.09$.", "Change it to per cent.", "9%."], "$18 \\div 200 = 0.09 = 9$%.")))],
  problems=[
    # ---- Day 1: mitosis ----
    D(1, O(1, "o1", "Put the steps of mitosis in order.", ["Every chromosome is copied", "The chromosomes line up in the middle", "The copies are pulled apart", "The cell is pinched in two"],
      ["What must happen first, so that there is enough for two?", "Copying. Then they gather in one place.", "From the middle they are pulled to the two sides.", "Copied, lined up, parted, two cells."], "Copied, lined up, parted, two cells.")),
    D(1, N(1, "o3", "A cell of an onion has 16 chromosomes. It divides by mitosis. How many chromosomes has each new cell?", 16, "", "16",
      ["Are the chromosomes only shared out, or is something done first?", "They are copied first: 32 single threads.", "These are shared between two cells.", "16 each, as before."], "They are copied to 32 and shared out: 16 each.")),
    D(1, LABEL(2, "o1", "Five cells from the tip of an onion's root, seen under the microscope. What is each of them doing?", L_ROOT, RPIN,
      ["Look for the cell with a whole nucleus: it does nothing of the kind.", "In which cell do the threads lie in a row?", "In the fourth one you see two groups, and in the fifth two small nuclei.", "1 not dividing, 2 threads wind up, 3 lined up, 4 copies part, 5 two new nuclei."], "1 not dividing, 2 threads wind up, 3 lined up, 4 copies part, 5 two new nuclei.", extra=["being copied"])),
    D(1, C(1, "o1", "What is mitosis **not** used for?", [("Healing a cut in the skin", "New skin cells come from mitosis."), ("Growing from a baby to an adult", "More cells, all by mitosis."), ("*Making egg cells and sperm cells", "Yes: they need half the number."), ("Replacing the worn lining of the gut", "This goes on all the time, by mitosis.")],
      ["Which of the four needs cells with half the number?", "Cells that will join with another cell.", "Those are eggs and sperm.", "They are made by meiosis."], "Eggs and sperm are made by meiosis.")),
    D(1, S(2, "o1", "Kavya writes how her hand grew since she was three. Which line is wrong?", ["Cells in my hand copied their chromosomes.", "Each of them divided into two.", "The new cells have half as many chromosomes.", "So my hand has more cells now."], 2, "They have the full number, because the chromosomes were copied first.",
      ["Which kind of division makes a hand grow?", "Mitosis.", "How many chromosomes do the new cells have after it?", "All of them. So line 3 is wrong."], "Line 3: after mitosis each new cell has the full number.")),
    ADV(1, X(3, "o1", "A muscle cell and a nerve cell of the same person have the same 46 chromosomes. Yet they look and work quite differently. How can that be?",
      "Both cells come from the same fertilised egg by mitosis, so both have the same genes. But a cell doesn't use all of them. In the muscle cell the genes for the proteins that pull are switched on, and in the nerve cell those for long threads and signals. The others are still there, but they stay silent. It is like a library: everybody has the same books, but each reads different ones. Signals from the cells next door decide which genes are used.",
      ["Says that both have the same genes or DNA, because of mitosis.", "Says that a cell uses only some of its genes.", "Says that different genes are switched on in the two cells.", "Gives an example, or a comparison such as a library."],
      ["Do the two cells have different plans?", "No. Mitosis gave them the same.", "Does a cook use every recipe in the book each day?", "No. A cell uses only some of its genes, and each kind of cell uses others."],
      "They have the same genes, but different ones are switched on.")),
    D(1, N(3, "o3", "A grown person has about 30 million million cells ($3 \\times 10^{13}$). Suppose that all of them came from one cell by doubling, and none were lost. How many rounds of division would be enough? Ten rounds make about a thousand.", 45, "", "45",
      ["Ten rounds: a thousand. Twenty: a million. Thirty: a thousand million.", "Forty rounds: about a million million, $1.1 \\times 10^{12}$.", "How many times more do you need? About 27 times.", "Five rounds more make 32 times as many, so 45 rounds are enough."], "$2^{45} = 3.5 \\times 10^{13}$: about 45 rounds. In truth it takes more, because many cells die and are replaced.", tol=0.025), ch=True),
    # ---- Day 2: meiosis ----
    D(2, C(1, "o2", "How many cells come out of one meiosis, and what do they have?", [("Two cells, with the full number of chromosomes", "That is mitosis."), ("Two cells, with half the number of chromosomes", "So far only the first division is done."), ("Four cells, with the full number of chromosomes", "They are copied only once, but shared out twice."), ("*Four cells, with half the number of chromosomes", "Yes: copied once, divided twice.")],
      ["How many times does the cell divide?", "Twice: 1, 2, 4.", "How many times were the chromosomes copied?", "Only once. So each of the four gets half."], "Copied once, divided twice: four cells with half the number.")),
    D(2, N(1, "o3", "A mango tree has 40 chromosomes in the cells of its leaves. How many are there in an egg cell in one of its flowers?", 20, "", "40/2",
      ["By which division is an egg cell made?", "By meiosis.", "What does meiosis do to the number?", "It halves it: $40 \\div 2 = 20$."], "$40 \\div 2 = 20$.")),
    D(2, M("The cells in a leaf of a pea plant have 14 chromosomes.",
      [N(1, "o2", "How many are there in the male cell in a grain of its pollen?", 7, "", "14/2",
         ["By which division are male cells made?", "By meiosis.", "What does that do to the number?", "It halves it: 7."], "Made by meiosis: $14 \\div 2 = 7$."),
       N(2, "o3", "The male cell joins an egg cell. Then the new plant grows for a month. How many chromosomes has a cell in its root?", 14, "", "7+7",
         ["How many has the egg cell?", "7 as well. Together?", "14 in the first cell of the new plant.", "From then on everything is mitosis: 14."], "$7 + 7 = 14$ in the first cell, and by mitosis 14 in every other cell.")])),
    D(2, C(2, "o2", "Why do two brothers look different, although they have the same parents?", [("*Chance decides which partner of each pair gets into an egg or a sperm cell", "Yes: so every egg and every sperm cell is different."), ("The older brother got more chromosomes than the younger one did", "Both have 46."), ("Mitosis changes the genes a little each time the boys grow", "Mitosis makes exact copies, with very rare mistakes."), ("One has only the chromosomes of the mother, the other those of the father", "Each has 23 from both.")],
      ["Are the eggs of one woman all alike?", "No. Each got one partner out of each pair.", "Which one?", "That is chance, and it is different each time."], "In meiosis chance decides which partner goes where, so no two eggs or sperm cells are alike.")),
    D(2, X(2, "o2", "Explain with numbers what would happen over three generations if eggs and sperm were made by mitosis.",
      "By mitosis an egg and a sperm cell would have 46 chromosomes each. The child would have 46 + 46 = 92 in every cell. If its egg or sperm cells were made by mitosis as well, its children would have 92 + 92 = 184, and their children 368. So the number would be twice as large each time. Cells with so many chromosomes couldn't divide or work properly. Meiosis prevents this, because it halves the number before two cells join.",
      ["Says that eggs and sperm would have 46.", "Gives 92 for the child.", "Shows that the number doubles each time (184 or 368).", "Says that meiosis halves the number and so keeps it at 46."],
      ["How many chromosomes would an egg have after mitosis?", "46, and so would the sperm cell.", "Add them for the child, and do the same for the next generation.", "92, 184, 368. What prevents this?"],
      "92, then 184, then 368. Meiosis halves the number first, so it stays at 46.")),
    ADV(2, N(3, "o3", "A plant has 8 chromosomes, in 4 pairs. In how many ways can the four pairs be dealt out when it makes its egg cells?", 16, "", "2*2*2*2",
      ["Take one pair. How many ways are there?", "2: one partner or the other.", "For each of these the second pair has 2 ways again.", "$2 \\times 2 \\times 2 \\times 2 = 16$."], "$2^4 = 16$ ways.")),
    D(2, N(3, "o3", "People have 23 pairs. So there are $2^{23} = 8\\,388\\,608$ ways to deal them out, for the mother and for the father. How many different children could one couple have, in millions of millions?", 70.4, "", "8.388608*8.388608",
      ["For each egg every sperm cell is possible. Add or multiply?", "Multiply.", "$8.39 \\times 8.39 = 70.4$, and a million times a million.", "About 70 million million."], "$8.39 \\times 10^6 \\times 8.39 \\times 10^6 = 7.04 \\times 10^{13}$: about 70 million million. And pieces are swapped between partners as well, so there are far more.", tol=0.03), ch=True),
    # ---- Day 3: the model ----
    MODEL(N(1, "o3", "In the model choose mitosis and 3 pairs. Move the slider to the end. How many chromosomes has each new cell?", 6, "", "2*3",
      ["Three pairs: how many chromosomes are that?", "6.", "Move the slider to 100% and count in one cell.", "6, the full number."], "3 pairs are 6 chromosomes, and each new cell has 6.")),
    MODEL(C(2, "o2", "Choose meiosis and 2 pairs, and move the slider slowly. When does the number of chromosomes in a cell become **half**?", [("When the chromosomes are copied", "Then there is more of each, not less."), ("*When the partners part, in the first division", "Yes: each cell gets one partner of each pair."), ("When the copies part, in the second division", "Then each of the two becomes single, but there are two before and after."), ("Only when egg and sperm join", "Then the number is doubled again.")],
      ["Count at 30%, at 60% and at 100%.", "At 30%: 4, each of them double.", "At 60%: two cells with 2 in each, still double.", "So the number is halved in the first division."], "The partners part in the first division: from 4 to 2 in each cell.")),
    D(3, N(2, "o3", "Choose meiosis in the model and put the number of pairs at 1, 2, 3 and 4. Read how many kinds of egg or sperm cells are possible. How many would it be for 6 pairs?", 64, "", "2*2*2*2*2*2",
      ["1 pair: 2. 2 pairs: 4. What comes next?", "3 pairs: 8. 4 pairs: 16.", "Each new pair doubles the number.", "5 pairs: 32. 6 pairs: 64."], "Each pair doubles it: $2^6 = 64$."), usesModel=True),
    D(3, C(2, "o1", "The graph shows how much DNA is in one cell of a root through its life of 20 hours. When are the chromosomes copied?", [("In the first 8 hours", "The line is flat: nothing is added."), ("*Between 8 and 14 hours", "Yes: the amount rises from 1 to 2 sets."), ("Between 14 and 18 hours", "It is flat again: the copying is done."), ("At about 19 hours, when the line falls", "There the cell divides, and each half gets one set.")],
      ["What happens to the amount of DNA when it is copied?", "It doubles.", "Where does the line go up?", "Between 8 and 14 hours."], "The line rises from one set to two sets between 8 and 14 hours.", ), figure=PLOT((0, 20, "time (hours)", 4), (0, 3, "DNA in the cell (sets)", 1), [dict(line=[[0, 1], [8, 1], [14, 2], [19, 2], [19.2, 1], [20, 1]], c=1, w=2.5), dict(points=[[8, 1], [14, 2], [19, 2]], c=2)], "The amount of DNA in one cell against time. It is one set for 8 hours, rises to two sets at 14 hours, stays there until 19 hours, and drops to one set when the cell divides.", w=350, h=220)),
    D(3, K(2, "o3", "All cells in a dish divide once a day, and none of them die. Which graph shows the **number of cells**?", "number of cells (up) against days (across)", ["rising-curve-up", "rising-line", "rising-curve-down", "flat"], "rising-curve-up",
      "Yes: the more there are, the more are added each day.", {"rising-line": "Then the same number would be added each day.", "rising-curve-down": "This comes later, when they touch and stop.", "flat": "They do divide."},
      ["Day 0: 1. Day 1: 2. Day 2: 4. Day 3?", "8, and then 16.", "How many are added each day?", "1, 2, 4, 8: more and more. So the curve gets steeper."], "The number doubles each day, so the curve gets steeper and steeper.")),
    ADV(3, E(2, "o3", "You lose about 40 million skin cells a day. Estimate how many skin cells your body makes by mitosis in a year, in thousands of millions.", 14.6, "", 1.5, ["For each lost cell a new one has to come.", "A year has 365 days: say 400.", "$40 \\times 400 = 16\\,000$ million.", "About 15 thousand million."], "$40 \\times 365 = 14\\,600$ million, about 15 thousand million.")),
    D(3, X(3, "o2", "Look at the meiosis of 1 pair in the model. In the end there are four cells, but only **two kinds**. Explain why, and say how many kinds there are with 2 pairs in one single meiosis.",
      "With one pair, two of the four cells get the chromosome from the mother and two the one from the father. So there are two kinds. With 2 pairs chance decides in the first division how the two pairs lie. But in one single meiosis they lie in one way only. The two cells of the first division are different, and each of them splits into two equal ones. So again there are only two kinds in one meiosis, although four kinds are possible. To get all four you need several cells that divide.",
      ["With one pair: two cells with the mother's and two with the father's chromosome.", "The second division only parts equal copies, so each half gives two equal cells.", "In one meiosis with 2 pairs there are again two kinds.", "Four kinds are possible, but only when several cells divide."],
      ["What does the second division part: partners or copies?", "Copies, and they are equal.", "So how many different cells can come from one cell of the first division?", "Only one kind each. Two halves: two kinds."],
      "The second division parts equal copies, so each half gives two equal cells: two kinds, also with 2 pairs."), ch=True, usesModel=True),
    # ---- Day 4: the investigation, and when things go wrong ----
    D(4, DATA(2, "o1", "Use your own table. Plot the length of the longest root against the day, and draw the best straight line. How fast did it grow, in millimetres per day?", "slope", 0, 1, 7.6, "mm/day",
      ["Days go across, length goes up.", "Take two points on the line, far from each other.", "Rise ÷ run: millimetres ÷ days.", "The gradient is {value} mm per day."], "The gradient is {value} mm per day.", tol=0.1)),
    TOOL(C(2, "o1", "You want to find out **which part** of a young root grows. Which plan answers this?", [("Measure the whole root every day for a week", "This tells you how fast it grows, but not where."), ("*Paint ink marks 1 mm apart, and measure the gaps later", "Yes: where a gap gets wider, cells were added or stretched."), ("Cut the root into pieces, and measure each of them", "A cut root has stopped growing."), ("Compare a root of an onion with one of a bean", "Then you compare plants and not parts of a root.")],
      ["What must the plan show: how much, or where?", "Where. So you need places that you can find again.", "How can you mark a place on a root?", "With dots of ink. Near the tip they move far apart."], "Ink marks show where the root gets longer: near the tip, where the cells divide.")),
    D(4, C(1, "o4", "Healthy cells in a dish stop dividing when they form one full layer. What has told them to stop?", [("They have used up all their food", "With fresh food they still don't go on."), ("*They touch each other on all sides", "Yes: this is called contact inhibition."), ("They have run out of chromosomes", "They copy them each time."), ("The dish has become too cold", "It is kept at 37 °C.")],
      ["What is new when the layer is full?", "There is no free place.", "How can a cell notice that?", "It touches others on every side."], "They stop when they touch: contact inhibition. Cancer cells have lost it.")),
    D(4, X(3, "o4", "Many medicines against cancer stop cells from dividing. Patients often lose their hair for a while, and their stomach hurts. Explain why just these parts of the body suffer.",
      "The medicine hits every cell that divides, not only the cancer. The roots of hairs, the lining of the stomach and the gut, and the makers of blood divide very often, because they have to make new cells all the time. So they are hit hardest. Nerve or muscle cells hardly ever divide, so they suffer less. When the treatment ends, the healthy cells can divide again, and the hair grows back.",
      ["Says that the medicine hits all dividing cells.", "Says that hair roots and the lining of stomach and gut divide often.", "Says that cells which seldom divide suffer less.", "Says that the healthy cells recover or the hair grows back."],
      ["Can the medicine tell a cancer cell from a healthy one?", "Not well. It hits whatever divides.", "Which healthy cells divide very often?", "Hair roots, the lining of the gut, and the cells that make blood."],
      "The medicine hits all cells that divide, and these parts divide most. Later they recover.")),
    ADV(4, M("Somebody puts 500 cells into a dish and counts them every day.",
      [C(2, "o4", "Between which two counts has the dish become full?", [("Between day 2 and day 3", "The number still doubles: 2000 to 4000."), ("*Between day 4 and day 5", "Yes: only 100 new ones instead of 8000."), ("It is never full in this table", "Look at the last two numbers.")],
         ["Compare each number with the one before.", "How long does it double every day?", "Up to day 4.", "Then only 100 are added."], "Up to day 4 the number doubles every day. Then it hardly changes: the cells touch each other."),
       N(3, "o3", "How many cells would there be on day 6, if nothing had stopped them?", 32000, "", "500*64",
         ["How many doublings are there up to day 6?", "6 doublings.", "$2^6 = 64$.", "$500 \\times 64 = 32\\,000$."], "$500 \\times 2^6 = 32\\,000$: four times as many as the dish can hold.")],
      table=TABLE(["Day", "0", "1", "2", "3", "4", "5", "6"], [["Cells", "500", "1000", "2000", "4000", "8000", "8100", "8100"]]))),
    D(4, C(2, "o4", "A gardener grows a whole new carrot plant from a single cell of a carrot. What does this prove?", [("That the cell was a seed in disguise", "It came from the root."), ("That plants need no meiosis at all", "They need it for egg cells and pollen."), ("That carrots have only one kind of cell", "The new plant has roots, leaves and flowers."), ("*That one body cell still has the whole plan", "Yes: mitosis has copied all genes into every cell.")],
      ["What does a new plant need to be built?", "All the genes: for root, leaf and flower.", "Where did the single cell get them from?", "From the first cell, by mitosis, each time a full copy."], "Every cell got the complete plan by mitosis. The power to build the whole from it is called totipotency.")),
    D(4, X(3, "o4", "When a tadpole becomes a frog, its tail disappears. When your hand was formed before birth, there was skin between the fingers, and it disappeared, too. The cells there took themselves apart. Why is it useful that a body can also **remove** cells? Give two reasons.",
      "First, a body has to be shaped. Sometimes it is easier to build too much and then take some away, as a sculptor does. So the fingers get free and the tail goes, and the frog can use the material for its legs. Second, old, damaged or sick cells can be dangerous. If a cell notices that its DNA is badly damaged, it is safer to take itself apart than to divide and pass on the damage. If this fails, cancer can arise. In a grown body about as many cells die as new ones are made, so that the number stays the same.",
      ["Shaping the body: parts that are no longer needed go.", "Removing damaged or sick cells before they divide.", "Links a failure of this with cancer.", "Says that the number of cells stays in balance, or the material is used again."],
      ["Think of a sculptor: how does a hand come out of a block?", "By taking away.", "Now think of a cell with badly damaged DNA. Should it divide?", "No: it would pass the damage on. It is safer for the body if it goes."],
      "It shapes the body, and it gets rid of damaged cells before they can become dangerous."), ch=True)],
  exit=[
    O(1, "o2", "Put the steps of meiosis in order.", ["The chromosomes are copied once", "Partners lie side by side", "The partners part: two cells", "The copies part: four cells"],
      ["What comes before every division?", "Copying.", "Which are parted first: partners or copies?", "Partners. Then the copies."], "Copied, partners side by side, partners part, copies part."),
    LABEL(2, "o1", "Somebody has written down what these cells of a root tip are doing. Two of the names have been mixed up. Which two?", L_ROOT, RPIN,
      ["Say first which cell has its chromosomes in one row.", "That is number 3. What stands there?", "Then look at number 4: two groups, moving apart.", "3 and 4 have been mixed up."], "3 is lined up, and in 4 the copies part: these two were mixed up.", ask="wrong", given=["not dividing", "threads wind up", "copies part", "lined up", "two new nuclei"]),
    N(2, "o3", "Bacteria in milk divide every 30 minutes. At the start there are 100. How many are there after 3 hours?", 6400, "", "100*64",
      ["How many rounds are there in 3 hours?", "6 rounds of 30 minutes.", "$2^6 = 64$.", "$100 \\times 64 = 6400$."], "$100 \\times 2^6 = 6400$."),
    C(2, "o2", "A cat has 38 chromosomes in its skin cells. Which row is right?", [("Liver cell 19, egg cell 19, fertilised egg 38", "A liver cell is a body cell: it has them all."), ("Liver cell 38, egg cell 38, fertilised egg 76", "Then the number would double in each generation."), ("*Liver cell 38, egg cell 19, fertilised egg 38", "Yes."), ("Liver cell 38, egg cell 19, fertilised egg 19", "Egg and sperm are added: 19 + 19.")],
      ["Body cells come from mitosis: full number.", "Egg cells come from meiosis: half.", "A fertilised egg is made of two halves.", "38, 19, 38."], "Body cells 38, egg cell 19, fertilised egg 19 + 19 = 38."),
    X(2, "o4", "What is the difference between the cells in a healing cut and the cells in a tumour? Both divide quickly.",
      "In a healing cut the cells divide only until the gap is closed. As soon as they touch each other, they stop. They become normal skin and do their work. The cells of a tumour have lost this brake. They go on dividing although there is no gap, and form a lump that isn't needed and takes food and room from the others. If they also wander to other parts of the body, it is cancer.",
      ["Cells in a cut stop when the gap is closed or when they touch.", "Tumour cells have lost this brake and go on.", "They form a lump that does no useful work, or takes food and room.", "Mentions spreading to other parts, or says that both divide by mitosis."],
      ["When do the cells in a cut stop?", "When the gap is closed and they touch.", "And those of a tumour?", "They don't stop, and they pile up."],
      "Healing cells stop when they touch. Tumour cells have lost this brake, and pile up.")],
  prediction=PRED("kind", "A cell has **two pairs** of chromosomes, 4 in all. By mitosis it makes two new cells with **4** in each.",
      "Each new cell has 2, half the number. In both cases the chromosomes are copied once. But in meiosis the cell divides twice. In the first division the partners of each pair part, and that halves the number. In the second the copies part. So four cells arise with one partner out of each pair: eggs or sperm cells. When two of them join, there are 4 again.",
      "Pink chromosomes come from the mother and blue ones from the father. Partners are equally long. Move the slider for the time and watch: they are copied, they line up, they part. The numbers say how many cells there are and how many chromosomes each has.",
      frm=0, to=1, set={"pairs": 2, "t": 100}, question="Now the same cell divides by **meiosis**. How many chromosomes has each new cell?", caption="Mitosis or meiosis: how many chromosomes in each new cell?"),
  inv=INV("How fast do the roots of an onion grow?",
      "Time, in days", "Length of the longest root",
      ["The same onion in the same glass", "The same place, warm and not in the sun", "The water always touches the bottom of the onion"],
      ["Take a small, dry onion. Ask an adult to scrape off the old brown roots at its bottom with a knife, but not the white ring under them.", "Set the onion on a glass of water, so that only its bottom is wet. If it falls in, hold it with three toothpicks.", "Put the glass in a warm, shady place. Change the water every day.", "As soon as white roots show, usually after two or three days, call it day 1. Measure the longest root at the same time each day, for five days.", "Measure it three times and take the average. Always measure the same root.", "Plot the length against the day."],
      "An adult uses the knife. Wash your hands after you have touched the onion, and don't eat it afterwards.",
      [("Day", ""), ("Longest root", "mm")],
      "Is the line straight? Its gradient is how fast the root grows. Think: one cell is about 0.1 mm long when it is full-grown. How many full-grown cells are added to one row each day?"),
  sample=[[1, 4], [2, 11], [3, 19], [4, 27], [5, 34]],
  vocab=[("Chromosome", "A long thread of DNA in the nucleus, with many genes. It can be seen when it is wound up."), ("Gene", "A piece of DNA with the instructions for one protein."), ("Mitosis", "Division into two cells with the full number of chromosomes."), ("Meiosis", "Two divisions in a row, into four cells with half the number."),
         ("Pair of chromosomes", "Two partners of equal length, one from the mother and one from the father."), ("Tumour", "A lump of cells that go on dividing without need."), ("Contact inhibition", "Healthy cells stop dividing when they touch each other."), ("Cell culture", "Cells that are kept alive and divide outside a body.")],
  judge=J("A lizard has lost its tail and grows a new one. Two friends want to know how many chromosomes the cells of the new tail have. The lizard's other cells have 36.",
      "Aman: “18. The new cells come from old ones that have divided, and dividing means sharing.”",
      "Zoya: “36. Before the old cells divided, they copied everything. And a tail isn't an egg.”",
      "b", "Zoya is right. Growing and healing are mitosis: copy first, then share. So every new cell has all 36. Half the number is only for eggs and sperm cells."),
  puzzle=("Most brothers and sisters are quite different, though they have the same parents. The chance that two of them get exactly the same chromosomes is smaller than one in a million million. And yet there are identical twins, who have the same genes from top to toe. How can that be?",
      "They don't come from two eggs. In the beginning there was one egg, one sperm cell and one fertilised cell, like everywhere else. It divided by mitosis, and the two, four or eight cells were all alike, each with the whole plan. Then, in the first days, the small ball of cells fell into two parts, and each part went on by itself. So both children grew from the same set of chromosomes. Meiosis makes brothers and sisters different, and mitosis makes identical twins alike. Twins that come from two eggs are as different as any other brothers and sisters. And even identical twins don't have the same fingerprints. Those fine lines also depend on how the skin happened to grow."),
  additional=[ADD("The names of the stages, and two more words", "ICSE 10 Cell division; IGCSE 17.2, 17.3",
      "In exams the stages of mitosis have names. In **prophase** the threads wind up, and the nucleus loses its edge. In **metaphase** they stand in the middle. In **anaphase** the copies are pulled apart. In **telophase** two new nuclei form. The long time before, in which the cell grows and copies its DNA, is the **interphase**. The first letters help: I, P, M, A, T.\n\nA cell with both partners of every pair is **diploid**, and one with single partners is **haploid**. Body cells are diploid, and eggs and sperm are haploid.\n\n**Stem cells** have not yet chosen a job. They can divide again and again, and their daughters can become cells of several kinds. Those in your bone marrow make all your blood cells.",
      problems=[
        O(2, "o1", "Put the stages in the order in which a cell passes them.", ["Interphase", "Prophase", "Metaphase", "Anaphase", "Telophase"],
          ["In which one is the DNA copied?", "In interphase, before the division begins.", "M stands for middle, and A for apart.", "I, P, M, A, T."], "Interphase, prophase, metaphase, anaphase, telophase."),
        C(2, "o2", "Which of these cells is haploid?", [("A nerve cell in the brain", "A body cell has both partners."), ("A stem cell in the bone marrow", "It is a body cell, too."), ("*A sperm cell on its way to the egg", "Yes: it has one partner of each pair."), ("A fertilised egg", "Two haploid cells have made it diploid.")],
          ["What does haploid mean?", "One partner of each pair: half the number.", "Which cells are made by meiosis?", "Eggs and sperm."], "Sperm cells come from meiosis and are haploid.")])],
  toolkit=("Planning an investigation", "Some things can't be seen in one day. Then a good **diary of measurements** is half of the work. Fix before you begin: **what** you measure (always the same root), **with what** (the same ruler, zero at the white ring), and **when** (at the same hour). Write each number down at once, with the day. If you miss a day, leave a gap and don't fill it with a guess. On a graph a gap does no harm, but an invented point does."))

set_topics(C4, {"o1": "bio.mitosis", "o2": "bio.meiosis", "o3": "bio.mitosis", "o4": "bio.mitosis"})
