"""Grade 9 Biology, C17 Animals without a backbone (NCERT Class 9 Ch 12, CBSE experiment 8; ICSE 4 the animal kingdom; IGCSE 1.3).
Two concepts: from sponges to worms; insects and their relatives, snails and starfish.
Facts: about 1.5 million species of animals are known, some 70,000 with a backbone and about 1 million insects; a sponge the size of a litre bottle pumps some
20,000 litres a day; oxygen gets about half a millimetre deep into living tissue by diffusion; insects grow by about 26% in length with each moult (Dyar's rule).
Written with NCERT's Chapter 12 (Exploration, 2026-27) at hand."""
from lib import *
from draw import P, ar, box, circ, dim, dot, gl, ic, ln, set_topics, sw, tx
from bio import *
from life import *
from math import cos, pi, sin

SIXLEGS = "Every small animal that crawls is an insect."
WORMSALL = "All worms are more or less the same."
SHELLH = "A snail can leave its shell and look for another one."

# ---------- pictures ----------
def simple():
    it = [B([(-26, 0), (-34, 50), (-22, 96), (22, 96), (34, 50), (26, 0), (0, -5)], 78, 40, 0, 1, '#f2b65a', '#a8701a', 2.4), B([(-10, 12), (-16, 50), (-11, 96), (11, 96), (16, 50), (10, 12), (0, 7)], 78, 40, 0, 1, '#fdf3dc', '#a8701a', 1.6)]
    for s in (-1, 1): it += [z for v in (34, 58, 82) for z in (L([(s * 31, v - 1), (s * 15, v + 1)], 78, 40, 0, 1, '#fdf3dc', 4), ar(78 + s * 52, 40 + v - 2, 78 + s * 20, 40 + v, 1, 2.2))]
    it += [ar(78, 110, 78, 156, 1, 3.4), tx('water out', 90, 152, 1, 'start'), tx('water in', 0, 36, 1, 'start'), tx('a sponge', 78, 16), tx('single cells work side by side', 90, 0, 4)]
    X = 264; it += [L([(s * 13, 88), (s * a, 88 + b), (s * c, 88 + d)], X, 40, 0, 1, '#d98a6a', 4.2) for s, a, b, c, d in ((1, 30, 14, 46, 8), (-1, 30, 14, 46, 8), (1, 22, 26, 30, 42), (-1, 22, 26, 30, 42))]
    it += [B([(-15, 0), (-17, 40), (-17, 84), (-9, 92), (-7, 84), (-8, 40), (-7, 12), (7, 12), (8, 40), (7, 84), (9, 92), (17, 84), (17, 40), (15, 0), (0, -5)], X, 40, 0, 1, '#f3bfa3', '#b2603a', 2.2), L([(-12.4, 84), (-12.6, 40), (-11.5, 6), (0, 3), (11.5, 6), (12.6, 40), (12.4, 84)], X, 40, 0, 1, '#b2603a', 1.3)]
    it += [tx('one opening', X, 182), ar(X, 176, X, 140, 2, 2.4), *name('two layers', 326, 88, (X + 13, 86), 'start'), *name('hollow', 326, 64, (X, 66), 'start'), tx('a hydra', X, 16), tx('two thin layers of tissue', X, 0, 4)]
    return P(194, it, "On the left a sponge cut open: water streams in through pores in its sides and out at the top. Single cells work side by side. On the right a hydra cut open: a hollow body with two thin layers and one opening, with arms round it.", W=384)
SIMPLE = simple()
def worms():
    it = [*flatworm(62, 148, 1.12), *roundworm(62, 92, 1.12), *earthworm(64, 34, 1.06)]
    it += [blob(oval(154, 148, 26, 6, 0, 12), '#b9a58a', '#6b5638', 2), blob(oval(154, 92, 17, 17, 0, 12), '#f3d3d6', '#b0707c', 2), blob(oval(154, 92, 6, 6, 0, 9), '#fdf3dc', '#8a6a3a', 1.6), blob(oval(154, 34, 21, 21, 0, 12), '#d98a7f', '#8a3f3a', 2), blob(oval(154, 34, 11, 11, 0, 10), '#fdf3dc', '#8a3f3a', 1.4), blob(oval(154, 34, 5, 5, 0, 8), '#c9a77a', '#6b4a28', 1.4), *[dot(a, b, 2, 2.8) for a, b in ((154, 49), (154, 19), (142, 45), (166, 45))]]
    for y, a, b in ((148, 'flatworm', 'flat and solid, one opening'), (92, 'roundworm', 'round and smooth, two openings'), (34, 'earthworm', 'rings, two openings, blood')): it += [tx(a, 192, y + 4, 1, 'start'), tx(b, 192, y - 13, None, 'start')]
    return P(188, it + [tx('cut across', 154, 176, 4)], "Three worms, each with a slice across its body. The flatworm is flat and solid and has one opening. The roundworm is round and smooth, with a tube through its body and two openings. The earthworm is made of rings, has two openings, and blood runs in vessels round its gut.", W=392)
WORMS_ = worms()
def insect(words=True):
    it = thin(grasshopper(158, 82, 2.0), 2.6); s = hop_spots(158, 82, 2.0)
    if words: it += [*name('head', 232, 152, s['head']), *name('feelers', 300, 138, s['feeler'], 'start'), *name('middle part: legs and wings', 176, 10, s['thorax']), *name('hind part', 62, 30, s['abdomen']), *name('wings', 66, 142, s['wing'])]
    return it, s
