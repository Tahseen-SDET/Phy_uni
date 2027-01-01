"""Grade 9 Biology, C2 Inside the cell (NCERT Class 9 Ch 2; ICSE 9 Basic Biology; IGCSE 2.1).
Two concepts: the parts of a plant and an animal cell, and how they work together on one protein.
Facts: a human cell about 20 µm, its nucleus 6 µm, a mitochondrion 1 to 2 µm, a ribosome 0.025 µm; 2 m of DNA in a nucleus; a ribosome
joins about 5 amino acids a second; salivary amylase has about 500 of them, the chain that becomes insulin 110; a liver cell has one to
two thousand mitochondria, a heart muscle cell about 5000, a ripe red blood cell none; a leaf cell 30 to 50 chloroplasts, half a million
under each mm² of leaf; a vacuole up to nine tenths of a plant cell. The times follow Castle, Jamieson
and Palade (1972) on a salivary gland: rough ER in the first minutes, Golgi body after 16 to 36, large vesicles after 36 to 56. Leigh syndrome: about one
child in 40,000. Written from CBSE's syllabus for 2026-27, and compared with NCERT's Chapter 2
(Exploration, 2026-27) on 1 January 2027."""
from lib import *
from draw import P, ar, box, circ, dot, gl, ic, ln, set_topics, tx
from bio import *

BRAIN = "Take the nucleus out of a cell and it dies at once."
NOMITO = "Plant cells have chloroplasts, so they don't need mitochondria."
GREEN = "Every plant cell is green."

# ---------- pictures ----------
A_, a_ = animal_cell(78, 16, 216, 176)
ANIMAL = P(210, A_ + name('nucleus', 64, 172, a_['nucleus'], 'end') + name('mitochondrion', 92, 196, a_['mitochondrion'], 'end') + name('smooth ER', 62, 62, a_['ser'], 'end') + name('cell membrane', 306, 98, a_['membrane'], 'start')
           + name('lysosome', 300, 186, a_['lysosome'], 'start') + name('rough ER', 306, 132, a_['er'], 'start') + name('Golgi body', 296, 24, a_['golgi'], 'start') + name('cytoplasm', 306, 160, a_['cytoplasm'], 'start') + name('small vacuole', 62, 108, a_['vacuole'], 'end'),
           "An animal cell with its parts named: the nucleus in the middle, rough and smooth endoplasmic reticulum beside it, the Golgi body, mitochondria, a lysosome, small vacuoles, the cytoplasm, and the cell membrane round it all.", W=400)
B_, b_ = plant_cell(84, 14, 240, 178)
PLANT = P(206, B_ + name('cell wall', 72, 96, b_['wall'], 'end') + name('nucleus', 72, 150, b_['nucleus'], 'end') + name('rough ER', 72, 62, b_['er'], 'end') + name('Golgi body', 72, 26, b_['golgi'], 'end') + name('cell membrane', 334, 104, b_['membrane'], 'start')
          + name('chloroplast', 334, 176, b_['chloroplast'], 'start') + name('mitochondrion', 334, 30, b_['mitochondrion'], 'start') + name('large vacuole', 334, 66, b_['vacuole'], 'start'),
          "A plant cell with its parts named. A thick cell wall lies outside the cell membrane. A large vacuole fills the middle and pushes the nucleus, the chloroplasts and the mitochondria to the edge.", W=420)
M_, m_ = mito_cut(76, 96); H_, h_ = chloro_cut(344, 96)
TWO = P(176, M_ + H_ + [z for t, y, k in (('outer membrane', 132, 'outer'), ('inner membrane', 108, 'inner'), ('DNA', 84, 'dna'), ('ribosomes', 60, 'ribo')) for z in (dict(lead=[[210 - 3.6 * len(t) - 2, y + 4], list(m_[k])]), dict(lead=[[210 + 3.6 * len(t) + 2, y + 4], list(h_[k])]), tx(t, 210, y))]
        + [dict(lead=[[62, 30], list(m_['fold'])]), tx('a fold (crista)', 62, 16), dict(lead=[[382, 30], list(h_['disc'])]), tx('discs with chlorophyll', 340, 16), dict(lead=[[398, 154], list(h_['stroma'])]), tx('stroma', 398, 160), tx('mitochondrion', 62, 152, 2), tx('chloroplast', 322, 152, 3)],
        "A mitochondrion and a chloroplast, both cut open. Each has an outer and an inner membrane, a ring of DNA and ribosomes. In the mitochondrion the inner membrane lies in folds, the cristae. In the chloroplast piles of green discs lie in a clear liquid, the stroma.", W=420)
def path():
    """The way of a protein: nucleus, ribosome on the ER, Golgi body, vesicle, out through the membrane."""
    it = [blob([(40, 24), (30, 70), (40, 122), (110, 138), (220, 140), (330, 132), (348, 78), (334, 26), (220, 14), (110, 14)], ACYT, ACYTE, 3)]
    it += nucleus(78, 78, 27) + er(162, 78, 90, 1.3, n=4) + golgi(224, 78, 90, 1.25, ves=False) + [sac(282, 92, 11), sac(312, 62, 11)]
    it += [dot(282 + d, 92 + e, 2, 2.6) for d, e in ((-3, 2), (4, -2))] + [dot(312 + d, 62 + e, 2, 2.6) for d, e in ((-3, 2), (4, -2))] + [dot(376 + d, 78 + e, 2, 2.6) for d, e in ((0, 0), (10, 9), (8, -9), (20, 2))]
    it += [ar(109, 78, 130, 78, 1, 2.5), ar(178, 78, 204, 78, 1, 2.5), ar(242, 84, 266, 90, 1, 2.5), ar(326, 66, 364, 76, 1, 2.5)]
    return P(168, it + [tx('1 the plan', 78, 150), tx('2 built', 148, 150), tx('3 finished', 222, 150), tx('4 packed', 292, 150), tx('5 out', 384, 110)],
             "The way of a protein through a cell. The plan comes from the nucleus. Ribosomes on the rough ER build the protein. The Golgi body finishes it. Vesicles carry it to the membrane, and it leaves the cell.", W=410)
