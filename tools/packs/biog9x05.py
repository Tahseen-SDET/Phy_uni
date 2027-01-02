"""Grade 9 Biology, X5 A balanced diet (ICSE 9, Nutrition; IGCSE 7.1; CBSE Class 6).
Two concepts: what each nutrient does, with fibre and water; what happens when one is missing.
This lesson never counts energy and never weighs the learner: it is about what food does for a body, not about how much somebody should eat.
Facts: plant iron is taken in to about 5%, vitamin C raises that up to threefold, tea lowers it to less than half; Eijkman saw the hens in Java about 1890
and Grijns showed that something was missing in polished rice; salt with iodine is sold all over India since the 1980s.
Written from ICSE's and Cambridge's syllabuses; no textbook was used."""
from lib import *
from draw import P, ar, box, circ, dot, gl, ic, ln, set_topics, sw, tx
from bio import *
from biog9x01 import L_

MUCH = "The more vitamins, the better."
ENERGY = "Vitamins give you energy."
ALLIN = "What you eat is what gets into your blood."

# ---------- pictures ----------
STEEL, STEELE = '#e6ebf1', '#8a97ab'
def bowl(x, y, c, e, r=23): return [blob(oval(x, y, r, r, n=12), '#f3f6f9', STEELE, 2), blob(oval(x, y, r * .78, r * .78, n=12), c, e, 1.3)]
def thali(x, y):
    it = [blob(oval(x, y, 88, 86, n=16), STEEL, STEELE, 2.6), blob(oval(x, y, 79, 77, n=16), '#f4f6f9', '#b9c3d1', 1.2)]
    it += bowl(x - 40, y + 42, '#e2b93b', '#a37c12') + [blob(oval(x - 46 + 8 * i, y + 40 + 5 * (i % 2), 3, 2.2, n=6), '#c99a1e', '#a37c12', .6) for i in range(3)]
    it += bowl(x + 8, y + 55, '#4f8f3a', '#2f5f22') + [L_([(x - 4, y + 52), (x + 4, y + 60), (x + 12, y + 52), (x + 20, y + 59)], '#7fbf5a', 2.4)]
    it += bowl(x + 50, y + 32, '#fbfbf6', '#c9cbbb')
    it += [blob(oval(x - 24, y - 24, 38, 26, 10, 12, .07, 3), '#fdfdf9', '#b9b9a4', 1.6)] + [blob(oval(a, b, 3.4, 1.3, r), '#ffffff', '#b9b9a4', .8) for a, b, r in ((x - 40, y - 20, 20), (x - 26, y - 32, -30), (x - 12, y - 18, 40), (x - 30, y - 12, 0), (x - 8, y - 30, 10))]
    it += [blob([(x + 30, y - 46), (x + 20, y - 30), (x + 30, y - 12), (x + 50, y - 8), (x + 54, y - 26), (x + 46, y - 44)], '#f4df4a', '#a08a10', 1.8), blob([(x + 34, y - 41), (x + 27, y - 29), (x + 33, y - 17), (x + 46, y - 14), (x + 49, y - 27), (x + 43, y - 39)], '#fbf2a4', '#c9b43a', 1)]
    return it
THALI = P(194, [*thali(172, 98), ln([[134, 74], [84, 48]], 4, 1.2), tx('rice, roti', 42, 52, 1), tx('starch', 42, 34, 2), ln([[130, 142], [86, 158]], 4, 1.2), tx('dal', 62, 168, 1), tx('protein', 46, 150, 2), ln([[186, 156], [254, 182]], 4, 1.2), tx('greens', 288, 186, 1), tx('iron, vitamin A', 296, 168, 2), ln([[226, 130], [262, 122]], 4, 1.2), tx('curd', 288, 128, 1), tx('calcium', 292, 110, 2), ln([[212, 72], [262, 56]], 4, 1.2), tx('lemon, fruit', 302, 62, 1), tx('vitamin C', 302, 44, 2), tx('+ water', 42, 102, 3)],
          "A thali seen from above. Rice gives starch, dal protein, greens iron and vitamin A, curd calcium, lemon or fruit vitamin C. And there is water to drink.", W=350)
