"""Grade 9 Biology, C1 Cells, the units of life (NCERT Class 9 Ch 2, CBSE experiment 4; ICSE 9 Basic Biology; IGCSE 1.1 and 2.1).
Two concepts: how cells were found and the cell theory; what every cell has, and how a plant cell, an animal cell and a bacterium differ.
Facts: Hooke 1665 (cork), Leeuwenhoek 1670s, Schleiden 1838, Schwann 1839, Virchow 1855; bacteria 1 to 10 µm, plant and animal cells
10 to 100 µm; 5 million red blood cells in 1 mm³ of blood; about 30 million million cells in a body. Penicillin stops the building of
bacterial walls. Written from CBSE's syllabus for 2026-27 with NCERT's Chapter 2 (Exploration, 2026-27) at hand."""
from lib import *
from draw import P, ar, box, circ, dot, gl, ic, ln, set_topics, tx
from bio import *

EMPTY = "Cells are small empty rooms with walls round them."
FLAT = "Cells are flat, as in the pictures."
BIGGER = "An elephant is large because its cells are large."

# ---------- pictures ----------
CORK = P(170, cork(14, 24, 150, 132, 9, 6) + brickwork(186, 24, 150, 132, 2, 5, '#eaf6dc', '#6f9f45', '#8a68c4', 2, .45, 3) + [blob(oval(186 + a, 24 + b, 6, 3.6, c, 8), CHL, CHLE, 1.2) for a, b, c in ((18, 14, 20), (60, 9, 0), (108, 16, -15), (30, 42, 10), (92, 36, 40), (128, 44, 0), (16, 68, -20), (66, 64, 0), (120, 70, 15), (44, 95, 0), (100, 92, -10), (22, 121, 0), (74, 118, 25), (130, 122, 0))] + [tx('cork: dead, empty', 89, 6), tx('a leaf of pondweed: alive', 261, 6)],
         "On the left a slice of cork: rows of empty boxes with thick brown walls. On the right cells of a living water plant: each has a wall too, but is full of green chloroplasts, and has a nucleus.", W=350)
PC_, pc = plant_cell(6, 58, 178, 132); AC_, ac = animal_cell(202, 62, 140, 124); BA_, ba = bacterium(402, 96, 84, 48)
THREE = P(226, PC_ + AC_ + BA_ + [tx('plant cell', 95, 38), tx('up to 100 µm', 95, 20), tx('animal cell', 272, 38), tx('10 to 30 µm', 272, 20), tx('bacterium', 436, 38), tx('1 to 10 µm', 436, 20), tx('each at its own scale', 250, -4, 1), tx('with a nucleus', 176, 206, 3), tx('without a nucleus', 436, 206, 2), ln([[10, 200], [340, 200]], 3, 1.6), ln([[378, 200], [492, 200]], 2, 1.6)],
          "Three cells side by side. A plant cell with a wall, a large vacuole, chloroplasts and a nucleus, up to 100 micrometres long. An animal cell with a nucleus and no wall, 10 to 30 micrometres. A bacterium with a wall but no nucleus: its DNA lies free in the middle. It is 1 to 10 micrometres long.", W=500)
def levels():
    it = [blob(turn([(-26, 0), (0, 12), (26, 0), (0, -12)], 38, 68), '#f3a79a', '#b0483c', 2), blob(oval(38, 68, 5, 3.4, 0, 7), NUCE)]
    for a, b in ((0, 0), (22, 3), (44, 0), (10, 15), (33, 16)): it += [blob(turn([(-15, 0), (0, 7), (15, 0), (0, -7)], 104 + a, 62 + b), '#f3a79a', '#b0483c', 1.6), blob(oval(104 + a, 62 + b, 3, 2, 0, 6), NUCE)]
    heart = [(0, -24), (-22, -4), (-24, 14), (-12, 22), (0, 14), (12, 22), (24, 14), (22, -4)]
    it += [blob(turn(heart, 214, 68), '#e0655c', '#9b2f2b', 2.2), blob([(214, 82), (212, 96), (222, 104), (232, 98)], edge='#9b2f2b', w=6, open=True), blob([(206, 84), (202, 98)], edge='#3f6deb', w=5, open=True)]
    it += [circ(306, 106, 10, 5, False), ln([[306, 96], [306, 62]], 5, 3), ln([[306, 88], [288, 72]], 5, 3), ln([[306, 88], [324, 72]], 5, 3), ln([[306, 62], [294, 34]], 5, 3), ln([[306, 62], [318, 34]], 5, 3), blob(turn([(0, -5), (-5, 0), (-3, 4), (0, 2), (3, 4), (5, 0)], 308, 82), '#e0655c', '#9b2f2b', 1)]
    it += [blob([(308, 86), (312, 96), (306, 103)], edge='#c0453f', w=1.8, open=True), blob([(306, 76), (300, 58), (296, 40)], edge='#c0453f', w=1.8, open=True), blob([(308, 76), (313, 58), (317, 40)], edge='#3f6deb', w=1.8, open=True)]
    return P(140, it + [ar(70, 68, 84, 68, 5, 2.2), ar(168, 68, 184, 68, 5, 2.2), ar(246, 68, 264, 68, 5, 2.2), tx('cell', 38, 12), tx('tissue', 126, 12), tx('organ', 214, 12), tx('organ system', 306, 12)],
             "Four steps. One heart muscle cell. Many of them side by side: a tissue. The heart, built of tissues: an organ. The heart with all the blood vessels of the body: an organ system.", W=350)
