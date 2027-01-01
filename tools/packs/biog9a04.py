"""Grade 9 Biology, A4 Changing genes (CBSE Science Advanced Ch 10, sections 10.4 and 10.6; IGCSE 21.3).
Two concepts: how a gene is cut out and put into a bacterium; what changed bacteria and crops are used for, and how to judge them.
Facts: the first gene was moved in 1973; human insulin from bacteria was made in 1978 and sold from 1982; before, it came from pigs and cattle; India has grown
cotton with a gene of the bacterium Bacillus thuringiensis since 2002, now on more than 9 of 10 fields; EcoRI cuts at GAATTC and leaves AATT sticking out; an
American patent on turmeric for wounds was given in 1995 and taken back in 1997 after India's objection. Written from CBSE's syllabus for 2026-27."""
from lib import *
from draw import P, ar, box, circ, dim, dot, gl, ic, ln, set_topics, sw, tx
from bio import *
from life import *
from math import cos, pi, sin

NOGENES = "Ordinary tomatoes have no genes. Only changed ones do."
EATEN = "If you eat a plant with a changed gene, the gene gets into you."
HUMANISH = "A bacterium with a human gene becomes a little bit human."
GENE, RING = '#d9773b', '#3f6deb'

# ---------- pictures ----------
def arc(x, y, r, a, b, c, w):
    n = max(4, int(abs(b - a) / 14)); return L([(r * cos((a + (b - a) * i / n) * pi / 180), r * sin((a + (b - a) * i / n) * pi / 180)) for i in range(n + 1)], x, y, 0, 1, c, w)
def ring(x, y, r, how="whole", w=6):
    return [arc(x, y, r, 0, 360, RING, w)] if how == "whole" else [arc(x, y, r, 125, 415, RING, w)] if how == "open" else [arc(x, y, r, 125, 415, RING, w), arc(x, y, r, 55, 125, GENE, w)]
def ladder(x0, x1, y, c, k=1.0):
    return [ln([[x0, y + 5 * k], [x1, y + 5 * k]], 1, .1), sw(x0, y + 3 * k, x1 - x0, 5 * k, c), sw(x0, y - 7 * k, x1 - x0, 5 * k, c)]
def germ(x, y, k=1.0, gene=True, own=True, rot=0):
    it = [B([(-36, 0), (-32, 15), (-14, 20), (14, 20), (32, 15), (36, 0), (32, -15), (14, -20), (-14, -20), (-32, -15)], x, y, rot, k, '#e3f2dc', '#3f8f5f', 2.2)]
    if own: it += [L([(-26, 3), (-20, 11), (-12, 3), (-6, 11), (2, 4), (-2, -5), (-10, -3), (-16, -10), (-24, -5), (-26, 3)], x, y, rot, k, '#6b7b92', 2.4 * k)]
    return it + ring(x + 18 * k * cos(rot * pi / 180), y - 2 * k, 8 * k, "gene" if gene else "whole", 3.4 * k)
def six():
    it = []; X = (60, 174, 288); Y = (150, 52)
    it += [sw(16, 156, 88, 5, '#8d99ab'), sw(16, 146, 88, 5, '#8d99ab'), sw(44, 156, 32, 5, GENE), sw(44, 146, 32, 5, GENE), ln([[40, 166], [40, 141]], 2, 2.4, dash=True), ln([[80, 166], [80, 141]], 2, 2.4, dash=True), tx('1 cut out the gene', 60, 116)]
    it += [*ring(174, 154, 19, "open"), tx('2 open a ring', 174, 116)]
    it += [*ring(288, 154, 19, "gene"), tx('3 glue them', 288, 116)]
    it += [*germ(60, 54, .95), tx('4 into a bacterium', 60, 14)]
    it += [*[z for x, y in ((150, 70), (198, 70), (150, 46), (198, 46)) for z in germ(x, y, .56)], tx('5 let it multiply', 174, 14)]
    it += [blob([(276, 36), (276, 66), (282, 74), (294, 74), (300, 66), (300, 36)], '#f4f9fd', '#6f9fc2', 2), sw(281, 73, 14, 8, '#8a9bb8'), sw(278, 40, 20, 16, '#c9a4dd'), tx('6 clean the insulin', 288, 14)]
    return P(184, it, "Six steps. 1: the gene is cut out of human DNA. 2: a ring of DNA from a bacterium is cut open. 3: gene and ring are glued together. 4: the ring goes into a bacterium. 5: the bacterium multiplies. 6: the insulin is taken out and cleaned.", W=348)
SIX = six()
def inside(words=True):
    it = germ(150, 92, 3.1); it += [blob(oval(x, y, 4, 4, 0, 7), '#a66fc4', '#6b3f8a', 1.2) for x, y in ((246, 120), (256, 86), (246, 62), (184, 48), (168, 136))]
    if words: it += [tx("its own DNA", 92, 170), tx('ring', 282, 74, 1), tx('moved gene', 296, 148, 2), tx('insulin', 284, 36)]
    return it
L_GERM = P(184, inside(False), "A bacterium with four things to name.", W=340)
PG = [('own DNA', (40, 168), (92, 122), 'the long, tangled grey thread', 'It carries about four thousand genes.', ['its own DNA', 'DNA of the bacterium', 'chromosome']), ('ring', (292, 60), (222, 70), 'the blue circle', 'It is copied along when the bacterium divides.', ['plasmid', 'DNA ring']), ('moved gene', (296, 164), (207, 110), 'the orange piece of the circle', 'It was cut out of human DNA.', ['human gene', 'insulin gene', 'gene']), ('insulin', (300, 22), (250, 60), 'the small purple dots', 'The bacterium builds it from the recipe in the orange piece.', ['protein', 'hormone'])]
def sticky():
    def cells(x, y, s, c): return [z for i, l in enumerate(s) for z in (sw(x + i * 19, y, 17, 19, c), tx(l, x + i * 19 + 8.5, y + 5))]
    it = [tx('end of the gene', 82, 120, 2), *cells(20, 88, 'G', '#f2c9a8'), *cells(20, 66, 'CTTAA', '#f2c9a8'), tx('end of the ring', 262, 120, 1), *cells(212, 88, 'AATTC', '#bcd0fa'), *cells(288, 66, 'G', '#bcd0fa'), ar(126, 88, 200, 88, 3, 3), tx('fits', 163, 106, 3)]
    return P(132, it + [tx('A pairs with T, and G pairs with C', 170, 40), tx('the same scissors cut both', 170, 20, 3)], "Two cut ends. At the end of the gene the lower strand sticks out with the letters T, T, A, A. At the end of the ring the upper strand sticks out with A, A, T, T. They pair, because the same scissors have cut both.", W=340)
