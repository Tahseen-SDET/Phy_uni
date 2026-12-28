"""Grade 9 Chemistry, trial lesson: Solutions, suspensions and colloids (NCERT Class 9, chapter on mixtures; ICSE 9 Water).
Three concepts: pure substances and mixtures; the size of the pieces, which decides what a mixture does; concentration.
Facts used: 1 nm is a millionth of a millimetre; a sugar molecule is about 1 nm wide, a droplet of fat in shop milk about 500 nm,
a grain of clay a few thousand; visible light has waves of 400 to 700 nm; a saline drip is 0.9 g of salt in 100 mL; sea water
is about 3.5% salt by mass, the Dead Sea about 34%; at room temperature 100 g of water dissolves 36 g of salt.
School books differ on the line between a colloid and a suspension (100 nm or 1000 nm): the lesson says so, and no question turns on it.
Read against NCERT Class 9 (2026-27), chapter 5, on 28 December 2026. ORS in the camp at Bangaon, 1971: 3.6% of the patients died, against 20-30% in camps that had
only drips (Hektoen International; Bulletin of the WHO 2001). An ORS packet of today's WHO mixture is made for 1 litre."""
from lib import *
from math import log10
from draw import P, box, dot, gl, ic, ln, sw, tx, set_topics

GONE = "When sugar dissolves in water, it is gone."
CLEAR = "A liquid that is perfectly clear must be pure."
TEN = "10 g of salt in 100 g of water makes a 10% solution."

# ---------- pictures ----------
lx = lambda nm: 16 + 48 * log10(nm / 0.05)   # a scale of sizes: every step to the right is ten times wider
def sizes():
    end = lx(100000) + 6
    out = [box(16, 58, lx(1) - 16, 22, 3), box(lx(1), 58, lx(1000) - lx(1), 22, 1), box(lx(1000), 58, end - lx(1000), 22, 2)]
    out += [tx('solution', (16 + lx(1)) / 2, 69), tx('colloid', (lx(1) + lx(1000)) / 2, 69), tx('suspension', (lx(1000) + end) / 2, 69)]
    for nm, t in [(1, '1 nm'), (1000, '1000 nm')]: out += [ln([[lx(nm), 50], [lx(nm), 88]], 4, 2.5), tx(t, lx(nm), 38, 4)]
    for nm, t, y in [(0.5, 'salt', 116), (5, 'egg white', 140), (500, 'milk fat', 116), (5000, 'clay', 140), (70000, 'a hair', 116)]:
        out += [ln([[lx(nm), 86], [lx(nm), y - 10]], 4, 1.4, dash=True), dot(lx(nm), 84, 2, 3.5), tx(t, lx(nm), y)]
    return P(150, out + [tx('each step along the line is ten times wider', 170, 12, 4)],
             "A line of sizes. Below 1 nanometre is a solution, such as salt water; from 1 to 1000 nanometres a colloid, with egg white and milk fat; above 1000 nanometres a suspension, with clay, and a hair for comparison.")

def tumbler(x, kind, w=62, h=74, y=38):
    """One glass of the three, with the torch's beam as it is seen from the side."""
    out = [box(x, y, w, h - 12, 1)]
    if kind != 'solution': out += [sw(x + 1.5, y + 27, w - 3, 13, '#ffd24a')]
    if kind == 'suspension': out += [sw(x + 1.5, y + 1.5, w - 3, 11, '#b98a5e')] + [dot(x + 10 + 9 * i, y + 18 + (i * 17) % 38, 2, 2.2) for i in range(6)]
    if kind == 'colloid': out += [dot(x + 7 + (i * 13) % (w - 12), y + 7 + (i * 23) % (h - 24), 4, 1.3) for i in range(16)]
    return out + [ln([[x, y + h], [x, y], [x + w, y], [x + w, y + h]], 4, 3)]
def beams():
    out = [ic('torch', 24, 60, 40)]
    for i, (k, a, b, c) in enumerate([('solution', 'salt water', 'no beam', 'clear'), ('colloid', 'milky water', 'beam shows', 'cloudy'), ('suspension', 'muddy water', 'beam shows', 'mud sinks')]):
        x = 72 + i * 96; out += tumbler(x, k) + [tx(a, x + 31, 128), tx(b, x + 31, 22, 2), tx(c, x + 31, 6, 4)]
    return P(138, out + [gl(0, 350, 36, 4, 2)],
             "A torch shines through three glasses in a dark room. In salt water no beam can be seen from the side. In milky water the beam shows. In muddy water it shows too, and mud lies at the bottom.", W=350)

def emulsions():
    out = []
    for x, ph, md, a, b, c in [(14, '#ffd24a', '#cfe6f7', 'oil in water', 'milk, vanishing cream', 4), (182, '#8fc4ec', '#ffe9a8', 'water in oil', 'butter, cold cream', 4)]:
        out += [sw(x, 36, 144, 92, md), ln([[x, 128], [x, 36], [x + 144, 36], [x + 144, 128]], 4, 3)]
        for i, (dx, dy, r) in enumerate([(24, 22, 10), (58, 66, 12), (92, 26, 11), (122, 62, 10), (28, 68, 8), (60, 28, 7), (94, 70, 8), (124, 26, 7)]): out += [dot(x + dx, 36 + dy, 2 if ph == '#ffd24a' else 1, r)]
        out += [tx(a, x + 72, 138, 3), tx(b, x + 72, 16)]
    return P(156, out + [tx('drops: the dispersed phase; the rest: the medium', 170, -2, 4)],
             "Two boxes of an emulsion. On the left drops of oil are spread in water, as in milk and vanishing cream. On the right drops of water are spread in oil, as in butter and cold cream.")

