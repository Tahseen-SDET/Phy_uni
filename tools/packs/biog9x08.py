"""Grade 9 Biology, X8 Digestion and absorption (ICSE 9, Digestive system; IGCSE 7.4, 7.5; CBSE Classes 7 and 10).
Two concepts: which enzyme cuts what, and where, with acid and bile; how the villi take the food in, and where it goes next.
Facts: amylase, maltase, pepsin, trypsin and lipase; bile holds no enzyme, it takes the acid away and splits fat into small drops; villi are about 1 mm high,
microvilli a thousandth of that; surface of the small intestine about 30 m²; the Dutch doctor Willem Dicke saw in 1944-45 that children with coeliac disease
got better when there was no bread. Written from ICSE's and Cambridge's syllabuses; no textbook was used."""
from lib import *
from draw import P, ar, box, circ, dot, gl, ic, ln, set_topics, sw, tx
from bio import *
from biog9x01 import L_
from biog9x04 import hexa, chain, protein, fat, PROT, FAT, FATE

BILE = "Bile is an enzyme that digests fat."
STOMACH = "Food gets into the blood in the stomach."
SPLIT = "Digested food is burned right there in the gut."
WALLC, WALLE, BLOOD, BLOODE, LACT, LACTE = '#f4bdb2', '#b5625a', '#c9404a', '#7c1f28', '#f2e6b4', '#a8923f'

# ---------- pictures ----------
def who():
    it = []
    for x, h in ((66, 'starch'), (176, 'protein'), (286, 'fat')): it += [tx(h, x, 188, 1)]
    it += [*chain(26, 168, 5, 8.5), *protein(132, 168, 7, .95), *fat(256, 166, .72)]
    it += [ar(66, 92, 66, 75, 4, 2.6), ar(176, 92, 176, 75, 4, 2.6), ar(286, 92, 286, 75, 4, 2.6)]
    it += [tx('amylase: mouth', 66, 142, 3), tx('and pancreas', 66, 124, 3), tx('maltase: wall', 66, 106, 3), tx('pepsin: stomach', 176, 137, 3), tx('trypsin: pancreas', 176, 112, 3), tx('bile helps', 286, 132, 2), tx('lipase: pancreas', 286, 110, 3)]
    it += [*[hexa(34 + 21 * i, 62, 8.5) for i in range(4)], *[blob(oval(140 + 24 * i, 62, 7, 7, n=8), PROT[c], '#33425c', 1.5) for i, c in enumerate((0, 2, 4, 1))]]
    it += [blob(roundbox(262, 55, 11, 15, 4), FAT, FATE, 1.8), *[L_([(284, 54 + 8 * i), (294, 57 + 8 * i), (304, 53 + 8 * i), (314, 56 + 8 * i)], FATE, 3) for i in range(3)]]
    return P(200, it + [tx('glucose', 66, 38, 2), tx('amino acids', 176, 38, 2), tx('glycerol +', 286, 38, 2), tx('fatty acids', 286, 20, 2)], "Which enzyme cuts what. Starch: amylase from the mouth and the pancreas, then maltase on the wall, gives glucose. Protein: pepsin in the stomach and trypsin from the pancreas give amino acids. Fat: bile helps, and lipase from the pancreas gives glycerol and fatty acids.", W=348)
WHO = who()
BILEP = P(150, [blob(oval(58, 76, 36, 36, n=14), '#f2dc7a', '#a8861c', 2.2), ar(104, 76, 138, 76, 1, 3), tx('bile', 121, 92, 1), *[blob(oval(a, b, 8, 8, n=8), '#f2dc7a', '#a8861c', 1.6) for a, b in ((162, 98), (184, 104), (206, 98), (154, 76), (176, 82), (198, 78), (218, 78), (164, 54), (186, 58), (208, 54))], ar(236, 76, 268, 76, 3, 3), tx('lipase', 252, 92, 3), *[L_([(a, b), (a + 7, b + 3), (a + 14, b - 1), (a + 21, b + 2)], FATE, 2.8) for a, b in ((284, 96), (312, 88), (284, 74), (310, 66), (290, 54))], *[sw(a, b, 7, 7, FAT) for a, b in ((304, 104), (300, 82), (318, 50))], tx('one large drop', 60, 24), tx('many small ones', 186, 24), tx('cut', 306, 24, 2), tx('no cutting here', 121, 128, 2)],
         "A large drop of fat. Bile splits it into many small drops, without cutting any molecule. Then lipase cuts the fat into glycerol and fatty acids.", W=348)
def villus(x, y, k=1.0):
    T = lambda p: turn(p, x, y, 0, k)
    it = [blob(T([(-76, -8), (-76, 14), (-52, 10), (-34, 16), (-32, 60), (-32, 96), (-24, 122), (0, 134), (24, 122), (32, 96), (32, 60), (34, 16), (52, 10), (76, 14), (76, -8), (0, -12)]), WALLC, WALLE, 2)]
    it += [L_(T([(s * 25, 14), (s * 24, 60), (s * 24, 94), (s * 17, 114), (0, 123)]), WALLE, 1.2) for s in (-1, 1)]
    it += [L_(T([(s * 29 * (1 if b < 100 else .86), b), (s * 20 * (1 if b < 100 else .86), b)]), WALLE, 1) for s in (-1, 1) for b in (26, 38, 50, 62, 74, 86, 98, 110)]
    it += [blob(T([(-5, -6), (-5, 60), (-4, 92), (0, 101), (4, 92), (5, 60), (5, -6)]), LACT, LACTE, 1.8)]
    it += [L_(T([(-16, -6), (-16, 40), (-15, 84), (-9, 106), (0, 112)]), BLOOD, 3.4), L_(T([(16, -6), (16, 40), (15, 84), (9, 106), (0, 112)]), '#5a6fc0', 3.4), *[L_(T([(-15, b), (-9, b + 4)]), BLOOD, 2) for b in (24, 46, 68)], *[L_(T([(15, b), (9, b + 4)]), '#5a6fc0', 2) for b in (24, 46, 68)]]
    return it
