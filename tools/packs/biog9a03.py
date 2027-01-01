"""Grade 9 Biology, A3 Microbes at work (CBSE Science Advanced Ch 10, sections 10.1 to 10.5; IGCSE 21.2).
Two concepts: fermenting, and how microbes grow in a kitchen pot or a steel tank; enzymes, clean-up and fuel from microbes.
Facts: bacteria of curd turn milk sugar into lactic acid, and the protein of milk sets; yeast turns sugar into carbon dioxide and alcohol; well fed
bacteria can double in 20 to 30 minutes; the first patient got penicillin in Oxford in February 1941; India reached 20% alcohol in petrol in 2025.
Written from CBSE's syllabus for 2026-27."""
from lib import *
from draw import P, ar, box, circ, dim, dot, gl, ic, ln, set_topics, sw, tx
from bio import *
from life import *
from math import cos, pi, sin

BADALL = "All bacteria are harmful, so food with bacteria in it has gone bad."
FOREVER = "Microbes go on doubling for as long as you leave them alone."
ALIVE = "An enzyme in washing powder is a living thing that eats the stain."

# ---------- pictures ----------
def yeast(x, y, k=1.0, bud=True):
    return [blob(oval(x, y, 9 * k, 7.6 * k, 15, 9), '#f6e7c4', '#a8803f', 1.5)] + ([blob(oval(x + 10 * k, y + 6 * k, 5 * k, 4.4 * k, 15, 8), '#f6e7c4', '#a8803f', 1.5)] if bud else []) + [blob(oval(x - 2 * k, y, 2.6 * k, 2.4 * k, 0, 7), '#b98a5a')]
def kitchen():
    it = [blob([(22, 60), (14, 92), (26, 120), (94, 120), (106, 92), (98, 60)], '#c9774a', '#7f4422', 2), blob(oval(60, 120, 35, 6, 0, 12), '#fffdf6', '#7f4422', 1.8), tx('curd', 60, 40)]
    it += [*[z for x, y, a in ((40, 98, 20), (62, 84, -35), (82, 100, 60), (48, 76, 70), (74, 74, 10)) for z in rod(x, y, .5, a)]]
    it += [blob([(128, 60), (122, 84), (134, 110), (170, 122), (206, 110), (218, 84), (212, 60)], '#ecd3a2', '#a8803f', 2), *[blob(oval(x, y, r, r * .9, 0, 8), '#fbf1da', '#c9a468', 1.2) for x, y, r in ((140, 76, 6), (198, 78, 7), (170, 108, 6), (152, 96, 5), (190, 98, 5))], *yeast(168, 80, .9), *yeast(180, 66, .7, False), tx('bread dough', 170, 40)]
    it += [blob([(246, 58), (242, 92), (246, 116), (254, 124), (306, 124), (314, 116), (318, 92), (314, 58)], '#d8a0b4', '#6f9fc2', 2.2), sw(252, 122, 56, 10, '#8a9bb8'), *[B([(-4, 18), (4, 18), (2, -18), (-1, -22)], x, y, r, .9, '#7a2f52', '#4f1a34', 1.4) for x, y, r in ((262, 84, 8), (280, 88, -6), (298, 84, 12))], *rod(270, 110, .42, 30), *rod(294, 110, .42, -20), tx('kanji', 280, 40)]
    return P(140, it + [tx('bacteria: acid', 60, 20, 1), tx('yeast: gas', 170, 20, 1), tx('bacteria and salt', 280, 20, 1)], "Three foods made by microbes. Curd: bacteria turn milk sugar into acid. Bread dough: yeast turns sugar into gas bubbles. Kanji: carrots in salt water, where bacteria make acid.", W=346)
KITCHEN = kitchen()
def tank(words=True):
    it = [sw(112, 34, 116, 136, '#dbe9f7'), ln([[128, 170], [112, 170], [112, 34], [228, 34], [228, 170], [212, 170]], 1, 2), sw(128, 48, 84, 136, '#f7efcf'), sw(128, 48, 84, 102, '#e2d08c'), ln([[128, 48], [128, 184], [212, 184], [212, 48], [128, 48]], 5, 2.6), *[z for x, y, a in ((144, 76, 20), (194, 88, -40), (146, 118, 70), (192, 130, 10), (160, 132, -20), (182, 66, 50)) for z in rod(x, y, .42, a)]]
    it += [sw(156, 186, 28, 16, '#60708a'), L([(170, 186), (170, 78)], 0, 0, 0, 1, '#33425c', 4), L([(146, 100), (194, 100)], 0, 0, 0, 1, '#33425c', 4.5), L([(150, 78), (190, 78)], 0, 0, 0, 1, '#33425c', 4.5)]
    it += [ln([[60, 60], [196, 60]], 1, 3.4), *[blob(oval(x, y, 3, 3, 0, 7), '#ffffff', '#5f9fd0', 1.3) for x, y in ((140, 68), (154, 92), (186, 76), (200, 104), (140, 104), (178, 118), (160, 110), (200, 70))]]
    it += [L([(0, 0), (0, 62)], 200, 140, 0, 1, '#b23a4c', 3), circ(200, 138, 4, 2), sw(190, 200, 20, 12, '#f0b8b0')]
    it += [ar(250, 54, 230, 54, 1, 2.6), ar(230, 156, 250, 156, 1, 2.6), ln([[170, 48], [170, 22]], 5, 4), ar(170, 30, 170, 12, 2, 2.8)]
    if words: it += [tx('stirrer', 126, 196), tx('air in', 40, 60, 1), tx('sensor', 236, 206, 2), tx('cooling', 276, 112), tx('water', 276, 96), tx('harvest', 206, 16, 2)]
    return it