STICKY = sticky()
def three():
    it = [*germ(58, 92, 1.15), *[blob(oval(x, y, 2.6, 2.6, 0, 6), '#a66fc4', '#6b3f8a', 1) for x, y in ((96, 104), (100, 88), (88, 74))], tx('bacteria', 60, 46), tx('make insulin', 60, 28, 1)]
    it += [L([(0, 0), (2, 22), (0, 44)], 168, 60, 0, 1, '#6b8f3a', 3), B([(0, 0), (12, 10), (26, 8), (22, -4), (10, -6)], 168, 74, 0, 1, GREENL, GREENE, 1.4), B([(0, 0), (-12, 10), (-26, 8), (-22, -4), (-10, -6)], 168, 78, 0, 1, GREENL, GREENE, 1.4), *[blob(oval(x, y, 10, 9, 0, 9), '#ffffff', '#a9b4c4', 1.6) for x, y in ((160, 110), (176, 112), (168, 122), (168, 104))], *[blob(oval(206 + i * 6, 96 + (i % 2) * 3, 5, 4.4, 0, 8), '#9ac06a', '#4f7f2f', 1.3) for i in range(4)], ln([[200, 84], [232, 110]], 2, 3), tx('cotton', 178, 46), tx('stops caterpillars', 176, 28, 1)]
    it += [*[z for x, y, r in ((262, 88, 20), (284, 84, -15), (306, 90, 30), (272, 104, -30), (296, 108, 10), (318, 102, -20)) for z in (B([(-10, 0), (-4, 4), (6, 3), (11, 0), (6, -3), (-4, -4)], x, y, r, 1, '#f2c14a', '#b98a1a', 1.3),)], tx('rice', 290, 46), tx('with vitamin A', 290, 28, 1)]
    return P(144, it, "Three uses of a moved gene. Bacteria make insulin. Cotton makes a protein that stops caterpillars. Yellow rice makes the stuff from which our body makes vitamin A.", W=346)
THREE = three()
RESIST = PLOT((0, 12, "years", 2), (0, 100, "% that can stand it", 20), [dict(line=[[0, 1], [2, 3], [3, 7], [4, 16], [5, 33], [6, 56], [7, 76], [8, 88], [10, 96], [12, 98]], c=2, w=3, smooth=True), dict(line=[[0, 1], [2, 1.4], [4, 2], [6, 3], [8, 5], [10, 8], [12, 12]], c=3, w=3, smooth=True), dict(text="only Bt cotton", at=[3.0, 62], c=2), dict(text="with a strip beside it", at=[9.2, 20], c=3)], "How many caterpillars out of a hundred can stand the protein, against years. Where only Bt cotton grows, it is 1 at the start, 33 after 5 years and 96 after 10. With a strip of ordinary cotton beside it, it is only 8 after 10 years.", w=350, h=230)