BAC_, bc = bacterium(96, 46, 150, 82)
L_BAC = P(168, BAC_, "A bacterium with numbered parts. It is oval, with a tail on its left.", W=340)
TX = {
 'wall': ('cell wall', 'the thick outer line', 'It is stiff and gives the cell its shape.', ['wall']),
 'membrane': ('cell membrane', 'the thin line just inside the outer one', 'It decides what comes in and what goes out.', ['membrane']),
 'dna': ('DNA', 'the long tangled thread in the middle', 'It holds the plans, and no skin is wrapped round it.', ['nucleoid', 'chromosome']),
 'ribosome': ('ribosome', 'one of the many small dots', 'Proteins are built here.', ['ribosomes']),
 'flagellum': ('flagellum', 'the long wavy thread outside', 'It turns like a propeller, and the cell swims.', ['tail'])}
def pinb(keys, at): return [(TX[k][0], at[i], bc[k], TX[k][1], TX[k][2], *TX[k][3:]) for i, k in enumerate(keys)]
LADDER = P(190, [ln([[40, 20], [340, 20]], 5, 2.5), *[z for i, t in enumerate(('1 nm', '10 nm', '100 nm', '1 µm', '10 µm', '100 µm', '1 mm')) for z in (ln([[40 + 50 * i, 14], [40 + 50 * i, 26]], 5, 2), tx(t, 40 + 50 * i, 0, None, None, 11.5))],
     *[z for x, y, t in ((110, 48, 'ribosome'), (140, 68, 'virus'), (205, 48, 'bacterium'), (235, 84, 'red blood cell'), (275, 120, 'cheek cell'), (290, 48, 'large plant cell')) for z in (ln([[x, 20], [x, y - (6 if y != 48 or x != 290 else -5)], *([[x + 6, y + 5]] if x == 290 else [])], 5, 1.3), dot(x, 20, 1, 4.5), tx(t, x + (9 if x == 290 else 4 if x == 235 else 0), y, None, 'start' if x == 290 else 'end' if x == 235 else None))],
     ln([[290, 158], [340, 158]], 3, 7), tx('eye', 284, 153, 3, 'end'), ln([[155, 176], [340, 176]], 1, 7), tx('light microscope', 149, 171, 1, 'end')],
     "A line of lengths from 1 nanometre to 1 millimetre, each mark ten times as large as the one before. A ribosome lies at 25 nanometres, a virus at 100 nanometres, a bacterium at 2 micrometres, a red blood cell at 8, a cheek cell at 50, and a large plant cell at 100 micrometres. The eye sees what is larger than 0.1 millimetres, a light microscope what is larger than 0.2 micrometres.", W=410)
in_a_row = DIAG([-1, -1, 44, 5.4], [dict(box=[0, 3, "=0.4*d", 1.1], c=1, fill=True), dict(text="one cell, {d} µm wide", at=[0, 4.7], anchor="start"), dict(box=[0, 0, "=40/d*2", 1.1], c=3, fill=True), dict(text="cells in a row of 1 mm: {1000/d}", at=[0, 1.7], anchor="start")],
    "Two bars. The upper one is the width of a cell, the lower one the number of such cells in a row one millimetre long.", w=360, h=150, stretch=True)

