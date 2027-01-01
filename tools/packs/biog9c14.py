"""Grade 9 Biology, C14 Naming and sorting living things (NCERT Class 9 Ch 12; ICSE 4 the animal kingdom; IGCSE 1.2, 1.3).
Two concepts: why and how living things are sorted, with a key; kingdoms, ranks and scientific names.
Facts: Linnaeus gave every plant (1753) and animal (1758) a name of two words; two kingdoms; Haeckel three in 1866, Copeland four in 1938, Whittaker five
in 1969; Woese found the third kind of cell in 1977. Cytochrome c has 104 building blocks: chicken and human differ in about 13, tuna and human in 21, yeast and
human in about 45. Written with NCERT's Chapter 12 (Exploration, 2026-27) at hand."""
from lib import *
from draw import P, ar, big, box, circ, dim, dot, gl, ic, ln, set_topics, sw, tx
from bio import *
from life import *

FISHY = "Whatever lives in water and looks like a fish is a fish."
STILLP = "Living things that stay in one place are plants."
FIXED = "The five kingdoms are a fact of nature and will never change."

# ---------- pictures ----------
def name_card():
    it = [*tiger(64, 100, .95), *tiger(64, 32, .95, stripes=False, c='#e0b568', e='#8a5a22', mane=True)]
    it += [dict(z, slant=True) for z in (big('Panthera', 190, 92, 22, 1), big('tigris', 288, 92, 22, 2), big('Panthera', 190, 24, 22, 1), big('leo', 276, 24, 22, 2))]
    it += [tx('genus: the group', 190, 152, 1), tx('species: which one', 312, 152, 2), tx('capital letter', 190, 136, 1), tx('small letter', 312, 136, 2), ln([[190, 130], [190, 114]], 1, 1.5), ln([[300, 130], [292, 114]], 2, 1.5), tx('both in slanting letters', 236, 60)]
    return P(168, it, "A tiger and beside it the name Panthera tigris, a lion and beside it the name Panthera leo. The first word is the genus and begins with a capital letter. It is the same for both. The second word is the species and begins with a small letter. Both words are in slanting letters.", W=380)
NAMES_ = name_card()
def two_ways():
    bx = lambda x, y, w, h, c: box(x, y, w, h, c, False)
    it = [bx(6, 104, 182, 74, 1), bx(6, 24, 182, 74, 5), *whale(52, 128, .66), *shark(142, 130, .62), *bat_(52, 52, .62), *sparrow(142, 56, .7), tx('water', 14, 162, 1, 'start'), tx('air', 14, 82, None, 'start'), tx('by where they live', 97, 4)]
    it += [bx(206, 104, 186, 74, 2), bx(206, 24, 89, 74, 1), bx(303, 24, 89, 74, 5), *whale(256, 126, .66), *bat_(344, 128, .62), *shark(253, 48, .58), *sparrow(350, 50, .64), tx('hair and milk', 298, 162, 2), tx('gills', 214, 82, 1, 'start'), tx('feathers', 311, 82, None, 'start'), tx('by how they are built', 299, 4)]
    return P(184, it, "Four animals, sorted in two ways. By where they live: whale and shark in the water, bat and sparrow in the air. By how they are built: whale and bat together, because both have hair and give milk; the shark by itself with gills; the sparrow by itself with feathers.", W=398)
WAYS2 = two_ways()
KX = [42, 124, 206, 288, 370]
def kingdoms(words=True):
    G = '#8795ab'; seg = lambda *p: ln([list(q) for q in p], 5, 2)
    it = [tx('Has the cell a nucleus?', 166, 238, 1), seg((42, 226), (290, 226)), seg((166, 232), (166, 226)), seg((42, 226), (42, 122)), seg((290, 226), (290, 212)), tx('no', 52, 212, 2), tx('yes', 306, 217, 3)]
    it += [tx('Is it built of many cells?', 266, 198, 1), seg((124, 186), (308, 186)), seg((266, 192), (266, 186)), seg((124, 186), (124, 122)), seg((308, 186), (308, 172)), tx('no', 134, 172, 2), tx('yes', 324, 177, 3)]
    it += [tx('How does it get its food?', 292, 158, 1), seg((206, 146), (370, 146)), seg((288, 152), (288, 146)), *[seg((x, 146), (x, 136)) for x in (206, 288, 370)], tx('makes it', 206, 124, 3), tx('soaks it up', 288, 124, 3), tx('eats it', 370, 124, 3)]
    it += [*rod(30, 84, .8, 20), *rod(54, 66, .8, -30), *balls(38, 50, .55, 4), *slipper(124, 74, .82, 12), *fern(206, 60, .58), *mushroom(288, 50, .68, threads=False), *tiger(368, 66, .6)]
    for x, a, b in zip(KX, ('Monera', 'Protista', 'Plantae', 'Fungi', 'Animalia'), ('bacteria', 'paramecium', 'fern, mango', 'mould, yeast', 'ant, tiger')): it += ([tx(a, x, 24)] if words else [tx('12345'[KX.index(x)], x, 24)]) + ([tx(b, x, 8, 1)] if words else [])
    return P(250, it, "A key to the five kingdoms. Has the cell a nucleus? If not: Monera, such as bacteria. If yes: is it built of many cells? If not: Protista, such as paramecium. If yes: how does it get its food? It makes it: Plantae. It soaks it up: Fungi. It eats it: Animalia.", W=412)