TANK = P(218, tank(), "A fermenter: a closed tank with a broth full of bacteria. A stirrer turns in the middle, air bubbles in at the bottom, a sensor hangs into the broth, cooling water flows round the outside, and the harvest leaves through a tap at the bottom.", W=330)
L_TANK = P(218, tank(False), "A fermenter with five parts to name.", W=330)
PT = [('stirrer', (88, 196), (157, 194), 'the motor on top with a long shaft and paddles', 'It mixes food, air and warmth evenly.', ['paddles', 'agitator', 'mixer']), ('air inlet', (40, 84), (84, 62), 'the thin pipe that comes in low from the left', 'The bacteria need oxygen.', ['air', 'air pipe', 'sparger']), ('sensor', (256, 206), (210, 206), 'the thin red rod that hangs into the broth', 'It measures how warm and how sour the broth is.', ['probe', 'pH sensor', 'thermometer']), ('cooling jacket', (286, 106), (222, 106), 'the blue space round the tank', 'Bacteria give off heat, and too much of it kills them.', ['jacket', 'cooling water', 'cooling']), ('outlet', (212, 16), (174, 24), 'the pipe at the very bottom', 'Here the harvest is let out.', ['tap', 'drain', 'harvest'])]
GROW = PLOT((0, 24, "hours", 4), (0, 100, "millions in a drop", 20), [dict(line=[[0, 2], [2, 2.4], [4, 5], [6, 14], [8, 36], [10, 68], [12, 90], [14, 97], [16, 98], [18, 95], [20, 84], [22, 68], [24, 52]], c=3, w=3, smooth=True), dict(text="1", at=[1.4, 12], c=2), dict(text="2", at=[7.2, 44], c=2), dict(text="3", at=[15.4, 88], c=2), dict(text="4", at=[22.6, 76], c=2)], "How many bacteria there are in a drop against time. For about three hours hardly anything changes. Then the curve rises steeply to hour 12. It stays level near 98 million until hour 18, and then it falls.", w=350, h=230)
def jobs():
    it = [blob([(20, 62), (20, 118), (46, 126), (76, 126), (100, 118), (100, 62)], '#eef3fb', '#8fa3bd', 2), blob(oval(58, 92, 24, 15, 10, 10, .12, 3), '#c98a5a'), *[z for x, y, r in ((38, 108, 30), (80, 106, 150), (58, 74, 90)) for z in (B([(0, 0), (9, 5), (11, 0), (9, -5)], x, y, r, 1, '#3f6deb', '#24408e', 1.2), B([(0, 0), (-7, 4), (-9, 0), (-7, -4)], x, y, r, 1, '#3f6deb', '#24408e', 1.2))], tx('enzymes', 60, 38)]
    it += [sw(128, 62, 88, 34, '#8cc8e6'), blob(oval(172, 97, 38, 6, 0, 12), '#2f2f3a'), *[z for x, y, a in ((140, 84, 20), (160, 78, -30), (184, 82, 50), (204, 78, -10), (172, 70, 0)) for z in rod(x, y, .44, a)], tx('oil eaters', 172, 38)]
    it += [blob([(240, 62), (240, 88), (262, 110), (286, 116), (310, 110), (332, 88), (332, 62)], '#a8b4c4', '#5b6b82', 2), sw(246, 64, 80, 22, '#8a6a45'), *[blob(oval(x, y, 3, 3, 0, 7), '#ffffff', '#5b6b82', 1.2) for x, y in ((262, 92), (280, 100), (298, 96), (312, 90), (288, 90))], ln([[286, 116], [286, 130], [318, 130]], 5, 3), blob([(318, 130), (326, 138), (322, 150), (334, 140), (332, 128)], '#5f9fe8', '#2b5fc0', 1.4), tx('biogas', 286, 38)]
    return P(158, it + [tx('cut stains', 60, 20, 1), tx('clean water', 172, 20, 1), tx('cook with dung', 286, 20, 1)], "Three jobs for microbes: their enzymes cut up stains in the wash, oil eaters clean water, and in a closed pit bacteria make biogas from dung.", W=346)
JOBS = jobs()

