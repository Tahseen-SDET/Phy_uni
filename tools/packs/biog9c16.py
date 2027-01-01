"""Grade 9 Biology, C16 The plant kingdom (NCERT Class 9 Ch 12, CBSE experiment 8; IGCSE 1.3).
Two concepts: algae, mosses and ferns; plants with cones and plants with flowers.
Facts: about 12,000 species of ferns and their relatives, 20,000 of mosses and liverworts, 1000 of plants with cones, 300,000 of plants with flowers; the tallest
tree is a coast redwood of 116 m; a fern can shed some 50 million spores; Wollemi pine found in 1994; the first land plants are about 470 million years old.
Written with NCERT's Chapter 12 (Exploration, 2026-27) at hand."""
from lib import *
from draw import P, ar, box, circ, dim, dot, gl, ic, ln, set_topics, sw, tx
from bio import *
from life import *
from math import cos, pi, sin

FLOWERS = "Every plant has flowers and makes seeds."
MOSSROOT = "Mosses have roots like other plants."
NEEDLE = "Pines are trees without seeds, because they have no fruit."
WATERB = '#a9d8ea'

# ---------- pictures ----------
def five():
    X = [38, 116, 198, 284, 370]; it = [sw(4, 66, 68, 76, WATERB), *spirogyra(38, 116, .58, 8), *spirogyra(38, 92, .58, -6), *moss(116, 80, 1.0), *fern(198, 94, .68), *pine(284, 66, .78), *mustard(370, 90, .78)]
    for x, a, b, c in zip(X, ('algae', 'mosses', 'ferns', 'with cones', 'with flowers'), ('no stem,', 'small leaves,', 'pipes,', 'pipes,', 'pipes,'), ('no leaves', 'no pipes', 'no seeds', 'naked seeds', 'seeds in fruits')): it += [tx(a, x, 42), tx(b, x, 23, 1), tx(c, x, 4, 1)]
    return P(162, it, "The five groups of plants. Algae in the water: no stem, no leaves. Mosses: small leaves, no pipes. Ferns: pipes, no seeds. Plants with cones: pipes, naked seeds. Plants with flowers: pipes, seeds in fruits.", W=412)
FIVE = five()
def moss_big(words=True):
    it = [*thin(moss(118, 54, 1.75, 2), 2.2)]; s = dict(capsule=(118 + 1.75 * -5, 54 + 1.75 * 62), stalk=(118 + 1.75 * -9, 54 + 1.75 * 44), leaf=(118 + 1.75 * 16, 54 + 1.75 * 20), threads=(118 + 1.75 * 14, 54 - 15))
    if words: it += [*name('case with spores', 176, 168, s['capsule'], 'start'), *name('thin stalk', 176, 136, s['stalk'], 'start'), *name('small thin leaves', 176, 98, s['leaf'], 'start'), *name('threads: hold on, no roots', 176, 40, s['threads'], 'start')]
    return it, s
MB_, msp = moss_big()
def fern_big():
    it = [*frond(70, 70, .98, 62, 9), *frond(74, 70, .76, 98, 8), L([(80, 68), (100, 90), (122, 100), (132, 90), (126, 82), (119, 89)], 0, 0, 0, 1, '#7fbf5a', 3.6), B([(-28, -4), (-10, 0), (12, -2), (28, -8), (14, -13), (-10, -11), (-28, -12)], 78, 72, 0, 1.15, '#a5764a', '#6b4a28', 1.8), *[L([(a, 60), (a + d * .5, 46), (a + d, 28)], 0, 0, 0, 1, '#a5824a', 1.7) for a in (60, 78, 94) for d in (-7, 3)]]
    return it
L_FERN = P(176, fern_big(), "A fern with its roots, with numbered places.", W=260)
FP = [('leaf', (36, 150), (66, 128), 'the large green part with many small blades', 'It makes sugar, and it carries the spores.', ['leaves', 'frond']), ('young leaf', (168, 112), (126, 97), 'the part that is rolled up like a watch spring', 'It unrolls as it grows.', ['rolled leaf', 'rolled young leaf', 'fiddlehead']), ('stem', (150, 54), (102, 64), 'the thick brown part, lying flat', 'In ferns it mostly lies under the ground.', ['underground stem', 'rhizome']), ('roots', (34, 36), (62, 40), 'the thin lines at the bottom', 'They take up water.', ['root', 'true roots'])]
MOSSF = P(190, MB_, "Two small moss plants, enlarged. Each has thin leaves round a short stem. From one rises a thin stalk with a case full of spores. At the bottom are fine threads that hold the moss but aren't roots.", W=344)
def fern_under():
    it = [*frond(14, 62, 1.25, 8, 9, dots=True), ln([[98, 84], [214, 112]], 5, 1.5), ln([[98, 66], [214, 38]], 5, 1.5), circ(246, 74, 44, 5, False, w=3), B([(-34, -12), (0, 24), (34, 20), (20, -4), (4, -26)], 246, 74, 0, 1, '#8cc870', GREENE, 1.6)]
    it += [z for a, b in ((232, 78), (246, 84), (260, 82), (244, 66)) for z in [blob(oval(a + 4.4 * cos(t), b + 4.4 * sin(t), 2.6, 2.6, 0, 6), '#a5672f', '#5a3314', .9) for t in (.3, 1.6, 2.9, 4.1, 5.3)]]
    it += [tx('the underside of a leaf', 80, 14), tx('heaps of spore cases', 246, 14)]
    return P(134, it, "The underside of a fern leaf with rows of brown dots. One part is enlarged: each dot is a heap of small brown spore cases.", W=316)