KING = kingdoms()
def ranks():
    X0, CW = 92, 78; rows = [('kingdom', [('Animalia', 4)]), ('phylum', [('Chordata', 4)]), ('class', [('Mammalia', 4)]), ('order', [('Carnivora', 3), ('Primates', 1)]), ('family', [('Felidae', 2), ('Canidae', 1), ('Hominidae', 1)]), ('genus', [('Panthera', 1), ('Felis', 1), ('Canis', 1), ('Homo', 1)]), ('species', [('tigris', 1), ('catus', 1), ('lupus', 1), ('sapiens', 1)])]; C_ = ['#3f8fdc', '#3f8fdc', '#3f8fdc', '#c9602a', '#0b7d6f', '#8a68c4', '#8a68c4']
    it = []
    for r, (nm, cells) in enumerate(rows):
        y = 164 - r * 26; it.append(tx(nm, 84, y + 7, None, 'end')); c = 0
        for t, n in cells: it += [blob(roundbox(X0 + c * CW + 2, y, n * CW - 4, 21, 6), None, C_[r], 2), dict(tx(t, X0 + (c + n / 2) * CW, y + 6.5), **({'slant': True} if r > 4 else {}))]; c += n
    it += [*tiger(X0 + 38, 222, .62), *tiger(X0 + 118, 222, .56, False, False, '#c9c3bb', '#6b6259'), ic('person', X0 + 273, 199, 24)]
    it += dog(X0 + 196, 222, .58) + [tx(t, X0 + 39 + i * 78, 188 + 3) for i, t in enumerate(('tiger', 'cat', 'dog', 'you'))]
    return P(252, it, "The ranks of four animals in a table. Tiger, cat, dog and you share the kingdom Animalia, the phylum Chordata and the class Mammalia. Tiger, cat and dog share the order Carnivora; you belong to the Primates. Tiger and cat share the family Felidae. Each has its own genus and species: Panthera tigris, Felis catus, Canis lupus and Homo sapiens.", W=410)
def dog(x, y, k=1.0):
    a = dict(x=x, y=y, k=k); c, e = '#c99a62', '#6b4420'; leg = lambda u, d=0: B([(u - 4, 2), (u - 4 + d, -12), (u - 3 + d, -26), (u + 6 + d, -27), (u + 4 + d, -12), (u + 5, 2)], fill=c, edge=e, w=1.8 * k, **a)
    return [L([(-36, 8), (-48, 20), (-46, 30)], edge=e, w=5.6 * k, **a), L([(-36, 8), (-48, 20), (-46, 30)], edge=c, w=3.2 * k, **a), leg(-22, -2), leg(18, 2), B([(-38, 8), (-28, 13), (0, 10), (20, 14), (28, 10), (26, -5), (8, -8), (-14, -4), (-32, -7), (-39, -2)], fill=c, edge=e, w=2 * k, **a), leg(-30), leg(11), B([(20, 14), (26, 30), (38, 34), (46, 27), (62, 22), (62, 15), (48, 11), (32, 8)], fill=c, edge=e, w=2 * k, **a), B([(28, 32), (20, 24), (22, 12), (30, 16), (34, 28)], fill='#8a5f34', edge=e, w=1.6 * k, **a), B(oval(61, 20.5, 3, 2.6, 0, 7), fill='#1f2937', **a), B(oval(44, 24, 1.8, 1.8, 0, 6), fill='#1f2937', **a)]
RANKS = ranks()
LEAFG, LEAFE_ = '#8cc870', '#3f7f32'
def leafkey():
    """Four leaves and a key with three questions."""
    it = [*neem(50, 66, .8), blob([(140, 46), (122, 66), (124, 88), (142, 104), (160, 88), (162, 66)], LEAFG, LEAFE_, 2), blob([(141, 30), (141, 100)], edge=LEAFE_, w=1.6, open=True), blob([(142, 104), (143, 120)], edge=LEAFE_, w=2, open=True), blob([(228, 30), (219, 60), (220, 96), (228, 118), (236, 96), (237, 60)], LEAFG, LEAFE_, 2), blob([(228, 30), (228, 112)], edge=LEAFE_, w=1.6, open=True)]
    it += [*[blob([(313 + d * .3, 36), (313 + d, 76), (313 + d * 1.5, 116)], edge=LEAFE_, w=2.6, open=True) for d in (-7, 6)]]
    return P(138, it + [tx(t, x, 10) for t, x in zip('ABCD', (50, 142, 228, 313))], "Four leaves. A is made of many small leaflets along one stalk. B is one broad leaf with a pointed tip. C is one long narrow leaf. D is a pair of thin needles.", W=364)
def neem(x, y, k=1.0): return [L([(0, -44), (2, 0), (0, 46)], x, y, 0, k, LEAFE_, 2.4 * k)] + [B([(0, 0), (9, 6), (24, 3), (31, -5), (18, -6), (6, -4)], *at(0, v, x, y, 0, k), 12, k, LEAFG, LEAFE_, 1.3, flip=s < 0) for v in (-22, -6, 10, 26) for s in (1, -1)] + [B([(0, 0), (6, 9), (0, 22), (-6, 9)], *at(0, 40, x, y, 0, k), 0, k, LEAFG, LEAFE_, 1.3)]
FOUR = leafkey()
def differ():
    it = [tx('104 building blocks of the protein', 232, 156)]
    for y, n, d, t in ((112, 13, sparrow(46, 120, .5), 'chicken: 13 differ'), (68, 21, carp(46, 76, .52), 'tuna: 21 differ'), (24, 45, [blob(oval(42, 32, 13, 11, 10, 10), '#f4dfae', '#b58a35', 1.8), blob(oval(58, 38, 7, 6, 0, 8), '#f4dfae', '#b58a35', 1.6)], 'yeast: 45 differ')): it += [*d, blob(roundbox(92, y, 280, 16, 5), None, '#8795ab', 1.8), sw(94, y + 2, 276 * n / 104, 12, '#e0834a'), tx(t, 232, y + 23, 2)]
    return P(174, it, "Three bars stand for the 104 building blocks of a protein, compared with yours. In the chicken 13 of them differ, in the tuna 21 and in yeast 45.", W=384)
DIFFER = differ()