def cylinder100():
    return P(150, [gl(0, 340, 10), box(24, 12, 46, 112, 1), ln([[24, 134], [24, 12], [70, 12], [70, 134]], 4, 3), *[ln([[24, 12 + 11.2 * i], [34, 12 + 11.2 * i]], 4, 1.6) for i in range(1, 11)],
                   tx('100 mL', 80, 124, 4, 'start'), tx('0.9 g of salt is dissolved in it', 80, 98, 2, 'start'), tx('A drip bag holds five of these:', 80, 66, None, 'start'), tx('500 mL of solution', 80, 46, 1, 'start'), tx('5 × 0.9 g = 4.5 g of salt', 80, 26, 2, 'start')],
             "A measuring cylinder with 100 millilitres of saline, in which 0.9 grams of salt is dissolved. A drip bag of 500 millilitres holds five times as much, 4.5 grams.")

mixbar = DIAG([-4, -2, 304, 60], [
    dict(box=[0, 34, "=s", 14], c=2, fill=True), dict(box=["=s", 34, "=w", 14], c=1, fill=True),
    dict(text="the whole mixture: {s+w} g", at=[0, 54], anchor="start"),
    dict(box=[0, 4, "=300*s/(s+w)", 14], c=2, fill=True), dict(box=["=300*s/(s+w)", 4, "=300*w/(s+w)", 14], c=1, fill=True),
    dict(text="every 100 g of it: {round(1000*s/(s+w))/10} g is sugar", at=[0, 24], anchor="start")],
    "Two bars. The upper one is the whole mixture, sugar and water. The lower one is stretched to stand for 100 grams of it, and its sugar part is the percentage.", w=350, h=150, stretch=True)