IN_, hs = insect()
INSECT = P(166, IN_, "A grasshopper from the side. Its body has three parts: the head with feelers and eyes, the middle part with six legs and wings, and the hind part with rings.", W=368)
LI_, hs = insect(False)
L_INS = P(166, LI_, "A grasshopper from the side, with numbered parts.", W=340)
IP = [('head', (234, 152), hs['head'], 'the front part with the eye', 'Eyes, feelers and mouth are here.', []), ('middle part', (176, 22), hs['thorax'], 'the part where all the legs begin', 'Six legs and the wings sit here.', ['thorax', 'middle']), ('hind part', (62, 30), hs['abdomen'], 'the long part with rings', 'Its gut and its eggs lie here.', ['abdomen', 'back part']), ('feeler', (300, 146), hs['feeler'], 'the long thin line on the head', 'It smells and touches with it.', ['antenna', 'feelers', 'antennae']), ('wing', (66, 142), hs['wing'], 'the long narrow part on its back', 'It flies with it.', ['wings'])]
def snailstar():
    it = [*snail(92, 76, 1.45), *starfish(282, 84, 1.45)]
    it += [*name('shell of lime', 62, 142, (78, 112)), *name('eyes on stalks', 152, 142, (150, 106)), *name('soft foot', 92, 32, (100, 62)), tx('a snail', 92, 10), *name('tube feet below', 332, 142, (291, 114)), *name('five arms', 332, 40, (311, 52), 'start'), tx('a starfish', 282, 10)]
    return P(160, it, "On the left a snail with a shell of lime, a soft foot and eyes on stalks. On the right a starfish with five arms and rows of tiny tube feet.", W=388)
SNST = snailstar()
def four():
    X = [46, 142, 244, 340]; it = [*beetle(46, 100, .95), *spider(142, 102, .92), *crab(244, 94, .92), *centipede(342, 100, .9)]
    for x, a, b, c, d in zip(X, ('insects', 'arachnids', 'crustaceans', 'myriapods'), ('legs: 3 pairs', 'legs: 4 pairs', 'legs: 5 pairs +', 'legs: every ring'), ('body: 3 parts', 'body: 2 parts', 'body: crust', 'many rings'), ('feelers: 1 pair', 'no feelers', 'feelers: 2 pairs', 'feelers: 1 pair')): it += [tx(a, x, 48), tx(b, x, 31, 1), tx(c, x, 16, 1), tx(d, x, 1, 1)]
    return P(150, it, "Four groups of arthropods. Insects: 3 pairs of legs, 3 body parts, 1 pair of feelers. Arachnids: 4 pairs of legs, 2 parts, no feelers. Crustaceans: 5 pairs of legs or more, a hard crust, 2 pairs of feelers. Myriapods: legs on every ring, many rings, 1 pair of feelers.", W=410)
FOUR_A = four()

