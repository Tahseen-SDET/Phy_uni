"""Grade 9 Biology, X4 What food is made of (ICSE 9, practical work; IGCSE 4.1; CBSE Class 6 in part).
Two concepts: carbohydrates, proteins and fats as molecules, built from small parts; the tests for starch, sugar, protein, fat and vitamin C.
Facts: starch turns iodine blue-black; Benedict's solution goes from blue to brick red with glucose, fructose and lactose when heated, not with table sugar;
biuret turns violet with protein; fat in alcohol turns milky in water; vitamin C takes the colour out of DCPIP. Lind's trial: HMS Salisbury, 1747; lemon
juice for the whole navy from 1795. Written from ICSE's and Cambridge's syllabuses; no textbook was used."""
from lib import *
from draw import P, ar, box, circ, dot, gl, ic, ln, set_topics, sw, tx
from bio import *
from biog9x01 import L_

SWEET = "Benedict's solution shows every kind of sugar."
COLD = "Benedict's solution works cold as well."
STAYS = "Cooking makes no difference to what is in the food."
SUGC, SUGE, FAT, FATE, PROT = '#f2b84b', '#9a6a10', '#f0d77a', '#9c7c1c', ['#7f9fe0', '#e08a7f', '#8fc98a', '#c79be0', '#e0c06a', '#7fc7cf']

