"""Grade 9 Biology, C12 Human reproduction (NCERT Class 9 Ch 11; ICSE 10; IGCSE 16.4, 16.5). Two concepts: the organs, egg and sperm cells, and how
they meet, in humans and in other animals; the menstrual cycle. Plain and respectful, no deeper than the syllabus and the book, with textbook
drawings. Nothing here asks a learner about their own body.
Facts: a cycle of 21 to 35 days is normal, and ovulation comes about 14 days before the next period; an egg cell is about 0.1 mm wide, a sperm cell
about 0.05 mm long with its tail; an egg lives about a day, sperm cells up to five; the testes are about 2 °C cooler than the body. NCERT's table:
frogs 5,000 to 50,000 eggs at a time. Written with NCERT's Chapter 11 (Exploration, 2026-27) at hand. TO BE SHOWN TO TAHSEEN BEFORE IT GOES LIVE."""
from lib import *
from draw import P, ar, box, circ, dim, dot, gl, ic, ln, set_topics, tx
from bio import *
from math import cos, sin, pi

DAY14 = "The egg always leaves the ovary on day 14 of a cycle."
DIRTY = "The blood of a period is dirty, so a girl should keep away from the kitchen."
MOTHER = "It is the mother who decides whether the child is a girl or a boy."
WAL, WALE, LIN, LINE, OVY, OVYE, EGG, SKN, SKNE = '#f0b6a6', '#a8584a', '#e0637a', '#a8344c', '#f4dcae', '#a9823a', '#ffe9a8', '#f7e3d6', '#b98a70'

# ---------- pictures ----------
def female(x, y, k=1.0, words=False):
    """The female organs from the front, the top of the womb at (x, y)."""
    q = lambda pts: [(x + k * a, y + k * b) for a, b in pts]; m = lambda pts: [(-a, b) for a, b in pts]; it = []
    tube = [(40, -14), (66, 2), (96, 4), (116, -12), (120, -32)]
    for p_ in (tube, m(tube)): it += [blob(q(p_), edge=WALE, w=11 * k, open=True), blob(q(p_), edge=WAL, w=7.4 * k, open=True)]
    for s in (1, -1): it += [blob(oval(x + s * k * 110, y - k * 54, 19 * k, 12.5 * k, -12 * s, 12), OVY, OVYE, 1.8), *[blob(oval(x + s * k * a, y - k * b, 2.8 * k, 2.8 * k, 0, 7), EGG, OVYE, 1) for a, b in ((103, 57), (112, 50), (117, 57))]]
    it += [blob(q([(-15, -124), (-15, -106), (-35, -76), (-51, -38), (-44, -10), (-19, 1), (0, 3), (19, 1), (44, -10), (51, -38), (35, -76), (15, -106), (15, -124)]), WAL, WALE, 2.2), blob(q([(-14, -120), (-16, -146), (-14, -168), (14, -168), (16, -146), (14, -120)]), '#f7d3c8', WALE, 1.8), blob(q([(-4, -106), (-10, -76), (-30, -40), (-30, -24), (0, -20), (30, -24), (30, -40), (10, -76), (4, -106)]), LIN, LINE, 1.5), blob(q([(-1.6, -112), (-3, -80), (-14, -42), (-14, -32), (0, -29), (14, -32), (14, -42), (3, -80), (1.6, -112)]), '#fff4f1')]
    return it, dict(ovary=(x + 114 * k, y - 60 * k), tube=(x + 92 * k, y + 5 * k), uterus=(x + 42 * k, y - 56 * k), lining=(x - 21 * k, y - 46 * k), cervix=(x - 15 * k, y - 112 * k), vagina=(x + 12 * k, y - 148 * k))
def male(x, y, k=1.0):
    """The male organs from the front, as an outline drawing; the bladder at (x, y)."""
    q = lambda pts: [(x + k * a, y + k * b) for a, b in pts]; m = lambda pts: [(-a, b) for a, b in pts]; it = []
    it += [blob(q([(-46, -128), (-50, -104), (-34, -84), (0, -78), (34, -84), (50, -104), (46, -128), (26, -142), (0, -138), (-26, -142)]), SKN, SKNE, 1.8), blob(q([(-13, -52), (-13, -96), (-10, -118), (0, -124), (10, -118), (13, -96), (13, -52)]), SKN, SKNE, 1.8)]
    it += [blob(q([(-26, -4), (-30, 12), (-18, 28), (0, 32), (18, 28), (30, 12), (26, -4), (10, -14), (-10, -14)]), '#f7efc4', '#b39a3a', 1.8), blob(q([(0, -10), (0, -40), (0, -80), (0, -122)]), edge='#c9a93a', w=4 * k, open=True)]
    duct = [(28, -96), (46, -70), (48, -20), (38, 14), (22, 6), (8, -18)]
    for p_ in (duct, m(duct)): it.append(blob(q(p_), edge='#5b82b8', w=3 * k, open=True))
    for s in (1, -1): it += [blob(oval(x + s * k * 24, y - k * 9, 11 * k, 6 * k, 30 * s, 9), '#bfe0c6', '#4f8f5f', 1.5), blob(oval(x + s * k * 27, y - k * 110, 15 * k, 19 * k, 10 * s, 12), '#cfd9ef', '#4f6fb8', 1.8)]
    it += [blob(oval(x, y - 26 * k, 15 * k, 10 * k, 0, 11), '#f3c6d8', '#a8537a', 1.6)]
    return it, dict(testis=(x + 32 * k, y - 112 * k), scrotum=(x - 46 * k, y - 122 * k), duct=(x + 48 * k, y - 46 * k), glands=(x - 27 * k, y - 8 * k), prostate=(x + 12 * k, y - 27 * k), urethra=(x, y - 66 * k), penis=(x - 12 * k, y - 78 * k), bladder=(x + 20 * k, y + 16 * k))
FE, fe = female(168, 176, 1.0)
FEMALE = P(200, FE + [z for t, x, y, k, a in (('ovary', 302, 92, 'ovary', 's'), ('tube (oviduct)', 290, 192, 'tube', 's'), ('womb (uterus)', 272, 66, 'uterus', 's'), ('vagina', 272, 28, 'vagina', 's'), ('lining', 62, 86, 'lining', 'e'), ('neck (cervix)', 94, 48, 'cervix', 'e')) for z in name(t, x, y, fe[k], 'start' if a == 's' else 'end')],
           "The female organs of reproduction from the front. Two ovaries, from each a tube to the womb. The womb has a thick wall and a soft lining. Its narrow neck opens into the vagina.", W=384)