def onion(x, y, w, h):
    vx = x + w / 2
    return [blob(roundbox(x, y, w, h, 7), WALLF, WALL, 2.6), blob(roundbox(x + 5, y + 5, w - 10, h - 10, 6), CYT, CYTE, 1.8), blob(oval(x + (w - 26) / 2, y + h / 2, w / 2 - 20, h / 2 - 10, 0, 12), VAC, VACE, 1.6)] + nucleus(x + w - 17, y + h * .5, 8.5)
ONION = P(128, [z for r in range(3) for c in range(3) for z in onion(14 + c * 108 + (r % 2) * 8 - 4, 10 + r * 37, 104, 34)], "Nine cells from the skin of an onion, packed like bricks. Each has a thick wall, a large pale space in the middle and a nucleus pushed to one end. Nothing in them is green.", W=340)

big_bars = DIAG([-1, -1, 44, 9.4], [dict(box=[0, 7.4, "=0.002*m", 1], c=1, fill=True), dict(text="the cell, 20 µm: {0.002*m} cm", at=[0, 8.9], anchor="start"), dict(box=[0, 4.6, "=0.0006*m", 1], c=3, fill=True), dict(text="its nucleus, 6 µm: {0.0006*m} cm", at=[0, 6.1], anchor="start"),
    dict(box=[0, 1.8, "=0.0002*m", 1], c=2, fill=True), dict(text="a mitochondrion, 2 µm: {0.0002*m} cm", at=[0, 3.3], anchor="start"), dict(box=[0, -0.8, "=0.0000025*m", 1], c=4, fill=True), dict(text="a ribosome, 0.025 µm: {0.000025*m} mm", at=[0, 0.5], anchor="start")],
    "Four bars for the width of a cell, its nucleus, a mitochondrion and a ribosome, all enlarged by the same number.", w=360, h=210, stretch=True)

# ---------- labelled pictures ----------
def pins(parts, spots, at, text): return [(text[k][0], at[i], spots[k], text[k][1], text[k][2], *text[k][3:]) for i, k in enumerate(parts)]
TEXT = {
 'nucleus': ('nucleus', 'the large round body', 'It holds the cell’s plans, its DNA.'),
 'mitochondrion': ('mitochondrion', 'a small oval body with a folded line inside', 'Here food is broken down and its energy set free.', ['mitochondria']),
 'er': ('rough ER', 'folded lines with dots on them, near the large round body', 'The dots are ribosomes. Proteins are built here.', ['rough endoplasmic reticulum', 'endoplasmic reticulum', 'ER', 'RER']),
 'golgi': ('Golgi body', 'a stack of flat, bent sacs', 'It finishes proteins and packs them.', ['Golgi apparatus', 'Golgi', 'Golgi complex', 'Golgi bodies']),
 'membrane': ('cell membrane', 'the thin skin round the living part of the cell', 'It decides what goes in and what comes out.', ['plasma membrane', 'membrane']),
 'wall': ('cell wall', 'the thick layer right on the outside', 'It is made of cellulose, and it is stiff.', ['wall']),
 'vacuole': ('vacuole', 'the large pale space in the middle', 'It is full of sap, and keeps the cell firm.', ['large vacuole', 'central vacuole']),
 'chloroplast': ('chloroplast', 'a green oval body with small stacks inside', 'It makes sugar with light.', ['chloroplasts']),
 'lysosome': ('lysosome', 'a small round bag near the top', 'It is full of juices that break down worn-out parts.')}
A2, a2 = animal_cell(50, 14, 216, 176)
L_ANIMAL = P(204, A2, "An animal cell with five numbered parts.", W=330)
AT_A = [(20, 150), (20, 36), (308, 130), (308, 28), (308, 84)]
B2, b2 = plant_cell(46, 14, 240, 178)
L_PLANT = P(206, B2, "A plant cell with six numbered parts.", W=332)
AT_P = [(20, 100), (20, 158), (312, 176), (312, 106), (312, 62), (312, 20)]

