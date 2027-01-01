"""Grade 9 Biology, C11 From flower to seed (NCERT Class 9 Ch 11; ICSE 9 Flowering Plants; IGCSE 16.2, 16.3). Two concepts: the pollen tube and
fertilisation; what becomes of the flower, how seeds travel, and why two parents give variety.
Facts: a maize silk may be 20 to 30 cm long, and a tube grows through it at about 1 cm an hour; a pea has 7 pairs of chromosomes; the hooks of a
burr gave a Swiss engineer the idea of the hook-and-loop fastener in 1941; Panchanan Maheshwari and his group in Delhi joined pollen and ovules in a
test tube. ICSE asks for double fertilisation and triple fusion. Written with NCERT's Chapter 11 (Exploration, 2026-27) at hand."""
from lib import *
from draw import P, ar, box, circ, dim, dot, gl, ic, ln, set_topics, tx
from bio import *
from math import cos, sin, pi

LAND = "As soon as pollen lands on the stigma, the egg cell is fertilised."
VEG = "A tomato is a vegetable and not a fruit."
SAME = "All the seeds of one pod are alike, because they have the same mother."
TUBE, FRUIT, FRUITE, PODC, PODE, PEA, PEAE = '#e08a2e', '#e2604e', '#a5322a', '#9fcf74', '#4f8f3a', '#7fbf4d', '#3f7f32'

# ---------- pictures ----------
def pistil(x, y, k=1.0, t=1.0, done=False):
    """A pistil cut lengthwise, its foot at (x, y). t: how far the tube has come, 0 to 1."""
    q = lambda pts: [(x + k * a, y + k * b) for a, b in pts]
    it = [blob(q([(-10, 150), (-9, 110), (-11, 70), (-30, 50), (-34, 24), (-20, 4), (0, 0), (20, 4), (34, 24), (30, 50), (11, 70), (9, 110), (10, 150)]), '#cfe8b0', OVAE, 2.2 * k ** .3), blob(q([(-17, 152), (-10, 160), (0, 162), (10, 160), (17, 152), (9, 146), (-9, 146)]), '#e3ee9a', '#8a9f35', 1.8), blob(oval(x, y + 30 * k, 23 * k, 22 * k, 0, 12), '#f3f8e4', '#8cb86a', 1.5)]
    it += [blob(oval(x + 4 * k, y + 28 * k, 11 * k, 13 * k, -12, 10), '#f2a65a' if done else '#ffffff', '#a85c12' if done else '#7f9a6a', 1.7), blob(oval(x + 2 * k, y + 32 * k, 3.4 * k, 3.4 * k, 0, 7), '#7a3d06' if done else '#d9487d', None)]
    path = [(2, 158), (1, 140), (-2, 118), (1, 96), (-1, 74), (-6, 56), (-4, 44), (1, 35)]; n = max(0, min(len(path), 1 + round(t * (len(path) - 1))))
    if t > 0: it.append(blob(q(path[:max(2, n)]), edge=TUBE, w=2.6 * k ** .4, open=True))
    return it + [blob(oval(x + 3 * k, y + 166 * k, 6.5 * k, 6.5 * k, 0, 9), POL, POLE, 1.5)], dict(grain=(x + 6 * k, y + 168 * k), stigma=(x + 13 * k, y + 153 * k), tube=(x - .5 * k, y + 106 * k), style=(x + 8 * k, y + 92 * k), ovary=(x + 29 * k, y + 20 * k), ovule=(x + 11 * k, y + 24 * k), egg=(x + 2 * k, y + 32 * k))
def journey():
    it = []
    for i, (t, d) in enumerate(((0, 0), (.5, 0), (1, 0), (1, 1))): it += pistil(46 + i * 98, 42, .72, t, d)[0]
    for i, (a, b) in enumerate((('1', 'lands'), ('2', 'grows a tube'), ('3', 'reaches the egg'), ('4', 'cells join'))): it += [tx(a, 46 + i * 98, 24, 2), tx(b, 46 + i * 98, 8)]
    return P(174, it, "Four steps. A grain of pollen lands on the stigma. It grows a tube down through the style. The tube reaches the egg cell in an ovule. The cells join, and the ovule begins to become a seed.", W=390)
JOURNEY = journey()
def pod(x, y, k=1.0, gaps=(2, 5), n=7):
    """A pea pod opened lengthwise, from its stalk at the left. gaps: places with an ovule that no tube reached."""
    q = lambda pts: [(x + k * a, y + k * b) for a, b in pts]
    it = [blob(q([(-34, 2), (-16, 0), (0, 0)]), edge=PODE, w=5 * k, open=True), *[blob(q([(-4, 0), (4, s * 14), (16, s * 18), (10, s * 6)]), SEP, SEPE, 1.5) for s in (-1, 1)], blob(q([(0, 0), (22, 17), (70, 23), (130, 22), (180, 13), (204, 2), (216, -4), (180, -14), (130, -21), (70, -22), (22, -16)]), PODC, PODE, 2.2), blob(q([(12, 0), (30, 11), (72, 16), (130, 15), (172, 8), (190, 0), (172, -8), (130, -14), (72, -15), (30, -10)]), '#dff0c4', '#7fae57', 1.4), blob(q([(212, -3), (222, 0), (230, 5)]), edge='#8a7434', w=3 * k, open=True)]
    X = [32 + i * 136 / (n - 1) + 4 for i in range(n)]
    for i, a in enumerate(X): it += [ln(q([(a, 13), (a, 8)]), 3, 1.5), blob(oval(x + k * a, y + k * (6 if i in gaps else 0), (3.4 if i in gaps else 10) * k, (2.6 if i in gaps else 9.4) * k, 0, 10), '#e9e2b4' if i in gaps else PEA, '#8a7a3a' if i in gaps else PEAE, 1.5)]
    return it, dict(seed=(x + k * X[3], y), empty=(x + k * X[gaps[0]], y + 6 * k), wall=(x + k * 108, y + 19 * k), style=(x + k * 226, y + 3 * k), sepal=(x + k * 12, y - 13 * k))
def becomes():
    f, fp = flower_cut(74, 46, .66); p_, pp = pod(212, 104, .82)
    it = [*f, *p_, ar(144, 104, 168, 104, 2, 3.4)]
    it += [*name('ovary', 138, 64, fp['ovary'], 'start'), *name('ovule', 138, 44, fp['ovule'], 'start'), *name('fruit: the pod', 300, 160, pp['wall'], 'middle'), *name('seed', 268, 52, pp['seed'], 'middle'), *name('no tube came', 318, 52, (212 + .82 * 149.3, 108), 'start'), tx('petals and stamens fall off', 74, 2, 1), tx('ovary → fruit, ovule → seed', 300, 2, 3)]
    return P(188, it, "On the left a flower cut in half, with its ovary and the ovules in it. On the right the pea pod that it has become. The ovary has become the fruit, the pod. The ovules have become seeds, the peas. Where no pollen tube came, a tiny empty ovule is left.", W=420)