L_THALI = P(186, [*thali(165, 94)], "A thali from above with five things on it.", W=330)
PT = [('starch', (32, 40), (128, 70), 'the white heap', 'It is the quickest fuel for your cells.', ['carbohydrate', 'carbohydrates']), ('protein', (32, 150), (118, 136), 'the yellow bowl', 'It brings amino acids, to build and to repair.', ['proteins']), ('iron', (300, 172), (176, 150), 'the dark green bowl', 'Red blood cells need it.', ['iron and vitamin A', 'fe']), ('calcium', (304, 128), (222, 126), 'the white bowl', 'It makes bones and teeth hard.', ['ca']), ('vitamin C', (304, 40), (206, 66), 'the yellow wedge', 'It keeps gums and skin firm.', ['ascorbic acid'])]
JOBS = P(164, [*[z for x, c, h, a in ((58, 2, 'FUEL', ('starch, sugar', 'fat')), (172, 1, 'BUILD', ('protein', 'calcium, iron')), (286, 3, 'PROTECT', ('vitamins', 'minerals'))) for z in (box(x - 52, 14, 104, 106, c, True), tx(h, x, 134, c), tx(a[0], x, 42), tx(a[1], x, 24))],
           blob([(58, 62), (44, 72), (46, 88), (54, 98), (57, 110), (66, 100), (72, 86), (70, 70)], '#e0782f', '#a8481a', 2), blob([(58, 64), (52, 72), (56, 84), (64, 76), (64, 68)], '#f7c04a', '#d98a1e', 1.2), *[sw(150 + 23 * (i % 2) - (11 if i // 2 == 1 else 0) + 2, 62 + 15 * (i // 2), 20, 12, '#c9745a') for i in range(6)], blob([(286, 112), (264, 104), (266, 82), (286, 62), (306, 82), (308, 104)], '#4fae8f', '#1f6f5a', 2.2), L_([(276, 88), (284, 78), (298, 98)], '#ffffff', 4), tx('and for all of them: water and fibre', 172, 0, 1)],
         "Three jobs of food. Fuel: starch, sugar and fat, with a flame. Build: protein, calcium and iron, with bricks. Protect: vitamins and minerals, with a shield. All of them need water and fibre.", W=346)
def signs():
    it = []
    for x, a_, b_, mis_ in ((36, 'night', 'blindness', 'vitamin A'), (104, 'bleeding', 'gums', 'vitamin C'), (172, 'bent', 'bones', 'vitamin D'), (240, 'swollen', 'neck', 'iodine'), (308, 'pale and', 'tired', 'iron')): it += [tx(a_, x, 26), tx(b_, x, 9), tx(mis_, x, -10, 2)]
    it += [blob([(12, 76), (24, 88), (36, 92), (48, 88), (60, 76), (48, 64), (36, 60), (24, 64)], '#ffffff', '#33425c', 2), circ(36, 76, 11, 1), blob(oval(36, 76, 5.5, 5.5, n=8), '#1d2a44', '#1d2a44', 1)]
    it += [blob([(78, 82), (90, 96), (104, 92), (118, 96), (130, 82), (118, 78), (104, 80), (90, 78)], '#d96a6f', '#9c3a40', 2), *[blob(roundbox(84 + 10 * i, 62, 9, 20, 3), '#fdfdf6', '#9fa9b8', 1.3) for i in range(4)], *[blob(oval(x, 75, 2.6, 4, n=6), '#c2232e', '#8a1420', .8) for x in (93, 113)]]
    it += [L_([(160, 104), (152, 84), (156, 64), (164, 48)], '#e9dfc4', 9), L_([(184, 104), (192, 84), (188, 64), (180, 48)], '#e9dfc4', 9), *[L_(p, '#8a7f5f', 1.4) for p in ([(165, 104), (157, 84), (161, 64), (169, 48)], [(155, 104), (147, 84), (151, 64), (159, 48)], [(189, 104), (197, 84), (193, 64), (185, 48)], [(179, 104), (187, 84), (183, 64), (175, 48)])]]
    it += [blob([(220, 48), (224, 62), (226, 78), (222, 92), (228, 108), (252, 108), (258, 92), (254, 78), (256, 62), (260, 48)], '#e6b48c', '#8a5a34', 2), blob([(226, 64), (230, 76), (240, 72), (250, 76), (254, 64), (246, 54), (240, 60), (234, 54)], '#d98a6a', '#8a4a30', 1.6)]
    it += [blob(oval(a, b, 12, 8, r, 10), c, e, 1.8) for a, b, r, c, e in ((296, 92, 20, '#f0b9b4', '#b5706c'), (318, 80, -15, '#f0b9b4', '#b5706c'), (300, 66, 5, '#f0b9b4', '#b5706c'))] + [blob(oval(a, b, 5, 3, r, 8), '#fae3df', '#e0a9a4', 1) for a, b, r in ((296, 92, 20), (318, 80, -15), (300, 66, 5))]
    return P(124, it, "Five signs that something is missing. Night blindness: vitamin A. Bleeding gums: vitamin C. Bent bones: vitamin D. A swollen neck: iodine. Pale blood cells and tiredness: iron.", W=348)
SIGNS = signs()
def irons():
    it = [ln([[16, 34], [332, 34]], 5, 2)]
    for i, (t, v, c) in enumerate((('with tea', .27, '#9c6a3a'), ('with water', .59, '#3f8fdc'), ('with a fruit', 1.07, '#e08a35'), ('needed', 1.5, '#4fae8f'))):
        x = 54 + 80 * i; it += [sw(x - 23, 34, 46, 72 * v, c), tx(f'{v} mg', x, 34 + 72 * v + 13), tx(t, x, 16, 3 if i == 3 else None)]
    return P(168, it, "Iron that gets into the blood from the same meals: 0.27 milligrams with tea, 0.59 with water, 1.07 with a fruit. About 1.5 are needed.", W=346)
IRONS = irons()

X5 = pack2("X5", year="bio-g9", sim="plate", covers=["bio.nutrients", "bio.deficiency"], prereq=["bio.biomolecules"], focus="what food does for you, and what happens when one thing is missing",
  outcomes=["I can say what starch, fat, protein, fibre and water do in the body, and where they come from.",
            "I can name vitamins and minerals, what they are for, and foods that hold them.",
            "I can link an illness to the thing that is missing, and suggest what helps.",
            "I can work with amounts on a label, and with the share that gets into the blood."],
  hook="Spinach is famous for its iron, and a big bowl of it holds about 3 mg. An adult uses up only 1 to 2 mg a day. So one bowl should be enough, and nobody who eats greens should ever lack iron. Yet more than half of the girls and women in India have too little of it in their blood, and many of them eat greens every day. Where does the iron go?",
  reveal="It goes straight through. From plants only about one part in twenty gets into the blood, and the rest leaves again. But you can change that without eating a single leaf more. If there is something sour and fresh on the same plate, such as lemon, guava or amla, two or three times as much iron gets in. If you drink tea with the meal, it is less than half. So it matters not only what is on your plate, but also what stands beside it. This week you find out what each thing in your food is good for, what happens when one of them is missing, and how a hen in Java led people to the first vitamin.",
  core="Food has three jobs. **Fuel**: starch, sugar and fat. **Building**: protein, and minerals such as calcium. **Protecting**: vitamins and minerals, in tiny amounts. **Fibre** keeps the gut moving, and **water** carries everything. A diet is **balanced** if over some days there is enough of each. If one is missing for months, an illness follows: no vitamin A, **night blindness**; no vitamin C, **scurvy**; no vitamin D, **rickets**; no iodine, **goitre**; no iron, **anaemia**. What you eat isn't all taken in: vitamin C helps iron, and tea hinders it.",
  chapter=[
    SEC("Three jobs",
        "**Fuel.** Starch and sugar are burned first. Fat holds more energy for each gram, is stored, keeps you warm, and cells build their skins from it. **Building.** Protein brings amino acids for muscles, blood and enzymes. While you are growing, you need more of it than your parents. Dal with rice gives all twenty kinds, because each has what the other lacks. **Protecting.** Vitamins and minerals give no energy. You need them in thousandths of a gram, like the drop of oil in a machine: tiny, but without it everything seizes up.",
        figure=JOBS),
    SEC("One plate",
        "On an ordinary thali all of it is there. Rice or roti, dal, something green, curd, and a fruit or a slice of lemon. No single food holds everything, and that is why **mixing** is the whole art. There are no good and bad foods either. A sweet on a feast day harms nobody, and nobody can live on spinach alone. What counts is what you eat over a week or two, and not in one meal. **Balanced** also means that it fits the person: somebody who is growing, working in the fields, expecting a child or getting over an illness needs more of some things.",
        figure=THALI),
    SEC("Fibre and water",
        "**Fibre** is the cellulose of plants. Nobody can digest it, and yet you need it. It fills the gut, holds water, and gives the muscles of the gut something to push against. Without it food creeps along, and this leads to constipation. Fibre is in whole wheat, dal, vegetables and fruit with their skin, but not in milk, egg or white sugar. **Water** makes up more than half of you. It dissolves, carries and cools. You lose about two litres of it a day, and much more in summer. A large part comes back with your food. For the rest you can trust your thirst, and in great heat you should drink before it sets in."),
    SEC("When something is missing",
        "**Vitamin A**, from greens, carrots, mangoes and milk, is needed for seeing in dim light. **Vitamin C**, from fresh fruit, holds the gums and skin together. **Vitamin D** makes calcium go into the bones. You find little of it in food, but your skin makes it in sunlight. **Iodine** is needed for a gland in the neck. If it lacks iodine, it grows and grows. Since our salt has iodine in it, this has become rare. **Iron** carries the oxygen in your red cells. Without it you are pale, tired and out of breath. If a child gets far too little of everything, or too little protein, it stops growing. This comes from hunger and poverty, and never from laziness.",
        figure=SIGNS),
    SEC("On the plate isn't in the blood",
        "Before food can help you, it has to get through the wall of the gut. Sugar gets in almost completely. Of calcium about a third does, and of the iron in plants only about 5%. **Vitamin C** changes the iron so that it dissolves, and then two or three times as much gets in. **Tea and coffee** hold stuff that clings to iron, so less than half is left. So have your tea an hour after the meal. The body also helps itself: if its stores are empty, it lets more iron in. Who is often tired and pale should have the blood tested, and not simply swallow iron tablets.",
        figure=IRONS)],
  points=["Fuel: starch, sugar, fat. Building: protein, calcium. Protecting: vitamins, minerals.",
          "Fibre keeps the gut moving, and water carries everything.",
          "Balanced means enough of each over some days. No single food holds it all.",
          "Missing A: night blindness. C: scurvy. D: rickets. Iodine: goitre. Iron: anaemia.",
          "Vitamin C with the meal lets more iron in, and tea lets less in."],
  eqs=[("\\text{taken in} = \\text{eaten} \\times \\text{share that gets in}", "")],
  mis=[(MUCH, "You need tiny amounts, and then there is enough. Too much of vitamins A and D collects in the body and makes you ill. Tablets are for people who lack something, on a doctor's advice."),
       (ENERGY, "They hold no energy that a cell could use. They help enzymes to get the energy out of starch and fat."),
       (ALLIN, "Much of it passes through. Of the iron in plants only about one part in twenty gets into the blood.")],
  worked=[
    WX("Iron with and without lemon", "A day's food holds 10 mg of iron. With water 6% of it gets into the blood, and with a fruit at each meal 11%. A growing body uses up 1.5 mg a day. Is it enough? What else can be done?",
       [STEP("plan", "Taken in = eaten × share. Then compare it with 1.5 mg."),
        STEP("solve", "With water: $10 \\times 0.06 = 0.6$ mg."),
        STEP("solve", "With fruit: $10 \\times 0.11 = 1.1$ mg."),
        STEP("solve", "Still 0.4 mg short. With two more bowls of dal and one of greens it is about 15 mg, and $15 \\times 0.11 \\approx 1.7$ mg."),
        STEP("check", "More iron alone, without fruit: $15 \\times 0.06 = 0.9$ mg. Only both together are enough.")],
       "0.6 mg is too little, 1.1 mg nearly; more dal and greens with fruit give 1.7 mg", figure=IRONS),
    WX("Reading a packet", "On a packet of 75 g of biscuits it says: “sugar 24 g in 100 g, salt 0.8 g in 100 g”. How many teaspoons of sugar are in the packet, at 4 g each? How would you compare it with another packet that holds 120 g?",
       [STEP("plan", "First find the amount in the packet, and then the spoons."),
        STEP("solve", "Sugar: $75 \\div 100 \\times 24 = 18$ g."),
        STEP("solve", "Spoons: $18 \\div 4 = 4\\tfrac{1}{2}$."),
        STEP("check", "To compare two packets, use the numbers “in 100 g”. Otherwise the larger packet looks sweeter only because it is larger.")],
       "18 g, or 4½ teaspoons; compare by the numbers for 100 g",
       your_turn=(1, N(1, "o4", "Another packet holds 50 g and says “sugar 32 g in 100 g”. How many grams of sugar are in it?", 16, "g", "50/100*32",
           ["How much is in 100 g?", "32 g.", "And in half of it?", "$32 \\div 2$."], "$50 \\div 100 \\times 32 = 16$ g."))),
    WX("What is missing?", "Three people see the doctor. Leela can't find her way in the evening, although she sees well by day. Mr Thomas has lived on tea, rice and dried fish for months, and his gums bleed. Little Arif is hardly ever taken outdoors, and his legs are bent. What does each of them lack, and what helps?",
       [STEP("plan", "Look at the sign first, and then at the way of living. Do both point to the same thing?"),
        STEP("solve", "Leela: night blindness, vitamin A. Greens, carrots, papaya, milk."),
        STEP("solve", "Mr Thomas: bleeding gums and no fresh food, vitamin C. Guava, lemon, amla."),
        STEP("solve", "Arif: soft, bent bones and no sun, vitamin D. Sunlight on the skin, and milk for the calcium."),
        STEP("check", "All three still need a doctor: other illnesses can have the same signs, and a doctor can measure what is missing.")],
       "vitamin A, vitamin C, vitamin D", figure=SIGNS),
    WX("Calcium without milk", "Zoya needs about 1000 mg of calcium a day and doesn't like milk. Her rice, roti and dal give her 90 mg. A glass of milk has 290 mg, a bowl of greens 120 mg, a bowl of curd 250 mg, a ragi roti 170 mg, and a spoon of sesame 130 mg. Put together a day for her.",
       [STEP("plan", "1000 − 90 = 910 mg are needed from other things. There are many ways."),
        STEP("solve", "Two bowls of curd: $2 \\times 250 = 500$ mg."),
        STEP("solve", "One ragi roti and one bowl of greens: $170 + 120 = 290$ mg."),
        STEP("solve", "One spoon of sesame: 130 mg. Together $500 + 290 + 130 = 920$ mg."),
        STEP("check", "$90 + 920 = 1010$ mg, without a single glass of milk. No food is something you **must** eat: nearly always another one can take its place.")],
       "for example 2 bowls of curd, a ragi roti, greens and a spoon of sesame", figure=THALI)],
  problems=[
    # ---- Day 1: jobs ----
    D(1, LABEL(1, "o2", "For which nutrient is each thing on the thali best known?", L_THALI, PT,
      ["What is the white heap?", "Rice: starch.", "The yellow bowl is dal, and the white one is curd.", "Dal: protein. Curd: calcium. Greens: iron. Lemon: vitamin C."], "Rice: starch. Dal: protein. Greens: iron. Curd: calcium. Lemon: vitamin C.", extra=["vitamin D"])),
    D(1, F(C(1, "o1", "Which group is mainly there to **build**?", [("Starch and sugar", "They are fuel."), ("*Protein and calcium", "Yes."), ("Vitamins A and C", "They protect and help."), ("Fat and oil", "They are mainly fuel and store.")],
      ["What are muscles made of?", "Protein.", "And what makes bones hard?", "Calcium."], "Protein for cells, and calcium for bones and teeth."), figure=JOBS)),
    D(1, C(2, "o1", "Nobody can digest **fibre**. Why should it be in our food all the same?", [("It is a hidden store of vitamins", "It is cellulose and holds none."), ("It gives slow energy through the whole night", "It gives us hardly any."), ("*It keeps the gut filled and moving", "Yes."), ("It makes the food taste better and sweeter", "It has hardly any taste.")],
      ["What do the muscles of the gut push against?", "Against what is in there.", "And if there is hardly anything in there?", "Then it creeps, and constipation follows."], "It gives the gut something to push on, and it holds water.")),
    D(1, S(1, "o2", "Nandini writes four sentences. Which one is wrong?", ["Starch and fat are fuel.", "Protein is needed to build and repair.", "Vitamins give the body energy.", "Calcium makes bones hard."], 2, "Vitamins hold no energy. They help enzymes to get it out of starch and fat.",
      ["Which of the four foods is burned?", "Starch and fat.", "How much of a vitamin do you need in a day?", "A few thousandths of a gram. Could this drive a body?"], "Line 3: vitamins only help.")),
    D(1, C(2, "o1", "Who needs the **most protein** for each kilogram of body?", [("A grandmother who reads a lot", "She needs enough, but isn't growing."), ("An office clerk of forty", "He only has to repair."), ("*A baby in its first year", "Yes: it is building itself."), ("All of them need the same", "Growing takes extra.")],
      ["What is protein for?", "For building.", "Who builds the most, for its size?", "Somebody who is growing fast."], "A baby: it grows faster than ever again in its life.")),
    D(1, N(2, "o1", "An adult loses 2.4 L of water on a mild day. 1.0 L of it comes back with food. How many glasses of 200 mL should be drunk?", 7, "", "(2.4-1.0)/0.2",
      ["How much is still missing?", "$2.4 - 1.0 = 1.4$ L.", "How many glasses of 0.2 L are that?", "$1.4 \\div 0.2$."], "$1.4 \\div 0.2 = 7$ glasses. In the heat of May it can be twice as many.")),
    D(1, X(3, "o1", "Dal and rice are eaten together all over India, beans and maize in Mexico, and peas and bread elsewhere. Each place found this out by itself, long before anybody knew of amino acids. Explain what might lie behind it.",
      "Proteins are built from 20 kinds of amino acids, and our body can't make nine of them by itself. So they must be in our food. Rice, wheat and maize have little of one of them, called lysine, but enough of another that contains sulphur. In dal, beans and peas it is the other way round. Eaten together they fill each other's gaps, so the body can build nearly as well from them as from egg or milk. Nobody had to know this. People who mostly ate the mixture grew better and had healthier children, and so the custom stayed and was passed on. Besides, both can be dried and stored for a whole year, they grow in the same region, and beans put nitrogen into the soil, which the cereal needs. So the two belong together in the field as well as on the plate.",
      ["Some amino acids must come from food.", "Cereals and pulses each lack something that the other has.", "Together they are complete.", "People saw that it did them good, and kept the custom."],
      ["What are proteins built from?", "Amino acids, 20 kinds.", "Does each plant hold all of them in the right amount?", "No. What happens if you mix two that lack different ones?"],
      "Cereals lack one amino acid and pulses another. Together they are complete, and people noticed that they did well on it."), ch=True),
    # ---- Day 2: missing ----
    D(2, F(C(1, "o3", "Somebody sees well by day, but can't find the way at dusk. What is missing?", [("*Vitamin A", "Yes."), ("Vitamin C", "Then the gums bleed."), ("Vitamin D", "Then the bones get soft."), ("Iodine", "Then the neck swells.")],
      ["Look at the eye in the picture.", "What does it say below?", "Night blind: vitamin A.", "Carrots, mangoes and greens hold it."], "Vitamin A."), figure=SIGNS)),
    D(2, C(1, "o3", "Why has **goitre** become rare in India since the 1980s?", [("People eat much more meat now", "Most people don't."), ("There is more sunlight than before", "The sun hasn't changed, and that is vitamin D."), ("*Iodine is added to the salt", "Yes."), ("Everybody takes vitamin tablets", "Most people don't.")],
      ["Which element is missing in goitre?", "Iodine.", "What does nearly everybody eat each day?", "Salt. What does the packet say?"], "Everybody eats salt, so a trace of iodine in it reaches everybody.")),
    D(2, C(3, "o3", "A child gets milk every day, and yet has soft bones. It lives in a dark room in a big city. What is the likely reason?", [("Milk holds no calcium", "It holds a lot."), ("*It makes too little vitamin D", "Yes."), ("It gets too much calcium from milk", "Too little gets into its bones."), ("It lacks iodine, which comes from the sea", "This has nothing to do with bones.")],
      ["Is there enough calcium?", "Yes, from the milk.", "What does calcium need to get into the bones?", "Vitamin D. Where does this come from?"], "Vitamin D is made in the skin in sunlight. Without it the calcium passes through.")),
    D(2, C(3, "o3", "A woman is pale, gets out of breath on the stairs, and is always tired. Her blood test shows too little haemoglobin. Which plate helps her **most**?", [("Rice with curd, and tea with it", "Little iron, and the tea holds on to it."), ("White bread with butter and jam", "Hardly any iron."), ("*Dal and greens, with lemon squeezed over them", "Yes: iron, and vitamin C that lets it in."), ("A glass of milk with sugar, and nothing else", "Milk holds almost no iron.")],
      ["Which mineral is in haemoglobin?", "Iron.", "Which plate has iron?", "Dal and greens. And what helps the iron to get in?"], "Dal and greens have iron, and lemon lets more of it in. She should also see what the doctor says.")),
    D(2, N(2, "o4", "In a class of 48 students a doctor finds 18 with too little iron in their blood. What share is this, in per cent?", 37.5, "%", "18/48*100",
      ["Share = part ÷ whole.", "$18 \\div 48$.", "0.375.", "37.5%."], "$18 \\div 48 = 37.5\\%$.")),
    D(2, O(2, "o3", "How does a lack of iron make somebody tired? Put the steps in order.", ["Too little iron gets into the blood", "Fewer and paler red blood cells are made", "The blood carries less oxygen", "The muscle cells can respire less", "The person feels weak and out of breath"],
      ["Where does it begin?", "With the iron in the gut.", "What is iron needed for?", "For red cells. And what do these carry?"], "Iron, red cells, oxygen, respiration, weakness.")),
    D(2, X(3, "o3", "Many schools in India give a mid-day meal, and the government gives all schoolchildren an iron tablet once a week. Which problems can each of the two solve, and which can't they? What would you add?",
      "The meal gives starch, protein and some vitamins on every school day, and for some children it is the most important one of the day. It helps against hunger, and children come to school and can learn. But if it is only rice with thin dal, it still lacks fruit, greens and milk, and then iron, calcium and vitamins are short. The tablet puts exactly the iron back that is missing in so many children, and it costs very little. But it holds nothing else, some children get a stomach ache from it, and it doesn't help if they lack iron because of worms in the gut. I would add things that are cheap and close at hand: greens from a school garden, a slice of lemon or an amla with the meal so that more iron gets in, an egg or some peanuts, and tablets against worms twice a year. And soap and clean water, because who often has diarrhoea loses a part of each meal.",
      ["Meal: fuel and protein, and a reason to come.", "Meal: may lack iron, calcium, vitamins.", "Tablet: cheap and exact, but only iron.", "Add: greens, lemon or amla, egg, worm tablets, clean water."],
      ["What is in rice and dal?", "Starch and protein.", "What is in the tablet?", "Only iron. What is then still missing?"],
      "The meal gives fuel and protein, and the tablet only iron. Greens, something sour, an egg, clean water and worm tablets would fill the gaps."), ch=True),
    # ---- Day 3: the model ----
    MODEL(N(1, "o4", "Set 1 bowl of dal, 1 of greens, 1 glass of milk, and no fruit or tea. How many **milligrams** of iron get into the blood? Give two decimals.", 0.59, "mg", "0.59",
      ["Set all sliders.", "Read the green box.", "Look at “taken in”.", "0.59."], "0.59 mg of the 9.7 mg that were eaten.", tol=0.04)),
    MODEL(C(2, "o4", "Now switch the **tea** on. What happens to the iron?", [("The iron on the plate gets less", "The plate stays the same.", ALLIN), ("*The same iron is eaten, but less than half as much gets in", "Yes."), ("More gets in, because tea is warm and dissolves it", "The number falls."), ("Nothing changes, because tea holds no iron", "Look at “taken in”.")],
      ["Compare “eaten” before and after.", "It is the same.", "And “taken in”?", "0.27 instead of 0.59."], "Stuff from the tea clings to the iron. 0.59 mg becomes 0.27 mg.")),
    D(3, F(C(2, "o4", "Look at the bars. How many **times** as much iron gets in with a fruit as with tea?", [("About 1.3 times", "$0.27 \\times 1.3 = 0.35$: too little."), ("About 2 times", "$0.27 \\times 2 = 0.54$: too little."), ("*About 4 times", "Yes: $1.07 \\div 0.27$."), ("About 10 times", "$2.7$: far too much.")],
      ["Read both bars.", "1.07 and 0.27.", "$1.07 \\div 0.27$.", "About 4."], "$1.07 \\div 0.27 \\approx 4$, from the very same meal."), figure=IRONS)),
    D(3, N(2, "o4", "From milk about 32% of the calcium gets into the blood. How many milligrams get in from two glasses with 290 mg each? Round to a whole number.", 186, "mg", "2*290*0.32",
      ["How much is in two glasses?", "580 mg.", "$580 \\times 0.32$.", "185.6."], "$580 \\times 0.32 \\approx 186$ mg. The rest isn't lost by mistake: with empty stores the body takes more.", tol=0.02)),
    D(3, K(3, "o4", "You add more and more fruit to the same meal. Which graph shows the **share of the iron** that gets in?", "share of the iron (up) against fruit (across)", ["rising-curve-down", "rising-line", "flat", "falling-curve"], "rising-curve-down",
      "Yes: it rises quickly at first, and then less and less.", {"rising-line": "Then with ten fruits more than all of the iron would get in.", "flat": "Fruit does make a difference.", "falling-curve": "Vitamin C helps the iron, it doesn't hold it back."},
      ["Does one fruit help?", "Yes, a lot: from 6% to 11%.", "Does the third one help as much as the first?", "No. Try it in the model."], "The first fruit helps most. After that there is already enough vitamin C for the iron.")),
    D(3, C(3, "o2", "In the model set the milk to 0. Which share drops most, and what could take its place?", [("Vitamin C; an extra glass of water", "Water holds none."), ("Fibre; some white rice", "Milk holds no fibre."), ("*Calcium; curd, ragi, sesame or greens", "Yes."), ("Iron; a cup of tea", "Milk holds hardly any iron, and tea hinders it.")],
      ["Watch the bars while you move the milk.", "Which one falls by nearly a third?", "Calcium.", "Which other foods hold it?"], "Calcium falls from about a half to a fifth. Curd, ragi, sesame and greens hold it as well.")),
    D(3, X(3, "o2", "With the model find a day **without milk and without tea** on which as many bars as possible are full. Write it down. Which one is hardest to fill, and why? What would help that isn't in the model?",
      "With 2 bowls of dal, 3 of greens, no milk and 2 fruits, protein, vitamin A, vitamin C and fibre are full, and iron comes close to what is needed or above it. Calcium stays lowest: rice, dal, greens and fruit together give only about half of it. Greens hold some calcium, but a bowl has less than half as much as a glass of milk. So milk or curd is the easiest way in this model. But there are other foods that aren't in it: ragi, sesame seeds, small fish eaten with their bones, or paneer and curd for those who only don't like to drink milk. So a day without milk can be a full one too, if you know where else calcium is. And one thing doesn't show in any bar: some sun on the skin, because without vitamin D the calcium doesn't get into the bones.",
      ["A day with about 2 dal, 3 greens, 2 fruits.", "Calcium is hardest to fill.", "Without milk few things in the model hold much of it.", "Ragi, sesame, curd or small fish; and sun for vitamin D."],
      ["Begin with greens and fruit.", "Which bars get full?", "Vitamins and fibre. And which one stays behind?", "Calcium. Where else is it found?"],
      "For example 2 dal, 3 greens, 2 fruits: everything is full except calcium. Ragi, sesame or curd would fill it, with sun for vitamin D."), ch=True, usesModel=True),
    # ---- Day 4: your own results ----
    D(4, DATA(2, "o4", "Use your own table. What is the **mean** amount of sugar in 100 g of your five packets?", "mean", 0, 1, 22, "g",
      ["Add up the five numbers for sugar.", "Divide by 5.", "Check: it lies between the smallest and the largest.", "About {value} g."], "About {value} g in 100 g.", tol=0.03)),
    D(4, C(1, "o4", "On a drink it says: “sugar 11 g in **100 mL**”. The bottle holds 600 mL. Why do many people think that it has only 11 g in it?", [("The number is printed wrongly", "It is right."), ("*The number is only for a sixth of it", "Yes."), ("Sugar in drinks doesn't count", "It is the same sugar."), ("Most of the sugar sinks to the bottom of it", "It is dissolved everywhere.")],
      ["For how much drink does the number stand?", "For 100 mL.", "How often does this fit into the bottle?", "Six times."], "In the bottle there are $6 \\times 11 = 66$ g, about 16 teaspoons.")),
    TOOL(C(2, "o4", "You want to compare the salt in crisps (30 g packet) and in bread (400 g loaf). Which numbers do you put side by side?", [("The salt in the whole packet and in the whole loaf", "The loaf is thirteen times as heavy."), ("*The salt in 100 g of each", "Yes: the same amount of both."), ("The price of the two", "It says nothing about salt."), ("The salt in one crisp and in one slice", "A slice is much heavier than a crisp.")],
      ["What makes a comparison fair?", "Equal amounts.", "Which number on the packet does this for you?", "The one for 100 g."], "For 100 g of each. The maker has already worked it out.")),
    D(4, E(2, "o4", "A glass of cola holds 250 mL with 10.6 g of sugar in 100 mL. Estimate how many **teaspoons** of 4 g are in the glass.", 6.6, "", 1.4, ["How much sugar is in 250 mL?", "$2.5 \\times 10.6 \\approx 26$ g.", "$26 \\div 4$.", "Between 6 and 7."], "$26.5 \\div 4 \\approx 6.6$ teaspoons. For your teeth it matters more how often you sip than how much there is.")),
    D(4, M("Two packets of the same breakfast flakes. The numbers are for 100 g.",
      [N(1, "o4", "How many times as much **fibre** do the whole flakes have?", 4, "", "10/2.5",
         ["Read both values.", "10 and 2.5.", "$10 \\div 2.5$.", "4."], "$10 \\div 2.5 = 4$."),
       C(3, "o2", "On the white flakes it says in large letters: “with added iron!” What should a careful reader ask?", [("Whether the flakes stick to a strong magnet", "Some do, but this isn't the point."), ("*What was taken out before, and why", "Yes: with the skin of the grain."), ("Whether iron rusts in milk", "In such amounts it doesn't matter."), ("Whether the packet is made of iron", "Surely not.")],
         ["Which flakes still have the skin of the grain?", "The whole ones.", "What is in the skin?", "Fibre, iron and vitamins. So what happened to the white ones?"], "With the skin most of the fibre, iron and B vitamins are taken off. Then some of it is put back, and this is printed in large letters.")],
      table=TABLE(["In 100 g", "White flakes", "Whole flakes"], [["fibre", "2.5 g", "10 g"], ["sugar", "9 g", "4 g"], ["iron", "8 mg (added)", "4.5 mg"]]))),
    D(4, C(2, "o2", "“I take three vitamin tablets a day, three times as healthy!” What do you say?", [("Right: what is too much simply does nothing", "For A and D this isn't true.", MUCH), ("*More than you need doesn't help, and some can harm", "Yes."), ("Right: vitamins give you energy for sport", "They hold none.", ENERGY), ("Wrong: vitamins aren't needed at all", "They are, in tiny amounts.")],
      ["How much of a vitamin do you need?", "Very little.", "What happens to too much vitamin A or D?", "It is stored in the liver, and it can poison you."], "Enough is enough. Too much of A and D builds up and makes you ill.")),
    D(4, X(3, "o2", "An advertisement shows a child who wins every race after drinking a brown powder in milk: “with 23 vital nutrients”. List what you would want to know before you believe it, and plan a fair test.",
      "I would want to know what is in it, in 100 g and in one portion. Often it is mainly sugar, with some added vitamins that are in normal food anyway. I would ask against what it was compared: plain milk may do just the same. And who paid for the test, and how many children took part, because one child who wins proves nothing. He may simply have trained more or have grown. For a fair test I would take about a hundred children of the same age and draw lots for two groups. Both drink the same milk every day for half a year, one with the powder, and the other with a brown powder that tastes the same but holds none of the added things. Neither the children nor those who measure know who gets which. At the beginning and at the end they all run the same distance, and I compare the mean change in both groups. If both improve equally, it was the milk, the training or the growing.",
      ["What is in it, and how much sugar?", "Compared with what, with how many children, paid by whom?", "Two groups by lot, one with a powder that only looks the same.", "Same milk, same time, compare the mean change."],
      ["What else could make the child faster?", "Training, growing, or the milk.", "So what does the second group have to get?", "The same milk with a harmless powder. How do you choose who gets which?"],
      "Ask what is in it and against what it was tested. Two groups by lot, same milk, one with a dummy powder, nobody knows who has which, and compare the means."), ch=True)],
  exit=[
    C(1, "o1", "Which of these is mainly **fuel**?", [("Vitamin C", "It holds no usable energy.", ENERGY), ("Calcium", "It builds bones."), ("*Starch", "Yes."), ("Fibre", "We can't digest it.")],
      ["What do cells burn?", "Glucose.", "Which of these is made of it and can be digested?", "Starch."], "Starch."),
    C(2, "o2", "Which food is richest in **vitamin C**?", [("Boiled rice", "It holds none."), ("Dried fish", "It holds hardly any."), ("*A guava", "Yes: several times as much as an orange."), ("Ghee", "It is pure fat.")],
      ["Where do you find vitamin C?", "In fresh fruit and vegetables.", "Which one is fresh fruit?", "The guava."], "The guava."),
    C(2, "o3", "Bent leg bones in a small child are a sign that it lacks …", [("vitamin A", "Then the eyes suffer."), ("iron", "Then it is pale and tired."), ("*vitamin D", "Yes: rickets."), ("iodine", "Then the neck swells.")],
      ["What makes bones hard?", "Calcium.", "What does it need to get in there?", "Vitamin D."], "Vitamin D. The illness is called rickets."),
    N(2, "o4", "A meal holds 4 mg of iron, and 12% of it gets into the blood. How many milligrams are that?", 0.48, "mg", "4*0.12",
      ["Taken in = eaten × share.", "$4 \\times 0.12$.", "$4 \\times 12 = 48$.", "0.48."], "$4 \\times 0.12 = 0.48$ mg."),
    X(2, "o4", "Your aunt has too little iron, eats dal and spinach daily, and drinks strong tea with every meal. What do you advise her, and why?",
      "She should go on eating dal and greens, because they hold iron. But she should drink her tea at least an hour after the meal, because stuff in the tea clings to the iron, and then less than half of it gets into the blood. With the meal she can squeeze a lemon over the dal, or eat a guava or an amla. Their vitamin C helps the iron, and two or three times as much gets in. And she should let a doctor check her blood again after some weeks.",
      ["Tea an hour later: it holds the iron back.", "Lemon or fruit with the meal: vitamin C lets more in.", "Keep the dal and greens.", "See a doctor and check the blood."],
      ["Is there iron in her food?", "Yes.", "So why is there too little in her blood?", "The tea. And what could help the iron to get in?"],
      "Tea later, lemon or fruit with the meal, go on with dal and greens, and have the blood checked.")],
  prediction=PRED("fruit", "A day with rice and roti, a bowl of dal, a bowl of greens and a glass of milk holds **9.7 mg** of iron. But only **0.59 mg** of it gets into the blood. Now one fruit is added, which itself holds hardly any iron, only 0.3 mg.",
      "1.07 mg, nearly twice as much! The fruit brought only 0.3 mg of iron with it, of which almost nothing would count. But its vitamin C changed the iron from the dal and the greens, so that it dissolves and can get through the wall of the gut. Now switch on the tea, and look at the number again. Then try to get above the line for what a growing body uses up.",
      "You see the plate for one day from above. The bars show how much of each thing is there. The green box compares the iron that is eaten with the iron that gets in.",
      frm=0, to=1, set={"dal": 1, "greens": 1, "milk": 1, "tea": 0}, question="The fruit has 0.3 mg of iron itself. How many milligrams get into the blood in all now?", caption="From no fruit to one fruit with the same day's food."),
  inv=INV("How much sugar and salt are in five packets?",
      "Packet: number 1 to 5", "Sugar in 100 g of it, in grams",
      ["Always the number for 100 g, not for a portion", "Only packets from your own kitchen or a shop shelf", "Everybody reads the same line: “of which sugars”"],
      ["This is about packets, and not about you. Nobody counts what you eat.", "Choose five different things in packets: biscuits, ketchup, bread, noodles, a drink, pickle, curd with fruit …", "Before you look: put them in order by how much sugar you think is in them.", "Find the table on each packet. Write down the sugar in 100 g (for a drink: in 100 mL).", "Write down the salt in 100 g as well. If only sodium is given, multiply it by 2.5.", "For one packet weigh out the sugar that is in all of it, and put it in a small heap beside the packet.", "Read the list of ingredients. The one that comes first is the one there is most of.", "Compare your order with the real one."],
      "In a shop leave the packets closed. Put the sugar back into the tin afterwards. No food is forbidden after this: you only know more about it.",
      [("Packet", ""), ("Sugar in 100 g", "g")],
      "Which packet surprised you most? Is there sugar in something that doesn't taste sweet? Which names for sugar did you find in the lists (glucose, syrup, maltose …)? Where was the most salt?"),
  sample=[[1, 24], [2, 23], [3, 5], [4, 4], [5, 54]],
  vocab=[("Nutrient", "Anything in food that the body uses."), ("Balanced diet", "Enough of each nutrient over some days, for this person."), ("Fibre", "Plant walls that we can't digest, but need."), ("Vitamin", "A substance that we need in tiny amounts and can't make ourselves."),
         ("Mineral", "An element we need, such as iron, calcium or iodine."), ("Anaemia", "Too little red blood pigment, often for lack of iron."), ("Scurvy", "Bleeding gums for lack of vitamin C."), ("Rickets", "Soft, bent bones for lack of vitamin D.")],
  judge=J("In the school canteen two friends are talking about a vitamin tablet.",
      "Reyansh: “With this I don't need any vegetables or fruit. Everything is in there.”",
      "Diya: “It has no fibre, no protein and no fuel in it. And who eats a mixture doesn't need it.”",
      "b", "Diya is right. A tablet holds some vitamins and minerals, but fruit and vegetables have much more to give: fibre, water, and hundreds of other substances that nobody has put into a tablet yet. For people who lack something, a tablet is a blessing, when a doctor has found out what is missing. For everybody else it replaces nothing.", mis=MUCH),
  puzzle=("Around 1890 the doctor Christiaan Eijkman was looking for the germ of beriberi in Java. This illness made people's legs weak, and in the end their heart failed. He found no germ. But one day the hens in the yard of his hospital began to stagger, exactly like his patients. Some months later they were well again, although nobody had treated them. Eijkman asked around. In the kitchen there had been a change of cook. The first one had given the hens leftover rice from the soldiers' table. The new one said: “No fine rice for hens that belong to civilians!” and fed them cheap, brown rice. What was the cause of the illness, and why had nobody thought of it?",
      "The fine rice had been polished: its brown skin was taken off, because then it is white and keeps longer. With the skin goes vitamin B1, without which nerves and muscles can't use sugar. The hens got ill from white rice and well from brown rice. Eijkman first believed that there was a poison in the white grain and an antidote in the skin. His colleague Gerrit Grijns saw it more clearly: nothing harmful was in there, something was **missing**. This was the new thought. Since Pasteur everybody had been looking for germs, that is for something that is too much. Nobody expected that one can get ill from nothing at all. Eijkman received the Nobel Prize for it in 1929. Parboiled rice, which is steamed before it is husked, keeps much of its vitamin. In South India people had eaten it for centuries."),
  additional=[
    ADD("Vitamins and minerals, one by one", "ICSE 9, Nutrition",
      "ICSE asks for sources, jobs and illnesses of these. Learn them in pairs: what it is for, and what happens without it.\n\n**Vitamin A**: greens, carrot, mango, milk. For the eyes and skin. Without it: night blindness.\n\n**Vitamin B1**: whole grain, pulses. For nerves and muscles. Without it: beriberi.\n\n**Vitamin B3** (niacin): groundnuts, whole grain, meat. For skin and nerves. Without it: pellagra, with rough, dark skin.\n\n**Vitamin B12**: milk, egg, meat, never plants. For red blood cells. Without it: anaemia. Who eats no animal food at all needs a tablet or food with added B12.\n\n**Vitamin C**: amla, guava, lemon. For gums and healing. Without it: scurvy.\n\n**Vitamin D**: sunlight on the skin, egg yolk, fish. For bones. Without it: rickets.\n\n**Vitamin E**: plant oils, nuts. Protects cells. **Vitamin K**: greens. For clotting: without it wounds bleed for long.\n\n**Calcium**: milk, ragi, sesame, for bones and teeth. **Iron**: greens, pulses, meat, for haemoglobin. **Iodine**: salt with iodine, for the thyroid gland; without it: goitre. **Sodium and potassium**: salt, and fruit and vegetables, for nerves and the water in the body.\n\n**Too little protein or too little of everything.** In small children ICSE names two illnesses. **Kwashiorkor** comes from too little protein: the belly and feet swell with water. **Marasmus** comes from too little of all nutrients. Both are signs of bitter need, and both can be healed if help comes in time.",
      problems=[
        C(2, "o3", "Somebody eats only plants. Which vitamin does he have to get from a tablet or from food where it was **added**?", [("Vitamin C", "Plants are the best source."), ("Vitamin A", "Greens and carrots give enough."), ("*Vitamin B12", "Yes: it isn't found in plants."), ("Vitamin K", "It is in every green leaf.")],
          ["Look for the one that comes only from animal food.", "Which line says “never plants”?", "B12.", "Without it: anaemia."], "Vitamin B12. It is made by bacteria and gets to us through milk, egg and meat."),
        C(2, "o3", "A small cut bleeds for a very long time. Which vitamin could be missing?", [("Vitamin B1", "This is for nerves and muscles."), ("Vitamin D", "This is for bones."), ("Vitamin A", "This is for the eyes and skin."), ("*Vitamin K", "Yes: it is needed for clotting.")],
          ["What stops the bleeding?", "The blood clots.", "Which vitamin is needed for it?", "K, from greens."], "Vitamin K, from green leaves.")])],
  toolkit=("Handling information", "A food label gives two columns: “in 100 g” and “in one portion”. Use the **first** to compare foods, because it is the same amount for all. The portion is chosen by the maker, and a small portion makes every number look small. Then check the **unit**: g or mg? 400 mg of sodium are 0.4 g, and this is 1 g of salt. Large letters on the front are advertising, and the small table on the back is the information."))

set_topics(X5, {"o1": "bio.nutrients", "o2": "bio.nutrients", "o3": "bio.deficiency", "o4": "bio.deficiency"})
