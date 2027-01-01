"""Grade 9 Biology, C15 Bacteria, protists, fungi and viruses (NCERT Class 9 Ch 12, CBSE experiment 8; ICSE 5 Bacteria and Fungi; IGCSE 1.3, 1.4).
Two concepts: bacteria, protists and viruses; fungi and lichens.
Facts: cyanobacteria and floating protists make about half of the oxygen that is set free each year; Prochlorococcus was found in 1986, about 100,000 in a
millilitre of sea water; blue-green bacteria filled the air with oxygen from about 2.4 billion years ago; a cow's 10 kg of dung a day give about 0.4 cubic metres
of biogas; the honey fungus of Oregon covers 9.6 square kilometres. Written with NCERT's Chapter 12 (Exploration, 2026-27) at hand."""
from lib import *
from draw import P, ar, box, circ, dim, dot, gl, ic, ln, set_topics, sw, tx
from bio import *
from life import *

ALLBAD = "Bacteria and fungi are all harmful."
VIRUS = "A virus is a very small bacterium."
ROOTS = "The threads under a mushroom are its roots."

# ---------- pictures ----------
def shapes():
    it = [*rod(48, 96, 1.25, 12), *rod(64, 70, 1.25, -18), *balls(154, 94, 1.1, 5), *balls(150, 70, 1.1, 4), *spiral(252, 92, 1.1), *spiral(250, 68, 1.0, 8), *chain(352, 92, 1.0, 7), *chain(350, 68, 1.0, 6, -6)]
    it += [tx(t, x, 34) for t, x in (('rods', 54), ('balls', 152), ('spirals', 251), ('green chains', 351))] + [tx(t, x, 18, 1) for t, x in (('curd, soil, gut', 54), ('skin, throat', 152), ('water, mud', 248), ('pond, sea, field', 352))]
    return P(124, it + [tx('about 2 µm', 54, 2, 4)], "Four shapes of bacteria. Rods live in curd, in the soil and in the gut. Balls in chains live on the skin and in the throat. Spirals live in water and mud. Green chains of cells live in ponds, in the sea and in rice fields, and make oxygen.", W=412)
SHAPES_ = shapes()
def three(words=True):
    it = [*amoeba(60, 84, 1.15), *slipper(200, 84, 1.25), *euglena(326, 84, 1.05)]
    s1, s2, s3 = amo_spots(60, 84, 1.15), slip_spots(200, 84, 1.25), eug_spots(326, 84, 1.05)
    it += [*name('false foot', 54, 142, s1['foot']), *name('food', 104, 40, s1['food']), *name('hairs', 160, 128, s2['cilia']), *name('mouth', 174, 42, s2['mouth']), *name('pump', 228, 42, s2['pump']), *name('eyespot', 330, 128, s3['eyespot']), *name('whip', 394, 116, s3['whip']), *name('green bodies', 326, 42, s3['green'])]
    it += [tx(a, x, 16) for a, x in (('amoeba', 60), ('paramecium', 200), ('euglena', 330))] + [tx(b, x, 0, 1) for b, x in (('flows round its food', 60), ('swims with hairs', 200), ('makes sugar, or eats', 330))]
    return P(156, it, "Three protists. The amoeba stretches out a false foot and has food inside it. The paramecium is covered with hairs and has a mouth groove and two pumps that throw out water. The euglena has green bodies, a red eyespot and a whip.", W=416)
PROT = three()
L_SLIP = P(150, thin(slipper(170, 78, 2.3)), "A paramecium, enlarged, with numbered places.", W=340)
ls = slip_spots(170, 78, 2.3)
SP = [('hairs', (96, 138), ls['cilia'], 'the many short lines round the edge', 'They beat like oars.', ['cilia', 'hair', 'cilium']), ('nucleus', (196, 138), ls['nucleus'], 'the large violet oval in the middle', 'It holds the DNA.', []), ('pump', (290, 128), ls['pump'], 'the pale blue star near one end', 'It throws out the water that creeps in.', ['contractile vacuole', 'vacuole', 'water pump']), ('mouth groove', (128, 12), ls['mouth'], 'the dent in its side', 'Here the hairs sweep bacteria in.', ['mouth', 'groove', 'oral groove'])]
L_EUG = P(130, thin(euglena(150, 62, 2.2)), "A euglena, enlarged, with numbered places.", W=340)
le = eug_spots(150, 62, 2.2)
EP = [('whip', (298, 112), le['whip'], 'the long wavy line at the front', 'It pulls the cell through the water.', ['flagellum', 'tail']), ('eyespot', (222, 116), le['eyespot'], 'the small red spot', 'It tells light from dark.', ['eye spot', 'eye']), ('chloroplast', (124, 116), le['green'], 'one of the green ovals', 'Here sugar is made in the light.', ['chloroplasts', 'green body', 'green bodies']), ('nucleus', (158, 12), le['nucleus'], 'the violet oval in the middle', 'It holds the DNA.', [])]
def fungus():
    it = [sw(4, 0, 300, 66, '#d9b98f'), *mushroom(92, 66, 1.05), *mushroom(168, 66, .6), *[L(p, 0, 0, 0, 1, '#f6efdc', 2) for p in ([(40, 46), (20, 30), (6, 26)], [(92, 62), (130, 40), (168, 62)], [(150, 48), (190, 34), (236, 40), (286, 24)], [(112, 26), (160, 18), (214, 20)], [(190, 34), (206, 14)], [(236, 40), (252, 52), (280, 50)])]]
    it += [*name('cap', 196, 138, (118, 132), 'start'), *name('gills: spores fall from here', 196, 116, (112, 112), 'start'), *name('stalk', 30, 92, (86, 88), 'end'), *name('threads in the soil', 222, 84, (232, 40), 'start')]
    return P(154, it, "Two mushrooms on the soil. Each has a cap, gills under it from which spores fall, and a stalk. In the soil below, pale threads run in all directions and join the two mushrooms.", W=352)