VILLUS = P(196, [*villus(172, 32, 1.08), ln([[140, 120], [86, 142]], 4, 1.2), tx('one layer of cells', 56, 156, 1), ln([[155, 84], [84, 96]], 4, 1.2), tx('blood comes', 42, 98, 2), ln([[189, 84], [262, 96]], 4, 1.2), tx('and takes sugar', 292, 114, 1), tx('+ amino acids', 304, 97, 1), ln([[174, 62], [262, 58]], 4, 1.2), tx('lacteal: fat', 304, 60, 3), *[dot(a, b, 2, 3) for a, b in ((118, 110), (226, 138), (214, 168), (132, 172), (112, 72), (238, 120), (104, 50))], tx('food in the gut', 292, 176, 2), tx('1 mm high', 44, 30)],
         "A villus cut lengthwise, one millimetre high. Its skin is only one layer of cells. Inside is a net of fine blood vessels, which takes sugar and amino acids along, and in the middle the lacteal, which takes the fat.", W=350)
L_VILLUS = P(190, [*villus(165, 28, 1.12), *[dot(a, b, 2, 3) for a, b in ((104, 110), (226, 138), (214, 168), (122, 172), (100, 62), (236, 116))]], "A villus cut lengthwise with four things to name.", W=330)
PV_ = [('wall of cells', (40, 150), (135, 112), 'the outer layer', 'It is only one cell thick.', ['epithelium', 'surface cells', 'one layer of cells', 'cells']), ('capillaries', (292, 120), (183, 100), 'the net of fine tubes', 'They take sugar and amino acids along.', ['blood vessels', 'capillary', 'blood capillaries']), ('lacteal', (292, 60), (167, 70), 'the pale tube in the middle', 'It takes the fat.', ['lymph vessel'])]
def areas():
    it = [ln([[10, 26], [338, 26]], 5, 2)]; x = 22
    for v, t, c in ((.24, 'smooth', '#9fb0cc'), (.38, 'folds', '#7fa2ff'), (2.45, 'villi', '#4fae8f'), (31.8, 'microvilli', '#e08a35')):
        s = 19.5 * v ** .5; it += [sw(x + 24 - s / 2, 26, s, s, c), tx(f'{v} m²', x + 24 if v < 30 else x + 42, 26 + s + 13), tx(t, x + 24 if v < 30 else x + 42, 10, 1 if v < 30 else 2)]; x += 72 if v < 2 else 78
    return P(162, [dict(i, swatch=[i['swatch'][0] + 18, *i['swatch'][1:]]) if i.get('swatch') and i['swatch'][2] > 100 else i for i in it] + [tx('surface of 3 m of gut, as squares', 120, 120)], "The surface of three metres of gut as squares. A smooth tube has 0.24 square metres, with folds 0.38, with villi 2.45, and with microvilli 31.8, about as much as a classroom.", W=346)
AREAS = areas()
LONGP = PLOT((0, 6, "metres of small intestine", 1), (0, 100, "sugar taken in, %", 25), [dict(line=[[0, 0], [.25, 52.8], [.5, 77.7], [.75, 89.5], [1, 95], [1.5, 98.9], [2, 99.8], [3, 100], [6, 100]], c=2, w=3, smooth=True), dict(line=[[0, 0], [1, 20.6], [2, 37], [3, 50], [4, 60.3], [5, 68.5], [6, 75]], c=3, w=3, smooth=True), dict(line=[[0, 0], [1, 2.2], [3, 6.5], [6, 12.5]], c=4, w=3, smooth=True, dash=True), dict(text="with microvilli", at=[2.4, 91], c=2), dict(text="villi only", at=[4.4, 44], c=3), dict(text="a smooth tube", at=[4.6, 17], c=4)], "Sugar taken in against metres of small intestine. With microvilli 95 per cent are in after one metre. With villi only it is 50 per cent after three metres, and a smooth tube takes in 12 per cent over six metres.", w=340, h=220)
ROUTE = P(168, [box(6, 54, 74, 60, 2, True), tx('villi', 43, 84, 2), blob([(128, 62), (130, 98), (158, 114), (204, 110), (222, 98), (206, 78), (176, 60), (146, 54)], '#9c4f3f', '#5f2a1e', 2), tx('liver', 176, 152, 1), tx('stores, builds, cleans', 190, 130), box(268, 54, 74, 60, 1, True), tx('all cells', 305, 84, 1), ar(84, 96, 124, 96, 1, 3), ar(226, 88, 264, 88, 1, 3), tx('sugar, amino acids', 62, 152, 1), L_([(46, 50), (60, 26), (150, 18), (250, 22), (292, 46)], LACTE, 4), ar(286, 38, 294, 50, 3, 3), tx('fat goes round the liver', 170, 36, 3)],
          "Where the food goes next. Sugar and amino acids go in the blood from the villi to the liver first, which stores, builds and cleans. From there they go to all cells. Fat goes round the liver through the lacteals.", W=348)