C2 = pack2("C2", year="bio-g9", sim="cell", covers=["bio.organelles", "bio.cell-work"], prereq=["bio.cell-types"], focus="naming the parts of a cell and explaining what they do",
  outcomes=["I can name the parts of a plant cell and of an animal cell in a picture.",
            "I can say what each part does, and what would go wrong without it.",
            "I can follow a protein from its plan in the nucleus until it has left the cell.",
            "I can tell a plant cell from an animal cell, and say why they differ."],
  hook="You smell lemon pickle, and your mouth waters. The saliva has a protein in it, amylase, which begins to digest starch. Cells in your salivary glands have just sent it out. Now, a cell has a skin all round it, and a protein is far too large to slip through. The cell doesn't burst, and no hole stays behind. So how does the protein get out?",
  reveal="It never goes through the skin at all. Inside the cell the protein is packed into a tiny bag, a vesicle, whose wall is made of the same stuff as the cell's own skin. The bag moves to the edge and touches it, and the two join, as two soap bubbles do. Where they have joined the bag opens to the outside, and the protein is out. Before that it has passed through three other parts of the cell. This week you follow it all the way.",
  core="A cell is full of small parts with different jobs, its **organelles**. The **nucleus** keeps the plans. **Ribosomes** build proteins, many of them on the **rough ER**. The **Golgi body** finishes and packs them. **Mitochondria** set energy free from food. Plant cells have three things more: a stiff **cell wall**, a large **vacuole**, and **plastids** such as the green chloroplasts. No part can do its job for long without the others.",
  chapter=[
    SEC("A room for every job",
        "Every cell has a thin skin, the **cell membrane**. Inside it is a clear jelly, the **cytoplasm**, and in the jelly lie the **organelles**. Most of them have a membrane of their own. So one thing can be built in one place while another is taken apart next door, and nothing gets mixed up.",
        figure=ANIMAL, after="A cell in your cheek is flat and one in a nerve is a metre long, but nearly all of them have these parts."),
    SEC("From the plan to the finished protein",
        "The **nucleus** holds the plans for every protein, written in **DNA**. Two membranes with pores in them wrap it up. The DNA never leaves. A copy of one plan goes out through a pore instead, to the **ribosomes**. They read it and join amino acids into a protein. Many ribosomes float in the cytoplasm. Those that build for export sit on folded sheets of membrane, the **rough endoplasmic reticulum** (ER). The **smooth ER** has no ribosomes. It makes fats, for membranes too, and some hormones.\n\nFrom the ER the protein goes to the **Golgi body** (or Golgi apparatus), a stack of flat sacs. There it is finished, sorted and packed into **vesicles**. Some of these bags go to the membrane and empty outside. Others stay in the cell. **Lysosomes** are such bags, full of **enzymes**, and they break down what is worn out.",
        figure=path()),
    SEC("Where the energy comes from",
        "Building and carrying need energy. **Mitochondria** set it free: they break down sugar with oxygen, and store the energy in a small molecule called **ATP**, which every part of the cell can use. This is cellular respiration. Their inner membrane is deeply folded, because the work is done on it, and folds make room for more. The folds are called **cristae**. A cell that works hard has many: a heart muscle cell about 5000, a skin cell a few hundred.",
        explore=EXPLORE([("m", "Enlarged", 1000, 20000, 1000, 5000, "times")], big_bars, title="Blow up the cell", text="How many times must a cell be enlarged for its nucleus to be as wide as a cricket ball, about 7 cm?"),
        after="When mitochondria fail, the brain and the muscles suffer first. Children with **Leigh syndrome**, a rare inherited illness, lose skills they had already learned."),
    SEC("What only plant cells have",
        "Outside its membrane a plant cell has a **cell wall** of cellulose. It is stiff, and everything dissolved in water can pass it. In the middle is a large **vacuole**, full of sap, which can fill nine tenths of the cell and keeps it firm.\n\nPlant cells also have **plastids**. Green ones, the **chloroplasts**, catch light with **chlorophyll** and make sugar. **Chromoplasts** colour tomatoes, carrots and petals. **Leucoplasts** are colourless and store starch, in a potato for example. A cell deep in a root has no chloroplasts, because there is no light. Every living plant cell has mitochondria as well.",
        figure=PLANT),
    SEC("Two of a kind",
        "Mitochondria and chloroplasts do opposite jobs. A chloroplast stores the energy of light in sugar, and a mitochondrion sets it free again. Yet they are built alike. Both have two membranes. Both have some DNA and ribosomes of their own, and make a few of their own proteins. No other part of the cell can do that.",
        figure=TWO),
    SEC("What the parts are made of",
        "All these parts are built from four kinds of large molecules. **Proteins** do most of the work. **Fats** (lipids) make the membranes. **Carbohydrates** give energy, and cellulose makes the wall. **Nucleic acids**, DNA and RNA, carry the plans and their copies.")],
  points=["Organelles are the working parts of a cell. Most of them have their own membrane.",
          "The way of a protein: plan in the nucleus, ribosomes on the rough ER, Golgi body, vesicle, out.",
          "Mitochondria set energy free from food. Plant cells have them too.",
          "Only plant cells have a cellulose wall, a large vacuole and plastids.",
          "Chloroplasts are green and make sugar with light. Plant cells in the dark don't have them."],
  mis=[(BRAIN, "The nucleus keeps the plans, and copies of them are already out in the cell. They last for hours, some for days. Your red blood cells throw their nucleus away when they ripen, and then work for about 120 days. But a cell without a nucleus can't replace worn-out parts for ever, and it can't divide."),
       (NOMITO, "Chloroplasts make sugar. To use the energy in it, a plant cell has to break the sugar down again, and that happens in mitochondria. At night, and in roots, they are all it has."),
       (GREEN, "Only cells with chloroplasts are green, and those are the ones that get light. Onion skin is colourless, a carrot is orange and a potato is pale. Yet all of their cells have a wall and a vacuole.")],
  worked=[
    WX("Plant or animal?", "You see these cells under a microscope. Are they from a plant or from an animal? From which part could they come?",
       [STEP("plan", "Go through the three things that only plant cells have: a wall, a large vacuole, plastids."),
        STEP("solve", "The wall: yes. The edges are thick, and the cells fit together like bricks."),
        STEP("solve", "The vacuole: yes. A large pale space pushes the nucleus to one end."),
        STEP("solve", "Plastids: nothing green can be seen. So these cells don't make sugar, and probably get no light."),
        STEP("check", "Two of the three are enough: an animal cell never has a wall. No chloroplasts means no light, and that fits something that grows underground.")],
       "From a plant, a part without light: this is onion skin", slip="Saying “animal” because nothing is green. Most plant cells in roots, bulbs and wood have no chloroplasts.", figure=ONION),
    WX("How fast is a ribosome?", "The chain from which insulin is made has 110 amino acids. A ribosome joins about 5 amino acids a second. How long does one chain take, and how many can one ribosome make in an hour?",
       [STEP("plan", "Time for one chain first. Then see how often that time fits into an hour."),
        STEP("solve", "One chain: $110 \\div 5 = 22$ s."),
        STEP("solve", "One hour is 3600 s, and $3600 \\div 22 = 164$ chains."),
        STEP("check", "Three chains a minute, 60 minutes: about 180. The answer is close to that. A cell has millions of ribosomes, so it can be quick.")],
       "22 s for one chain, about 160 in an hour"),
    WX("Which part has failed?", "In one kind of cell the scientists find a lot of finished chains in the rough ER. There is almost nothing in the Golgi body, and nothing leaves the cell. The mitochondria are healthy. Where is the fault?",
       [STEP("plan", "Follow the way of the protein, step by step, and find the last place where all is well."),
        STEP("solve", "Plan and ribosomes: they work, because chains are made."),
        STEP("solve", "Energy: there is enough, the mitochondria are healthy."),
        STEP("solve", "From the ER to the Golgi body: this step fails. Everything after it is empty."),
        STEP("check", "If the vesicles had failed instead, the protein would pile up in the Golgi body, and not in the ER.")],
       "The step from the rough ER to the Golgi body", slip="Blaming the cell membrane, because nothing comes out. A jam starts at the fault, and everything behind it is full."),
    WX("How full of mitochondria?", "A heart muscle cell has a volume of about 15,000 µm³. It has 5000 mitochondria of 1 µm³ each. A liver cell has a volume of 5000 µm³ and 1000 mitochondria of the same size. Compare the share that they fill.",
       [STEP("plan", "For each cell: volume of all its mitochondria ÷ volume of the cell, as a percentage."),
        STEP("solve", "Heart: $5000 \\times 1 = 5000$ µm³ out of 15,000 µm³, which is $5000/15\\,000 \\times 100 = 33\\%$."),
        STEP("solve", "Liver: 1000 µm³ out of 5000 µm³, which is 20%."),
        STEP("check", "Both are far more than most people think. The heart never rests, so it makes sense that it has the larger share.")],
       "33% in the heart, 20% in the liver",
       your_turn=(2, N(1, "o2", "Work out the liver cell: 1000 mitochondria of 1 µm³ in a cell of 5000 µm³. What percentage of it do they fill?", 20, "%", "1000/5000*100",
           ["How large are all of them together?", "1000 µm³.", "Divide by the volume of the cell.", "$1000/5000 \\times 100 = 20\\%$."], "$1000/5000 \\times 100 = 20\\%$.")))],
  problems=[
    # ---- Day 1: the parts and their jobs ----
    D(1, LABEL(1, "o1", "Give each numbered part of this animal cell its name.", L_ANIMAL, pins(['mitochondrion', 'golgi', 'er', 'membrane', 'nucleus'], a2 | {'golgi': a2['golgi']}, [(20, 150), (308, 24), (308, 130), (308, 84), (20, 84)], TEXT),
      ["Start with the one you are sure of: the largest round body.", "Dots on folded lines are ribosomes. A stack of bent sacs packs things.", "The oval body with a folded line inside sets energy free.", "1 mitochondrion, 2 Golgi body, 3 rough ER, 4 cell membrane, 5 nucleus. The two names that are left over belong to plants."],
      "The nucleus is the largest body. The rough ER has dots on it, the Golgi body is a stack of sacs, and the mitochondrion has a folded line inside.", extra=["chloroplast", "cell wall"])),
    D(1, C(1, "o2", "A muscle cell in your leg needs a great deal of energy. Of which part does it have many?",
      [("Chloroplasts", "They make sugar with light, and only plants have them."), ("*Mitochondria", "Yes: they set the energy in food free."), ("Nuclei with extra plans", "Plans don't give energy. (Long muscle cells do have several nuclei, for another reason.)"), ("Vacuoles full of sap", "Sap keeps a plant cell firm. It gives no energy.")],
      ["Which part sets energy free?", "It breaks down sugar with the help of oxygen.", "It is oval and has a folded membrane inside.", "The mitochondria."], "Mitochondria break down food and set its energy free.")),
    D(1, LABEL(2, "o1", "Now a plant cell. Give each numbered part its name.", L_PLANT, pins(['wall', 'nucleus', 'chloroplast', 'membrane', 'vacuole', 'mitochondrion'], b2, AT_P, TEXT),
      ["Numbers 1 and 4 both point to an edge. One is thick and outside, the other thin and inside.", "The green bodies have stacks inside. The orange one has a folded line.", "The large pale space holds sap.", "1 cell wall, 2 nucleus, 3 chloroplast, 4 cell membrane, 5 vacuole, 6 mitochondrion."],
      "Outside is the thick wall, and inside it the thin membrane. The vacuole fills the middle.", extra=["lysosome", "Golgi body"])),
    D(1, N(1, "o1", "In a drawing everything is 5000 times as large as it is. A nucleus is 0.0006 cm wide. How many centimetres wide must you draw it?", 3, "cm", "0.0006*5000",
      ["Larger by 5000 times means: multiply.", "$0.0006 \\times 5000$.", "$0.0006 \\times 1000 = 0.6$, and five times that is…", "3 cm."], "$0.0006 \\times 5000 = 3$ cm.")),
    D(1, S(1, "o2", "Kabir made a list for his test. Which line is wrong?",
      ["The nucleus keeps the plans of the cell.", "The ribosomes store food for the cell.", "The mitochondria set energy free.", "The Golgi body packs what leaves the cell."], 1,
      "Ribosomes build proteins. They store nothing.", ["Say the job of each part in your own words first.", "Which of the four is a builder and not a store?", "It is tiny, and it joins amino acids.", "Line 2: ribosomes build proteins."], "Line 2. Ribosomes join amino acids into proteins.")),
    D(1, X(2, "o4", "Rohan says: “A plant makes its own food in chloroplasts. So its cells don't need mitochondria.” Explain to him why they do.",
      "Chloroplasts only make the sugar. The energy is locked up in it until the sugar is broken down, and that happens in the mitochondria. A plant cell needs that energy all the time, to build, to grow and to carry things. At night there is no light, so the chloroplasts stand still. Root cells have no chloroplasts at all. All of them live on energy from their mitochondria.",
      ["Says that chloroplasts make sugar and don't set energy free for the cell's work.", "Says that mitochondria break down the sugar and set its energy free.", "Says that the cell needs energy at night too, when there is no light.", "Says that some plant cells, such as those of roots, have no chloroplasts at all."],
      ["What exactly do chloroplasts make?", "Sugar. What has to happen before its energy can be used?", "It is broken down in the mitochondria. And what about the night, and the roots?", "No light, no chloroplasts at work: then mitochondria are the only source of energy."],
      "Chloroplasts make sugar; mitochondria set its energy free, day and night, in every living plant cell.")),
    D(1, LABEL(3, "o1", "No list this time. Write the names from memory.", P(206, B2, "A plant cell with five numbered parts.", W=332), pins(['golgi', 'er', 'wall', 'mitochondrion', 'chloroplast'], b2, [(20, 30), (20, 76), (20, 122), (312, 20), (312, 176)], TEXT),
      ["One is a stack of sacs, one is a pile of folded lines with dots.", "The thick outer layer is made of cellulose.", "One of the two oval bodies makes sugar, the other breaks it down.", "1 Golgi body, 2 rough ER, 3 cell wall, 4 mitochondrion, 5 chloroplast."],
      "1 Golgi body, 2 rough ER, 3 cell wall, 4 mitochondrion, 5 chloroplast.", ask="write"), ch=True),
    # ---- Day 2: working together ----
    D(2, O(1, "o3", "Put the way of an enzyme in order, from its plan until it has left the cell.",
      ["A copy of the plan leaves the nucleus", "Ribosomes on the rough ER join amino acids", "The Golgi body finishes the protein and packs it", "A vesicle carries it to the edge of the cell", "The vesicle joins the cell membrane and opens"],
      ["Nothing can be built before there is a plan.", "Ribosomes come before packing.", "Something has to be packed before it can be carried.", "Nucleus, rough ER, Golgi body, vesicle, membrane."], "Plan, ribosomes on the rough ER, Golgi body, vesicle, membrane.")),
    D(2, N(1, "o3", "The amylase in your saliva is a chain of 500 amino acids. A ribosome joins 5 of them a second. How many seconds does it take for one molecule?", 100, "s", "500/5",
      ["How many seconds does it take for 5?", "One second.", "How often does 5 go into 500?", "$500 \\div 5 = 100$ s."], "$500 \\div 5 = 100$ s, a bit less than two minutes.")),
    D(2, C(2, "o2", "A cell in the stomach makes digestive enzymes all day and sends them out. What do you expect to see a lot of in it?",
      [("*Rough ER and Golgi bodies", "Yes: one builds proteins for export, the other packs them."), ("Smooth ER and lysosomes", "Smooth ER makes fats. Lysosomes work inside the cell."), ("Chloroplasts and a wall", "It is an animal cell."), ("Large vacuoles full of sap", "Those keep plant cells firm.")],
      ["Enzymes are proteins. Where are proteins for export built?", "On the rough ER.", "And where are they packed?", "In the Golgi body. So it has a lot of both."], "Enzymes are proteins: built on the rough ER, packed in the Golgi body.")),
    D(2, LABEL(3, "o4", "Somebody has labelled this animal cell. Two of the names can't be right. Which two?", P(204, A2, "An animal cell with five numbered parts, which already have names.", W=330), pins(['nucleus', 'mitochondrion', 'golgi', 'membrane', 'er'], a2, [(20, 84), (20, 150), (308, 24), (308, 84), (308, 130)], TEXT),
      ["Read the heading again: what kind of cell is it?", "Which parts does an animal cell never have?", "No chloroplasts, no cellulose wall, no large vacuole.", "2 is a mitochondrion, and 4 is the cell membrane."],
      "An animal cell has neither chloroplasts nor a wall. 2 is a mitochondrion and 4 is the cell membrane.", ask="wrong", given=["nucleus", "chloroplast", "Golgi body", "cell wall", "rough ER"])),
    ADV(2, N(2, "o2", "The DNA in the nucleus of one human cell is about 2 m long in all. The nucleus is 0.000006 m wide. How many times longer is the DNA than its nucleus is wide?", 333333, "", "2/0.000006",
      ["You want to know how often the width fits into the length.", "So divide 2 m by 0.000006 m.", "$2 \\div 6 = 0.333$, and then move the point six places.", "About 333,000 times. It is wound up very tightly."], "$2 \\div 0.000006 = 333\\,000$.")),
    ADV(2, X(3, "o4", "A cell wall protects a cell and keeps it in shape. Why would walls be a disaster for your muscles?",
      "A muscle moves because its cells become shorter and thicker. A stiff wall can't do that, so a cell with a wall couldn't shorten. The cells of an animal also have to bend, slide and change shape when it moves. Plants stay in one place. For them it is useful to be stiff, because their cells together have to hold up a stem or a leaf.",
      ["Says that muscle cells have to change their shape (become shorter).", "Says that a cell wall is stiff and would prevent it.", "Says that plants stay in one place.", "Says that a plant needs stiff cells to hold itself up."],
      ["What does a muscle cell do when you bend your arm?", "It becomes shorter and thicker.", "Could it do that inside a stiff box?", "No. Plants don't move about, and their stiff cells hold them up."],
      "Muscle cells have to change shape, and a stiff wall would stop them.")),
    D(2, X(3, "o4", "Compare a mitochondrion with a chloroplast. Name two things in which they are alike and two in which they differ.",
      "Both are wrapped in two membranes. Both have DNA and ribosomes of their own, and with them each builds a few of its proteins. But they do opposite jobs. A chloroplast takes in light and builds sugar, and a mitochondrion breaks sugar down and sets its energy free. They are built differently inside, too: in a mitochondrion the inner membrane lies in folds, and in a chloroplast piles of green discs lie in the stroma. And chloroplasts are found in plants and algae only, while animal cells have mitochondria as well.",
      ["Says that both have two membranes.", "Says that both have their own DNA or ribosomes.", "Says that a chloroplast builds sugar with light, and a mitochondrion breaks it down for energy.", "Names one more difference: folds and discs, the green colour, or that animal cells have no chloroplasts."],
      ["Look at the picture of the two, cut open. Which names have a line to both?", "Two membranes, DNA and ribosomes.", "Now their jobs: which one builds sugar, and which one uses it up?", "The chloroplast builds it with light. The mitochondrion breaks it down and sets the energy free."],
      "Alike: two membranes, and DNA and ribosomes of their own. Different: a chloroplast builds sugar with light and is green; a mitochondrion breaks sugar down, and has folds."), ch=True),
    # ---- Day 3: the model and the graph ----
    MODEL(N(1, "o3", "In the model set the time to 20 minutes, with all mitochondria at work and nothing switched off. What percentage of the protein is in the Golgi body?", 40, "%", "40",
      ["Set the three sliders first.", "Look below the graph for the orange dot.", "It is the largest of the four numbers.", "40%."], "After 20 minutes the Golgi body holds the most: 40%.", tol=0.04)),
    MODEL(C(2, "o3", "Switch off the Golgi body and move the time to 120 minutes. Where is the protein now?",
      [("In the vesicles, waiting to go out", "Nothing has been packed: packing is the job of the part you switched off."), ("Outside: it takes another way", "There is no other way for it."), ("*All of it is still in the rough ER", "Yes: a jam builds up before the part that has failed."), ("Nowhere: none was made", "The ribosomes work. You can see the red dots.")],
      ["Where are the red dots?", "They don't get beyond the left half of the cell.", "Which part comes just before the Golgi body?", "The rough ER: all of it stays there."], "The protein is made but can't be passed on, so it stays in the rough ER.")),
    ADV(3, N(3, "o3", "With everything at work, after about how many minutes has half of the protein left the cell? Move the time in steps and watch the green number.", 70, "min", "70",
      ["Set 100% and nothing switched off.", "Look for 50% outside.", "At 60 minutes it is 40%, and at 90 minutes 65%.", "Half is out after about 70 minutes."], "The green curve passes 50% at about 70 minutes.", tol=0.08), usesModel=True),
    D(3, C(2, "o3", "The graph shows how much of the protein is in the Golgi body. Why does the curve go up first and then down?",
      [("First it builds the protein, and then it breaks it down", "The Golgi body does neither. Ribosomes build."), ("*At first more arrives than leaves, and later more leaves than arrives", "Yes: and at the top of the curve as much arrives as leaves."), ("It grows while it works, and then it shrinks again", "The curve counts protein, and not the size of the part."), ("The cell runs out of energy after 20 minutes", "Then the curve would stay level. It falls because the work goes on.")],
      ["What comes in from the ER, and what goes out in vesicles?", "At the start the ER is full and passes a lot on.", "Later the ER is nearly empty.", "So first more comes in than goes out, and later it is the other way round."], "It fills while the ER passes a lot on, and empties when little comes after."),
      figure=PLOT((0, 120, "minutes since it was made", 20), (0, 50, "% in the Golgi body", 10), [dict(line=[[0, 0], [3, 15], [6, 25.9], [10, 34.6], [15, 39.5], [20, 40], [25, 38], [30, 34.7], [40, 26.8], [50, 19.4], [60, 13.5], [75, 7.4], [90, 4], [105, 2], [120, 1]], c=2, w=3, smooth=True)],
          "The percentage of a protein that is in the Golgi body, over two hours. It rises to 40 per cent after about 20 minutes and then falls to nearly nothing.", w=350, h=220)),
    D(3, K(2, "o3", "Which graph shows the protein that has **left the cell**, over many hours?", "protein outside (up) against time (across)",
      ["rising-line", "rising-curve-down", "hump", "falling-curve"], "rising-curve-down", "Yes. What is out stays out, and in the end nothing more can come.",
      {"rising-line": "That would go on for ever. But only a fixed amount was made.", "hump": "What has left the cell doesn't come back into it.", "falling-curve": "That is the ER: it starts full and empties."},
      ["Can the amount outside ever get smaller?", "No. So the curve never falls.", "Can it grow without an end?", "No: when everything is out, it levels off."], "It rises and then levels off when everything is out.")),
    D(3, E(2, "o1", "A cell is 20 µm wide, and a mitochondrion is 1 to 2 µm long. Estimate how many mitochondria, laid end to end, would reach across the cell.", 13, "", 1.8,
      ["Take a length in the middle: 1.5 µm.", "How often does it go into 20 µm?", "$20 \\div 1.5$.", "About 13. Anything from 10 to 20 is sensible."], "$20 \\div 1.5 \\approx 13$.")),
    D(3, N(3, "o3", "At full energy 44% of the protein is in vesicles after 40 minutes. With only half of the mitochondria at work every step takes twice as long. After how many minutes are 44% in vesicles now? Think first, then try it in the model.", 80, "min", "40*2",
      ["Nothing else has changed, only the speed.", "Half as fast means twice the time for every step.", "So the whole story is stretched to twice its length.", "$2 \\times 40 = 80$ minutes."], "Every step takes twice as long, so $2 \\times 40 = 80$ minutes."), ch=True),
    # ---- Day 4: the investigation ----
    D(4, DATA(2, "o2", "Use your own table. Plot the length of the strip against the number of folds. By how many centimetres does each fold lengthen the strip?", "slope", 0, 1, 6.05, "cm",
      ["Each fold goes up and comes down again.", "Look at how much the length grows from one row to the next, and divide by the folds you added.", "The gradient of the line says it best.", "About {value} cm for each fold."], "The gradient is {value} cm for each fold: about twice the height of the box.", tol=0.08)),
    TOOL(N(2, "o2", "Another group used a smaller box, and this is its graph. What is the gradient of the line, in centimetres for each fold?", 4, "cm", "(38-6)/8",
      ["Use a large triangle, from one end of the line to the other.", "It goes from 6 cm with no folds to 38 cm with 8 folds.", "Gradient = rise ÷ run = $(38 - 6) \\div 8$.", "$32 \\div 8 = 4$ cm for each fold. So its box was about 2 cm high."], "$(38 - 6)/8 = 4$ cm for each fold."),
      figure=PLOT((0, 10, "number of folds", 2), (0, 50, "length of the strip (cm)", 10), [dict(line=[[0, 6], [8, 38]], c=1, w=2.5), dict(points=[[0, 6], [2, 14.2], [4, 21.7], [6, 30.3], [8, 37.9]], c=2)], "The length of a paper strip against the number of folds. Five points lie on a straight line from 6 centimetres with no folds to 38 centimetres with 8 folds.", w=350, h=220)),
    D(4, C(2, "o2", "Your paper strip stands for the inner membrane of a mitochondrion. What does the model show?",
      [("That a mitochondrion is a box with straight walls", "That is where the model is wrong, and not what it shows."), ("*That folds give a small space a much longer wall", "Yes: and the work of respiration is done on that wall."), ("That a longer membrane needs a larger mitochondrion", "The box stayed the same size all the time."), ("That folding makes a membrane thinner", "The paper didn't change, only its length in the box.")],
      ["What stayed the same in all your trials?", "The box.", "And what grew?", "The length of the wall that fits into it. Longer wall, more room for the work."], "Folding fits a much longer membrane into the same space.")),
    D(4, X(3, "o2", "Mitochondria in the heart have far more folds than those in the skin. Explain why that is useful.",
      "The inner membrane is the place where the energy from food is set free. The more of it there is, the more energy a mitochondrion can set free each second. Folds fit more membrane into the same small space. The heart beats day and night and never rests, so its cells need a lot of energy all the time. Skin cells do much less work, and fewer folds are enough for them.",
      ["Says that energy is set free on the inner membrane.", "Says that folds fit more membrane into the same space.", "Says that the heart works all the time and needs much energy.", "Says that skin cells need less."],
      ["Where in a mitochondrion is the energy set free?", "On the inner membrane.", "What do folds change?", "They fit more membrane into it. And the heart can never take a break."],
      "More folds, more inner membrane, more energy each second: just what a heart that never rests needs.")),
    ADV(4, M("Photographs from an electron microscope give these numbers for three kinds of cells.",
      [C(2, "o2", "Which of the three is a ripe red blood cell?", [("Cell P", "A red blood cell only carries oxygen. It has no need for 5000 mitochondria."), ("Cell Q", "It has a nucleus and much rough ER. What does it make?"), ("*Cell R", "Yes: it has thrown out its nucleus and its mitochondria, and makes room for oxygen.")],
         ["Red blood cells lose a part when they ripen.", "Which one is it?", "The nucleus.", "Only cell R has none."], "Cell R has no nucleus and no mitochondria."),
       N(3, "o2", "Mitochondria are about 1 µm³ each. Cell P has a volume of 15,000 µm³. What percentage of it is **not** filled by mitochondria?", 66.7, "%", "(15000-5000)/15000*100",
         ["How much do they fill together?", "5000 µm³.", "So 10,000 µm³ is left.", "$10\\,000/15\\,000 \\times 100 = 67\\%$."], "$(15\\,000 - 5000)/15\\,000 \\times 100 = 67\\%$.")],
      table=TABLE(["Cell", "Nucleus", "Mitochondria", "Rough ER"], [["P", "yes", "5000", "little"], ["Q", "yes", "800", "very much"], ["R", "no", "0", "none"]]))),
    D(4, C(1, "o3", "A scientist feeds cells a poison that stops all mitochondria. What does she see first?",
      [("*Everything that needs energy comes to a stop", "Yes: building, packing and carrying all stop."), ("The nucleus moves to the edge of the cell", "Nothing would push it there."), ("The cell begins to make sugar with light", "An animal cell never can."), ("Only the mitochondria stop; the rest goes on for days", "The rest lives on the energy they set free.")],
      ["What do mitochondria give to all the other parts?", "Energy, as ATP.", "For how long does a cell's ATP last?", "Only for seconds to minutes. Then everything stops."], "Without new ATP all work in the cell soon stops.")),
    D(4, N(3, "o4", "Half a million chloroplasts lie under each square millimetre of a leaf. A leaf cell has 40 of them. How many leaf cells lie under 1 cm² of the leaf?", 1250000, "", "500000/40*100",
      ["How many cells are there under 1 mm²?", "$500\\,000 \\div 40 = 12\\,500$.", "How many mm² are there in 1 cm²?", "100. So $12\\,500 \\times 100 = 1\\,250\\,000$ cells."], "$500\\,000/40 \\times 100 = 1\\,250\\,000$."), ch=True)],
  exit=[
    LABEL(2, "o1", "One last picture. Give each numbered part its name.", P(206, plant_cell(46, 14, 240, 178)[0], "A plant cell with five numbered parts.", W=332), pins(['nucleus', 'golgi', 'chloroplast', 'vacuole', 'membrane'], b2, [(20, 158), (20, 40), (312, 176), (312, 66), (312, 112)], TEXT),
      ["Begin with the part that makes sugar. It is green.", "Number 5 points to a thin line, just inside the wall.", "The stack of sacs packs proteins.", "1 nucleus, 2 Golgi body, 3 chloroplast, 4 vacuole, 5 cell membrane."], "1 nucleus, 2 Golgi body, 3 chloroplast, 4 vacuole, 5 cell membrane.", extra=["cell wall", "mitochondrion"]),
    C(1, "o2", "Which pair of part and job is right?", [("Lysosome: makes sugar with light", "That is the chloroplast."), ("Vacuole: keeps the plans of the cell", "That is the nucleus."), ("*Ribosome: joins amino acids into proteins", "Yes."), ("Golgi body: sets energy free from food", "That is the mitochondrion.")],
      ["Say the job of each part before you read the pair.", "Lysosomes break down, vacuoles hold sap, the Golgi body packs.", "Which one is left?", "Ribosomes join amino acids into proteins."], "Ribosomes build proteins."),
    N(1, "o3", "Forty minutes after a protein was made, 9% of it is in the rough ER, 27% in the Golgi body and 44% in vesicles. How many per cent have left the cell?", 20, "%", "100-9-27-44",
      ["All four places together hold everything.", "So they add up to 100%.", "$9 + 27 + 44 = 80$.", "$100 - 80 = 20\\%$."], "$100 - 9 - 27 - 44 = 20\\%$."),
    C(2, "o3", "In a sick cell, protein piles up in the Golgi body, and very little gets out. Which step has failed?", [("Copying the plan in the nucleus", "Then no protein would have been made."), ("Joining amino acids on the ribosomes", "The protein is there, so it was built."), ("*Packing the protein into vesicles", "Yes: it gets as far as the Golgi body and no further."), ("Moving the protein out of the rough ER", "Then it would pile up in the ER.")],
      ["A jam builds up just before the fault.", "The protein has reached the Golgi body.", "What should happen to it there?", "It should be packed into vesicles."], "It reaches the Golgi body and isn't packed into vesicles."),
    X(2, "o4", "You are given a slide with a cell that nobody has named. Which three things do you look for, to decide whether it is from a plant or from an animal? What does each of them tell you?",
      "First I look for a cell wall, a thick edge outside the membrane. If there is one, the cell isn't from an animal. Then I look for one large vacuole in the middle, which pushes the nucleus to the side: plant cells have it, and animal cells have only small ones. Third, I look for green chloroplasts. If I see them it is a plant cell. If I don't, it can still be one, from a part that gets no light.",
      ["Names the cell wall as a sign of a plant cell.", "Names one large vacuole as a sign of a plant cell.", "Names chloroplasts as a sign of a plant cell.", "Says that a plant cell can also be without chloroplasts."],
      ["What do only plant cells have?", "A wall, a large vacuole, plastids.", "Is each of them always there?", "Wall and vacuole nearly always. Chloroplasts only in cells that get light."],
      "Wall, large vacuole, chloroplasts. The first two are nearly always there in a plant cell, the third only where there is light.")],
  prediction=PRED("t", "A cell has just made a batch of protein on its rough ER. Nothing is switched off. You look **20 minutes** later, and again after **an hour**.",
      "It falls, from 40% to 13%. The Golgi body isn't a store. Protein comes in from the ER and goes on in vesicles. After 20 minutes as much arrives as leaves. Then the ER has little left to send, and the Golgi body empties. By that time most of the protein is in vesicles or outside.",
      "On the left is a gland cell. Each red dot is a fortieth of the protein. On the right four curves show how much is in the rough ER, in the Golgi body, in vesicles and outside, and the dashed line marks the time you have set.",
      frm=20, to=60, output="golgi", set={"energy": 100, "off": 0}, question="Move the time from **20 minutes** to **60 minutes**. What happens to the amount of protein in the **Golgi body**?", caption="Each red dot is a fortieth of the protein. Move the time and follow them."),
  inv=INV("How much longer does a wall become when it is folded?",
      "Number of folds: 0, 2, 4, 6 and 8", "Length of the paper strip that fits into the box",
      ["The same box, for example the tray of a matchbox or a soap dish", "The same paper", "Folds that reach from the bottom to the rim"],
      ["Measure the length and the height of a small box, such as the tray of a large matchbox.", "Cut a strip of paper, a little narrower than the box is wide. Lay it flat on the bottom from end to end and cut it off. Measure its length: that is the row with 0 folds.", "Cut a new, longer strip. Stand 2 folds in it, each as high as the box, so that it goes up and down twice and still ends at both ends. Cut off what is too long, pull it straight and measure it.", "Do the same with 4, 6 and 8 folds.", "Plot the length against the number of folds."],
      "Use scissors with care and cut away from your fingers. Check that the matchbox is empty. There is nothing else here that can hurt you.",
      [("Folds", ""), ("Length of the strip", "cm")],
      "How much does each fold add? Compare it with the height of your box. What would happen to the length with 20 folds? A mitochondrion does the same with its inner membrane."),
  sample=[[0, 11.0], [2, 23.3], [4, 35.1], [6, 47.4], [8, 59.4]],
  vocab=[("Organelle", "A part of a cell that has a job of its own, such as the nucleus or a mitochondrion."), ("Cytoplasm", "The clear jelly inside a cell, in which its parts lie."), ("Nucleus", "The part that holds the cell's plans, its DNA."),
         ("Ribosome", "A tiny body that joins amino acids into proteins."), ("Mitochondrion", "The part that sets energy free from food. Several are called mitochondria."), ("Golgi body", "A stack of flat sacs that finishes proteins and packs them into vesicles."),
         ("Vacuole", "A space full of liquid. In a plant cell one large vacuole keeps the cell firm."), ("Plastid", "A part that only plants and algae have: green, coloured or colourless.")],
  judge=J("A class looks at a piece of onion skin under the microscope. The cells have thick walls, but nothing in them is green.",
      "Aman: “These can't be plant cells. Plant cells have chloroplasts, and here there are none.”",
      "Zoya: “They are plant cells. Look at the walls. An onion grows under the ground, so chloroplasts would be of no use.”",
      "b", "Zoya is right. A wall of cellulose is found in plants and never in animals. Chloroplasts are made only where light can reach them, in leaves and green stems.", GREEN),
  puzzle=("Mitochondria and chloroplasts are strange guests. Each is about as large as a bacterium. Each has a ring of DNA of its own, as bacteria do, and ribosomes like those of bacteria. They have two membranes, one inside the other. And a cell can't build a new one: each comes from an old one, which splits in two. What could have happened, a very long time ago?",
      "Perhaps they were bacteria once. More than a billion years ago a large cell may have swallowed a small one and not digested it. The small one was good at setting energy free, and both did better together. This explains the two membranes: the inner one is the guest's own, and the outer one comes from the bag in which it was swallowed. It explains its DNA, its ribosomes and the way it splits. Later some of these cells took in green bacteria as well, and became the ancestors of plants. That is why a plant cell has both, and an animal cell only one. Lynn Margulis put the evidence together in 1967. Fifteen journals are said to have sent her paper back. Today nearly every biologist agrees with her."),
  toolkit=("Graphs and gradients", "Plot the number of folds across and the length of the strip up. Draw one **straight line** close to all the points. This line doesn't start at zero: with no folds you still have the length of the box. The **gradient** tells you what each fold adds. Take it from a large triangle, at least half as long as the line, and give it a unit: centimetres for each fold."),
  additional=[ADD("Smaller parts, and cells built for one job", "ICSE 9 Basic Biology; IGCSE 2.1",
      "A good microscope shows more. The **nucleolus** is a dark spot in the nucleus, where the two parts of each ribosome are made. The **centrosome** lies near the nucleus of an animal cell and helps when the cell divides. Plants have no centrosome of this kind.\n\nMany cells are built for one job. A **red blood cell** has no nucleus, to hold more oxygen. A **root hair cell** has a long thin arm into the soil, to take in water. A **palisade cell** in a leaf is packed with chloroplasts. A **nerve cell** is very long and carries messages. Cells in the **windpipe** have hairs that sweep out dust. A **sperm** has a tail and many mitochondria, and an **egg cell** is large and full of food. Cells of one kind make a **tissue**, tissues make an **organ**, and organs work together in an organ system.",
      problems=[
        C(1, "o2", "Which cell is built to take in water from the soil?", [("Palisade cell", "It catches light."), ("*Root hair cell", "Yes: its long arm gives it a large surface."), ("Nerve cell", "It carries messages."), ("Red blood cell", "It carries oxygen.")],
          ["Where in a plant does water come in?", "At the roots.", "Which cell has a long arm between the grains of soil?", "The root hair cell."], "The root hair cell has a long arm with a large surface."),
        C(2, "o2", "A sperm cell has its mitochondria packed round the beginning of its tail. Why there?", [("They keep the egg cell warm later on", "They don't heat anything."), ("They hold the plans for the new baby animal", "The plans are in the nucleus, in the head."), ("*The tail does the work and needs the energy", "Yes: the sperm has to swim a long way."), ("There is no room for them in the head", "Cells put their parts where they are needed.")],
          ["What does the tail do?", "It beats, so that the sperm can swim.", "What does it need for that?", "Energy, which mitochondria set free."], "Swimming needs energy, and the mitochondria set it free where it is used.")])])

set_topics(C2, {"o1": "bio.organelles", "o2": "bio.organelles", "o3": "bio.cell-work", "o4": "bio.organelles"})