BECOMES = becomes()
PL_, pl = pistil(164, 14, 1.06, .72)
L_PISTIL = P(206, PL_, "A pistil cut lengthwise, with a grain of pollen on top and numbered parts.", W=330)
PI = [('pollen grain', (74, 184), pl['grain'], 'the yellow ball at the very top', 'A flying or crawling guest brought it.', ['pollen', 'grain of pollen', 'grain']), ('stigma', (250, 190), pl['stigma'], 'the sticky pad at the top', 'The landing place.', []), ('pollen tube', (70, 112), pl['tube'], 'the thin orange line', 'It grows through the style.', ['tube']), ('ovule', (72, 30), pl['ovule'], 'the white body inside the swollen part', 'The egg cell sits in it.', ['ovules']), ('ovary', (254, 34), pl['ovary'], 'the swollen part at the bottom', 'It will be the fruit.', ['ovaries'])]
O_, op = pod(54, 86, 1.16)
L_POD = P(172, O_, "A pea pod opened lengthwise, with numbered parts.", W=352)
PP = [('seed', (192, 148), op['seed'], 'one of the large green balls', 'It has become this after fertilisation.', ['seeds', 'pea']), ('ovary wall', (262, 150), op['wall'], 'the green hull round the balls', 'It now protects the young plants.', ['wall of the ovary', 'pod', 'fruit wall', 'hull']), ('empty ovule', (116, 24), op['empty'], 'one of the tiny pale dots between the balls', 'No pollen tube came here.', ['ovule', 'unfertilised ovule']), ('sepals', (28, 32), op['sepal'], 'the small green leaves at the stalk', 'They once wrapped up the bud.', ['sepal']), ('style', (328, 34), op['style'], 'the dry point at the tip', 'The tubes once grew through it.', ['rest of the style'])]
def travel():
    it = []; X = [50, 148, 246, 344]
    it += [z for x, y, r in ((32, 92, -14), (64, 116, 10)) for z in (blob(oval(x, y, 4.4, 7.5, r, 8), '#8a5f34', '#4f3517', 1.4), *[blob(turn([(0, 7), (d * .5, 18), (d, 27)], x, y, r), edge='#9aa8b5', w=1.5, open=True) for d in (-18, -11, -4, 4, 11, 18)])] + [blob([(6, 74), (30, 68), (58, 76), (92, 70)], edge='#8fb0d8', w=2.2, open=True)]
    it += [blob(oval(148, 88, 27, 23, 8, 12), '#9c7440', '#5e431e', 2), *[blob([(128 + i * 9, 76 + (i % 2) * 2), (132 + i * 9, 90), (130 + i * 9, 102)], edge='#6f5226', w=1.5, open=True) for i in range(5)], blob([(106, 82), (122, 77), (138, 82), (156, 77), (174, 82), (192, 78), (192, 50), (106, 50)], '#9cc9ec', '#3f8fdc', 1.6)]
    it += [blob(oval(228, 98, 12, 12, 0, 12), '#8a6a3a', '#4f3a17', 1.6), *[blob([(228 + 11 * cos(a), 98 + 11 * sin(a)), (228 + 18 * cos(a), 98 + 18 * sin(a)), (228 + 19 * cos(a + .28), 98 + 19 * sin(a + .28))], edge='#4f3a17', w=1.7, open=True) for a in [i * pi / 5 for i in range(10)]], blob(oval(266, 76, 14, 12.5, 0, 11), '#d9483a', '#8f2019', 1.8), blob([(266, 88), (269, 99), (277, 104)], edge='#5c8f3f', w=2.4, open=True), blob(oval(266, 75, 4.6, 6, 0, 8), '#f4e3b0', '#a5843a', 1.3)]
    it += [blob([(318, 62), (322, 84), (336, 96), (334, 78)], PODC, PODE, 1.8), blob([(370, 62), (366, 84), (352, 96), (354, 78)], PODC, PODE, 1.8), *[blob(oval(a, b, 4.8, 4.6, 0, 8), '#8a5f34', '#4f3517', 1.3) for a, b in ((316, 112), (344, 124), (374, 114))], *[ln([p, r_], 2, 1.9) for p, r_ in (((334, 98), (321, 109)), ((344, 100), (344, 117)), ((354, 98), (369, 111)))]]
    for x, a, b in zip(X, ('by wind', 'by water', 'by animals', 'by bursting'), ('madar, drumstick', 'coconut, lotus', 'burr, mango', 'balsam, pea')): it += [tx(a, x, 24), tx(b, x, 8, 1)]
    return P(144, it, "Four ways for seeds to travel. By wind: seeds of madar with a tuft of silky hairs. By water: a coconut floating. By animals: a burr with hooks, and a sweet red fruit with a hard stone. By bursting: a dry pod that springs open and throws its seeds.", W=396)
TRAVEL = travel()
def mix():
    it = []; C = [MUM, '#f0a5c3', DAD, '#9db6f2']
    def pair(x, y, a, b, k=1.0): return [blob(roundbox(x - 8 * k, y - 12 * k, 6 * k, 24 * k, 3), C[a], '#33415c', 1), blob(roundbox(x + 2 * k, y - 12 * k, 6 * k, 24 * k, 3), C[b], '#33415c', 1)]
    for x, a, b, t in ((74, 0, 1, 'mother'), (236, 2, 3, 'father')): it += [blob(oval(x, 130, 30, 24, 0, 12), '#eaf5dc', '#5c8f3f', 1.8), *pair(x, 130, a, b), tx(t, x, 162)]
    for i, (a, b) in enumerate(((0, 2), (0, 3), (1, 2), (1, 3))): x = 34 + i * 81; it += [ln([[74, 105], [x, 74]], MUM and 5, 1), ln([[236, 105], [x, 74]], 5, 1), blob(oval(x, 52, 24, 20, 0, 12), '#fff3dd', '#b98a3a', 1.8), *pair(x, 52, a, b, .85)]
    return P(178, it + [tx('one pair of chromosomes, and already four different seeds', 155, 12, 3)], "Each parent has a pair of chromosomes that differ a little. Each seed gets one from its mother and one from its father. So there are four different combinations from one pair alone.", W=340)