FUNG = fungus()
def lichen_cut():
    it = [*lichen(48, 78, 1.15), tx('on a stone', 48, 32), ln([[84, 90], [122, 134]], 4, 1.5), ln([[84, 74], [122, 36]], 4, 1.5), box(122, 32, 130, 104, 4, False)]
    q = lambda pts: [(a - 44, b) for a, b in pts]
    it += [L(q(p), 0, 0, 0, 1, '#b9a88a', 4) for p in ([(170, 127), (200, 129), (232, 125), (262, 129), (292, 126)], [(170, 119), (206, 120), (240, 117), (292, 119)], [(172, 110), (210, 92), (236, 104), (290, 86)], [(174, 96), (196, 76), (222, 84), (252, 66), (290, 72)], [(178, 78), (196, 56), (214, 40)], [(224, 84), (232, 58), (226, 38)], [(254, 66), (270, 50), (262, 38)], [(290, 72), (280, 54), (288, 38)], [(200, 108), (224, 92), (250, 94)])]
    it += [blob(oval(x - 44, y, 6, 5.6, 0, 8), CHL, CHLE, 1.5) for x, y in ((184, 102), (200, 100), (218, 103), (232, 96), (248, 102), (264, 96), (280, 98), (194, 90), (212, 86), (240, 86), (258, 86), (274, 86))]
    it += [*name('green cells:', 264, 104, (242, 98), 'start'), tx('make sugar', 264, 88, None, 'start'), *name('fungus:', 264, 62, (244, 60), 'start'), tx('holds water', 264, 46, None, 'start')]
    return P(146, it, "On the left a leafy grey-green lichen grows on a stone. On the right a slice of it under the microscope: pale threads of a fungus, and between them a layer of green cells that make sugar.", W=346)
LICH = lichen_cut()
def virus_fig():
    it = [blob(roundbox(8, 54, 190, 74, 34), '#eef2f7', '#5f7390', 3), blob([(44, 92), (62, 106), (80, 82), (102, 108), (122, 80), (144, 104), (162, 88)], edge=NUCE, w=3, open=True), dim(8, 38, 198, 38, 'a bacterium: 2000 nm', 0, -15), *phage(66, 136, .32), *phage(146, 136, .32), ln([[154, 150], [232, 150]], 4, 1.4), ln([[154, 134], [232, 44]], 4, 1.4)]
    it += [*phage(276, 88, 1.7), *name('DNA', 322, 148, (283, 138), 'start'), *name('coat of protein', 232, 182, (266, 155)), *name('legs', 326, 78, (304, 62), 'start'), tx('a virus: 200 nm', 276, 22)]
    return P(194, it, "A large rod-shaped bacterium, 2000 nanometres long, with two tiny viruses sitting on it. One virus is drawn large beside it: a head of protein with DNA inside, a tail, and thin legs. It is 200 nanometres long.", W=362)
VIR = virus_fig()