MA, ma = male(178, 148, 1.0)
MALE = P(190, MA + [z for t, x, y, k, a in (('bladder', 262, 172, 'bladder', 's'), ('prostate gland', 262, 122, 'prostate', 's'), ('sperm duct', 262, 94, 'duct', 's'), ('testis', 262, 40, 'testis', 's'), ('gland: adds juice', 100, 146, 'glands', 'e'), ('urethra', 100, 92, 'urethra', 'e'), ('penis', 100, 64, 'penis', 'e'), ('scrotum', 100, 28, 'scrotum', 'e')) for z in name(t, x, y, ma[k], 'start' if a == 's' else 'end')],
         "The male organs of reproduction from the front, as an outline. Two testes lie in a pouch of skin, the scrotum. From each a sperm duct leads up and round the bladder. Glands add juice. The urethra leads through the penis to the outside.", W=366)
F2, f2 = female(190, 176, 1.0)
L_FEMALE = P(208, F2, "The female organs of reproduction from the front, with numbered parts.", W=372)
FP = [('ovary', (344, 90), f2['ovary'], 'the small oval body with tiny balls in it', 'There is one on each side. Egg cells ripen in it.', ['ovaries']), ('oviduct', (330, 196), f2['tube'], 'the thin pipe from the side to the middle', 'An egg cell travels through it.', ['tube', 'fallopian tube', 'egg tube', 'oviducts']), ('uterus', (310, 62), f2['uterus'], 'the large pear-shaped part in the middle', 'A child grows in it.', ['womb']), ('cervix', (64, 52), f2['cervix'], 'the narrow part below the pear', 'The neck between the two larger parts.', ['neck', 'neck of the womb']), ('vagina', (306, 22), f2['vagina'], 'the lowest part', 'Through it a child is born.', [])]
M2, m2 = male(176, 148, 1.0)
L_MALE = P(190, M2, "The male organs of reproduction from the front, as an outline, with numbered parts.", W=352)
MPN = [('testis', (306, 40), m2['testis'], 'the oval body in the pouch', 'There are two. Sperm cells are made in them.', ['testes', 'testicle', 'testicles']), ('sperm duct', (306, 104), m2['duct'], 'the long thin pipe that runs up and round', 'It carries the small swimming cells.', ['vas deferens', 'duct', 'sperm ducts']), ('prostate gland', (306, 150), m2['prostate'], 'the round body under the bladder', 'It adds juice.', ['prostate', 'gland']), ('scrotum', (48, 28), m2['scrotum'], 'the pouch of skin', 'It keeps its contents a little cooler than the body.', ['pouch']), ('urethra', (48, 96), m2['urethra'], 'the pipe in the middle that leads to the outside', 'Urine uses it, too, at another time.', [])]
def cells2():
    it = [blob(oval(92, 78, 52, 52, 0, 16), '#fff3c4', '#c9a24a', 2.4), blob(oval(92, 78, 44, 44, 0, 15), EGG, '#c9a24a', 1.4), blob(oval(100, 82, 13, 13, 0, 10), NUC, NUCE, 2)]
    for x, y, r, k in ((184, 112, 196, 1), (200, 78, 176, 1), (180, 46, 158, 1)): it += [blob(turn([(0, 0), (-14, 2.5), (-26, -2.5), (-40, 2.5), (-54, -1)], x, y, r - 180, -1), edge='#4f6fb8', w=1.8, open=True), blob(oval(x, y, 7, 4.2, r, 8), '#cfd9ef', '#4f6fb8', 1.4)]
    it += [tx('egg cell', 92, 10), tx('0.1 mm, one a month', 92, -6, 1), tx('sperm cells', 218, 10), tx('tiny, millions', 218, -6, 1), ar(278, 78, 304, 78, 2, 3.2), blob(oval(360, 78, 46, 46, 0, 15), EGG, '#c9a24a', 2.2), blob(oval(351, 80, 11, 11, 0, 9), NUC, NUCE, 1.7), blob(oval(371, 80, 10, 10, 0, 9), '#cfd9ef', '#4f6fb8', 1.7), tx('zygote', 360, 10), tx('23 + 23 = 46', 360, -6, 3)]
    return P(150, it, "On the left a large round egg cell with its nucleus, 0.1 millimetres wide. Next to it three much smaller sperm cells with long tails. After they have joined there is one cell, the zygote, with 23 and 23, that is 46 chromosomes.", W=416)
CELLS2 = cells2()
def ring():
    """The cycle as a ring of 28 days."""
    it = []; X, Y, R = 116, 110, 76
    for d in range(1, 29):
        a = pi / 2 - (d - 1) * 2 * pi / 28; c = '#d9435a' if d <= 5 else '#f4c542' if d == 14 else '#f2a9b5' if d > 14 else '#f9dfe2'; x, y = X + R * cos(a), Y + R * sin(a)
        it.append(blob(oval(x, y, 8 if d != 14 else 10, 8 if d != 14 else 10, 0, 9), c, '#a8344c' if d != 14 else '#8a6510', 1.1))
        if d in (1, 7, 14, 21, 28): it.append(tx(str(d), X + (R + 20) * cos(a), Y + (R + 20) * sin(a) - 4))
    it += [tx('one cycle', X, Y + 6), tx('here 28 days', X, Y - 12, 1)]
    for t, y, c in (('1–5: the period', 170, '#d9435a'), ('the lining grows again', 142, '#f9dfe2'), ('14: the egg leaves', 114, '#f4c542'), ('the lining waits', 86, '#f2a9b5')): it += [blob(oval(236, y + 4, 6, 6, 0, 8), c, '#a8344c', 1), tx(t, 248, y, None, 'start')]
    return P(222, it + [tx('29 = day 1 of the next', 230, 50, 2, 'start')], "The menstrual cycle as a ring of 28 days. Days 1 to 5 are the period. Then the lining of the womb grows again. On day 14 the egg leaves the ovary. After that the lining waits for a young embryo. Day 29 is the first day of the next cycle.", W=384)