C1 = pack2("C1", year="bio-g9", sim="zoom", covers=["bio.cell-theory", "bio.cell-types"], prereq=["meth.units", "math.ratio"], focus="saying what a cell is, and telling kinds of cells apart",
  outcomes=["I can tell how cells were found, and say what the cell theory states.",
            "I can name what every cell has, and tell a plant cell, an animal cell and a bacterium apart.",
            "I can work with micrometres, and put small things in order of their size.",
            "I can explain how one cell can live alone, and how many cells work together in a body."],
  hook="The round head of a shuttlecock is made of cork, the bark of an oak tree. You can hit it a thousand times, and it springs back every time. It weighs almost nothing, and no water gets into it. In 1665 Robert Hooke wanted to know why. He cut a slice of cork so thin that light came through, and put it under a microscope that he had built himself. What do you think he saw?",
  reveal="Hundreds of tiny boxes, row above row, and nothing in them but air. That explains it all: air makes cork light, closed boxes keep water out, and squeezed air springs back. Hooke called the boxes cells, like the small rooms in which monks lived. He didn't know that he was looking at a graveyard. The boxes had once been alive, and only their walls were left. Living cells are full. This week you find out of what.",
  core="Every living thing is made of **cells**. A cell is the smallest piece that is alive by itself. Each one has a **membrane** round it, a jelly called **cytoplasm**, and **DNA** with its plans. In plants, animals and fungi the DNA lies in a **nucleus**. In **bacteria** it lies free, and the cell is about ten times smaller. Some living things are one single cell. You are about 30 million million of them, and every one came from another cell.",
  chapter=[
    SEC("How cells were found",
        "In 1665 Robert Hooke saw the empty cells of cork, and gave them their name. A few years later Antonie van Leeuwenhoek, a cloth merchant in Delft, looked at pond water and at the white stuff between his teeth. His tiny lenses were better than anybody's. He saw little creatures that swam, turned and swallowed: the first living cells.",
        figure=CORK, after="Then it took nearly two hundred years until somebody saw that **all** living things are built in this way."),
    SEC("The cell theory",
        "In 1838 Matthias Schleiden wrote that all plants are made of cells. A year later Theodor Schwann found the same in animals. In 1855 Rudolf Virchow added the missing piece: a cell comes only from another cell. Together this is the **cell theory**:\n\n1. All living things are made of one or more cells.\n\n2. The cell is the smallest unit of life. It is what a body is built of, and where its work is done.\n\n3. Every cell comes from a cell that was there before."),
    SEC("What every cell has, and two ways to build one",
        "Each cell has a **cell membrane**, **cytoplasm**, **DNA** and **ribosomes**, which build proteins.\n\nIn bacteria the DNA lies free in the cytoplasm, in a place named the **nucleoid**. There are no rooms with a membrane of their own. Such cells are **prokaryotic**, and 1 to 10 µm long. Plants, animals, fungi and Amoeba have **eukaryotic** cells. Their DNA is wrapped up in a **nucleus**, and they have many more parts. They are mostly 10 to 100 µm large.\n\nRound this membrane the cells of plants, fungi and bacteria build a firm **cell wall**. Animals have none.",
        figure=THREE, after="1 µm, a micrometre, is a thousandth of a millimetre.",
        explore=EXPLORE([("d", "Width of one cell", 2, 100, 1, 50, "µm")], in_a_row, title="How many in a row?", text="A millimetre is as wide as the tip of a pencil. Make the cell as small as a bacterium, 2 µm. How many fit into a row of 1 mm?")),
    SEC("One cell or many",
        "A bacterium, a yeast and an Amoeba are **unicellular**: one cell does everything. It feeds, moves, grows and divides. You are **multicellular**. Your cells share the work, and each kind is good at one thing. Cells of one kind form a **tissue**, several tissues form an **organ**, and organs work together in an **organ system**.\n\nYou can see this at school. In a thin skin from an onion, long cells fit together like bricks in a wall: a tissue. Cells from the inside of your cheek lie about like fallen leaves, because their tissue sheds them all the time, and they have no stiff wall to give them corners.",
        figure=levels()),
    SEC("Too small to be a cell",
        "A **virus** has no membrane of this kind, no cytoplasm and no ribosomes. It is a piece of DNA or RNA in a coat of protein, about a tenth of a micrometre wide. It can't feed or grow. Only inside a living cell can it be copied, and the cell has to do the work. So a virus isn't a cell.")],
  points=["Hooke named cells in 1665; Leeuwenhoek saw the first living ones.",
          "Cell theory: all living things are made of cells; the cell is the unit of life; cells come only from cells.",
          "Every cell has a membrane, cytoplasm, DNA and ribosomes.",
          "Prokaryotic (bacteria): no nucleus, 1 to 10 µm. Eukaryotic (plants, animals, fungi): a nucleus, 10 to 100 µm.",
          "Cells make tissues, tissues make organs, organs make organ systems. A virus is not a cell."],
  eqs=[("1\\,\\text{mm} = 1000\\,\\text{µm} \\qquad 1\\,\\text{µm} = 1000\\,\\text{nm}", "Change to one unit before you divide one length by another.")],
  mis=[(EMPTY, "Hooke saw dead cork, and only the walls were left. A living cell is packed: with cytoplasm, a nucleus, thousands of proteins, and water. And animal cells have no wall at all."),
       (FLAT, "A picture shows a thin slice, or a cell that was pressed flat under glass. In your liver a cell is as thick as it is wide, like a box. Cells are bags with a length, a width and a height."),
       (BIGGER, "A cell of an elephant's liver and one of a mouse's liver are about the same size. The elephant has more of them. Cells stay small because food and oxygen have to reach the middle quickly enough.")],
  worked=[
    WX("Who am I?", "A photograph shows a cell 3 µm long. It has a wall. A tangled thread of DNA lies in the middle, and nothing is wrapped round it. There are many small dots and no other parts. What kind of cell is it?",
       [STEP("plan", "Ask three questions: is there a nucleus? Is there a wall? How large is it?"),
        STEP("solve", "No nucleus: the DNA lies free. So the cell is prokaryotic."),
        STEP("solve", "A wall: this fits bacteria and plants, but not animals."),
        STEP("solve", "3 µm: far too small for a plant cell, which would be 10 to 100 µm."),
        STEP("check", "The dots are ribosomes, and every cell has those. All the signs point to one answer.")],
       "A bacterium", slip="Saying “a plant cell”, because it has a wall. Bacteria and fungi have walls too. Look for the nucleus first.",
       figure=P(112, bacterium(120, 22, 120, 68)[0] + [ln([[150, 2], [190, 2]], 5, 3), tx('1 µm', 198, -3, None, 'start')], "A cell seen with an electron microscope. It has a wall, a tangled thread in the middle and many small dots. A bar shows one micrometre: the cell is three times as long.")),
    WX("How many across?", "You look at cheek cells. The round view is 0.48 mm wide, and a cheek cell is 60 µm wide. How many cells can lie side by side across the view?",
       [STEP("plan", "The two lengths have different units. Change the view to micrometres first."),
        STEP("solve", "$0.48\\,\\text{mm} = 0.48 \\times 1000 = 480$ µm."),
        STEP("solve", "$480 \\div 60 = 8$ cells."),
        STEP("check", "Eight times 60 µm is 480 µm, nearly half a millimetre. That fits.")],
       "8 cells", slip="Dividing 0.48 by 60. The answer, 0.008 of a cell, can't be right, because you see whole cells."),
    WX("Is it alive?", "Somebody puts dry yeast into a cup of warm water with sugar. After half an hour it foams. Another cup gets sand instead of yeast, and nothing happens. Is dry yeast alive?",
       [STEP("plan", "Something alive is made of cells, takes in food, gives off waste, and makes more of itself. Look for these signs."),
        STEP("solve", "Under a microscope: small round cells, each with a nucleus."),
        STEP("solve", "Foam: bubbles of gas. The yeast takes in sugar and gives off carbon dioxide."),
        STEP("solve", "After some hours there are more cells than before: they bud."),
        STEP("check", "Sand gives no gas and has no cells. So it isn't the sugar or the warm water alone. Dry yeast was alive all the time, only asleep.")],
       "Yes: it is made of cells, feeds, gives off waste and multiplies"),
    WX("A drop of blood", "In 1 mm³ of blood there are about 5 million red blood cells. How many are in a drop of 50 mm³? And how many are in all of your blood, 5 litres?",
       [STEP("plan", "Multiply the number in 1 mm³ by the volume in mm³."),
        STEP("solve", "The drop: $5\\,000\\,000 \\times 50 = 250\\,000\\,000$, which is 250 million."),
        STEP("solve", "5 litres are 5,000,000 mm³."),
        STEP("solve", "$5\\,000\\,000 \\times 5\\,000\\,000 = 25$ million million cells."),
        STEP("check", "This is most of the 30 million million cells that a body has. Red blood cells are small, so many fit in.")],
       "250 million in a drop, about 25 million million in all",
       your_turn=(1, N(1, "o3", "5 million red blood cells are in 1 mm³ of blood. How many million are in a drop of 50 mm³?", 250, "", "5*50",
           ["How many are in 1 mm³?", "5 million.", "The drop has 50 times as much blood.", "$5 \\times 50 = 250$ million."], "$5 \\times 50 = 250$ million.")))],
  problems=[
    # ---- Day 1: how cells were found; the parts of a bacterium ----
    D(1, O(1, "o1", "Put these steps in the order in which they happened.", ["Hooke sees empty boxes in cork", "Leeuwenhoek sees living things in pond water", "Schleiden: all plants are made of cells", "Virchow: cells come only from cells"],
      ["Who gave cells their name?", "Hooke, in 1665. Leeuwenhoek followed a few years later.", "Then nearly two hundred years passed.", "Plants in 1838, animals in 1839, and last of all where cells come from."], "Hooke 1665, Leeuwenhoek in the 1670s, Schleiden 1838, Virchow 1855.")),
    D(1, LABEL(1, "o2", "This is a bacterium. Give each numbered part its name.", L_BAC, pinb(['wall', 'membrane', 'dna', 'ribosome', 'flagellum'], [(196, 156), (300, 46), (300, 130), (300, 90), (34, 130)]),
      ["Begin outside: two skins lie close together, a thick one and a thin one.", "The long thread in the middle holds the plans.", "The small dots build proteins, and the tail is for swimming.", "1 cell wall, 2 cell membrane, 3 DNA, 4 ribosome, 5 flagellum."], "1 cell wall, 2 cell membrane, 3 DNA, 4 ribosome, 5 flagellum.", extra=["nucleus", "mitochondrion"])),
    D(1, C(1, "o1", "Why were the cells that Hooke saw empty?", [("His microscope was too weak to show what was inside", "It was weak. But in cork there really is nothing to see."), ("*The cork was dead, and only the walls were left", "Yes: bark is dead. The living parts had dried up long before."), ("Plant cells are empty, and animal cells are full", "Living plant cells are as full as yours."), ("He had cut all the cells open, and they had run out", "Cork is dry. Nothing runs out of it.")],
      ["What is cork?", "The bark of a tree.", "Is the outer bark of a tree alive?", "No, it is dead and dry."], "Cork is dead bark. Its cells once lived, and now only their walls are left.")),
    D(1, N(1, "o3", "A bacterium is 2 µm long. How many of them, one behind the other, make a row of 1 mm?", 500, "", "1000/2",
      ["How many micrometres are in 1 mm?", "1000 µm.", "Divide by the length of one bacterium.", "$1000 \\div 2 = 500$."], "$1000 \\div 2 = 500$ bacteria.")),
    D(1, S(1, "o1", "Farhan wrote four lines about the cell theory. Which one is wrong?", ["All living things are made of cells.", "The cell is the smallest unit of life.", "New cells form out of water and salts.", "A cell comes from another cell."], 2, "Line 3 can't be true if line 4 is. A cell comes only from a cell.",
      ["Two of the four lines contradict each other.", "Look at lines 3 and 4.", "What did Virchow say?", "Cells come only from cells, so line 3 is wrong."], "Line 3: new cells come only from cells that are already there.")),
    D(1, X(2, "o1", "A loaf of bread was forgotten in its bag for a week. Now there is green fluff on it. Kabir says: “Old bread turns into mould by itself.” What would Virchow have answered?",
      "A cell comes only from another cell. Mould is alive and made of cells, so it can't have come out of the bread, which is baked and dead. It must have come from cells of mould that got onto the bread. They float in the air as spores, too small to be seen. In the damp bag they found food and water, and divided again and again until the fluff could be seen.",
      ["Says that cells come only from cells.", "Says that mould is alive, or made of cells.", "Says that spores or cells of mould came from the air or from outside.", "Says that they multiplied on the bread, with its food and water."],
      ["What is mould made of?", "Of cells. Where can a cell come from?", "Only from another cell.", "So mould was there before, as tiny spores in the air, and grew on the bread."],
      "Mould comes only from mould: spores from the air landed on the bread, and multiplied there.")),
    D(1, N(3, "o3", "Think of a cell of your liver as a cube with sides of 20 µm, and of a bacterium as a cube with sides of 1 µm. How many bacteria would fill the liver cell?", 8000, "", "20*20*20",
      ["How many fit along one side?", "20.", "And into one layer on the bottom?", "$20 \\times 20 = 400$, and there are 20 layers: 8000."], "$20 \\times 20 \\times 20 = 8000$ bacteria."), ch=True),
    # ---- Day 2: kinds of cells ----
    D(2, C(1, "o2", "Which part is found in **every** cell, in a bacterium as well as in you?", [("A nucleus", "Bacteria have none."), ("A cell wall", "Your cells have none."), ("*Ribosomes", "Yes: every cell has to build proteins."), ("Mitochondria", "Bacteria have none. They are hardly larger than one.")],
      ["Bacteria have only a few parts. Which are they?", "A wall, a membrane, DNA, ribosomes and cytoplasm.", "Which of these do you have as well?", "Ribosomes. Animal cells have no wall."], "Every cell builds proteins, so every cell has ribosomes.")),
    D(2, N(1, "o3", "A cheek cell is 0.06 mm wide. How many micrometres is that?", 60, "µm", "0.06*1000",
      ["Is a micrometre larger or smaller than a millimetre?", "A thousand times smaller.", "So you need a thousand times as many of them.", "$0.06 \\times 1000 = 60$ µm."], "$0.06 \\times 1000 = 60$ µm.")),
    D(2, C(2, "o2", "The table describes three cells. Which of them comes from a plant?", [("Cell X: it has a wall, and animals don't", "Right about the wall. But look at its nucleus and at its size."), ("Cell Y: it has a nucleus, as plants do", "Animals have one as well. What is missing?"), ("*Cell Z: it has a nucleus and a wall", "Yes: and 70 µm is a good size for a plant cell."), ("All three: they only differ in size", "They differ in two more things.")],
      ["What must a plant cell have?", "A nucleus and a wall.", "Which cells have both?", "Only Z. X is a bacterium, and Y comes from an animal."], "A plant cell has a nucleus and a wall: Z.", ), table=TABLE(["Cell", "Nucleus", "Wall", "Length"], [["X", "no", "yes", "3 µm"], ["Y", "yes", "no", "15 µm"], ["Z", "yes", "yes", "70 µm"]])),
    D(2, LABEL(2, "o2", "Somebody has labelled this bacterium. Two of the names can't be right. Which two?", L_BAC, pinb(['wall', 'dna', 'ribosome', 'membrane', 'flagellum'], [(196, 156), (300, 130), (300, 90), (300, 46), (34, 130)]),
      ["Which parts does a bacterium never have?", "No part with a membrane of its own: no nucleus, no mitochondria.", "Look for such names in the list.", "2 is free DNA and not a nucleus. 3 is a ribosome and not a mitochondrion."], "2 is DNA that lies free, and 3 is a ribosome. Bacteria have neither a nucleus nor mitochondria.", ask="wrong", given=["cell wall", "nucleus", "mitochondrion", "cell membrane", "flagellum"])),
    ADV(2, N(2, "o3", "The cells in the top layer of your skin are about 30 µm long and 30 µm wide. About how many of them cover 1 cm² of your arm? (1 cm = 10,000 µm)", 111111, "", "1e8/900",
      ["How many micrometres is 1 cm?", "10,000 µm. So 1 cm² is $10\\,000 \\times 10\\,000 = 100$ million µm².", "One cell covers $30 \\times 30 = 900$ µm².", "$100\\,000\\,000 \\div 900 \\approx 111\\,000$ cells."], "$10^8 \\div 900 \\approx 111\\,000$ cells.", tol=0.03)),
    ADV(2, X(3, "o2", "Penicillin is a medicine against bacteria. It stops them from building their cell walls, and so they burst. Why does it do no such harm to the cells of the patient? And why doesn't it help against a cold, which is caused by a virus?",
      "Human cells have no cell wall. Nothing in them is built that penicillin could stop, so they aren't harmed in this way. A virus isn't a cell. It has no wall either, and it doesn't build anything by itself. It uses the patient's own cells for that. So penicillin finds nothing to attack, and can't help against a cold.",
      ["Says that human or animal cells have no cell wall.", "Says that penicillin therefore has nothing to stop in them.", "Says that a virus isn't a cell, or has no cell wall.", "Says that penicillin finds nothing to attack in a virus."],
      ["Which part does the medicine attack?", "The cell wall. Do your cells have one?", "No. And what is a virus made of?", "A piece of DNA or RNA in a coat of protein. It has no wall."],
      "The medicine attacks cell walls. Animal cells have none, and viruses have none either, because they aren't cells.")),
    D(2, X(3, "o4", "Some scientists call viruses living things, and others don't. Give one argument for each side. Then say which side the cell theory takes.",
      "For: a virus carries its own plans, in DNA or RNA. It makes copies of itself, and the copies change over time, as living things do. Against: it can do none of this alone. It doesn't feed, grow or give off waste, and outside a cell it does nothing at all, like a grain of dust. The cell theory says that all living things are made of cells and that the cell is the smallest unit of life. A virus isn't a cell, so by the cell theory it isn't a living thing.",
      ["Gives an argument for: it has DNA or RNA, is copied, or changes over time.", "Gives an argument against: it doesn't feed or grow, or does nothing outside a cell.", "Says that it isn't made of a cell.", "Says that by the cell theory it is therefore not alive."],
      ["What does a virus have in common with living things?", "It has plans and is copied. What can't it do?", "It can't feed or grow, or do anything at all without a cell.", "What does the first sentence of the cell theory say about all living things?"],
      "For: it has plans and is copied. Against: it does nothing without a cell. The cell theory: no cell, so not alive."), ch=True),
    # ---- Day 3: the model ----
    MODEL(N(1, "o3", "In the model look at a leaf. Make the view 100 µm wide and the picture 10 cm. How many times is everything enlarged?", 1000, "", "0.1/1e-4",
      ["Set the two sliders, and read the coloured box at the top.", "It says “Enlarged … times”.", "You can work it out as well: 10 cm are 100,000 µm.", "$100\\,000 \\div 100 = 1000$ times."], "$100\\,000\\,\\text{µm} \\div 100\\,\\text{µm} = 1000$ times.")),
    MODEL(C(2, "o3", "Start with a view of a leaf 1 mm wide, and make it 0.1 mm wide. What happens?", [("*You see a tenth of the cells, each ten times as long", "Yes: two cells instead of twenty, and parts inside them."), ("You see ten times as many cells, each of them smaller", "Count the cells in the picture before and after."), ("The cells stay as they are, and the picture gets darker", "Look at the line below the ladder: how long is one cell?"), ("You see the same cells, only with more parts in them", "Some cells have gone: the view is narrower.")],
      ["Count the cells across the first view.", "Twenty cells of 50 µm.", "And across the second?", "Two. Each of them now fills half of the picture."], "1 mm shows 20 cells of 50 µm, 0.1 mm shows 2. Each is ten times as long in the picture.")),
    ADV(3, N(3, "o3", "Now take curd, with bacteria 2 µm long, and make the picture 20 cm wide. How wide, in micrometres, must the view be for one bacterium to be 4 cm long in the picture?", 10, "µm", "20*2/4",
      ["Make the view narrower, and watch the line below the ladder.", "Which part of the picture should the bacterium fill?", "4 cm of 20 cm: a fifth.", "So the view is five times as wide as the bacterium: $5 \\times 2 = 10$ µm."], "The bacterium fills 4/20 of the picture, a fifth. So the view is $5 \\times 2 = 10$ µm wide."), usesModel=True),
    D(3, C(2, "o3", "Look at the ladder of sizes. Which of these can't be seen with a light microscope?", [("A bacterium", "At 2 µm it lies inside the blue bar."), ("A red blood cell", "At 8 µm it is easy to see."), ("A cheek cell", "You can see one at school."), ("*A virus", "Yes: at 0.1 µm it lies left of the blue bar.")],
      ["Where does the blue bar begin?", "At 0.2 µm.", "Which of the four lies to the left of that?", "The virus, at 100 nm."], "A light microscope shows things larger than about 0.2 µm. A virus is 0.1 µm wide.", ), figure=LADDER),
    D(3, K(2, "o3", "You look at cells of one size, and make the view wider and wider. Which graph shows how many cells lie side by side across it?", "cells across the view (up) against width of the view (across)", ["rising-line", "flat", "falling-curve", "hump"], "rising-line",
      "Yes: twice the width, twice as many cells.", {"flat": "A wider view has room for more cells.", "falling-curve": "That is how long one cell looks in the picture.", "hump": "Nothing makes the number go down again."},
      ["How many cells of 50 µm fit into 100 µm?", "2. And into 200 µm?", "4: twice the width, twice as many.", "So it is a straight line that rises."], "The number grows in step with the width: a straight line through zero.")),
    D(3, E(2, "o3", "A hair is about 80 µm thick, and a red blood cell is 7 to 8 µm wide. Estimate how many red blood cells, side by side, are as wide as a hair.", 10, "", 1.3, ["Round the blood cell to 8 µm.", "How often does 8 go into 80?", "10 times.", "About 10 cells."], "$80 \\div 8 = 10$ red blood cells.")),
    D(3, N(2, "o3", "The yolk of a hen's egg is one single cell, 3 cm wide. A human egg cell is 0.1 mm wide. How many times as wide is the yolk?", 300, "", "30/0.1",
      ["The two lengths need the same unit.", "3 cm = 30 mm.", "Divide the larger by the smaller.", "$30 \\div 0.1 = 300$ times."], "$30\\,\\text{mm} \\div 0.1\\,\\text{mm} = 300$."), ch=True),
    # ---- Day 4: the investigation ----
    D(4, DATA(2, "o3", "Use your own table. Plot the length on paper against the real length, and draw the best straight line. What is its gradient, in millimetres on paper for each micrometre?", "slope", 0, 1, 2.0, "",
      ["Real length goes across, length on paper goes up.", "Take two points on the line, far from each other.", "Rise ÷ run: mm on paper ÷ µm in life.", "The gradient is {value} mm for each micrometre. This is your scale."], "The gradient is {value} mm for each micrometre: the scale of your paper cells.", tol=0.06)),
    TOOL(C(2, "o3", "Which row of lengths goes from small to large?", [("8 µm, 300 nm, 0.05 mm", "300 nm is 0.3 µm: it is the smallest."), ("0.05 mm, 8 µm, 300 nm", "Turn it round: this goes from large to small."), ("*300 nm, 8 µm, 0.05 mm", "Yes: 0.3 µm, 8 µm and 50 µm."), ("300 nm, 0.05 mm, 8 µm", "0.05 mm is 50 µm, more than 8 µm.")],
      ["Write all three in micrometres.", "300 nm = 0.3 µm.", "0.05 mm = 50 µm.", "0.3 µm, 8 µm, 50 µm."], "In micrometres: 0.3, 8 and 50.")),
    D(4, C(1, "o3", "Why must all your paper cells have the **same** scale?", [("So that they are easier to cut out", "Large ones would be easier still."), ("*So that you can compare their sizes", "Yes: with one scale, twice as long on paper is twice as long in life."), ("So that every one of them fits on one sheet", "The large plant cell may need two."), ("So that the small ones look as good as the large ones", "With one scale the bacterium is tiny. That is the point.")],
      ["What do you want to show?", "How large the cells are, next to each other.", "What would happen if each had its own scale?", "They could all look the same size."], "Only with one scale does the paper show how the real sizes compare.")),
    D(4, X(3, "o2", "A friend looks at your paper cells and says: “So a cell is a flat thing, like a leaf of paper.” Name two things that your model doesn't show, and correct him.",
      "A real cell isn't flat. It has a height as well, like a box or a bag, so a cheek cell is a little less than a tenth as thick as it is wide, and most other cells are as thick as they are wide. My paper cell is also empty. A real one is full of cytoplasm with a nucleus, mitochondria and many other parts, all in motion. The model shows one thing only: how long and how wide cells are, compared with each other.",
      ["Says that real cells have a height or thickness.", "Says that real cells are full of cytoplasm, or of parts.", "Names one more thing: movement, life, colour, or the membrane.", "Says what the model does show: the sizes compared."],
      ["Which direction is missing on paper?", "The height.", "And what is inside a real cell?", "Cytoplasm, a nucleus and many parts. The paper shows only length and width."],
      "Real cells have a height and are full of parts that move. The paper only compares their length and width.")),
    ADV(4, N(2, "o3", "At your scale of 2 mm for 1 µm a virus of 0.1 µm would be 0.2 mm wide on paper. How tall, in metres, would a person of 1.7 m be at the same scale?", 3400, "m", "1.7*2000",
      ["How many times does your scale enlarge?", "1 µm becomes 2 mm = 2000 µm: 2000 times.", "Enlarge the person by the same number.", "$1.7 \\times 2000 = 3400$ m."], "The scale enlarges 2000 times: $1.7 \\times 2000 = 3400$ m, a high mountain.")),
    D(4, C(2, "o4", "An Amoeba is a single cell. A cell of your liver dies within minutes if it is taken out of the body and laid in pond water. Why can the Amoeba live there?", [("It is much larger than a liver cell, so it has more food inside", "Size isn't the point. Some bacteria are smaller and live alone, too."), ("*It does all the jobs of life itself, and a liver cell does only some", "Yes: the liver cell leaves food, oxygen and safety to others."), ("It has no nucleus, so it needs less", "It does have a nucleus."), ("It isn't really alive, so it can't die", "It feeds, moves and divides.")],
      ["What does a cell in your body get from other cells?", "Food, oxygen, the right salt and warmth.", "Who does that for an Amoeba?", "Nobody: it does everything itself."], "A unicellular living thing does all the jobs of life. A cell of a body does a few, and depends on the others.")),
    D(4, X(3, "o4", "A space probe brings back red dust from Mars, with tiny round grains in it. How would you find out whether the grains are alive? Name three things to look for or to try.",
      "First I would look at a grain with a strong microscope. If it is alive I expect something like a cell, with a membrane round it and something inside. Then I would give the grains water and food and watch whether they take it in and give off a gas or another waste. I would also wait and count: living cells grow and divide, so there should be more of them after some time. As a comparison I would do the same with grains that have been heated strongly, because these can't be alive. If nothing differs between the two, the grains are only dust.",
      ["Looks for cells: a membrane, or parts inside.", "Tries whether they feed, or give off gas or waste.", "Looks for growth, division or a larger number.", "Compares with grains that are surely dead, such as heated ones."],
      ["What is every living thing made of?", "Of cells. What do cells do that sand doesn't?", "They take in food, give off waste, grow and divide.", "And what would you compare with, to be sure?"],
      "Look for cells, test whether they feed and give off gas, and see whether they multiply; compare with heated grains."), ch=True)],
  exit=[
    C(1, "o1", "Which sentence belongs to the cell theory?", [("Every cell has a nucleus and a wall", "Neither is true for all cells."), ("All cells are of the same size", "They range from 1 µm to several centimetres."), ("*Every cell comes from another cell", "Yes: that is Virchow's part."), ("Cells can be seen only with electrons", "Hooke saw them with light.")],
      ["The cell theory has three sentences.", "All living things are made of cells. The cell is the unit of life.", "What is the third?", "Every cell comes from a cell."], "Every cell comes from another cell."),
    LABEL(2, "o2", "Write the names of these parts of a bacterium from memory.", L_BAC, pinb(['membrane', 'wall', 'dna', 'ribosome'], [(300, 46), (196, 156), (300, 130), (300, 90)]),
      ["Two skins lie close together: 1 is the inner one, 2 the outer one.", "3 holds the plans, and nothing is wrapped round it.", "4 builds proteins.", "1 cell membrane, 2 cell wall, 3 DNA, 4 ribosome."], "1 cell membrane, 2 cell wall, 3 DNA, 4 ribosome.", ask="write"),
    N(2, "o3", "A row of 25 yeast cells is 0.1 mm long. How long is one cell, in micrometres?", 4, "µm", "100/25",
      ["Change 0.1 mm to micrometres.", "$0.1 \\times 1000 = 100$ µm.", "25 cells share this length.", "$100 \\div 25 = 4$ µm."], "$100\\,\\text{µm} \\div 25 = 4$ µm."),
    C(2, "o4", "What is the heart?", [("A tissue, because it is made of muscle", "It has more than muscle: blood vessels, nerves and a skin round it."), ("*An organ, because several tissues work together in it", "Yes: muscle, nerves and others do one job together."), ("An organ system, because it drives the blood", "The system is the heart together with all the blood vessels."), ("A single cell, because it beats as one", "It has thousands of millions of cells that beat together.")],
      ["From small to large: cell, tissue, and then?", "Organ, then organ system.", "Is the heart made of one tissue only?", "No, of several. So it is an organ."], "Several tissues with one job make an organ."),
    X(2, "o2", "You see two cells under a microscope. One is from an onion, the other is a bacterium. Both have a wall. How can you tell them apart? Name three differences.",
      "The onion cell is much larger, perhaps 200 µm, and the bacterium only a few micrometres. The onion cell has a nucleus. In the bacterium the DNA lies free, and there is no membrane round it. The onion cell also has other parts with their own membrane, such as a large vacuole and mitochondria. The bacterium has none of them, only ribosomes.",
      ["Names the size: the onion cell is far larger.", "Says that the onion cell has a nucleus.", "Says that the bacterium's DNA lies free, or that it has no nucleus.", "Says that the onion cell has a vacuole, mitochondria or other parts with a membrane."],
      ["Compare their sizes first.", "The onion cell is about a hundred times as long.", "Where is the DNA in each of them?", "In a nucleus, or free. And which of them has a large vacuole?"],
      "The onion cell is far larger, has a nucleus, and has a vacuole and mitochondria. The bacterium has none of these.")],
  prediction=PRED("view", "You look at a **leaf**. The view is **1 mm** wide, and the picture on your screen is 10 cm wide. About 20 cells lie side by side across it.",
      "They become fewer: from 20 to 2. The view is now ten times narrower, so only a tenth of the cells fit into it. The picture is still 10 cm wide, so each of them looks ten times as long: 5 cm instead of 5 mm. This is what enlarging means. You always see less, but larger.",
      "On the left is the round view, and under it stands how wide it is in life. On the right is a ladder of sizes, with a red ring at the width of your view. The three bars show what the eye, a light microscope and electrons can see.",
      output="across", frm=6, to=9, set={"what": 0, "screen": 10}, question="Make the view **0.1 mm** (100 µm) wide. What happens to the number of cells that lie side by side across it?", caption="Ten times narrower: how many cells are left?"),
  inv=INV("Cut cells out of paper, all to one scale: how do their sizes compare?",
      "The cell: real lengths of 2, 8, 20, 50, 60 and 100 µm", "Length of the paper cell in millimetres",
      ["One scale for all: 2 mm for 1 µm", "The same ruler", "The longest side measured each time"],
      ["Use these six: a bacterium (2 µm), a red blood cell (8 µm), a liver cell (20 µm), a leaf cell (50 µm), a cheek cell (60 µm) and a large plant cell (100 µm).", "Work out how long each has to be on paper. The scale is 2 mm for 1 µm.", "Draw each cell in its own shape and cut it out. Draw the nucleus where there is one. Leave the bacterium without.", "Mix them up. Then measure the longest side of each, to the millimetre, and write it beside its real length.", "Plot the length on paper against the real length. Lay the bacterium on the cheek cell: how many would fit across it?", "If your school has a microscope, look at onion skin and at cells from your own cheek. Compare their shapes with your paper cells."],
      "Cut with round-ended scissors and keep your fingers behind the blades. Use a cotton bud for cheek cells, only your own, and throw it away at once.",
      [("Real length", "µm"), ("On paper", "mm")],
      "Do your points lie on a straight line through zero? If one doesn't, was it worked out or cut out wrongly? What surprises you when all six lie side by side?"),
  sample=[[2, 4], [8, 17], [20, 40], [50, 99], [60, 121], [100, 200]],
  vocab=[("Cell", "The smallest piece of a living thing that is alive by itself."), ("Cell theory", "All living things are made of cells, the cell is the unit of life, and cells come only from cells."), ("Prokaryotic", "Without a nucleus: the cells of bacteria."), ("Eukaryotic", "With a nucleus: the cells of plants, animals, fungi and Amoeba."),
         ("Nucleoid", "The place in a bacterium where its DNA lies."), ("Unicellular", "Made of one single cell."), ("Tissue", "Many cells of one kind with one job."), ("Micrometre (µm)", "A thousandth of a millimetre.")],
  judge=J("A newborn elephant weighs 100 kg. A grown one weighs 4000 kg. Where does the difference come from?",
      "Aman: “Its cells grow with it. In a grown elephant each cell is about forty times as large as in a baby.”",
      "Zoya: “Its cells divide. A grown elephant has about forty times as many cells, and they are as small as before.”",
      "b", "Zoya is right. Cells grow a little and then divide. A cell can't become much larger, because food and oxygen would take too long to reach its middle. So large animals have more cells, not larger ones."),
  puzzle=("Every cell comes from another cell. That one came from an earlier cell, and so on, back and back. But the Earth was once too hot for any life. So where did the first cell come from? What would it have needed, and where would you look for traces?",
      "Nobody knows for certain. The simplest thing that deserves the name of a cell needs a skin that keeps inside and outside apart, a plan that can be copied, and a source of energy. Fat molecules in water close up into tiny bags by themselves, so a skin is the easiest part. Some scientists look in the deep sea. Others look at hot springs, where pools fill and dry out again and again. In the Puga Valley in Ladakh water comes out of the ground almost boiling. Researchers from Lucknow found that minerals settle there so fast that they could wrap up and protect delicate molecules. The oldest traces of life are about 3.5 thousand million years old. Since that time, as far as we know, Virchow has been right every single time."),
  toolkit=("Units and conversions", "Write all lengths in **one unit** before you compare them. From millimetres to micrometres multiply by 1000, and from micrometres to nanometres by 1000 again. Going the other way, divide. Then ask whether the answer makes sense: a plant or animal cell is 10 to 100 µm, a bacterium about 2 µm. A cell of 0.05 µm or of 5000 µm means that a unit went wrong."),
  additional=[ADD("How do you know that something is alive?", "IGCSE 1.1; ICSE 9 Basic Biology",
      "Living things do seven things. They **move**, at least a part of themselves. They set energy free from food: **respiration**. They notice changes around them and react: **sensitivity**. They **grow**. They **reproduce**. They get rid of the waste of their own reactions: **excretion**. And they take in food or make it: **nutrition**.\n\nA car moves, burns fuel and gives off waste. But it doesn't grow, and it makes no small cars. A living thing does all seven at some time of its life, though not always at once. A mango tree moves as well: its leaves turn to the light. A dry seed seems to do nothing, yet it respires, very slowly, and waits.",
      problems=[
        C(1, "o4", "A candle flame takes in oxygen, gives off gases, grows and can light another candle. Why isn't it alive?", [("It doesn't move by itself", "It flickers, and it can spread."), ("*It isn't made of cells, and can't feel anything", "Yes: some signs fit, but not all seven."), ("It gives off light, and living things don't", "Fireflies do."), ("It needs oxygen, and living things don't", "Most living things need it.")],
          ["Which signs of life does a flame show?", "It grows, and it gives off waste.", "Which are missing?", "It has no cells, doesn't feel anything and doesn't look after itself."], "A living thing is made of cells and shows all seven signs."),
        C(2, "o4", "A plant on a window sill bends towards the light within a few days. Which sign of life is this above all?", [("Excretion", "That means getting rid of waste."), ("Nutrition", "Light helps it to make food. But what is the bending itself?"), ("Reproduction", "No new plants are made."), ("*Sensitivity", "Yes: it notices where the light comes from, and reacts.")],
          ["What does the plant notice?", "From which side the light comes.", "And what does it do?", "It bends. To notice and to react is sensitivity."], "To notice a change and react to it is sensitivity.")])])

set_topics(C1, {"o1": "bio.cell-theory", "o2": "bio.cell-types", "o3": "bio.cell-types", "o4": "bio.cell-theory"})