C17 = pack2("C17", year="bio-g9", sim="thick", covers=["bio.soft-animals", "bio.shelled-animals"], prereq=["bio.naming", "bio.animal-tissues"], focus="the 95 out of 100 kinds of animals that have no backbone",
  outcomes=["I can tell sponges, hydra and jellyfish, and the three kinds of worms apart by how they are built.",
            "I can describe insects and their relatives, snails and starfish, and say what marks each group.",
            "I can explain why a body without blood has to be thin, and what a more complicated body makes possible.",
            "I can work with numbers and measurements of small animals."],
  hook="Imagine that all animals with a backbone vanished tonight: elephants, crows, frogs, sharks, cows, and you. How many of the hundred best-known kinds of animals would still be there? And out of a hundred kinds of **all** animals on Earth, how many would be left?",
  reveal="Of the animals that come to your mind first, perhaps five would be left. Of all kinds, 95 in 100 would. About one and a half million species of animals have been described, and only some 70,000 of them have a backbone. One million are insects, and among these there are more beetles than anything else. We hardly notice them, because most are small, live in the soil or the sea, or come out at night. Yet they pollinate our crops, turn leaves into soil and feed birds, fish and frogs. This week you meet the eight great groups of the animals without a backbone.",
  core="Animals without a backbone are called **invertebrates**. They are sorted by how their bodies are built. **Sponges** are cells that work side by side. **Hydra and jellyfish** have two thin layers and one opening. **Flatworms** are flat and solid, **roundworms** round and smooth, and **earthworms** have rings and blood. **Arthropods**, such as insects, have jointed legs and a hard skin. **Molluscs**, such as snails, have a soft body and a foot. **Starfish** have a spiny skin and five arms.",
  chapter=[
    SEC("Cells, then tissues",
        "The simplest animals are the **sponges** (Porifera). They sit on rocks under water. Their body is full of pores, and cells with tiny whips pump water through it and catch bacteria. These cells work side by side, but they form no real tissues. **Hydra, jellyfish and corals** (Cnidaria) come next. Their body is a bag with two thin layers of tissue, and there is one opening for food and waste. Round it stand arms with stinging cells, which shoot poison into the prey. A jellyfish looks the same from all sides. That suits an animal that waits for food from every direction.",
        figure=SIMPLE),
    SEC("Three kinds of worms",
        "An animal that moves forwards needs a front and a back, a left and a right. So it has two sides that mirror each other, as you have. **Flatworms** (Platyhelminthes) were the first like that. They have organs, but only one opening and no blood. Some, such as the tapeworm, live in the gut of other animals. **Roundworms** (Nematoda) have a tube through the body: food goes in at the front, waste leaves at the back. Many live in the soil, and some make people ill. **Ringed worms** (Annelida), such as earthworms and leeches, are built of rings that are all much alike. Blood flows in vessels to every part. Earthworms eat their way through the soil, loosen it and make it fertile.",
        figure=WORMS_),
    SEC("Jointed legs, hard skin",
        "More than three quarters of all animals are **arthropods**: insects, spiders, crabs and centipedes. Their name means jointed feet. Their skeleton is on the **outside**, a light armour of chitin. It gives the muscles a hold and keeps the water in, so insects can live even in deserts. But armour doesn't grow. From time to time the animal slips out of the old one and stretches while the new one is still soft. An insect has three parts, six legs, one pair of feelers and mostly two pairs of wings. Air gets to every cell through fine tubes that open at its sides.",
        figure=INSECT),
    SEC("Soft bodies and spiny skins",
        "**Molluscs** have a soft body without rings, and a strong foot of muscle. Snails creep on it, and mussels dig with it. In octopus and squid it has become arms. Most of them build a shell of lime that grows with them for life. **Starfish and sea urchins** (Echinodermata, spiny skins) live only in the sea. They have a skeleton of small plates of lime **under** the skin. The adults have five equal parts. They walk on hundreds of tiny tube feet, which are moved by water pressure. Although they look so strange, their way of growing in the egg shows that they are nearer to us than insects are.",
        figure=SNST),
    SEC("Why bodies became more complicated",
        "Oxygen creeps only about half a millimetre deep into living tissue. This sets a limit. A sponge lets the water itself stream through its body. A hydra has walls so thin that each cell lies close to the water. A flatworm is solid, so it has to be as flat as paper. An earthworm can be as thick as your finger, because its **blood** carries oxygen to every cell. Insects found another way, with tubes of air. Each step, from cells to tissues, to organs, to whole systems of organs, makes a larger and faster life possible. But nobody is better or worse for it. Sponges have lived well for 600 million years.")],
  points=["Sponges: cells, pores. Hydra, jellyfish: two layers, one opening, stinging cells.",
          "Flatworm: flat, one opening. Roundworm: round, two openings. Earthworm: rings and blood.",
          "Arthropods: jointed legs and an armour that must be shed. Insects: 3 parts, 6 legs.",
          "Molluscs: soft body, foot, often a shell. Starfish: spiny skin, five arms, tube feet, only in the sea.",
          "Without blood a solid body can be only about 1 mm thick."],
  eqs=[("\\text{loss on the way to the middle} = \\left(\\frac{\\text{thickness}}{\\text{greatest thickness}}\\right)^{2}", "For a flat, solid body the greatest thickness is about 1 mm.")],
  mis=[(SIXLEGS, "Count the legs. A spider has eight, a woodlouse fourteen, a centipede a pair on every ring, and an earthworm none. Only animals with six legs and three body parts are insects."),
       (WORMSALL, "A flatworm has one opening and no blood, an earthworm two openings, blood and rings. They are about as different as a jellyfish and a crab."),
       (SHELLH, "The shell of a snail grows with it and is joined to its body. Without it the snail dies. Hermit crabs do change houses, but they live in empty shells of others.")],
  worked=[
    WX("Who is who?", "Put each animal into its group: (a) soft, no rings, creeps on a foot, a shell of lime; (b) rings from front to back, no legs, blood; (c) jointed legs, a hard skin, eight legs; (d) five arms, spiny skin, lives in the sea; (e) a hollow body with stinging arms round one opening.",
       [STEP("plan", "Look first for the feature that only one group has."),
        STEP("solve", "(a) Foot and shell: **mollusc**, a snail."),
        STEP("solve", "(b) Rings and no legs: **ringed worm**, an earthworm."),
        STEP("solve", "(c) Jointed legs: **arthropod**. Eight of them: a spider."),
        STEP("solve", "(d) Five arms, spiny skin: **echinoderm**, a starfish. (e) Stinging arms, one opening: **cnidarian**, a hydra."),
        STEP("check", "Size, colour and place were of no use. Each group is marked by its build.")],
       "(a) mollusc, (b) ringed worm, (c) arthropod, (d) echinoderm, (e) cnidarian"),
    WX("How flat is flat enough?", "In a flat, solid body the loss of oxygen on the way to the middle grows with the **square** of the thickness. At 1 mm everything is used up. What share arrives in the middle at 0.5 mm and at 0.8 mm? Why is the flatworm in a pond 0.5 mm thick and not 1.5 mm?",
       [STEP("plan", "Loss = (thickness ÷ 1 mm)². What arrives is the rest."),
        STEP("solve", "0.5 mm: loss $0.5^2 = 0.25$, so 75% arrive."),
        STEP("solve", "0.8 mm: loss $0.8^2 = 0.64$, so 36% arrive."),
        STEP("solve", "At 1.5 mm no oxygen would reach the cells in the middle, and they would die."),
        STEP("check", "The way is longer, and there are more cells on it that take their share. That is why the loss grows so fast.")],
       "75% and 36%; at 1.5 mm the middle would die",
       figure=PLOT((0, 1.6, "thickness (mm)", 0.2), (0, 100, "oxygen in the middle (%)", 20), [dict(line=[[0, 100], [.2, 96], [.4, 84], [.5, 75], [.6, 64], [.8, 36], [.9, 19], [1, 0]], c=2, w=2.6, smooth=True), dict(line=[[1, 0], [1.6, 0]], c=2, w=2.6), dict(points=[[.5, 75], [.8, 36], [1, 0]], c=2)], "Oxygen in the middle of a flat solid body against its thickness. It falls slowly at first, then faster: 75 per cent at 0.5 mm, 36 per cent at 0.8 mm and nothing from 1 mm on.", w=340, h=220)),
    WX("Growing in armour", "A young grasshopper is 6 mm long when it hatches. Each time it sheds its skin it becomes 1.3 times as long. How long is it after 5 moults? Draw the length against the number of moults in your mind: is it a straight line?",
       [STEP("plan", "Multiply by 1.3 for each moult."),
        STEP("solve", "$6 \\times 1.3 = 7.8$ mm, then 10.1, 13.2, 17.1 and 22.3 mm."),
        STEP("solve", "Or at once: $6 \\times 1.3^5 = 6 \\times 3.71 = 22.3$ mm."),
        STEP("solve", "The steps get larger: 1.8 mm at first, 5.2 mm at the end. So the line bends upwards, and between the moults it is flat, like a staircase."),
        STEP("check", "22 mm is a good size for a grown grasshopper.")],
       "about 22 mm; a staircase with growing steps", slip="Adding $5 \\times 0.3$ and multiplying by 2.5."),
    WX("Ploughs without a farmer", "On a good field there are 150 earthworms under each square metre. Each of them passes 0.2 g of soil through its body a day. How much soil is that on a field of 2000 square metres in 200 days of a year?",
       [STEP("plan", "Worms on the field × soil a day × days."),
        STEP("solve", "$150 \\times 2000 = 300\\,000$ worms."),
        STEP("solve", "$300\\,000 \\times 0.2 = 60\\,000$ g = 60 kg a day."),
        STEP("solve", "$60 \\times 200 = 12\\,000$ kg = 12 tonnes."),
        STEP("check", "This is a load for a truck, moved by animals that nobody sees. Poison on the field stops them.")],
       "12 tonnes of soil in a year",
       your_turn=(1, N(1, "o4", "On a poor field there are only 20 earthworms under each square metre. How many live under a field of 2000 square metres?", 40000, "", "20*2000",
           ["Number = worms for each square metre × area.", "$20 \\times 2000$.", "$2 \\times 2 = 4$, and four zeros.", "40,000."], "$20 \\times 2000 = 40\\,000$.")))],
  problems=[
    # ---- Day 1: sponges, hydra, worms ----
    D(1, C(1, "o1", "Which animal pumps water through the pores of its body to get its food?", [("Hydra", "It catches its prey with stinging arms."), ("*Sponge", "Yes."), ("Flatworm", "It has a mouth on its underside."), ("Earthworm", "It eats its way through the soil.")],
      ["Which animal has pores all over?", "The name Porifera means: it carries pores.", "Who is called Porifera?", "The sponges."], "Sponges, the Porifera, filter their food out of the water.")),
    D(1, C(1, "o1", "What can an earthworm do with its two openings that a flatworm can't do with its one?", [("Breathe and drink at the same time, like a fish", "Both breathe through the skin."), ("*Go on eating while waste leaves at the other end", "Yes: like a belt in a factory."), ("See to the front and to the back", "It has no eyes."), ("Live both in water and on land", "Openings don't decide this.")],
      ["What goes through the single opening of a flatworm?", "Food in, and waste out.", "Can both happen at the same time?", "No. So what do two openings allow?"], "Food moves one way, so it can eat without a break.")),
    D(1, N(1, "o4", "A sponge as large as a one-litre bottle pumps 20,000 litres of water through its body in a day. How many litres is that in one minute?", 13.9, "", "20000/24/60",
      ["How many minutes has a day?", "$24 \\times 60 = 1440$.", "$20\\,000 \\div 1440$.", "About 14."], "$20\\,000 \\div 1440 \\approx 14$ litres a minute, as much as a tap that is fully open.")),
    D(1, S(2, "o1", "Sana writes about the earthworm. Which line is wrong?", ["Its body is made of many rings.", "Blood flows through it in vessels.", "It breathes with small lungs.", "It makes the soil loose and fertile."], 2, "It has no lungs. Oxygen gets in through its moist skin, and the blood carries it on.",
      ["How does oxygen get into an earthworm?", "Through its skin.", "What must the skin be like?", "Moist. So which line is wrong?"], "Line 3: it breathes through its moist skin.")),
    D(1, C(2, "o3", "Some jellyfish are a metre wide and have neither blood nor lungs. Why don't their cells suffocate?", [("They need no oxygen at all, only light and food", "All animals need it."), ("*The living cells lie in thin layers at the surface", "Yes: every cell is close to the water."), ("They come up for air every few minutes", "They have no lungs to fill."), ("They are made of a single cell", "They have millions of cells.")],
      ["Of what does a jellyfish mostly consist?", "Of jelly, which hardly needs any oxygen.", "Where are its living cells?", "In two thin layers, inside and outside. How far is the water from them?"], "Only thin layers are alive, and the water is close to both of them.")),
    D(1, X(3, "o3", "After heavy rain many earthworms come out of the ground. On a dry road in the sun they die within an hour. Explain what the skin of an earthworm has to do with this, and why it needs blood although it breathes through its skin.",
      "An earthworm has no lungs. Oxygen gets in through its skin, and this works only if the skin is moist, because the gas must first dissolve in water. In the sun the skin dries, no more oxygen gets in, and the worm suffocates and dries out at the same time. In wet ground the air between the crumbs of soil is gone, so many worms come up. The skin alone isn't enough, because the worm is several millimetres thick. Oxygen creeps only about half a millimetre into the tissue. Blood runs in fine vessels just under the skin, takes up the oxygen there and carries it to the cells in the middle.",
      ["It breathes through its moist skin.", "In the sun the skin dries, so no oxygen gets in.", "Oxygen creeps only a short way into tissue.", "Blood takes it from the skin to the inner cells."],
      ["What does a gas need to get through a skin?", "A film of water.", "What happens to it in the sun?", "It dries. And how do the cells in the middle get their oxygen?"],
      "Only a moist skin lets oxygen in. The blood carries it to the middle, which creeping alone would never reach.")),
    D(1, N(3, "o4", "If you cut a flatworm into pieces, each piece grows into a whole worm in 3 weeks. Somebody starts with 1 worm and cuts every worm into 4 pieces, every 3 weeks. How many worms are there after 15 weeks?", 1024, "", "4^5",
      ["How many times is everything cut?", "$15 \\div 3 = 5$ times.", "Each time the number becomes 4 times as large.", "$4^5 = 1024$."], "$4^5 = 1024$: a worm that makes clones of itself."), ch=True),
    # ---- Day 2: arthropods, molluscs, echinoderms ----
    D(2, LABEL(1, "o2", "A grasshopper. Name the numbered parts.", L_INS, IP,
      ["Where are the eye and the mouth?", "On the head. Where do the legs begin?", "At the middle part. What lies behind it?", "1 head, 2 middle part, 3 hind part, 4 feeler, 5 wing."], "1 head, 2 middle part, 3 hind part, 4 feeler, 5 wing.", extra=["shell"])),
    D(2, C(1, "o2", "Why is a spider not an insect?", [("It makes a web", "Some insects spin threads, too."), ("It eats other animals, mostly flies", "So do many insects."), ("*It has eight legs and two body parts", "Yes."), ("It is smaller than most insects", "Many insects are smaller.")],
      ["Count its legs.", "Eight.", "And how many has an insect?", "Six, and three body parts."], "Eight legs and two parts: an arachnid.")),
    D(2, C(2, "o2", "None of these is a fish. Which one is an **arthropod**?", [("Starfish", "It has a spiny skin and five arms."), ("Jellyfish", "It is a relative of the hydra."), ("Cuttlefish", "It is a mollusc with arms."), ("*Silverfish", "Yes: an insect without wings, with six legs.")],
      ["Which of them has jointed legs?", "One of them runs about in bathrooms.", "How many legs has it?", "Six: it is an insect."], "The silverfish is an insect.")),
    D(2, N(2, "o4", "A silkworm is 3 mm long when it hatches and 75 mm when it is grown. It sheds its skin 4 times. By what factor does its length grow on average from one skin to the next?", 2.24, "", "(75/3)^0.25",
      ["By what factor does it grow altogether?", "$75 \\div 3 = 25$.", "Which number, multiplied by itself four times, gives 25?", "$2.24 \\times 2.24 = 5$ and $5 \\times 5 = 25$."], "$\\sqrt[4]{25} = \\sqrt{5} = 2.24$: it doubles and more in each skin.", tol=0.03)),
    D(2, O(2, "o2", "A crab grows out of its armour. Put the steps in order.", ["A new soft skin forms under the old one", "The old armour splits along the back", "The crab pulls itself out backwards", "It drinks water and swells", "The new armour hardens"],
      ["What must be ready before the old one is thrown off?", "A new skin.", "When does it stretch?", "While the new one is still soft."], "New skin, split, out, swell, harden. In these hours it hides, because it is soft and without defence.")),
    ADV(2, X(3, "o2", "In films there are ants as large as dogs. Give two reasons from the build of insects why they don't exist.",
      "First the skeleton. It is an armour on the outside. If an ant were a hundred times as long, it would be a million times as heavy, but the cross-section of its legs would be only ten thousand times as large. To carry the weight, the armour would have to be so thick that there would be hardly any room for muscles. And each time it sheds its skin it would be soft for hours and would sink down under its own weight. Second the breathing. Insects have no lungs, and their blood carries no oxygen. Air creeps through fine tubes from the sides of the body to the cells. Over a few millimetres this is quick. Over half a metre it would be much too slow.",
      ["Armour: weight grows faster than the strength of the legs.", "At moulting it is soft and couldn't hold itself up.", "Breathing: air creeps through tubes.", "Over long ways this is too slow."],
      ["What carries the body of an insect?", "Its armour. What happens to the weight if everything is ten times as long?", "It becomes a thousand times as large.", "And how does oxygen get to its cells?"],
      "Armour gets too heavy and is soft after each moult, and air creeps too slowly through long tubes.")),
    D(2, C(3, "o2", "An octopus has no shell, eight arms and clever eyes. Which feature still shows that it belongs to the same group as the snail?", [("It lives in the sea like many snails", "A home isn't a feature of the group."), ("*A soft body without rings, and arms that grow from the foot", "Yes: this is the plan of the molluscs."), ("It has eight arms, and a snail has eight feelers", "A snail has two or four."), ("It eats crabs", "What it eats doesn't decide.")],
      ["What is common to snail, mussel and octopus?", "A soft body without rings.", "What has the snail's foot become?", "In the octopus: the arms round its head."], "The foot has turned into arms, and the soft body without rings has stayed."), ch=True),
    # ---- Day 3: the model ----
    MODEL(N(1, "o3", "Choose the body that is flat and solid, 0.5 mm thick. How many per cent of the oxygen reach the middle?", 75, "%", "(1-0.25)*100",
      ["Choose “flat and solid”.", "Set the thickness to 0.5 mm.", "Read the last box at the top.", "75%."], "75%: a loss of $0.5^2 = 0.25$.")),
    MODEL(C(2, "o3", "Compare a flat and a round body, both solid and **1 mm** thick. What do you find?", [("Both get nothing in the middle", "Look at the round one again."), ("The flat one is better off", "Read both numbers."), ("*The round one still gets half: oxygen comes from all round", "Yes: 50% against 0%."), ("Both get the same, because the thickness is equal", "The shape makes a difference.")],
      ["Read the value for the flat body at 1 mm.", "0%.", "And for the round one?", "50%. From how many sides does oxygen come?"], "A flat body is reached from two sides, a round one from all round.")),
    D(3, N(2, "o3", "How thick is a flat, solid body if only **36%** of the oxygen reach the middle? Answer in millimetres.", 0.8, "mm", "sqrt(1-0.36)",
      ["Make the body thicker step by step.", "0.6 mm gives 64%, 0.7 mm gives 51%.", "0.8 mm?", "36%: $1 - 0.8^2 = 0.36$."], "$1 - 0.8^2 = 0.36$: 0.8 mm."), usesModel=True),
    D(3, C(2, "o3", "The graph shows three bodies. Which curve belongs to the **hydra**, a bag with thin walls?", [("A, which falls to zero at 1 mm", "This is the flat, solid body."), ("B, which falls to zero at 1.4 mm", "This is the round, solid body."), ("*C, which hardly falls at all", "Yes: every cell lies close to the water."), ("None: a hydra gets no oxygen", "It lives, so it must get some.")],
      ["How thick is the wall of a hydra?", "Only a small part of its whole width.", "So how far is the way for oxygen?", "Very short. Which curve fits?"], "Thin walls with water on both sides: hardly any loss."), figure=PLOT((0, 2, "thickness (mm)", 0.5), (0, 110, "oxygen at the innermost cell (%)", 20), [dict(line=[[0, 100], [.2, 96], [.4, 84], [.6, 64], [.8, 36], [.9, 19], [1, 0]], c=2, w=2.6, smooth=True), dict(line=[[0, 100], [.3, 95.5], [.6, 82], [.9, 59.5], [1.1, 39.5], [1.3, 15.5], [1.414, 0]], c=1, w=2.6, smooth=True), dict(line=[[0, 100], [.5, 99.7], [1, 99], [1.5, 97.7], [2, 96]], c=3, w=2.6), dict(text="A", at=[.68, 38], c=2), dict(text="B", at=[1.24, 42], c=1), dict(text="C", at=[1.7, 86], c=3)], "Oxygen at the innermost cell against the thickness of three bodies. Curve A falls to zero at 1 mm. Curve B falls to zero at 1.4 mm. Curve C stays above 95 per cent up to 2 mm.", w=350, h=230)),
    D(3, K(2, "o3", "An animal has blood in fine pipes. Which graph shows the oxygen at its innermost cell when the body gets thicker?", "oxygen in the middle (up) against thickness (across)", ["flat", "falling-line", "falling-curve", "rising-line"], "flat",
      "Yes: a pipe runs close to every cell, however thick the body is.", {"falling-line": "That would be so if the oxygen had to creep all the way.", "falling-curve": "The blood flows. It doesn't have to creep.", "rising-line": "More flesh doesn't make more oxygen."},
      ["Choose the body with blood in the model.", "Make it thicker.", "Does the number change?", "No."], "With blood the thickness no longer matters.")),
    ADV(3, N(3, "o3", "To creep 0.05 mm into tissue, oxygen needs about 1 second. The time grows with the **square** of the distance. How many **hours** would it need for 5 mm, half the thickness of your finger?", 2.78, "h", "(5/0.05)^2/3600",
      ["How many times as far is it?", "$5 \\div 0.05 = 100$ times.", "The time is $100^2 = 10\\,000$ times as long: 10,000 s.", "$10\\,000 \\div 3600 = 2.8$ hours."], "$100^2 = 10\\,000$ s $\\approx 2.8$ h. Without blood your finger would be dead long before.", tol=0.04)),
    D(3, X(3, "o3", "Use the model to explain why a hydra can be 3 mm wide and a flatworm only about 0.5 to 1 mm thick, although neither of them has blood. Then plan an animal that is 20 cm thick. What would it need? Give at least three things.",
      "In the model the flat, solid body gets no oxygen in the middle from 1 mm on, because every cell on the way takes some. In the bag with thin walls there are still more than 90% at 3 mm. The hydra isn't solid. It is hollow, and there is water inside and outside, so each cell lies only a fraction of a millimetre from the water. An animal of 20 cm needs pipes that run close to every cell. It needs a liquid in them that can carry much oxygen, and a pump that keeps it moving. It needs a large, thin, moist surface where oxygen gets into the blood, such as gills or lungs. And it also needs a skeleton that holds so much weight. All this together is a body with systems of organs.",
      ["Reads the model: solid, nothing in the middle from 1 mm on; bag over 90% at 3 mm.", "Hydra is hollow: each cell is close to the water.", "Large animal: pipes with blood and a pump.", "A surface for taking up oxygen, or a skeleton."],
      ["Where is there water in a hydra?", "Outside and inside.", "How far is its innermost cell from the water?", "Less than the thickness of its wall. What does a large animal use instead?"],
      "A hydra is hollow and thin-walled, a flatworm solid. A large animal needs vessels, blood, a heart, lungs or gills, and a skeleton."), ch=True, usesModel=True),
    # ---- Day 4: the investigation ----
    D(4, DATA(2, "o4", "Use your own table. Plot the number of animals against how damp the place is, and draw the best straight line. How many more animals come with each step of dampness?", "slope", 0, 1, 2.1, "",
      ["Dampness goes across, animals go up.", "Draw a straight line through the middle of the points.", "Gradient = rise ÷ run.", "The gradient is {value} animals for each step."], "With each step of dampness about {value} more animals are found.", tol=0.12)),
    D(4, C(2, "o3", "Why do so many small animals of the soil live in damp places?", [("They need a place where they can swim", "Most of them can't swim."), ("It is warmer where the ground is damp", "It is usually cooler there."), ("*They have a moist skin, or lose water fast", "Yes: small bodies have much surface."), ("They drink only once in their lives", "They need water again and again.")],
      ["What happens to an earthworm on a dry road?", "Its skin dries and it suffocates.", "What about woodlice and slugs?", "They lose water fast. So where do they stay?"], "Small, soft bodies dry out quickly and need moist air and a moist skin.")),
    TOOL(C(2, "o4", "Which sentence belongs under **Conclusion** in your report?", [("I lifted four stones between 4 and 5 o'clock", "This is what you did: the method."), ("Under the dry stone there was 1 animal, under the wettest 7", "This is a result."), ("*The damper the place, the more small animals lived there", "Yes: it answers the question you asked."), ("Put each stone back as it was", "This is a rule for the method.")],
      ["What does a conclusion do?", "It answers the question.", "What was the question?", "Whether more animals live where it is damp."], "The conclusion answers the question. Steps belong to the method, numbers to the results.")),
    D(4, X(2, "o2", "Under a stone you find a small grey animal with seven pairs of legs, a hard skin in rings, and two pairs of feelers, one of them tiny. Your friend says it is an insect. Explain why she is wrong, to which large group it belongs, and who its relatives are.",
      "Insects have three pairs of legs, and this animal has seven. So it isn't an insect. It has jointed legs and a hard skin, which makes it an arthropod. Two pairs of feelers are the mark of the crustaceans, the group of crabs and shrimps. It is a woodlouse, one of the few crustaceans that live on land. It still breathes with a kind of gills, and that is why it stays where it is damp.",
      ["Insects have six legs, this one fourteen.", "Jointed legs and a hard skin: arthropod.", "Two pairs of feelers: crustacean.", "Relatives: crabs, shrimps or prawns; or: it breathes with gills and needs damp places."],
      ["How many legs has an insect?", "Six.", "Which arthropods have two pairs of feelers?", "The crustaceans. Who belongs to them?"],
      "Fourteen legs: no insect. Jointed legs, hard skin, two pairs of feelers: a crustacean, the woodlouse.")),
    ADV(4, M("A class caught small animals in cups sunk into the ground overnight, in a garden and in a field that is sprayed with poison. All were counted and set free.",
      [N(2, "o4", "In the garden, what share of the animals were insects, in per cent?", 60, "%", "(18+24)/70*100",
         ["Which rows are insects?", "Beetles and ants.", "$18 + 24 = 42$ of 70.", "$42 \\div 70 = 60\\%$."], "$(18 + 24) \\div 70 = 60\\%$."),
       C(3, "o2", "Which group has suffered most in the field, compared with the garden?", [("Ants, because there are 6 fewer", "18 of 24 are still there: 75%."), ("Beetles, because there are 12 fewer", "6 of 18 are left: a third."), ("*Spiders: only one tenth is left", "Yes: 1 of 10."), ("Woodlice, because there are only 3", "3 of 18 are left: a sixth.")],
         ["Compare shares, not differences.", "Beetles: $6 \\div 18$. Ants: $18 \\div 24$.", "Spiders: $1 \\div 10$. Woodlice: $3 \\div 18$.", "The smallest share is that of the spiders."], "Spiders: $1 \\div 10 = 10\\%$ are left. They are hit by the poison, and their food is gone as well.")],
      table=TABLE(["", "Garden", "Field"], [["Beetles", "18", "6"], ["Ants", "24", "18"], ["Spiders", "10", "1"], ["Woodlice", "18", "3"], ["All", "70", "28"]]))),
    D(4, E(1, "o4", "A hive needs the nectar of about 4 million flowers for one kilogram of honey. Estimate how many flowers stand behind one teaspoon of 7 g, in thousands.", 28, "", 1.5, ["How many flowers for 1 g?", "$4\\,000\\,000 \\div 1000 = 4000$.", "$4000 \\times 7$.", "28,000."], "$4000 \\times 7 = 28\\,000$ flowers in one teaspoon.")),
    D(4, X(3, "o2", "Some people say: “If all insects disappeared, we would be better off: no mosquitoes, no termites, no flies.” Write an answer that is fair. Name what would be better, and then what would happen to crops, to soil, to other animals, and to us.",
      "Some things would be better at first. There would be no malaria and no dengue, because mosquitoes carry them, and no locusts and termites. But most crops with flowers are pollinated by insects: mango, mustard, apple, sunflower and many vegetables. Their harvest would collapse. Rice and wheat would still grow, because the wind pollinates them, so our food would be poor and one-sided. Dung, leaves and dead animals would pile up, because beetles and flies clear away much of them. Frogs, lizards, bats and most birds feed on insects or give them to their young. They would starve, and then the animals that eat them. So we would lose far more than we gained. It is wiser to fight the few harmful kinds and to protect the others.",
      ["Better: no mosquitoes and the illnesses they carry (or no crop pests).", "Crops: less pollination, smaller harvests.", "Soil or waste: dung and dead things pile up.", "Other animals: birds, frogs or bats starve; comes to a fair judgement."],
      ["Which illnesses do insects carry?", "Malaria and dengue.", "Who pollinates mango and mustard?", "Flies and bees. Who eats insects?"],
      "Gain: fewer illnesses and pests. Loss: pollination, clean soil, and food for birds, frogs and bats. The loss is far larger."), ch=True)],
  exit=[
    C(1, "o1", "Which animal has rings, blood and no legs?", [("Roundworm", "It is smooth and has no blood vessels."), ("Flatworm", "It is flat and has no blood."), ("*Earthworm", "Yes."), ("Centipede", "It has legs on every ring.")],
      ["Which worm has rings?", "A ringed worm.", "Name one from the garden.", "The earthworm."], "The earthworm, a ringed worm."),
    C(2, "o2", "What do a beetle, a crab and a scorpion have in common?", [("Six legs", "Only the beetle has six."), ("Wings", "Only the beetle has wings."), ("*Jointed legs and a hard skin outside", "Yes: they are arthropods."), ("A shell of lime that grows with them", "That is a snail.")],
      ["What does the word arthropod mean?", "Jointed feet.", "Where is their skeleton?", "Outside."], "Jointed legs and an outer skeleton."),
    C(2, "o3", "Why must a flatworm be flat?", [("So that it fits better under flat stones", "Round worms fit there as well."), ("*Without blood each cell must lie near the surface", "Yes."), ("So that fish don't see it", "It hides, but that isn't the reason."), ("Because it has no bones", "Earthworms have none either, and are round.")],
      ["Has it blood or lungs?", "No.", "How does oxygen get to its cells?", "It creeps in from outside, and not far."], "Without blood oxygen gets only about half a millimetre deep."),
    N(2, "o4", "About 1,000,000 of the 1,500,000 known species of animals are insects. What share is that, in per cent?", 66.7, "%", "1000000/1500000*100",
      ["Share = part ÷ whole.", "$1 \\div 1.5 = 0.667$.", "Times 100.", "67%."], "$1\\,000\\,000 \\div 1\\,500\\,000 = 67\\%$: two out of three."),
    X(2, "o2", "A snail and a crab both have a hard cover. Compare the two: what is it made of, does it grow with the animal, and what does each do when it gets larger?",
      "The snail has a shell of lime. It grows at its edge for as long as the snail lives, so the snail never leaves it. The crab has an armour of chitin with some lime. It covers the whole body with joints and can't grow. So the crab has to throw it off from time to time. Then it is soft for some hours, swells, and a new, larger armour hardens.",
      ["Snail: shell of lime.", "It grows along, so it is never changed.", "Crab: armour of chitin that can't grow.", "The crab sheds it and hardens a new one."],
      ["Where does a snail's shell get larger?", "At its edge.", "Can an armour with joints do this?", "No. So what does a crab do?"],
      "A shell of lime grows along. An armour of chitin has to be shed.")],
  prediction=PRED("thick", "A flat, solid animal without blood is **0.5 mm** thick. Its innermost cells get **75%** of the oxygen that is in the water.",
      "Nothing is left for the innermost cells. The way is twice as long, and there are also twice as many cells on it that take their share. So the loss isn't doubled but becomes four times as large: from 25% to 100%. Therefore a flatworm has to stay flat. Now choose the bag with thin walls and then the body with blood, and make them as thick as you like.",
      "On the left you see a slice through the body, in water. Red cells get plenty of oxygen, grey ones none. On the right is how much reaches the innermost cell for each thickness.",
      frm=0.5, to=1, set={"plan": 0}, question="It grows to **1 mm**, twice as thick. How much oxygen do the innermost cells get now?", caption="Twice as thick: what reaches the middle?"),
  inv=INV("Do more small animals live where it is damp?",
      "How damp the place is: 0 dry, 1 a little damp, 2 damp, 3 wet", "Number of small animals under it",
      ["Stones or pots of about the same size", "The same garden, on the same day, at the same time", "One minute of counting for each"],
      ["Choose four stones, flower pots or heaps of leaves in places that are dry, a little damp, damp and wet. Feel the soil with a finger beside them and give it a number from 0 to 3.", "An adult lifts the first one, always away from both of you, like a lid.", "Count all small animals for one minute. Don't touch them.", "For each kind note: no legs, six, eight or more? Rings? A shell?", "Put the stone back gently, just as it was. It is the roof of a house.", "Do the same with the others.", "If you can, look at two places of each kind and take the mean."],
      "Scorpions, snakes and centipedes rest under stones. An adult lifts the stones with a stick or with thick gloves, never with a bare hand, and you stand well back. Watch only. Take nothing with you, and wash your hands afterwards.",
      [("Dampness", ""), ("Small animals", "")],
      "Where did you find the most? Which groups did you see, and what told you so? Why do most of them avoid dry places? What would a spade or poison do to them?"),
  sample=[[0, 1], [1, 3], [2, 6], [3, 7]],
  vocab=[("Invertebrate", "An animal without a backbone."), ("Cnidaria", "Hydra, jellyfish and corals: two layers and stinging cells."), ("Annelida", "Ringed worms, such as the earthworm."), ("Arthropoda", "Animals with jointed legs and a hard outer skin."),
         ("Mollusca", "Soft animals with a foot, often with a shell."), ("Echinodermata", "Starfish and sea urchins: a spiny skin and five equal parts."), ("Moulting", "Throwing off the old armour in order to grow."), ("Symmetry", "Parts that match: all round, or left and right.")],
  judge=J("A green caterpillar sits on a curry leaf. It has three pairs of thin legs behind its head and five pairs of thick stumps farther back.",
      "Kavya: “It has sixteen legs, so it can't be an insect.”",
      "Dev: “Only the three front pairs have joints. The others are stumps of skin. It is a young butterfly, and so it is an insect.”",
      "b", "Dev is right. Only jointed legs count, and of these it has six, as every insect has. The stumps hold it on the leaf and disappear when it turns into a butterfly in its case. Many insects look quite different when they are young. So look at the joints before you count.", mis=SIXLEGS),
  puzzle=("The islands of Lakshadweep lie in the middle of the Indian Ocean, where the water is more than a thousand metres deep. There is no rock on them like that of the mainland. Dig, and you find only white lime. These islands were built by animals, each of them only a few millimetres large. How can such tiny animals build an island?",
      "They are corals, relatives of the hydra. Each one is a small bag with stinging arms, and it builds itself a cup of lime to sit in. It makes more of its kind by budding, and the buds stay together. When old ones die, the next ones build on top of them. So a reef grows by about a centimetre a year, and in a million years that can be kilometres. It began on the edge of a volcano that slowly sank into the sea, and the corals kept up with it, because they need light. They need it for the green protists that live inside them and feed them with sugar. If the water gets too warm, the corals throw these partners out, turn white and starve. So a house for thousands of other animals, and the ground under the feet of 70,000 people, depend on animals as small as a grain of rice."),
  additional=[ADD("Four groups of arthropods", "IGCSE 1.3",
      "Cambridge asks you to tell apart four groups of arthropods by what you can **see and count**.\n\n**Insects** (ant, butterfly): three pairs of legs, three parts of the body, one pair of feelers, mostly two pairs of wings. **Arachnids** (spider, scorpion, tick): four pairs of legs, two parts, no feelers, no wings. **Crustaceans** (crab, prawn, woodlouse): five pairs of legs or more, two pairs of feelers, a crust that often contains lime. **Myriapods** (centipede, millipede): a long body of many similar rings with one or two pairs of legs on each, and one pair of feelers.\n\nIn an exam count the legs first and the feelers second. That is nearly always enough.",
      figure=FOUR_A, problems=[
        C(1, "o2", "An animal has four pairs of jointed legs, two body parts and no feelers. What is it?", [("An insect", "Insects have three pairs."), ("*An arachnid", "Yes: a spider, a scorpion or a tick."), ("A crustacean", "They have five pairs or more, and feelers."), ("A myriapod", "They have legs on every ring.")],
          ["Count the legs: four pairs.", "Which group has eight legs?", "Spiders and scorpions.", "The arachnids."], "Eight legs, no feelers: an arachnid."),
        N(2, "o4", "A centipede has 21 rings with one pair of legs each. A millipede has 46 rings with two pairs each. How many legs more has the millipede?", 142, "", "46*4-21*2",
          ["Legs of the centipede: $21 \\times 2$.", "42.", "Legs of the millipede: $46 \\times 4 = 184$.", "$184 - 42 = 142$."], "$46 \\times 4 - 21 \\times 2 = 184 - 42 = 142$ legs more.")])],
  toolkit=("Writing up an investigation", "A report has the same five parts all over the world, so that anybody can find what they need. **Question**: what did you want to know? **Method**: what did you do, so clearly that others could repeat it? **Results**: a table and a graph, without any opinion. **Conclusion**: the answer to your question, in one sentence. **Evaluation**: what might have gone wrong, and what would you do better? Keep the results and the conclusion apart. What you saw is one thing, what you think about it another."))

set_topics(C17, {"o1": "bio.soft-animals", "o2": "bio.shelled-animals", "o3": "bio.soft-animals", "o4": "bio.shelled-animals"})