C14 = pack2("C14", year="bio-g9", sim="sortkey", covers=["bio.classifying", "bio.naming"], prereq=["bio.cell-types"], focus="how nearly two million kinds of living things get a name and a place",
  outcomes=["I can say why living things are sorted, and which features are good for sorting.",
            "I can place a living thing in one of the five kingdoms and give my reasons.",
            "I can write a scientific name correctly and put the ranks from kingdom to species in order.",
            "I can use a key, and work with numbers of species."],
  hook="A robin sings in Delhi, a robin sings in London and a robin sings in New York. They are three different birds. A starfish isn't a fish, a silverfish isn't one either, and a horseshoe crab is no crab. The brinjal in your kitchen is an aubergine in London and an eggplant in New York. So how can a scientist in Delhi be sure that a scientist in Tokyo is talking about the same living thing?",
  reveal="Each of the three robins has a second name, and it is the same in every language: *Copsychus fulicatus* in Delhi, *Erithacus rubecula* in London and *Turdus migratorius* in New York. Brinjal, aubergine and eggplant are all *Solanum melongena*. Such a name does more than point at a plant or an animal. Its first word tells you who the close relatives are. This week you learn to read these names, and to find the place of any living thing among two million others with just a few good questions.",
  core="Living things are sorted by **what they share**: how their cells are built, how many cells they have, how they feed, and what their DNA says. Where they live or what they look like from outside can mislead. The largest groups are the **kingdoms**: Monera, Protista, Fungi, Plantae and Animalia. Inside them come smaller and smaller groups, down to the **species**. Each species has a **scientific name** of two words that is the same all over the world.",
  chapter=[
    SEC("One name for the whole world",
        "People name what they see around them, and each language does it in its own way. So one plant has many names, and one name may mean several animals. In the 1750s the Swedish naturalist Carl Linnaeus put an end to this. He gave every kind a name of **two words**. The first word is the **genus**, a group of close relatives. It starts with a capital letter. The second word tells which **species** it is, and it starts with a small letter. In print both are slanted; by hand you underline each of them. The tiger is *Panthera tigris*, the lion *Panthera leo*. Without having seen either, you know that they are near relatives.",
        figure=NAMES_),
    SEC("Why sort at all?",
        "Nearly two million species have a name so far, and each year about 18,000 are added. India has only 2.4% of the world's land, but about 7% of all known species. Without order nobody could find anything in such a crowd. Sorting also lets you **predict**. If somebody finds an unknown animal with hair, you can say at once that it feeds its young on milk and has a backbone. And sorting shows **who is related to whom**. When a medicine against cancer was found in the bark of an American yew, chemists knew where to look for more: in the other yews, one of which grows in the Himalayas."),
    SEC("Which features count?",
        "A whale lives in the sea and has fins, like a shark. A bat flies, like a sparrow. But look closer. Whale and bat breathe with lungs, have hair, and give milk. So they belong together, however different their lives are. Shape and home show how an animal **lives**. How it is built inside shows **where it comes from**. That is why biologists ask first about the cell: has it a nucleus and a wall? Is there one cell, or are there many? Then: how does it feed, and how does it reproduce? Today they also compare the DNA. The more two living things have in common there, the closer their relationship.",
        figure=WAYS2),
    SEC("From two kingdoms to five",
        "Linnaeus knew two kingdoms, plants and animals. Then microscopes showed tiny creatures that fitted neither, so in 1866 they got a kingdom of their own. In 1938 those without a nucleus were taken out of it. In 1969 the American Robert Whittaker separated the fungi from the plants, because they soak up food instead of making it. That makes **five kingdoms**, and they are still used in school. But the work goes on. In 1977 Carl Woese compared a part of the ribosomes and found that there are two kinds of cells without a nucleus, as different from each other as from us. So above the kingdoms there are now **three domains**: Bacteria, Archaea and Eukarya, which takes in all cells with a nucleus.",
        figure=KING),
    SEC("Boxes inside boxes",
        "An address goes from country to house. In the same way a kingdom holds several **phyla**, a phyla's members are split into **classes**, and so on: kingdom, phylum, class, order, family, genus, species. At each step the group gets smaller, and its members have more in common. All members of a **species** can have young together that can have young of their own. You, a dog and a tiger are in one class, because all three have hair and drank milk. Dog and tiger share an order as well. With the cat the tiger shares even the family.".replace("a phyla's members are split", "a phylum is split"),
        figure=RANKS)],
  points=["Sort by how living things are built and what their DNA says, not by where they live.",
          "No nucleus: Monera. One cell with a nucleus: Protista. Many cells: Plantae make food, Fungi soak it up, Animalia eat it.",
          "Kingdom, phylum, class, order, family, genus, species: smaller and smaller, more and more alike.",
          "A scientific name: Genus with a capital, species small, both slanted or underlined.",
          "The system is a tool made by people. It changes when we find out more."],
  eqs=[("\\text{share} = \\frac{\\text{number in the part}}{\\text{number in the whole}} \\times 100\\%", ""),
       ("2^{n} \\ge N", "n yes-or-no questions are enough for N kinds, if each one splits the group in half.")],
  mis=[(FISHY, "Look at how it breathes and how it feeds its young. Whales and dolphins have lungs, hair and milk, so they are mammals. Starfish have neither a backbone nor fins."),
       (STILLP, "Sponges and corals are fixed to a rock all their lives, and they are animals: they eat. Mushrooms don't walk about either, and they are fungi. Ask how it gets its food."),
       (FIXED, "There have been two, three, four and five kingdoms, and now three domains. The living things didn't change. Our knowledge did.")],
  worked=[
    WX("Which kingdom?", "Four finds from a pond: (a) a single cell with a nucleus that swims with hairs and eats bacteria; (b) pale threads on a sunken twig, many cells with walls, no green; (c) a blue-green thread of cells without a nucleus; (d) a brown crust on a stone that looks like a plant, many cells without walls, which filters food out of the water.",
       [STEP("plan", "Ask three questions in this order: a nucleus? many cells? how does it feed?"),
        STEP("solve", "(a) Nucleus yes, one cell: **Protista**."),
        STEP("solve", "(b) Nucleus, many cells, no green, so it soaks up food from the twig: **Fungi**."),
        STEP("solve", "(c) No nucleus: **Monera**, although it is green."),
        STEP("solve", "(d) Many cells, no walls, it eats: **Animalia**. It is a sponge."),
        STEP("check", "Colour and staying in one place decided nothing. The cell and the food did.")],
       "(a) Protista, (b) Fungi, (c) Monera, (d) Animalia", slip="Putting (c) with the plants because it is green."),
    WX("How closely related?", "All cells that breathe with oxygen have a certain protein of 104 building blocks. Compared with yours, it differs in 13 places in a chicken, in 21 in a tuna and in 45 in yeast. Give the differences in per cent. What do they tell you?",
       [STEP("plan", "Difference in % = places that differ ÷ 104 × 100."),
        STEP("solve", "Chicken: $13 \\div 104 = 12.5\\%$."),
        STEP("solve", "Tuna: $21 \\div 104 = 20.2\\%$."),
        STEP("solve", "Yeast: $45 \\div 104 = 43.3\\%$."),
        STEP("check", "The order fits what you would expect from their bodies: bird, fish, fungus. And more than half of the protein is the same in you and in yeast. All of them go back to common ancestors.")],
       "12.5%, 20.2% and 43.3%: the chicken is closest to us, yeast the farthest", figure=DIFFER),
    WX("Repair four names", "Correct what is wrong: Panthera Tigris, mangifera indica, HOMO SAPIENS, Sativum pisum (the pea).",
       [STEP("plan", "Genus first with a capital, species second and small, both slanted or underlined."),
        STEP("solve", "*Panthera tigris*: the species is written small."),
        STEP("solve", "*Mangifera indica*: the genus begins with a capital."),
        STEP("solve", "*Homo sapiens*: only the first letter is a capital."),
        STEP("solve", "*Pisum sativum*: the genus comes first."),
        STEP("check", "On paper, draw a line under each word, not one line under both.")],
       "*Panthera tigris, Mangifera indica, Homo sapiens, Pisum sativum*"),
    WX("India's share", "About 1.5 million species of animals are known, and about 105,000 of them have been found in India. India has 2.4% of the land on Earth. What is its share of the animals, and how many times as large is that as its share of the land?",
       [STEP("plan", "Share = part ÷ whole × 100. Then compare the two shares."),
        STEP("solve", "$105\\,000 \\div 1\\,500\\,000 = 0.07 = 7\\%$."),
        STEP("solve", "$7 \\div 2.4 = 2.9$ times."),
        STEP("check", "From the snow of the Himalayas to the rainforest of the Western Ghats and the coral of the islands there are very many kinds of homes. That fits a high number.")],
       "7%, about 2.9 times its share of the land",
       your_turn=(1, N(1, "o4", "Of about 11,000 species of birds on Earth, some 1350 have been seen in India. What is India's share of the birds, in per cent?", 12.3, "%", "1350/11000*100",
           ["Share = part ÷ whole.", "$1350 \\div 11\\,000 = 0.123$.", "Times 100.", "12.3%."], "$1350 \\div 11\\,000 \\times 100 = 12.3\\%$.")))],
  problems=[
    # ---- Day 1: names, and why we sort ----
    D(1, C(1, "o3", "Which is the correct way to print the scientific name of the mango?", [("Mango: *Mangifera Indica*", "The second word begins with a small letter."), ("*Mango: *Mangifera indica*", "Yes: genus with a capital, species small, both slanted."), ("Mango: *mangifera indica*", "The genus needs a capital letter."), ("Mango: *indica Mangifera*", "The genus comes first.")],
      ["Which word comes first?", "The genus.", "Which word has a capital letter?", "Only the genus."], "*Mangifera indica*.")),
    D(1, C(1, "o1", "Why do scientists in all countries use the same two words for a living thing?", [("Because Latin words are shorter than others", "Some of them are very long."), ("Because common names are forbidden in science", "They may be used, but they aren't clear enough."), ("*Because a common name can mean different things", "Yes: think of the three robins."), ("Because each country may choose its own two words", "Then the trouble would begin again.")],
      ["How many birds are called robin?", "At least three.", "What happens if two people use one word for two birds?", "They talk past each other. So each bird needs a name of its own."], "One species, one name, all over the world.")),
    D(1, N(1, "o4", "About 18,000 of the world's 300,000 species of flowering plants grow in India. What share is that, in per cent?", 6, "%", "18000/300000*100",
      ["Share = part ÷ whole.", "$18\\,000 \\div 300\\,000 = 0.06$.", "Times 100.", "6%."], "$18\\,000 \\div 300\\,000 \\times 100 = 6\\%$.")),
    D(1, C(2, "o1", "You want to find out whose relative an unknown animal is. What helps you **least**?", [("Whether it has a backbone", "This divides the animals into two large camps."), ("How its young are fed", "Milk, for instance, marks one whole class."), ("*The place where it was found", "Right: quite different animals share one home."), ("The order of the letters in its DNA", "This is the best clue of all.")],
      ["Think of a pond: who lives there?", "Frogs, fish, insects, snails.", "Are they all relatives?", "Not close ones. So the home says little."], "Very different living things share the same home.", ), figure=WAYS2),
    D(1, S(2, "o3", "Kabir writes about a name. Which line is wrong?", ["*Ficus religiosa* is the peepal tree.", "*Ficus benghalensis* is the banyan tree.", "Both belong to the same genus.", "So both belong to the same species."], 3, "They share the first word only. The second word is different, so they are two species.",
      ["Compare the first words.", "Both are *Ficus*.", "Compare the second words.", "They differ: line 4 is wrong."], "Line 4: same genus, but two species.")),
    D(1, X(3, "o1", "For a long time people took whales for fish. What would you look at to decide, and what would you find? Why did their shape mislead people?",
      "I would look at how the whale breathes, and find lungs: it has to come up for air. I would look at its young: they are born alive and drink milk. Whales even have a few hairs, and their blood is warm. All of this belongs to mammals, not to fish. Fish breathe with gills, and most of them lay eggs. The shape is misleading because every animal that swims fast needs a smooth body with fins. So different animals that live in the same way come to look alike, although they are not close relatives.",
      ["Breathing: lungs, not gills.", "Young: born alive, fed on milk (or: hair, warm blood).", "So the whale is a mammal.", "The shape comes from the way of life: whoever swims fast is shaped like this."],
      ["How does a whale breathe?", "With lungs, at the surface.", "What does a young whale drink?", "Milk. Why then does it look like a fish? Think of its way of life."],
      "Lungs, milk, hair: a mammal. The shape shows how it lives, not whose relative it is.")),
    D(1, N(3, "o4", "Scientists guess that there are 8.7 million species. About 2.1 million have a name, and 18,000 new ones are named each year. At this pace, how many years will it take to name the rest?", 367, "years", "(8.7e6-2.1e6)/18000",
      ["How many are still without a name?", "$8.7 - 2.1 = 6.6$ million.", "Divide by the number named in a year.", "$6\\,600\\,000 \\div 18\\,000 = 367$ years."], "$6\\,600\\,000 \\div 18\\,000 \\approx 367$ years. Many species will be gone before anybody has given them a name."), ch=True),
    # ---- Day 2: kingdoms and ranks ----
    D(2, O(1, "o3", "Put the ranks in order, from the largest group to the smallest.", ["Kingdom", "Phylum", "Class", "Order", "Family", "Genus", "Species"],
      ["Which group holds all animals?", "The kingdom.", "Which two make up the scientific name?", "Genus and species, and they come last."], "Kingdom, phylum, class, order, family, genus, species.")),
    D(2, C(1, "o2", "Yeast is a single cell with a nucleus and a wall. It soaks up its food. Why is it placed with the fungi and not with the protists?", [("It is too small to be a protist", "Many protists are just as small."), ("*Its wall and its way of feeding are those of a fungus", "Yes: and its DNA says the same."), ("It makes its own food, as all the other fungi do", "No fungus does that."), ("It has no nucleus, and all protists have one", "Yeast does have one.")],
      ["What is the wall of a fungus made of?", "Chitin, and so is the wall of yeast.", "How does yeast feed?", "It soaks up sugar, as moulds do."], "A rule has exceptions: wall, feeding and DNA make yeast a fungus.")),
    D(2, C(2, "o2", "A single cell with a nucleus is green, makes sugar in the light, and swims with a whip. In the dark it takes in food. Where does it belong?", [("Plantae, because it is green", "Plants have many cells."), ("Animalia, because it swims and takes in food", "Animals have many cells."), ("Monera, because it is a single cell", "Monera have no nucleus."), ("*Protista: one cell with a nucleus", "Yes. It is called Euglena.")],
      ["Nucleus?", "Yes: so it isn't Monera.", "One cell or many?", "One: so it is neither plant nor animal."], "One cell with a nucleus: Protista, whatever it eats."), figure=KING),
    D(2, N(2, "o4", "In a protein of 146 building blocks, human and gorilla differ in 1 place, human and mouse in 27. What is the difference between human and mouse, in per cent?", 18.5, "%", "27/146*100",
      ["Difference ÷ length.", "$27 \\div 146 = 0.185$.", "Times 100.", "18.5%. For the gorilla it is 0.7%."], "$27 \\div 146 \\times 100 = 18.5\\%$; for the gorilla only 0.7%.")),
    D(2, C(2, "o3", "Which two of these animals are most closely related?", [("Wolf and fox", "They share the family, but not the genus."), ("*Wolf and jackal", "Yes: both are in the genus *Canis*."), ("Fox and cat", "They share only the order."), ("Wolf and cat", "They share only the order.")],
      ["Go through the table from the bottom upwards.", "Which two share the lowest rank?", "Two of them have the same genus.", "Wolf and jackal."], "They share even the genus, *Canis*."), table=TABLE(["", "Wolf", "Jackal", "Fox", "Cat"], [["Order", "Carnivora", "Carnivora", "Carnivora", "Carnivora"], ["Family", "Canidae", "Canidae", "Canidae", "Felidae"], ["Genus", "*Canis*", "*Canis*", "*Vulpes*", "*Felis*"], ["Species", "*lupus*", "*aureus*", "*vulpes*", "*catus*"]])),
    ADV(2, X(3, "o2", "A friend wants to make things simple: “Let's put everything that has just one cell into one kingdom.” What problems would this cause? Use at least three living things.",
      "Then a bacterium, a paramecium and yeast would be in one group. But the bacterium has no nucleus, and the other two have one. This is the deepest difference between any two cells, much deeper than the number of cells. Yeast would be separated from the moulds, although it has the same kind of wall, feeds in the same way and has similar DNA. And the single green cell Chlamydomonas would be separated from its many-celled relatives among the green algae. So the group would hold things that have only one point in common, and it would tear relatives apart. You couldn't predict anything from it. A good group holds relatives.",
      ["Bacteria have no nucleus, protists and yeast have one.", "Yeast would be parted from the other fungi.", "Names a third example that fits, such as a green alga.", "Says what a good group does: it holds relatives, or lets you predict."],
      ["Compare a bacterium with a paramecium: what is the largest difference?", "The nucleus.", "Who are yeast's relatives?", "The moulds. Where would they be in your friend's system?"],
      "One cell is only one feature. The group would mix cells with and without a nucleus and separate yeast from the moulds.")),
    D(2, C(3, "o2", "Archaea look like bacteria under the microscope: tiny, one cell, no nucleus. Why do they have a domain of their own since Woese?", [("They live in hot springs, and bacteria don't", "Many bacteria live there, too, and many archaea live in the soil and the sea."), ("*Their ribosomes and walls are built quite differently", "Yes: the likeness is only on the outside."), ("They have a nucleus that was overlooked before", "They have none."), ("They are much larger than bacteria", "They are about as large.")],
      ["What did Woese compare?", "A part of the ribosomes.", "Does where something lives decide its group?", "No. So look for the answer about how they are built."], "Under the microscope they look alike. In the parts of their cells they differ as much from bacteria as we do."), ch=True),
    # ---- Day 3: the model ----
    MODEL(N(1, "o4", "In the model choose 64 kinds and questions that split the group in half. How many questions do you need to find one kind?", 6, "", "log(64)/log(2)",
      ["Set the kinds to 64.", "Read the green box at the top.", "$64 \\to 32 \\to 16 \\to 8 \\to 4 \\to 2 \\to 1$.", "6 questions."], "Halving 64 six times leaves one: 6 questions.")),
    MODEL(C(2, "o4", "Stay with 64 kinds, and ask one by one: “Is it this one?” How many questions can it take now?", [("12, twice as many as before", "Read the number in the model."), ("32, half of all the kinds", "You may be unlucky up to the end."), ("*63, one for each kind but the last", "Yes: a bad question rules out only one."), ("6, because the number of kinds is the same", "The kind of question makes the difference.")],
      ["Set each question to “asks for one kind”.", "How many does each question rule out?", "Only one.", "63: when one is left, you needn't ask."], "Each question rules out one kind, so it can take 63.")),
    D(3, N(2, "o4", "Choose 40 kinds and halving questions. How many kinds are left after **3** questions?", 5, "", "40/8",
      ["Set the kinds to 40 and the questions to 3.", "Count the bright beetles.", "$40 \\to 20 \\to 10 \\to 5$.", "5."], "$40 \\div 2^3 = 5$."), usesModel=True),
    D(3, C(2, "o4", "The graph shows how many halving questions are needed for a number of kinds. What does it tell you?", [("Each further kind needs one more question", "From 32 to 64 kinds there is only one step."), ("*Twice as many kinds need just one more question", "Yes: 16 need 4, 32 need 5, 64 need 6."), ("More than 64 kinds can't be sorted with a key", "The line goes on, slowly."), ("The number of questions doubles with the kinds", "Compare 16 and 32 kinds.")],
      ["Read the value at 16 kinds.", "4. And at 32?", "5.", "So doubling the kinds adds one question."], "Doubling the number of kinds adds only one question."), figure=PLOT((0, 64, "number of kinds", 8), (0, 7, "questions needed", 1), [dict(line=[[2, 1], [4, 2], [8, 3], [16, 4], [32, 5], [64, 6]], c=3, w=2.6, smooth=True), dict(points=[[2, 1], [4, 2], [8, 3], [16, 4], [32, 5], [64, 6]], c=3)], "Questions needed against the number of kinds. 2 kinds need 1 question, 4 need 2, 8 need 3, 16 need 4, 32 need 5 and 64 need 6. The curve gets flatter and flatter.", w=350, h=220)),
    D(3, K(2, "o4", "You ask one good question after the other. Which graph shows how many **kinds are still possible**?", "kinds still possible (up) against questions asked (across)", ["falling-curve", "falling-line", "flat", "rising-curve-up"], "falling-curve",
      "Yes: the first question throws out most, and each later one fewer.", {"falling-line": "Then each question would throw out equally many. But half of 64 is more than half of 4.", "flat": "Then the questions would be useless.", "rising-curve-up": "With each answer fewer are left."},
      ["How many of 64 go with the first question?", "32.", "And with the fourth?", "4, of 8. So it falls steeply at first and then less and less."], "64, 32, 16, 8, 4, 2, 1: steep at first, then flatter.")),
    ADV(3, N(3, "o4", "Nearly 2 million species have a name. Suppose each yes-or-no question splits the group in half. How many questions are enough to find any one of them?", 21, "", "1+20",
      ["Ten halvings divide by about 1000.", "$2^{10} = 1024$, so $2^{20} \\approx 1$ million.", "One more question doubles it.", "$2^{21} = 2.1$ million: 21 questions."], "$2^{20} \\approx 1.05$ million isn't enough, $2^{21} \\approx 2.1$ million is: 21 questions.", tol=0.001)),
    D(3, X(3, "o4", "Use the model to explain why a good key starts with a question such as “Has it a backbone?” and not with “Is it a tiger?”. Why can even a good key for real animals not always split the group exactly in half?",
      "With the question “Is it a tiger?” I learn a lot only if the answer is yes. Nearly always it is no, and then only one kind is ruled out. In the model I needed up to 63 such questions for 64 kinds. A question that splits the group rules out many kinds with either answer, and after 6 questions one kind is left. So a good key starts with features that many kinds share. Real groups aren't equally large, though. There are more than a million insects but only about 7000 mammals. “Has it a backbone?” leaves 95% of the animals on one side. And the features must be easy to see and always the same, and for such features you can't choose the numbers.",
      ["A question about one kind rules out only one.", "A question that splits rules out many with either answer.", "Reads numbers from the model (63 and 6, or similar).", "Real groups differ in size, or a feature has to be clear and lasting."],
      ["What do you know after a “no” to “Is it a tiger?”", "Only that it is one of all the others.", "What do you know after a “no” to “Has it a backbone?”", "A whole large group is out. Are the two groups equally large in nature?"],
      "Good questions rule out many kinds with either answer. In nature the groups have unequal sizes, so the halves are never exact."), ch=True, usesModel=True),
    # ---- Day 4: the investigation ----
    D(4, DATA(2, "o4", "Use your own table. How many questions did it take on average to name one dal?", "mean", 0, 1, 3.125, "",
      ["Add up the questions for all dals.", "Divide by the number of dals.", "With eight kinds no key can do better than 3 on average.", "The mean is {value}."], "The mean is {value} questions. For eight kinds the best possible mean is 3.", tol=0.03)),
    D(4, C(2, "o4", "Why must the person who tries your key not have watched you while you wrote it?", [("They would be bored by it", "That wouldn't spoil the test."), ("*They would know the answers without the key", "Yes: then you would test their memory and not the key."), ("They would need more time for each dal", "They would need less."), ("The dals would dry out meanwhile", "Dals are dry already.")],
      ["What do you want to test?", "The key, not the person.", "What does a person use who already knows the dals?", "Their memory."], "Only somebody who depends on the key shows whether it works.")),
    TOOL(C(2, "o4", "Which table is best for handling the results of your key?", [("One row: “It worked quite well”", "Nobody can work with that."), ("*One row for each dal: its name, questions needed, right or wrong", "Yes: now you see which question misleads."), ("One row for each person: name, age and favourite dal", "That doesn't tell you anything about the key."), ("Only the dals that were named correctly", "The mistakes are the most useful part.")],
      ["What do you want to find out?", "Where the key misleads.", "So what must each row tell?", "Which dal, how many questions, right or wrong."], "One row for each dal, with the mistakes.")),
    D(4, X(2, "o4", "Ravi's key begins: “Is the dal large?” His sister and his father answer differently for the same dal. What is wrong with the question? Write two better ones.",
      "“Large” is not a clear feature. What is large for one person is small for another, and nobody knows where the border lies. A good question has the same answer for everybody. Better questions are: “Is the dal split, with one flat side?” and “Is it longer than 1 cm?” The first can be seen at once, and the second can be measured with a ruler. Questions about colour work only if the colours are named clearly, such as black or white, because “light brown” again means different things to different people.",
      ["Says that “large” has no clear border, or depends on the person.", "First better question: clear yes or no, can be seen.", "Second better question: clear, can be seen or measured.", "Says that everybody must come to the same answer."],
      ["Where does “large” begin?", "Nobody knows.", "How could you make it clear?", "Give a number: longer than 1 cm. What else can everybody see?"],
      "A question in a key needs the same answer from everyone: split or whole, longer than 1 cm or not.")),
    ADV(4, M("Use this key for the four leaves in the picture. **1** Is it a thin needle? Yes: pine. No: go to 2. **2** Is it made of many leaflets? Yes: neem. No: go to 3. **3** Is it at least three times as long as it is broad? Yes: mango. No: peepal.",
      [C(2, "o4", "What is leaf B?", [("Pine", "It isn't a needle."), ("Neem", "It is one single leaf."), ("Mango", "It is about as broad as it is long."), ("*Peepal", "Yes: no needle, no leaflets, not long and narrow.")],
         ["Start with question 1.", "No needle: go to 2.", "No leaflets: go to 3.", "It is broad: peepal."], "No, no, no: peepal."),
       N(3, "o4", "Somebody brings 20 leaves: 2 of pine, 8 of neem, 5 of mango and 5 of peepal. How many questions are asked altogether?", 48, "", "2*1+8*2+5*3+5*3",
         ["How many questions does each kind need?", "Pine 1, neem 2, mango 3, peepal 3.", "$2 \\times 1 + 8 \\times 2 + 5 \\times 3 + 5 \\times 3$.", "$2 + 16 + 15 + 15 = 48$."], "$2 + 16 + 15 + 15 = 48$ questions, 2.4 for each leaf.")],
      figure=FOUR)),
    D(4, E(1, "o4", "A botanist can name one plant in 5 minutes. Estimate how many working days of 8 hours he needs for a collection of 1000 plants.", 10.4, "", 1.6, ["$1000 \\times 5$ minutes.", "5000 minutes are about 83 hours.", "Divide by 8 hours.", "About 10 days."], "$5000 \\div 60 \\div 8 \\approx 10$ days.")),
    D(4, X(3, "o1", "For 200 years fungi were counted among the plants. Comparing DNA has shown that they are nearer to animals. Which features of fungi could have warned people earlier? Why did they think of plants at all?",
      "People thought of plants because mushrooms grow out of the ground and don't move, and because their cells have walls. But some features don't fit. Fungi have no chlorophyll and no chloroplasts, so they can't make their own food. They take it from other living things, as animals do. Their walls aren't made of cellulose but of chitin, the stuff in the shell of insects and crabs. And they store glycogen, as our liver does, and not starch. So whoever looked at the feeding and at the walls could have guessed it. Staying in one place is only a way of life, and like the shape of a whale it says little about relatives.",
      ["Why plants: they don't move, grow from the soil, have cell walls.", "No chlorophyll: they don't make their food.", "Walls of chitin, not cellulose (or glycogen, not starch).", "A way of life, such as staying in one place, says little about relatives."],
      ["What can every green plant do that a mushroom can't?", "Make its own food.", "What is the wall of a fungus made of, and who else has this?", "Chitin: insects and crabs. So who might be the relatives?"],
      "They stand still and have walls, but they have no green, and their walls are of chitin. Feeding and walls pointed to the animals."), ch=True)],
  exit=[
    C(1, "o1", "Which feature is best for finding an animal's relatives?", [("Its colour", "Many colours are only camouflage."), ("The country it lives in", "Very different animals share a country."), ("*The way its body is built inside", "Yes: together with its DNA."), ("The time of day when it is awake", "Owls and bats are both awake at night.")],
      ["Which of these changes least with the way of life?", "Think of whale and shark.", "Outside they look alike, inside they don't.", "The build inside."], "The build inside, and the DNA, show relatives."),
    C(2, "o2", "Many cells with walls and a nucleus, no chlorophyll, threads that soak up food from a dead log. Which kingdom?", [("Plantae", "Plants make their own food."), ("*Fungi", "Yes."), ("Animalia", "Animals have no cell walls."), ("Monera", "Monera have no nucleus.")],
      ["How does it feed?", "It soaks up food.", "Which kingdom does this?", "Fungi."], "It soaks up its food and has walls: Fungi."),
    C(2, "o3", "*Solanum melongena* is the brinjal and *Solanum tuberosum* the potato. What do you learn from the names?", [("They are the same species", "The second words differ."), ("*They belong to the same genus", "Yes: both begin with *Solanum*."), ("They grow in the same country", "A name doesn't tell you this for certain."), ("They taste alike", "You know better.")],
      ["Which word do they share?", "The first one.", "What does the first word name?", "The genus."], "The first word is the genus: near relatives."),
    N(2, "o4", "A key splits the group in half with every question. How many questions does it need for 128 kinds?", 7, "", "log(128)/log(2)",
      ["Halve 128 again and again.", "64, 32, 16, 8, 4, 2, 1.", "Count the steps.", "7."], "$2^7 = 128$: 7 questions."),
    X(2, "o2", "A sponge sits on a rock all its life and has no legs, no head and no mouth. Why is it an animal all the same?",
      "It is built of many cells, and these cells have a nucleus but no walls. It has no chlorophyll and can't make its food. It lets water stream through its body and takes small bits of food out of it. So it eats other living things. Many cells without walls that eat: this is what makes an animal. Whether it moves about doesn't matter.",
      ["Many cells with a nucleus.", "No cell walls.", "It can't make its food: it eats.", "Staying in one place doesn't decide."],
      ["How does it get its food?", "It filters it out of the water.", "Have its cells walls?", "No. So which kingdom fits?"],
      "Many cells, no walls, and it eats: Animalia.")],
  prediction=PRED("kinds", "A box holds **16 kinds** of beetles. Each question splits the group in half, so you need **4 questions** to find one kind.",
      "You need 5 questions. The first question halves the 32 kinds, and then you have 16 left, for which you already knew the answer: 4. So twice as many kinds cost only one question more. With 64 kinds it is 6, and with a million it is 20. This is why a good key for a whole country can fit into your pocket. Now let each question ask for one kind only, and watch what happens.",
      "Each little beetle is one kind. You are looking for just one of them. With each question those that don't fit turn grey. On the right is the number of questions you need for a number of kinds.",
      frm=16, to=32, set={"way": 0, "asked": 2}, question="Now there are twice as many: **32 kinds**. How many questions do you need?", caption="Twice as many kinds. How many more questions?"),
  inv=INV("Can somebody else name eight dals with my key?",
      "The dal that is tested: eight different kinds", "Number of questions until it is named",
      ["The same key for all", "The same person, who hasn't seen the key before", "Good light, and each dal alone on a plate"],
      ["Take a few seeds each of eight kinds from the kitchen, for instance whole moong, split moong, toor, chana dal, kabuli chana, rajma, whole masoor and urad.", "Look for features that everybody sees at once: split or whole? a dark spot? longer than 1 cm? black, green, white?", "Write a key. Each question is answered with yes or no, and each answer leads to the next question or to a name.", "Try to split the group into two equal parts with the first question.", "Give the key and one dal after the other to somebody in your family. Say nothing.", "Write down how many questions each dal took and whether the name was right.", "Repair the question that led somebody astray, and test it again."],
      "Don't put dry seeds into your ears or nose, and keep them away from small children. Sweep up what has fallen down, so that nobody slips.",
      [("Dal number", ""), ("Questions to its name", "")],
      "How many questions did a dal take on average? At which question did mistakes happen, and why? How would you change the key for a ninth dal?"),
  sample=[[1, 2], [2, 3], [3, 3], [4, 3], [5, 3], [6, 3], [7, 4], [8, 4]],
  vocab=[("Classification", "Sorting living things into groups by what they share."), ("Species", "One kind of living thing; its members can have young together that can have young again."), ("Genus", "A group of closely related species; the first word of the name."), ("Scientific name", "Two words, genus and species, the same in all languages."),
         ("Kingdom", "One of the largest groups: Monera, Protista, Fungi, Plantae, Animalia."), ("Domain", "A group above the kingdoms: Bacteria, Archaea or Eukarya."), ("Key", "A list of questions that leads to the name of a living thing."), ("Biodiversity", "The variety of living things in a place, or on the whole Earth.")],
  judge=J("In the garden a child finds something white and soft with a stalk and a cap. It sits firmly in the ground.",
      "Diya: “It can't walk, and it grows out of the ground. So it is a plant.”",
      "Arjun: “It isn't green, so it can't make its food. It soaks it up from the soil. So it is a fungus.”",
      "b", "Arjun is right. Whether something moves about doesn't decide. Plants make their own food with chlorophyll. A mushroom has none. Its threads take up food from dead leaves and wood, and the walls of its cells are of chitin. And leave it where it is: some mushrooms are poisonous, and only an expert can tell them apart.", mis=STILLP),
  puzzle=("In 1799 a strange skin from Australia arrived in London. It had thick fur like a mole, a beak like a duck, webbed feet and a flat tail. The learned men searched it for stitches, because they believed that somebody had sewn it together. Later it turned out that the animal lays eggs, and that its young drink milk. Mammal, bird or reptile? Where would you put the platypus, and what does it teach us about boxes?",
      "It is a mammal. Hair and milk decide, because all mammals have them and nobody else does. The beak only looks like a duck's: it is soft skin with which the animal feels its food in muddy water, so it belongs to a way of life. And the eggs? The distant ancestors of all mammals laid eggs. Most of their descendants gave it up, and the platypus kept it. Its DNA says the same: its branch left that of the other mammals about 180 million years ago. So the platypus isn't a mistake of nature. Nature makes no boxes at all. It has one large family tree, and the boxes are ours. Where they don't fit, it is always worth looking more closely."),
  additional=[ADD("Keys, and what DNA adds", "IGCSE 1.2",
      "Cambridge expects you to use a key and to make one, with **pairs of statements** or questions. Each step must offer exactly two choices that exclude each other, and each choice leads to a new step or to a name. Use features that stay the same all through life and can be seen at once: number of legs, kind of wings, shape of a leaf. Avoid size, colour and place as far as you can.\n\n**DNA.** Groups are meant to show descent from common ancestors. Each time DNA is copied, a few mistakes slip in, and they are passed on. So the letters of two lines drift apart as time goes by. The **more alike** two stretches of DNA are, the **later** the two kinds had a common ancestor, and the closer they are related. The same is true of the order of the building blocks in a protein. In this way relatives have been found that nobody would have guessed: the nearest living relatives of the whales are the hippos.",
      problems=[
        C(1, "o4", "Which pair of statements belongs in a good key?", [("“Is large” and “is small”", "Where is the border?"), ("*“Has six legs” and “has eight legs”", "Yes: clear, and always the same."), ("“Lives in a garden” and “lives in a house”", "Many animals do both."), ("“Is pretty” and “is ugly”", "That is a matter of taste.")],
          ["Would everybody give the same answer?", "For size and beauty they wouldn't.", "Which feature can be counted?", "Legs."], "Legs can be counted, and their number doesn't change."),
        N(2, "o4", "In a stretch of 900 letters of DNA, hippo and whale differ in 72 places, hippo and pig in 117. By how many percentage points is the hippo closer to the whale than to the pig?", 5, "", "(117-72)/900*100",
          ["Work out both differences in per cent.", "$72 \\div 900 = 8\\%$.", "$117 \\div 900 = 13\\%$.", "$13 - 8 = 5$."], "$13\\% - 8\\% = 5$ percentage points: the whale is the nearer relative.")])],
  toolkit=("Handling information", "A key turns a heap of facts into an **order** in which you can find things. Good questions have the same answer from everybody, so ask for something that can be **seen, counted or measured**. Begin with the question that splits the group most evenly. Then test the key with somebody who doesn't know it, and write down **where they go wrong**. Each mistake shows you a question that isn't clear yet."))

set_topics(C14, {"o1": "bio.classifying", "o2": "bio.naming", "o3": "bio.naming", "o4": "bio.classifying"})