A3 = pack2("A3", year="bio-g9", sim="ferment", covers=["bio.fermentation", "bio.enzymes-clean"], prereq=["bio.fungi", "bio.asexual"], focus="microbes that work for us, in a clay pot and in a steel tank as high as a house",
  outcomes=["I can explain what microbes do in curd, bread and kanji.",
            "I can name the parts of a fermenter and say what each one controls.",
            "I can read a growth curve, and say why growth slows down and stops.",
            "I can explain how enzymes, oil eaters and biogas work, and judge claims about microbes."],
  hook="One spoon of curd in a pot of warm milk, a cloth over it, and off to bed. In the morning all of the milk has become curd. Nobody stirred it, nobody cooked it. You can take one spoon out of it again tonight, and so on for a hundred years. Some families have done just that. Who is working in there all night, and what wages do they get?",
  reveal="Bacteria. In a spoon of curd there are more of them than people on Earth. They live on the sugar in the milk, and their waste is an acid. The acid makes the protein of the milk set. Your wages for them are warmth and food. In the same way yeast blows up bread, and a mould makes the medicine penicillin. People used microbes for thousands of years before anybody had seen one. Today they work in steel tanks as high as a house, and computers see to it that they have all they want. But even there they can't go on doubling for ever. This week you run such a tank yourself.",
  core="To **ferment** is to let microbes change food or other stuff for us. Curd bacteria turn sugar into **acid**, yeast turns it into **carbon dioxide** and alcohol. In a **fermenter** warmth, air, food and sourness are kept right. Microbes grow in four phases: they get ready, **double** again and again, stop when something runs out, and die off. Their **enzymes** go on working even without them, in washing powder or in juice. Others eat oil, or turn dung into gas for cooking.",
  chapter=[
    SEC("The oldest trade with the invisible",
        "Milk turns into **curd** when certain bacteria feed on its sugar. They give off lactic acid, and the protein sets in the sour milk. In **bread** it is a fungus, yeast. It turns sugar into carbon dioxide and a little alcohol. The gas is caught in the dough and blows it up, and the alcohol escapes in the oven. For **kanji** black carrots stand in salt water with mustard. Salt keeps most microbes away, but not those that make acid. After a few days the drink is so sour that nothing harmful can grow in it. So fermenting does two things: it changes the taste, and it makes food keep.",
        figure=KITCHEN),
    SEC("A pot of steel",
        "Somebody who needs tonnes of penicillin can't use clay pots. He uses a **fermenter**: a closed steel tank, first cleaned with hot steam, so that no other microbes are inside. Then he puts in broth with sugar and a few litres of the right microbe. A **stirrer** mixes everything. **Air** bubbles up from below. **Sensors** tell how warm and how sour it is. Microbes give off heat when they work, so **cooling water** flows round the tank. If one of these is missing, the harvest is poor, or there is none.",
        figure=TANK),
    SEC("Four phases",
        "In the picture you see the same story as in every pot of milk. At first hardly anything happens (1): the bacteria get used to the new food. Then they **double** again and again at a steady pace (2), and the curve shoots up. Then food or air runs short, and waste piles up. As many die as are born, and the curve is flat (3). In the end more of them die than are born (4). Whoever wants to harvest many bacteria stops at the end of phase 2. But many medicines are made only in phase 3, when life gets hard.",
        figure=GROW),
    SEC("Tools without life",
        "An **enzyme** is a protein that does one job very fast, over and over again. It isn't alive. Bacteria let enzymes out to cut up food around them. We collect these and use them alone. In **washing powder** some cut protein, such as blood and egg, and others fat or starch. They do it in lukewarm water, and that saves electricity. In factories an enzyme called pectinase makes cloudy juice clear. Another splits the sugar in milk, for people who get a stomach ache from it."),
    SEC("Cleaners and fuel makers",
        "Some bacteria in the sea live on **oil**. After a tanker accident they multiply, and they need months for what would otherwise stay for decades. They work faster if they get nitrogen. In a **biogas** plant bacteria without air turn dung and kitchen waste into a gas that burns with a blue flame. What is left over is good fertiliser. And yeast turns the sugar of cane into alcohol, which is mixed into petrol in India. It is still burned, but the carbon in it came out of the air only a year before.",
        figure=JOBS)],
  points=["Curd bacteria make acid from sugar, and yeast makes gas and alcohol.",
          "A fermenter keeps warmth, air, food and sourness right, and keeps other microbes out.",
          "Four phases: getting ready, doubling, standstill, dying off.",
          "Growth stops when something runs out or waste piles up.",
          "Enzymes aren't alive. They do one job each, without being used up."],
  eqs=[("\\text{number after } n \\text{ doublings} = \\text{number at the start} \\times 2^n", "Only as long as nothing runs short."),
       ("\\text{sugar} \\rightarrow \\text{carbon dioxide} + \\text{alcohol}", "What yeast does without air.")],
  mis=[(BADALL, "Most bacteria do us no harm, and many help. Curd, idli batter, cheese and pickles are full of living bacteria. They keep the harmful ones away with their acid."),
       (FOREVER, "Something always runs out: food, air or room. If a bacterium doubled every 20 minutes for two days without a stop, its offspring would weigh more than the Earth."),
       (ALIVE, "An enzyme is a protein, one large molecule. It doesn't eat, grow or multiply. It cuts up a stain and then goes on to the next one.")],
  worked=[
    WX("From one to a million", "A curd bacterium divides every 30 minutes at 40 °C. One of them falls into a drop of milk at 8 in the evening. How many could there be at 6 in the morning, if nothing runs short?",
       [STEP("plan", "Number of doublings = time ÷ time for one. Then multiply by 2 as often."),
        STEP("solve", "From 8 to 6 o'clock: 10 hours = 600 minutes, and $600 \\div 30 = 20$ doublings."),
        STEP("solve", "$2^{10} = 1024$, about a thousand. $2^{20} = 1024 \\times 1024 \\approx 1\\,000\\,000$."),
        STEP("check", "A million after one night. A whole spoon of curd begins with thousands of millions of them, so the milk is ready long before they run out of sugar.")],
       "about one million"),
    WX("What does the curve say?", "The graph shows bacteria in a tank. When is growth fastest? When should you harvest them? And what may have happened at hour 18?",
       [STEP("plan", "Fastest is where the curve is steepest. The highest point gives the largest harvest."),
        STEP("solve", "Steepest between hours 8 and 10: from 36 to 68 million, 16 million more in each hour."),
        STEP("solve", "The top is reached at about hour 14. Waiting longer brings nothing and costs warmth and air."),
        STEP("solve", "From hour 18 on more of them die than are born. The sugar is probably gone, or waste has made the broth too sour."),
        STEP("check", "To find out which, add a little sugar to a sample. If it grows again, sugar was missing.")],
       "fastest at hours 8 to 10; harvest at hour 14; food gone or too much waste", figure=GROW,
       your_turn=(2, N(1, "o3", "Another tank has 12 million bacteria in a drop at hour 5 and 60 million at hour 8. By how many million do they grow in an hour, on average?", 16, "", "(60-12)/(8-5)",
           ["Growth = difference ÷ time.", "$60 - 12 = 48$ million.", "In 3 hours.", "$48 \\div 3 = 16$."], "$48 \\div 3 = 16$ million an hour."))),
    WX("How long does a tank of sugar last?", "A fermenter of 2000 litres holds 20 g of sugar in each litre. The bacteria make 0.5 g of new bacteria from each gram of sugar. How many kilograms of bacteria can there be at most? By how much would twice the sugar raise it?",
       [STEP("plan", "First the sugar in the whole tank, then the share that becomes bacteria."),
        STEP("solve", "$2000 \\times 20 = 40\\,000$ g = 40 kg of sugar."),
        STEP("solve", "$40 \\times 0.5 = 20$ kg of bacteria."),
        STEP("solve", "Twice the sugar: 40 kg, if there is enough air for them all."),
        STEP("check", "That is 10 g in a litre. In the model the curve has its top at just about 10.")],
       "20 kg; with twice the sugar 40 kg"),
    WX("Is the powder alive?", "Ravi washes two cloths with egg on them in the same washing powder with enzymes, one at 40 °C and one in boiling water. Only the first one comes out clean. His brother says: “The boiling water has killed the enzyme animals.” Correct him.",
       [STEP("plan", "What is an enzyme, and what does heat do to it?"),
        STEP("solve", "An enzyme is a protein with a certain shape. It isn't alive, so it can't be killed."),
        STEP("solve", "At 40 °C it fits onto the protein of the egg and cuts it into small pieces, which dissolve."),
        STEP("solve", "In boiling water it loses its shape for good, like the white of an egg that is fried. Then it fits nothing any more."),
        STEP("check", "Besides, heat makes the egg set on the cloth. So with enzymes warm is better than hot.")],
       "The enzyme has lost its shape; it was never alive")],
  problems=[
    # ---- Day 1: in the kitchen ----
    D(1, C(1, "o1", "What makes milk set when it turns into curd?", [("The cold of the night", "Curd sets better when it is warm."), ("*Acid that bacteria make from milk sugar", "Yes: the protein sets in the acid."), ("Yeast that blows gas into the milk", "Yeast works in bread dough."), ("Water that leaves the milk as steam", "Then it would only get thicker.")],
      ["How does curd taste?", "Sour.", "What does this tell you about what is in it?", "An acid. Who has made it?"], "Bacteria turn milk sugar into lactic acid, and in acid the protein sets.")),
    D(1, F(C(1, "o1", "In which of the three does **gas** do the work that we want?", [("In the curd", "Acid does it here."), ("*In the bread dough", "Yes: yeast blows it up."), ("In the kanji", "Acid and salt do it here."), ("In none of them", "Look at the bubbles.")],
      ["What do you see in the dough?", "Bubbles.", "Who makes them?", "Yeast, a fungus with single cells."], "Yeast turns sugar into carbon dioxide, and the bubbles lift the dough."), figure=KITCHEN)),
    D(1, O(2, "o1", "Put the steps of a night with curd in order.", ["Milk is boiled and cools down to lukewarm", "A spoon of old curd is stirred in", "The bacteria feed on milk sugar and double", "More and more acid collects", "The protein of the milk sets"],
      ["Why is the milk boiled first?", "To kill other microbes.", "And why must it cool down before the spoon goes in?", "Heat would kill the curd bacteria too. What happens then?"], "Boil and cool, add curd, doubling, acid, setting.")),
    D(1, N(2, "o1", "A spoon of curd puts 3 thousand million bacteria into the milk. They double every 40 minutes. How many **thousand million** are there after 4 hours?", 192, "", "3*2^(240/40)",
      ["How many doublings fit into 4 hours?", "$240 \\div 40 = 6$.", "$2^6 = 64$.", "$3 \\times 64 = 192$."], "$3 \\times 2^6 = 192$ thousand million.")),
    D(1, S(2, "o1", "Meena explains why her bread is full of holes. Which line is wrong?", ["Yeast feeds on sugar in the dough.", "It gives off carbon dioxide.", "The bubbles stay caught in the sticky dough.", "In the oven the yeast goes on growing until the bread is done."], 3, "Heat kills the yeast after a few minutes in the oven. The bubbles are there already, and they grow because hot gas expands.",
      ["How hot is an oven?", "About 200 °C.", "Does a living cell survive that?", "No. So line 4 is wrong."], "Line 4: the yeast dies in the oven.")),
    D(1, X(3, "o1", "Carrots in plain water rot within three days and smell bad. Carrots in salt water with mustard become kanji, which keeps for weeks. Explain the difference, and say why one shouldn't open the jar with dirty fingers.",
      "In plain water all kinds of microbes grow, and some of them break down the protein of the carrots and make smelly and harmful substances. Salt draws water out of most microbes, so they can't grow. But the bacteria that make lactic acid can stand salt. They have the sugar of the carrots for themselves and multiply. In doing so they make the water sour, and the sourer it gets, the fewer others can live there. So the salt gives them a start, and then they defend their jar themselves. On dirty fingers there are many other microbes and grease. If a lot of them get in before it is sour enough, moulds can grow on top and spoil it.",
      ["Plain water: all microbes grow, and rotting sets in.", "Salt keeps most of them away, but not those that make acid.", "Acid keeps the others away later on.", "Dirty fingers bring in other microbes."],
      ["What does salt do to most microbes?", "It draws water out of them.", "Which ones can bear it?", "Those that make acid. What does the acid do?"],
      "Salt stops most microbes, the acid makers take over, and their acid protects the jar. Dirty fingers bring in others.")),
    D(1, N(3, "o1", "Yeast makes 0.25 litres of gas from 1 g of sugar. The dough from 400 g of flour has a volume of 0.5 litres, and 60% of the gas stays in it. How many grams of sugar must be fermented, so that the dough becomes three times as large?", 6.67, "g", "(0.5*3-0.5)/0.6/0.25",
      ["How much gas has to be in the dough at the end?", "$1.5 - 0.5 = 1$ litre.", "How much has to be made, if only 60% stays?", "$1 \\div 0.6 = 1.67$ litres. Now divide by 0.25."], "$1 \\div 0.6 \\div 0.25 = 6.7$ g: less than two teaspoons. Flour alone provides a part of it, because its starch is turned into sugar."), ch=True),
    # ---- Day 2: the tank and the curve ----
    D(2, LABEL(2, "o2", "A fermenter. Name the parts.", L_TANK, PT,
      ["Which part turns?", "The stirrer, with its motor on top.", "What goes round the outside?", "stirrer on top, air inlet on the left, cooling jacket outside, sensor in the broth, outlet at the bottom."], "Stirrer, air inlet, sensor, cooling jacket, outlet.", extra=["filter"])),
    D(2, C(2, "o2", "Why does a fermenter have to be **cooled**, although the bacteria like it warm?", [("So that the broth doesn't freeze", "It is far from that."), ("*The bacteria give off heat themselves", "Yes: in a large tank it can't get out fast enough."), ("The stirrer would rust in the warmth", "It is made of steel that doesn't rust."), ("Cold water holds the bacteria together", "It doesn't even get to them.")],
      ["What do living things set free when they respire?", "Energy, a part of it as heat.", "How many bacteria are in the tank?", "More than anyone can count. What would happen without cooling?"], "So many bacteria heat the broth, and above 45 °C most of them die.")),
    D(2, C(2, "o2", "Before a new batch the empty tank is filled with hot **steam**. What for?", [("To warm it up for the bacteria", "It has to cool down again first."), ("To fill it with water", "That is done through a pipe."), ("*To kill all other microbes in it", "Yes: otherwise they would eat up the sugar."), ("To press the old air out", "That isn't the aim.")],
      ["Who else would like the sugar broth?", "All kinds of microbes.", "What do they do to the harvest?", "They eat it up or spoil it. How do you get rid of them?"], "Only the one microbe that is wanted shall grow.")),
    D(2, F(C(1, "o3", "In which phase of the curve do as many bacteria die as are born?", [("In phase 1", "Hardly any die here, and hardly any are born."), ("In phase 2", "Far more are born here."), ("*In phase 3", "Yes: the curve is flat."), ("In phase 4", "More of them die here.")],
      ["What does the curve do when births and deaths are equal?", "It stays at one height.", "Where is it flat and high?", "At 3."], "Phase 3: the number stays the same."), figure=GROW)),
    D(2, N(2, "o3", "In phase 2 the bacteria in a tank double every 45 minutes. How many **times** as many are there after 3 hours?", 16, "", "2^(180/45)",
      ["How many doublings in 180 minutes?", "$180 \\div 45 = 4$.", "$2 \\times 2 \\times 2 \\times 2$.", "16."], "$2^4 = 16$ times as many.")),
    D(2, X(3, "o3", "A factory makes a medicine from a mould. The mould makes it only in phase 3, when the sugar gets scarce. Suggest how the manager should run the tank to get a lot of it, and say what would go wrong if he always gave plenty of sugar.",
      "First he needs a lot of mould, so in the beginning he gives plenty of sugar and air and keeps it warm. The mould goes through phase 2 and multiplies. When there is enough of it, he lets the sugar run low, so that the mould gets into phase 3 and begins to make the medicine. To keep it from dying, he then drips in only very little sugar, just enough to live on. In this way phase 3 lasts for days and not for hours. If he always gave plenty of sugar, he would get a tank full of mould and hardly any medicine. If he gave none at all, it would die off soon.",
      ["First much food, so that there is a lot of mould.", "Then let the sugar run low: phase 3.", "Give a little to lengthen phase 3.", "Always plenty: mould, but no medicine."],
      ["What do you need first?", "A lot of mould. Which phase?", "Phase 2. And when does it make the medicine?", "In phase 3. How can you make this phase long?"],
      "Feed well first, then let the sugar run low and only drip in a little. With plenty all the time there is mould, but no medicine.")),
    D(2, N(3, "o3", "A single bacterium weighs $1 \\times 10^{-12}$ g and doubles every 20 minutes. After how many hours would its offspring weigh 1 tonne, which is $1 \\times 10^6$ g, if nothing ran short? Use $2^{10} \\approx 10^3$.", 20, "h", "6*10*20/60",
      ["How many times as heavy is a tonne?", "$10^6 \\div 10^{-12} = 10^{18}$.", "$10^{18} = (10^3)^6 \\approx 2^{60}$, so 60 doublings.", "$60 \\times 20 = 1200$ minutes = 20 hours."], "60 doublings, 20 hours. As the world isn't full of bacteria, something has always run short before.", tol=0.03), ch=True),
    # ---- Day 3: the model ----
    MODEL(N(1, "o3", "Take 37 °C, 20 g of sugar and air. How many grams of bacteria are in a litre after **8 hours**?", 2.4, "", "2.4",
      ["Set the time to 8 hours.", "Read the green box.", "It is between 2 and 3.", "2.4."], "2.4 g in a litre, and 15 g of sugar are left.", tol=0.03)),
    MODEL(C(2, "o3", "Find the **temperature** at which there are the most bacteria after 8 hours.", [("20 °C", "They wake up slowly here."), ("30 °C", "Better, but there is a faster one."), ("*37 °C", "Yes: as warm as your body."), ("45 °C", "Their enzymes begin to fail here.")],
      ["Keep the time at 8 hours.", "Move the temperature slowly from 20 to 50.", "Watch the green box.", "It is highest at 37."], "At 37 °C. These bacteria live in the gut of warm-blooded animals.")),
    D(3, N(2, "o3", "Set the time to 10 hours, and change only the sugar at the start: 10, 20, 30, 40 g. By how many grams do the bacteria grow for each gram of sugar more? Round to one decimal place.", 0.5, "", "0.5",
      ["Write down the bacteria for 20 g and for 40 g of sugar.", "9.7 and 19.8 g.", "10 g more bacteria for 20 g more sugar.", "$10 \\div 20 = 0.5$."], "About 0.5 g of bacteria from each gram of sugar. The rest is burned for energy.", tol=0.06), usesModel=True),
    D(3, C(2, "o3", "Switch the **air** off. What is different at the end?", [("Nothing grows at all in the tank", "Look at the curve: it does rise."), ("They grow faster, because air is a poison for them", "Compare the two curves."), ("*They grow more slowly, and only to a fifth", "Yes: without oxygen they get far less energy out of sugar."), ("They grow as much, but later", "The top of the curve is lower.")],
      ["Where is the top of the curve with air?", "At about 10 g.", "And without it?", "At about 2 g."], "Without oxygen sugar gives much less energy, so less becomes new bacteria."), usesModel=True),
    D(3, K(2, "o3", "Move the time from 0 to 36 hours and watch the green box. Which graph shows the **bacteria**, on an ordinary axis with equal steps?", "bacteria (up) against time (across)", ["rising-line", "rising-curve-up", "hump", "flat"], "hump",
      "Yes: up, and after hour 10 slowly down again.", {"rising-line": "They don't grow by the same amount in each hour, and they don't grow for ever.", "rising-curve-up": "This is right until hour 9. What comes after that?", "flat": "There are a thousand times as many at hour 10 as at the start."},
      ["How many grams are there at hour 0, at hour 10 and at hour 36?", "0.01, then 9.7, then 3.0.", "So what does the curve do first, and what later?", "It goes up and comes down again."], "Up, a top when the sugar is gone, and down again. In the picture of the model each line means ten times as many. That is why it looks different there."), usesModel=True),
    D(3, M("Read these numbers from a tank in a dairy, and answer.",
      [C(2, "o3", "In which two hours does the number grow by the largest **factor**?", [("From 0 to 2 h", "From 4 to 5: hardly more."), ("*From 2 to 4 h", "Yes: from 5 to 20, four times as many."), ("From 4 to 6 h", "From 20 to 60: three times."), ("From 6 to 8 h", "From 60 to 90: one and a half times.")],
         ["Divide each number by the one before.", "$5 \\div 4$, $20 \\div 5$, $60 \\div 20$, $90 \\div 60$.", "1.25, 4, 3, 1.5.", "The largest is 4."], "Four times as many in two hours: they double once an hour."),
       N(2, "o3", "How many thousand million would there be at hour 6, if they had gone on growing by the same factor as from hour 2 to hour 4?", 80, "", "20*4",
         ["By which factor did they grow?", "4 times.", "$20 \\times 4$.", "80, but there were only 60."], "$20 \\times 4 = 80$. In fact there were 60, so something had already begun to run short.")],
      table=TABLE(["Hours", "Thousand million in a spoon"], [["0", "4"], ["2", "5"], ["4", "20"], ["6", "60"], ["8", "90"], ["10", "92"]]))),
    D(3, X(3, "o3", "Two tanks of the same size run with the same bacteria. In the first one all 40 g of sugar are put in at once. In the second one 10 g are put in, and then 10 g more each time it is nearly used up. Use what the model shows about sugar and air to say which tank is safer, and why it may even give more.",
      "In the first tank 20 g of bacteria grow in a litre in only ten hours. Nearly all of it happens in the last two hours, because in each half hour there are twice as many. Then they need a huge amount of air at once, and give off a lot of heat at once. If the air can't get in fast enough, they have to live without oxygen, and the model shows that only a fifth as much grows then. And if the cooling isn't strong enough, the tank gets too hot, and above 48 °C they die. In the second tank growth slows down each time sugar is short, so the demand for air and the heat are spread out over many hours. The same sugar is used in the end, but under good conditions. So it is safer, and where air is short it gives more.",
      ["At once: most of the growth happens in the last hours.", "Then much air is needed and much heat is given off at once.", "Without enough air only about a fifth as much grows.", "In portions: air and heat are spread out over time."],
      ["When is most of the sugar eaten in the first tank?", "In the last two hours.", "What do they need then, and what do they give off?", "Air and heat. What if one of the two gets out of hand?"],
      "All at once asks for too much air and cooling in the last hours. In portions both are spread out, and less is lost."), ch=True, usesModel=True),
    # ---- Day 4: the investigation, enzymes and clean-up ----
    D(4, DATA(2, "o3", "Use your own table. Plot how far the dough has risen against the sugar, and draw the best straight line. By how many centimetres does each further teaspoon of sugar make it rise?", "slope", 0, 1, 2.04, "cm",
      ["Sugar goes across, the rise goes up.", "Draw a straight line through the middle of the points.", "Gradient = rise ÷ run.", "The gradient is {value} cm for each teaspoon."], "Each further teaspoon lifts the dough about {value} cm higher.", tol=0.12)),
    D(4, C(2, "o3", "The extra glass had **eight** teaspoons of sugar and hardly rose at all. Why?", [("Yeast doesn't like sweet things", "It lives on sugar."), ("The sugar was too heavy to lift", "A few grams don't matter."), ("*So much sugar draws water out of the yeast cells", "Yes: this is osmosis."), ("Sugar turns into acid and kills the yeast", "Yeast makes gas and alcohol.")],
      ["What happens to a potato cell in strong sugar water?", "It loses water.", "Is a yeast cell any different?", "No. Can it work when it is dried out?"], "Outside there is more dissolved stuff than inside, so water leaves the cells. In this way jam keeps as well.")),
    TOOL(C(2, "o3", "Two glasses with the same sugar rose by 3.1 and 3.9 cm. What do you do?", [("You take the larger one, because it looks much better", "That would be picking."), ("You leave both out", "Then you have no value at all."), ("*You write down both, and work out the mean", "Yes."), ("You write down 3.1 for both", "That would be false.")],
      ["Is one of the two values wrong?", "You can't know that.", "What can you do with two values?", "Take the mean: 3.5 cm. What may have been different?"], "The mean is 3.5 cm. The difference shows how exactly you can trust one single glass.")),
    D(4, C(2, "o4", "A washing powder “with enzymes” doesn't take out a **rust** stain. Why?", [("The enzymes have died in the box on the shelf", "They were never alive."), ("*Enzymes fit only certain substances, not rust", "Yes: they cut protein, fat or starch."), ("Rust is too old", "Age isn't the reason."), ("The water was too wet", "Water can't be.")],
      ["What do the enzymes in washing powder cut?", "Protein, fat and starch.", "Where do these come from?", "From living things. And rust?"], "Each enzyme does one job. Rust is iron oxide, and no enzyme in the box fits it.")),
    D(4, F(N(2, "o4", "A cow gives 10 kg of dung a day, and 1 kg of dung gives 0.04 cubic metres of biogas. A family needs 1.2 cubic metres a day for cooking. How many cows does it need?", 3, "", "1.2/(10*0.04)",
      ["How much gas comes from one cow in a day?", "$10 \\times 0.04 = 0.4$ cubic metres.", "$1.2 \\div 0.4$.", "3."], "$1.2 \\div 0.4 = 3$ cows, and the dung is still good as fertiliser afterwards."), figure=JOBS)),
    D(4, X(3, "o4", "After a tanker accident one team wants to wash the beach with hot water. Another wants to spread a little nitrogen fertiliser on it and wait. Explain what the second team is counting on, and name one advantage and one drawback.",
      "The second team is counting on bacteria that live in the sea already and feed on oil. Oil gives them carbon and energy, but hardly any nitrogen, and they need that for their protein. With fertiliser they multiply, and break the oil down into carbon dioxide and water. An advantage is that small animals in the sand stay alive, while hot water would cook them and wash the oil deeper in. A drawback is that it takes months. And if too much fertiliser gets into the water, algae may bloom.",
      ["Bacteria that feed on oil are there already.", "They lack nitrogen, so fertiliser speeds them up.", "Advantage: for example it is gentle, or cheap.", "Drawback: for example it is slow, or algae may bloom."],
      ["Who lives on oil?", "Certain bacteria in the sea.", "What is missing in oil that they need for protein?", "Nitrogen. What is good about this way, and what isn't?"],
      "Oil-eating bacteria grow faster with nitrogen. It is gentle and cheap, but slow, and too much fertiliser makes algae bloom.")),
    D(4, N(3, "o4", "A litre of petrol sets 2.3 kg of carbon dioxide free, and a litre of alcohol 1.5 kg. But the alcohol gives only two thirds of the energy. Cane took the carbon of the alcohol out of the air before; growing and making it costs 0.6 kg for each litre. How many kilograms of carbon dioxide does alcohol save compared with **one litre of petrol** for the same way?", 1.4, "kg", "2.3-1.5*0.6",
      ["How many litres of alcohol replace one litre of petrol?", "$1 \\div \\frac{2}{3} = 1.5$ litres.", "The 1.5 kg from burning were in the air before. What counts is $1.5 \\times 0.6 = 0.9$ kg.", "$2.3 - 0.9 = 1.4$ kg."], "$2.3 - 0.9 = 1.4$ kg, about 60%. But cane needs land and very much water, and that belongs on the scales too."), ch=True)],
  exit=[
    C(1, "o1", "What do curd bacteria and yeast have in common?", [("Both are fungi", "Only yeast is."), ("*Both feed on sugar", "Yes: one makes acid of it, the other gas and alcohol."), ("Both make acid", "Yeast makes gas and alcohol."), ("Both work best in the fridge", "They need warmth.")],
      ["What do the bacteria in milk live on?", "Milk sugar.", "And yeast in dough?", "Sugar as well."], "Both live on sugar."),
    C(2, "o2", "The cooling of a fermenter breaks down. What happens first?", [("The bacteria freeze", "They don't get cold."), ("*The broth gets hotter and hotter", "Yes: they give off heat themselves."), ("The sugar runs out at once", "It lasts for a while."), ("The air can't get in any more", "It has its own pipe.")],
      ["Where does heat come from in the tank?", "From the bacteria.", "Who carries it away?", "The cooling water. And without it?"], "Their own heat stays in the tank, and in the end it kills them."),
    N(2, "o3", "A bacterium divides every 30 minutes. How many come from one in 3 hours?", 64, "", "2^(180/30)",
      ["How many divisions?", "$180 \\div 30 = 6$.", "$2^6$.", "64."], "$2^6 = 64$."),
    C(2, "o3", "Why does the growth curve get flat in phase 3?", [("The bacteria are tired and take a rest", "They don't get tired."), ("All of them have died", "Then there would be none left."), ("*Food runs short, and as many die as are born", "Yes."), ("They have all become too large to divide", "They stay small.")],
      ["What did they have plenty of at the start?", "Sugar and air.", "And now?", "Too little of it, and a lot of waste. What does this do to births and deaths?"], "As many die as are born."),
    X(2, "o4", "“Bacteria are germs, and germs have to be killed.” Write three or four sentences to a cousin who believes this.",
      "Only a few kinds of bacteria make us ill. Many others work for us: some make curd out of milk, others turn dung into cooking gas, and in the sea some even eat up oil. In your gut there live thousands of millions of them that help you with your food. So wash your hands before you eat, but don't be afraid of curd.",
      ["Only a few make us ill.", "A useful example from food.", "A useful example from medicine, clean-up or fuel.", "Hygiene stays important."],
      ["Do all bacteria make us ill?", "No, only a few.", "Where do they help in the kitchen?", "In curd and idli batter. And outside it?"],
      "Few are harmful. Others make curd, biogas and medicine, or eat oil. Wash your hands all the same.")],
  prediction=PRED("hours", "A tank holds broth at 37 °C with plenty of air and 20 g of sugar in a litre. After **8 hours** there are **2.4 g** of bacteria in a litre, and they double about every 40 minutes.",
      "After 20 hours there are only 6.2 g. It looked as if they would go on for ever: another 12 hours would be 18 doublings, and more than 600 kg in a litre! But each gram of bacteria costs 2 g of sugar. At hour 10 all of it is gone, and there are just about 10 g of bacteria. From then on they live on their stores, and slowly die off. One thing always runs out first. Try it with 40 g of sugar.",
      "On the left is a steel tank with a stirrer, air from below and water round it. Small orange squares are sugar, green rods are bacteria. On the right you see how many there are; each line up means ten times as many.",
      frm=8, to=20, set={"temp": 37, "sugar": 20, "air": 1}, question="They double about every 40 minutes, and the tank runs on. How many grams of bacteria are in a litre after **20 hours**?", caption="From hour 8 to hour 20 in a tank with 20 g of sugar in a litre."),
  inv=INV("How does sugar change the rise of dough?",
      "Sugar in the dough: 0, ½, 1 and 1½ level teaspoons", "How far the dough has risen after one hour, in centimetres",
      ["100 g of flour and a quarter teaspoon of dry yeast in each", "60 mL of lukewarm water in each", "The same kind of glass, side by side in a warm place"],
      ["Mix 100 g of flour (about 8 tablespoons), a quarter teaspoon of dry yeast and the sugar in a bowl.", "Add 60 mL of lukewarm water and knead for two minutes. Use a stopwatch, so that each dough gets the same.", "Press the dough flat into a tall, straight glass. Mark its height with a strip of tape.", "Do the same with 0, ½, 1 and 1½ teaspoons of sugar. Label the glasses.", "Stand them side by side in a warm place, with a damp cloth over them, for one hour.", "Measure from the tape to the middle of the top, and write it down.", "As an extra, make a fifth glass with 8 teaspoons. First write down what you expect. Don't put it in your table.", "Nothing is wasted: an adult can bake the dough into flat breads."],
      "Lukewarm water, never hot. Don't eat raw dough. Only an adult uses the oven or the tawa.",
      [("Sugar", "teaspoons"), ("Rise in one hour", "cm")],
      "By how much did each further half teaspoon lift the dough? Does the dough rise even without sugar, and where does the yeast get its food then? What happened in the glass with 8 teaspoons, and what does it have to do with jam?"),
  sample=[[0, 1.5], [0.5, 2.6], [1, 3.5], [1.5, 4.6]],
  vocab=[("Fermentation", "Microbes change food or other stuff, mostly without air."), ("Fermenter", "A closed tank in which microbes grow under control."), ("Lactic acid", "What curd bacteria make from sugar."), ("Growth curve", "The number of microbes against time."),
         ("Sterile", "Free of all living microbes."), ("Enzyme", "A protein that does one job in living things, over and over again."), ("Biogas", "A gas that burns, made by bacteria from dung or waste without air."), ("Biofuel", "Fuel made from plants or waste of today.")],
  judge=J("A dairy has two tanks with curd. One is ready after six hours, the other is still liquid. Both got milk of 42 °C and a spoon of curd for each litre.",
      "Anu: “The milk in the second tank was still at 75 °C when the curd was put in. It had not cooled down yet.”",
      "Dev: “The second tank needs more sugar. Then the bacteria will wake up.”",
      "a", "Anu has found a reason that fits. At 75 °C the curd bacteria die within minutes, and dead bacteria make no acid, however long you wait. Milk has plenty of sugar of its own, about 5 g in 100 mL, so more of it won't help. A thermometer reading at the moment when the curd goes in decides it. The remedy is to let it cool to about 42 °C and add fresh curd."),
  puzzle=("In February 1941 a policeman in Oxford lay dying. A small cut had gone bad, and his whole body was full of bacteria. Doctors gave him a new powder that nobody had ever been given before: penicillin. Within a day he was better, and after four days he sat up and ate. Then the powder ran out. They even got it back out of his urine and gave it to him again. It wasn't enough, and he died. Only three years later there was penicillin for every wounded soldier. What had changed in so short a time?",
      "The medicine was the same. What had changed was the way of growing the mould. In Oxford it grew like a skin on top of a flat layer of broth, in milk bottles, pie dishes and even bedpans. It needs air, so it grew only on the surface, and one patient used up what hundreds of dishes gave. In America engineers learned to grow it **inside** a deep tank, by blowing air through the broth and stirring. Now every drop had air, and a tank of 50,000 litres did the work of a field of dishes. And it got better food, a syrup left over from making starch. The third step came from a market. The best of all moulds sat on a rotten melon, and it made many times as much penicillin as Fleming's. Air, food and the right microbe: these were the three sliders of your model."),
  toolkit=("Repeat readings and averages", "One glass of dough tells you little. Perhaps the yeast was clumped, or the glass stood nearer to the stove. So scientists make each measurement **three times** if they can, and give the **mean**. They also say how far the values lie apart: 3.5 cm, give or take 0.4 cm. If the difference between two kinds of dough is smaller than this spread, you can't claim that one of them rises better. If you have only four glasses, do the whole thing again tomorrow, or put your values together with those of a friend."))

set_topics(A3, {"o1": "bio.fermentation", "o2": "bio.fermentation", "o3": "bio.fermentation", "o4": "bio.enzymes-clean"})