SORI = fern_under()
def coneseed():
    it = [*cone(54, 88, 1.35), B([(0, 0), (8, 10), (26, 14), (44, 8), (46, -4), (30, -10), (8, -8)], 128, 92, 0, 1, '#c9945a', '#5a3a1a', 2), B([(10, 2), (16, 7), (23, 3), (20, -3), (13, -3)], 130, 92, 0, 1, '#5a3a1a', '#33200d', 1.2), B([(22, 4), (40, 9), (42, 0), (22, -1)], 130, 92, 0, 1, '#ead2a8', '#8a6a3a', 1.1), tx('a cone', 54, 34), tx('one scale', 152, 54), *name('seed, lying open', 152, 124, (147, 94)), ln([[204, 20], [204, 140]], 5, 1.4)]
    it += [blob(oval(292, 90, 44, 40, 0, 13), '#f2a93b', '#a8701a', 2.4), blob(oval(292, 88, 36, 32, 0, 13), '#fbd27a', None), blob(oval(292, 86, 21, 14, 8, 10), '#e9cfa0', '#8a6a3a', 2), blob(oval(292, 86, 14, 8, 8, 9), '#f8efdc', '#a58a5a', 1.2), blob([(292, 129), (293, 139)], edge='#6b4a28', w=3.4, open=True), *name('fruit', 248, 138, (264, 116)), *name('seed, shut in', 330, 32, (300, 84)), tx('a mango, cut open', 282, 14)]
    return P(152, it, "On the left a pine cone, and one of its scales with a winged seed that lies open on it. On the right a mango cut open: the seed is shut in inside the fruit.", W=376)
CONES = coneseed()
def monodi():
    it = []
    for X, two in ((84, False), (278, True)):
        g = '#7fb552'
        if two: it += [blob([(X - 62, 76), (X - 84, 98), (X - 70, 126), (X - 54, 138), (X - 38, 126), (X - 26, 98), (X - 46, 76)], g, GREENE, 2), L([(X - 54, 62), (X - 54, 134)], 0, 0, 0, 1, '#e6f3cf', 2), *[L(q, 0, 0, 0, 1, '#e6f3cf', 1.3) for q in ([(X - 54, 84), (X - 72, 96)], [(X - 54, 84), (X - 37, 96)], [(X - 54, 100), (X - 72, 114)], [(X - 54, 100), (X - 37, 114)], [(X - 65, 92), (X - 74, 90)], [(X - 44, 92), (X - 34, 89)], [(X - 64, 108), (X - 64, 118)], [(X - 44, 109), (X - 43, 119)])]]
        else: it += [blob([(X - 66, 68), (X - 70, 100), (X - 60, 142), (X - 54, 146), (X - 48, 142), (X - 38, 100), (X - 42, 68)], g, GREENE, 2), *[L([(X - 54 + d * 1.1, 72), (X - 54 + d * 1.4, 104), (X - 54 + d * .3, 140)], 0, 0, 0, 1, '#e6f3cf', 1.4) for d in (-8, -4, 0, 4, 8)]]
        n = 5 if two else 3
        for i in range(n): a = pi / 2 + i * 2 * pi / n; it.append(B([(3, 0), (11, 7), (22, 6), (27, 0), (22, -6), (11, -7)], X + 14, 112, a * 180 / pi, .82, '#f08aa4' if two else '#f4b942', '#a93c5f' if two else '#a8701a', 1.6))
        it.append(blob(oval(X + 14, 112, 4.5, 4.5, 0, 8), '#f7e08a', '#a8801a', 1.2))
        R = lambda p: [(X + 74 + a, 112 + b) for a, b in p]
        it += [L(R([(0, 26), (0, 0), (1, -26)]), 0, 0, 0, 1, '#a5824a', 4), *[L(R([(0, v), (s * 9, v - 7), (s * 15, v - 16)]), 0, 0, 0, 1, '#a5824a', 1.6) for v, s in ((14, 1), (8, -1), (0, 1), (-6, -1))]] if two else [L(R([(d * .2, 26), (d * .7, 6), (d, -24)]), 0, 0, 0, 1, '#a5824a', 2) for d in (-14, -8, -2, 4, 10, 16)]
        it += [tx('leaf', X - 54, 48), tx('petals', X + 14, 66), tx('roots', X + 74, 66), tx('one seed leaf' if not two else 'two seed leaves', X, 22), tx('rice, maize, banana' if not two else 'pea, mango, neem', X, 6, 1)]
    it += [tx('straight', 30, 160, 2), tx('in threes', 98, 160, 2), tx('a tuft', 158, 160, 2), tx('a net', 224, 160, 2), tx('in fives', 292, 160, 2), tx('main root', 354, 160, 2)]
    return P(176, it, "Plants with one seed leaf and plants with two. One seed leaf, such as rice, maize and banana: leaves with straight veins, petals in threes, a tuft of roots. Two seed leaves, such as pea, mango and neem: veins in a net, petals in fives, one main root with branches.", W=392)
MONO = monodi()