C1 = pack2(1, year="chem-g9", sim="solution", covers=["chem.mixtures", "chem.solutions", "chem.concentration"], prereq=["th.particles", "math.ratio"],
  outcomes=["I can tell a pure substance from a mixture, and a uniform mixture from one that isn't.",
            "I can tell a solution, a colloid and a suspension apart, and explain the tests by the size of the pieces.",
            "I can work out the concentration of a solution by mass, by mass in a volume, and by volume.",
            "I can work out how to make up, dilute or strengthen a solution."],
  hook="In the evening you leave two glasses on the table: one of milk, and one of water that you have stirred with a spoonful of garden mud. By morning the muddy water is clear at the top, with a brown layer at the bottom. The milk looks just as it did. Both have solid or fatty bits floating in water. Why does one settle and not the other?",
  reveal="It is a matter of size. Grains of mud are thousands of nanometres wide, heavy enough to sink. The droplets of fat in shop milk are about 500 nanometres wide. The water's own particles bump into them from all sides all the time, and that is enough to keep them from settling. Break the pieces smaller still, into single molecules, and you have a solution such as sugar in water. It never settles, and you can't even see that anything is in it.",
  core="Most things around us are **mixtures**: two or more substances together, each still itself. What a mixture does depends on the **size of its pieces**. In a **solution** they are single molecules or ions, smaller than about 1 nm, and nobody can see or filter them. In a **colloid** such as milk they are bigger, and scatter light, but don't sink. In a **suspension** such as muddy water they sink. How strong a solution is, its **concentration**, is the mass of the solute out of the mass of the **whole** solution, as a percentage.",
  chapter=[
    SEC("One substance, or several?",
        "To a chemist, a **pure** substance is one substance and nothing else. Distilled water is pure, and a 24-carat gold bar is as good as pure. Milk is not, whatever the packet says: “pure” there means that nobody has added anything. Milk itself is water, fat, protein, sugar and minerals. That makes it a **mixture**.\n\nMixtures come in two kinds. In a **homogeneous** one every sip or bite is the same: salt water, air, brass. In a **heterogeneous** one it isn't: sand in water, or a bowl of bhel, where one spoonful has more peanuts than the next. A mixture needn't be a liquid. Brass is copper with zinc, bronze copper with tin, and stainless steel iron with about a sixth of chromium, some nickel and a little carbon. Such mixtures of metals are called **alloys**."),
    SEC("It is all about size",
        "Stir sugar into water and it disappears. It hasn't gone: every sip is sweet, and the glass weighs more by exactly the sugar you added. The crystals have come apart into single molecules, each about a nanometre wide. (One nanometre, 1 nm, is a millionth of a millimetre.) That is a **solution**. The sugar is the **solute** and the water the **solvent**.\n\nMud breaks up too, but only into grains, each thousands of times wider than a sugar molecule. That is a **suspension**. In between lie the **colloids**: milk, ink, fog, jelly.",
        figure=sizes(), after="Books don't agree on the line between a colloid and a suspension: some put it at 100 nm, others, the NCERT book among them, at 1000 nm. Nature has no sharp line there. The mixture just settles more and more easily as its pieces grow."),
    SEC("Three tests",
        "**Leave it.** A suspension settles. The other two don't. **Filter it.** Filter paper has holes a few thousand nanometres wide. It catches the mud, but milk and salt water run straight through. **Shine a torch through it** in a dark room, and look from the side. In salt water you see nothing. In milky water the whole beam lights up. This is the **Tyndall effect**. Light is a wave about 500 nm long. It passes things far smaller than that as if they weren't there, but pieces about as wide as the wave throw it in all directions, some of it into your eye. That is why headlights make beams in fog, and the Sun makes them in a smoky kitchen.",
        figure=beams()),
    SEC("One thing spread through another",
        "A colloid has two parts: small pieces, the **dispersed phase**, and what they are spread in, the **dispersion medium**. In fog, drops of water are spread in air.\n\nIf both parts are liquids, it is an **emulsion**. Milk is oil in water, and so is vanishing cream. Butter and cold cream are water in oil. Shake oil with water, and the drops soon join into two layers again. An **emulsifier** coats the drops and keeps them apart. Proteins do that in milk, and soap does it with the grease on a plate.",
        figure=emulsions()),
    SEC("How strong is it?",
        "Two spoons of sugar in a cup are not the same as two spoons in a bucket. The **concentration** says how much solute there is in a given amount of solution. By mass it is the solute out of every 100 g of the **whole solution**, not of the water. So 10 g of salt in 100 g of water isn't 10%. The solution weighs 110 g, and $10/110 \\times 100 = 9.1\\%$.",
        explore=EXPLORE([("s", "Sugar", 5, 100, 5, 25, "g"), ("w", "Water", 25, 200, 25, 100, "g")], mixbar,
            readout=[("Concentration by mass", "100*s/(s+w)", "%")], title="Out of the whole", text="Make a 20% solution in two different ways. Then add as much sugar as water: is that 100%?")),
    SEC("Percentages on labels",
        "Liquids are easier to measure than to weigh, so labels often use volume. A saline drip says 0.9% w/v (NCERT writes m/v): 0.9 g of salt in every 100 mL of solution. Hand rub says 70% v/v: 70 mL of alcohol in every 100 mL. With all three kinds the rule is the same: **solute out of the whole solution, times 100**. The right strength can save a life. In 1971 Dr Dilip Mahalanabis gave thousands of cholera patients in a camp at Bangaon salt and sugar in clean water: today's **ORS**. To make a solution weaker you add solvent. The solute stays the same, and only the whole grows.",
        figure=cylinder100())],
  points=["A pure substance is one substance only. Clear doesn't mean pure.",
          "Homogeneous mixtures are the same all through; heterogeneous ones aren't. Alloys, such as brass, are homogeneous solids.",
          "Solution: pieces under about 1 nm. They never settle, pass through a filter, and don't show a beam of light.",
          "Colloid: bigger pieces that don't settle but scatter light (the Tyndall effect). Suspension: pieces big enough to sink and to be filtered out.",
          "Concentration by mass = mass of solute ÷ mass of the whole solution × 100."],
  eqs=[("\\text{by mass} = \\frac{\\text{solute (g)}}{\\text{solution (g)}} \\times 100\\%", "Concentration by mass. The mass of the solution is the solute and the solvent together."),
       ("\\text{w/v} = \\frac{\\text{solute (g)}}{\\text{solution (mL)}} \\times 100\\%", "Grams of solute in every 100 mL of solution, as on a saline drip."),
       ("\\text{v/v} = \\frac{\\text{solute (mL)}}{\\text{solution (mL)}} \\times 100\\%", "For one liquid in another, as on a bottle of hand rub.")],
  mis=[(GONE, "Taste it, or weigh it: 200 g of water with 20 g of sugar weighs 220 g. Let the water evaporate and the sugar is back. It was only split into pieces too small to see."),
       (CLEAR, "Salt water, sugar water and mineral water are as clear as glass, and none of them is pure. Clear only means that the pieces are too small to scatter light. Some of those invisible things can make you ill."),
       (TEN, "The salt is part of the solution. 10 g out of 110 g is 9.1%. For a 10% solution you need 10 g of salt and 90 g of water.")],
  worked=[
    WX("Three jars without labels", "A shelf has three jars: starch in water, salt in water, and chalk powder in water. They were shaken and left for an hour. Jar A is clear, and a torch beam can't be seen in it. Jar B is cloudy, and the beam shows. Jar C is nearly clear, with a white layer at the bottom. Which is which?",
       [STEP("plan", "Use two tests, one after the other. Does it settle? If not, does it show the beam?"),
        STEP("choose", "Settles: a suspension. Doesn't settle but shows the beam: a colloid. Neither: a solution."),
        STEP("solve", "C settles, so its pieces are large: the chalk. B stays cloudy and shows the beam: a colloid, the starch. A does neither: a solution, the salt."),
        STEP("check", "Chalk hardly dissolves in water, starch swells into huge molecules, and salt splits into ions. The sizes fit the tests.")],
       "A is salt water, B starch, C chalk", slip="Calling C a solution because the liquid at the top is clear. Look at the bottom as well."),
    WX("A glass of nimbu pani", "You dissolve 24 g of sugar and 2 g of salt in 224 g of water with lemon. What percentage of the drink is sugar, and what percentage is salt?",
       [STEP("plan", "Find the mass of the whole drink first. Then take each solute out of it."),
        STEP("solve", "Whole drink: $24 + 2 + 224 = 250$ g."),
        STEP("solve", "Sugar: $24/250 \\times 100 = 9.6\\%$."),
        STEP("solve", "Salt: $2/250 \\times 100 = 0.8\\%$."),
        STEP("check", "In every 100 g of drink there are 9.6 g of sugar and 0.8 g of salt. That leaves 89.6 g for the water, and $0.896 \\times 250 = 224$ g. It fits.")],
       "9.6% sugar and 0.8% salt", slip="Dividing by the 224 g of water instead of the 250 g of drink."),
    WX("Making up a solution", "A school lab needs 400 g of a 5% salt solution for growing crystals. How much salt and how much water should you weigh out?",
       [STEP("plan", "5% of the whole solution is salt. The rest is water."),
        STEP("draw", "Picture 100 g of it: 5 g of salt and 95 g of water. You need four of those."),
        STEP("solve", "Salt: $400 \\times 5/100 = 20$ g."),
        STEP("solve", "Water: $400 - 20 = 380$ g."),
        STEP("check", "$20/(20 + 380) \\times 100 = 5\\%$. If you had taken 400 g of water, the solution would be too weak: $20/420 = 4.8\\%$.")],
       "20 g of salt and 380 g of water", slip="Adding the 20 g of salt to 400 g of water."),
    WX("Making it weaker", "A sweet shop has 300 g of sugar syrup at 40%. It adds 100 g of water. How strong is the syrup now?",
       [STEP("plan", "Adding water doesn't change the mass of sugar. Find that first."),
        STEP("solve", "Sugar: $300 \\times 40/100 = 120$ g."),
        STEP("solve", "The whole is now $300 + 100 = 400$ g, so $120/400 \\times 100 = 30\\%$."),
        STEP("check", "It got weaker, as it should. It isn't half as strong, because the whole grew by only a third.")],
       "30%",
       your_turn=(2, N(2, "o4", "Now find the new concentration of the syrup, as a percentage.", 30, "%", "120/400*100",
           ["The sugar is still 120 g.", "The whole is now 300 g + 100 g.", "$120/400 \\times 100$.", "30%."],
           "$120/400 \\times 100 = 30\\%$.")))],
  problems=[
    # ---- Day 1: pure or mixed, and the size of the pieces ----
    D(1, C(1, "o1", "Which of these is a pure substance?",
      [("Tap water that looks perfectly clear", "Clear, but it has minerals and chlorine dissolved in it.", CLEAR),
       ("*Water collected from boiled steam", "Yes: the salts stay behind in the pot, so only water is left. It is distilled water."),
       ("Orange juice sold as “100% pure”", "Nothing was added, but juice is a mixture of water, sugars, acids and more."),
       ("Brass, the metal of a door handle", "Brass looks like one metal, but it is copper and zinc mixed.")],
      ["Pure means one substance only.", "Which of these has had everything else taken out of it?", "What is left behind when water boils away?", "The salts are left behind, so the steam turns back into pure water."],
      "Steam that is cooled gives distilled water: one substance only.")),
    D(1, N(1, "o1", "You stir 35 g of sugar into 215 g of water until no crystals are left. What does the solution weigh, in grams?", 250, "g", "35+215",
      ["Has the sugar gone?", "No, it is still in the glass, in pieces too small to see.", "Add the two masses.", "$35 + 215 = 250$ g."],
      "$35 + 215 = 250$ g. Nothing is lost when a substance dissolves.")),
    D(1, O(1, "o2", "Put these in order of size, the smallest first.",
      ["A molecule of sugar in tea", "A droplet of fat in milk", "A grain of clay in river water", "A grain of beach sand"],
      ["Which one can never be seen, even with a microscope that uses light?", "The sugar molecule, about 1 nm wide.", "Milk doesn't settle, but clay does, slowly. Which has the bigger pieces?", "Sugar molecule (1 nm), fat droplet (500 nm), clay (a few thousand nm), sand (hundreds of thousands)."],
      "Sugar molecule, fat droplet, clay grain, sand grain. The bigger the pieces, the faster they settle.")),
    D(1, C(2, "o2", "A class shakes three mixtures and tests each one. What are P, Q and R?",
      [("*P is a solution, Q a suspension and R a colloid", "Yes: only Q settles, and of the other two only R shows the beam."),
       ("P is a colloid, Q a suspension and R a solution", "A colloid shows the beam. P doesn't."),
       ("P is a solution, Q a colloid and R a suspension", "Q leaves mud on the filter paper and settles. Colloids do neither."),
       ("P is a suspension, Q a solution and R a colloid", "P doesn't settle and leaves nothing on the paper, so its pieces are tiny.")],
      ["Which one settles?", "Q, so Q is the suspension.", "Of P and R, which one shows the beam?", "R, so R is the colloid, and P is the solution."],
      "Q settles: a suspension. R shows the beam but doesn't settle: a colloid. P does neither: a solution."),
      table=TABLE(["Mixture", "After an hour", "On the filter paper", "Torch beam from the side"], [["P", "no change", "nothing", "not seen"], ["Q", "a layer at the bottom", "a brown paste", "seen"], ["R", "no change", "nothing", "seen"]])),
    D(1, X(2, "o2", "On a foggy winter night you can see the beam of a car's headlights from the side of the road. On a clear night you can't, although the lamps are just as bright. Explain why.",
      "Light only reaches your eye if something sends it there. Clean air is a mixture of gases, a solution whose molecules are far smaller than a wave of light, so the light goes straight on and misses your eye. Fog is a colloid: tiny drops of water in air. They are large enough to scatter the light in all directions. Some of it comes to you from every part of the beam, so you see the whole beam. This is the Tyndall effect.",
      ["Says that on a clear night the light passes by and does not reach your eye.", "Says that fog has droplets of water in the air.", "Says that these droplets scatter light in all directions.", "Compares their size: far larger than the molecules of air, so they scatter light and the molecules hardly do."],
      ["How does light from the beam get to your eye at the side of the road?", "Something in its way has to throw it sideways.", "What is in foggy air that isn't in clear air?", "Tiny drops of water. They scatter the light; the molecules of clean air hardly do."],
      "The droplets of fog scatter the light to the side. Clean air has nothing large enough to do that.")),
    D(1, S(2, "o1", "Meera writes four lines about milk. Which line is wrong?",
      ["Milk looks the same all through.", "Under a microscope you can see droplets of fat in it.", "It says “pure milk” on the packet, so it is a pure substance.", "Its droplets don't settle overnight, so it isn't a suspension."], 2,
      "The word on a packet means that nothing has been added. To a chemist milk is a mixture: water, fat, protein, sugar and minerals.",
      ["Check each line against what you know about milk.", "What does “pure” mean to a chemist?", "One substance only.", "Milk contains several substances, so line 3 is wrong."],
      "Line 3: milk is a mixture of several substances.")),
    D(1, N(3, "o2", "A cube of chalk 1000 nm wide is ground into little cubes, each 10 nm wide. How many little cubes are there?", 1000000, "", "(1000/10)^3",
      ["How many little cubes fit along one edge?", "$1000/10 = 100$.", "The big cube is 100 little cubes long, 100 wide and 100 high.", "$100 \\times 100 \\times 100 = 1\\,000\\,000$."],
      "$100^3 = 1\\,000\\,000$. The mass is the same, but there are a million pieces, each far too light to sink."), ch=True),
    # ---- Day 2: concentration ----
    D(2, N(1, "o3", "30 g of sugar is dissolved in 120 g of water. What is the concentration by mass, as a percentage?", 20, "%", "30/150*100",
      ["What is the mass of the whole solution?", "$30 + 120 = 150$ g.", "$30/150 \\times 100$.", "20%."],
      "$30/(30 + 120) \\times 100 = 20\\%$.")),
    D(2, N(1, "o3", "A bag of saline drip holds 500 mL. It is 0.9% w/v, which means 0.9 g of salt in every 100 mL. How many grams of salt are in the bag?", 4.5, "g", "500*0.9/100",
      ["How many lots of 100 mL are there in 500 mL?", "Five.", "$5 \\times 0.9$.", "4.5 g, a little less than a level teaspoon."],
      "$500 \\times 0.9/100 = 4.5$ g.")),
    D(2, C(2, "o3", "A cook dissolves 10 g of salt in 100 g of water. What is the concentration by mass?",
      [("Exactly 10%, as it is 10 g to 100 g", "The 100 g is only the water. The solution weighs 110 g.", TEN),
       ("*A little less than 10%", "Yes: 10 g out of 110 g is 9.1%."),
       ("A little more than 10%", "The whole is more than 100 g, so the part is a smaller share of it."),
       ("Exactly 11%, as there is 110 g now", "110 g is the mass of the whole. The salt is 10 g of it.")],
      ["What does the whole solution weigh?", "110 g.", "Is 10 g out of 110 g more or less than 10%?", "Less: $10/110 \\times 100 = 9.1\\%$."],
      "The solution weighs 110 g, so it is $10/110 \\times 100 = 9.1\\%$.")),
    D(2, N(1, "o3", "A hand rub is 70% alcohol by volume. How many millilitres of alcohol are there in a 60 mL bottle?", 42, "mL", "60*70/100",
      ["70% means 70 mL in every 100 mL.", "The bottle holds 60 mL.", "$60 \\times 70/100$.", "42 mL."],
      "$60 \\times 70/100 = 42$ mL.")),
    ADV(2, N(3, "o4", "You have 36 g of sugar and want to make a 15% solution of it. How many grams of water do you need?", 204, "g", "36/0.15-36",
      ["The 36 g of sugar has to be 15% of the whole.", "Whole $= 36/0.15 = 240$ g.", "Take the sugar away to find the water.", "$240 - 36 = 204$ g."],
      "$36/0.15 = 240$ g of solution, so $240 - 36 = 204$ g of water.")),
    D(2, S(2, "o4", "Rohan makes 200 g of a 10% salt solution. Which line has the mistake?",
      ["The solution should weigh 200 g in all.", "Salt needed: 10% of 200 g = 20 g.", "Water needed: 200 g.", "Stir until no crystals can be seen."], 2,
      "The 200 g is the whole solution. The water is what is left when the salt has been taken off: 180 g.",
      ["What does the whole solution weigh?", "200 g, and 20 g of it is salt.", "So how much is water?", "$200 - 20 = 180$ g. Line 3 is wrong."],
      "Line 3: the water is $200 - 20 = 180$ g. With 200 g of water the solution would weigh 220 g and be only 9.1%.")),
    ADV(2, N(3, "o4", "500 g of a 6% salt solution is left in the sun until it is 8%. Only water evaporates. How many grams of water have gone?", 125, "g", "500-500*6/8",
      ["How much salt is there? It doesn't change.", "$500 \\times 6/100 = 30$ g.", "30 g has to be 8% of what is left: $30/0.08 = 375$ g.", "$500 - 375 = 125$ g of water has gone."],
      "Salt: 30 g. New whole: $30/0.08 = 375$ g. Water gone: 125 g."), ch=True),
    # ---- Day 3: the model ----
    MODEL(N(1, "o3", "Set the model to 20 g of substance and 80 g of water. Count the orange squares: how many grams of every 100 g of the mixture are the substance?", 20, "g", "100*20/(20+80)",
      ["Each square stands for 1 g out of 100 g of the mixture.", "Count the full orange rows. Each has ten squares.", "Two rows are full.", "20 g, so the mixture is 20% by mass."],
      "20 squares are orange: $20/(20 + 80) \\times 100 = 20\\%$.")),
    MODEL(C(2, "o4", "Set 10 g of substance, 100 g of water and pieces like milk fat (500 nm). Now move the water up to 200 g. What happens?",
      [("The mixture gets weaker and the beam gets fainter", "Yes: the same pieces are spread through more water, so fewer of them are in the light's way."),
       ("The mixture gets weaker, but the beam stays the same", "Fewer pieces are in the beam's way now. Look at the glass again."),
       ("The mixture stays the same, as no substance was added", "The whole grew from 110 g to 210 g, so the share of the substance fell."),
       ("The mixture turns into a solution, as it is so thin", "The pieces are still 500 nm wide. More water doesn't break them up.")],
      ["Which of the numbers at the top of the model changed?", "The percentage: it fell from 9.1% to 4.8%.", "What happened to the light from the side?", "It is fainter, because there are fewer pieces in the beam."],
      "The concentration falls to 4.8% and the beam gets fainter. It is still a colloid.")),
    ADV(3, N(3, "o4", "In the model, keep the water at 120 g. How many grams of substance make a mixture of 25%? Work it out first, then try it.", 40, "g", "120*25/75",
      ["If 25% is the substance, what percentage is water?", "75%, and that is 120 g.", "1% is $120/75 = 1.6$ g.", "$25 \\times 1.6 = 40$ g. The model then shows 25%."],
      "Water is 75% of the whole, so the whole is $120/0.75 = 160$ g, and the substance is 40 g."), usesModel=True),
    D(3, N(1, "o3", "The graph shows the concentration when salt is stirred into 100 g of water. How much salt gives 20%?", 25, "g", "25",
      ["Find 20% on the upright axis.", "Go across to the curve.", "Then go down to the salt axis.", "25 g. Check: $25/125 \\times 100 = 20\\%$."],
      "At 20% the curve is above 25 g.", tol=0.08),
      figure=PLOT((0, 35, "salt added (g)", 5), (0, 30, "concentration (%)", 5), [dict(curve="100*x/(100+x)", c=1, w=3), dict(line=[[0, 0], [30, 30]], c=4, w=1.4, dash=True), dict(text="salt ÷ water", at=[21, 25.5], c=4, anchor="end")],
          "The concentration of a salt solution against the salt added to 100 grams of water. The curve starts along a straight dashed line and then bends below it. It passes through 25 grams at 20 per cent.", w=350, h=210)),
    D(3, K(2, "o4", "A glass holds 10 g of salt in 50 g of water. You keep adding water. Which graph shows how the concentration changes?", "concentration (up) against water added (across)",
      ["falling-line", "falling-curve", "flat", "rising-curve-down"], "falling-curve",
      "Yes. It falls quickly at first and then more and more slowly. It never reaches zero, because the salt is still there.",
      {"falling-line": "A straight line would reach zero. But the salt never goes away, however much water you add.", "flat": "The mass of salt stays the same, but it is a smaller and smaller share of the whole.", "rising-curve-down": "More water makes the solution weaker, not stronger."},
      ["Does the mass of salt change?", "No, but the whole gets heavier.", "Work out two values: 10 g in 60 g is 17%, and 10 g in 110 g is 9%. And after another 50 g?", "$10/160 = 6\\%$. It falls by less each time: a curve that levels off."],
      "17%, 9%, 6%, …: it falls, more and more slowly, and never reaches zero.")),
    D(3, E(2, "o3", "Sea water is about 3.5% salt by mass. Estimate the mass of salt in a bucket of sea water that weighs 15 kg.", 0.525, "kg", 1.5,
      ["3.5% means 3.5 g in every 100 g.", "That is 35 g in every kilogram.", "$15 \\times 35$ g.", "About 500 g: half a kilogram of salt."],
      "$15 \\times 35 = 525$ g, about half a kilogram. Anything from 0.35 to 0.8 kg is sensible.")),
    D(3, N(3, "o4", "A lab mixes 100 g of a 10% salt solution with 300 g of a 20% one. What is the concentration of the mixture, as a percentage?", 17.5, "%", "(10+60)/400*100",
      ["Find the salt in each: 10 g and 60 g.", "Altogether 70 g of salt.", "The whole weighs 400 g.", "$70/400 \\times 100 = 17.5\\%$, nearer to 20% because there was more of that one."],
      "$(10 + 60)/400 \\times 100 = 17.5\\%$."), ch=True),
    # ---- Day 4: the investigation ----
    D(4, DATA(2, "o2", "Use your own table. In each row the last column is the drops multiplied by the depth. What is the average of that column, in cm?", "mean", 0, 2, 60.2, "cm",
      ["Multiply the drops by the depth in every row.", "Add up the products.", "Divide by the number of rows.", "The average is {value} cm."],
      "The products are all about the same, {value} cm on average: twice the drops, half the depth.", tol=0.06)),
    TOOL(N(2, "o2", "A class finds that drops × depth is always about 60 cm. At what depth will the cross vanish if they use 12 drops?", 5, "cm", "60/12",
      ["Drops × depth = 60 cm.", "So depth = 60 cm ÷ drops.", "$60/12$.", "5 cm."],
      "$60/12 = 5$ cm.")),
    TOOL(C(1, "o2", "A group measures the depth for 10 drops four times: 6.2 cm, 6.0 cm, 4.1 cm and 6.1 cm. What should they do?",
      [("Leave out 4.1 cm at once, and take the average of the other three", "Not at once. First find out whether it was a mistake: measure again."),
       ("Take the average of all four, because every reading counts the same", "One bad reading would pull the average down to 5.6 cm."),
       ("*Measure again, and leave out 4.1 cm if it doesn't come back", "Yes: a repeat shows whether it was a slip, such as a wrong number of drops."),
       ("Write down 6.2 cm, because it is the largest and so the best one", "The largest reading isn't better than the others.")],
      ["Which reading doesn't fit?", "4.1 cm.", "How could you find out whether it is a mistake?", "Repeat the measurement. If it doesn't come back, leave it out, and say so in your notes."],
      "Repeat it. An odd reading is a reason to look again, not to pretend that it never happened.")),
    D(4, X(3, "o2", "With ten drops of milk in the water, the cross under the glass vanishes when the water is 6 cm deep. With ten spoons of salt instead, you can see the cross however deep the water is. Explain the difference.",
      "To see the cross, light has to come from it straight up to your eye. The droplets of fat in milk are about as wide as a wave of light, so they scatter it. The deeper the milky water, the more droplets are in the way, until hardly any light comes through without being scattered and the cross is lost in the glow. Salt splits into ions, thousands of times smaller than a wave of light. They hardly scatter light at all, so the cross stays sharp, although there is far more salt than milk in the water.",
      ["Says that you see the cross by light that comes straight from it.", "Says that the droplets in milk scatter this light.", "Says that deeper water has more droplets in the way.", "Says that the ions of salt are far too small to scatter light."],
      ["What has to reach your eye if you are to see the cross?", "Light straight from the cross.", "What do the droplets of fat do to that light?", "They scatter it. The ions of dissolved salt are far too small to do so."],
      "Droplets of fat scatter the light on its way up; ions are far too small to.")),
    ADV(4, M("The people of a village test their river after rain. They fill a tall tube until a cross at its bottom vanishes. The muddier the water, the smaller the depth.",
      [N(1, "o2", "Read the graph: at what depth, in cm, does the cross vanish when there are 200 mg of mud in every litre?", 15, "cm", "15",
         ["Find 200 on the lower axis.", "Go up to the curve.", "Read across to the depth.", "15 cm."], "The curve is at 15 cm.", tol=0.08),
       N(3, "o4", "One litre of this water weighs about 1000 g. What is the concentration of mud by mass, as a percentage, when there are 200 mg in a litre?", 0.02, "%", "0.2/1000*100",
         ["200 mg is 0.2 g.", "Take it out of 1000 g.", "$0.2/1000 \\times 100$.", "0.02%."], "$0.2/1000 \\times 100 = 0.02\\%$.")],
      figure=PLOT((0, 600, "mud in a litre of water (mg)", 100), (0, 60, "cross vanishes at (cm)", 10), [dict(curve="3000/x", c=2, w=3, **{"from": 50, "to": 600})],
          "The depth at which a cross vanishes against the mass of mud in a litre of water. The curve falls from 60 centimetres at 50 milligrams to 15 at 200 and 5 at 600.", w=350, h=220))),
    D(4, N(3, "o4", "A juice factory has 80 kg of juice with 12% sugar. How many kilograms of water must evaporate to make a thick juice of 60% sugar?", 64, "kg", "80-80*12/60",
      ["The sugar stays: $80 \\times 0.12 = 9.6$ kg.", "It has to be 60% of what is left.", "$9.6/0.60 = 16$ kg.", "$80 - 16 = 64$ kg of water. That is why juice is thickened before it is shipped."],
      "Sugar: 9.6 kg. New whole: 16 kg. Water gone: 64 kg."), ch=True),
    D(4, M("Three mixtures from a kitchen and a clinic.",
      [C(1, "o2", "In butter, tiny drops of water are spread through fat. Which is the dispersed phase?",
         [("*The water, as it is in small separate drops", "Yes: the pieces are the dispersed phase, and the fat round them is the medium."), ("The fat, as there is far more of it than water", "There is more of it, but it is what the drops are spread in: the medium."), ("Both, because butter is an emulsion of two liquids", "Each part has its own name: the drops are the phase, the rest is the medium."), ("Neither, because butter from the fridge is a solid", "It is hard, but inside it is still drops spread through fat.")],
         ["Which of the two is in separate pieces?", "The water: it is in drops.", "What do we call the pieces?", "The dispersed phase."], "The pieces are the dispersed phase: the water."),
       C(2, "o2", "Blood stands in a tube for an hour. The red cells have sunk, and the yellow liquid above them shows the beam of a torch. What is blood?",
         [("*Cells in suspension, in a liquid that is a colloid", "Yes: the cells sink, and the proteins in the liquid scatter light without sinking."), ("A solution, because it is all red when it is fresh", "In a solution nothing sinks and no beam shows."), ("A colloid and no more, because it is thick and dark", "The liquid is one. But the cells are large enough to sink."), ("Pure, because nothing has been added to it at all", "It has cells, proteins, salts and sugar in it: a mixture.")],
         ["What does the sinking tell you?", "Pieces that sink make a suspension.", "And the beam in the yellow liquid?", "It holds pieces that don't sink but scatter light: a colloid."], "The cells are in suspension, and the liquid is a colloid. School books often simply count blood as a colloid."),
       N(1, "o4", "A packet of ORS, for people who have lost water through diarrhoea, is meant for 1 litre of water. Someone stirs it into 250 mL. How many times as strong as it should be is the drink?", 4, "", "1000/250",
         ["The same powder is in less water.", "How many times does 250 mL fit into 1000 mL?", "$1000/250$.", "4 times. Too strong a drink pulls water out of the body, so always use exactly the water that the packet says."], "$1000/250 = 4$. So always use exactly the water that the packet says.", tol=0.001)]))],
  exit=[
    C(1, "o1", "Which of these mixtures is homogeneous?",
      [("*The air in a balloon", "Yes: it is the same all through."), ("A glass of lassi with bits of mango", "One sip has mango and the next hasn't."), ("Concrete with small stones in it", "You can see the stones: it differs from place to place."), ("Water with sand at the bottom", "The top and the bottom are different.")],
      ["Homogeneous means the same all through.", "In which one would every little sample be the same?", "Look for bits, layers or grains in each one.", "Air has none: its gases are mixed molecule by molecule."],
      "Air is the same all through; the others have bits or layers."),
    C(2, "o2", "A liquid passes through filter paper and leaves nothing on it. It doesn't settle in a week. In a dark room a torch beam shows in it. What is it?",
      [("A solution: nothing was left on the paper", "The pieces of a solution are too small to show the beam."), ("*A colloid: it scatters light but doesn't settle", "Yes: its pieces are too small for the filter and the settling, but large enough for the light."), ("A suspension: something must be in the way of the light", "A suspension would settle and leave something on the paper."), ("A pure liquid: it came through the filter unchanged", "In a pure liquid there would be nothing to scatter the light.", CLEAR)],
      ["Which test tells a colloid from a solution?", "The beam of light.", "The beam shows, so it isn't a solution. Does it settle?", "No, so it isn't a suspension. It is a colloid."],
      "It shows the beam, so it isn't a solution; it doesn't settle, so it isn't a suspension."),
    N(2, "o3", "A cup of tea weighs 160 g, and 8 g of that is sugar. What is the concentration of the sugar, as a percentage?", 5, "%", "8/160*100",
      ["Is 160 g the whole drink, or only the water?", "The whole drink: “8 g of that” is sugar.", "$8/160 \\times 100$.", "5%."],
      "$8/160 \\times 100 = 5\\%$. The 160 g is already the whole."),
    N(2, "o4", "You have 90 g of a 20% salt solution. How many grams of water must you add to make it 15%?", 30, "g", "90*20/15-90",
      ["The salt stays the same: $90 \\times 0.20 = 18$ g.", "18 g has to be 15% of the new whole.", "$18/0.15 = 120$ g.", "$120 - 90 = 30$ g of water."],
      "18 g of salt is 15% of 120 g, so add 30 g of water."),
    X(2, "o2", "The label of a cough syrup says “Shake well before use”. What kind of mixture is it, and what could go wrong if you didn't shake it?",
      "It is a suspension: the pieces of the medicine are large enough to sink. If it isn't shaken, most of the medicine lies at the bottom. The first spoonfuls then have too little of it, and the last ones far too much, which can be dangerous. Shaking spreads the pieces out again, so that every spoonful holds the same dose.",
      ["Names it as a suspension.", "Says that its pieces sink when it stands.", "Says that the first spoonfuls would have too little, or the last ones too much.", "Says that shaking spreads the medicine evenly again."],
      ["Why would a mixture need shaking?", "Because its pieces have sunk to the bottom.", "Which kind of mixture does that?", "A suspension. Without shaking, the first doses are too weak and the last ones too strong."],
      "A suspension: its pieces settle, so unshaken doses would be too weak at first and too strong at the end.")],
  prediction=PRED("size", "The glass holds 10 g of a substance in 100 g of water. Keep both the same, and change only the size of the pieces: from single ions of **salt** to droplets like those of **milk fat**.",
      "It goes from nothing to a bright beam, although not one gram was added. Ions of 0.5 nm are a thousand times smaller than a wave of light, so the light goes straight on. Droplets of 500 nm are as wide as the wave, and throw it in all directions. Look at the squares on the right as well: they didn't change. The **size** of the pieces decides what kind of mixture it is. The **masses** alone decide how strong it is.",
      "On the left a torch shines through a glass in a dark room, and you look from the side. The pieces are drawn far too big. On the right every small square is 1 g out of 100 g of the mixture, and the orange ones are the substance.",
      output="beam", frm=0, to=3, question="Move the size of the pieces from **0.5 nm (salt)** to **500 nm (milk fat)**. What happens to the light that you see from the side?", caption="Same mass, bigger pieces. Watch the beam, and watch the squares."),
  inv=INV("How deep can you see through cloudy water?",
      "Drops of milk in 200 mL of water: 5, 8, 10, 15 and 20", "Depth of the water when a cross under the glass vanishes",
      ["The same glass with straight sides, and the same cross", "The same lamp, and your eye at the same height", "200 mL of water each time, stirred well"],
      ["Draw a thick cross on white paper and stand a tall, straight, clear glass on it.", "In a jug, stir 5 drops of milk into 200 mL of water.", "Look straight down into the glass and pour slowly from the jug. Stop when you can no longer see the cross.", "Measure the depth of the water with a ruler. Pour it back, stir, and do it again.", "Rinse everything, and do the same with 8, 10, 15 and 20 drops.", "In a dark room, shine a torch through a glass of the milky water, one of salt water and one of muddy water. Look from the side, and note where you see the beam."],
      "Ask before you use the kitchen. Don't drink any of the water you have tested. Use a torch, never a laser pointer, and don't shine it into anyone's eyes. Wipe up spills at once.",
      [("Milk", "drops"), ("Depth", "cm"), ("Drops × depth", "cm")],
      "Multiply the drops by the depth in every row. What do you notice? Then plot the depth against the drops. What would you expect with 30 drops? With one drop?"),
  sample=[[5, 12.2, 61], [8, 7.4, 59.2], [10, 6.1, 61], [15, 4, 60], [20, 3, 60]],
  vocab=[("Homogeneous", "The same all through, like salt water. The opposite, heterogeneous, differs from place to place."), ("Solute", "The substance that is dissolved."), ("Solvent", "The liquid that dissolves it, such as water."),
         ("Colloid", "A mixture whose pieces are too small to settle but large enough to scatter light."), ("Suspension", "A mixture whose pieces are large enough to settle and to be filtered out."),
         ("Tyndall effect", "The scattering of light by the pieces of a colloid, so that a beam can be seen from the side."),
         ("Emulsion", "Drops of one liquid spread through another that it doesn't dissolve in, such as milk."), ("Dispersed phase", "The pieces of a colloid. What they are spread in is the dispersion medium.")],
  judge=J("Two glasses of sugar water stand on a table. One has 20 g of sugar in 80 g of water, the other 40 g of sugar in 160 g of water. Which is sweeter?",
      "Aman: “The second one. It has twice as much sugar in it, so every sip has twice as much.”",
      "Zoya: “They are equally sweet. In both of them every 100 g holds 20 g of sugar.”",
      "b", "Zoya is right. $20/100$ and $40/200$ are both 20%. The second glass has more sugar, but it is spread through more solution, so each sip is the same. How much there is and how strong it is are two different questions."),
  puzzle=("People float in the Dead Sea without swimming, because its water is about 34% salt. Suppose you had a pool with 50 000 kg of fresh water and all the table salt you wanted. How would you work out how much salt to add? And why would the plan fail, however much you stirred? (Look up how much salt 100 g of water can dissolve.)",
      "If 34% of the mixture has to be salt, then the 50 000 kg of water is the other 66%. The whole would be $50\\,000/0.66 = 75\\,800$ kg, so you would need about 25 800 kg of salt: more than two lorry loads. But at room temperature 100 g of water dissolves only about 36 g of table salt. That is $36/136 = 26\\%$. After that the salt stays at the bottom as crystals. The Dead Sea gets to 34% because most of its salt isn't table salt: it is magnesium chloride and others, which dissolve far better. How much of a substance water can hold is the subject of a later lesson."),
  toolkit=("Repeat readings and averages", "The moment when the cross vanishes is hard to judge, so one reading isn't enough. Take each depth **two or three times**, without looking at the last result, and write all of them down. If one is far from the others, look for the reason and measure again. Then use the average."),
  additional=[ADD("Concentration in grams per cubic decimetre", "IGCSE 3.3",
      "Chemists seldom use percentages in the lab. They say how many grams are in one **cubic decimetre** of solution. That is a cube 10 cm wide: 1 dm³ = 1000 cm³, the same as a litre. So concentration = mass of solute in g ÷ volume of solution in dm³, in g/dm³. If 5.0 g of salt is made up to 250 cm³, the volume is 0.25 dm³ and the concentration is $5.0/0.25 = 20$ g/dm³. The usual slip is to divide by the cubic centimetres.",
      problems=[
        N(1, "o3", "6.0 g of sodium hydroxide is made up to 200 cm³ of solution. What is its concentration in g/dm³?", 30, "g/dm³", "6/0.2",
          ["Turn 200 cm³ into dm³.", "$200/1000 = 0.200$ dm³.", "$6.0/0.200$.", "30 g/dm³."], "$6.0/0.200 = 30$ g/dm³."),
        N(2, "o3", "How many grams of solute are there in 25 cm³ of a solution of 40 g/dm³?", 1, "g", "40*0.025",
          ["Turn 25 cm³ into dm³.", "0.025 dm³.", "Mass = concentration × volume.", "$40 \\times 0.025 = 1.0$ g."], "$40 \\times 0.025 = 1.0$ g.")])])

# Mastery: pure or mixed; the kinds of mixture; concentration.
set_topics(C1, {"o1": "chem.mixtures", "o2": "chem.solutions", "o3": "chem.concentration", "o4": "chem.concentration"})