MIX = mix()

C11 = pack2("C11", year="bio-g9", sim="tubes", covers=["bio.fertilisation", "bio.fruits"], prereq=["bio.pollination", "bio.meiosis"], focus="what happens after the pollen has landed, and how the seed gets away",
  outcomes=["I can describe the way from the pollen on the stigma to the seed.",
            "I can say what each part of a flower becomes, and recognise a fruit.",
            "I can match seeds with the way in which they travel, and explain why seeds of two parents differ.",
            "I can work with numbers of pollen grains, tubes and falling seeds."],
  hook="Open a pea pod. Most peas are round and green. But here and there between them you find a tiny flat dot where a pea should be. Or take the leaves off a cob of maize: in some places there is no grain, only a dent. Nobody has eaten it, and the plant wasn't ill. What is missing in these places?",
  reveal="A grain of pollen. A pea pod isn't filled as a whole. Each single pea needs a pollen grain of its own, which has grown a tube of its own to this one place. Where no tube arrived, the tiny ovule waited in vain and dried up. On a cob of maize you can even see the tubes' way: each of the long silks leads to just one grain. So you can count on a cob how well the wind did its work on a few days in summer. This week you follow a pollen grain on its last journey, and then the seed on its first.",
  core="After pollination a grain of pollen grows a **tube** through the style to an **ovule**. A male cell moves down in it and joins the **egg cell**: this is **fertilisation**. The new cell is the **zygote**. The ovule becomes a **seed** and the ovary a **fruit**. The fruit helps the seed to **travel**, by wind, water, animals or by bursting. And because each seed has **two parents**, each of them is a little different.",
  chapter=[
    SEC("The last stretch",
        "Landing on the stigma is only half the way. If the grain is of the right kind, the sticky juice wakes it up. Pollen of another kind of plant usually lies there and dries out. The right grain grows a fine **pollen tube** through the style and down into the **ovary**. There the **ovules** wait, each with an **egg cell**. The tube carries the **male cell** to it. When the two cells join, this is **fertilisation**, and the new cell is a **zygote**. In a pea the journey takes less than a day. In maize the tube grows through a silk as long as your hand. Heat, cold or drought can stop it on the way, and then there is no seed in spite of all the pollen.",
        figure=JOURNEY),
    SEC("The flower becomes a fruit",
        "Now the flower has done its work. Petals and stamens fall off. The zygote divides and becomes an **embryo**, a tiny plant with a root and a shoot. The **ovule** round it becomes a **seed**. The **ovary** grows and becomes the **fruit**. So a fruit is a ripe ovary with seeds in it, whether it is sweet or not: tomatoes, chillies, lady's fingers, cucumbers and pea pods are fruits. One tube is needed for each seed. Where none arrived, there is a gap. And where no seed develops at all, the whole ovary usually drops off, because a fruit without seeds would be wasted sugar.",
        figure=BECOMES),
    SEC("Off on a journey",
        "Under the mother plant it is dark, and her roots take the water. So seeds have to get away. Those that fly have hairs or wings. Those that float have a light, waterproof hull. Hooks cling to fur and trousers, and sweet flesh invites birds, bats and people, who drop the hard stone somewhere else. Some dry pods spring open and throw their seeds. Then the seed waits, sometimes for years. With water, air and warmth it **germinates**: the young plant comes out, and lives on its stored food until it has leaves of its own.",
        figure=TRAVEL),
    SEC("Why no two seeds are alike",
        "Egg cells and male cells come from **meiosis**. Each of them gets only one chromosome from each pair, and chance decides which. Then two of these mixtures meet. So every seed has a new combination. This **variation** is worth a lot: in a dry year or when a disease comes, some of the seedlings will do better than others, and life goes on. Panchanan Maheshwari, a botanist in Delhi, and his students even brought pollen and ovules together in a test tube, so that plants could be crossed which never would have done it by themselves.",
        figure=MIX)],
  points=["Pollination is the landing. Fertilisation is the joining of a male cell with an egg cell.",
          "One pollen tube for each ovule: no tube, no seed.",
          "Ovule → seed. Ovary → fruit. Petals and stamens fall off.",
          "Seeds travel by wind, water, animals or by bursting. Their shape shows how.",
          "Two parents and meiosis: every seed is a new mixture."],
  eqs=[("\\text{time} = \\frac{\\text{length of the style}}{\\text{speed of the tube}}", ""),
       ("\\text{share filled} = \\frac{\\text{seeds}}{\\text{seeds} + \\text{empty places}}", "The share of ovules that became seeds. Count them in a pod.")],
  mis=[(LAND, "A whole journey lies between. The tube has to grow through the style, for hours or even a day. If it gets too hot, too cold or too dry, it never arrives, and there is no seed in spite of the pollen."),
       (VEG, "In the kitchen it is a vegetable. For a biologist it is a fruit, because it has grown from an ovary and has seeds in it. Carrots, spinach and potatoes are not: they are root, leaf and stem."),
       (SAME, "They have the same mother, but each of them came from its own egg cell and its own pollen grain. Meiosis dealt the chromosomes anew for each. They are like brothers and sisters, not like twins.")],
  worked=[
    WX("How long does a maize tube grow?", "A silk of maize is 24 cm long. The pollen tube grows 1.0 cm an hour at 25 °C, but only 0.4 cm an hour at 15 °C. How long does it need in each case? The egg cell waits for about two days. Is that long enough?",
       [STEP("plan", "Time = length ÷ speed. Then compare with 48 hours."),
        STEP("solve", "At 25 °C: $24 \\div 1.0 = 24$ h."),
        STEP("solve", "At 15 °C: $24 \\div 0.4 = 60$ h."),
        STEP("solve", "24 h is less than 48 h: in time. 60 h is more: too late."),
        STEP("check", "That is why a cold week in the flowering time leaves cobs with many gaps, even if there was plenty of pollen.")],
       "24 h, in time; 60 h, too late", slip="Dividing speed by length. Then a longer silk would take less time.",
       figure=P(150, [blob([(40, 34), (70, 22), (170, 20), (214, 32), (232, 46), (214, 60), (170, 72), (70, 70), (40, 58)], '#f6dc7a', '#b98b12', 2), *[blob(oval(58 + c * 17, 33 + r * 13, 6.6, 5.4, 0, 8), '#f9e79b', '#c99a1e', 1.1) for c in range(9) for r in range(3)], *[blob([(60 + c * 17, 64), (120 + c * 12, 92 + c), (214 + c * 6, 98 + c * 2), (286 + c * 2, 84 + c * 5)], edge='#cfa85a', w=1.6, open=True) for c in range(0, 9, 2)], blob([(128, 64), (168, 96), (238, 102), (294, 94)], edge=TUBE, w=3, open=True), blob(oval(297, 94, 5.5, 5.5, 0, 8), POL, POLE, 1.4), tx('pollen', 306, 104, None, 'start'), tx('one silk, 24 cm', 214, 122, 2), tx('one grain of maize for each silk', 136, 2, 1)], "A cob of maize. From each grain a long thread, a silk, leads to the outside. On the tip of one silk sits a grain of pollen, and its tube grows along the 24 centimetres of the silk to one grain.", W=370)),
    WX("How good was the pollination?", "In ten pods Aisha counts 62 peas and 18 empty places. What percentage of the ovules became seeds? How many ovules has a pod on average?",
       [STEP("plan", "All ovules = peas + empty places. Share = peas ÷ all."),
        STEP("solve", "$62 + 18 = 80$ ovules."),
        STEP("solve", "$62 \\div 80 = 0.775$, which is 77.5%."),
        STEP("solve", "$80 \\div 10 = 8$ ovules in each pod."),
        STEP("check", "So about 6 of 8 places are filled. That fits what you see in a pod from the market.")],
       "77.5%; 8 ovules in a pod"),
    WX("What was it once?", "Say from which part of the flower each of these has come: (a) the juicy flesh of a tomato, (b) a pumpkin seed, (c) the green star on top of a brinjal, (d) the small dry thread at the tip of a young cucumber.",
       [STEP("plan", "Ovary → fruit, ovule → seed. What is left over from the other parts?"),
        STEP("solve", "(a) The ovary. (b) An ovule, with an embryo in it."),
        STEP("solve", "(c) The sepals: they stay on many fruits."),
        STEP("solve", "(d) The rest of the style, through which the tubes once grew."),
        STEP("check", "So every fruit has two ends: at one end the stalk with the sepals, at the other the rest of the style.")],
       "Ovary, ovule, sepals, style"),
    WX("How many different seeds?", "A pea has 7 pairs of chromosomes. How many different kinds of pollen can one plant make, if only the chromosomes are dealt out? How many different seeds can two such plants have?",
       [STEP("plan", "For each pair there are 2 choices. Multiply the choices. Then combine pollen and egg cell."),
        STEP("solve", "$2^7 = 128$ kinds of pollen, and 128 kinds of egg cells."),
        STEP("solve", "$128 \\times 128 = 16\\,384$ different combinations."),
        STEP("check", "For humans with 23 pairs it would be $2^{23} \\times 2^{23}$, about 70 million million. In truth there are even more, because pieces are swapped as well.")],
       "128 kinds of pollen; 16,384 different seeds",
       your_turn=(1, N(1, "o4", "A plant has 5 pairs of chromosomes. How many kinds of pollen can it make by dealing them out?", 32, "", "2^5",
           ["For each pair there are two choices.", "$2 \\times 2 \\times 2 \\times 2 \\times 2$.", "$2^5$.", "32."], "$2^5 = 32$.")))],
  problems=[
    # ---- Day 1: from pollen to seed ----
    D(1, LABEL(1, "o1", "A pistil a few hours after pollination. Name the numbered parts.", L_PISTIL, PI,
      ["Which part has come from another flower?", "The yellow ball at the top, and the line that grows out of it.", "The white body is inside the swollen part.", "1 pollen grain, 2 stigma, 3 pollen tube, 4 ovule, 5 ovary."], "1 pollen grain, 2 stigma, 3 pollen tube, 4 ovule, 5 ovary.", extra=["anther"])),
    D(1, C(1, "o1", "What is fertilisation?", [("A bee brings pollen to the flower", "That is pollination."), ("The pollen grain lands on the stigma", "That is pollination, too."), ("*A male cell joins with an egg cell", "Yes: deep inside an ovule."), ("The farmer puts fertiliser on the field", "The same word in English, but another thing.")],
      ["Which two cells does a new life with two parents need?", "A male cell and an egg cell.", "What do they have to do?", "Join to one cell, the zygote."], "Fertilisation is the joining of a male cell with an egg cell.")),
    D(1, O(1, "o1", "Put the steps in order.", ["Pollen lands on the stigma", "A tube grows through the style", "The male cell joins the egg cell", "The zygote divides and becomes an embryo", "The ovule ripens into a seed"],
      ["What comes first, landing or growing?", "Landing.", "What can begin only when the cells have joined?", "The embryo, and with it the seed."], "Landing, tube, joining, embryo, seed.")),
    D(1, N(1, "o4", "The style of a lily is 90 mm long. The pollen tube grows 3 mm an hour. How many hours does it need?", 30, "h", "90/3",
      ["Time = length ÷ speed.", "$90 \\div 3$.", "30.", "30 hours."], "$90 \\div 3 = 30$ h.")),
    D(1, S(2, "o2", "Kabir writes about a tomato. Which line is wrong?", ["It grew from the ovary of a flower.", "Each seed in it grew from an ovule.", "The green star on top is made of petals.", "So a tomato is a fruit."], 2, "The green star is made of the sepals. The petals were yellow and have fallen off.",
      ["What colour are the petals of a tomato flower?", "Yellow.", "Which green leaves does a flower have?", "The sepals: line 3 is wrong."], "Line 3: these are the sepals.")),
    D(1, X(3, "o1", "A gardener hangs paper bags over ten pumpkin flowers before they open. Into five of them he brushes pollen by hand. He takes the bags off two weeks later. What will he see on the ten stalks? Explain each result, and say what this has to do with fruit and seed.",
      "On the five stalks with pollen young pumpkins will have grown. The pollen grew tubes, the egg cells were fertilised, and the young seeds gave the ovary the signal to grow into a fruit. On the other five the flowers will have withered and dropped off with their tiny ovaries. No insect could reach them, so there was no pollen, no tube and no fertilisation. This shows that a plant doesn't build a fruit for nothing. It costs a lot of sugar, and without seeds inside it would be wasted.",
      ["With pollen: young fruits have grown.", "Explains tube and fertilisation.", "Without pollen: the flowers and ovaries drop off.", "Says that the ovary grows into a fruit only when seeds develop."],
      ["What couldn't get into the bags?", "Insects, and so no pollen.", "What happens to an ovary without fertilised ovules?", "It doesn't grow. It drops off."],
      "With pollen: fertilisation, seeds and fruit. Without: no tube, no seed, and the ovary drops off.")),
    D(1, N(3, "o4", "A maize plant has a cob with 600 ovules. Each silk catches a pollen grain with a chance of 95%, and 90% of the tubes arrive in time. How many grains of maize does the farmer find on the cob?", 513, "", "600*0.95*0.9",
      ["How many silks catch pollen?", "$600 \\times 0.95 = 570$.", "How many of these tubes arrive?", "$570 \\times 0.9 = 513$."], "$600 \\times 0.95 \\times 0.9 = 513$ grains."), ch=True),
    # ---- Day 2: fruit, travel, variety ----
    D(2, LABEL(2, "o2", "A pea pod, opened. Name the numbered parts by what they were in the flower or have become.", L_POD, PP,
      ["The large green balls are the young of the plant.", "The hull round them was once the wall of the ovary.", "What is left at the far tip?", "1 seed, 2 ovary wall, 3 empty ovule, 4 sepals, 5 style."], "1 seed, 2 ovary wall, 3 empty ovule, 4 sepals, 5 style.", extra=["petal"])),
    D(2, C(1, "o3", "You find a small dry fruit with many tiny hooks on your socks after a walk. How does this plant send its seeds away?", [("On the wind, far away", "Hooks don't help in the air."), ("On water, by floating", "It would need to be light and waterproof."), ("*On the fur of animals", "Yes: and on your socks."), ("By bursting when dry", "Then it would be empty.")],
      ["What do hooks do?", "They cling to fur and cloth.", "Who walks through the grass with fur?", "Dogs, goats, cows."], "Hooks cling to fur. An engineer who looked at such a burr invented the hook-and-loop fastener.")),
    D(2, C(2, "o2", "Which of these is a fruit for a biologist?", [("A carrot", "It is a root."), ("A cabbage", "It is made of leaves."), ("A potato", "It is a stem with eyes."), ("*A chilli", "Yes: it has grown from an ovary and is full of seeds.")],
      ["A fruit is a ripe ovary.", "So what must you find when you cut it?", "Seeds.", "Which of the four has seeds inside?"], "The chilli: it has seeds inside and comes from an ovary.")),
    D(2, N(2, "o4", "In eight pods you count 44 peas and 20 empty places. What percentage of the ovules became seeds?", 68.75, "%", "44/64*100",
      ["How many ovules were there in all?", "$44 + 20 = 64$.", "$44 \\div 64$.", "0.69, which is 69%."], "$44 \\div 64 = 0.6875$, about 69%.", tol=0.02)),
    D(2, C(2, "o3", "A mango tree bears fruit from pollen of many neighbours. Its owner sows 20 stones of it. What will the 20 young trees be like?", [("All like the mother tree, because it bore the fruit", "Half of the genes come from fathers."), ("All like one another, because they have one mother", "They have different fathers, and meiosis mixes anew each time."), ("*Each a little different from the others and from the mother", "Yes: 20 new mixtures."), ("Half of them like the mother and half like the father", "The genes are mixed in each of them.")],
      ["How many parents does each stone have?", "Two.", "Do two stones get the same genes from their mother?", "No: meiosis deals them out anew for each egg cell."], "Every seed is a new mixture of two parents.")),
    ADV(2, X(3, "o3", "Many fruits are green, hard and sour while their seeds are unripe, and turn red, soft and sweet at the very time when the seeds are ready. Chillies become hot instead. Birds don't taste the heat and swallow chilli seeds whole. Rats taste it, and their teeth would crush the seeds. Explain both with what the plant gains.",
      "The fruit is a reward for those who carry the seeds away. As long as the seeds aren't ready, it would be a loss if somebody ate them. So the fruit is green like the leaves and tastes bad. When the seeds are ready, red colour and sugar call the animals, and they drop the seeds far from the mother tree. The chilli chooses its guests. Birds swallow the seeds whole, fly far and drop them unharmed, so it suits the plant that they don't feel the heat. Rats would crush the seeds with their teeth, and the heat keeps them away. Plants whose fruit worked like this had more offspring, and so it has become common.",
      ["Unripe: not attractive, so that seeds aren't eaten too early.", "Ripe: colour and sugar attract carriers.", "Chilli: birds carry seeds unharmed and don't feel the heat.", "Chilli: rats would destroy the seeds, and the heat keeps them away."],
      ["What would happen if the fruit were eaten before the seeds are ready?", "The seeds would be lost.", "Who is a good carrier: one that swallows seeds, or one that chews them?", "One that swallows them. So whom should the heat keep away?"],
      "Ripe colour and sugar call carriers only when seeds are ready. The heat keeps out those who chew seeds and lets in birds.")),
    D(2, X(3, "o3", "Wild wheat drops its grains as soon as they are ripe, and each has a stiff hair that drills it into the soil. In the wheat of our fields the grains stay on the ear until they are threshed. About 10,000 years ago people began to gather and sow wild wheat. Explain how they changed it without knowing it, and why our wheat couldn't live without us.",
      "People could only harvest the grains that were still on the ear. Most plants had dropped theirs by then. But because every seed is a little different, there were a few plants whose grains stuck fast. Their grains ended up in the basket, and so they were sown the next year. This happened again every year, and the share of such plants grew until all were like that. Nobody had planned it. For a wild plant this would be a disaster: the grains would hang on the ear, sprout in a clump or be eaten. Our wheat can't send its seeds away any more. It needs people who thresh and sow.",
      ["Says that seeds vary, so a few plants kept their grains.", "Says that people harvested and sowed mostly these.", "Repeated over many years, this changed the wheat.", "Says that our wheat can't spread its seeds by itself."],
      ["Which grains ended up in the baskets?", "Those that hadn't fallen.", "Which ones were sown next year?", "Just these. What happens after a thousand years of this?"],
      "People harvested, and so sowed, the rare plants whose grains stayed on. In the end all were like that, and can no longer spread without us."), ch=True),
    # ---- Day 3: the model ----
    MODEL(N(1, "o4", "In the model choose 26 °C and 30 grains. After how many hours does the **first** tube arrive? Move the time until it says so.", 16, "h", "40/2.5",
      ["Set the temperature and the grains first.", "Then move the time slowly from 0.", "The fastest tube grows 2.5 mm an hour.", "$40 \\div 2.5 = 16$ hours."], "$40 \\div 2.5 = 16$ h.", tol=0.07)),
    MODEL(C(2, "o1", "Set 26 °C, 24 hours and **6 grains**. What do you find in the ovary?", [("All ten ovules will be seeds", "Count the orange ones."), ("*Six will be seeds, and four stay empty", "Yes: one tube for each ovule."), ("None, because six grains are too few", "Each grain counts by itself."), ("Six are empty, and four will be seeds", "It is the other way round.")],
      ["Look at the colours of the ovules.", "Orange ones have been reached.", "How many are white?", "Four: no tube was left for them."], "Six grains, six tubes, six seeds. Four ovules stay empty.")),
    D(3, N(2, "o4", "Now cool the flower down to 17 °C. How many hours does the fastest tube need?", 32, "h", "40/1.25",
      ["Read the speed in the line under the graph.", "1.2 or 1.3 mm an hour: half as fast as at 26 °C.", "$40 \\div 1.25$.", "32 hours."], "$40 \\div 1.25 = 32$ h: twice as long as at 26 °C.", tol=0.07), usesModel=True),
    D(3, C(2, "o4", "The graph shows how fast the pollen tubes of a plant grow at different temperatures. Summers are getting hotter. What should a farmer fear most?", [("A flowering time with nights of 20 °C", "There the tubes grow well."), ("A flowering time with days of 26 °C", "That is the best of all."), ("*A flowering time with days of 38 °C", "Yes: the tubes hardly grow, and there are few seeds."), ("A harvest time with days of 38 °C", "Then the seeds are there already.")],
      ["At which temperature is the curve highest?", "At about 26 °C.", "What is left of the speed at 38 °C?", "Hardly anything. When does this matter?"], "Near 40 °C hardly any tube grows. If this happens while the plants flower, seeds are missing.", ), figure=PLOT((5, 45, "temperature (°C)", 5), (0, 3, "speed of the tube (mm/h)", 1), [dict(line=[[5, 0], [8, 0], [12, .5], [16, 1.1], [20, 1.68], [23, 2.15], [26, 2.5], [29, 2.15], [32, 1.5], [35, .9], [38, .36], [40, 0], [45, 0]], c=2, w=2.6, smooth=True)], "How fast pollen tubes grow at different temperatures. Nothing grows below 8 degrees. The speed rises to 2.5 millimetres an hour at 26 degrees and falls to nothing at 40 degrees.", w=350, h=220)),
    D(3, K(2, "o4", "An ovary has 10 ovules. You put more and more pollen on the stigma and wait long enough. Which graph shows the **number of seeds**?", "number of seeds (up) against number of pollen grains (across)", ["rising-curve-down", "rising-line", "rising-curve-up", "falling-curve"], "rising-curve-down",
      "Yes: it rises at first, and levels off at ten.", {"rising-line": "Then 100 grains would give 100 seeds, in an ovary with ten ovules.", "rising-curve-up": "More grains can't give more seeds than there are ovules.", "falling-curve": "The first grains surely help."},
      ["How many seeds do 3 grains give?", "3. And 8 grains?", "8. And 50 grains?", "10, and not more: there are only ten ovules."], "It rises until all ovules are used, and then it stays.")),
    ADV(3, N(3, "o4", "A squash flower has 300 ovules. Each visit of a bee leaves 75 grains that grow good tubes, and only one grain in three is so lucky. How many **visits** are needed at least, if every ovule is to get a tube, and how many grains does the flower receive in these visits? Give the number of grains.", 900, "", "300*3",
      ["How many good tubes are needed?", "300, one for each ovule.", "75 good ones for each visit: $300 \\div 75 = 4$ visits.", "Only one in three is good: $300 \\times 3 = 900$ grains."], "4 visits, and $300 \\times 3 = 900$ grains. Growers therefore put beehives into the field.")),
    D(3, X(3, "o1", "In the model set 20 grains at 26 °C and move the time from 0 to 48 hours. Some tubes arrive at 16 hours and others only at 23 hours. Ten of the twenty come too late. Use this to explain why it is good for the plant when much more pollen lands on the stigma than it has ovules.",
      "The tubes don't all grow equally fast. When there are more of them than ovules, there is a race through the style, and the first ten win. So the seeds come from those grains whose tubes grew best. Their cells were probably healthy and well supplied, and the young plants get their genes. With only ten grains every one of them would win, even a weak one. Besides, some tubes get lost or stop, and with plenty of grains there is enough in reserve. So too much pollen isn't waste. It fills all the places and also makes a choice.",
      ["Reads that the tubes differ in speed.", "Says that only the first ones reach an ovule.", "Fast, healthy pollen wins, so the offspring get good genes.", "Spare grains make up for tubes that fail."],
      ["Do all tubes arrive at the same time?", "No: between 16 and 23 hours.", "Who gets the ten ovules?", "The first ten. What does that say about their cells?"],
      "More tubes than ovules means a race. The fittest pollen wins, and losses are made up for."), ch=True, usesModel=True),
    # ---- Day 4: the investigation ----
    D(4, DATA(2, "o4", "Use your own table. Plot the time of the fall against the length of the wings, and draw the best straight line. How many seconds does each extra centimetre of wing bring?", "slope", 0, 1, 0.15, "s",
      ["Wing length goes across, time goes up.", "Draw the best straight line.", "Gradient = rise ÷ run, in seconds for each centimetre.", "The gradient is {value} s for each centimetre."], "The gradient is {value} s for each centimetre of wing.", tol=0.12)),
    D(4, C(2, "o3", "Your seed with long wings falls for 2.0 s, and the one without wings for 0.7 s. A wind of 3 m/s blows. What do the wings bring?", [("*It lands about 4 m farther away", "Yes: 1.3 s longer in a wind of 3 m/s."), ("It lands about 1.3 m farther away", "1.3 is the extra time in seconds. Multiply it by the speed of the wind."), ("It lands at the same place, only later", "While it falls, the wind carries it along."), ("It flies upwards and never lands", "It falls more slowly, but it falls.")],
      ["How much longer is it in the air?", "$2.0 - 0.7 = 1.3$ s.", "How far does the wind carry it in this time?", "$3 \\times 1.3 = 3.9$ m."], "$3 \\times 1.3 \\approx 4$ m farther, out of the shade of the tree.")),
    TOOL(C(2, "o4", "You drop the same paper seed five times and get 1.6 s, 1.7 s, 1.5 s, 1.6 s and 0.9 s. In the last one it bumped into the table. What do you do?", [("Take the mean of all five, because every value counts", "The bump isn't part of the fall."), ("*Leave out the last one, say why, and do it once more", "Yes: with a reason that you write down."), ("Leave it out and tell nobody, so that it looks good", "Hiding it is dishonest."), ("Take only the largest value, as it is the safest", "The largest has an error, too.")],
      ["Was the last fall free?", "No: it was stopped by the table.", "May you leave a value out?", "Only for a reason that you know, and you have to say so."], "A value may be left out if you know what went wrong, and if you write it down.")),
    D(4, X(2, "o3", "Look at two seeds: one of the drumstick tree with three thin paper wings, and one of the coconut palm in a thick, fibrous hull. Explain for each how it travels, and name two features that help it.",
      "The seed of the drumstick tree travels with the wind. It is light, and its three thin wings slow its fall and make it spin, so it stays in the air longer and is carried away from the tree. The coconut travels by water. Its hull is full of fibres with air between them, so it floats, and the outer skin is waterproof, so the seed isn't spoilt by salt water for weeks. It also has food and water inside for the young plant on a bare beach.",
      ["Drumstick: by wind.", "Drumstick: light, or wings that slow the fall.", "Coconut: by water.", "Coconut: fibres with air let it float, or the skin keeps water out, or it has its own food."],
      ["Which of them can stay in the air?", "The one with wings.", "What lets the coconut float?", "The air between its fibres."],
      "Drumstick: wind, light, with wings. Coconut: water, a hull with air, waterproof.")),
    ADV(4, M("Somebody counted how often bees visited pumpkin flowers, and later weighed the pumpkins.",
      [N(2, "o4", "How many seeds did one visit bring on average in the flowers with **4** visits?", 40, "", "160/4",
         ["Read the row with 4 visits.", "160 seeds.", "$160 \\div 4$.", "40 seeds for each visit."], "$160 \\div 4 = 40$."),
       C(3, "o1", "From 16 to 24 visits the number of seeds hardly grew. Why?", [("Too many bees harm the flower", "The numbers don't fall."), ("*By then nearly every ovule had its tube", "Yes: about 400 ovules."), ("The later bees carried no pollen", "They did, but it found nothing to do.")],
         ["How many ovules could there be?", "About 400.", "How many of them had a tube after 16 visits?", "390: nearly all."], "There are only about 400 ovules. After 16 visits nearly all are used.")],
      table=TABLE(["Visits of bees", "Seeds", "Mass of the pumpkin (kg)"], [["1", "40", "0.6"], ["4", "160", "1.5"], ["8", "300", "2.4"], ["16", "390", "2.9"], ["24", "400", "3.0"]]))),
    D(4, E(1, "o4", "A tree sends out seeds that fall at 1 m/s from a height of 15 m. A wind of 4 m/s blows. Estimate how many metres from the tree they land.", 60, "m", 1.4, ["How long do they fall?", "$15 \\div 1 = 15$ s.", "How far does the wind carry them in 15 s?", "$4 \\times 15 = 60$ m."], "$15 \\times 4 = 60$ m.")),
    D(4, X(3, "o2", "Look closely at a strawberry. The red part has no seeds inside, but there are many small yellow grains on the outside. Cut one of the grains open and you find a seed in a thin shell. So what is the fruit here? Use the rule “the ovary becomes the fruit” to work it out. What then is the red part?",
      "The fruit grows from the ovary and has the seed inside. In a strawberry the seed sits inside the small yellow grain, so each of these grains is a fruit with a dry shell. A strawberry flower must have had many ovaries, one for each grain. The red, juicy part has no seed in it, so it can't be an ovary. It must have come from another part of the flower: from its base, on which all the ovaries sat. It swelled up and turned red and sweet, so that birds would eat it and carry off the little fruits. That explains the dents in some strawberries: where ovules weren't fertilised, the base didn't swell.",
      ["States that the fruit is what has grown from the ovary, with the seed inside.", "Concludes that each yellow grain is a fruit.", "Concludes that the flower had many ovaries.", "Says that the red part is the swollen base of the flower, which attracts animals."],
      ["Where exactly is the seed?", "Inside the yellow grain.", "So what has grown from the ovary?", "The shell of the grain. What is left for the red part?"],
      "Each yellow grain is a fruit from its own ovary. The red part is the swollen base of the flower, which calls birds."), ch=True)],
  exit=[
    C(1, "o2", "What does an ovule become after fertilisation?", [("A fruit", "That is what the ovary becomes."), ("*A seed", "Yes."), ("A petal", "Petals fall off."), ("A pollen tube", "It grows from the pollen.")],
      ["Where does the egg cell sit?", "In the ovule.", "What grows from the egg cell?", "An embryo. What do you call an embryo with its coat?"], "Ovule → seed, ovary → fruit."),
    LABEL(2, "o1", "Somebody has labelled this pistil. Two of the names have been mixed up. Which two?", L_PISTIL, PI,
      ["Where does the pollen land?", "On the pad at the top: the stigma.", "And what is the swollen part at the bottom?", "2 and 5 have been mixed up."], "2 is the stigma and 5 the ovary: these two were mixed up.", ask="wrong", given=["pollen grain", "ovary", "pollen tube", "ovule", "stigma"]),
    N(2, "o4", "A style is 36 mm long, and the tube grows 1.5 mm an hour. How many hours does it need?", 24, "h", "36/1.5",
      ["Time = length ÷ speed.", "$36 \\div 1.5$.", "That is the same as $72 \\div 3$.", "24 hours."], "$36 \\div 1.5 = 24$ h."),
    C(2, "o3", "A seed is light and has a tuft of long silky hairs. How does it travel?", [("By water", "The hairs would get wet and stick together."), ("In the gut of a bird", "Birds look for sweet flesh."), ("*By wind", "Yes: the hairs slow its fall."), ("By bursting", "The pod throws smooth, heavy seeds.")],
      ["What do long hairs do in the air?", "They slow the fall.", "Who can carry it far in this time?", "The wind."], "Hairs work like a parachute: the wind carries it."),
    X(2, "o3", "Why do the seeds of one pod grow into plants that are a little different from each other? Why is this good for the species?",
      "Each pea came from its own egg cell and its own pollen grain. In meiosis the chromosomes are dealt out by chance, so no two of these cells have the same genes, and each seed is a new mixture of two parents. This is good for the species, because conditions change. In a dry summer or when a disease comes, some of the plants are better suited than others and survive. If all were the same, all could die at once.",
      ["Each seed has its own egg cell and its own pollen grain.", "Meiosis deals out the chromosomes by chance, or two parents mix.", "Conditions can change: drought, disease, cold.", "Some of the different plants survive."],
      ["How many egg cells and pollen grains are needed for seven peas?", "Seven of each.", "Are they all alike?", "No: meiosis mixes. What does variety help against?"],
      "Each seed is a new mixture from meiosis and two parents. When conditions change, some of them survive.")],
  prediction=PRED("grains", "An ovary has **10 ovules**. After 24 hours at 26 °C, **15 grains** of pollen have given **10 seeds**.",
      "There are still 10 seeds. 30 tubes have grown down, but there are only ten ovules, and each of them takes just one tube. The first ten win, and the other twenty come for nothing. Now go the other way and try 5 grains: there are 5 seeds, and five ovules stay empty. So below ten grains the pollen sets the limit, and above ten the ovules do.",
      "On the left is a pistil, cut lengthwise. Grains of pollen lie on top, and each grows an orange tube down through the style. An ovule that a tube has reached turns orange: it will be a seed. On the right you see how long the fastest and the slowest tube are.",
      frm=15, to=30, set={"hours": 24, "temp": 26}, question="Now **30 grains** land on the stigma, twice as many. What happens to the number of seeds?", caption="From 15 to 30 grains: how many seeds are there?"),
  inv=INV("Do long wings keep a seed in the air longer?",
      "Length of the two wings: 4, 6, 8 and 10 cm", "Time of the fall from 2 m, in seconds",
      ["The same paper and the same width", "The same paper clip", "The same height, measured with a tape", "No fan and no open window"],
      ["Cut four strips of paper, each 4 cm wide and 20 cm long. From the top cut each one down the middle: 4 cm deep in the first, then 6, 8 and 10 cm. These are the wings.", "Fold the two wings to opposite sides. Fold the lower part narrow, and fix a paper clip at its end. This is the seed.", "Mark a height of 2 m on a wall. An adult holds the seed there, or you stand on the floor and somebody tall lets it go.", "Let it fall, and take the time. It spins like the seed of a drumstick or a maple.", "Do this three times for each length, and take the mean.", "Plot the time against the length of the wings."],
      "Don't climb onto chairs or tables. Let somebody tall drop the seeds, or use a lower height for all of them.",
      [("Wing length", "cm"), ("Mean time of fall", "s")],
      "How much longer does the seed stay in the air for each centimetre of wing? What would a wind of 3 m/s make of this? Could the wings be too long?"),
  sample=[[4, 1.1], [6, 1.4], [8, 1.7], [10, 2.0]],
  vocab=[("Pollen tube", "A fine tube that grows from a pollen grain through the style to an ovule."), ("Fertilisation", "The joining of a male cell with an egg cell."), ("Zygote", "The first cell of a new living thing with two parents."), ("Embryo", "The tiny young plant in the seed."),
         ("Fruit", "A ripe ovary with seeds in it."), ("Seed dispersal", "The ways in which seeds get away from their mother plant."), ("Variation", "The differences between living things of one kind."), ("Germinate", "To sprout: the young plant comes out of the seed.")],
  judge=J("In a greenhouse with tomatoes there were hardly any fruits, although the plants were full of flowers. The windows were closed because of the cold wind.",
      "Zoya: “The plants need more fertiliser. Then the flowers will be fertilised.”",
      "Aman: “Nothing shakes the flowers in there, no wind and no bees. Open the windows on warm days, or put a hive of bumblebees inside.”",
      "b", "Aman is right. Tomato flowers release their pollen only when they are shaken. Without wind or bees it doesn't reach the stigma, so there is no tube, no seed and no fruit. Zoya has been misled by a word: fertiliser is food for plants, and fertilisation is the joining of two cells."),
  puzzle=("You eat a wonderfully sweet apple, and you sow its pips. After eight years of waiting one of the trees bears fruit at last, and the apples are small and sour. You try another pip, and another. They are all sour, and each in its own way. Has the apple cheated you? And how do orchards get ten thousand trees that all bear the same sweet apple?",
      "The apple hasn't cheated. It was the fruit of its mother, grown from her ovary, and so it tasted as her apples always do. But the pips inside aren't her alone. An apple tree can't be fertilised with its own pollen. A bee had to bring some from another variety. So each pip is a new mixture of two different trees, dealt out by chance. A sweet, large, crisp apple needs many genes that fit together by luck, and a new deal nearly always breaks this luck up. Among ten thousand seedlings there is perhaps one that is worth keeping. When people find such a tree, they never sow it again. They cut twigs from it and graft them onto other roots, and thus the lucky deal is kept for ever: a clone with one parent. So both ways are needed. Two parents find something new. One parent keeps it."),
  additional=[ADD("Two joinings in one ovule", "ICSE 9 Flowering Plants",
      "The story has a second half, and ICSE asks for it. A pollen tube carries not one but **two male cells**.\n\nThe first joins with the **egg cell** and makes the **zygote**, which has two sets of chromosomes. From it grows the embryo.\n\nThe second joins with two other nuclei in the middle of the ovule, the **polar nuclei**. Three nuclei become one, so this is called **triple fusion**. The new cell has three sets of chromosomes and grows into the **endosperm**, the store of food for the young plant. The white flour in a grain of wheat or rice is endosperm.\n\nBecause there are two joinings, this is called **double fertilisation**. Only flowering plants do it. The advantage is that the food is stored only when there is an embryo that needs it.",
      problems=[
        C(1, "o1", "What grows from the joining of a male cell with the two polar nuclei?", [("The embryo", "It comes from the egg cell."), ("*The endosperm", "Yes: by triple fusion."), ("The coat of the seed", "It comes from the skin of the ovule."), ("The fruit", "It comes from the ovary.")],
          ["How many nuclei join here?", "Three: triple fusion.", "What does a young plant need in its first days?", "Food."], "Triple fusion makes the endosperm."),
        N(2, "o4", "In maize an egg cell has 10 chromosomes, and so has each polar nucleus and each male cell. How many chromosomes has a cell of the endosperm?", 30, "", "10*3",
          ["Which nuclei join to make the endosperm?", "Two polar nuclei and one male cell.", "$10 + 10 + 10$.", "30. The embryo has 20."], "$10 + 10 + 10 = 30$ chromosomes.")])],
  toolkit=("Repeat readings and averages", "One fall tells you little: you press the button a little early or late, or the seed bumps into something. So let it fall **three times** and take the **mean**. Look at the values first. If one lies far from the others, ask **what went wrong**. If you know the reason, leave it out, **write down why**, and do it once more. If you find no reason, keep it, and take more readings. Never leave a value out only because you don't like it."))

set_topics(C11, {"o1": "bio.fertilisation", "o2": "bio.fruits", "o3": "bio.fruits", "o4": "bio.fertilisation"})