RING = ring()
def outside():
    it = [blob([(4, 110), (40, 116), (90, 110), (140, 116), (176, 110), (176, 22), (4, 22)], '#cfe6f8', '#6f9fc2', 1.5), *[blob(oval(62 + (i % 5) * 13 + (i // 5 % 2) * 6, 40 + (i // 5) * 12, 6.4, 6.2, 0, 8), '#f2f7ee', '#8fa6b5', 1) for i in range(15)], *[blob(oval(62 + (i % 5) * 13 + (i // 5 % 2) * 6, 40 + (i // 5) * 12, 2.4, 2.4, 0, 6), '#2f3a46') for i in range(15)], *[blob(turn([(0, 0), (-5, 1.6), (-10, -1.6), (-15, 1)], x, y, r), edge='#4f6fb8', w=1.5, open=True) for x, y, r in ((48, 84, -20), (66, 96, 200), (96, 90, 200), (124, 84, 200), (36, 60, 10), (140, 60, 190))]]
    it += [blob([(232, 24), (224, 50), (238, 84), (268, 98), (300, 88), (318, 60), (310, 30), (288, 18), (254, 16)], '#f7e9d0', '#b98a5a', 2), blob(oval(270, 56, 24, 19, 0, 11), '#fff8ea', '#c9a478', 1.4), blob(oval(268, 56, 9, 9, 0, 9), '#f4b942', '#b9821a', 1.4), blob(oval(271, 59, 2.6, 2.6, 0, 6), '#c0455a')]
    for x, a, b, c in ((90, 'outside: frogs, most fish', 'thousands of eggs', 'very few survive'), (270, 'inside: reptiles, birds, mammals', 'few eggs', 'most are protected')): it += [tx(a, x, 2), tx(b, x, -14, 1), tx(c, x, -30, 3)]
    return P(160, it, "On the left frog spawn in water: many eggs, with sperm cells swimming round them. On the right a single bird's egg with its yolk. Outside the body thousands of eggs are needed and very few survive. Inside the body there are few eggs, and most are protected.", W=372)
OUTSIDE = outside()
def month(x, y, w, h, title, first, n, marks):
    """A small calendar page; first: weekday of day 1 (0 = Monday)."""
    it = [blob(roundbox(x, y, w, h, 6), None, '#8d97a8', 1.6), tx(title, x + w / 2, y + h - 16)]; cw = (w - 10) / 7
    for d in range(1, n + 1):
        i = first + d - 1; cx, cy = x + 5 + cw * (i % 7 + .5), y + h - 34 - (i // 7) * 16
        if d in marks: it.append(blob(oval(cx, cy + 4, 9, 8, 0, 9), marks[d], None))
        it.append(dict(tx(str(d), cx, cy)))
    return it

C12 = pack2("C12", year="bio-g9", sim="cycle", covers=["bio.repro-organs", "bio.cycle"], prereq=["bio.meiosis", "bio.asexual"], focus="how egg and sperm cells are made and meet, and what happens in the days of a cycle",
  outcomes=["I can name the organs of reproduction and say what each of them does.",
            "I can compare egg and sperm cells, and fertilisation outside and inside the body.",
            "I can explain the menstrual cycle, and answer wrong beliefs about it.",
            "I can work with dates, and with numbers of eggs and young ones."],
  hook="In spring a single frog lays five thousand eggs in a pond. In a woman's body one egg ripens in a month. A frog has far more chances, it seems. Then why isn't the whole world full of frogs? And how can one egg a month be enough?",
  reveal="The frog leaves its eggs to the water. The male's cells swim about, and many miss the eggs. Fish, insects and birds eat the spawn and the tadpoles. Of five thousand eggs perhaps two become grown frogs: just enough to replace their parents. Humans go the other way. The cells meet inside the body, where nothing eats them and nothing washes them away. The child grows there for nine months and is cared for over many years. So one egg at a time is enough. There are two answers to the same question: very many and no care, or very few and much care. This week is about the second one, and about the clock that runs with it.",
  core="Humans have **two parents**. The **testes** of a man make millions of tiny **sperm cells**. In the **ovaries** of a woman one **egg cell** ripens in a month. If the two join, a **zygote** is formed, the first cell of a child. Before that the **womb** has built up a soft **lining**. If no egg is fertilised, the lining isn't needed and leaves the body with some blood: the **period**. Then it all begins again. This is the **menstrual cycle**. It is a sign of health, and nothing to be ashamed of.",
  chapter=[
    SEC("Growing up",
        "Between about 10 and 16 years a child's body begins to change into an adult's. This time is called **puberty**. Chemical messengers, the **hormones**, give the signal. Girls and boys grow fast, get hair in new places, and sweat more. A boy's voice breaks. A girl's breasts grow, and her periods begin. Everybody has a clock of their own: two years earlier or later is quite normal. Feelings change, too, and growing up inside takes longer than growing up outside. So it is good to have somebody to ask: a parent, an elder sister or brother, a teacher or a doctor."),
    SEC("Where egg cells ripen",
        "A woman has two **ovaries**. Their egg cells have been there since before her birth, and from puberty on they ripen one by one. The **oviducts** lead to the **uterus**, or womb, a hollow muscle as large as a fist. Its neck, the **cervix**, opens into the **vagina**. Through it a child is born.",
        figure=FEMALE),
    SEC("Where sperm cells are made",
        "A man's sperm cells are made in the two **testes**. These lie outside in the **scrotum**, because sperm cells need it about 2 °C cooler than the body. They go up through the **sperm ducts**. Glands add juice that feeds them, and the **urethra** leads them through the **penis** to the outside. Urine takes the same last pipe, but never at the same time.",
        figure=MALE),
    SEC("How the two cells meet",
        "Egg and sperm cells come from **meiosis**, so each has 23 chromosomes, half of a full set. The egg is large and full of food. A sperm cell is little more than a nucleus with a tail. When a man and a woman have sexual intercourse, many millions of his sperm cells get into her vagina. From there they swim up into the womb and on into the oviducts. If one of them joins an egg cell, this is **fertilisation**, and the **zygote** has 46 chromosomes again. In frogs and most fish it happens outside, in the water. There most eggs are lost, and so there have to be very many.",
        figure=CELLS2),
    SEC("The days of the cycle",
        "Day 1 is the first day of the **period**. For three to seven days the old lining comes away and flows out with a little blood. Then an egg ripens, and the lining grows again. At **ovulation** the egg leaves the ovary. It lives for about a day. If it isn't fertilised, the next period comes about 14 days later. A cycle lasts about 28 days, but anything from 21 to 35 is normal, and in the first years it is often irregular. During a period a girl can do everything as usual. Clean pads or cups, changed every few hours, and washed hands are enough.",
        figure=RING)],
  points=["Ovaries: egg cells. Testes: sperm cells. Both are made by meiosis, with 23 chromosomes.",
          "Egg and sperm join in the oviduct: fertilisation. The zygote has 46 chromosomes.",
          "Outside the body: many eggs, little care. Inside: few eggs, much care.",
          "Period, the egg ripens, ovulation, the lining waits, next period.",
          "Ovulation comes about 14 days before the next period. Cycles of 21 to 35 days are normal."],
  eqs=[("\\text{day of ovulation} \\approx \\text{length of the cycle} - 14", "Counted from the first day of the period."),
       ("23 + 23 = 46", "Chromosomes of egg, sperm and zygote.")],
  mis=[(DAY14, "Only if the cycle lasts 28 days. In a cycle of 35 days it is about day 21. And even in one person it moves from month to month. What stays nearly the same is the time from ovulation to the next period."),
       (DIRTY, "It is the clean lining of the womb with a little fresh blood. Pickles don't spoil and milk doesn't turn because somebody has her period. Such rules are old, and no measurement supports them."),
       (MOTHER, "An egg cell always carries an X chromosome. A sperm cell carries an X or a Y. So it depends on the sperm cell, and that is pure chance. Nobody decides it, and nobody can be blamed.")],
  worked=[
    WX("When does the next one begin?", "A woman's cycle lasts 30 days. Her period began on 6 April. When will the next one begin, and when is ovulation likely?",
       [STEP("plan", "Day 1 is 6 April. The next period begins after 30 days. Ovulation is about 14 days before that."),
        STEP("solve", "6 April + 30 days = 6 May, because April has 30 days."),
        STEP("solve", "6 May − 14 days = 22 April."),
        STEP("check", "From 6 to 22 April are 16 days: $30 - 14 = 16$. These are only likely dates. A body isn't a clock, so nobody should rely on them.")],
       "6 May; about 22 April", slip="Counting 14 days from the beginning of the period. That is right only for a cycle of 28 days.",
       figure=P(150, [*month(6, 6, 172, 138, 'April', 3, 30, {6: '#f2a9b5', 22: '#f7dc8a'}), *month(192, 6, 172, 138, 'May', 5, 31, {6: '#f2a9b5'})], "Two calendar pages, April and May. The 6th of April and the 6th of May are marked in red as the first days of a period. The 22nd of April is marked in yellow as the likely day of ovulation.", W=370)),
    WX("Why so many eggs?", "A pair of frogs has 5000 eggs in one spring. In the long run the number of frogs in the pond stays the same. What percentage of the eggs becomes grown frogs? Compare this with a bird that lays 5 eggs a year for 4 years.",
       [STEP("plan", "If the number stays the same, two young ones replace the two parents. Share = 2 ÷ all eggs."),
        STEP("solve", "Frogs: $2 \\div 5000 = 0.0004$, which is 0.04%. (If they breed more than once, it is even less.)"),
        STEP("solve", "Bird: $5 \\times 4 = 20$ eggs, and $2 \\div 20 = 10$%."),
        STEP("check", "One bird's egg has 250 times the chance of a frog's egg: fertilised inside, kept warm, and fed by its parents.")],
       "0.04% and 10%"),
    WX("How long is the way?", "A sperm cell swims about 3 mm a minute. The way to the egg is about 18 cm. How long does it need at least? It is 0.05 mm long. How many of its own lengths does it swim?",
       [STEP("plan", "Time = distance ÷ speed. Then distance ÷ its own length, in the same unit."),
        STEP("solve", "$180 \\div 3 = 60$ minutes."),
        STEP("solve", "$180 \\div 0.05 = 3600$ lengths."),
        STEP("check", "A swimmer of 1.7 m would have to swim 6 km. Most of them never arrive, and this is why there are millions at the start.")],
       "About an hour; 3600 times its own length"),
    WX("Girl or boy?", "A woman has two X chromosomes, a man an X and a Y. Work out the chance for a girl. A couple has two girls. What is the chance that the third child is a boy?",
       [STEP("plan", "List what an egg can carry and what a sperm cell can carry. Then combine."),
        STEP("solve", "Egg: always X. Sperm: X or Y, half and half."),
        STEP("solve", "X + X = girl, X + Y = boy. So the chance is one half for each."),
        STEP("solve", "The third child doesn't know about the first two: again one half."),
        STEP("check", "In truth about 105 boys are born for every 100 girls. That is very near to half and half.")],
       "One half; again one half",
       your_turn=(1, N(1, "o4", "A period began on 10 June, and the cycle lasts 28 days. On which day of **July** will the next one probably begin? (June has 30 days.)", 8, "", "10+28-30",
           ["Add 28 days to 10 June.", "That would be “38 June”.", "June has only 30 days: $38 - 30$.", "8 July."], "$10 + 28 - 30 = 8$: the 8th of July.")))],
  problems=[
    # ---- Day 1: organs and cells ----
    D(1, LABEL(1, "o1", "The female organs of reproduction. Name the numbered parts.", L_FEMALE, FP,
      ["Where do egg cells ripen?", "In the small oval bodies at the sides.", "The large part in the middle is the place where a child grows.", "1 ovary, 2 oviduct, 3 uterus, 4 cervix, 5 vagina."], "1 ovary, 2 oviduct, 3 uterus, 4 cervix, 5 vagina.", extra=["testis"])),
    D(1, C(1, "o1", "Why do the testes lie in a pouch outside the belly?", [("Because there is no room for them inside", "There would be room. Before birth they are inside."), ("*Because sperm cells need it a little cooler", "Yes: about 2 °C cooler than the body."), ("So that sperm cells get more light", "No light gets in."), ("So that they can grow without limit", "They reach their size in puberty and then stop.")],
      ["What is different outside the belly?", "The temperature.", "Is it warmer or cooler there?", "A little cooler, and that is what the sperm cells need."], "Sperm cells develop well only a little below body temperature.")),
    D(1, N(1, "o2", "A human body cell has 46 chromosomes. How many has a sperm cell?", 23, "", "46/2",
      ["Sperm cells come from meiosis.", "What does meiosis do with the number of chromosomes?", "It halves it.", "$46 \\div 2 = 23$."], "$46 \\div 2 = 23$. With the 23 of the egg there are 46 again.")),
    D(1, S(2, "o1", "Tara writes about the path of an egg cell. Which line is wrong?", ["It ripens in an ovary.", "At ovulation it leaves the ovary.", "The oviduct takes it up.", "It is fertilised in the vagina."], 3, "Fertilisation takes place in the oviduct. Only later does the young embryo reach the womb.",
      ["Where do egg and sperm cell meet?", "High up, not long after the egg has left the ovary.", "Which pipe is that?", "The oviduct: so line 4 is wrong."], "Line 4: egg and sperm meet in the oviduct.")),
    D(1, C(2, "o1", "Rohit is 14. Most boys in his class have grown taller and have a deep voice. He hasn't. What is true?", [("He is ill and needs medicine at once", "Most probably he is quite well."), ("He must eat twice as much", "Good food helps, but it doesn't set the clock."), ("*His clock runs a little later, and that is normal", "Yes: two years earlier or later is common."), ("He will stay as he is now for all his life", "Puberty comes to nearly everybody.")],
      ["Does puberty begin at the same age for everybody?", "No: between about 10 and 16.", "So is he late or ill?", "Late at most. If he worries, he can ask a doctor."], "Everybody has a clock of their own. If somebody worries, a doctor can look.")),
    D(1, X(3, "o2", "Compare an egg cell and a sperm cell: size, number, stored food, movement. Explain for each of these points why it suits the job of the cell.",
      "An egg cell is large, about 0.1 mm, and it has stored food, because the zygote has to live on it until it reaches the womb. It can't swim, and it needn't: the oviduct carries it. Only one ripens in a month, because each one costs much, and the womb has room for one child. A sperm cell is tiny and carries hardly more than its nucleus with 23 chromosomes, so it is light and fast. It has a tail to swim to the egg. Most sperm cells get lost on the way, so millions are needed. Together each of them does half of the work: one brings food, the other movement, and both bring 23 chromosomes.",
      ["Egg: large, with stored food for the first days.", "Egg: can't move by itself, and only one ripens in a month.", "Sperm: tiny, light, with a tail to swim.", "Sperm: millions, because most of them get lost."],
      ["Which of the two has to travel?", "The sperm cell: so what does it need?", "A tail and little weight.", "And who feeds the zygote in the first days?"],
      "Egg: large, full of food, few, carried along. Sperm: tiny, with a tail, millions, because most never arrive.")),
    D(1, N(3, "o4", "A man makes about 1500 sperm cells every second. How many millions is that in a day?", 129.6, "", "1500*86400/1e6",
      ["How many seconds has a day?", "$24 \\times 60 \\times 60 = 86\\,400$.", "$1500 \\times 86\\,400$.", "129.6 million."], "$1500 \\times 86\\,400 = 129.6$ million.", tol=0.02), ch=True),
    # ---- Day 2: male organs, cells meeting, animals ----
    D(2, LABEL(2, "o1", "The male organs of reproduction. Name the numbered parts.", L_MALE, MPN,
      ["Where are sperm cells made?", "In the two oval bodies in the pouch.", "One pipe is for urine and for sperm cells, at different times.", "1 testis, 2 sperm duct, 3 prostate gland, 4 scrotum, 5 urethra."], "1 testis, 2 sperm duct, 3 prostate gland, 4 scrotum, 5 urethra.", extra=["ovary"])),
    D(2, C(1, "o2", "Look at the picture. Which animal needs the largest number of eggs?", [("A hen, which sits on them for three weeks", "She lays perhaps ten for one brood."), ("A cow, which carries its calf for nine months", "One calf at a time is enough."), ("*A cod, which leaves them in the open sea", "Yes: millions, because hardly any survive."), ("A crocodile, which guards its nest", "It lays about fifty.")],
      ["Who takes the least care of the eggs?", "The fish that leaves them in the sea.", "What happens to most of them?", "They are eaten. So very many are needed."], "The less care, the more eggs are needed."), figure=OUTSIDE),
    D(2, N(2, "o4", "A fish lays 200,000 eggs. Of 10,000 eggs 3 become grown fish. How many grown fish come from all of them?", 60, "", "200000*3/10000",
      ["How many times 10,000 are 200,000?", "20 times.", "$20 \\times 3$.", "60."], "$200\\,000 \\times 3 \\div 10\\,000 = 60$.")),
    D(2, O(2, "o2", "Put the steps in order.", ["An egg cell leaves the ovary", "Sperm cells swim into the oviduct", "One sperm cell joins the egg cell", "The zygote divides again and again", "The young embryo settles in the lining of the womb"],
      ["What has to be there first?", "An egg cell in the oviduct. (Sperm cells may also be waiting there already.)", "What is a zygote?", "The cell after the joining. It divides on its way to the womb."], "Ovulation, swimming, joining, dividing, settling.")),
    D(2, C(2, "o2", "Many millions of sperm cells start, and one joins the egg. What happens to the egg right after that?", [("It takes in ten more, to be safe", "Then it would have far too many chromosomes."), ("*Its skin changes, and no other can get in", "Yes: so there are just 46 chromosomes."), ("It splits into two egg cells", "It divides as a zygote, and not as an egg."), ("It goes back into the ovary", "It moves on, towards the womb.")],
      ["How many chromosomes should the zygote have?", "46.", "What would happen with two sperm cells?", "$23 \\times 3 = 69$: too many. So what must the egg do?"], "The egg closes its skin at once, so that the zygote has 46 chromosomes.")),
    ADV(2, X(3, "o2", "Sea horses are strange parents. The female lays her eggs into a pouch on the belly of the **male**. There they are fertilised, fed and protected, and after some weeks he gives birth to up to a thousand young. Is this fertilisation outside or inside the body? What would you call “mother” and “father” here, and why?",
      "The eggs leave the female's body before they are fertilised, so for her it is outside. But they are fertilised in the pouch of the male, which is a part of his body, so for him it is inside. It lies between the two cases. Mother and father aren't decided by who carries the young. What counts is the cell. Whoever gives the large cells with the stored food is the female, the mother. Whoever gives the small, swimming cells is the male, the father. So the father is pregnant here. He protects the eggs like a womb, so fewer get lost than in other fish. But he doesn't care for the young after birth, and therefore there are still up to a thousand.",
      ["Says that it is outside for her and inside for him, or lies between.", "Says that the kind of cell decides: large egg or small sperm.", "So the male is the father, although he carries the young.", "Links protection with the number of eggs."],
      ["Where are the eggs when they are fertilised?", "In his pouch.", "Which cells does each of them give?", "She the large ones, he the small ones. So who is the mother?"],
      "It lies between: outside her, inside him. The one with the large cells is the mother, so here the father carries the young.")),
    D(2, X(3, "o4", "In some families a woman is blamed when she has only daughters. Use what you know about chromosomes to write a clear answer to somebody who says so. Add why this isn't the father's fault either.",
      "Every egg cell of a woman carries an X chromosome, so the mother's part is always the same. A man has an X and a Y, and half of his sperm cells carry the one, and half the other. If a cell with an X arrives first, the child is a girl, and with a Y it is a boy. So it is the sperm cell that makes the difference, and not the mother. But the father can't choose either. Millions of cells swim, and chance decides which one arrives. It is like tossing a coin: three heads in a row happen often, and nobody is to blame for them. And a daughter is no reason for blame at all.",
      ["Says that egg cells always carry an X.", "Says that sperm cells carry an X or a Y, half and half.", "Concludes that the mother doesn't decide.", "Says that it is chance, so the father isn't to blame either."],
      ["Which chromosomes does a woman have, and what does each egg get?", "X and X: always an X.", "And what does a sperm cell get?", "X or Y. Who decides which one arrives first?"],
      "Eggs always carry X. Sperm cells carry X or Y, by chance. So neither the mother nor the father decides."), ch=True),
    # ---- Day 3: the model ----
    MODEL(N(1, "o3", "In the model set the length of the cycle to 35 days. On which day is ovulation?", 21, "", "35-14",
      ["Move the slider for the length to 35.", "Read the yellow box at the top.", "$35 - 14$.", "Day 21."], "$35 - 14 = 21$: day 21, and not day 14.")),
    MODEL(C(2, "o3", "Set 28 days and compare “isn't fertilised” with “is fertilised” on day 27. What is different in the lining?", [("It is gone in both cases", "Look at the thickness on the right."), ("*It stays thick when the egg was fertilised", "Yes: it feeds the young embryo."), ("It is thicker when the egg wasn't fertilised", "It gets thinner before the period."), ("There is no difference at all", "Switch between the two and watch the curve.")],
      ["What does the curve do after day 22 without fertilisation?", "It falls.", "And with fertilisation?", "It stays high."], "With a young embryo the lining stays. Without one it gets thinner, and the period comes.")),
    D(3, N(2, "o3", "With 28 days, how many millimetres does the lining grow from day 5 to day 14?", 7, "mm", "9-2",
      ["Set day 5 and read the curve.", "2 mm.", "Now day 14: 9 mm.", "$9 - 2 = 7$ mm."], "$9 - 2 = 7$ mm in nine days.", tol=0.08), usesModel=True),
    D(3, C(2, "o4", "The graph shows a woman's temperature, measured each morning. It rises by about 0.4 °C after ovulation. On which day was ovulation, and how long was this cycle?", [("Day 5, and the cycle lasted 28 days", "On day 5 the temperature is still low."), ("Day 14, and the cycle lasted 32 days", "On day 14 it is still low. Look for the step."), ("*Day 17, and the cycle lasted 31 days", "Yes: the step is at day 17, and $31 - 14 = 17$."), ("Day 31, and the cycle lasted 31 days", "Day 31 is the last day.")],
      ["Where does the curve make a step upwards?", "Between day 17 and day 18.", "Where does it end?", "At day 31. Does $31 - 14$ fit?"], "The step comes after day 17, and the curve ends at day 31: $31 - 14 = 17$.", ), figure=PLOT((1, 31, "day of the cycle", 5), (36, 37.5, "temperature (°C)", .5), [dict(line=[[1, 36.5], [3, 36.45], [5, 36.4], [7, 36.45], [9, 36.38], [11, 36.42], [13, 36.4], [15, 36.38], [17, 36.35], [18, 36.6], [19, 36.78], [21, 36.82], [23, 36.8], [25, 36.85], [27, 36.8], [29, 36.78], [31, 36.6]], c=2, w=2.4), dict(points=[[1, 36.5], [5, 36.4], [9, 36.38], [13, 36.4], [17, 36.35], [19, 36.78], [23, 36.8], [27, 36.8], [31, 36.6]], c=2)], "Body temperature each morning against the day of the cycle. It is about 36.4 degrees until day 17, rises to 36.8 degrees on day 19, stays there, and falls at the end, on day 31.", w=350, h=220)),
    D(3, K(2, "o3", "Which graph shows the **day of ovulation** for cycles of different lengths?", "day of ovulation (up) against length of the cycle (across)", ["rising-line", "flat", "falling-line", "hump"], "rising-line",
      "Yes: each day longer moves it by one day.", {"flat": "That would be “always day 14”. Try 21 and 35 days in the model.", "falling-line": "In a longer cycle it comes later, not earlier.", "hump": "It doesn't come back down."},
      ["On which day is it in a cycle of 21 days?", "Day 7. And for 28?", "Day 14. And for 35?", "Day 21: a straight line that rises."], "Day of ovulation = length − 14: a straight line that rises.")),
    ADV(3, X(3, "o3", "A web page says: “With a cycle of 28 days an egg can be fertilised only on day 14. On all other days nobody can become pregnant.” An egg lives about one day, and sperm cells can live in the body for up to five days. And cycles vary. Explain why this page is dangerous.",
      "The page forgets three things. First, sperm cells can wait for up to five days. So cells that arrive on day 10 may still meet an egg on day 14. Second, the egg lives for about a day, so day 15 counts as well. So even in a perfect cycle there are about six days and not one. Third, no cycle is perfect. Ovulation can come some days earlier or later, and nobody notices it at the time. It is known only afterwards, when the next period comes. Anyone who trusts this page may become pregnant without wanting it. Counting days is no safe method.",
      ["Sperm cells can live for up to five days before ovulation.", "The egg lives about a day.", "Ovulation moves from month to month and can't be foreseen exactly.", "Concludes that counting days isn't safe."],
      ["What if sperm cells are there before the egg?", "They can wait for up to five days.", "Does anybody know for certain on which day the egg will come?", "No: it is known only afterwards. So is counting safe?"],
      "Sperm cells wait up to five days, the egg lives a day, and ovulation moves. So about a week counts, and nobody knows which.")),
    D(3, X(3, "o3", "Use the model to explain to a younger brother, in simple and respectful words, what a period is, why it comes again and again, and why it doesn't come during a pregnancy.",
      "In a woman's body there is a room where a child can grow. It is called the womb. Every month the womb prepares a soft lining, like a bed for a guest. If no child begins to grow, the bed isn't needed. It leaves the body with a little blood, and this is the period. It isn't an injury and not an illness. Then the womb makes a fresh bed, because next month a guest might come. So it goes on for many years. If a child does begin to grow, it needs the bed and is fed by it. So the lining stays, and there is no period until the child has been born.",
      ["Says that the womb builds up a lining for a possible child.", "Says that it leaves the body when it isn't needed: the period.", "Says that it is healthy, or no injury and no illness.", "Says that in a pregnancy the lining is needed, so it stays."],
      ["What does the lining do in the first half of the curve?", "It grows.", "For whom?", "For a young embryo. What happens if none comes?"],
      "The womb prepares a soft lining for a child. Unused, it leaves as the period. In a pregnancy it is needed, so it stays."), ch=True, usesModel=True),
    # ---- Day 4: the investigation ----
    D(4, DATA(1, "o4", "Use your table. What is the average length of this cycle, in days?", "mean", 0, 1, 28.5, "",
      ["Add the six lengths.", "Divide by six.", "The result may have a decimal.", "The average is {value} days."], "The average is {value} days.", tol=0.02)),
    D(4, C(2, "o4", "In this calendar the cycles lasted from 27 to 30 days. What can you say about the next one?", [("It will last just 28.5 days", "No cycle lasts half a day. This is an average."), ("It will last 31 days, as it is time for a longer one", "The body keeps no such account."), ("*It will probably last 27 to 30 days", "Yes: probably, and not for certain."), ("Nothing at all can be said", "A range of a few days is something.")],
      ["How large is the spread?", "From 27 to 30 days.", "Is the next one likely to lie in this range?", "Yes. But is it certain?"], "A range with the word “probably” is the honest answer.")),
    TOOL(C(2, "o4", "Somebody counts the length of a cycle from the **last** day of one period to the **first** day of the next. What goes wrong?", [("Nothing, because every way of counting gives the same", "Try it: the days of the period are missing."), ("*The days of the period are left out, so it is too short", "Yes: count from first day to first day."), ("The cycle gets longer by the days of the period", "They are left out, and so it gets shorter."), ("The dates can't be found in a calendar", "They can, but it is the wrong span.")],
      ["Which day is day 1?", "The first day of the period.", "What lies between the first and the last day of a period?", "Three to seven days. Are they counted here?"], "A cycle runs from the first day of one period to the first day of the next.")),
    D(4, X(2, "o3", "At school a girl stays away from sports, doesn't wash her hair and eats alone during her period, because she has been told to. What would you tell her? Name what is right for her health, and what is only a belief.",
      "A period is a normal and healthy thing. She may do sports, and movement often even helps against cramps. She may wash her hair and take a bath, and washing is good for her. She can sit and eat with everybody, because nothing in the blood could harm the food or other people. What does matter is clean pads or cups, changed every few hours, and clean hands before and after. If she has strong pain or loses very much blood, she should tell an adult and see a doctor. The rest are old beliefs that nobody has ever been able to prove.",
      ["Sports are allowed and may help.", "Washing is good.", "Eating with others is no danger.", "What matters: clean pads, washed hands, and a doctor for strong pain."],
      ["Could the food be harmed in any way?", "No.", "What can lead to an infection?", "Pads that are worn too long, and dirty hands."],
      "Sports, washing and eating together are all fine. Clean pads, clean hands and help for strong pain are what matters.")),
    ADV(4, M("Four animals, and what becomes of their eggs.",
      [N(2, "o4", "Of 100 eggs of the lizard, how many become grown animals?", 20, "", "2/10*100",
         ["Read the row of the lizard.", "2 of 10 eggs.", "$2 \\div 10 = 0.2$.", "That is 20 of 100."], "$2 \\div 10 \\times 100 = 20$."),
       C(3, "o2", "Which rule do these numbers show?", [("The larger the animal, the more eggs it has", "The cod has the most, and the cow is the largest."), ("*The more care, the fewer eggs are needed", "Yes: look at the last two columns together."), ("Land animals have more eggs than water animals", "It is the other way round.")],
         ["Compare the first and the last row.", "The cod gives no care and has millions of eggs.", "The cow gives much care and has one calf.", "What goes up when the other goes down?"], "The more care, the fewer eggs.")],
      table=TABLE(["Animal", "Eggs (or young) at a time", "Of these, grown up", "Care by the parents"], [["Cod", "5,000,000", "2", "none"], ["Frog", "5,000", "2", "none"], ["Lizard", "10", "2", "a hidden nest"], ["Cow", "1", "0.9", "milk and protection"]]))),
    D(4, E(1, "o4", "From about 13 to 50 years one egg ripens every 28 days, pregnancies left out. Estimate how many egg cells that is in a lifetime.", 482, "", 1.4, ["From 13 to 50 are 37 years.", "A year has about 13 times 28 days.", "$37 \\times 13$.", "About 480."], "$37 \\times 13 \\approx 480$ of the hundreds of thousands that were there at birth.")),
    D(4, X(3, "o2", "Elephants have one calf every four or five years and carry it for 22 months. Mice have litters of eight, five times a year, and carry them for three weeks. Both have lived on the Earth for a very long time. Explain how each way works, and what would happen to each of them if many were suddenly killed by people.",
      "A mouse has many enemies and lives for a year or two. Most of its young are eaten. So it has to have many, and fast: about forty in a year. Each of them gets little care. An elephant has hardly any enemies and lives for sixty years. Its calf is large at birth, drinks milk for years, and the whole herd protects it. So nearly all calves grow up, and one in five years is enough. If many mice are killed, the rest replace them within months. If many elephants are killed, it takes decades, because no cow can have calves any faster. So animals with few young and much care are in far greater danger from hunting.",
      ["Mouse: many young, little care, most are lost.", "Elephant: few young, much care, most survive.", "After a loss mice recover fast.", "After a loss elephants recover very slowly, so hunting is a great danger to them."],
      ["How many young does each have in ten years?", "A few hundred, if it lived so long, and two.", "How many of them grow up?", "Few mice, and nearly all elephants. Who can make up for a loss quickly?"],
      "Mice: many young, little care, fast recovery. Elephants: few young, much care, and a loss takes decades to heal."), ch=True)],
  exit=[
    N(1, "o3", "A cycle lasts 32 days. On about which day is ovulation?", 18, "", "32-14",
      ["Ovulation is about 14 days before the next period.", "$32 - 14$.", "18.", "Day 18."], "$32 - 14 = 18$."),
    LABEL(2, "o1", "Somebody has labelled this picture. Two of the names have been mixed up. Which two?", L_FEMALE, FP,
      ["Which part is the largest, and what grows in it?", "The womb, the uterus. Is it labelled so?", "And what is the small oval body at the side?", "1 and 3 have been mixed up."], "1 is the ovary and 3 the uterus: these two were mixed up.", ask="wrong", given=["uterus", "oviduct", "ovary", "cervix", "vagina"]),
    X(2, "o3", "What happens in the womb between two periods, and why does the next period come if no egg is fertilised?",
      "After a period the lining of the womb is thin. It grows again and gets thick and rich in blood vessels, so that a young embryo could settle in it and be fed. About 14 days before the next period an egg leaves the ovary. If it isn't fertilised, it dies after about a day. Then the thick lining isn't needed. It comes off and leaves the body with a little blood, and this is the next period.",
      ["The lining grows and gets thick again.", "It is there to feed a young embryo.", "An egg leaves the ovary at ovulation.", "Without fertilisation the lining isn't needed and comes off: the period."],
      ["What is the lining like right after a period?", "Thin.", "Why does it grow again?", "For a young embryo. And if none comes?"],
      "The lining grows for a possible embryo. If no egg is fertilised, it isn't needed and comes off."),
    C(2, "o2", "Why does a frog need thousands of eggs, and a cow only one calf?", [("Because frogs are so much smaller than cows", "A small lizard has only a few eggs."), ("*Because frog spawn gets no protection", "Yes: most eggs and tadpoles are eaten."), ("Because frogs live much longer than cows", "They don't."), ("Because calves are born in water", "They are born on land.")],
      ["Where does a calf grow at first?", "In its mother's body.", "And a tadpole?", "In the pond, among its enemies."], "Without protection most eggs are lost, so many are needed."),
    N(2, "o4", "A bird lays 4 eggs a year for 5 years. On average 2 of all these eggs become grown birds. What percentage is that?", 10, "%", "2/20*100",
      ["How many eggs are there in all?", "$4 \\times 5 = 20$.", "$2 \\div 20$.", "0.1, which is 10%."], "$2 \\div 20 = 10$%.")],
  prediction=PRED("length", "In a cycle of **28 days** the egg leaves the ovary on **day 14**.",
      "It comes later: on day 21, and not on day 14. The time from ovulation to the next period is nearly always about 14 days. What differs is the time before, in which the egg ripens. So in a cycle that is seven days longer the egg comes seven days later. “Always day 14” is one of the most common mistakes about the cycle.",
      "On the left is the womb from the front, with its red lining, the two tubes and the two ovaries. On the right you see how thick the lining is on each day. The pink stripe is the period. The green line shows the day on which the egg leaves the ovary.",
      frm=28, to=35, set={"day": 14, "met": 0}, question="Another cycle lasts **35 days**. What happens to the day of ovulation?", caption="From 28 to 35 days: when does the egg come now?"),
  inv=INV("How regular is a cycle?",
      "The cycle: six in a row, from the calendar of this lesson", "Length in days, from the first day of one period to the first day of the next",
      ["The same way of counting every time", "Each month with its right number of days"],
      ["Use the dates in the picture. They belong to Meera, who doesn't exist. Please don't ask anybody for private dates.", "Write the seven dates into your notebook: 4 January, 1 February, 3 March, 30 March, 28 April, 26 May, 24 June.", "Count the days from each date to the next one. Mind the lengths of the months. February has 28 days this year.", "Write the six lengths into the table.", "Work out the average, and find the shortest and the longest cycle.", "Say when the next period will probably begin, as a range and not as one day."],
      "This is a task with paper and pencil. A cycle is private: nobody has to talk about their own.",
      [("Cycle", ""), ("Length in days", "")],
      "How large is the difference between the longest and the shortest cycle? On which days of each cycle was ovulation likely? Why is a range more honest than a single date?"),
  sample=[[1, 28], [2, 30], [3, 27], [4, 29], [5, 28], [6, 29]],
  vocab=[("Puberty", "The time in which a child's body becomes an adult's."), ("Hormone", "A chemical messenger that travels in the blood."), ("Ovary", "Here egg cells ripen."), ("Testis (plural testes)", "Here sperm cells are made."),
         ("Uterus", "The womb: here a child grows."), ("Ovulation", "An egg cell leaves the ovary."), ("Menstruation", "The period: the lining of the womb leaves the body."), ("Fertilisation", "The joining of an egg cell with a sperm cell.")],
  judge=J("A jar of pickles has gone mouldy. The grandmother says that somebody must have touched it during her period.",
      "Zoya: “That may be so. Blood is dirty, and the dirt goes into the pickles through the air.”",
      "Aman: “Mould grows from spores. Somebody used a wet spoon, or there was too little oil and salt. Let us fill two jars and have them touched by different people.”",
      "b", "Aman is right, and he also knows how to find out: two equal jars, one difference. Experiments like this have been made, and it makes no difference who touches the jar. Water and air let the spores grow. The blood of a period stays in the pad and has nothing to do with the kitchen."),
  puzzle=("A queen bee can lay two kinds of eggs. From those that she fertilises come females: workers and new queens. From those that she doesn't fertilise come males, the drones. So a drone has a mother and no father. But he does have a grandfather! How can that be? And how many ancestors has a drone: parents, grandparents, great-grandparents?",
      "The drone has hatched from an egg that no sperm cell has joined. So he has only his mother's chromosomes, just half of a full set. His mother, the queen, came from a fertilised egg. She had a mother and a father, and her father is his grandfather. Now count. A drone has 1 parent: the queen. She has 2 parents, so he has 2 grandparents. His grandmother had 2 parents and his grandfather, a drone himself, had only 1, so there are 3 great-grandparents. Then come 5, 8, 13, and so on. Each number is the sum of the two before it. These are the Fibonacci numbers, which people in India knew from counting the rhythms of verses long before Fibonacci wrote about them. So a bee without a father has led us from biology to mathematics. Humans can't do this: without a sperm cell no human egg develops."),
  additional=[ADD("The four messengers of the cycle", "IGCSE 16.5",
      "The cycle is steered by four hormones. Two come from a gland under the brain, the **pituitary gland**, and two from the ovary.\n\n**FSH** (from the pituitary) lets an egg ripen in the ovary. **Oestrogen** (from the ripening egg's surroundings) builds up the lining. When there is much of it, it makes the pituitary send out **LH**, and a day later the egg leaves the ovary. What is left behind in the ovary makes **progesterone**, which keeps the lining thick.\n\nIf no egg is fertilised, progesterone falls after about two weeks. The lining comes off, and FSH begins a new round. In a pregnancy progesterone stays high, so there is no period and no new egg. The contraceptive pill makes use of this: its hormones pretend that the body is pregnant.",
      problems=[
        C(2, "o3", "Which hormone gives the signal for ovulation?", [("FSH", "It lets an egg ripen."), ("*LH", "Yes: a sharp peak of LH, and a day later the egg leaves."), ("Progesterone", "It keeps the lining thick afterwards."), ("Oestrogen", "It builds up the lining, and then calls for the right one.")],
          ["Two hormones come from the pituitary gland.", "One lets the egg ripen: FSH.", "The other one comes as a sharp peak.", "LH."], "A peak of LH sets the egg free."),
        C(3, "o3", "Why does a period come when progesterone falls?", [("Because the egg needs more room", "The egg is long gone."), ("*Because nothing keeps the lining thick any more", "Yes."), ("Because progesterone is the blood itself", "It is a messenger in the blood."), ("Because FSH dissolves the lining", "FSH lets a new egg ripen.")],
          ["What is the job of progesterone?", "It keeps the lining thick.", "What happens without it?", "The lining comes off."], "Progesterone holds the lining. When it falls, the lining comes off.")])],
  toolkit=("Handling information", "Dates are data, too. To count from one date to another, go to the **end of the month** first, then add the days of the **next** month: from 30 March to 28 April are $1 + 28 = 29$ days. Always say **what you count from**: here from first day to first day. And give a forecast as a **range**. “Between 21 and 24 July” tells people how sure you are. “On 22 July” sounds better and is worth less. If data belong to a person, **ask before you use them**, and leave the name out."))

set_topics(C12, {"o1": "bio.repro-organs", "o2": "bio.repro-organs", "o3": "bio.cycle", "o4": "bio.cycle"})