C16 = pack2("C16", year="bio-g9", sim="landward", covers=["bio.land-plants", "bio.seed-plants"], prereq=["bio.naming", "bio.xylem-phloem", "bio.pollination"], focus="how plants left the water, step by step",
  outcomes=["I can tell algae, mosses, ferns, plants with cones and plants with flowers apart by what they have and what they lack.",
            "I can explain how pipes, pollen and seeds made plants less tied to water.",
            "I can tell plants with one seed leaf from plants with two.",
            "I can work with numbers of species, heights and spores."],
  hook="A carpet of moss on a wall is two centimetres high. Even the tallest moss in the world hardly reaches up to your knee. In a forest in California stands a redwood tree of 116 metres, as high as a building of 35 floors. Both are plants, both are green, and both live on light, air and water. What does the tree have that the moss lacks?",
  reveal="Pipes. A moss has no xylem. Water has to creep from cell to cell or along the outside. That is slow, so most mosses stay a few centimetres low. A tree has millions of fine pipes of dead cells that carry water to the topmost leaf, and their walls of wood hold the tree up. There is a second difference. The male cells of a moss must swim to the egg, so it needs a film of water. The redwood sends its pollen through the air and packs its young plants into seeds. This week you follow plants on their way from the pond to the dry hill.",
  core="Plants are sorted by three questions: has it **pipes** for water and food? Does it make **seeds**? Are the seeds shut up in a **fruit**? **Algae** and **mosses** have no pipes. **Ferns** have pipes but no seeds. **Plants with cones** have naked seeds. **Plants with flowers** have seeds in fruits. From group to group plants became less tied to water. Today nine out of ten species of land plants have flowers.",
  chapter=[
    SEC("Algae: plants of the water",
        "Algae are the simplest plants. They have no root, stem or leaf, only a soft green body. They don't need these parts, because water, minerals and light reach every cell from all sides, and the water carries them. The green threads in a pond are often *Spirogyra*, whose green bodies are wound like a spring. Sea lettuce looks like a leaf, and brown algae in the sea can be 50 m long, although many biologists count these with the protists. In books you find algae under the name **Thallophyta**. About 470 million years ago some green algae at the edge of the water began to live on land.",
        figure=FIVE),
    SEC("Mosses: with one foot in the water",
        "Mosses and liverworts, the **Bryophyta**, live on land but need water again and again. They have small leaves and a stem, but no xylem and no phloem, so they stay low. Fine threads hold them to the ground. These aren't true roots, and the moss takes up water through its whole surface. For reproduction the male cells must **swim** through rain or dew to the egg. Then a stalk grows with a case full of spores. So mosses have been nicknamed the frogs among the plants. Many can dry out until they are brown and brittle, and turn green again with the next rain.",
        figure=MOSSF),
    SEC("Ferns: the first with pipes",
        "Ferns, the **Pteridophyta**, have true roots, a stem and leaves, and through all of them run xylem and phloem. So they can grow tall: tree ferns reach 10 m and more. Once whole forests of them stood in swamps, and our coal comes from these. But ferns have no flowers and no seeds. Look at the underside of a leaf: the brown dots are heaps of cases with spores. A spore grows into a small green heart, no larger than a fingernail. On it the male cells swim to the egg. So ferns, too, need a wet place once in their lives, and you find them mostly in the shade.",
        figure=SORI),
    SEC("Cones: pollen and seeds",
        "Pines, deodars and cycads, the **Gymnosperms**, have two new things. Their **pollen** carries the male cells through the air, so no water is needed. And the young plant gets a packed lunch and a coat: it lies in a **seed** that can wait for months until rain comes. The seeds lie open on the scales of a cone, which is what the Greek name means: naked seed. Most of these plants are evergreen trees with needles. A needle has little surface and a thick skin, so it loses little water, and snow slides off it. Only about 1000 species are left, but they cover huge lands in the north and high in the Himalayas.",
        figure=CONES),
    SEC("Flowers and fruits: the winners",
        "The **Angiosperms** have flowers that lure insects and birds, and their seeds lie shut up in an ovary, which becomes the fruit. Animals eat it and carry the seeds away. With about 300,000 species they are by far the largest group, from duckweed of 1 mm to the banyan. Nearly all we eat comes from them. They are divided by the number of **seed leaves** in the young plant. With **one**: grasses, palms, banana, with straight veins in the leaves and a tuft of roots. With **two**: pea, mango, neem, with a net of veins and a main root.",
        figure=MONO)],
  points=["No pipes: algae and mosses. Pipes, no seeds: ferns. Naked seeds: plants with cones. Seeds in fruits: plants with flowers.",
          "Mosses and ferns need water for their swimming male cells. Pollen does without it.",
          "A seed holds a young plant with food and a coat, and can wait.",
          "One seed leaf: straight veins, petals in threes, a tuft of roots. Two: net of veins, petals in fours or fives, a main root."],
  eqs=[("\\text{share} = \\frac{\\text{number of species in the group}}{\\text{number of all species}} \\times 100\\%", "")],
  mis=[(FLOWERS, "Only the youngest and largest group has flowers. Mosses and ferns have neither flowers nor seeds. They spread with spores."),
       (MOSSROOT, "The threads of a moss only hold it. They have no xylem and take up hardly any water. Mosses drink with their whole surface."),
       (NEEDLE, "A pine has seeds, and plenty of them: look between the scales of a cone. What it lacks is a fruit round the seed.")],
  worked=[
    WX("Three questions, five groups", "Sort these plants: (a) a green cushion on a wall, no pipes, a small stem with leaves; (b) a tree with needles and seeds on scales; (c) leaves with brown dots below, pipes, no seeds; (d) slippery green threads in a tank; (e) a climbing plant with pods.",
       [STEP("plan", "Ask: pipes? Seeds? Seeds in a fruit?"),
        STEP("solve", "(a) No pipes, but stem and leaves: a **moss**. (d) No pipes, no stem: an **alga**."),
        STEP("solve", "(c) Pipes, no seeds, spores in dots: a **fern**."),
        STEP("solve", "(b) Seeds that lie open on scales: a plant **with cones**."),
        STEP("solve", "(e) A pod is a fruit, so it has had a flower: a plant **with flowers**."),
        STEP("check", "Height and place didn't matter. A fern can be taller than a pine tree that is still young.")],
       "(a) moss, (b) with cones, (c) fern, (d) alga, (e) with flowers"),
    WX("How large are the groups?", "There are about 20,000 species of mosses and liverworts, 12,000 of ferns, 1000 with cones and 300,000 with flowers. What share of these land plants has flowers? How many species with flowers are there for each species with cones?",
       [STEP("plan", "Add up all land plants, then share = part ÷ whole."),
        STEP("solve", "$20\\,000 + 12\\,000 + 1000 + 300\\,000 = 333\\,000$."),
        STEP("solve", "$300\\,000 \\div 333\\,000 = 0.90 = 90\\%$."),
        STEP("solve", "$300\\,000 \\div 1000 = 300$ for each one with cones."),
        STEP("check", "Nine out of ten: this fits what you see in a garden.")],
       "90%; 300 to 1",
       your_turn=(1, N(1, "o4", "Of the 333,000 species of land plants about 12,000 are ferns. What share is that, in per cent?", 3.6, "%", "12000/333000*100",
           ["Share = part ÷ whole.", "$12\\,000 \\div 333\\,000 = 0.036$.", "Times 100.", "3.6%."], "$12\\,000 \\div 333\\,000 \\times 100 = 3.6\\%$."))),
    WX("Why so many spores?", "One fern leaf has 60 leaflets. Under each are 40 dots, in each dot 30 cases, and in each case 64 spores. How many spores does the leaf shed? Of these only about one in five million grows into a fern. How many young ferns is that?",
       [STEP("plan", "Multiply step by step, then divide by 5 million."),
        STEP("solve", "$60 \\times 40 = 2400$ dots, and $2400 \\times 30 = 72\\,000$ cases."),
        STEP("solve", "$72\\,000 \\times 64 = 4.6$ million spores."),
        STEP("solve", "$4.6 \\div 5 \\approx 1$ young fern."),
        STEP("check", "A spore is a single cell without food or a coat. So most of them die, and large numbers must make up for it. A mango gives each of its few seeds a big supply of food.")],
       "4.6 million spores; about one young fern", slip="Adding the numbers instead of multiplying them."),
    WX("One seed leaf or two?", "A plant has long narrow leaves with straight veins, and its petals come in threes. Another has broad leaves with a net of veins and five petals. Which seed has one seed leaf? What will the roots look like, and what would you find if you opened the seeds?",
       [STEP("plan", "Compare both plants with the list of features."),
        STEP("solve", "Straight veins and threes: **one** seed leaf. Its roots form a tuft of equal threads."),
        STEP("solve", "Net and fives: **two** seed leaves. It has one main root with branches."),
        STEP("solve", "The second seed, such as a bean, falls into two halves: these are the two seed leaves. A maize grain doesn't split."),
        STEP("check", "The features go together. That is why one look at the leaf tells you about roots you can't see.")],
       "The first has one seed leaf and a tuft of roots; the second has two and a main root", figure=MONO)],
  problems=[
    # ---- Day 1: algae, mosses, ferns ----
    D(1, LABEL(1, "o1", "A fern that has been dug out. Name the numbered parts.", L_FERN, FP,
      ["What takes up water?", "The roots. What lies flat above them?", "The stem. What is rolled up?", "1 leaf, 2 young leaf, 3 stem, 4 roots."], "1 leaf, 2 young leaf, 3 stem, 4 roots.", extra=["seed"])),
    D(1, C(1, "o2", "Why is a moss never as tall as a tree?", [("It gets too little light on the ground", "Mosses grow on sunny walls, too."), ("*Without pipes water can't rise far", "Yes: it creeps from cell to cell."), ("It is eaten before it gets tall", "Even where nobody eats it, it stays low."), ("It lives for one summer only", "Many mosses live for years.")],
      ["How does water move in a moss?", "From cell to cell.", "Is this fast or slow?", "Very slow over more than a few centimetres."], "No xylem: water can rise only a few centimetres.")),
    D(1, N(1, "o4", "The tallest redwood measures 116 m, a cushion of moss 2 cm. How many times as tall is the tree?", 5800, "", "11600/2",
      ["Use one unit.", "116 m = 11,600 cm.", "$11\\,600 \\div 2$.", "5800."], "$11\\,600 \\div 2 = 5800$ times as tall.")),
    D(1, S(2, "o1", "Rohan describes a fern. Which line is wrong?", ["It has true roots and a stem.", "Xylem and phloem run through its leaves.", "The brown dots under its leaves are its seeds.", "Its male cells swim to the egg."], 2, "The dots are heaps of cases with spores. Ferns have no seeds.",
      ["What is in the brown dots?", "Tiny cases full of spores.", "What is the difference between a spore and a seed?", "A spore is a single cell. So line 3 is wrong."], "Line 3: spores, not seeds.")),
    D(1, C(2, "o2", "Somebody calls mosses “the frogs among the plants”. What is meant?", [("They can jump like frogs", "Hardly."), ("They live on frogs and toads", "They live on soil, stones and bark."), ("*They live on land, but need water to reproduce", "Yes: like frogs, which lay their eggs in water."), ("They are green on top and white below", "That isn't the reason.")],
      ["Where do frogs lay their eggs?", "In water.", "How do the male cells of a moss reach the egg?", "They swim."], "Life on land, but water for reproduction.")),
    D(1, X(3, "o2", "You find moss on the north side of a wall, and hardly any on the south side. In India the sun stands in the south for most of the year. Explain the pattern. What would you measure to test your explanation?",
      "The south side gets the sun, so it is warm and dries fast after rain. The north side stays in the shade, and the water stays there longer. A moss has no roots that could fetch water from below, and no pipes. It drinks with its surface, and its male cells have to swim. So it needs a surface that stays wet for a long time, and it finds this in the north. To test it, I would spray both sides with the same amount of water and measure how long each stays wet. I could also measure the temperature of both sides at noon. And I would look at several walls, not just at one.",
      ["South side: sun, warm, dries fast.", "A moss takes up water through its surface, and has no roots or pipes.", "Its male cells need a film of water.", "Test: time until dry, temperature, or moisture on both sides of several walls."],
      ["Which side dries first after rain?", "The one in the sun.", "How does a moss drink?", "With its whole surface. So what does it need? How could you measure this?"],
      "The shady side stays wet longer, and a moss needs that. Measure how long each side stays wet.")),
    D(1, N(3, "o4", "Spirogyra doubles its mass in a tank every 3 days. On day 0 there are 5 g. The tank is full at 320 g. On which day is it **half** full?", 15, "", "3*5",
      ["Half of 320 g is 160 g.", "How often must 5 g double to make 160 g?", "$160 \\div 5 = 32 = 2^5$: five times.", "$5 \\times 3 = 15$ days."], "160 g after 5 doublings: day 15. And only three days later the tank is full."), ch=True),
    # ---- Day 2: seed plants ----
    D(2, C(1, "o1", "Where are the seeds of a pine?", [("Inside a fruit", "A pine has no fruit."), ("*Open on the scales of its cones", "Yes: naked seeds."), ("In brown dots under the needles", "That is how ferns carry their spores."), ("It has none and spreads with spores", "It does have seeds.")],
      ["What falls out of an old cone?", "Small seeds with wings.", "Was there flesh round them?", "No."], "They lie open on the scales of the cone.")),
    D(2, O(1, "o2", "Put the groups in the order in which they became less and less tied to water.", ["Algae", "Mosses", "Ferns", "Plants with cones and plants with flowers"],
      ["Who lives in the water itself?", "Algae.", "Who has no pipes, but lives on land?", "Mosses. Then come those with pipes, and then those with pollen."], "Algae, mosses, ferns, then the plants with pollen and seeds.")),
    D(2, C(2, "o3", "A plant has leaves with a net of veins and five petals. What can you predict?", [("It has a tuft of roots, and its seed doesn't split", "That goes with straight veins."), ("It has one seed leaf and no main root", "That goes with straight veins and threes."), ("*It has a main root, and its seed splits in two", "Yes: two seed leaves."), ("It has no seeds, only spores", "It has petals, so it has flowers and seeds.")],
      ["Net of veins: how many seed leaves?", "Two.", "What do their roots look like?", "A main root with branches."], "Two seed leaves: a main root and a seed in two halves."), figure=MONO),
    D(2, N(2, "o4", "A pine cone has 120 scales with 2 seeds on each. 65% of the seeds can grow. How many seeds from 10 cones can grow?", 1560, "", "120*2*10*0.65",
      ["How many seeds are in one cone?", "$120 \\times 2 = 240$.", "In ten cones: 2400. Take 65% of them.", "$2400 \\times 0.65 = 1560$."], "$120 \\times 2 \\times 10 \\times 0.65 = 1560$.")),
    D(2, C(2, "o2", "What does a seed have that a spore lacks?", [("Genes that come from its parent plant", "A spore has them, too."), ("*A young plant with food and a coat", "Yes: so it can wait, and start with full power."), ("The ability to grow into a plant", "A spore can do this as well."), ("Green colour and roots", "A dry seed has neither.")],
      ["How many cells has a spore?", "One.", "What did you find in a soaked bean?", "A tiny plant, two thick halves full of food, and a skin."], "A seed is a packed young plant: with food and a coat.")),
    ADV(2, X(3, "o2", "About 65 million years ago plants with flowers had already spread over most of the land, and plants with cones were pushed back into cold and dry places. Compare the two: how does the pollen travel, how do the seeds travel, and what happens to them? Explain why one of them won nearly everywhere, and why the other one still rules in the far north.",
      "A pine gives its pollen to the wind. That needs huge amounts, and it works only where many trees of one kind stand together. A flower lures insects or birds, which carry the pollen straight to the next flower of the same kind, even if it grows far away. A pine seed lies open and flies a little way. Seeds in a fruit are protected, and animals carry them far and drop them with some manure. Plants with flowers also have wider pipes, grow faster and may bloom in their first year. So they won nearly everywhere. In the far north there are few insects, the summer is short, and the ground is frozen for months. There needles save water, the trees are green as soon as it gets warm, and wind is always there.",
      ["Pollen: wind for cones, animals (and wind) for flowers.", "Seeds: open and carried by wind, against shut in a fruit and carried by animals.", "A reason why flowers won: aim, distance, protection or speed.", "A reason for the north: needles, evergreen, few insects, wind."],
      ["Who carries the pollen of a pine, and who that of a mango?", "Wind, and flies.", "Who carries the seeds?", "Wind, and animals that eat the fruit. What is different in the far north?"],
      "Animals carry pollen and seeds more surely than wind, and fruits protect. In the cold north needles, green all year, and the wind are worth more.")),
    D(2, C(3, "o1", "In 1994 a ranger found an unknown tree in a gorge in Australia. It had leathery leaves and seeds on the scales of large cones, and looked like fossils 90 million years old. To which group does the Wollemi pine belong?", [("Ferns, because it is so old", "Age doesn't decide."), ("*Plants with cones, because its seeds lie on scales", "Yes."), ("Plants with flowers, because it is a tree", "Trees are found in several groups."), ("Mosses, because it grew in a wet gorge", "A place isn't a feature of the group.")],
      ["Which features are about how it is built?", "Seeds on scales.", "Which group has naked seeds?", "The plants with cones."], "Naked seeds on scales: a plant with cones, whatever its age and its home."), ch=True),
    # ---- Day 3: the model ----
    MODEL(N(1, "o2", "In the model it rains on 5 days a month. How far from the pond do the **mosses** reach, in metres?", 12.7, "m", "-10*log((12-5)/(30-5))/log(2.718281828)",
      ["Choose mosses and set the rain to 5 days.", "Read the number at the top.", "The brown-green bar ends at about 13 m.", "About 13 m."], "About 13 m: farther away the ground isn't wet often enough.", tol=0.05)),
    MODEL(C(2, "o2", "Set the rain to 3 days a month and go through all five groups. Which of them reach the top of the hill?", [("All five", "Look at the mosses."), ("Ferns, pines and plants with flowers", "Look at the ferns again."), ("*Only pines and plants with flowers", "Yes: both have pollen and seeds."), ("Only the plants with flowers", "Look at the pines again.")],
      ["Set the rain to 3.", "Compare the five bars.", "Which of them go up to 100 m?", "Pines and flowers."], "Pollen and seeds: pines and plants with flowers.")),
    D(3, N(2, "o2", "How many days of rain a month do the ferns in the model need to cover the whole hill?", 6, "", "6",
      ["Choose ferns.", "Move the rain up day by day.", "At 5 days they reach 32 m.", "At 6 days they reach the top."], "From 6 days of rain a month on.", tol=0.01), usesModel=True),
    D(3, C(2, "o2", "The graph shows how far three groups get from the pond. Which curve belongs to the **mosses**?", [("A, which is at the top from the start", "Those need hardly any rain."), ("B, which reaches the top at 6 days", "Those are the ferns."), ("*C, which reaches the top only at 12 days", "Yes: mosses need wet ground most often."), ("None of them", "One of them has to be theirs.")],
      ["Which plants need wet ground most often?", "Mosses.", "So which of the curves needs the most rain?", "C."], "Mosses need the most wet days: curve C."), figure=PLOT((0, 15, "days of rain in a month", 3), (0, 110, "m from the pond", 20), [dict(line=[[1, 100], [15, 100]], c=3, w=2.6), dict(line=[[0, 16], [2, 19.5], [4, 25.6], [5, 32], [5.6, 40], [5.9, 55], [6, 100], [15, 97]], c=1, w=2.6), dict(line=[[0, 9.2], [3, 11], [6, 13.9], [9, 19.5], [11, 29], [11.8, 46], [12, 94], [15, 94]], c=2, w=2.6), dict(text="A", at=[2.5, 90], c=3), dict(text="B", at=[6.8, 60], c=1), dict(text="C", at=[12.9, 60], c=2)], "Distance from the pond against days of rain. Curve A is at 100 m from one day of rain on. Curve B rises slowly and jumps to the top at 6 days. Curve C rises slowly and jumps to the top at 12 days.", w=350, h=230)),
    D(3, K(2, "o2", "The rain gets less from year to year. Which graph shows how far the **pines** get from the pond, as the rain falls from 10 to 3 days a month?", "distance from the pond (up) against time (across)", ["flat", "falling-line", "falling-curve", "rising-line"], "flat",
      "Yes: pollen needs no water, and roots fetch it from below.", {"falling-line": "That would be right for a plant whose male cells swim. Try it in the model.", "falling-curve": "That would fit the ferns or the mosses.", "rising-line": "Less rain won't help them."},
      ["How many days of rain do pines need in the model?", "Between 1 and 2.", "Is 3 still enough?", "Yes: so nothing changes."], "Nothing changes: 3 days are still enough for them.")),
    ADV(3, N(3, "o4", "A swimming male cell of a fern moves at 0.1 mm a second. The film of dew dries after 20 minutes. What is the farthest egg it can reach, in **centimetres**?", 12, "cm", "0.1*20*60/10",
      ["How many seconds are 20 minutes?", "1200 s.", "Distance = speed × time: $0.1 \\times 1200 = 120$ mm.", "12 cm."], "$0.1 \\times 1200 = 120$ mm = 12 cm. A grain of pollen can fly for kilometres.")),
    D(3, X(3, "o2", "Use the model to compare a wet valley (12 days of rain) with a dry one (2 days of rain). Which plants grow where? Then explain why the ferns of the Western Ghats sit in the wet valleys, while pines cover dry slopes in the Himalayas. What does the model leave out?",
      "With 12 days of rain mosses, ferns, pines and plants with flowers all reach the top of the hill. With 2 days mosses reach only about 10 m and ferns about 20 m, but pines and plants with flowers still cover the whole hill. Mosses and ferns need a film of water for their male cells, and mosses have no roots either. So ferns live where it is wet and shady. Pines have pollen and seeds and roots that go deep, and their needles lose little water. So they stand on dry slopes. The model leaves out cold, wind, kind of soil, shade, and the plants that take light from each other. In a real wet valley the trees with broad leaves leave little room for pines.",
      ["Reads the model for 12 and for 2 days.", "Swimming male cells tie mosses and ferns to wet places.", "Pollen, seeds, roots or needles free the pines.", "Names at least one thing that the model leaves out."],
      ["Set 12 days, then 2 days. What changes?", "Mosses and ferns draw back to the pond.", "What do they need that pines don't?", "Water for their swimming cells. What else matters on a real mountain?"],
      "Wet: all groups. Dry: only those with pollen and seeds get far. The model leaves out cold, soil, shade and rivals."), ch=True, usesModel=True),
    # ---- Day 4: the investigation ----
    D(4, DATA(2, "o4", "Use your own table. Plot the kinds found so far against the number of squares, and draw the best straight line. How many **new** kinds does each further square bring?", "slope", 0, 1, 2.0, "",
      ["Squares go across, kinds found so far go up.", "Draw a straight line through the middle of the points.", "Gradient = rise ÷ run.", "The gradient is {value} new kinds for each square."], "Each further square brings about {value} new kinds.", tol=0.12)),
    D(4, C(2, "o4", "The first square brings many kinds, and each later one brings fewer new ones. Why?", [("The plants hide after a while", "Plants don't hide."), ("*The common kinds have already been counted", "Yes: only rare ones are still new."), ("Later squares are smaller", "They all have the same size."), ("You count worse when you are tired", "Then the numbers would jump up and down.")],
      ["Which kinds do you meet in the first square?", "The common ones.", "Do you count them again as new?", "No. So what is left?"], "Common kinds turn up at once. After that only the rare ones are new.")),
    TOOL(C(2, "o4", "Where should you lay the squares, if you want to know how many kinds the whole field has?", [("Where the most flowers are", "Then you would only see the best corner."), ("Close to the gate, so that you save time", "The gate is trodden ground."), ("*At places that chance decides, all over it", "Yes: then each place has the same chance."), ("Five times at the same place", "This tells you about one place only.")],
      ["Is the field the same everywhere?", "No: shade, paths and wet corners differ.", "Who tends to choose the prettiest places?", "We do. So who should choose?"], "Let chance decide, so that no part is favoured.")),
    D(4, X(2, "o1", "A friend finds a flat green plant on wet ground without a stem. He isn't sure whether it is a liverwort (a relative of the mosses) or an alga that was washed ashore. Name two things you would look at, and what each would tell you.",
      "First I would look at its underside. If there are fine threads that hold it to the ground, it is a liverwort, because algae have nothing of the kind on land. Second, I would leave it in the air for a while. An alga without water collapses and dries up within minutes, while a liverwort has a skin that keeps some water in. I could also look for little cups or stalks with spore cases, which only liverworts have. Under the microscope the alga would show threads or sheets of cells that are all alike.",
      ["Threads on the underside: liverwort.", "How it stands dry air, or whether it has a skin.", "Cups or stalks with spore cases, or a layer of different cells.", "Says what each result would mean."],
      ["What holds a moss or a liverwort to the ground?", "Fine threads.", "What happens to an alga out of water?", "It dries up at once. What else could you look for?"],
      "Threads below, a skin that holds water, and spore cases or cups speak for the liverwort.")),
    ADV(4, M("Three students counted the kinds of plants in squares of different sizes on a meadow.",
      [N(2, "o4", "The side of the square grows from 0.5 m to 1 m. By what factor does the **area** grow?", 4, "", "1/0.25",
         ["Area = side × side.", "$0.5 \\times 0.5 = 0.25$ square metres.", "$1 \\times 1 = 1$.", "$1 \\div 0.25 = 4$."], "$1 \\div 0.25 = 4$ times as large."),
       C(3, "o4", "What does the table tell you about area and number of kinds?", [("Twice the area always means twice the kinds", "Compare 1 and 4 square metres."), ("*Four times the area brings only a few more kinds", "Yes: 4, then 4, then 3 more."), ("Large squares have fewer kinds", "The number never falls."), ("The area makes no difference", "It rises from 5 to 16.")],
         ["By how much does the area grow from row to row?", "Four times each.", "By how much do the kinds grow?", "4, 4 and 3."], "Each time the area is four times as large, and only 3 or 4 kinds are added.")],
      table=TABLE(["Side (m)", "Area (m²)", "Kinds of plants"], [["0.25", "0.0625", "5"], ["0.5", "0.25", "9"], ["1", "1", "13"], ["2", "4", "16"]]))),
    D(4, E(1, "o4", "A lawn has about 12 grass plants in each square of 10 cm by 10 cm. Estimate how many stand on a lawn of 200 square metres, in thousands.", 240, "", 1.5, ["How many such squares are in 1 square metre?", "100, so 1200 plants in each square metre.", "$1200 \\times 200$.", "240,000."], "$12 \\times 100 \\times 200 = 240\\,000$ plants, and most likely only four or five kinds.")),
    D(4, X(3, "o3", "Maize and bean are sown in pots. After two weeks one pot has shoots with a single narrow leaf each, the other has shoots with two thick oval leaves. Two weeks later both are pulled out carefully. Describe what you expect to see at the leaves and at the roots of both, and explain how it follows from the seed. Why does a farmer sow a mixture of both on one field?",
      "The single narrow leaf belongs to maize, which has one seed leaf. Its later leaves are long with straight veins, and its roots form a tuft of many equal threads near the surface. The two thick leaves are the seed leaves of the bean, full of food. Its later leaves are broad with a net of veins, and it has one main root that goes deep and sends out branches. The number of seed leaves, the veins and the roots go together because both plants belong to different groups with a common plan of their own. On one field they get along well: maize takes water from above, the bean from deeper down. And bacteria on the roots of the bean make fertiliser from air, from which the maize gains.",
      ["Maize: one seed leaf, straight veins, tuft of roots.", "Bean: two seed leaves, net of veins, main root.", "Says that these features go together in each group.", "A reason for the mixture: depth of roots, or fertiliser from the bean's bacteria."],
      ["How many seed leaves has each?", "Maize one, bean two.", "Which roots and veins go with each?", "Tuft and straight; main root and net. How deep does each root go?"],
      "Maize: one seed leaf, straight veins, tuft. Bean: two, net, main root. Together they use the soil at two depths, and the bean brings fertiliser."), ch=True)],
  exit=[
    C(1, "o1", "Which plant has pipes but no seeds?", [("Moss", "It has neither."), ("*Fern", "Yes."), ("Deodar", "It has seeds on cones."), ("Rice", "It has seeds in fruits.")],
      ["Which groups have no seeds?", "Algae, mosses and ferns.", "Which of them has pipes?", "Ferns."], "Ferns: pipes, but spores instead of seeds."),
    C(2, "o2", "Which new feature made plants with cones free from water for reproduction?", [("Xylem", "Ferns have xylem, too, and still need water."), ("Green leaves", "Mosses have them as well."), ("*Pollen", "Yes: it carries the male cells through the air."), ("Spores", "Mosses and ferns have spores.")],
      ["How do the male cells of ferns get to the egg?", "They swim.", "And those of a pine?", "They fly in a grain of pollen."], "Pollen replaces the swimming."),
    C(2, "o3", "You see only the leaf of a plant: long, with straight veins side by side. What do you expect of its roots?", [("*A tuft of many equal roots", "Yes: one seed leaf."), ("One thick main root", "That goes with a net of veins."), ("No roots at all", "Algae and mosses have none, but they have no such leaves."), ("Threads that only hold on", "That would be a moss.")],
      ["Straight veins: one seed leaf or two?", "One.", "What roots go with it?", "A tuft."], "One seed leaf: a tuft of roots."),
    N(2, "o4", "Of about 300,000 species with flowers some 75,000 have one seed leaf. What share is that, in per cent?", 25, "%", "75000/300000*100",
      ["Share = part ÷ whole.", "$75\\,000 \\div 300\\,000 = 0.25$.", "Times 100.", "25%."], "$75\\,000 \\div 300\\,000 \\times 100 = 25\\%$."),
    X(2, "o1", "What do a moss and a fern have in common, and in what do they differ? Why are they put into different groups?",
      "Both have neither flowers nor seeds. They spread with spores, and their male cells need water to swim in. But a fern has true roots and a stem, and xylem and phloem run through it. So it can grow tall. A moss has no pipes and only threads to hold on, and it stays a few centimetres high. Pipes change the whole way of life of a plant. That is why they belong to different groups.",
      ["Both: no seeds or flowers, spores.", "Both: male cells need water.", "Only the fern has pipes and true roots.", "So the fern can grow tall, or: this is why they are separated."],
      ["How do both of them spread?", "With spores.", "What runs through the leaves of a fern?", "Xylem and phloem. And through those of a moss?"],
      "Both have spores and swimming male cells. Only the fern has pipes and true roots.")],
  prediction=PRED("rain", "On a hill above a pond it rains on **10 days** a month. The **pines** cover the whole slope, up to 100 m from the water.",
      "Nothing changes for the pines. Their male cells fly in grains of pollen, their seeds can wait for the next rain, and their roots fetch water from deep down. Four wet days a month are enough for them. Now choose ferns or mosses and do the same: they draw back towards the pond, because their male cells have to swim.",
      "On the left you see the slope from the pond to the dry hill, with the plants you have chosen. The bars show how far each of the five groups can go. On the right is the distance for every number of rainy days.",
      frm=10, to=4, set={"group": 3}, question="Now it rains on only **4 days** a month. How far from the pond can the pines live?", caption="Less rain: 4 days a month instead of 10."),
  inv=INV("How many kinds of plants grow in one square metre?",
      "Number of squares searched: 1, 2, 3, 4 and 5", "Number of kinds found so far",
      ["Squares of the same size, one metre by one metre", "The same field or garden, on the same day", "The same rule for what counts as a new kind"],
      ["Make a square frame of string: four pieces of 1 m, tied at the corners.", "Throw a stick over your shoulder, and lay the frame where it lands.", "Look for all the kinds of plants in it, moss and tiny ones too. You needn't know their names: call them A, B, C and draw a leaf of each.", "Write down how many kinds there are.", "Do the same at four more places. Each time add only kinds that are new.", "For each kind decide: moss, fern, one seed leaf or two? Look at the veins.", "Ask an adult or an app for the names of three of them."],
      "Ask before you go into a field or a garden. Look before you put your hand into grass or under leaves: there may be snakes, thorns or broken glass. Don't put any plant into your mouth, and wash your hands afterwards. Leave the plants where they are.",
      [("Squares searched", ""), ("Kinds so far", "")],
      "How many kinds did you find in all? How many new ones does each further square bring? Would a sixth square bring many more? Which group had the most kinds?"),
  sample=[[1, 5], [2, 8], [3, 10], [4, 12], [5, 13]],
  vocab=[("Thallophyta", "Algae: plants without root, stem or leaf."), ("Bryophyta", "Mosses and liverworts: small, without pipes."), ("Pteridophyta", "Ferns and their relatives: pipes, but no seeds."), ("Gymnosperm", "A plant with naked seeds, mostly on cones."),
         ("Angiosperm", "A plant with flowers and seeds in fruits."), ("Spore", "A single cell that can grow into a moss or a fern."), ("Seed", "A young plant with food and a coat."), ("Seed leaf", "The first leaf inside a seed; one or two of them (cotyledon).")],
  judge=J("On a school trip to the hills the class sees a tall tree fern with a trunk of 6 metres and huge leaves.",
      "Isha: “It is a tree, so it belongs to the plants with flowers or with cones.”",
      "Yash: “I turn a leaf over. Brown dots, no seeds: it is a fern, however tall it is.”",
      "b", "Yash is right. Being a tree is a way of growing and not a group. There are trees among the ferns, the plants with cones and the plants with flowers. What counts is how a plant is built and how it reproduces. Spores in brown dots under the leaves mean a fern.", mis=FLOWERS),
  puzzle=("When we burn coal in a power station we burn plants. About 300 million years ago giant ferns and horsetails stood in hot swamps. Some of them were 30 metres high. Today their nearest relatives reach to our knees. Why did these giants turn to coal and not to soil? And why did they vanish?",
      "In a swamp a fallen trunk sinks into water and mud. There is hardly any oxygen there, so fungi and bacteria could not do their work. Trunk fell on trunk, for millions of years. Mud and sand covered them, and pressure and heat turned the wood into coal. It is stored sunlight of that time. Then the climate became drier. The male cells of the giant ferns still had to swim, and the swamps shrank. Plants with pollen and seeds could follow the dry land, and they took the light from the others. Small ferns survived in the shade and in the wet places, where they are still today. So two small inventions, pollen and the seed, changed the look of the whole Earth."),
  toolkit=("Repeat readings and averages", "Nobody can count a whole field. So you count **samples**: some small squares instead of the whole. A sample tells the truth only if nobody has picked out the best places. Therefore **chance** decides: throw a stick, or draw numbers from a cup. And one square isn't enough, because it may be a path or a puddle. Take **several**, and go on until new squares bring hardly anything new. Then you know that you have found nearly everything."))

set_topics(C16, {"o1": "bio.land-plants", "o2": "bio.land-plants", "o3": "bio.seed-plants", "o4": "bio.seed-plants"})