# ---------- pictures ----------
def hexa(x, y, r=10, c=SUGC, e=SUGE): return blob([(x + r * ((1 - f) * cos(pi / 3 * i) + f * cos(pi / 3 * i + pi / 3)), y + r * ((1 - f) * sin(pi / 3 * i) + f * sin(pi / 3 * i + pi / 3))) for i in range(6) for f in (.06, .5, .94)], c, e, 1.8)
def chain(x, y, n, r=10, dy=0): return [ln([[x, y], [x + (n - 1) * 2.3 * r, y + (n - 1) * dy]], 5, 2)] + [hexa(x + i * 2.3 * r, y + i * dy, r) for i in range(n)]
def fat(x, y, k=1.0): return [L_([(x + 8 * k, y + d * k), (x + 22 * k, y + (d + 4) * k), (x + 36 * k, y + (d - 4) * k), (x + 50 * k, y + (d + 4) * k), (x + 64 * k, y + (d - 4) * k), (x + 78 * k, y + (d + 2) * k)], FATE, 3.4) for d in (-17, 0, 17)] + [blob(roundbox(x - 7 * k, y - 25 * k, 15 * k, 50 * k, 5), FAT, FATE, 2)]
def protein(x, y, n=9, k=1.0):
    pts = [(x + i * 15 * k, y + 9 * k * sin(i * .9)) for i in range(n)]
    return [L_(pts, '#33425c', 2)] + [blob(oval(a, b, 7.4 * k, 7.4 * k, n=8), PROT[(i * 5 + i // 3) % 6], '#33425c', 1.5) for i, (a, b) in enumerate(pts)]
MOLS = P(206, [hexa(26, 176, 11), tx('glucose', 74, 176), *chain(120, 176, 2, 11), tx('table sugar', 204, 176), *chain(18, 142, 8, 10), tx('… starch: thousands', 260, 142, 2), ln([[6, 122], [336, 122]], 4, 1),
           *protein(18, 94), tx('… protein: 20 kinds', 236, 94, 2), ln([[6, 70], [336, 70]], 4, 1), *fat(20, 34, .95), tx('fat: 1 glycerol and', 196, 44, 2), tx('3 fatty acids', 196, 26, 2)],
         "Molecules as small pictures. A single hexagon is glucose, two joined are table sugar, and a long chain of them is starch. A chain of balls in many colours is protein. A short bar with three long tails is fat.", W=346)
def tube(x, y, c, h=54, w=20, level=.66): return [blob([(x - w / 2 + 1, y + h * level), (x - w / 2 + 1, y + 7), (x - w / 4, y + 1), (x + w / 4, y + 1), (x + w / 2 - 1, y + 7), (x + w / 2 - 1, y + h * level)], c, c, 1), blob([(x - w / 2, y + h), (x - w / 2, y + 8), (x - w / 4, y), (x + w / 4, y), (x + w / 2, y + 8), (x + w / 2, y + h)], None, '#8aa0c0', 2.2, open=True)]
TE = [('starch', 'iodine', '#c98a3a', '#22264f'), ('glucose', 'Benedict', '#3f8fdc', '#c2482e'), ('protein', 'biuret', '#4f9fe0', '#7a4fb0'), ('fat', 'alcohol', '#dfeaf3', '#f7f7f2'), ('vitamin C', 'DCPIP', '#2f5fc0', '#eef2f5')]
def tests():
    it = []
    for i, (f, t, a, b) in enumerate(TE):
        x = 36 + 68 * i; it += [*tube(x - 14, 44, a), ar(x - 2, 74, x + 5, 74, 4, 2), *tube(x + 17, 44, b), tx(f, x, 28, 2), tx(t, x, 112, 1)]
    return P(132, it + [tx('heat it!', 104, 8, 3), tx('then water', 240, 8, 3)], "Five tests, each with a tube before and after. Starch: iodine goes from brown to blue-black. Glucose: Benedict's solution goes from blue to brick red when heated. Protein: biuret goes from blue to violet. Fat: clear alcohol turns milky in water. Vitamin C: blue DCPIP loses its colour.", W=346)
TESTS = tests()
BEN = P(112, [*[z for i, (c, t) in enumerate((('#3f8fdc', 'none'), ('#6fae5a', 'a trace'), ('#dcc24a', 'some'), ('#e08a35', 'more'), ('#c2482e', 'much'))) for z in (*tube(34 + 68 * i, 34, c, 60, 24), tx(t, 34 + 68 * i, 16))], ar(20, 106, 318, 106, 4, 2)], "Five tubes of Benedict's solution after heating: blue means no glucose, green a trace, yellow some, orange more, brick red much.", W=340)
DROPS = PLOT((0, 60, "minutes of boiling", 20), (0, 40, "vitamin C, mg in 100 mL", 10), [dict(line=[[0, 40], [10, 28.7], [20, 20.5], [30, 14.7], [40, 10.5], [50, 7.6], [60, 5.4]], c=2, w=3, smooth=True), dict(dot=[0, 40], c=1, r=5), dict(dot=[30, 14.7], c=1, r=5), dict(text="lemon juice", at=[34, 26], c=2)], "Vitamin C in lemon juice against minutes of boiling. It falls from 40 to about 15 milligrams after 30 minutes and to 5 after 60. The curve gets flatter.", w=340, h=210)
def dna():
    it = []; n = 15
    A = [(20 + i * 20, 84 + 30 * sin(i * pi / 5)) for i in range(n)]; B = [(20 + i * 20, 84 - 30 * sin(i * pi / 5)) for i in range(n)]
    CC = ['#e08a7f', '#7f9fe0', '#8fc98a', '#e0c06a']
    for i in range(n):
        if abs(A[i][1] - B[i][1]) > 8:
            j = (i * 7 + i // 2) % 4; k = (1, 0, 3, 2)[j]; m = 84
            it += [blob([(A[i][0] - 2, A[i][1]), (A[i][0] + 2, A[i][1]), (A[i][0] + 2, m), (A[i][0] - 2, m)], CC[j], CC[j], 1), blob([(B[i][0] - 2, B[i][1]), (B[i][0] + 2, B[i][1]), (B[i][0] + 2, m), (B[i][0] - 2, m)], CC[k], CC[k], 1)]
    return P(150, it + [L_(A, '#4f6fb5', 5), L_(B, '#b5525c', 5), tx('two strands, twisted', 160, 136, 1), sw(42, 15, 12, 12, CC[0]), tx('A with T', 90, 20), sw(126, 15, 12, 12, CC[1]), sw(182, 15, 12, 12, CC[2]), tx('C with G', 230, 20), sw(266, 15, 12, 12, CC[3])], "A piece of DNA: two strands twisted around each other like a rope ladder. The rungs are pairs of bases, A with T and C with G.")
DNA = dna()

X4 = pack2("X4", year="bio-g9", sim="foodtest", covers=["bio.biomolecules", "bio.food-tests"], prereq=["bio.cell-work", "chem.formulae"], focus="a few small building blocks, and how to find them in your lunch",
  outcomes=["I can describe carbohydrates, proteins and fats by the small parts they are built from.",
            "I can choose the right test for starch, glucose, protein, fat and vitamin C, and say what I should see.",
            "I can plan a test with a control, and read its result with care.",
            "I can work with amounts of food and of vitamin C."],
  hook="Chew a piece of plain bread for two minutes without swallowing it. At first it tastes of nothing much. Then it slowly gets sweet, although nobody has put any sugar in. And here is something else that is odd: a potato, a cotton shirt and a sugar cube are all made of the same small molecule. Why can you eat two of them, and why doesn't the shirt taste sweet?",
  reveal="The small molecule is glucose. In starch thousands of glucose units hang together in long chains, which your tongue can't taste. Your spit cuts them apart, and the bread turns sweet. In cotton they hang together in another way, and no scissors in your body fit there. So it isn't only important what a food is made of, but how the parts are joined. This week you take food to pieces. You will see that nearly everything on your plate is built from three kinds of small parts. And you will get five drops of liquid that can tell you what is in there, even if you can't see or taste it.",
  core="**Carbohydrates** are built from sugar units: one (glucose), two (table sugar) or thousands (starch, cellulose). **Proteins** are chains of 20 kinds of **amino acids** and hold nitrogen as well. **Fats** consist of glycerol with three fatty acids. Tests: **iodine** turns blue-black with starch, **Benedict's** solution turns brick red with glucose when **heated**, **biuret** turns violet with protein, fat in **alcohol** turns **milky** in water, and vitamin C takes the colour out of **DCPIP**.",
  chapter=[
    SEC("Chains of sugar",
        "**Carbohydrates** contain carbon, hydrogen and oxygen. The smallest of them is a single sugar such as **glucose**, a ring with the formula C₆H₁₂O₆. Two rings joined make **table sugar** or the sugar in milk. Thousands in a row make **starch**, in which plants store their sugar, and **glycogen**, which does the same in your liver. They also make **cellulose**, the wall of every plant cell. Starch and cellulose are made of exactly the same rings. Only the joints are turned the other way. We have an enzyme for the one joint and none for the other. So rice feeds us, and paper doesn't.",
        figure=MOLS),
    SEC("Proteins and fats",
        "**Proteins** are chains too, but their links are **amino acids**, and there are twenty kinds of them. With twenty letters you can write any number of words, and so there are many thousand different proteins: hair, muscle, silk, egg white and every enzyme. Besides carbon, hydrogen and oxygen they all contain **nitrogen**, and some contain sulphur. That is why a bad egg smells of it. **Fats** aren't chains. One small molecule of **glycerol** holds three long **fatty acids**. They don't mix with water, and they carry more than twice as much energy for each gram as sugar does. Liquid fats are called oils."),
    SEC("Five tests",
        "**Starch**: a drop of brown iodine solution turns blue-black. **Glucose** and sugars like it: add blue Benedict's solution and **heat** it in hot water for some minutes. It turns green, yellow, orange or **brick red**, depending on how much there is. Table sugar doesn't react in this way. **Protein**: blue biuret solution turns **violet**, without any heating. **Fat**: shake the food with alcohol and pour the clear liquid into water. If there is fat, it goes **milky**. **Vitamin C**: add the juice drop by drop to blue DCPIP until the colour is gone.",
        figure=TESTS),
    SEC("Reading a result with care",
        "“It stays blue” doesn't always mean that there is nothing. Perhaps there was too little food, or the water wasn't hot enough. So you always test two more tubes: one with pure water, which **must** stay blue, and one with glucose, which **must** turn red. If both do as they should, you can trust the third. Coloured foods are difficult, because you can't see blue-black on beetroot. And write down what you **saw**, such as “green after three minutes”, and only then what you think it means. Somebody else may read it in another way.",
        figure=BEN),
    SEC("What heat does to vitamin C",
        "Vitamin C is a small molecule, and it breaks easily. Heat and air destroy it, and because it dissolves in water, much of it ends up in the water that you cook vegetables in. How much is left? Count drops: the less vitamin C there is in the juice, the **more** drops you need to take the colour out of the same amount of DCPIP. Fresh lemon juice needs 12 or 13 drops, and after half an hour of boiling it takes 34. So a raw tomato, a lemon squeezed over the dal at the end, or greens steamed for a short time give you more.",
        figure=DROPS)],
  points=["Starch and cellulose are long chains of glucose, and table sugar is two rings.",
          "Proteins are chains of 20 kinds of amino acids, and hold nitrogen. Fats are glycerol with three fatty acids.",
          "Iodine: starch, blue-black. Benedict, heated: glucose, brick red. Biuret: protein, violet.",
          "Alcohol, then water: fat, milky. DCPIP: vitamin C, the blue goes.",
          "Always test one tube without and one tube with the stuff you are looking for."],
  eqs=[("\\text{vitamin C in the juice} = \\frac{500}{\\text{drops}}", "in mg for 100 mL, with the DCPIP of our model"),
       ("\\text{more drops} \\Rightarrow \\text{less vitamin C}", "")],
  mis=[(SWEET, "It reacts with glucose, fructose and the sugars in milk and malt. Table sugar doesn't react, until it is split by boiling it with a little acid."),
       (COLD, "In the cold nothing happens, and you would think that there is no glucose. It needs hot water, about 80 °C, for some minutes."),
       (STAYS, "Starch and minerals stand heat well, but vitamin C breaks down, and much of it goes into the cooking water.")],
  worked=[
    WX("What is in the white powder?", "An unlabelled white powder is tested. Iodine: blue-black. Benedict, heated: stays blue. Biuret: pale violet. Alcohol, then water: clear. What does it contain? Which kitchen powder could it be?",
       [STEP("plan", "Take one test after the other, and write beside it: found or not found."),
        STEP("solve", "Iodine blue-black: starch. Benedict blue: no glucose."),
        STEP("solve", "Biuret pale violet: a little protein. Clear in water: no fat, or hardly any."),
        STEP("check", "Much starch and a little protein fits wheat flour. Corn starch would show no protein, and milk powder would show sugar and no starch.")],
       "starch and a little protein: most likely wheat flour", figure=TESTS),
    WX("How much vitamin C?", "To take the colour out of 1 mL of DCPIP you need 12.5 drops of fresh lemon juice, 20 drops of orange juice and 50 drops of a drink from a packet. How much vitamin C is in each of them? A tablet with 100 mg in 100 mL of water would need how many drops?",
       [STEP("plan", "In the model, vitamin C = 500 ÷ drops, in mg for 100 mL."),
        STEP("solve", "Lemon: $500 \\div 12.5 = 40$ mg."),
        STEP("solve", "Orange: $500 \\div 20 = 25$ mg. Packet: $500 \\div 50 = 10$ mg."),
        STEP("solve", "Tablet: $500 \\div 100 = 5$ drops."),
        STEP("check", "The strongest needs the fewest drops. Whoever reads “50 drops, so this is the best” has it upside down.")],
       "40, 25 and 10 mg; the tablet needs 5 drops",
       your_turn=(1, N(1, "o4", "Amla juice needs only 2 drops. How many milligrams of vitamin C are in 100 mL of it?", 250, "", "500/2",
           ["Use the same rule.", "500 ÷ drops.", "$500 \\div 2$.", "250."], "$500 \\div 2 = 250$ mg. Amla is one of the richest fruits there are."))),
    WX("Is there starch in the milk?", "Some sellers thin milk with water and then thicken it with flour. Plan a test that finds this out in five minutes, with everything it needs.",
       [STEP("plan", "Look for something that is in flour but never in milk: starch."),
        STEP("solve", "Put a few drops of iodine into a spoonful of the milk. Blue-black means starch."),
        STEP("solve", "Control 1: milk that is surely pure. It must stay brown or yellow. Control 2: the same milk with a pinch of flour. It must go blue-black."),
        STEP("check", "If the milk is hot, the colour doesn't show. So let it cool first. The test doesn't find plain water: for that you need its density.")],
       "iodine in the cooled milk, beside pure milk and milk with flour"),
    WX("The energy in a handful of nuts", "20 g of groundnuts hold 10 g of fat, 5 g of protein and 3 g of carbohydrate. 1 g of fat gives 37 kJ, and 1 g of protein or carbohydrate gives 17 kJ. How much of the energy in the nuts comes from the fat?",
       [STEP("plan", "Work out the energy of each part, add them up, and then find the share of fat."),
        STEP("solve", "Fat: $10 \\times 37 = 370$ kJ."),
        STEP("solve", "Protein and carbohydrate: $8 \\times 17 = 136$ kJ."),
        STEP("solve", "Together 506 kJ, and the share of fat is $370 \\div 506 = 73\\%$."),
        STEP("check", "Fat makes up half of the nut, and nearly three quarters of its energy. That is why plants put oil into small seeds: it takes little room.")],
       "about 73%", figure=MOLS)],
  problems=[
    # ---- Day 1: molecules ----
    D(1, F(C(1, "o1", "From which small parts is **starch** built?", [("From amino acids", "They build proteins."), ("*From glucose", "Yes: thousands in a row."), ("From glycerol and fatty acids", "They build fats."), ("From grains of table sugar", "This is itself two rings joined.")],
      ["What does bread taste of after long chewing?", "Sweet.", "Which ring do you see in the chain?", "The same as in glucose."], "From glucose, thousands of rings in a chain."), figure=MOLS)),
    D(1, C(1, "o1", "Which element is in every **protein**, but neither in sugar nor in fat?", [("Carbon", "All three have it."), ("Oxygen", "All three have it."), ("*Nitrogen", "Yes."), ("Hydrogen", "All three have it.")],
      ["What do all three contain?", "Carbon, hydrogen, oxygen.", "What do plants take from the soil to make protein?", "Nitrates. Which element is in them?"], "Nitrogen. That is why plants need nitrates.")),
    D(1, C(2, "o1", "Starch and cellulose are both chains of glucose. Why can't you live on **paper**?", [("Cellulose contains no energy at all", "Paper burns well, so it does."), ("*We have no enzyme that fits its joints", "Yes."), ("Paper is poisonous for people", "It only passes through you."), ("Cellulose is made of another sugar", "It is the same glucose.")],
      ["What is the difference between the two chains?", "The joints.", "What cuts chains in your gut?", "Enzymes. Does each fit every joint?"], "The joints are turned the other way, and our enzymes don't fit. Cows let bacteria do it.")),
    D(1, S(2, "o1", "Omkar makes notes. Which line is wrong?", ["Starch is a long chain of glucose.", "Proteins are chains of amino acids.", "A fat is a long chain of glycerol.", "Cellulose is the wall of plant cells."], 2, "A fat isn't a chain of glycerol. It is one glycerol with three fatty acids.",
      ["Which of the three foods isn't a chain?", "Fat.", "How many glycerols are in one fat molecule?", "One, with three tails."], "Line 3: one glycerol holds three fatty acids.")),
    D(1, N(2, "o1", "A piece of protein has 4 amino acids in a row, and each place can hold any of 20 kinds. How many **thousand** different pieces are possible?", 160, "", "20^4/1000",
      ["How many choices are there for the first place?", "20, and also for the second: $20 \\times 20$.", "Four places: $20^4$.", "$160\\,000$."], "$20^4 = 160\\,000$, for only four places. Real proteins have hundreds.")),
    D(1, N(3, "o1", "A molecule of starch weighs 486,000 units, and each glucose ring in it weighs 162. How many **thousand** rings are in the chain?", 3, "", "486000/162/1000",
      ["Divide the whole by one ring.", "$486\\,000 \\div 162$.", "3000.", "In thousands: 3."], "$486\\,000 \\div 162 = 3000$ rings. Free glucose weighs 180. When two rings join, a molecule of water, 18, comes off.")),
    D(1, X(3, "o1", "A banana is hard and floury when it is green, and soft and sweet when it is ripe. Nobody has added any sugar. Explain what happens inside it, and why this is good for the plant. How could you prove it?",
      "In the green banana the plant has stored its sugar as starch, long chains that don't dissolve in water and don't taste sweet. When it ripens, enzymes in the fruit cut the chains into glucose and other small sugars. So starch goes down and sugar goes up, and it gets sweet. Other enzymes loosen the cell walls, so it gets soft. This is good for the plant, because while the seeds aren't ready yet, no animal likes the fruit. When they are ready, animals come, eat it and carry the seeds away. To prove it I would take slices of a green, a yellow and a brown banana. With iodine the green one turns black all over, and the brown one hardly at all. With Benedict's solution in hot water it is the other way round: the green one stays nearly blue, and the brown one turns brick red.",
      ["Green: starch. Ripe: sugar.", "Enzymes cut the chains.", "Animals eat the fruit when the seeds are ready.", "Iodine and Benedict on green and ripe slices."],
      ["What does green banana taste of?", "Of flour. What is that?", "Starch. What can it turn into?", "Sugar. Which two tests show this?"],
      "Enzymes cut the starch into sugar. Then animals come and carry the seeds off. Iodine shows the starch going, and Benedict the sugar coming."), ch=True),
    # ---- Day 2: tests ----
    D(2, F(C(1, "o2", "You want to find **protein** in curd. Which liquid do you take?", [("Iodine solution", "It finds starch."), ("Benedict's solution", "It finds glucose."), ("*Biuret solution", "Yes: it turns violet."), ("DCPIP", "It finds vitamin C.")],
      ["Look at the row of tests.", "Which one has protein under it?", "The third.", "What colour do you expect?"], "Biuret: from blue to violet."), figure=TESTS)),
    D(2, C(1, "o2", "A slice of potato gets a drop of brown iodine solution. What do you see?", [("It turns brick red", "This is Benedict's colour."), ("*It turns blue-black", "Yes: starch."), ("It turns milky", "This is the test for fat."), ("It stays brown", "Then there would be no starch.")],
      ["What does a potato store?", "Starch.", "What does iodine do with starch?", "A very dark blue."], "Blue-black: there is starch in it.")),
    D(2, C(2, "o2", "Sana adds Benedict's solution to honey, waits ten minutes and sees: still blue. “No glucose!” What did she forget?", [("To add iodine as well", "It isn't needed here."), ("To stir for a longer time", "Stirring alone doesn't help."), ("*To heat it in hot water", "Yes.", COLD), ("To add more honey", "There is plenty of sugar in it.")],
      ["Is there glucose in honey?", "Yes, a lot.", "Under which condition does Benedict work?", "Only when it is hot."], "Without heat it doesn't react. In hot water it goes brick red within minutes.")),
    D(2, C(2, "o2", "A sweet drink stays **blue** with Benedict's solution, although it was heated properly. What is the best explanation?", [("The drink isn't really sweet", "You can taste that it is."), ("*It was sweetened with table sugar", "Yes: table sugar doesn't react.", SWEET), ("It contains too much glucose", "Then it would be brick red."), ("It contains only starch", "Starch isn't sweet.")],
      ["Which sugars does Benedict find?", "Glucose, fructose, the sugar in milk.", "And table sugar?", "It doesn't react."], "Table sugar (or a sweetener) gives no colour. Boil it with a little acid first, and it splits into glucose and fructose.")),
    D(2, F(O(2, "o2", "Sort the tubes from **no** glucose to **much** glucose.", ["Blue", "Green", "Yellow", "Orange", "Brick red"],
      ["Which colour does the liquid have at the beginning?", "Blue: nothing has happened.", "What is the strongest result?", "Brick red. What lies in between?"], "Blue, green, yellow, orange, brick red. So the colour tells you roughly how much."), figure=BEN)),
    D(2, C(2, "o3", "Before he tests an unknown juice, Dev heats one tube with water and one with glucose. What for?", [("To clean the two tubes for later tests", "They could be washed instead."), ("To get more practice", "There is a better reason."), ("*To see that the test can be trusted", "Yes: one must stay blue and one must turn red."), ("To make the juice warmer", "It is in another tube.")],
      ["What must the tube with water do?", "Stay blue.", "And the one with glucose?", "Turn red. What if it didn't?"], "These are the two controls. If both do as they should, you can trust the result with the juice.")),
    D(2, X(3, "o3", "A mother says: “My son can't have any milk in his food, not even a trace.” A shop assures her that its biscuits are free of milk. Which of the five tests could she use? Explain why even the best of them can't settle the question, and what she should do instead.",
      "Milk contains protein, milk sugar and fat. Biuret would show protein, but wheat flour contains protein as well, so the biscuit turns violet with or without milk. Benedict's solution would show milk sugar, but biscuits often contain some glucose from other things. And the fat can come from butter or from plant oil. So each of these tests finds a whole group of substances, and none of them finds milk as such. Besides, school tests only notice larger amounts. A trace, such as a thousandth of a gram, can already be dangerous for somebody with an allergy, and no colour would show. So she shouldn't rely on it. She should read the label, where milk has to be named, ask the maker, and if in doubt leave the biscuits. Laboratories have much finer tests, which recognise a single milk protein.",
      ["Biuret finds any protein, also that of wheat.", "Benedict and the fat test find other things too.", "School tests miss small traces.", "Read the label, ask the maker, or leave it."],
      ["What is in milk?", "Protein, milk sugar, fat.", "Are these only in milk?", "No, also in flour and oil. And how small an amount can you see?"],
      "Protein, sugar and fat also come from flour and oil, and traces give no colour. She should go by the label and the maker, and leave it if in doubt."), ch=True),
    # ---- Day 3: the model ----
    MODEL(C(1, "o2", "Test **groundnut** in the model with all five tests. Which two results are strongest?", [("Starch and vitamin C", "Look at the grams."), ("*Protein and fat", "Yes: 26 g and 49 g in 100 g."), ("Glucose and starch", "There is no glucose."), ("Vitamin C and fat", "There is no vitamin C.")],
      ["Go through the tests one by one.", "Read the amount each time.", "Which are far above 20 g?", "Protein and fat."], "Protein with 26 g and fat with 49 g.")),
    MODEL(N(1, "o4", "Set lemon juice and DCPIP, without boiling. How many **drops** take the colour away?", 12.5, "", "12.5",
      ["Choose the food and the test.", "Set the boiling time to 0.", "Read the drops.", "12.5."], "12.5: with the twelfth or thirteenth drop the blue is gone.", tol=0.06)),
    D(3, N(2, "o4", "After 30 minutes of boiling, lemon juice holds 14.7 mg of vitamin C in 100 mL, instead of 40 mg. What share is **lost**, in per cent?", 63, "%", "(40-14.7)/40*100",
      ["How much is lost?", "$40 - 14.7 = 25.3$ mg.", "$25.3 \\div 40$.", "63%."], "$25.3 \\div 40 = 63\\%$. Nearly two thirds are gone.", tol=0.03)),
    D(3, K(2, "o4", "The juice is boiled for longer and longer. Which graph shows the **drops** that you need?", "drops (up) against minutes of boiling (across)", ["rising-curve-up", "falling-curve", "flat", "hump"], "rising-curve-up",
      "Yes: the weaker the juice, the more drops, and it gets steeper.", {"falling-curve": "This is the vitamin C itself. The drops go the other way.", "flat": "Boiling changes the vitamin C, so the drops change.", "hump": "The vitamin C doesn't come back."},
      ["What happens to the vitamin C?", "It gets less.", "With weaker juice, do you need more or fewer drops?", "More. And at the end it is twice as many for each half hour."], "It rises, and ever faster: 12.5, 34 and then 92 drops after 0, 30 and 60 minutes.")),
    D(3, F(C(2, "o4", "In the first 10 minutes the juice loses 11 mg, and from minute 50 to 60 only 2 mg. Why?", [("The heat gets weaker with time", "It boils at the same temperature all the time."), ("*The less is left, the less can break in a minute", "Yes: about the same share is lost each time."), ("New vitamin C is formed in the heat", "None is formed."), ("The last part of it can't be destroyed", "It goes on falling.")],
      ["Which share is lost in the first ten minutes?", "$11 \\div 40$, about 28%.", "And in the last ten?", "$2.2 \\div 7.6$, about 28% as well."], "In ten minutes about 28% of what is there gets lost. When little is there, little is lost."), figure=DROPS)),
    D(3, C(3, "o3", "Compare the results for **table sugar water** and for **milk** with Benedict's solution in the model. Which conclusion is allowed?", [("Milk is much sweeter than sugar water", "Your tongue says the opposite."), ("Sugar water contains no energy", "It does: table sugar is a carbohydrate."), ("*Milk sugar reacts, and table sugar doesn't", "Yes.", SWEET), ("Milk contains more sugar than the sugar water", "The water has 10 g, and the milk 5 g.")],
      ["Which turns red?", "The milk.", "Which has more sugar in it?", "The sugar water. So what does the test look at?"], "The test finds certain sugars, and isn't a measure of sweetness.")),
    D(3, X(3, "o4", "You are the cook for a hostel with 200 students. Use the model: what happens to vitamin C if lemon juice boils for 0, 20 and 60 minutes? Write three rules for the kitchen, and give a reason for each.",
      "In the model the juice has 40 mg at the beginning, about 20 mg after 20 minutes, and only 5 mg after an hour. So half of it is gone in the time in which a dal cooks. Rule 1: squeeze the lemon over the food only when it is off the fire, because heat destroys vitamin C. Rule 2: cook greens for a short time in little water with the lid on, and use the water in the dal. Vitamin C dissolves in water and would be poured away with it. Rule 3: cut fruit and salad just before the meal, and don't leave food on the flame to keep it warm, because vitamin C breaks down in air and with time as well. Besides, one raw thing should be on each plate: tomato, onion, a guava or half an amla. Starch, protein and minerals aren't harmed by the cooking.",
      ["0 min: 40 mg, 20 min: about 20 mg, 60 min: about 5 mg.", "Lemon at the end.", "Short time, little water, use the water.", "Cut it fresh, or serve something raw."],
      ["Read the three values.", "40, 20 and 5 mg.", "What destroys vitamin C, and where does it go?", "Heat and air destroy it, and it goes into the cooking water. What follows?"],
      "40, 20 and 5 mg. Lemon after cooking, greens short with little water, and something raw and freshly cut with each meal."), ch=True, usesModel=True),
    # ---- Day 4: your own results ----
    D(4, DATA(2, "o3", "Use your own table. Plot the share of the slice that **doesn't** turn blue-black against the days, and draw the best straight line. By how many per cent does this share grow in a day?", "slope", 0, 1, 12.5, "%",
      ["Days go across, the share goes up.", "Draw a straight line through the middle of the points.", "Gradient = rise ÷ run.", "The gradient is {value} % a day."], "About {value} % a day.", tol=0.12)),
    D(4, C(2, "o3", "Your banana is ripening. What does the part of the slice that **stays yellow-brown** tell you?", [("There the iodine has run out", "It is spread over the whole slice."), ("*There the starch has turned into sugar", "Yes, most likely."), ("There the banana has dried up", "It is soft and wet."), ("There the banana is made of protein", "A banana holds hardly any.")],
      ["What does iodine find?", "Starch.", "So what is missing where it stays brown?", "Starch. What could have become of it?"], "There is no starch left. To be sure about the sugar, you would need Benedict's solution.")),
    TOOL(C(2, "o3", "The blue patches on your slice have ragged edges. How do you find the share that is blue **most fairly**?", [("Ask three friends and take the largest answer", "Why the largest?"), ("Look at it from far away and guess", "Two people would guess differently."), ("*Lay a clear grid on it and count the squares", "Yes."), ("Measure only the longest blue patch", "It says little about the whole.")],
      ["How did you find the area of a leaf?", "With squared paper.", "Does it work here as well?", "Yes, with a grid on clear plastic."], "Count blue squares and all squares, and divide. Two people then get nearly the same.")),
    D(4, E(2, "o4", "An adult needs about 80 mg of vitamin C a day. Estimate how many **millilitres** of fresh lemon juice hold this, at 40 mg in 100 mL.", 200, "mL", 1.5, ["How much is in 100 mL?", "40 mg.", "How often do you need this?", "Twice."], "$80 \\div 40 \\times 100 = 200$ mL, the juice of about five lemons. One guava has more than that.")),
    D(4, M("Four clear liquids A to D were tested in a school. Each holds only one or two of these: starch, glucose, table sugar, protein.",
      [C(2, "o2", "What is in liquid **B**?", [("Starch and glucose", "Iodine stayed brown."), ("*Glucose and protein", "Yes: brick red and violet."), ("Table sugar and protein", "Table sugar doesn't turn Benedict red.", SWEET), ("Only protein", "Benedict turned red as well.")],
         ["Read the row of B.", "Brown, brick red, violet.", "What does brick red mean?", "Glucose. And violet?"], "Glucose and protein."),
       C(3, "o2", "Liquid **D** shows nothing in all three tests. What may it be?", [("It can only be pure water", "There is another candidate."), ("Starch that was too thin to see", "It would still show a blue tint."), ("*Water or a solution of table sugar", "Yes: none of the three tests finds table sugar."), ("A solution of glucose that was cold", "All tubes were heated.")],
         ["Which of the four substances does no test find?", "Look at the list again.", "Table sugar.", "And what else would show nothing?"], "Table sugar or nothing at all. Boil it with a little acid and test again: then table sugar turns Benedict red.")],
      table=TABLE(["Liquid", "Iodine", "Benedict, heated", "Biuret"], [["A", "blue-black", "blue", "blue"], ["B", "brown", "brick red", "violet"], ["C", "brown", "blue", "violet"], ["D", "brown", "blue", "blue"]]))),
    D(4, C(1, "o1", "Which food in the kitchen is **nearly pure** carbohydrate?", [("Ghee", "It is nearly pure fat."), ("*Sugar", "Yes: nothing but table sugar."), ("Paneer", "Protein and fat."), ("Groundnuts", "Mostly fat and protein.")],
      ["What is ghee?", "Fat.", "And paneer?", "Protein and fat. What is left?"], "Sugar: 100% carbohydrate.")),
    D(4, X(3, "o1", "Somebody claims: “The body turns what you eat straight into the same thing: meat becomes muscle, and bread becomes fat.” Use the idea of small building blocks to explain what is right and what is wrong about this. What does a cow prove?",
      "It is wrong that food goes into the body as it is. Starch, protein and fat are large molecules, and they can't get through the wall of the gut. First they are cut into their building blocks: glucose, amino acids, fatty acids and glycerol. Then the body builds its own things from them, in the order that is written in its own genes. So the protein of a lentil can become a muscle, a hair or an enzyme. It is right that amino acids are needed to build protein, and that the body can turn glucose that isn't used into fat. The cow is the proof: it eats grass and nothing else, and yet it consists of muscle, fat and bones, and gives milk. It has taken the grass to pieces, with the help of bacteria, and has built a cow out of them. If people turned into what they eat, we would have to be rice.",
      ["Large molecules are first cut into building blocks.", "The body builds its own molecules from them.", "True: protein needs amino acids, and glucose can become fat.", "The cow eats grass and becomes muscle and milk."],
      ["Can a whole protein get into the blood?", "No, it is too large.", "So what gets in?", "Amino acids. What can be built from them?"],
      "Food is cut into building blocks, and the body builds its own things from these. A cow eats only grass and is made of muscle and fat all the same."), ch=True)],
  exit=[
    C(1, "o1", "Proteins are chains of …", [("glucose", "This is starch."), ("*amino acids", "Yes."), ("fatty acids", "They belong to fat."), ("vitamins", "They are small single molecules.")],
      ["How many kinds of links are there?", "20.", "They contain nitrogen.", "Amino acids."], "Amino acids, of 20 kinds."),
    C(2, "o2", "A food is heated with Benedict's solution and turns **orange**. What do you know?", [("It contains starch", "This needs iodine."), ("*It contains glucose or a sugar like it", "Yes."), ("It contains table sugar for certain", "Table sugar doesn't react.", SWEET), ("It contains vitamin C only", "This is tested with DCPIP.")],
      ["What is Benedict's solution for?", "For glucose and its like.", "What does orange mean?", "Quite a lot of it."], "Glucose, fructose, or the sugar of milk or malt."),
    C(2, "o3", "Why do you test a tube with **plain water** beside your food?", [("*To see the colour when nothing is there", "Yes: it is the control."), ("To wash the liquid down the sink afterwards", "This isn't what it is for."), ("To make the food thinner", "It is a separate tube."), ("To have enough liquid for a second try", "The food isn't in there.")],
      ["What should happen in this tube?", "Nothing.", "What if it changed colour as well?", "Then the liquid or the glass would be dirty."], "If the water changes colour too, the result with the food is worth nothing."),
    N(2, "o4", "A juice needs 25 drops. How many milligrams of vitamin C are in 100 mL of it? (Vitamin C = 500 ÷ drops)", 20, "", "500/25",
      ["Put 25 into the rule.", "$500 \\div 25$.", "$100 \\div 5$.", "20."], "$500 \\div 25 = 20$ mg."),
    X(2, "o2", "You are given cooked rice and egg white, both mashed with water. How do you find out with two tests which is which? Say what you will see.",
      "I put a drop of iodine into a little of each. The rice turns blue-black, because it holds much starch, and the egg white stays brown. Then I add biuret solution to fresh portions. The egg white turns deep violet, because it is nearly pure protein, and the rice turns only a pale violet, since it contains a little protein as well. Both tests together leave no doubt.",
      ["Iodine: rice turns blue-black.", "Iodine: egg white stays brown.", "Biuret: egg white turns violet.", "Biuret: rice shows only a pale violet."],
      ["What is in rice?", "Mostly starch.", "And in egg white?", "Protein. Which liquids find these two?"],
      "Iodine turns the rice blue-black, and biuret turns the egg white deep violet.")],
  prediction=PRED("boil", "Vitamin C takes the colour out of a blue dye, DCPIP. Of **fresh lemon juice** you need 12 to 13 drops for it. Now the juice is boiled for half an hour, and is cooled and filled up again.",
      "34 drops! The juice still tastes sour, but nearly two thirds of its vitamin C are gone. The weaker the juice, the more drops you need, so the number goes up and not down. Boil it for an hour, and it takes 92. Then try the other foods and tests. Look for the one food that stays sweet in your mouth and yet stays blue with Benedict's solution.",
      "You see the food, the tube with the test liquid and its colour. The green box gives the amount in the food, and for DCPIP the number of drops.",
      frm=0, to=30, set={"food": 6, "test": 4}, question="The boiled juice is dropped into the same amount of blue dye. How many drops do you need now?", caption="From fresh juice to 30 minutes of boiling."),
  inv=INV("Which foods hold starch, and how fast does it go from a ripening banana?",
      "Time: 0, 2, 4 and 6 days", "Share of the slice that doesn't turn blue-black, in per cent",
      ["Bananas from the same bunch, kept in the same place", "The same iodine, and the same number of drops", "Always a slice from the middle, and the same waiting time"],
      ["Mix one spoon of brown iodine solution from the chemist (povidone-iodine) with four spoons of water.", "First test ten foods: put one drop each on rice, roti, raw potato, onion, apple, paneer, groundnut, sugar, salt and white paper. Write down the colour.", "Buy four green bananas from the same bunch. Keep them together in a shady place.", "Day 0: cut a slice 5 mm thick from the middle of one banana.", "Lay it in a saucer with iodine for one minute. Then rinse it under the tap.", "Lay clear plastic with a 5-mm grid on it. Count all squares, and those that aren't blue-black.", "Work out the share that isn't blue-black in per cent.", "Do the same with a new banana on days 2, 4 and 6."],
      "Iodine stains skin and clothes, and mustn't get into eyes or mouth. Don't eat anything that you have tested. Ask at home first if anybody in the family is allergic to iodine.",
      [("Days", ""), ("Share without starch", "%")],
      "Which of the ten foods held starch? Was there one that surprised you? By how much does the share grow in a day? Does the blue go first in the middle or at the edge? Where has the starch gone?"),
  sample=[[0, 5], [2, 25], [4, 50], [6, 80]],
  vocab=[("Carbohydrate", "Sugar, or chains built from sugar."), ("Glucose", "The sugar from which starch is built."), ("Amino acids", "The 20 building blocks of proteins."), ("Fatty acids", "The three long tails of a fat molecule."),
         ("Iodine solution", "Brown; blue-black with starch."), ("Benedict’s solution", "Blue; brick red with glucose when heated."), ("Biuret solution", "Blue; violet with protein."), ("DCPIP", "A blue dye that loses its colour with vitamin C.")],
  judge=J("A lemonade is heated with Benedict's solution. It stays blue.",
      "Vivaan: “So there is no sugar in it. I can drink as much as I like.”",
      "Anika: “It only means that there is no glucose. Table sugar doesn't react with Benedict's solution.”",
      "b", "Anika is right. Benedict's solution finds glucose, fructose and a few others, but not table sugar, and lemonade is mostly sweetened with that. A test answers only the question it was made for. Boil the lemonade with a little acid first, which splits table sugar, and then it will turn brick red. Or simply read the label.", mis=SWEET),
  puzzle=("On long voyages sailors used to fall ill with scurvy: their gums bled, old wounds opened, and many died. In 1747 the ship's doctor James Lind took twelve sick sailors and gave each pair something different with the same food: cider, vinegar, sea water, a spice paste, drops of acid, or two oranges and a lemon a day. After six days the two with the fruit were nearly well. It was one of the first fair tests in medicine. So that the cure would keep on long journeys, Lind advised the navy to heat lemon juice for hours until it was a thick syrup, and to take this along. The syrup was tried, and it did nothing. For forty years many doctors believed that lemons were of no use after all. What had gone wrong?",
      "The heat had destroyed the vitamin C. In your model lemon juice loses nearly two thirds of it in half an hour, and the syrup was heated for many hours. On top of this it was often stored for months. Nobody could know that, because nobody knew of any vitamins. Lind's test was good, but the syrup was no longer the thing he had tested. Only in 1795 did the navy give out real lemon juice, kept fresh with a little alcohol, and scurvy disappeared from its ships within a few years. The molecule itself was found only around 1930, and the first rich source was paprika. What the story teaches: if you change one step because it is handy, you have to test again."),
  additional=[
    ADD("DNA: a molecule with a message", "IGCSE 4.1",
      "Cambridge names a fourth large molecule here: **DNA**, in which the genes are written.\n\n**Two strands.** A molecule of DNA consists of **two strands** that are coiled around each other. This shape is called a **double helix**. Think of a rope ladder that somebody has twisted.\n\n**Bases.** Each strand carries a row of chemicals called **bases**. There are four kinds: **A, T, C and G**.\n\n**Pairs.** Bonds between pairs of bases hold the two strands together. They always pair in the same way: **A with T**, and **C with G**. So if you know one strand, you can write down the other. That is how a cell copies its DNA before it divides: it opens the ladder and fills in the missing half on both sides.\n\n**The message.** The order of the bases says in which order amino acids are to be joined to a protein. So the recipe for each of your proteins lies in these four letters. You need to know the letters, but not the full names of the bases.",
      figure=DNA,
      problems=[
        C(2, "o1", "One strand of DNA reads **A C G T T A**. What does the strand opposite read?", [("A C G T T A", "The partner isn't the same letter."), ("*T G C A A T", "Yes: A with T, C with G."), ("C A T G G C", "A doesn't pair with C."), ("G T A C C G", "A doesn't pair with G.")],
          ["Which base pairs with A?", "T.", "And with C?", "G. Now go letter by letter."], "T G C A A T."),
        N(2, "o4", "In a piece of DNA with 200 bases, 30% are A. How many of the bases are **G**?", 40, "", "(200-2*60)/2",
          ["How many are A?", "60. And how many are T?", "Also 60, because they are pairs.", "80 are left for C and G, half of them each."], "60 A and 60 T leave 80 for C and G, so 40 are G.")])],
  toolkit=("Tables of results", "With five tests and ten foods you get fifty results, and after a day you won't remember which was which. Draw the **table before** you begin: foods down, tests across. Write into each box what you **see** (“dark green”), and not what you believe (“some sugar”). If a box stays empty, write why. Later you can read the table in both directions: along a row you see what is in one food, and down a column which foods have the same thing in them."))

set_topics(X4, {"o1": "bio.biomolecules", "o2": "bio.food-tests", "o3": "bio.food-tests", "o4": "bio.food-tests"})