X8 = pack2("X8", year="bio-g9", sim="villi", covers=["bio.digestion", "bio.absorption"], prereq=["bio.enzymes", "bio.gut", "bio.diffusion"], focus="cut it small, then let it in",
  outcomes=["I can say which enzyme cuts starch, protein and fat, where it works and what comes out.",
            "I can explain what the acid of the stomach and the bile do.",
            "I can explain how folds, villi and microvilli make absorption fast, and name the parts of a villus.",
            "I can say where the food goes after the gut, and work with areas and shares."],
  hook="Your small intestine is as thick as a thumb and, in a living body, about three to six metres long. If it were a smooth tube, you could cover its inside with a small towel. Scientists have worked out what would happen then: you would eat three full meals a day, and nearly everything would leave your body again unused. Yet almost nothing useful leaves. What is different from a smooth tube in there?",
  reveal="It isn't smooth, but folded, and the folds are covered with tiny fingers, and each cell on these fingers has thousands of still smaller ones. If you could spread all of it out, it would fill the floor of a classroom. Before the food can go through this wall, it has to be cut so small that it fits. For this your body makes seven litres of juice a day, with a different enzyme for each kind of food. This week you find out who cuts what, why bile isn't an enzyme, and where the sugar from your breakfast is at this moment.",
  core="**Digestion** cuts large molecules into small ones that can get through the wall of the gut. **Amylase** cuts starch to maltose, and **maltase** cuts this to **glucose**. **Pepsin** and **trypsin** cut protein to **amino acids**, and **lipase** cuts fat to **fatty acids and glycerol**. **Bile** from the liver isn't an enzyme: it takes away the acid and splits fat into small drops. **Absorption** happens in the small intestine. **Folds, villi and microvilli** give it about 30 m². Sugar and amino acids go into the **blood** and to the **liver**, and fat into the **lacteals**.",
  chapter=[
    SEC("Who cuts what?",
        "Starch, protein and fat are far too large to get through a cell membrane. **Amylase** in your spit begins with the starch. In the stomach it stops, and **pepsin** cuts protein there. Then the **pancreas** sends its juice into the small intestine, with a fresh **amylase**, with **trypsin** for protein, and with **lipase** for fat. The last cut is made by enzymes that sit on the wall itself, such as **maltase**, which makes two glucose out of each maltose. What comes out in the end is always the same few small things: **glucose**, **amino acids**, **fatty acids** and **glycerol**. Vitamins, salts and water are small enough as they are.",
        figure=WHO),
    SEC("Acid and bile",
        "The stomach makes **hydrochloric acid**. It gives pepsin the pH 2 that it needs, and kills most of the germs in the food. A layer of slime keeps it away from the wall. At the exit the soup meets **bile**. It is a green juice that the **liver** makes all day, and the **gall bladder** keeps it until something fatty comes. Bile does two things. It **takes the acid away**, so that the enzymes of the pancreas can work. And it splits large drops of **fat** into thousands of small ones, just as soap does. No molecule is cut by it. But now lipase can get at a much larger surface.",
        figure=BILEP),
    SEC("A wall with a hundred times more wall",
        "Small molecules go through the wall by diffusion, and sugar is also pumped. Both are faster the **larger** the surface is. So the wall lies in **folds**. The folds are covered with **villi**, fingers of one millimetre, close together like the pile of velvet. And each cell on a villus has thousands of **microvilli**, far too small for your microscope. Together they make a surface more than a hundred times as large as that of a smooth tube. With it, all the sugar of a meal is taken in over the first metre or two. The other metres are kept in reserve.",
        figure=AREAS),
    SEC("Inside a villus",
        "Three things make a villus so good at its job. Its skin is only **one cell** thick, so the way is short. Inside is a dense net of **capillaries**. They take **sugar and amino acids** away at once, so there is always less of them in the blood than in the gut, and diffusion goes on. And in the middle lies a tube called a **lacteal**, which takes the **fat**, because fat doesn't dissolve in blood. If the blood stood still, the wall would soon be full and nothing more would come in. After a large meal a quarter of your blood is on its way through the gut. That is why you feel lazy.",
        figure=VILLUS),
    SEC("Where does it go next?",
        "All the blood from the villi flows to the **liver** first. It is like a customs office. It takes out sugar that isn't needed now and stores it as **glycogen**. It lets it out again when you haven't eaten for some time, so that your brain always gets its share. It builds blood proteins from amino acids, and turns what is left over into **urea**, which the kidneys put out. And it breaks down alcohol and poisons. From there the food reaches every cell, to be burned or built in. This last step is called **assimilation**. Only now has the roti really become a part of you.",
        figure=ROUTE)],
  points=["Amylase and maltase: starch to glucose. Pepsin and trypsin: protein to amino acids. Lipase: fat to fatty acids and glycerol.",
          "Acid gives pepsin its pH and kills germs. Bile takes the acid away and splits fat into drops, but isn't an enzyme.",
          "Folds, villi and microvilli make the surface more than 100 times as large.",
          "A villus: one layer of cells, many capillaries, one lacteal.",
          "Sugar and amino acids go to the liver first. Fat goes round it through the lacteals."],
  eqs=[("\\text{starch} \\xrightarrow{\\text{amylase}} \\text{maltose} \\xrightarrow{\\text{maltase}} \\text{glucose}", ""),
       ("\\text{fat} \\xrightarrow{\\text{lipase}} \\text{fatty acids} + \\text{glycerol}", "bile only makes the drops small")],
  mis=[(BILE, "Bile holds no enzyme and cuts no molecule. It splits large drops of fat into small ones, as soap does, so that lipase can get at them."),
       (STOMACH, "Hardly anything gets in there, except some water and alcohol. The taking in happens in the small intestine, with its villi."),
       (SPLIT, "In the gut food is only cut into small pieces. Its energy is set free later, in each cell.")],
  worked=[
    WX("Follow a cheese sandwich", "Bread with butter and cheese: starch, fat and protein. Say for each of them where it is cut, by which enzyme, and what gets into the blood or the lacteals at the end.",
       [STEP("plan", "Take one after the other, and go from the mouth downwards."),
        STEP("solve", "Starch: amylase in the mouth, then again in the small intestine, and maltase on the wall. Glucose goes into the blood."),
        STEP("solve", "Protein: pepsin in the stomach, trypsin in the small intestine. Amino acids go into the blood."),
        STEP("solve", "Fat: only in the small intestine, first bile and then lipase. Fatty acids and glycerol go into the lacteals."),
        STEP("check", "In the small intestine all three are cut, so the pancreas has to make three enzymes. And bile isn't among them.")],
       "glucose and amino acids into the blood, fatty acids and glycerol into the lacteals", figure=WHO),
    WX("How much surface?", "A tube 3 m long and 2.5 cm wide has an inside of 0.24 m². Folds make it 1.6 times as large, villi another 6.5 times, and microvilli another 13 times. How large is the surface in the end, and how many times as large as the smooth tube?",
       [STEP("plan", "Each step multiplies the surface that is there already."),
        STEP("solve", "Folds: $0.24 \\times 1.6 \\approx 0.38$ m²."),
        STEP("solve", "Villi: $0.38 \\times 6.5 \\approx 2.5$ m²."),
        STEP("solve", "Microvilli: $2.5 \\times 13 \\approx 32$ m²."),
        STEP("check", "All together: $1.6 \\times 6.5 \\times 13 \\approx 135$ times as large. 32 m² are about 5 m by 6 m: a classroom.")],
       "about 32 m², some 135 times as large", figure=AREAS,
       your_turn=(1, N(1, "o4", "A strip of smooth wall has 2 cm². With villi its surface is 10 times as large, and microvilli make this another 13 times as large. How many cm² is that?", 260, "", "2*10*13",
           ["First the villi: $2 \\times 10$.", "20 cm².", "Then the microvilli: $20 \\times 13$.", "260."], "$2 \\times 10 \\times 13 = 260$ cm², the size of a page of a small book."))),
    WX("Why small drops?", "Bile splits a drop of fat with a surface of 6 cm² into 1000 small drops of the same total volume. Each has a tenth of the width. Lipase can only work on the surface. How much faster can it work now?",
       [STEP("plan", "A tenth of the width means a hundredth of the surface for each drop. Then multiply by their number."),
        STEP("solve", "One small drop: $6 \\div 100 = 0.06$ cm²."),
        STEP("solve", "All of them: $1000 \\times 0.06 = 60$ cm²."),
        STEP("solve", "$60 \\div 6 = 10$ times as much surface, so about 10 times as fast."),
        STEP("check", "Real drops get a thousandth as wide. That makes the surface 1000 times as large. And still no molecule has been cut by the bile.")],
       "10 times the surface, so about 10 times as fast", figure=BILEP),
    WX("Which enzyme is missing?", "Many adults get a stomach ache and wind from a glass of milk, but not from curd. Milk sugar consists of two joined rings. What could be the reason?",
       [STEP("plan", "Two joined rings are too large for the wall. What has to happen first?"),
        STEP("solve", "An enzyme on the villi, lactase, has to cut them. In many adults it is hardly made any more."),
        STEP("solve", "The milk sugar stays in the gut and gets into the large intestine. There bacteria feed on it and make gas and acid."),
        STEP("solve", "In curd other bacteria have already turned a good part of the milk sugar into lactic acid."),
        STEP("check", "It isn't an allergy, and it isn't dangerous. In large parts of Asia and Africa most adults are like this.")],
       "lactase is missing; in curd much of the milk sugar is already gone")],
  problems=[
    # ---- Day 1: who cuts what ----
    D(1, F(C(1, "o1", "Which enzyme cuts **fat**?", [("Amylase", "It cuts starch."), ("Pepsin", "It cuts protein."), ("*Lipase", "Yes."), ("Bile", "It isn't an enzyme and cuts nothing.", BILE)],
      ["Look at the right-hand column.", "Which word stands there in green?", "Lipase.", "It comes from the pancreas."], "Lipase, from the pancreas."), figure=WHO)),
    D(1, C(1, "o1", "What is left of **protein** when it has been digested?", [("Glucose", "This comes from starch."), ("*Amino acids", "Yes."), ("Fatty acids", "They come from fat."), ("Glycogen", "This is a store in the liver.")],
      ["What is a protein a chain of?", "Of amino acids.", "And if the chain is cut up completely?", "Single links are left."], "Amino acids.")),
    D(1, C(2, "o1", "Starch has to be digested, but glucose from a fruit doesn't. Why?", [("Glucose holds no energy", "It holds as much as starch for each gram."), ("*Glucose is small enough to get in as it is", "Yes."), ("Starch is made of something else", "It is made of glucose."), ("Glucose is taken in by the stomach", "It happens in the small intestine.", STOMACH)],
      ["What is digestion for?", "To make things small.", "How large is glucose?", "It is a single ring."], "It fits through the wall at once. So a glucose tablet works within minutes.")),
    D(1, O(2, "o1", "Follow the **starch** of a chapati. Put the steps in order.", ["Amylase in the spit begins to cut it", "Acid in the stomach stops the amylase", "Amylase from the pancreas goes on", "Maltase on the wall makes glucose", "Glucose passes into the blood", "The blood carries it to the liver"],
      ["Where does it begin?", "In the mouth.", "What happens in the stomach?", "The enzyme stops. Where does it go on?"], "Mouth, stomach (break), small intestine, wall, blood, liver.")),
    D(1, S(2, "o1", "Harish sums up. Which line is wrong?", ["Starch becomes glucose.", "Protein becomes amino acids.", "Fat becomes fatty acids and glycerol.", "Vitamins are cut by pepsin."], 3, "Vitamins are small already and are taken in as they are. Pepsin cuts only protein.",
      ["Which of the four are large molecules?", "Starch, protein, fat.", "And a vitamin?", "It is small. Does it have to be cut?"], "Line 4: vitamins are small enough.")),
    D(1, N(2, "o1", "A day's juices: 1.5 L of spit, 2.5 L of stomach juice, 0.5 L of bile, 1.5 L from the pancreas, 1 L from the wall. With 2 L of drinks and food, how many litres flow into the gut? Only 0.1 L leaves it. What share is taken back, in per cent?", 98.9, "%", "(1.5+2.5+0.5+1.5+1+2-0.1)/(1.5+2.5+0.5+1.5+1+2)*100",
      ["Add the juices.", "7 L. And with food and drinks?", "9 L. How much is taken back?", "$8.9 \\div 9$."], "$8.9 \\div 9 = 98.9\\%$. If this fails for a day, as in cholera, a person can lose many litres.", tol=0.01)),
    D(1, X(3, "o1", "A man has had his pancreas removed. Which parts of his food can he still digest a little, which hardly at all? What would you put into the tablets that he takes with each meal, and why must they have a coat that stands acid?",
      "From the pancreas come amylase, trypsin and lipase. Starch: his spit still has amylase, and maltase is on the wall, so a part of it can be digested. Protein: pepsin in the stomach begins, and the wall has some enzymes for the rest. Fat: lipase comes nearly only from the pancreas. So fat stays undigested, leaves the body again, and takes vitamins A, D, E and K with it. The tablets should hold all three enzymes: above all lipase, and also trypsin and amylase. Enzymes are proteins. Without a coat the acid in the stomach would denature them, and pepsin would cut them up. So they need a coat that stands pH 2 and dissolves only in the small intestine, where the acid is gone. He must take them together with the meal, so that food and enzymes arrive at the same time. Since the pancreas also makes insulin, he needs that as well.",
      ["Missing: amylase, trypsin, lipase.", "Starch and protein partly work; fat hardly at all.", "Tablets with the three enzymes, lipase above all.", "Acid denatures them and pepsin cuts them, so a coat is needed."],
      ["Which three enzymes does the pancreas give?", "Amylase, trypsin, lipase.", "Which of these jobs can somebody else do?", "Spit for starch, and pepsin for protein. And what happens to an enzyme in acid?"],
      "Starch and protein partly, fat hardly. The tablets need lipase, trypsin and amylase, with a coat, because acid and pepsin would ruin them."), ch=True),
    # ---- Day 2: acid, bile, villi ----
    D(2, LABEL(1, "o3", "A villus cut lengthwise. Name the three parts.", L_VILLUS, PV_,
      ["Which part must the food pass first?", "The layer of cells.", "The net of fine tubes is red and blue.", "Capillaries. What is left is the pale tube: the lacteal."], "The layer of cells, the capillaries and the lacteal.", extra=["microvilli"])),
    D(2, F(C(2, "o2", "What does **bile** do to fat?", [("It cuts the fat into fatty acids", "Lipase does this.", BILE), ("*It splits large drops into small ones", "Yes."), ("It burns the fat in the gut", "Nothing is burned there.", SPLIT), ("It stores the fat in the gall bladder", "The gall bladder stores the bile.")],
      ["Compare the drops before and after.", "Has any molecule been cut?", "No.", "What does soap do with grease?"], "It makes many small drops out of one. Then lipase has more surface to work on."), figure=BILEP)),
    D(2, C(2, "o2", "Which two things does the **acid** in the stomach do?", [("It dissolves bones and gives us energy", "It hardly dissolves bones, and gives no energy."), ("It cuts starch and takes in sugar", "Starch has a break there.", STOMACH), ("*It kills germs and lets pepsin work", "Yes."), ("It splits fat and makes bile", "Bile comes from the liver.")],
      ["Which enzyme works at pH 2?", "Pepsin.", "And what can't most bacteria stand?", "Strong acid."], "It gives pepsin its pH and kills most germs.")),
    D(2, C(2, "o2", "The enzymes of the pancreas need about pH 8, but the food comes from the stomach at pH 2. What solves this?", [("The enzymes wait until the acid has gone", "It doesn't go by itself."), ("*Bile and the pancreas juice take it away", "Yes: both are alkaline."), ("The food is heated on its way", "It stays at 37 °C."), ("Spit is added once more at this very place", "Spit comes only into the mouth.")],
      ["What takes away an acid?", "A base.", "Which juices come in just behind the stomach?", "Bile and the juice of the pancreas."], "Both are alkaline and neutralise the acid, just as you know it from chemistry.")),
    D(2, N(2, "o4", "1 cm² of the gut wall carries about 2500 villi. How many **thousand** are on a piece of 2 cm × 3 cm?", 15, "", "2500*6/1000",
      ["How large is the piece?", "$2 \\times 3 = 6$ cm².", "$6 \\times 2500$.", "$15\\,000$."], "$6 \\times 2500 = 15\\,000$: on a piece not larger than a stamp album picture.")),
    D(2, C(3, "o3", "Oil from a fried samosa is taken into the **lacteals** and not into the blood capillaries. Why is this good?", [("The lacteals are warmer than the blood", "Both have 37 °C."), ("*Fat would clog up the fine blood vessels", "Yes."), ("The blood already has enough fat in it", "It can always take up some."), ("Fat has no energy, so the blood has no use for it", "It has more than twice as much as sugar.")],
      ["What is blood mostly made of?", "Water.", "What happens if you pour oil into water?", "It doesn't mix. And how wide are capillaries?"], "In packets, and by a detour through the lymph, it gets into a wide vein near the heart, where it does no harm.")),
    D(2, X(3, "o3", "A towel, the root of a bean, a fish gill and the wall of the gut have something in common. What is it, and why does it turn up again and again? Explain why a villus also needs blood that flows.",
      "All four have a huge surface in a small space. A towel has loops, a root has root hairs, a gill has thin leaves, and the gut has villi with microvilli. Wherever something has to pass through a surface, water, oxygen or sugar, a larger surface means that more passes in the same time. But space is short, so folding is the only way. Large surface alone isn't enough, though. The wall has to be thin, so that the way is short. And what has come in has to be taken away at once, for diffusion only goes from much to little. If the blood in a villus stood still, there would soon be as much sugar in it as in the gut, and nothing more would pass. Flowing blood brings sugar away and keeps the difference large. It is the same in the gill, where water flows on one side and blood on the other.",
      ["All have a large surface in a small space.", "More surface: more passes in the same time.", "Thin wall, short way.", "Flowing blood carries it off, so the difference stays."],
      ["What do loops, hairs and fingers do to the surface?", "They make it larger.", "What is the use of that?", "More can pass at the same time. And why must it be carried away?"],
      "A large surface in a small space lets more pass. The wall has to be thin, and flowing blood takes away what has come in, so that diffusion goes on."), ch=True),
    # ---- Day 3: the model ----
    MODEL(N(1, "o4", "Set the wall to **villi** and microvilli off, 3 m long, with blood flowing. What share of the sugar is taken in, in per cent?", 50, "%", "50",
      ["The wall has four settings.", "Choose the third one.", "Set the length to 3 m.", "Read the green box."], "50%: without microvilli half of it would be lost.", tol=0.03)),
    MODEL(C(2, "o3", "Use the full wall, 3 m long, and **stop the blood**. What happens?", [("Nothing changes, as the wall is the same", "Look at the number: it falls."), ("*Only about 42% is taken in instead of 100%", "Yes."), ("More is taken in, as the blood has more time", "It fills up and takes in less."), ("The sugar is burned in the gut instead", "It is only left over.", SPLIT)],
      ["Switch the blood off.", "Read the share.", "About 42%.", "Why less? What is the difference between gut and blood now?"], "Without flow the sugar piles up behind the wall, and diffusion gets slow.")),
    D(3, F(C(2, "o4", "Look at the graph. After how many metres has the real wall, with microvilli, taken in 95% of the sugar?", [("After half a metre", "There it is about 78%."), ("*After about one metre", "Yes."), ("After three metres", "There it is 100%."), ("Only after all six metres", "It is done long before.")],
      ["Find 95 on the left.", "Go across to the upper curve.", "Then go down.", "It is at about 1."], "After one metre. The rest is reserve, for large meals and for illness."), figure=LONGP)),
    D(3, N(2, "o4", "The model gives 2.45 m² with villi and 31.8 m² with microvilli. How many **times** as large do microvilli make the surface?", 13, "", "31.8/2.45",
      ["Divide the larger by the smaller.", "$31.8 \\div 2.45$.", "About 13.", "Each cell has thousands of them."], "$31.8 \\div 2.45 \\approx 13$ times.", tol=0.03)),
    D(3, K(3, "o4", "Food travels along the small intestine. Which graph shows the sugar that is **still in the gut**?", "sugar left in the gut (up) against metres (across)", ["falling-curve", "falling-line", "flat", "rising-curve-down"], "falling-curve",
      "Yes: much is taken in at the beginning, and then less and less.", {"falling-line": "Then just as much would pass in each metre, even where hardly any is left.", "flat": "The wall takes sugar out all the time.", "rising-curve-down": "This is the sugar in the blood. In the gut it gets less."},
      ["Is there more or less sugar after each metre?", "Less.", "Where does most pass, at the beginning or at the end?", "At the beginning, where there is most of it."], "It falls steeply and then flattens out. In each piece the same **share** of what is left is taken in.")),
    D(3, F(C(2, "o4", "Why does blood with sugar from the gut go to the **liver** before anywhere else?", [("The liver burns all the sugar for warmth", "It burns only a little of it."), ("*The liver stores what isn't needed now", "Yes: as glycogen."), ("The liver cuts the sugar into smaller parts", "It is small enough."), ("The liver is the nearest organ and there is no other way", "Fat goes round it.")],
      ["How much sugar is in the blood after a meal?", "Much more than is needed at once.", "And at night, when you don't eat?", "Then some is needed. So where does it come from?"], "It takes sugar out after a meal and gives it back later, so the level in the blood stays nearly the same."), figure=ROUTE)),
    D(3, X(3, "o3", "Use the model to compare the four walls at 3 m, and then a smooth tube at 6 m. Then explain why it is so much better to fold the wall than to make the gut longer. How long would a smooth tube have to be to get 32 m²?",
      "At 3 m the smooth tube takes in 6.5%, with folds 10%, with villi 50%, and with microvilli 100%. If I make the smooth tube twice as long, 6 m, it takes in only 12.5%. So doubling the length brings 6%, and folding brings 93%. Each metre of smooth tube has about 0.08 m². For 32 m² you would need $32 \\div 0.08 = 400$ metres. Such a gut would fill the whole body and more, it would be heavy, would need a lot of blood and muscle, and food would take weeks to get through. Folds, villi and microvilli give the same surface on three metres and need hardly any room. So nature uses the same trick wherever something has to pass, in the lung as well. Long guts do exist: a cow's is about 40 m long, but this is because grass takes so much time, and hers has villi too.",
      ["6.5, 10, 50 and 100%.", "Smooth at 6 m: only 12.5%.", "32 m² would take about 400 m of smooth tube.", "Folding saves room, weight and time."],
      ["Read the four values.", "6.5, 10, 50 and 100%.", "What does doubling the length bring?", "Only 12.5%. How much surface has one metre of smooth tube?"],
      "6.5, 10, 50, 100%; smooth at 6 m only 12.5%. For 32 m² a smooth tube would be about 400 m long. Folding gives it on three metres."), ch=True, usesModel=True),
    # ---- Day 4: your own results ----
    D(4, DATA(2, "o4", "Use your own table. Plot the water that was soaked up against the number of pieces, and draw the best straight line. How many **millilitres** does each extra piece take up?", "slope", 0, 1, 3.1, "mL",
      ["Pieces go across, water goes up.", "Draw a straight line through the middle of the points.", "Gradient = rise ÷ run.", "The gradient is {value} mL a piece."], "About {value} mL for each piece.", tol=0.12)),
    D(4, C(2, "o3", "In your test all strips stood in the **same small space**. What is this a model for?", [("For the acid in the stomach", "There was no acid in it."), ("*For villi: more surface in the same space", "Yes."), ("For the way in which food is pushed along", "Nothing was pushed."), ("For bile, which splits up drops", "Nothing was split.")],
      ["What did you change from strip to strip?", "The surface.", "And what stayed the same?", "The width of the glass. Where is this so in the body?"], "More surface in the same space takes up more in the same time.")),
    TOOL(C(2, "o4", "The last drops run down the strip and fall back into the glass while you lift it. How do you treat all strips **alike**?", [("Shake each one until nothing drips any more", "Then the shaking decides."), ("*Let each one drip over the glass for ten seconds", "Yes: the same rule for all."), ("Lift the large ones faster than the small ones", "Then you treat them differently."), ("Count the drops and leave them out", "They would still be missing from the result.")],
      ["Should some strips get more time than others?", "No.", "What can you write down so that a friend does the same?", "A time."], "A fixed time for all. Then the same mistake is in all of them, and the comparison stays fair.")),
    D(4, E(2, "o4", "A bath towel of 70 cm × 140 cm has loops that make its surface about 10 times as large. Estimate its surface in **square metres**, both sides counted.", 20, "", 1.5, ["How large is one side?", "$0.7 \\times 1.4 \\approx 1$ m².", "Both sides: 2 m².", "Times 10."], "$2 \\times 10 = 20$ m². Your small intestine beats even this.")),
    D(4, M("Blood was tested for sugar, in milligrams in 100 mL: once before it flows through the villi and once behind them, and then behind the liver.",
      [C(2, "o4", "What happens to the sugar **in the liver** one hour after the meal?", [("It is made there from nothing", "It gets less, not more."), ("*Some of it is taken out and stored", "Yes: it falls from 180 to 120."), ("It passes through unchanged", "Compare 180 and 120."), ("It is turned into fat at once, all of it", "Most of it goes on to the body.")],
         ["Read the row “1 hour after”.", "180 before the liver, 120 behind it.", "Where are the 60 mg?", "In the store."], "60 mg for each 100 mL stay in the liver as glycogen."),
       N(3, "o4", "And **12 hours** after the meal: how many milligrams does the liver add to each 100 mL?", 10, "", "90-80",
         ["Read the row “12 hours after”.", "80 before the liver, 90 behind it.", "$90 - 80$.", "10."], "$90 - 80 = 10$ mg: now it gives sugar back from its store.")],
      table=TABLE(["", "Before the villi", "Behind the villi", "Behind the liver"], [["1 hour after", "110", "180", "120"], ["12 hours after", "80", "80", "90"]]))),
    D(4, C(1, "o4", "What does **assimilation** mean?", [("Cutting food into small pieces", "This is digestion."), ("Taking food in through the wall", "This is absorption."), ("*Cells use the food, to burn or to build", "Yes."), ("Getting rid of what is left over", "This is egestion.")],
      ["It is the last thing that happens to useful food.", "It happens in every cell.", "What can a cell do with an amino acid?", "Build it into a protein."], "The cells make the food a part of themselves, or burn it.")),
    D(4, X(3, "o2", "People whose gall bladder has been taken out can live quite normally, but at first a large greasy meal doesn't agree with them. Explain both with what you know about bile.",
      "The gall bladder doesn't make bile. The liver does, and it goes on making about half a litre a day. So fat can still be digested, and people live normally. The gall bladder only collected bile and gave out a large amount at once when a fatty meal came. Without it, the bile trickles into the gut all day long, whether there is fat or not. For a normal meal this is enough. But if a large amount of fat comes at once, there is too little bile at that moment. The fat stays in large drops, lipase gets at only a small surface, and so part of it goes undigested into the large intestine. There it causes diarrhoea and pain. So these people do better with several smaller meals with a little fat in each. After some months the duct gets wider and stores a little itself, and then it gets easier.",
      ["The liver makes bile, the gall bladder only stores it.", "Bile still flows, a little all day.", "A greasy meal needs much bile at once.", "Without it the drops stay large, and lipase is slow."],
      ["Who makes bile?", "The liver.", "So what was the gall bladder for?", "For storing it. When is a lot needed at once?"],
      "The liver goes on making bile, so most meals are fine. But the store for a greasy meal is missing: the drops stay large, and lipase has too little surface."), ch=True)],
  exit=[
    C(1, "o1", "Amylase cuts …", [("protein", "Pepsin and trypsin do this."), ("*starch", "Yes."), ("fat", "Lipase does this."), ("vitamins", "They needn't be cut.")],
      ["Where is amylase found?", "In spit.", "What gets sweet when you chew it?", "Bread: starch."], "Starch, in the mouth and in the small intestine."),
    C(2, "o2", "Bile is made in the …", [("gall bladder", "There it is only stored."), ("stomach", "This makes acid."), ("*liver", "Yes."), ("pancreas", "This makes enzymes.")],
      ["Which organ is large and brown?", "The liver.", "And the small green bag below it?", "It stores the bile."], "In the liver. The gall bladder only keeps it."),
    C(2, "o3", "Which part of a villus takes up the **fat**?", [("The capillaries", "They take sugar and amino acids."), ("*The lacteal", "Yes."), ("The microvilli keep it", "They let it through."), ("The muscle below it", "It only moves the villus.")],
      ["There are two kinds of tubes in a villus.", "One carries blood.", "And the other one?", "It is pale and lies in the middle."], "The lacteal."),
    N(2, "o4", "A meal holds 80 g of sugar and starch. 96% of it is taken in. How many **grams** are lost?", 3.2, "g", "80*0.04",
      ["How much isn't taken in?", "4%.", "$80 \\times 0.04$.", "3.2."], "$80 \\times 0.04 = 3.2$ g."),
    X(2, "o3", "Name three things that make a villus good at taking in food, and say for each why it helps.",
      "First, its surface is large, because it stands out like a finger and its cells have microvilli. So much can pass at the same time. Second, its wall is only one cell thick, so the way into the blood is short. Third, it has many capillaries in which the blood flows all the time. They carry the food away, so there is always less in the blood than in the gut, and diffusion goes on. In the middle it also has a lacteal that takes the fat.",
      ["Large surface: much can pass.", "One cell thick: a short way.", "Many capillaries: food is carried away.", "A lacteal takes the fat."],
      ["What does the shape do?", "It makes the surface larger.", "How thick is the wall?", "One cell. And what is inside?"],
      "A large surface, a wall of only one cell, and flowing blood that carries everything off.")],
  prediction=PRED("wall", "A small intestine of 3 m that was **smooth** inside would take in only **6.5%** of the sugar that comes past. The wall here gets folds, and on the folds stand **villi**, fingers 1 mm high. The length stays the same.",
      "50%! The villi make the surface ten times as large, and so much more sugar gets through before it has passed. But half would still be lost. Go one step further and give each cell its microvilli: then it is 100%, and nearly everything is done after the first metre. Then stop the blood, and see what a villus is worth without it.",
      "On the left is a cut through the gut. On the right is the sugar that is still in there, metre by metre. The green box gives the surface and the share that is taken in.",
      frm=0, to=2, set={"long": 3, "blood": 1}, question="Folds and villi, but still without microvilli: what per cent of the sugar is taken in over the same 3 m?", caption="From a smooth tube to one with folds and villi."),
  inv=INV("Does more surface in the same space soak up more?",
      "Pieces of kitchen paper in the strip: 1, 2, 3 and 4", "Water soaked up in 10 seconds, in millilitres",
      ["The same paper, and pieces of 10 cm × 10 cm", "The same glass, 5 cm wide, with the same 100 mL of water", "Exactly 10 seconds in the water, and 10 seconds to drip"],
      ["Cut ten pieces of kitchen paper, 10 cm × 10 cm each, and tape them into strips of 1, 2, 3 and 4 pieces.", "Fold each strip like a fan, so that it is only 5 cm wide and 10 cm high. All of them now fit into the same glass.", "Fill a measuring jug with exactly 100 mL of water, and pour it into the glass.", "Hold the strip of one piece by its top, and dip it 5 cm deep into the water for 10 seconds.", "Lift it, let it drip over the glass for 10 seconds, and put it aside.", "Pour the water back into the jug and read how much is left. 100 minus this has been soaked up.", "Fill up to 100 mL again, and do the same with 2, 3 and 4 pieces. Repeat all of it twice.", "Plot the millilitres against the number of pieces."],
      "Wipe up spilled water, so that nobody slips. Put the wet paper on the compost afterwards.",
      [("Pieces", ""), ("Water soaked up", "mL")],
      "How much more does each piece take up? Is the line straight? If you press the folds tightly together, does it still work as well? What is the water in your gut, and what is the paper?"),
  sample=[[1, 3], [2, 6.5], [3, 9], [4, 12.5]],
  vocab=[("Digestion", "Cutting large molecules into small ones."), ("Absorption", "Small molecules pass through the wall of the gut."), ("Assimilation", "Cells use the food, to burn or to build."), ("Villus", "A tiny finger on the wall of the small intestine."),
         ("Microvilli", "Much smaller fingers on each cell of a villus."), ("Lacteal", "The tube in a villus that takes the fat."), ("Bile", "A juice from the liver that splits fat into small drops."), ("Glycogen", "The store of sugar in the liver and muscles.")],
  judge=J("In the exam the question is: “What does bile do?”",
      "Zaid: “Bile is the enzyme that digests fat.”",
      "Pihu: “Bile only makes small drops out of large ones. The cutting is done by lipase.”",
      "b", "Pihu is right, and this is one of the most frequent mistakes in exams. Bile holds no enzyme at all. Its salts do what soap does in greasy water: they sit around each small drop and stop it from joining up again. The fat molecules are still whole. Only lipase, which now has a huge surface to work on, cuts them into fatty acids and glycerol.", mis=BILE),
  puzzle=("In the winter of 1944 there was famine in the Netherlands. People ate tulip bulbs, because there was no bread. In a children's hospital in The Hague the doctor Willem Dicke had some very sick children. For years they had had swollen bellies, pale faces and thin legs, whatever they ate. And now, in the middle of the famine, when all the other children were getting weaker, these children got better. In spring planes dropped bread over the country, white and soft, and everybody was happy. Within weeks the same children fell ill again. What did Dicke conclude, and what do you think doctors saw when they looked at the children's villi years later?",
      "It was the bread. Dicke had suspected it for some time, and the winter had made the test for him: no wheat, and the children got well, wheat again, and they fell ill. These children have **coeliac disease**. In wheat, rye and barley there is a protein called gluten. In most people it does no harm. But in them the body's own defence turns against it and harms the wall of the gut at the same time. When doctors could look at a piece of this wall later, the villi were gone, and the wall was nearly flat. Your model shows what this means: with a smooth wall almost nothing is taken in, and a child starves in front of a full plate. The cure is as simple as it was then: no gluten, but rice, maize, millet, jowar, dal and potatoes. Within months the villi grow back. About one person in a hundred has this illness, in North India as well, and many don't know it."),
  toolkit=("Graphs and gradients", "In your graph the line says more than the four points. Its **gradient** tells you how much water **one more** piece takes up, for instance 3 mL. The single values depend on how well you dripped and read. The gradient uses all of them together. Look as well at where the line meets the axis. If it doesn't go through zero, there is something that is the same for every strip, such as the wet tape at the top. And only believe the line between 1 and 4 pieces: with twenty in the same glass the folds would be pressed together, and the line would bend."))

set_topics(X8, {"o1": "bio.digestion", "o2": "bio.digestion", "o3": "bio.absorption", "o4": "bio.absorption"})