A4 = pack2("A4", year="bio-g9", sim="genemove", covers=["bio.gene-transfer", "bio.gene-crops"], prereq=["bio.cell-work", "bio.fermentation"], focus="cutting out a gene and letting another living thing read it, and asking whether we should",
  outcomes=["I can describe step by step how a gene is moved into a bacterium.",
            "I can say which cut ends fit, and work out how many copies there are after some hours.",
            "I can explain what changed bacteria, cotton and rice are good for.",
            "I can weigh up safety, fairness and ownership with facts from both sides."],
  hook="Until 1982 somebody with diabetes lived on pigs. Their bodies can't make enough insulin, so it was taken from the glands of slaughtered animals, more than fifty pigs for one person in one year. Today it comes from bacteria. They are fed on sugar in a steel tank and make **human** insulin, down to the last atom. How on Earth does a bacterium know how to make something that only humans need?",
  reveal="Somebody has given it the recipe. A gene is nothing but a recipe for a protein, written in DNA with four letters. And all living things on Earth use the same letters and read them in the same way. So a bacterium can read a human gene, a cotton plant a bacterial one, and rice a gene of maize. One needs scissors that cut DNA at the right place, glue, and a small ring of DNA as a carrier. All three come from bacteria themselves. This week you do it in the model, step by step. And then comes the harder question, which no laboratory can answer: where should we do it, who decides, and who gains?",
  core="A **gene** is a recipe for a protein. Enzymes cut it out of the DNA, and the **same** enzyme opens a small ring of DNA, a **plasmid**. The ends fit, and **ligase** glues them. The ring goes into a bacterium, which reads the gene and passes it on when it divides. In this way bacteria make **insulin**. Plants can get genes too: **Bt cotton** makes a protein against caterpillars, **golden rice** something for vitamin A. Whether a use is good has to be checked case by case: is it safe, does it last, and who gains?",
  chapter=[
    SEC("One alphabet for all",
        "The DNA in your cells is a very long thread with four kinds of building blocks: A, T, G and C. A **gene** is a piece of it, and its letters say in which order a protein has to be built. Oak, frog and bacterium have other recipes, but all write them in the same alphabet. That is why a recipe can be moved. Nature does so itself: bacteria swap genes all the time. What is new since **1973** is that people choose which gene goes where."),
    SEC("Cut and glue",
        "Bacteria defend themselves against viruses with enzymes that cut foreign DNA. Each of them cuts only at one certain word. *EcoRI*, for instance, looks for GAATTC. It doesn't cut straight, and so four letters stick out at each end. Another piece that was cut by the same enzyme has ends that fit: A finds T, and G finds C. Then the enzyme **ligase** glues the thread for good. Two enzymes, one to cut and one to glue, are the whole tool kit.",
        figure=STICKY),
    SEC("Six steps to insulin",
        "Besides their long DNA many bacteria have small rings of DNA, called **plasmids**. These make good carriers. The human gene is cut out (1), a ring is opened with the same enzyme (2), and both are glued (3). The ring is put into a bacterium (4). Few of them take it up, so the right ones have to be found. In the fermenter that one cell multiplies (5), and each daughter gets the ring. All of them make insulin. In the end it is taken out and cleaned (6), until nothing of the bacteria is left.",
        figure=SIX),
    SEC("In the field",
        "A bacterium in the soil makes a protein that kills certain **caterpillars**, but does nothing to us or to cattle. With its gene cotton makes the protein itself. India has grown such **Bt cotton** since 2002. At first farmers sprayed much less and harvested more. Later some caterpillars turned up that could stand the protein, and now spraying has gone up again. **Golden rice** has got two genes, so that its grains contain the yellow stuff from which we make vitamin A. Many children lack this vitamin. The rice has been ready for years, but hardly any is grown, because people argue about it in the courts.",
        figure=THREE),
    SEC("Should we?",
        "“For” or “against” is too simple. Useful questions are: Was it **tested**, and by whom? Can the gene get into wild plants with the **pollen**? Does it hurt insects that aren't meant? How long will it work, before pests get used to it? Who can **pay** for the seed, and may a farmer keep some for next year? Who **owns** it? In 1995 somebody in America got a patent on turmeric for wounds, which Indian grandmothers had used for ages. India objected, and two years later the patent was gone. Insulin, cotton and rice can each get a different answer.")],
  points=["A gene is a recipe for a protein, and all living things read the same four letters.",
          "The same enzyme cuts gene and ring, so that the ends fit. Ligase glues them.",
          "The bacterium makes the protein and passes the ring on to all its offspring.",
          "Bt cotton makes a protein against caterpillars. Pests can get used to it.",
          "Judge each case: tested, lasting, fair, and owned by whom?"],
  eqs=[("\\text{bacteria} = 2^{\\text{number of divisions}}", "From one cell, as long as food and room last."),
       ("\\text{A pairs with T} \\qquad \\text{G pairs with C}", "")],
  mis=[(NOGENES, "Every living thing has genes, tens of thousands of them in a tomato. With each tomato you eat millions of millions of copies. In a changed plant one or two have been added."),
       (EATEN, "Your stomach and gut take DNA apart into its building blocks, like that of every dal and every roti. You have eaten genes all your life and have never turned green."),
       (HUMANISH, "It has one recipe more among about four thousand of its own. It makes one more protein and is a bacterium in every other way.")],
  worked=[
    WX("Do the ends fit?", "The enzyme *EcoRI* leaves AATT sticking out, and *BamHI* leaves GATC. Somebody cuts the gene with *EcoRI* and the ring with *BamHI*. Will they join? What should she do?",
       [STEP("plan", "Write down what each end needs: A wants T, T wants A, G wants C, C wants G."),
        STEP("solve", "AATT needs TTAA on the other side."),
        STEP("solve", "The ring offers CTAG to it: A–C, A–T, T–A, T–G. Only two of four pairs are right."),
        STEP("solve", "So they don't hold. She has to cut both with the same enzyme."),
        STEP("check", "With *EcoRI* twice, the ring offers TTAA: all four pairs are right. Ligase can glue them.")],
       "No; cut both with the same enzyme", figure=STICKY),
    WX("How many after a night?", "One bacterium with the gene is put into broth at 6 in the evening. It divides every 30 minutes. How many are there at 2 in the morning? 1 million bacteria make 50 mg of insulin in a litre. How much is there at 2?",
       [STEP("plan", "Count the divisions, then take 2 as often times itself. Then compare with one million."),
        STEP("solve", "8 hours = 16 divisions, and $2^{16} = 65\\,536$."),
        STEP("solve", "$65\\,536 \\div 1\\,000\\,000 = 0.066$ of a million."),
        STEP("solve", "$0.066 \\times 50 = 3.3$ mg."),
        STEP("check", "The model shows 3.1 mg, because the room gets a little tight by then. Two hours later it is already 25 mg.")],
       "65,536 bacteria, about 3.3 mg",
       your_turn=(1, N(1, "o2", "A bacterium divides every 20 minutes. How many come from one in 2 hours?", 64, "", "2^(120/20)",
           ["How many divisions in 120 minutes?", "$120 \\div 20 = 6$.", "$2^6$.", "64."], "$2^6 = 64$."))),
    WX("How many pigs?", "One pig gives about 120 units of insulin that can be used. Somebody needs 40 units a day. How many pigs are that in a year? A tank of 10,000 litres with 50 mg in a litre gives how many units, if 1 mg has 28 units? For how many people is it enough for a year?",
       [STEP("plan", "First the need in a year, then divide."),
        STEP("solve", "$40 \\times 365 = 14\\,600$ units. $14\\,600 \\div 120 \\approx 122$ pigs."),
        STEP("solve", "Tank: $10\\,000 \\times 50 = 500\\,000$ mg, times 28 = 14 million units."),
        STEP("solve", "$14\\,000\\,000 \\div 14\\,600 \\approx 960$ people."),
        STEP("check", "One tank, filled once, does the work of more than a hundred thousand pigs. In fact more than half of it is lost in cleaning, but it is still a great many.")],
       "about 122 pigs; one tank is enough for about 960 people"),
    WX("Is this a good argument?", "On a poster stands: “Changed cotton is a success. In 2002 nobody in India grew it, and today more than 90% of the cotton fields have it.” Somebody replies: “It has failed. Today farmers spray as much as before.” Judge both.",
       [STEP("plan", "Ask of each: is it true, and does it prove what it is meant to prove?"),
        STEP("solve", "The first: true. That so many buy it shows that farmers expected something from it. But there is also hardly any other seed left to buy."),
        STEP("solve", "The second: spraying first went down a lot, and then up again, because other insects came and some caterpillars can now stand the protein."),
        STEP("solve", "What is missing in both: harvest, costs and income over all the years, compared with farms without it."),
        STEP("check", "A good judgment says what worked, for how long, for whom, and what one has learned: for example to plant strips of ordinary cotton.")],
       "Both pick one fact; the whole story needs harvest, costs and time")],
  problems=[
    # ---- Day 1: how a gene is moved ----
    D(1, C(1, "o1", "What is a **gene**?", [("A small cell inside each larger cell", "Each cell has thousands of genes."), ("*A piece of DNA, a recipe for a protein", "Yes."), ("A protein that swims in the blood", "The protein is what the recipe leads to."), ("A tiny animal", "It isn't alive by itself.")],
      ["Where are genes?", "In the DNA.", "What do they say?", "How a protein is built."], "A piece of DNA, a recipe for a protein.")),
    D(1, LABEL(2, "o1", "A bacterium with a moved gene. Name what you see.", L_GERM, PG,
      ["Which one is the long grey thread?", "Its own DNA.", "What was added?", "The ring carries an orange piece. What do the dots come from?"], "Own DNA, ring, moved gene, insulin.", extra=["nucleus"])),
    D(1, O(2, "o1", "Put the steps to insulin from bacteria in order.", ["Cut the human gene out of the DNA", "Open a ring with the same enzyme", "Glue gene and ring", "Put the ring into a bacterium", "Let it multiply in a fermenter", "Take out the insulin and clean it"],
      ["What is the first thing you need?", "The gene.", "What carries it into the bacterium?", "The ring. What has to happen to both before?"], "Cut, open, glue, put in, multiply, clean.")),
    D(1, C(2, "o1", "What is the enzyme **ligase** for?", [("It cuts DNA at one certain word", "Other enzymes do that."), ("*It glues two pieces of DNA", "Yes."), ("It builds insulin", "The bacterium does, by reading the gene."), ("It kills bacteria without the gene", "That is done in other ways.")],
      ["After cutting, the ends find each other.", "But they are held only loosely.", "What is missing?", "Something that closes the gaps."], "Scissors cut, ligase glues.")),
    D(1, S(2, "o1", "Somebody explains insulin from bacteria. Which line is wrong?", ["The gene is cut out of human DNA.", "It is put into a ring from a bacterium.", "The bacterium reads it and builds insulin.", "The bacterium turns into a human cell."], 3, "It gets a single recipe more among thousands of its own. It stays a bacterium.",
      ["How many genes does a bacterium have?", "About four thousand.", "How many were added?", "One. Does this make it human?"], "Line 4: it stays a bacterium.")),
    D(1, X(3, "o1", "Why can a bacterium read a human gene at all? And why would it be no use to give the bacterium the finished insulin instead of the gene?",
      "All living things write their recipes with the same four letters and translate them into protein by the same rules. For the bacterium a human gene looks like one of its own. Its ribosomes read it and put together the same protein as our cells do. If it got only finished insulin, there would be exactly as much as was put in, and it would be used up or broken down. The bacterium can't work backwards from a protein to the recipe. But with the gene it can make insulin again and again, and when it divides, both daughters get a copy of the gene. So one gene becomes millions of millions of small workshops.",
      ["All living things use the same letters and rules.", "The ribosomes of the bacterium read the gene.", "A finished protein can't be copied.", "A gene is passed on at each division."],
      ["What is the same in all living things?", "The four letters, and how they are read.", "What happens to a gene when a cell divides?", "It is copied. And what happens to a protein?"],
      "The code is the same everywhere, so it can read the gene. Protein can't be copied, but a gene is copied with each division.")),
    D(1, N(3, "o1", "Your DNA has 3,000 million pairs of letters. The gene for insulin takes up 1,430 of them. If your DNA were a row of books with 1.5 million letters each, how many books would it be?", 2000, "", "3000/1.5",
      ["Divide all letters by those in one book.", "$3000 \\div 1.5$ (both in millions).", "2000 books.", "The gene would be about half a page in one of them."], "2000 books, and the gene for insulin is about half a page. The scissors have to find exactly this place."), ch=True),
    # ---- Day 2: ends that fit, copies, uses ----
    D(2, F(C(1, "o2", "An end sticks out with the letters **AGCT**. Which end fits onto it?", [("AGCT", "A doesn't pair with A."), ("*TCGA", "Yes: A–T, G–C, C–G, T–A."), ("GATC", "A doesn't pair with G."), ("CCCC", "Only G would fit onto C.")],
      ["A pairs with T.", "G pairs with C.", "Go letter by letter: A–?, G–?, C–?, T–?", "T, C, G, A."], "Letter by letter: TCGA."), figure=STICKY)),
    D(2, N(2, "o2", "An enzyme cuts at a word of 6 letters. At each place there are 4 possible letters. In how many letters of random DNA does the word turn up once, on average?", 4096, "", "4^6",
      ["How many different words of 6 letters are there?", "$4 \\times 4 \\times 4 \\times 4 \\times 4 \\times 4$.", "$4^3 = 64$, and $64 \\times 64$.", "4096."], "$4^6 = 4096$. So human DNA gets cut into nearly a million pieces.")),
    D(2, N(2, "o2", "Only 1 in 10,000 bacteria takes up the ring. In a drop there are 50 million. How many have the ring?", 5000, "", "50000000/10000",
      ["Divide the number by 10,000.", "$50\\,000\\,000 \\div 10\\,000$.", "Cross out four zeros.", "5000."], "5000. One of them is enough, because it multiplies.")),
    D(2, C(2, "o3", "What does the added gene do in **Bt cotton**?", [("It makes the cotton whiter", "That wasn't the aim."), ("It kills all the insects that come near the field", "It works only in those that eat the plant, and mostly in caterpillars."), ("*The plant makes a protein that kills certain caterpillars", "Yes."), ("It makes the plant grow without water", "No plant can do that.")],
      ["Where does the gene come from?", "From a bacterium in the soil.", "What does this bacterium make?", "A protein that kills caterpillars. And the cotton now?"], "It builds the protein of the soil bacterium in its own leaves.")),
    D(2, C(2, "o3", "Why was insulin from bacteria better than insulin from pigs?", [("It tastes better and can be eaten with food", "It is injected."), ("*It is the human kind, and there is enough", "Yes: pig insulin differs in one building block."), ("It works without food", "No."), ("One dose lasts for a whole lifetime", "It has to be given every day.")],
      ["Is insulin from a pig the same as yours?", "Nearly: one building block is different.", "How much could one get?", "Only as much as pigs were slaughtered."], "It is the human protein, and its amount doesn't depend on pigs.")),
    D(2, X(3, "o3", "A cousin says: “I won't eat anything with genes in it.” Another says: “Anything that has been changed is automatically safe, because scientists made it.” Answer both in a friendly way, with facts.",
      "To the first: then there would be nothing left but water and salt. Each tomato, each grain of rice and each chickpea has tens of thousands of genes in each of its cells. We eat them with every meal and digest them like the rest. In a changed plant there are one or two more. To the second: that somebody made it is no proof. Each new plant has to be tested by itself: is the new protein harmless, can it cause an allergy, what does it do to insects and wild plants? For the food that is sold today such tests have been done, and no harm was found. For the next one they have to be done again. So one should neither be afraid of all of them nor trust them blindly.",
      ["All food from living things contains genes.", "They are digested.", "Each new kind has to be tested by itself.", "A fair end: neither fear of all nor blind trust."],
      ["What in your kitchen has no genes at all?", "Salt and water.", "Does being made by scientists prove that it is safe?", "No. What does?"],
      "All food has genes, and we digest them. But each changed plant needs its own test.")),
    D(2, N(3, "o2", "A gene is cut out with an enzyme, and the ring is opened. When they are glued, 1 ring in 5 gets the gene, and in half of these it sits the wrong way round and can't be read. Then 1 bacterium in 2000 takes up a ring. How many of 10 million bacteria will make insulin in the end?", 500, "", "10000000/2000/5/2",
      ["How many take up any ring?", "$10\\,000\\,000 \\div 2000 = 5000$.", "One in five has the gene: 1000.", "Half of them the right way round: 500."], "500 of 10 million. So finding the right ones is most of the work."), ch=True),
    # ---- Day 3: the model ----
    MODEL(C(2, "o2", "Cut the gene with *EcoRI* and try all three enzymes for the ring, with glue. When does insulin appear?", [("With each of them", "Look at the ends with BamHI."), ("*Only with *EcoRI*", "Yes: the same scissors, the same ends."), ("Only with *BamHI*", "Its ends are GATC, and they don't fit AATT."), ("With none of them", "Try EcoRI twice.")],
      ["Set the time to 10 hours, so that you would see insulin.", "Change only the scissors for the ring.", "Watch the two rows of letters.", "They pair only with EcoRI."], "Only the same enzyme leaves ends that fit.")),
    MODEL(N(1, "o2", "Use the same scissors twice, with glue. How many milligrams of insulin are in a litre after **9 hours**?", 10.4, "", "10.4",
      ["Set the time to 9 hours.", "Read the yellow box.", "A little more than 10.", "10.4."], "10.4 mg. Half an hour later it is 17 mg.", tol=0.03)),
    D(3, N(2, "o2", "At hour 3 there are 64 bacteria. By which **factor** does their number grow until hour 6?", 64, "", "2^6",
      ["How many divisions in 3 hours?", "6, one every half hour.", "$2^6 = 64$.", "$64 \\times 64 = 4096$, and the model shows 4 thousand."], "64 times as many: in equal times the same factor.", tol=0.03), usesModel=True),
    D(3, C(2, "o2", "Set the glue to “none”, with the same scissors twice. What do the bacteria do?", [("They don't grow", "Look at the number below them."), ("They make half as much insulin", "Look at the curve."), ("*They multiply, but make no insulin", "Yes: the gene isn't in their ring."), ("They make insulin later", "The line stays at zero.")],
      ["Do the bacteria need the human gene to live?", "No.", "Is it in the ring?", "Without glue it has fallen out again."], "They live as well as before, but the recipe is missing.")),
    D(3, K(3, "o2", "Which graph shows the **insulin** from hour 0 to hour 8, when gene and ring fit?", "insulin (up) against time (across)", ["rising-line", "rising-curve-up", "rising-curve-down", "flat"], "rising-curve-up",
      "Yes: hardly anything for hours, and then steeper and steeper.", {"rising-line": "Then each hour would bring the same amount.", "rising-curve-down": "It would begin steeply and get flatter.", "flat": "That is the curve when the ends don't fit."},
      ["How much is there after 4 hours?", "0.01 mg.", "After 6 hours 0.2, and after 8 hours 3.1.", "Each time about 15 times as much."], "Doubling always gives a curve that gets steeper and steeper.")),
    D(3, F(N(2, "o3", "The graph shows how caterpillars got used to the protein in Bt cotton. Where only Bt cotton grew, 33 of 100 could stand it after 5 years. How many **times** as many were there as with a strip of ordinary cotton after **10** years, if it was 96 of 100 then?", 12, "", "96/8",
      ["Read the lower curve at 10 years.", "8 of 100.", "$96 \\div 8$.", "12 times."], "$96 \\div 8 = 12$ times as many.", tol=0.06), figure=RESIST)),
    D(3, X(3, "o3", "Look at the graph again. Explain why caterpillars get used to the protein at all, and why it helps to sow a strip of **ordinary** cotton beside the field, although caterpillars eat it.",
      "Among thousands of caterpillars there are a few that can stand the protein, by chance. In a field with Bt cotton alone all the others die, and only these few are left. They mate with each other, and nearly all their young can stand it too. So their share rises from year to year, until the cotton is no longer protected. In the strip of ordinary cotton caterpillars of the common kind survive, and there are very many of them. The few others then mostly mate with these, and most of the young can't stand the protein. They die on the Bt cotton. So a small loss in the strip keeps the protection of the whole field going for many years.",
      ["A few caterpillars can stand it by chance.", "All the others die, so these have the field for themselves.", "In the strip many common ones survive.", "They mate with the few, and most of the young are common again."],
      ["Are all caterpillars alike?", "No, a few can stand the protein.", "Who is left in a field with Bt cotton alone?", "Just these. With whom do they mate if there is a strip beside it?"],
      "Only those that can stand it survive and breed. In the strip common ones survive, mate with them, and keep their share small."), ch=True),
    # ---- Day 4: the investigation, and judging ----
    D(4, DATA(2, "o1", "Use your own table. Plot the height of the white layer against the spoons of banana juice, and draw the best straight line. By how many millimetres does the layer grow with each further spoon?", "slope", 0, 1, 2.6, "mm",
      ["Spoons go across, height goes up.", "Draw a straight line through the middle of the points.", "Gradient = rise ÷ run.", "The gradient is {value} mm for each spoon."], "Each further spoon of juice gives about {value} mm more of white threads.", tol=0.12)),
    D(4, C(2, "o1", "What is the **washing-up liquid** for when you take DNA out of a banana?", [("To make the banana smell nice", "It isn't for the smell."), ("To colour the DNA white", "It is white by itself."), ("*To break open the skins of the cells", "Yes: these are made of fat, and soap dissolves it."), ("To cut the DNA into pieces", "Scissors enzymes do that.")],
      ["Where is the DNA at first?", "In the nucleus, inside the cell.", "What is the skin of a cell made of?", "Mostly of a kind of fat. What dissolves fat?"], "Soap opens the cells, and the DNA comes out.")),
    TOOL(C(2, "o1", "How could you check that the white threads really need the soap?", [("Look at them for longer through a lens", "This tells you nothing about the soap."), ("*Do it once more without soap, and compare", "Yes: this is the control."), ("Use twice as much soap", "Then you still have no glass without it."), ("Ask somebody who knows", "You can test it yourself.")],
      ["What should be different in the second glass?", "Only the soap.", "And the rest?", "Everything stays the same."], "One glass without soap, all else equal.")),
    D(4, M("A model shows the cotton of one district. Judge with the numbers.",
      [N(2, "o4", "By how many per cent did spraying fall from 2002 to 2006?", 60, "%", "(10-4)/10*100",
         ["Fall ÷ start.", "$10 - 4 = 6$.", "$6 \\div 10$.", "60%."], "$6 \\div 10 = 60\\%$."),
       C(2, "o4", "Which sentence fits the whole table?", [("Bt cotton has solved the problem for good", "Look at 2014."), ("Bt cotton has never helped", "Look at 2006."), ("*It helped a lot at first and less later on", "Yes."), ("It has nothing to do with caterpillars", "Look at the last column.")],
         ["What happened up to 2006?", "Less spraying, more cotton.", "And up to 2014?", "More spraying again, and more caterpillars that can stand it."], "First a clear gain, then pests got used to it.")],
      table=TABLE(["Year", "Sprayed (times)", "Cotton (kg for each hectare)", "Caterpillars that can stand it"], [["2002", "10", "300", "under 1%"], ["2006", "4", "520", "1%"], ["2010", "5", "500", "8%"], ["2014", "9", "510", "40%"]]))),
    D(4, C(2, "o4", "In 1997 the American patent on **turmeric** for wounds was taken back. On what ground?", [("Turmeric turned out to be poisonous", "It isn't."), ("*India had used it for ages: no invention", "Yes: old books proved it."), ("Patents on plants are forbidden all over the world", "They aren't, everywhere."), ("The colour was wrong", "That has nothing to do with it.")],
      ["What can be patented?", "Something **new** that somebody has invented.", "Was it new?", "No: grandmothers have known it for hundreds of years."], "Only something new can be patented. This was old knowledge.")),
    D(4, X(3, "o4", "A village may choose: **Bt** seed, which costs more and has to be bought each year, or ordinary seed, which farmers can keep from their own harvest. Name two reasons for each, and one thing you would want to find out before you decide.",
      "For Bt seed: fewer caterpillars, so less is lost, and farmers have to spray less, which saves money and protects their health. In a year with many caterpillars this can decide everything. For ordinary seed: it costs little, and nobody has to borrow money for it. Farmers can keep seed from plants that suit their soil, and many kinds stay alive. They also don't depend on one company. Before I decide, I would want to know how many caterpillars there are in our district and whether they can already stand the protein. If most of them can, the village would pay more for nothing. I would also ask farmers near by what they have earned with each kind over several years. One could sow both side by side on a small field first.",
      ["A reason for Bt seed: less loss, or less spraying.", "A second reason for Bt seed, or details of the first.", "Two reasons for ordinary seed: cost, own seed, variety, independence.", "A useful question, for example whether pests are used to it already."],
      ["What does the farmer save with Bt seed?", "Spraying and losses.", "What does he save with ordinary seed?", "The price of seed every year. What could make Bt seed useless?"],
      "Bt: less loss and less spraying. Ordinary: cheap, own seed, many kinds. Ask first whether the caterpillars are used to it.")),
    D(4, X(3, "o4", "Work out four rules by which a country should decide about a new plant with a moved gene. For each rule, say whom or what it protects. Then test your rules on golden rice.",
      "First: no harm. The plant is tested for poison and allergy before anybody eats it. This protects those who eat it. Second: look at the surroundings. Pollen and insects are watched in small fields first. This protects wild plants, bees and neighbours. Third: be open. All results are published, and food is labelled, so everybody can decide for himself. This protects trust. Fourth: be fair. Poor farmers can get the seed and keep some, and nobody may own what villages have known for ages. Golden rice: it has been tested and no harm was found, so the first rule is met. Rice mostly pollinates itself, so little pollen gets away, but wild rice nearby has to be watched. The inventors have said that poor farmers may have the seed free and keep it, so it is fair. What remains is the question whether it helps more than vegetables and vitamin drops, and it costs little to try both.",
      ["Four rules that differ from each other.", "For each, whom or what it protects.", "Golden rice: says which rules are met.", "Golden rice: names something that is still open."],
      ["Who eats it, and who lives beside the field?", "Two rules follow from this.", "Who pays, and who gets to know the results?", "Two more. Now go through them with golden rice."],
      "For example: safe to eat, safe for the surroundings, open results, fair access. Golden rice meets most of them; whether it is needed is open."), ch=True)],
  exit=[
    C(1, "o1", "What carries the gene into the bacterium?", [("A drop of insulin", "Insulin is what comes out in the end."), ("*A small ring of DNA", "Yes: a plasmid."), ("A human cell", "It would be far too large."), ("Ligase", "It is the glue.")],
      ["What do many bacteria have besides their long DNA?", "Small rings.", "What was glued into one?", "The gene."], "A ring of DNA, a plasmid."),
    C(2, "o2", "Why does one cut gene and ring with the **same** enzyme?", [("It is cheaper", "That isn't the reason."), ("Only one enzyme is known", "There are hundreds."), ("*Then the ends that stick out fit each other", "Yes."), ("Two enzymes would eat each other up", "They wouldn't.")],
      ["What does each enzyme leave at the cut?", "Its own four letters.", "When do two ends pair?", "When each A finds a T and each G a C."], "The same scissors leave matching ends."),
    N(2, "o2", "A bacterium with the gene divides every 30 minutes. How many are there after 5 hours, from a single one?", 1024, "", "2^(5*60/30)",
      ["How many divisions in 5 hours?", "10.", "$2^{10}$.", "1024."], "$2^{10} = 1024$."),
    C(2, "o3", "Golden rice was made for children who don't get enough of something. Of what?", [("Iron", "It is for something else."), ("*Vitamin A", "Yes: its yellow colour is turned into this vitamin."), ("Protein", "Dals help there."), ("Salt", "No.")],
      ["What makes carrots and mangoes orange?", "A stuff called carotene.", "What does our body make of it?", "A vitamin for the eyes."], "Vitamin A, made from the yellow stuff."),
    X(2, "o4", "“Plants with moved genes should be forbidden.” – “They should be allowed everywhere.” Say why neither sentence is a good rule, and what a better one would look like.",
      "Each plant is different. One may save children's eyes, another may bring hardly any gain, and a third might harm insects. If all were forbidden, good ones would be lost, and nobody would even look. If all were allowed, harmful ones could get out, and pollen can't be called back. Better: each one is tested by itself, for people and for the surroundings. The results are open to all, and farmers can afford it. Then one decides and keeps watching.",
      ["Plants with moved genes differ from each other.", "Forbidding all: good ones are lost.", "Allowing all: harm can't be undone.", "Better: test case by case, in the open."],
      ["Is golden rice the same as Bt cotton?", "No, they have different genes and aims.", "What would be lost by forbidding all?", "The good ones. And what is the risk of allowing all?"],
      "They differ, so decide case by case: tested, open, fair, and watched afterwards.")],
  prediction=PRED("hours", "A single bacterium has got a ring with the human gene. It divides **every half hour**. After **6 hours** there are about 4,000 of them, and they have made **0.2 mg** of insulin in a litre.",
      "3.1 mg: 15 times as much! Two hours are four divisions, and $2 \\times 2 \\times 2 \\times 2 = 16$. The little that is missing is because the room begins to get tight. Whoever thinks in equal steps expects 0.27 mg. With doubling, nearly everything happens at the very end. Now change one pair of scissors and watch what becomes of it.",
      "On the left above is the human gene with its cut ends, and beside it the ring from a bacterium. Below is a drop with bacteria. Purple dots are insulin. On the right you see how much insulin there is.",
      frm=6, to=8, set={"gene": 0, "ring": 0, "glue": 1}, question="In 6 hours they have made 0.2 mg. How many milligrams of insulin are in a litre after **8 hours**?", caption="From hour 6 to hour 8, with gene and ring cut by the same enzyme."),
  inv=INV("How much DNA is in a banana?",
      "Strained banana juice: 1, 2, 3 and 4 tablespoons", "Height of the white, cloudy layer after ten minutes, in millimetres",
      ["The same juice from one banana", "The same narrow glasses", "Just as much cold sanitiser as juice in each glass"],
      ["An adult puts clear liquid hand sanitiser with at least 60% alcohol into the freezer for two hours. It must be liquid, not a gel.", "Mash half a ripe banana with 100 mL of water, half a teaspoon of salt and two teaspoons of washing-up liquid. Stir slowly, without foam, for three minutes.", "Strain it through a tea strainer or a cloth.", "Put 1, 2, 3 and 4 tablespoons of the juice into four narrow glasses.", "Tilt each glass. Let an adult pour the same amount of ice-cold sanitiser slowly down its side, so that it floats on top.", "Don't stir. Wait for ten minutes and watch the border between the two.", "Measure how high the white, stringy layer is. Write it down.", "Lift some of the threads out with a toothpick. That is DNA, from millions of cells."],
      "Sanitiser burns easily: keep it far from every flame, and let only an adult handle it. Don't drink anything of this. Open a window. Pour everything down the sink with plenty of water afterwards.",
      [("Banana juice", "tablespoons"), ("White layer", "mm")],
      "Does twice the juice give twice the layer? What was the job of the soap, of the salt and of the cold alcohol? Each thread is many DNA threads together: why can't you see a single one? Do you eat DNA when you eat a banana?"),
  sample=[[1, 3], [2, 6], [3, 8], [4, 11]],
  vocab=[("Gene", "A piece of DNA with the recipe for a protein."), ("DNA", "The long thread with four letters that carries all recipes of a living thing."), ("Plasmid", "A small ring of DNA in a bacterium."), ("Restriction enzyme", "It cuts DNA at one certain word."),
         ("Ligase", "The enzyme that glues pieces of DNA."), ("Genetic modification", "Changing a living thing by adding, removing or changing a gene."), ("Bt cotton", "Cotton with a bacterium's gene against caterpillars."), ("Patent", "The right to be the only one to sell an invention for some years.")],
  judge=J("A class discusses whether changed rice may be sold at the market.",
      "Farah: “I would like to see the tests, and a label on the sack. Then everybody can decide.”",
      "Rohit: “It has genes in it. Ordinary rice has none, and so ordinary rice is safer.”",
      "a", "Farah asks for what one needs for a fair decision: tests, and the chance to choose. Rohit's reason is false. Ordinary rice has about forty thousand genes in each cell, and the changed one has two more. One may well prefer ordinary rice, for instance because it is cheaper or because one wants to keep one's own seed. But that there are no genes in it is no reason, because it isn't true.", mis=NOGENES),
  puzzle=("In 1980 the highest court of the United States had to answer an odd question: can a living thing be an **invention**? Ananda Chakrabarty, born in West Bengal, had put several rings of DNA from different bacteria into a single one. His bacterium could eat oil, and he wanted a patent on it, as for a new engine. The office said no: nobody invents living things. Five judges were for him, and four against. What would you have said, and what did their answer start?",
      "The five said: what counts isn't whether it lives, but whether a human being made it. Such a bacterium had never existed in nature, so it was his. The four said: a law on machines wasn't made for living things, and such a large question belongs in a parliament. Both had good reasons. After this, companies put very much money into the new field, and medicines like insulin from bacteria came quickly. But soon there were patents on seeds as well, and farmers in America were taken to court because they had sown what they had harvested. India chose another way. Here plants can't be patented, and a law of 2001 gives farmers the right to keep, sow and swap seed from their own harvest. And his bacterium? It was hardly ever used in the sea. Those that live there already do the job better."),
  unit_set=dict(title="Unit 5 review: cycles and biotechnology", intro="Mixed problems from the whole unit: water, carbon, oxygen and nitrogen on their way round, microbes at work, and moved genes. Several need ideas from more than one lesson.",
    problems=[
      C(1, "unit", "Which of these brings **extra** carbon dioxide into the air, beyond the natural round?", [("A cow that breathes out", "Her carbon came out of the air with the grass."), ("A dead leaf that rots", "Its carbon came out of the air last spring."), ("*A lorry that burns diesel", "Yes: this carbon was underground for millions of years."), ("A loaf of bread in the oven", "The wheat took its carbon out of the air.")],
        ["Where was the carbon of each of them a year ago?", "In three cases it was in the air.", "And in the fourth?", "Deep under the ground."], "Only carbon from underground comes on top.", topic="bio.carbon-cycle"),
      O(2, "unit", "A nitrogen atom travels from the air into the insulin of a fermenter. The sugar broth gets its nitrogen from soya. Put the stations in order.", ["Nitrogen gas in the air", "Ammonia in a root knob of soya", "Protein in a soya bean", "Broth in the fermenter", "Insulin in a bacterium"],
        ["Who can bind the gas?", "Bacteria in the root knobs.", "What does the plant build with it?", "Protein. What is made of the beans?"], "Air, root knob, bean, broth, insulin.", topic="bio.nitrogen-cycle"),
      N(2, "unit", "A hill with forest lets 15 mm of 60 mm of rain run off. After the trees are felled it is 42 mm. By how many litres does this raise what runs off **one square metre**?", 27, "", "42-15",
        ["1 mm on one square metre is 1 litre.", "$42 - 15$.", "27 mm.", "27 litres."], "$42 - 15 = 27$ litres from each square metre: 270 cubic metres from a hectare.", topic="bio.water-cycle"),
      C(2, "unit", "A biogas plant and a rotting lake have something in common. What?", [("Algae make gas in both of them in the light", "There is no light in a biogas plant."), ("*Bacteria break down remains without oxygen", "Yes: one is built for it, in the other it happens by itself."), ("Both give clean drinking water", "Neither does."), ("Both need nitrogen gas from the air", "They don't.")],
        ["What lies at the bottom of the lake?", "Dead algae.", "What goes into a biogas plant?", "Dung and waste. Who breaks it down, and with how much oxygen?"], "Bacteria at work without oxygen.", topic="bio.enzymes-clean"),
      S(2, "unit", "Somebody compares curd and insulin from bacteria. Which line is wrong?", ["In both, bacteria need warmth and food.", "In both, they double as long as nothing runs short.", "In both, a human gene was put into them.", "In both, it has to be kept clean of other microbes."], 2, "Curd bacteria are as nature made them. Only those that make insulin carry a human gene.",
        ["How long have people made curd?", "For thousands of years.", "Since when can one move a gene?", "Since 1973. So which line can't be true of curd?"], "Line 3: only the insulin bacteria have got a gene.", topic="bio.gene-transfer"),
      N(3, "unit", "Someone burns 2 litres of petrol a day, and each gives 2.3 kg of carbon dioxide. A neem tree takes up 25 kg in a year. How many trees would take up what this person sets free in a year?", 67, "", "2*2.3*365/25",
        ["How much in a day?", "$2 \\times 2.3 = 4.6$ kg.", "In a year: $4.6 \\times 365 = 1679$ kg.", "$1679 \\div 25 = 67$."], "$1679 \\div 25 = 67$ trees, and only as long as they grow. Taking the bus helps at once.", topic="bio.carbon-cycle"),
      X(3, "unit", "A company offers rice with root knobs: genes were moved into it, so that bacteria bind nitrogen on its roots, as they do on moong. It doesn't exist yet. Explain with the nitrogen cycle what it would change for farmers and for lakes, and name two things you would want to have tested first.",
        "Rice takes its nitrogen from the soil as nitrate, and farmers pay for fertiliser. If bacteria on its roots bound nitrogen from the air, farmers could save a large part of it. Works would use less energy and set less carbon dioxide free. Less nitrate would be washed out, so there would be fewer blooms of algae, and fish would have oxygen. But the plant has to feed the bacteria with sugar, so the harvest might be smaller. This I would test first, in fields beside ordinary rice. Second, I would test whether the genes get into wild rice with the pollen and turn it into a strong weed. I would also ask who owns the seed, and whether farmers may keep some.",
        ["Nitrogen would be bound from the air, so less fertiliser.", "Less nitrate in the water, so fewer blooms and more oxygen.", "First test, for example the harvest or safety to eat.", "Second test, for example pollen and wild rice."],
        ["Where does rice get its nitrogen today?", "From fertiliser in the soil.", "Where does a part of it end up?", "In the lake. What could go wrong with the new rice?"],
        "Less fertiliser and cleaner lakes, but perhaps a smaller harvest and genes in wild rice: test both first.", topic="bio.gene-crops"),
      N(3, "unit", "In a fermenter bacteria double every 40 minutes. At 8 o'clock there are 0.5 g in a litre. Each gram of bacteria costs 2 g of sugar, and there are 15 g of sugar in a litre. After how many **hours** is the sugar used up?", 2.67, "h", "4*40/60",
        ["How many grams of new bacteria can be made from 15 g of sugar?", "7.5 g. So they can grow up to $0.5 + 7.5 = 8$ g.", "From 0.5 to 8 g: 16 times as many, which is 4 doublings.", "$4 \\times 40 = 160$ minutes = 2.67 hours."], "4 doublings of 40 minutes: 160 minutes, or 2.67 hours. At twenty to eleven it is over.", topic="bio.fermentation")]),
  additional=[ADD("Soya, maize and rice: for and against", "IGCSE 21.3",
      "Cambridge asks for both sides, with soya, maize and rice as examples.\n\n**What is done.** Some **soya** and **maize** has got a gene that lets it survive a weed killer. The farmer sprays the whole field, and only the weeds die. Other maize makes the Bt protein against caterpillars, as cotton does. Some **rice** has got genes for the stuff from which we make vitamin A.\n\n**For.** Less is lost to weeds and insects, so more food grows on the same land. Maize with Bt needs less spraying against insects. Less ploughing keeps soil in its place. Rice with vitamin A could protect children's eyes.\n\n**Against.** If the same weed killer is used every year, weeds appear that can stand it, and more has to be sprayed. Seed costs more and is often bought anew each year. Fields with one single kind have fewer wild plants and insects. Pollen can carry the new gene to wild relatives, if there are any nearby.\n\nIn an exam give a point for each side, and say **why** it is one.",
      problems=[
        C(2, "o4", "A farmer grows soya that survives a weed killer, and sprays the same one for ten years. What is most likely to happen?", [("The soya turns into a weed by itself", "It stays soya."), ("All weeds have died out for ever", "New seeds come with the wind, and a few plants can stand the spray."), ("*Weeds appear that can stand the weed killer", "Yes: only these survive and make seeds."), ("The soil gets richer from the weed killer", "It isn't plant food.")],
          ["Are all weeds alike?", "No, a few can stand the spray by chance.", "Who is left to make seeds?", "Only these. What grows in the next years?"], "The spray selects the few that can stand it, as Bt does with caterpillars."),
        N(2, "o4", "On a field caterpillars eat 18% of ordinary maize and 3% of maize with Bt. Each would give 5000 kg without any damage. How many kilograms more does the Bt field give?", 750, "kg", "5000*(0.18-0.03)",
          ["How much is left of the ordinary maize?", "$5000 \\times 0.82 = 4100$ kg.", "And of the maize with Bt?", "$5000 \\times 0.97 = 4850$ kg. Now take the difference."], "$4850 - 4100 = 750$ kg. Whether it pays depends on what the seed costs.")])],
  toolkit=("Handling information", "When people argue about genes, you hear many sentences that sound like facts. Sort them into three heaps. **Facts** can be checked: “more than 90% of India's cotton fields have it.” **Claims** go further than the facts: “so it is a success.” **Values** say what matters to somebody: “farmers should own their seed.” Ask of a fact: who measured it, when, and how? Ask of a claim: what else could explain it? And of a value: who would see it differently, and why? A good judgment uses all three and says which is which."))

set_topics(A4, {"o1": "bio.gene-transfer", "o2": "bio.gene-transfer", "o3": "bio.gene-crops", "o4": "bio.gene-crops"})