C15 = pack2("C15", year="bio-g9", sim="pond", covers=["bio.microbes", "bio.fungi"], prereq=["bio.naming", "bio.cell-types"], focus="the living things that nobody sees and nobody could do without",
  outcomes=["I can tell bacteria, protists and fungi apart, and give examples of each.",
            "I can explain how viruses multiply, and why they fit into none of the five kingdoms.",
            "I can describe how a fungus feeds and spreads, and what a lichen is.",
            "I can say what microbes do in nature and for us, and work with their numbers and sizes."],
  hook="Take a deep breath, and then another one. The oxygen in one of these two breaths came from trees, grass and crops. The oxygen in the other one was made by no plant at all. Nobody noticed the living things that make it until a few decades ago, although a single drop of sea water holds thousands of them. Who are they?",
  reveal="About half of all the oxygen that is set free each year comes from the sea. There tiny green bacteria and green protists float in the light. The most common of them, a bacterium called *Prochlorococcus*, was discovered only in 1986, because it is less than a thousandth of a millimetre long. Such bacteria were also the first to fill the air with oxygen, more than two billion years ago. Without them there would be no animals, and no you. This week you meet three kingdoms that hardly anybody looks at, and something that belongs to no kingdom.",
  core="**Monera** are single cells without a nucleus: the bacteria. **Protista** are single cells with a nucleus, and each of them does everything by itself. **Fungi** have walls of chitin. They grow through their food, digest it outside their body and soak it up. Most of these three clean up, feed plants or make oxygen, and only a few cause diseases. **Viruses** have no cells at all. They can multiply only inside the cells of others, so they belong to none of the five kingdoms.",
  chapter=[
    SEC("Monera: small, old and everywhere",
        "Bacteria are about 2 µm long. They have a wall but no nucleus, and they split in two. They live in hot springs, in ice, in your gut and in every crumb of soil. Most of them help. Some turn dead leaves, dung and dead animals back into minerals that plants can use. Some live in the roots of beans and dals and make fertiliser out of air. Others make curd from milk, or biogas from dung. The **blue-green bacteria** have chlorophyll and make oxygen. Only a few bacteria make us ill, among them those of cholera, typhoid and tuberculosis.",
        figure=SHAPES_),
    SEC("Protista: one cell does it all",
        "A protist is a single cell, but it has a nucleus and is often a hundred times as long as a bacterium. It has no mouth, legs or stomach, and yet it eats, moves and digests. An **amoeba** flows round its food. A **paramecium** is covered with fine hairs, which row it along and sweep bacteria into a groove. Because water keeps creeping into the cell, two small pumps throw it out again. A **euglena** swims with a whip and makes sugar in the light; in the dark it takes in food. So plant or animal is the wrong question here. Other protists are glassy green **diatoms**, and the parasite that causes malaria.",
        figure=PROT),
    SEC("Fungi: first digest, then soak up",
        "What we call a mushroom is only the part that makes spores. The fungus itself is a net of fine **threads** in the soil or in wood. Its cells have walls of **chitin**. A fungus can't make food and has no mouth. It lets juices flow out that break its food down outside, and then it soaks up the soup. So fungi and bacteria clear away whatever has died. Moulds and mushrooms have threads; yeast is a single cell. Many fungi live on the roots of trees, bring them water and get sugar in return. One mould gave us penicillin, the first antibiotic. Others spoil bread, attack wheat, or cause ringworm on the skin.",
        figure=FUNG),
    SEC("Lichens: two in one",
        "The grey and orange crusts on rocks and old walls are neither moss nor mould. A **lichen** is a fungus that houses green cells: algae or blue-green bacteria. The green cells make sugar for both, and the fungus holds water and clings to the stone. Together they can live where neither could live alone, on bare rock. They soak up everything from the rain, the good and the bad. That is why most of them die in dirty air, and their number tells how clean the air of a town is. One kind is in your kitchen: the spice *dagad phool* in a biryani is a lichen.",
        figure=LICH),
    SEC("Viruses: outside all kingdoms",
        "A **virus** is a piece of DNA or RNA in a coat of protein. That is all. It is ten to a hundred times smaller than a bacterium. It doesn't feed, breathe or grow. On a door handle it is as lifeless as a grain of dust. But when it gets into a fitting cell, the cell reads the foreign genes as if they were its own and builds hundreds of new viruses. Then it often dies. Influenza, dengue and measles come from viruses. Antibiotics don't help against them, because there is no cell to attack; a vaccine can. Since all five kingdoms are made of cells, a virus has no place in them.",
        figure=VIR)],
  points=["Monera: one cell, no nucleus. Protista: one cell with a nucleus. Fungi: threads (or yeast), walls of chitin, they soak up food.",
          "Bacteria and fungi return dead things to the soil. Without them life would run out of minerals.",
          "Lichen = fungus + green cells. Few lichens: dirty air.",
          "A virus has genes and a coat, but no cell. It is copied by the cells of others.",
          "Antibiotics act on bacteria, not on viruses."],
  eqs=[("\\text{real size} = \\frac{\\text{size in the picture}}{\\text{magnification}}", ""),
       ("1\\ \\text{mm} = 1000\\ \\mu\\text{m} = 1\\,000\\,000\\ \\text{nm}", "")],
  mis=[(ALLBAD, "Only a small share of them makes anybody ill. Without bacteria and fungi dead leaves would pile up, the soil would run out of minerals, and there would be no curd, bread or penicillin."),
       (VIRUS, "A bacterium is a whole living cell. A virus has no cell, doesn't feed and can't split. This is why antibiotics stop a bacterium but not a virus."),
       (ROOTS, "The threads are the fungus itself. They were there long before the mushroom, and they digest and soak up food. Roots take up only water and minerals.")],
  worked=[
    WX("Four unknowns under the microscope", "Name the group: P, 2 µm long, a wall, no nucleus. Q, 150 µm, one cell with a nucleus, covered with hairs. R, long branching threads with nuclei, no green, on old bread. T, 0.1 µm, genes in a coat, does nothing until it meets a cell.",
       [STEP("plan", "First: is it a cell at all? Then the nucleus, the number of cells and the food."),
        STEP("solve", "P: a cell without a nucleus: **Monera**, a bacterium."),
        STEP("solve", "Q: one cell with a nucleus: **Protista**. With its hairs it is a paramecium."),
        STEP("solve", "R: threads with nuclei, no green, soaks up bread: **Fungi**, a mould."),
        STEP("solve", "T: no cell: a **virus**, in none of the kingdoms."),
        STEP("check", "The sizes fit: a virus is smaller than a bacterium, and a bacterium is smaller than a protist.")],
       "P Monera, Q Protista, R Fungi, T a virus"),
    WX("Curd overnight", "A spoonful of curd brings 2 million bacteria into each millilitre of warm milk. They double every 45 minutes. How many are there in a millilitre after 6 hours? Why does it take all day in a cold kitchen?",
       [STEP("plan", "Number of doublings = time ÷ time for one doubling. Then multiply by 2 that many times."),
        STEP("solve", "$6 \\times 60 \\div 45 = 8$ doublings."),
        STEP("solve", "$2 \\times 2^8 = 2 \\times 256 = 512$ million in a millilitre."),
        STEP("solve", "In the cold each doubling takes two or three times as long, so the milk needs two or three times as long as well."),
        STEP("check", "The acid they make thickens the milk. It also keeps other bacteria out, and so curd keeps longer than milk.")],
       "512 million in each millilitre", slip="Multiplying by 8 instead of by $2^8$.",
       figure=PLOT((0, 6, "time (h)", 1), (0, 600, "million in 1 mL", 100), [dict(line=[[0, 2], [1.5, 8], [3, 32], [3.75, 64], [4.5, 128], [5.25, 256], [6, 512]], c=2, w=2.6, smooth=True), dict(points=[[0, 2], [1.5, 8], [3, 32], [3.75, 64], [4.5, 128], [5.25, 256], [6, 512]], c=2)], "Bacteria in the milk against time. The number starts at 2 million and stays low for three hours. Then it climbs more and more steeply to 512 million after 6 hours.", w=340, h=220)),
    WX("How small is small?", "On a picture taken with an electron microscope at 50,000×, a bacterium is 100 mm long and a virus 5 mm. Work out both real lengths in nanometres. How many such viruses would fit side by side along the bacterium?",
       [STEP("plan", "Real size = size in the picture ÷ magnification. Then change mm into nm."),
        STEP("solve", "Bacterium: $100 \\div 50\\,000 = 0.002$ mm = 2000 nm."),
        STEP("solve", "Virus: $5 \\div 50\\,000 = 0.0001$ mm = 100 nm."),
        STEP("solve", "$2000 \\div 100 = 20$ viruses side by side."),
        STEP("check", "You can also divide the two lengths in the picture: $100 \\div 5 = 20$. Good.")],
       "2000 nm and 100 nm; 20 viruses"),
    WX("Lichens as a measuring instrument", "Students count the kinds of lichen on ten tree trunks at each place: 1 kind beside the main road, 3 kinds 500 m away, 5 kinds 1000 m away and 7 kinds 1500 m away. How many more kinds come with every 500 m? What does it mean?",
       [STEP("plan", "Compare the numbers from place to place."),
        STEP("solve", "1, 3, 5, 7: each 500 m bring 2 more kinds."),
        STEP("solve", "Exhaust gases are strongest at the road. Lichens soak them up, and only the toughest kind survives there."),
        STEP("solve", "So the number of kinds shows how clean the air is, without any instrument."),
        STEP("check", "The trees should be of the same kind and the same age, or the bark might make the difference.")],
       "2 more kinds for every 500 m: the air gets cleaner",
       your_turn=(1, N(1, "o4", "In another town it is 2 kinds at the road, 5 kinds at 400 m and 8 kinds at 800 m. How many kinds would you expect at 1200 m?", 11, "", "8+3",
           ["How many are added from place to place?", "3 each time.", "Add 3 to the last number.", "11."], "$8 + 3 = 11$ kinds.")))],
  problems=[
    # ---- Day 1: bacteria and protists ----
    D(1, C(1, "o1", "Which of these is a living thing **without** a nucleus in its cells?", [("The yeast in bread dough", "Yeast has a nucleus. It is a fungus."), ("The amoeba in a pond", "It has a nucleus. It is a protist."), ("*The bacterium in curd", "Yes: Monera have no nucleus."), ("The mould on a lemon", "It has many nuclei. It is a fungus.")],
      ["Which kingdom has no nucleus?", "Monera.", "Who belongs to it?", "The bacteria."], "Bacteria have no nucleus.")),
    D(1, LABEL(1, "o1", "A paramecium from a pond. Name the numbered parts.", L_SLIP, SP,
      ["What stands all round the cell?", "Hairs. What lies large in the middle?", "The nucleus. What looks like a star?", "1 hairs, 2 nucleus, 3 pump, 4 mouth groove."], "1 hairs, 2 nucleus, 3 pump, 4 mouth groove.", extra=["whip"])),
    D(1, N(1, "o4", "On a photo at 400×, a paramecium is 60 mm long. How long is it really, in micrometres?", 150, "µm", "60/400*1000",
      ["Real size = size in the picture ÷ magnification.", "$60 \\div 400 = 0.15$ mm.", "1 mm = 1000 µm.", "150 µm."], "$60 \\div 400 = 0.15$ mm = 150 µm.")),
    D(1, S(2, "o1", "Nila writes about bacteria. Which line is wrong?", ["They have a wall, but no nucleus.", "Some can make sugar with sunlight.", "They multiply by splitting in two.", "Nearly all of them make people ill."], 3, "Only a small share causes diseases. Most live without us, or are of use to us.",
      ["Which bacteria do you eat with pleasure?", "Those in curd.", "And what do most bacteria in the soil do?", "They clear up. So line 4 is wrong."], "Line 4: most bacteria are harmless or useful.")),
    D(1, C(2, "o4", "After the rice harvest a farmer grows moong on the same field. The next rice then needs less fertiliser. Why?", [("Moong keeps the birds away from the field", "Birds don't change the fertiliser."), ("*Bacteria in its roots make fertiliser from air", "Yes: they live in small knobs on the roots."), ("Moong takes no minerals from the soil", "It takes some, like every plant."), ("The leaves of moong kill all the bacteria", "Then the soil would become poorer.")],
      ["What do the roots of dals have that rice doesn't?", "Small knobs.", "Who lives in them?", "Bacteria that turn nitrogen of the air into something plants can use."], "The bacteria in the knobs turn nitrogen from the air into fertiliser.")),
    D(1, X(3, "o4", "Imagine that all bacteria and fungi vanish tomorrow morning. Describe what would change in a forest within a year, and in your kitchen. Would life be better?",
      "In the forest the leaves would fall and stay as they are. Dead trees and animals would lie there and wouldn't rot. So the minerals in them wouldn't get back into the soil. After some time the plants would run short of them, and then the animals would run short of food. Trees would also miss the fungi on their roots and the bacteria that make fertiliser from air. In the kitchen nothing would go bad any more, but there would be no curd, no idli, no bread and no cheese. There would be fewer diseases at first, but cows could no longer digest grass, because bacteria in their stomach do it for them. In the end life would be much worse, and perhaps impossible.",
      ["Dead things don't rot and pile up.", "Minerals don't get back to the plants, so food runs short.", "Kitchen: nothing spoils, but no curd, bread or idli.", "Weighs both sides: fewer diseases, but life on the whole would suffer."],
      ["What happens to a dead leaf today?", "It rots. Who does this?", "Bacteria and fungi. What do plants get from it?", "Minerals. What would they do without them?"],
      "Nothing would rot, minerals would stay locked up, and plants would starve. That is worth more than food that never spoils.")),
    D(1, N(3, "o4", "A family has 5 cows. Each gives 10 kg of dung a day, and bacteria make 0.04 cubic metres of biogas from each kilogram. The stove burns 0.25 cubic metres an hour. For how many hours a day can the family cook?", 8, "h", "5*10*0.04/0.25",
      ["How much dung is there in a day?", "50 kg.", "$50 \\times 0.04 = 2$ cubic metres of gas.", "$2 \\div 0.25 = 8$ hours."], "$5 \\times 10 \\times 0.04 = 2$ cubic metres, and $2 \\div 0.25 = 8$ h. What is left over is good fertiliser."), ch=True),
    # ---- Day 2: fungi, lichens, viruses ----
    D(2, C(1, "o3", "How does a mould eat bread?", [("It bites off small crumbs and swallows them", "It has no mouth."), ("*It digests the bread outside and soaks it up", "Yes: with juices from its threads."), ("It makes its own food from light", "It has no chlorophyll."), ("It needs no food, only water", "Without food it couldn't grow.")],
      ["Has a mould a mouth or a stomach?", "No.", "What flows out of its threads?", "Juices that break the bread down. What comes next?"], "Juices out, then the digested food is soaked up.")),
    D(2, LABEL(2, "o1", "A euglena. Name the numbered parts.", L_EUG, EP,
      ["What pulls it along?", "The whip at its front.", "What is red, and what is green?", "1 whip, 2 eyespot, 3 chloroplast, 4 nucleus."], "1 whip, 2 eyespot, 3 chloroplast, 4 nucleus.", extra=["pump"])),
    D(2, O(2, "o2", "A virus attacks a bacterium. Put the steps in order.", ["The virus lands on the cell", "Its DNA gets into the cell", "The cell builds new DNA and new coats", "The parts join to form new viruses", "The cell bursts, and the viruses get out"],
      ["What must come first?", "It has to touch the cell.", "What gets in?", "Only the DNA. Who does the work then?"], "Landing, DNA in, copying, building, bursting.")),
    D(2, C(2, "o2", "Which fact alone is enough to keep viruses out of all five kingdoms?", [("They make people ill", "Some bacteria and fungi do so, too."), ("They can't be seen with a light microscope", "Size doesn't decide about a kingdom."), ("*They aren't made of cells", "Yes: all five kingdoms are made of cells."), ("They contain DNA or RNA", "That is what they share with living things.")],
      ["What do a bacterium, a mould, a fern and a tiger have in common?", "They are made of cells.", "And a virus?", "It has genes and a coat, but no cell."], "No cell, so no kingdom.")),
    D(2, N(2, "o3", "A fungus grows outwards in all directions by 2.5 mm a day. It started in the middle of a log that is 60 cm long. After how many days has it reached both ends?", 120, "", "300/2.5",
      ["How far is it from the middle to an end?", "30 cm = 300 mm.", "Divide by the growth in a day.", "$300 \\div 2.5 = 120$ days."], "$300 \\div 2.5 = 120$ days. It grows to both sides at the same time.")),
    ADV(2, X(3, "o2", "Is a virus alive? Collect the arguments for both sides, and then give your own judgement with a reason.",
      "For: a virus has genes of DNA or RNA, as all living things have. It makes more of its kind, and its genes change as time goes by, so that it can adapt. Against: it has no cell. It doesn't feed, breathe, grow or answer to anything. It can't multiply by itself. It needs the machines of a living cell, which do all the work for it. Outside a cell it just lies there. I think it stands on the border. If life begins with the cell, a virus isn't alive. It is more like a recipe that gets copied when it falls into the right kitchen. But it can't be understood without living things either.",
      ["For: genes, more of its kind, it changes.", "Against: no cell, no feeding, breathing or growing.", "It multiplies only with the help of a cell.", "Gives a judgement that fits the reasons."],
      ["What do all living things do?", "Feed, breathe, grow, multiply, answer to their surroundings.", "Which of these does a virus do?", "Only one, and that only with help. So where would you draw the line?"],
      "Genes and copies speak for life. No cell, no feeding, no growth of its own speak against it. It stands on the border.")),
    D(2, C(3, "o2", "Ria has influenza. Her uncle wants to give her the antibiotic left over from his own illness. Why is this a bad idea?", [("Antibiotics only work in adults, not in young people", "Doctors give them to children as well, in the right dose."), ("*Flu is a virus; it would only breed tougher bacteria", "Yes: it doesn't help, and harms all of us later."), ("Antibiotics only work on fungi", "They were made by a fungus, and they act on bacteria."), ("She would have to take it twice a day", "How often isn't the problem.")],
      ["What causes influenza?", "A virus.", "What does an antibiotic attack?", "Bacteria. What happens to the bacteria in her body that survive it?"], "It can't touch the virus. And the bacteria that survive it pass on their resistance. Only a doctor decides about antibiotics."), ch=True),
    # ---- Day 3: the model ----
    MODEL(N(1, "o4", "Take pond water with **4 g** of hay. On which day are there the most bacteria?", 3, "", "3",
      ["Set the hay to 4 g and the day to 0.", "Move on day by day and read the bacteria.", "Day 2: 17.7, day 3: 19.9, day 4: 19.5 million.", "Day 3."], "On day 3: nearly 20 million in each millilitre.", tol=0.01)),
    MODEL(C(2, "o4", "Let the jar be boiled and closed, and go through all the days. What do you see?", [("Bacteria come, but no paramecia", "Look at the number of bacteria."), ("Everything happens, only later", "Go on to day 14."), ("*Nothing: no living thing appears", "Yes: living things come only from living things."), ("Only the hay turns into paramecia", "Hay never turns into an animal.")],
      ["What did boiling do?", "It killed all that lived in the jar.", "Could anything get in later?", "No, the jar is closed. So what can grow?"], "Nothing appears. The small creatures were in the water and on the hay, or came from the air.")),
    D(3, N(2, "o4", "Use 4 g of hay. How many **times** as many paramecia are there on day 8 as on day 5?", 10.4, "", "437/42",
      ["Read the number on day 5.", "42.", "And on day 8?", "437. $437 \\div 42 \\approx 10$."], "$437 \\div 42 \\approx 10$ times as many, in only three days.", tol=0.08), usesModel=True),
    D(3, C(2, "o4", "The graph shows the jar for two weeks. Why does the curve of the paramecia rise **after** that of the bacteria?", [("Paramecia are heavier and sink to the bottom", "Weight has nothing to do with it."), ("*They can only multiply when there are bacteria to eat", "Yes: first the food, then those that eat it."), ("Paramecia grow out of old bacteria", "No living thing turns into another kind."), ("Bacteria wake the paramecia up", "They were awake from the start, but hungry.")],
      ["What do paramecia eat?", "Bacteria.", "Who has to be there first?", "The food."], "Those that are eaten come first, those that eat them follow."), figure=PLOT((0, 14, "day", 2), (0, 100, "% of its highest number", 20), [dict(line=[[0, 0], [1, 7], [1.5, 35], [2, 88], [3, 100], [4, 98], [5, 92], [6, 77], [7, 40], [7.5, 15], [8, 1], [9, 0], [14, 0]], c=1, w=2.6, smooth=True), dict(line=[[0, 0], [3, 1], [4, 4], [5, 10], [6, 26], [7, 64], [8, 100], [9, 90], [10, 79], [12, 62], [14, 49]], c=2, w=2.6, smooth=True), dict(text="bacteria", at=[3.2, 72], c=1), dict(text="paramecia", at=[11, 84], c=2)], "Bacteria and paramecia in the jar, each in per cent of its highest number. The bacteria rise to their highest number on day 3 and fall to nearly nothing by day 8. The paramecia rise from day 4 on, reach their highest number on day 8 and then fall slowly.", w=350, h=230)),
    D(3, K(2, "o4", "Which graph shows the number of **bacteria** in the jar over two weeks?", "number of bacteria (up) against time (across)", ["hump", "rising-line", "falling-curve", "flat"], "hump",
      "Yes: they multiply, and then they are eaten.", {"rising-line": "Then they would go on growing for ever. But the hay runs out, and somebody eats them.", "falling-curve": "At first there are hardly any. They have to multiply first.", "flat": "With so much food their number doesn't stay the same."},
      ["How many are there on day 0?", "Hardly any.", "On day 3, and on day 9?", "Very many, and hardly any. So the curve goes up and comes down again."], "Up and down again: a hump.")),
    ADV(3, N(3, "o4", "On day 3 there are $2 \\times 10^7$ bacteria in each millilitre. Each weighs $1 \\times 10^{-12}$ g. How many **milligrams** do all the bacteria in a jar of 250 mL weigh?", 5, "mg", "2e7*250*1e-12*1000",
      ["How many bacteria are in the jar?", "$2 \\times 10^7 \\times 250 = 5 \\times 10^9$.", "Times the mass of one: $5 \\times 10^{-3}$ g.", "0.005 g = 5 mg."], "$5 \\times 10^9 \\times 10^{-12}\\,\\text{g} = 0.005$ g = 5 mg: five thousand million living things, as heavy as a few grains of sugar.")),
    D(3, X(3, "o4", "Use the model to tell the story of the jar with 4 g of hay in four sentences or more. Then say what would change with 8 g of hay, and what would happen if somebody put in a water flea that eats paramecia.",
      "At first the water is nearly empty, and the hay lies in it. Bacteria eat what comes out of the hay and multiply until day 3, when there are 20 million in a millilitre. Then their food runs out, and the few paramecia find a full table. They double every day, and by day 8 there are more than 400 in a millilitre, and the bacteria are nearly gone. Now the paramecia go hungry themselves, and their number falls. With 8 g of hay there would be about twice as many bacteria and then twice as many paramecia, nearly at the same time. A water flea would eat paramecia, so fewer would be left, and the bacteria would be eaten more slowly. Each one depends on the one it eats.",
      ["Order: bacteria first, then paramecia.", "Says why the bacteria fall: food used up, and they are eaten.", "With 8 g about twice as many of both.", "Water flea: fewer paramecia, so more bacteria are left."],
      ["Who eats the hay, and who eats them?", "Bacteria, and then paramecia.", "Read the highest numbers for 4 g and 8 g.", "20 and 40 million; 440 and 900. What happens if somebody eats the paramecia?"],
      "Hay feeds bacteria, bacteria feed paramecia, and each falls when its food is gone. Twice the hay: twice as many. A water flea helps the bacteria."), ch=True, usesModel=True),
    # ---- Day 4: the investigation ----
    D(4, DATA(2, "o3", "Use your own table. Plot the share of the bread that is covered against the spoons of water, and draw the best straight line. By how many **percentage points** does each further spoon raise it?", "slope", 0, 1, 12.3, "",
      ["Spoons of water go across, the covered share goes up.", "Draw a straight line through the middle of the points.", "Gradient = rise ÷ run.", "The gradient is {value} for each spoon."], "Each further spoon of water brings about {value} percentage points more mould.", tol=0.12)),
    D(4, C(2, "o3", "The slice without added water stays nearly clean. What does this tell you?", [("There were no spores at all on this slice of bread", "Spores land on every slice."), ("*The spores were there, but lacked water to grow", "Yes: water is what they lacked."), ("Dry bread kills all the spores", "Add water, and they will grow."), ("Mould lives on water and not on bread", "On a wet glass there is no mould either.")],
      ["Did all slices lie in the same air?", "Yes, so spores fell on all of them.", "What was different?", "Only the water."], "The spores wait until there is enough water.")),
    TOOL(C(2, "o3", "Why do the bags stay closed until they are thrown away?", [("So that the water can't get out and make the table wet", "That isn't the main reason."), ("So that the mould doesn't die of fresh air", "Mould likes fresh air."), ("*So that nobody breathes in millions of spores", "Yes: they can harm the lungs."), ("So that the bread can be eaten afterwards", "Never eat mouldy bread.")],
      ["What does mould send into the air?", "Spores.", "How many come from one slice?", "Millions. Who would breathe them in?"], "A closed bag keeps the spores away from your lungs.")),
    D(4, X(2, "o3", "People have kept food for thousands of years by drying it, salting it or boiling it and closing the jar. Explain for each of the three ways how it stops bacteria and moulds.",
      "Drying takes away the water. Without water the cells of bacteria and moulds can't work, and the spores only wait. Salting pulls the water out of their cells by osmosis, so they dry out although the food is wet. Boiling kills what is alive in the jar, and the closed lid keeps new spores and bacteria out. In all three cases they lack something they need, or they can't get in. But drying and salting don't kill every spore. So when dried food gets wet, it goes bad.",
      ["Drying: no water, no growth.", "Salt: pulls water out of their cells (osmosis).", "Boiling kills, and the lid keeps others out.", "Says that some spores survive drying, or that wet food spoils again."],
      ["What does every cell need in order to work?", "Water.", "What does salt do to cells?", "It pulls water out of them. And what does a closed lid do?"],
      "Drying and salt take their water. Boiling kills them, and the lid keeps new ones out.")),
    ADV(4, M("Students counted lichens on the trunks of old mango trees, at different distances from a brick kiln.",
      [C(2, "o3", "Which is the independent variable, the one they chose themselves?", [("*The distance from the kiln", "Yes."), ("The number of kinds of lichen", "This is what they counted."), ("The age of the trees", "They kept this the same."), ("The smoke of the kiln", "They didn't measure the smoke.")],
         ["What did they decide before they began?", "Where to look.", "What did they then count?", "The kinds. So what did they choose?"], "They chose the distances and counted the lichens."),
       N(3, "o3", "How many kinds more are there, on average, for each **kilometre** from 1 km to 4 km?", 3, "", "(11-2)/3",
         ["How many kinds more are there at 4 km than at 1 km?", "$11 - 2 = 9$.", "How many kilometres lie between them?", "3, so $9 \\div 3 = 3$."], "$(11 - 2) \\div 3 = 3$ kinds for each kilometre.")],
      table=TABLE(["Distance (km)", "Kinds of lichen", "Trunk covered (%)"], [["1", "2", "3"], ["2", "5", "14"], ["3", "8", "31"], ["4", "11", "45"]]))),
    D(4, E(1, "o4", "A teaspoon holds 5 mL of curd with about 500 million bacteria in each millilitre. Estimate how many bacteria that is, in thousand millions.", 2.5, "", 1.5, ["$5 \\times 500$ million.", "2500 million.", "1000 million are one thousand million.", "2.5."], "$5 \\times 500$ million = 2.5 thousand million. Good appetite: they are harmless.")),
    D(4, X(3, "o3", "A farmer finds fungus threads on the roots of his young mango trees and wants to kill them with a poison. His neighbour says: wait. Explain what the threads may be doing for the trees, what they get in return, and how the two could test who is right.",
      "Many fungi live together with the roots of trees. Their threads are much finer than root hairs and reach far into the soil, so they bring the tree water and minerals that it couldn't reach. In return the tree gives them sugar, which the fungus can't make. Both gain. But there are also fungi that kill roots. To find out, they could treat a few trees with the poison and leave a few others as they are, all of the same age, in the same soil and with the same water. After some months they compare height, leaves and roots. If the treated trees do worse, the fungus was a helper.",
      ["The fungus brings water and minerals.", "The tree gives sugar.", "Test: some trees with the poison, some without.", "All else the same: age, soil, water; compare the growth."],
      ["What can fine threads do better than a root?", "Get into tiny gaps and far away.", "What can't a fungus make?", "Sugar. And how would you compare trees with and without it?"],
      "The threads bring water and minerals and get sugar. A test with and without the poison, all else equal, decides."), ch=True)],
  exit=[
    C(1, "o1", "A single cell with a nucleus flows round its food. What is it?", [("A bacterium", "It has no nucleus."), ("*An amoeba", "Yes: a protist."), ("A yeast cell", "Yeast has a stiff wall and can't flow."), ("A virus", "A virus has no cell and doesn't eat.")],
      ["A nucleus and one cell: which kingdom?", "Protista, or yeast.", "Who can change shape?", "A cell without a stiff wall."], "An amoeba, a protist."),
    C(2, "o2", "Why can't viruses be grown in a dish with sugar and minerals, as bacteria can?", [("They need more sugar than others", "They need no sugar at all."), ("They are killed by minerals", "No."), ("*They multiply only inside living cells", "Yes: the cell does the work."), ("They need light", "They don't make food from light.")],
      ["Can a virus copy itself?", "No.", "Who does it for the virus?", "A living cell."], "Without a living cell nobody copies them."),
    C(2, "o3", "What does each partner give in a lichen?", [("*The green cells sugar, the fungus water and a hold", "Yes."), ("The fungus sugar, the green cells spores", "The fungus can't make sugar."), ("Both give sugar", "Only the green cells can."), ("Neither gives anything to the other", "They live on bare rock only because they help each other.")],
      ["Who can make sugar?", "The green cells.", "Who clings to the stone and holds water?", "The fungus."], "Sugar from the green cells, water and hold from the fungus."),
    N(2, "o4", "A virus is 100 nm across. How long would it be on a picture at 40,000×, in millimetres?", 4, "mm", "100e-6*40000",
      ["Size in the picture = real size × magnification.", "100 nm = 0.0001 mm.", "$0.0001 \\times 40\\,000$.", "4 mm."], "$0.0001 \\times 40\\,000 = 4$ mm."),
    X(2, "o1", "Yeast, a bacterium and a euglena are all single cells. Say for each of them to which kingdom it belongs, and why.",
      "The bacterium belongs to the Monera, because its cell has no nucleus. The euglena has a nucleus and is a single cell that swims and makes sugar or eats, so it belongs to the Protista. Yeast has a nucleus, too, but it has a wall of chitin and soaks up its food, as the moulds do. So it belongs to the Fungi although it is a single cell.",
      ["Bacterium: Monera, no nucleus.", "Euglena: Protista, one cell with a nucleus.", "Yeast: Fungi.", "Reason for yeast: wall of chitin, or soaks up food."],
      ["Which of them has no nucleus?", "The bacterium.", "Which one is a relative of the moulds?", "Yeast. What do its wall and its feeding look like?"],
      "Bacterium: Monera. Euglena: Protista. Yeast: Fungi, because of its wall and its way of feeding.")],
  prediction=PRED("day", "You put 4 g of hay into a jar of pond water. On **day 3** there are **20 million bacteria** in each millilitre, and only a few paramecia.",
      "Hardly any are left. For the paramecia the bacteria were food. They doubled every day, and the more of them there were, the faster the bacteria went. At the same time the hay was used up, so no new bacteria came. Now go on to day 14: the paramecia have eaten their own food, and their number falls. So each group depends on the one that it eats.",
      "On the left you look into a drop from the jar. The small rods are bacteria, the large slippers are paramecia. On the right you see how many of each there are on every day.",
      frm=3, to=8, set={"hay": 4, "boil": 0}, question="You wait until **day 8**. What has happened to the number of bacteria?", caption="From day 3 to day 8 in the jar with 4 g of hay."),
  inv=INV("Does mould need water?",
      "Spoons of water on the bread: 0, 1, 2 and 3", "Share of the slice that is covered with mould after six days",
      ["The same bread, cut on the same day, slices of one size", "The same kind of bag, closed in the same way", "The same dark, warm place"],
      ["Take four slices of bread. Leave them on a plate for half an hour, so that spores can land on them.", "Put each slice into its own clear bag. Drip 0, 1, 2 and 3 teaspoons of water on them.", "Close the bags and seal them with tape. Write the number of spoons on each. From now on they stay closed.", "Put all of them into a dark, warm place.", "Look at them every day through the bag. Draw what you see.", "After six days lay a clear film with squares on each bag. Count the squares over the bread, and those with mould.", "Work out the covered share in per cent. Then an adult throws the closed bags into the bin."],
      "Never open the bags, and never smell at mould: its spores can harm your lungs. If you have asthma or an allergy, only look at photos that somebody else takes. Wash your hands each time.",
      [("Spoons of water", ""), ("Bread covered", "%")],
      "On which slice did the first spots appear? How much does each spoon of water add? Which colours did you see? What do your results mean for the bread box at home?"),
  sample=[[0, 0], [1, 12], [2, 27], [3, 36]],
  vocab=[("Bacterium", "A single cell with a wall but without a nucleus; more than one: bacteria."), ("Protist", "A living thing of one cell with a nucleus, such as amoeba."), ("Fungus", "It has walls of chitin and soaks up food it has digested outside."), ("Mycelium", "The net of threads that is the body of a fungus."),
         ("Decomposer", "It breaks down what has died, and sets minerals free."), ("Lichen", "A fungus and green cells that live together as one."), ("Virus", "Genes in a coat of protein; copied only by living cells."), ("Antibiotic", "A medicine that stops bacteria, but not viruses.")],
  judge=J("In a loaf of bread one slice has a green spot as large as a coin. The other slices look clean.",
      "Meena: “I cut out the spot with some bread round it. The rest is fine.”",
      "Farhan: “I throw the whole loaf away. The green spot is only the part that we can see.”",
      "b", "Farhan is right. The green spot is where the mould makes its spores. Its threads are colourless and have long since grown through the soft bread, farther than anyone can see. Some moulds make poisons that heat doesn't destroy. In a hard cheese the threads get on slowly, but with soft food the rule is: away with it.", mis=ROOTS),
  puzzle=("In a forest in Oregon in the USA firs died one after the other, in a patch that grew wider year by year. Researchers took samples from dead trees that stood kilometres apart, and compared the DNA. All of them had been killed by one and the same living thing. It covers nearly ten square kilometres, is perhaps several thousand years old, and hardly anybody has ever seen it. What is it?",
      "It is a fungus, the honey fungus *Armillaria*. It began with a spore that was too small to see. Its threads grew on under the bark and through the soil, a metre or so each year, from root to root. Because all its threads have the same genes, it counts as a single living thing, and that makes it one of the largest on Earth. In autumn its mushrooms come up here and there, and then walkers think of many small fungi and not of one giant. It kills trees, but it also makes room: light falls on the ground, other plants grow, and the dead wood feeds hundreds of kinds of beetles, birds and bacteria."),
  toolkit=("Working safely", "With living things you can't see, think **before** you start. What could get out? Spores and bacteria. So everything that grows stays **closed** from the first day to the last. Nobody eats or drinks near it. You wash your **hands** before and after. You never grow anything from your body, from a toilet or from meat. And at the end the closed bag goes into the bin. A good experiment plan says all this in its first lines."))

set_topics(C15, {"o1": "bio.microbes", "o2": "bio.microbes", "o3": "bio.fungi", "o4": "bio.microbes"})
