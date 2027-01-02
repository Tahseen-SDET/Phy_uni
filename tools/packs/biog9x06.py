"""Grade 9 Biology, X6 Teeth and the gut (ICSE 9, Structure of a tooth and Digestive system; IGCSE 7.2, 7.3; CBSE Class 7).
Two concepts: the kinds of teeth, the dental formula and a tooth from inside; the way that food takes, and what moves it.
Facts: 32 teeth in an adult (2, 1, 2, 3 in each quarter), 20 milk teeth; enamel begins to dissolve below about pH 5.5; food pipe 25 cm, small intestine about
6 m, large intestine 1.5 m; Gherman Titov ate in orbit in August 1961, and John Glenn in February 1962.
Written from ICSE's and Cambridge's syllabuses; no textbook was used."""
from lib import *
from draw import P, ar, box, circ, dot, gl, ic, ln, set_topics, sw, tx
from bio import *
from biog9x01 import L_

DROP = "Food falls down into the stomach."
STOM = "The stomach digests the food, and then it is done."
DEADT = "A tooth is a dead piece of bone."
ENAM, ENAME, DENT, DENTE, PULP, PULPE, GUM, GUME, BONE, BONEE = '#f4f8fc', '#8fa3bd', '#f1dfae', '#b0935a', '#d9626a', '#8f2c35', '#efa3a3', '#b5585c', '#e2cfa6', '#a98d58'

# ---------- pictures ----------
def crown(x, y, kind, k=1.0):
    """One tooth from outside, standing in the gum with its root down."""
    S = {'incisor': [(-11, 42), (-10, 20), (-7, 4), (-5, -22), (0, -38), (5, -22), (7, 4), (10, 20), (11, 42), (0, 45)],
         'canine': [(-11, 24), (-8, 4), (-6, -26), (0, -46), (6, -26), (8, 4), (11, 24), (5, 38), (0, 48), (-5, 38)],
         'premolar': [(-14, 32), (-12, 12), (-9, 2), (-6, -22), (0, -36), (6, -22), (9, 2), (12, 12), (14, 32), (8, 42), (0, 35), (-8, 42)],
         'molar': [(-22, 30), (-20, 10), (-16, 0), (-17, -24), (-11, -36), (-5, -18), (0, -8), (5, -18), (11, -36), (17, -24), (16, 0), (20, 10), (22, 30), (15, 41), (7, 35), (0, 41), (-7, 35), (-15, 41)]}[kind]
    return [blob(turn(S, x, y, 0, k), '#fbfbf4', '#9aa3b0', 2)]
KINDS = P(178, [blob([(14, 48), (12, 76), (60, 88), (120, 84), (180, 88), (240, 84), (300, 88), (336, 76), (334, 48), (270, 42), (174, 40), (80, 42)], GUM, GUME, 2), *crown(44, 88, 'incisor', 1.05), *crown(126, 88, 'canine', 1.05), *crown(210, 88, 'premolar', 1.05), *crown(298, 88, 'molar', 1.05),
            tx('incisor', 44, 162, 1), tx('canine', 126, 162, 1), tx('premolar', 210, 162, 1), tx('molar', 298, 162, 1), tx('cuts', 44, 24, 2), tx('tears, holds', 126, 24, 2), tx('crushes', 210, 24, 2), tx('grinds', 298, 24, 2), tx('8', 44, 5), tx('4', 126, 5), tx('8', 210, 5), tx('12', 298, 5)],
           "The four kinds of teeth in the gum. Incisors cut, there are 8. Canines tear and hold, 4. Premolars crush, 8. Molars grind, 12.", W=348)
def tooth(x, y, k=1.0, hole=False):
    T = lambda p: turn(p, x, y, 0, k)
    it = [blob(T([(-84, -66), (-84, 2), (-60, 8), (-42, 4), (42, 4), (60, 8), (84, 2), (84, -66)]), BONE, BONEE, 1.8)] + [blob(oval(x + a * k, y + b * k, 3, 2, n=6), '#c9b07a', '#c9b07a', .6) for a, b in ((-70, -20), (-62, -44), (-72, -56), (66, -18), (72, -46), (58, -54), (-58, -6), (60, -34))]
    it += [blob(T([(-84, 0), (-84, 16), (-64, 22), (-46, 18), (-42, 4), (-60, 6)]), GUM, GUME, 1.8), blob(T([(84, 0), (84, 16), (64, 22), (46, 18), (42, 4), (60, 6)]), GUM, GUME, 1.8)]
    it += [blob(T([(-42, 16), (-40, -6), (-38, -36), (-28, -62), (-17, -50), (-8, -22), (0, -14), (8, -22), (17, -50), (28, -62), (38, -36), (40, -6), (42, 16), (36, 38), (0, 42), (-36, 38)]), DENT, DENTE, 2)]
    it += [blob(T([(-43, 10), (-50, 30), (-47, 52), (-33, 62), (-14, 54), (0, 58), (14, 54), (33, 62), (47, 52), (50, 30), (43, 10), (38, 26), (28, 42), (12, 38), (0, 40), (-12, 38), (-28, 42), (-38, 26)]), ENAM, ENAME, 2)]
    it += [blob(T([(-20, 24), (-10, 20), (0, 22), (10, 20), (20, 24), (24, 8), (27, -20), (28, -52), (22, -24), (12, -4), (0, 0), (-12, -4), (-22, -24), (-28, -52), (-27, -20), (-24, 8)]), PULP, PULPE, 1.8)] + [L_(T([(s * 27, -52), (s * 24, -18), (s * 14, 8), (s * 6, 14)]), '#f3d24a', 1.8) for s in (-1, 1)]
    if hole: it += [blob(T([(6, 58), (10, 46), (14, 34), (22, 34), (24, 48), (26, 60), (16, 54)]), '#4a3524', '#2a1c10', 1.6)]
    return it
TOOTH = P(184, [*tooth(172, 92, 1.06), ln([[130, 150], [84, 166]], 4, 1.2), tx('enamel', 52, 168, 1), ln([[138, 118], [66, 132]], 4, 1.2), tx('dentine', 34, 134, 1), ln([[172, 104], [262, 152]], 4, 1.2), tx('pulp: blood, nerve', 282, 164, 2), ln([[244, 108], [278, 118]], 4, 1.2), tx('gum', 302, 120, 1), ln([[246, 56], [278, 60]], 4, 1.2), tx('jaw bone', 314, 62, 1), ln([[134, 60], [66, 56]], 4, 1.2), tx('root', 46, 58, 1)],
          "A molar cut in half. Outside is the hard white enamel, below it the yellowish dentine, and inside the red pulp with blood vessels and a nerve. Two roots stand in the jaw bone, and the gum closes around the neck of the tooth.", W=348)
L_TOOTH = P(184, [*tooth(165, 90, 1.1)], "A tooth cut in half with five things to name.", W=330)
PZ = [('enamel', (44, 168), (120, 150), 'the white cap', 'It is the hardest stuff in the body.', []), ('dentine', (30, 128), (128, 118), 'the yellowish part below it', 'It makes up most of the tooth.', ['dentin']), ('pulp', (284, 168), (165, 106), 'the red middle', 'Here are blood vessels and a nerve.', ['pulp cavity']), ('gum', (306, 128), (238, 106), 'the pink edge', 'It closes tightly around the neck of the tooth.', ['gums']), ('jaw bone', (306, 34), (244, 46), 'the speckled ground', 'The roots stand in it.', ['bone', 'jaw'])]
PINK, PINKE = '#f2b3a8', '#b5625a'
def gut(x, y, k=1.0):
    T = lambda p: [(x + a * k, y + b * k) for a, b in p]
    it = [blob(T([(-34, 226), (-20, 236), (4, 236), (18, 226), (4, 218), (-20, 218)]), '#e58f8a', '#9c4a48', 2), *[sw(x + (-24 + 9 * i) * k, y + 227 * k, 7 * k, 6 * k, '#ffffff') for i in range(4)]]
    it += [L_(T([(4, 222), (8, 210), (6, 190), (6, 166)]), PINKE, 11 * k), L_(T([(4, 222), (8, 210), (6, 190), (6, 166)]), PINK, 7.5 * k)]
    small = [(6, 112), (-22, 106), (-30, 92), (-10, 86), (20, 90), (34, 82), (18, 72), (-12, 74), (-32, 66), (-14, 56), (14, 60), (32, 52), (14, 42), (-12, 44), (-28, 36), (-44, 38)]
    big = [(-50, 30), (-54, 54), (-54, 84), (-50, 100), (-20, 98), (16, 102), (48, 104), (54, 82), (52, 50), (42, 28), (18, 22), (4, 14), (4, -4)]
    it += [L_(T(big), '#8a5a3c', 17 * k), L_(T(big), '#d9a27f', 13 * k)] + [L_(T(small), PINKE, 10.5 * k), L_(T(small), PINK, 7.5 * k)]
    it += [blob(T([(0, 168), (14, 176), (36, 168), (46, 146), (36, 124), (14, 112), (-2, 114), (4, 124), (16, 132), (18, 148), (10, 158)]), '#e98f86', '#9c463f', 2.2), blob(T([(-62, 168), (-30, 174), (2, 166), (-6, 150), (-26, 134), (-52, 128), (-64, 146)]), '#9c4f3f', '#5f2a1e', 2), blob(T([(-34, 138), (-28, 130), (-32, 120), (-40, 126)]), '#6fae5a', '#3a6f2a', 1.6), blob(T([(-8, 112), (12, 114), (40, 122), (54, 126), (50, 114), (26, 106), (0, 104)]), '#f0cf7a', '#9c7c1c', 1.8)]
    return it
GUT = P(262, [*gut(172, 12, 1), ln([[152, 240], [110, 246]], 4, 1.2), tx('mouth', 84, 246, 1), ln([[182, 200], [230, 212]], 4, 1.2), tx('food pipe, 25 cm', 288, 214, 1), ln([[206, 156], [250, 172]], 4, 1.2), tx('stomach', 284, 174, 1), ln([[124, 162], [88, 176]], 4, 1.2), tx('liver', 68, 178, 1), ln([[136, 140], [84, 142]], 4, 1.2), tx('gall bladder', 42, 142, 1), ln([[216, 132], [250, 138]], 4, 1.2), tx('pancreas', 286, 138, 1), ln([[190, 72], [250, 92]], 4, 1.2), tx('small intestine', 298, 98, 1), tx('6 m', 298, 80, 2), ln([[118, 70], [84, 84]], 4, 1.2), tx('large intestine', 46, 92, 1), tx('1.5 m', 46, 74, 2), ln([[178, 14], [214, 20]], 4, 1.2), tx('out', 232, 20, 1)],
        "The way of food through the body. Mouth, food pipe 25 centimetres, stomach, small intestine 6 metres, large intestine 1.5 metres, and out. Beside the way lie the liver with the gall bladder, and the pancreas.", W=350)
def wave_():
    it = []
    for i in range(3):
        x = 58 + 112 * i; b = 78 - 22 * i
        L = [(x - 15, 124), (x - 15, b + 26), (x - 5, b + 19), (x - 15, b + 2), (x - 13, b - 12), (x - 9, 12)] if b > 40 else [(x - 11, 124), (x - 13, b + 30), (x - 5, b + 19), (x - 15, b + 2), (x - 13, 12)]
        it += [blob(oval(x, b, 12, 15, n=10), '#d9a25a', '#8a5a1e', 1.8), L_(L, PINKE, 5), L_([(2 * x - a, c) for a, c in L], PINKE, 5), ar(x - 34, b + 20, x - 12, b + 20, 2, 2.6), ar(x + 34, b + 20, x + 12, b + 20, 2, 2.6)]
    return P(142, it + [tx('tight behind the bite, wide in front', 170, 134, 1)], "Three pictures of the food pipe one after the other. A ring of muscle behind the bite gets tight, and the bite moves on. The ring follows it down.")
WAVE = wave_()
WAY = PLOT((0, 30, "hours after the meal", 6), (0, 9, "metres of the way", 3), [dict(line=[[0, .35], [3, .6], [7, 6.6], [29, 8.1]], c=1, w=3), dict(text="stomach", at=[6.9, 0.6], c=2), dict(text="small intestine", at=[11, 3.8], c=3), dict(text="large intestine", at=[19, 6.2], c=2)], "Metres of the way against hours after a meal of rice and dal. For 3 hours the line stays at 0.6 metres, in the stomach. Then it climbs to 6.6 metres within 4 hours, in the small intestine. In the large intestine it needs 22 hours for the last 1.5 metres.", w=340, h=220)

X6 = pack2("X6", year="bio-g9", sim="bite", covers=["bio.teeth", "bio.gut"], prereq=["bio.animal-tissues", "bio.muscle"], focus="eight metres from the first bite to the end",
  outcomes=["I can name the four kinds of teeth, say what each does, and write the dental formula.",
            "I can describe a tooth from inside, and explain how it decays and how to prevent this.",
            "I can follow food through the organs of the gut, say what each does, and explain what moves it.",
            "I can work with lengths, times and areas on this way."],
  hook="Lie on your back with your feet up on a wall, so that your mouth is lower than your stomach. Take a bite of banana, chew it and swallow. It goes up into your stomach without any trouble. Giraffes drink with their heads far below their necks, and the water climbs up two metres. So food can't simply fall down. But what pushes it, when you don't feel anything?",
  reveal="A wave does. The food pipe is a tube of muscle. Behind the bite a ring of muscle gets tight and squeezes, and in front of it the tube opens. The ring moves on like a hand that presses toothpaste out of a tube. You only begin it, at the back of your tongue, and then it runs by itself. This wave goes through the whole gut, eight metres long, for a day or more. Before that your teeth have done their part: four kinds of tools, made of the hardest stuff in your body, and yet a little acid is enough to make a hole in them. This week you travel with a bite, from the first tooth to the end.",
  core="An adult has **32 teeth**: in each quarter 2 **incisors** that cut, 1 **canine** that tears, 2 **premolars** and 3 **molars** that grind. A tooth has hard **enamel** outside, **dentine** below it, and living **pulp** with blood and a nerve inside. Bacteria turn **sugar into acid**, which eats into the enamel. Food goes from the mouth through the **food pipe** to the **stomach**, the **small intestine** (6 m, digestion and absorption), the **large intestine** (water is taken back) and out. Waves of muscle, **peristalsis**, push it along.",
  chapter=[
    SEC("Four kinds of tools",
        "Bite into an apple. The flat **incisors** in front work like knives. Beside them stands the pointed **canine**, which holds and tears. In a dog it is much longer. Behind it come the **premolars** with two points, and the broad **molars** with four or five, which crush and grind. Doctors write the teeth of **one half** of the mouth as a formula, upper jaw over lower jaw: 2 incisors, 1 canine, 2 premolars, 3 molars, on top and below. That makes 8 in each quarter and 32 in all. The last molars, the wisdom teeth, come at 17 or later, or never. Small children have 20 **milk teeth**, without any premolars.",
        figure=KINDS),
    SEC("A tooth from inside",
        "The white cap is **enamel**, the hardest stuff in your body, nearly pure mineral. No cell lives in it, and so it can't repair itself. Below lies **dentine**. It is like bone, and fine channels run through it. In the middle is the **pulp**, with blood vessels that feed the tooth, and with the nerve. So a tooth is alive. The **root** stands in the jaw bone, held by a thin layer of **cement** and by tiny fibres that give a little when you bite. The **gum** closes the gap around its neck. What you see is only about a third of the tooth.",
        figure=TOOTH),
    SEC("How a hole begins",
        "Bacteria live in the soft film on your teeth, called **plaque**. When you eat something sweet or sticky, they eat it too, and turn sugar into **acid**. Below about pH 5.5 the acid dissolves mineral from the enamel. After half an hour or so spit has washed it away and puts some mineral back. So one sweet after lunch does little harm, but a sip every quarter of an hour keeps the acid going all day. Once the acid reaches the dentine, it goes fast, and when it reaches the nerve, it hurts. What helps: brush twice a day, use toothpaste with fluoride, which makes enamel harder, and eat sweet things rarely rather than all the time."),
    SEC("Eight metres in a day",
        "To take food in is **ingestion**. In the **mouth** it is cut small and made slippery. The **food pipe** takes it down in eight seconds. The **stomach** is a bag that churns it with acid for two to five hours, and kills most germs. Then it goes in small portions into the **small intestine**, thin but six metres long. Here most of the digesting is done, and here the food goes into the blood: **absorption**. What the cells do with it is called **assimilation**. In the **large intestine** water is taken back. What is left is stored in the last piece and leaves: **egestion**.",
        figure=GUT),
    SEC("The wave that pushes",
        "The wall of the gut has two layers of smooth muscle. One goes round it, and the other lies along it. If the ring behind the food gets tight and the one in front lets go, the food moves on. This is **peristalsis**. It works against gravity as well. You can't command it, and you don't notice it, except when your stomach rumbles. **Fibre** gives the muscles something to press against. With plenty of it the last stretch takes about a day, and with little of it two days or more. If germs make the gut hurry, no time is left to take back the water. This is diarrhoea, and then drinking water with salt and sugar is more important than anything else.",
        figure=WAVE)],
  points=["In each quarter: 2 incisors, 1 canine, 2 premolars, 3 molars. In all 32.",
          "A tooth: enamel, dentine, pulp, with its root in the jaw bone.",
          "Bacteria make acid from sugar, and acid dissolves enamel. How often you eat sweets counts most.",
          "Mouth, food pipe, stomach, small intestine, large intestine: about 8 m.",
          "Peristalsis: a ring of muscle gets tight behind the food and pushes it on."],
  eqs=[("\\text{I}\\,\\tfrac{2}{2}\\quad \\text{C}\\,\\tfrac{1}{1}\\quad \\text{P}\\,\\tfrac{2}{2}\\quad \\text{M}\\,\\tfrac{3}{3}", "one half of the mouth; twice this makes 32"),
       ("\\text{speed} = \\frac{\\text{length of the piece}}{\\text{time in it}}", "")],
  mis=[(DROP, "It is pushed by muscles. You can swallow lying down, upside down, and astronauts swallow without any weight at all."),
       (STOM, "The stomach mixes the food with acid and begins with the protein. Most of the digesting, and nearly all the taking in, happens in the small intestine."),
       (DEADT, "The enamel holds no cells, but inside there is pulp with blood vessels and a nerve. That is why a deep hole hurts.")],
  worked=[
    WX("Write the formula", "Sneha is 15. In the mirror she counts on the upper right: 2 incisors, 1 canine, 2 premolars and 2 molars. The other three quarters look the same. Write her dental formula. How many teeth has she got, and how many may still come?",
       [STEP("plan", "The formula gives one half of the mouth: upper quarter over lower quarter."),
        STEP("solve", "I 2/2, C 1/1, P 2/2, M 2/2."),
        STEP("solve", "One quarter: $2 + 1 + 2 + 2 = 7$. All four: $4 \\times 7 = 28$."),
        STEP("check", "An adult has 32. So 4 may still come, one in each quarter: the wisdom teeth. At 15 it is normal that they are missing.")],
       "I 2/2, C 1/1, P 2/2, M 2/2; 28 teeth, and 4 may still come", figure=KINDS,
       your_turn=(1, N(1, "o1", "A child of four has in each quarter 2 incisors, 1 canine and 2 milk molars. How many teeth are that in all?", 20, "", "4*(2+1+2)",
           ["How many are in one quarter?", "$2 + 1 + 2 = 5$.", "How many quarters are there?", "Four: $4 \\times 5$."], "$4 \\times 5 = 20$ milk teeth."))),
    WX("Why chew?", "A cube of carrot has edges of 2 cm. Chewing turns it into small cubes with edges of 2 mm. How many times as large is the surface now, which the juices can attack?",
       [STEP("plan", "Work out the surface of the large cube, then the number of small cubes and their surface."),
        STEP("solve", "Large: $6 \\times 2 \\times 2 = 24$ cm²."),
        STEP("solve", "Small ones: $10 \\times 10 \\times 10 = 1000$ of them, each with $6 \\times 0.2 \\times 0.2 = 0.24$ cm²."),
        STEP("solve", "Together $1000 \\times 0.24 = 240$ cm², so 10 times as much."),
        STEP("check", "Edges ten times as short, surface ten times as large. The amount of carrot is the same. Nothing chemical has happened so far: this is physical digestion.")],
       "240 cm² instead of 24 cm²: 10 times as much"),
    WX("How fast does it go?", "Rice and dal: 25 cm of food pipe in 8 seconds, 6 m of small intestine in 4 hours, 1.5 m of large intestine in 22 hours. Work out the three speeds in centimetres a minute. What do they tell you?",
       [STEP("plan", "Speed = length ÷ time, all in centimetres and minutes."),
        STEP("solve", "Food pipe: $25 \\div (8 \\div 60) \\approx 190$ cm a minute."),
        STEP("solve", "Small intestine: $600 \\div 240 = 2.5$ cm a minute."),
        STEP("solve", "Large intestine: $150 \\div 1320 \\approx 0.11$ cm a minute, 1 mm."),
        STEP("check", "The food pipe only carries. In the small intestine there has to be time for enzymes and for taking in. In the large intestine water is taken back, and this takes longest.")],
       "about 190, 2.5 and 0.11 cm a minute", figure=WAY),
    WX("Which animal was it?", "A skull has the formula I 0/3, C 0/1, P 3/3, M 3/3. In the upper jaw the front teeth are missing, and there is a hard pad. The molars are broad and flat, with ridges. How many teeth has it got, and what did the animal eat?",
       [STEP("plan", "Add one half and double it. Then look at the shape of the teeth."),
        STEP("solve", "Above: $0 + 0 + 3 + 3 = 6$. Below: $3 + 1 + 3 + 3 = 10$. Together 16, doubled 32."),
        STEP("solve", "Flat molars with ridges grind grass. No pointed canines: it didn't tear any meat."),
        STEP("check", "It is a cow (a goat or sheep has the same formula). It pulls grass off between its lower incisors and the pad, and then chews it for hours.")],
       "32 teeth; a grass eater such as a cow")],
  problems=[
    # ---- Day 1: teeth ----
    D(1, F(C(1, "o1", "Which teeth **cut** off a bite of a guava?", [("*The incisors", "Yes."), ("The canines", "They hold and tear."), ("The premolars", "They crush."), ("The molars", "They grind at the back.")],
      ["Where do you bite first?", "In front.", "Which teeth are flat and sharp?", "The ones on the left of the picture."], "The incisors, flat and sharp like knives."), figure=KINDS)),
    D(1, N(1, "o1", "In each quarter of an adult's mouth there are 3 molars. How many **molars** are there in all?", 12, "", "4*3",
      ["How many quarters are there?", "Four.", "$4 \\times 3$.", "12."], "$4 \\times 3 = 12$.")),
    D(1, C(2, "o1", "What does **P 2/2** in a dental formula mean?", [("Two premolars above and none in the lower jaw", "The formula is for one half, above and below."), ("Two of the two premolars are still healthy", "It counts teeth, and not their health."), ("*Two premolars above and two below, on each side", "Yes: eight in all."), ("Premolars have two points and two roots each", "They have, but this isn't meant.")],
      ["Which part of the mouth does the formula describe?", "One half, right or left.", "What does the line separate?", "The upper from the lower jaw."], "Two above and two below on each side, so 8 in all.")),
    D(1, S(2, "o1", "Tanmay describes his teeth. Which line is wrong?", ["The incisors cut.", "The canines hold and tear.", "My milk teeth had eight premolars.", "The molars grind."], 2, "Milk teeth have no premolars at all. They come only with the second set.",
      ["How many milk teeth are there?", "20, so 5 in a quarter.", "2 incisors, 1 canine, 2 molars. What is missing?", "The premolars."], "Line 3: there are no premolars among the milk teeth.")),
    D(1, N(2, "o1", "A dog has I 3/3, C 1/1, P 4/4, M 2/3. How many teeth has it got?", 42, "", "2*(3+3+1+1+4+4+2+3)",
      ["Add the upper row of one half.", "$3 + 1 + 4 + 2 = 10$.", "The lower row: $3 + 1 + 4 + 3 = 11$.", "Together 21, and this is one half."], "$2 \\times (10 + 11) = 42$.")),
    D(1, C(3, "o1", "On a beach you find a skull with long, curved canines, sharp molars that slide past each other like scissors, and no flat tooth at all. What did the animal eat?", [("Grass and leaves", "For this it would need flat molars."), ("Seeds and nuts", "These have to be crushed."), ("Anything at all, like us", "Then some molars would be flat."), ("*Nearly only meat", "Yes: holding and cutting, no grinding.")],
      ["What are long canines good for?", "For catching and holding.", "And scissors?", "For cutting. What needs cutting but no grinding?"], "Meat. Cats have such teeth, and seals too.")),
    D(1, X(3, "o1", "Human teeth are neither those of a cow nor those of a tiger. Explain from their shape what people are made to eat. Then say why people today have more trouble with wisdom teeth than people ten thousand years ago.",
      "We have a bit of everything: incisors for cutting, small canines for holding, and molars with low points for crushing and grinding. So we can eat fruit, seeds, roots and some meat, as pigs and bears do. We have neither the ridged molars of a cow for grass nor the scissors of a tiger. For ten thousand years we have been cooking, grinding and softening our food. So children chew less hard things, and jaws don't grow as long as they used to. But the plan for 32 teeth in the genes is still nearly the same. So for the last molars there is often no room. They come out at an angle, or stay stuck in the bone, and press. Our ancestors chewed tough roots, had longer jaws, and even needed the last molars, because the others were worn down by then.",
      ["A mixture of all kinds: we can eat plants and meat.", "Neither ridged molars nor scissors.", "Soft, cooked food: the jaw grows less long.", "The number of teeth is still the same, so there is no room."],
      ["Which kinds of teeth have we got?", "All four.", "What does soft food do to a growing jaw?", "It gets less work and stays shorter. And the number of teeth?"],
      "We have all four kinds, so we can eat nearly anything. Soft food leaves the jaw shorter, but 32 teeth still come, and the last ones find no room."), ch=True),
    # ---- Day 2: a tooth from inside ----
    D(2, LABEL(2, "o2", "A molar cut in half. Name the five parts.", L_TOOTH, PZ,
      ["Which part is the hardest and outermost?", "Enamel.", "In the red middle are blood and a nerve.", "Enamel, dentine, pulp, gum, jaw bone."], "Enamel, dentine, pulp, gum and jaw bone.", extra=["cement"])),
    D(2, C(1, "o2", "What makes holes in teeth?", [("Little worms in the tooth", "An old story: there are none."), ("*Acid made by bacteria", "Yes."), ("Cold water", "It can hurt in a hole, but doesn't make one."), ("Hard food such as nuts and sugar cane", "Enamel is harder.")],
      ["Who lives on your teeth?", "Bacteria.", "What do they eat, and what do they make from it?", "Sugar, and acid."], "Bacteria turn sugar into acid, and this dissolves the enamel.")),
    D(2, C(2, "o2", "A hole that is still in the **enamel** doesn't hurt. Why?", [("The hole is too small to be noticed by the brain", "Even a tiny hole hurts, if it is deep enough."), ("*There is no nerve in the enamel", "Yes."), ("The acid kills the nerve at once", "The nerve isn't reached yet."), ("Teeth are dead and never hurt", "Ask anyone with a deep hole.", DEADT)],
      ["Look at the picture of the tooth.", "Where is the nerve?", "In the pulp, in the middle.", "How far has the acid got?"], "No nerve, no pain. That is why a dentist should look twice a year, before it hurts.")),
    D(2, N(2, "o4", "After each sweet snack the mouth stays sour for about 30 minutes. Aarav takes 6 sips of cola, one every 30 minutes. Bela drinks the same cola at once. How many **times** as long does acid attack Aarav's teeth?", 6, "", "6*30/30",
      ["How long is it sour after one sip?", "30 minutes.", "Aarav: $6 \\times 30 = 180$ minutes.", "Bela: 30 minutes. $180 \\div 30$."], "180 against 30 minutes: 6 times as long, with the same amount of sugar.")),
    D(2, C(3, "o2", "In some villages in Rajasthan the well water holds much fluoride, and children get brown spots on their teeth. But a little fluoride is in toothpaste on purpose. What fits both?", [("Fluoride is always harmful", "A little makes enamel harder."), ("Fluoride has nothing to do with teeth", "It does in both cases."), ("*A little helps, and far too much harms", "Yes: the dose matters."), ("The spots come from the toothpaste", "They are there without any.")],
      ["What does a little fluoride do?", "It makes the enamel harder against acid.", "And very much of it, while the teeth are growing?", "It disturbs the enamel. So what decides?"], "The amount decides. That is why small children use only a smear of toothpaste and spit it out.")),
    D(2, O(1, "o2", "How does a toothache begin? Put the steps in order.", ["Sugar sticks to the teeth", "Bacteria turn it into acid", "The acid dissolves a small spot of enamel", "The hole gets into the dentine and grows fast", "The hole reaches the pulp with its nerve"],
      ["What comes first?", "Something sweet.", "Who makes acid out of it?", "Bacteria. Which layer does the acid meet first?"], "Sugar, acid, enamel, dentine, nerve.")),
    D(2, X(3, "o2", "“My grandmother never went to a dentist, brushed with a neem twig, and has all her teeth at 80. So toothpaste is a swindle.” Examine this argument. What may be true in it, and what is wrong with it? How could one really find out?",
      "It may be true that a neem twig cleans well. Chewed to a brush it rubs off the plaque, and neem holds substances that slow bacteria down. Besides, the grandmother probably ate hardly any sugar when she was young, no biscuits and no cola, and this protects teeth more than any paste. But the conclusion is wrong. One person proves nothing: others of her age have lost their teeth, and nobody talks about them. And two things differ between then and now, the brushing and the food, so you can't tell which of them it was. To find out I would take two groups of many people who eat about the same, chosen by lot. One brushes with a neem twig and the other with toothpaste with fluoride, twice a day for two years. A dentist who doesn't know who is in which group counts new holes. Such tests have been made: brushing matters most, and fluoride prevents about a quarter of the holes on top of that.",
      ["A twig does rub off plaque.", "She probably ate little sugar: another cause.", "One person isn't evidence.", "Two groups by lot, same food, count new holes."],
      ["What does brushing do, whatever the tool?", "It removes plaque.", "What else was different in her youth?", "There were hardly any sweets. So what can you conclude from her teeth alone?"],
      "The twig cleans, and she ate little sugar. But one person proves nothing, and two things differ at once. Only two large groups with the same food could tell."), ch=True),
    # ---- Day 3: the way, the model ----
    MODEL(N(1, "o4", "Take **rice and dal** and plenty of fibre. After 7 hours, how many **metres** of the way has the food gone?", 6.6, "m", "6.6",
      ["Choose the meal first.", "Set the time to 7 hours.", "Read the metres.", "It stands at the end of the small intestine."], "6.6 m: it has just left the small intestine.", tol=0.03)),
    MODEL(C(2, "o3", "Compare the three meals after **4 hours**. Which one is still in the **stomach**?", [("Porridge and fruit", "It left after about 2 hours."), ("Rice and dal", "It left after about 3 hours."), ("*Something fried", "Yes: fat keeps it there for about 5 hours."), ("None of them", "Look at the fried food again.")],
      ["Set 4 hours and switch the meal.", "Watch where the bite is.", "Fat slows the stomach down.", "Which meal is the fattest?"], "The fried food: with much fat the stomach takes about 5 hours.")),
    D(3, F(C(2, "o3", "In which organ is most of the food **taken into the blood**?", [("In the stomach", "It stores, churns and begins with the protein.", STOM), ("*In the small intestine", "Yes."), ("In the large intestine", "Here mainly water is taken back."), ("In the liver", "No food passes through it.")],
      ["Which part is the longest?", "The small intestine, 6 m.", "What is such a length good for?", "For a large surface and for time."], "In the small intestine: thin, 6 m long, with a huge surface inside."), figure=GUT)),
    D(3, F(C(1, "o3", "Look at the three pictures of the food pipe. Where is the muscle **tight**?", [("In front of the bite", "Then it couldn't go on."), ("*Behind the bite", "Yes: it pushes."), ("All along the pipe", "Then it would be stuck."), ("Nowhere, the bite falls", "You can swallow upside down.", DROP)],
      ["Where do the arrows press?", "Above the bite.", "Which way does it go?", "Down. So is this behind or in front?"], "Behind it, and the ring follows the bite. In front the pipe opens."), figure=WAVE)),
    D(3, K(2, "o4", "You see the metres of the way against the hours after a meal. In which shape does the line run **while the food is in the stomach**?", "metres (up) against hours (across)", ["flat", "rising-line", "falling-line", "rising-curve-up"], "flat",
      "Yes: for hours it gets hardly any further.", {"rising-line": "This is how it looks in the small intestine.", "falling-line": "Then the food would be coming back.", "rising-curve-up": "In the stomach it doesn't get faster, it waits."},
      ["What does the stomach do with the food?", "It keeps and churns it.", "Does the bite get any further?", "Hardly. So how does the line run?"], "Nearly flat for 2 to 5 hours, and then steeply up in the small intestine.")),
    D(3, N(3, "o4", "With plenty of fibre the large intestine takes 22 hours, and with little fibre 44 hours. Of 1.5 L of water it takes back 60 mL an hour for the first 22 hours and 4 mL an hour after that. How many **millilitres** are still in there after 44 hours?", 92, "mL", "1500-22*60-22*4",
      ["How much is taken back in the first 22 hours?", "$22 \\times 60 = 1320$ mL.", "And in the next 22 hours?", "88 mL. Now take both from 1500 mL."], "$1500 - 1320 - 88 = 92$ mL. With plenty of fibre it would be 180 mL. So what stays longer gets drier and harder.")),
    D(3, X(3, "o3", "Use the model to compare 48 hours with little and with plenty of fibre for the same meal. Then explain to a friend with constipation what to change, and why tablets should be the last thing to try.",
      "With plenty of fibre, rice and dal have left the body after about 29 hours. With little fibre the food is still in the large intestine after 48 hours, because this last piece takes about 44 hours instead of 22. All this time water is taken out of it, so it gets dry and hard. Fibre can't be digested. It fills the gut, so the muscles have something to push against, and it holds water, so everything stays soft. I would tell my friend to eat whole wheat roti, dal, vegetables, and fruit with its skin, to drink enough water, because fibre without water becomes like dry straw, and to move about, for this helps the gut as well. And to go when the urge comes, and not put it off. Tablets make the gut hurry for one day, but the cause stays the same. If it doesn't get better in two weeks, or if there is blood or pain, a doctor should look at it.",
      ["Plenty: out after about 29 h. Little: still inside after 48 h.", "Longer stay: drier and harder.", "Fibre fills the gut and holds water.", "Fibre, water, moving; tablets don't change the cause."],
      ["Read where the food is after 30 and 48 hours.", "With fibre it is out after 29 hours.", "What happens to the water meanwhile?", "It is taken out. So what does fibre change?"],
      "With fibre out after 29 h, with little still inside after 48 h and dried out. Whole grain, dal, vegetables, fruit, water and moving help. Tablets don't change the cause."), ch=True, usesModel=True),
    # ---- Day 4: your own results ----
    D(4, DATA(2, "o4", "Use your own table. Plot the number of chews against the number of carrot slices, and draw the best straight line. How many **chews** does each extra slice take?", "slope", 0, 1, 12.2, "",
      ["Slices go across, chews go up.", "Draw a straight line through the middle of the points.", "Gradient = rise ÷ run.", "The gradient is {value} chews a slice."], "About {value} chews for each slice.", tol=0.12)),
    D(4, C(3, "o4", "In your results the line doesn't go **through zero**: even a tiny piece takes some chews. What is a likely reason?", [("You have miscounted every time by the same number", "Possible, but there is a simpler reason."), ("*A few chews are always needed to mix it with spit", "Yes."), ("Small pieces are harder than large ones", "It is the same carrot."), ("The teeth get tired with small pieces", "They get tired with large ones.")],
      ["What has to happen besides making it small?", "It must become slippery.", "What does this?", "Spit. Does a tiny piece need it as well?"], "Before you swallow, each bite has to be wet and made into a ball.")),
    TOOL(C(1, "o1", "You count your own teeth in a mirror. How do you avoid a mistake?", [("Count them all in one go, as fast as possible", "Then you easily lose your place."), ("*Count quarter by quarter, twice, and write it down", "Yes."), ("Ask how many teeth people usually have", "Then you don't look at your own."), ("Count only the front and double it", "The back teeth are of another kind.")],
      ["What makes a count safe?", "Small groups, and counting twice.", "Into how many parts does the mouth fall?", "Four."], "Quarter by quarter, twice. If the two counts differ, count again.")),
    D(4, E(1, "o4", "You chew about 15 times for a bite and take about 25 bites at a meal. Estimate how many times your jaw moves at 3 meals a day.", 1100, "", 1.5, ["How many chews does a meal take?", "$15 \\times 25 = 375$.", "And three meals?", "$375 \\times 3$."], "$375 \\times 3 = 1125$, more than 400,000 times a year. So enamel has to be hard.")),
    D(4, M("The time that the same meal spends in each part, for four people.",
      [N(1, "o4", "How many hours does the meal need altogether in **Anil**?", 31, "h", "3+4+24",
         ["Look at the row of Anil.", "3, 4 and 24.", "Add them.", "31."], "$3 + 4 + 24 = 31$ h."),
       C(2, "o3", "Who most probably has **diarrhoea**?", [("Anil", "24 hours in the large intestine is normal."), ("Bina", "Hers takes longest."), ("*Carol", "Yes: only 5 hours in the large intestine."), ("Dinesh", "20 hours are normal.")],
         ["In which organ is water taken back?", "In the large intestine.", "What if the food hurries through it?", "Then the water stays in. Who has the shortest time there?"], "Carol: in 5 hours most of the water can't be taken back. She should drink water with salt and sugar.")],
      table=TABLE(["", "Stomach, h", "Small int., h", "Large int., h"], [["Anil", "3", "4", "24"], ["Bina", "4", "4", "52"], ["Carol", "2", "2", "5"], ["Dinesh", "3", "5", "20"]]))),
    D(4, C(2, "o3", "Food goes “down the wrong way”, and you cough. What has happened?", [("The food pipe was too full for it", "The pipe is empty in between."), ("*Something got into the windpipe", "Yes."), ("The stomach has sent the bite back", "This would be vomiting."), ("The bite fell down too quickly", "Food doesn't fall.", DROP)],
      ["Which two pipes begin in the throat?", "The food pipe and the windpipe.", "What closes the windpipe when you swallow?", "A small lid. What if you laugh just then?"], "The lid on the windpipe closes when you swallow. If you talk or laugh with your mouth full, it can be too late, and you cough it out.")),
    D(4, X(3, "o3", "A surgeon has to take out two metres of a patient's small intestine. Another patient loses the whole large intestine. Who will have which trouble, and what would you advise each of them?",
      "The first patient still has four metres of small intestine. There most of the food is digested and taken in, so he takes in less of it at first. He may get thinner and lack vitamins and iron. But with four metres he can live well, and after some months the rest grows better at its work. He should eat small meals often, so that the food has time, and the doctor should check his blood. The second patient can digest and take in everything as before, for this was already done when the food got there. But the large intestine takes back water and salts. Without it, what is left is very watery, and it leaves several times a day, or through an opening in the belly into a bag. She has to drink much more, with some salt in it, above all in summer. Both can live for a long time. Nobody can live without the small intestine, unless the food is led straight into the blood.",
      ["Small intestine: digesting and taking in food.", "First patient: takes in less, small meals often, check the blood.", "Large intestine: takes back water and salt.", "Second patient: loses water, must drink more, with salt."],
      ["What happens in the small intestine?", "Most of the digesting and taking in.", "And in the large one?", "Water is taken back. So what does each of them lack?"],
      "The first takes in less food at the beginning: small meals, and check the blood. The second loses water and salt: drink much. Food itself isn't the problem for her."), ch=True)],
  exit=[
    C(1, "o1", "How many teeth does an adult have with all wisdom teeth?", [("20", "These are the milk teeth."), ("28", "This is without wisdom teeth."), ("*32", "Yes."), ("36", "This would be 9 in a quarter.")],
      ["How many are in one quarter?", "$2 + 1 + 2 + 3 = 8$.", "$4 \\times 8$.", "32."], "$4 \\times 8 = 32$."),
    C(2, "o2", "Which layer can't repair itself, because **no cells** live in it?", [("*Enamel", "Yes."), ("Dentine", "It is renewed a little from inside."), ("Pulp", "It is full of living cells."), ("Gum", "It heals within days.")],
      ["Which is the outermost layer?", "Enamel.", "It is nearly pure mineral.", "So are there any cells?"], "Enamel. Spit can put a little mineral back, but a hole stays a hole."),
    C(2, "o3", "In which order does food pass these organs?", [("Stomach, food pipe, large intestine, small intestine", "The food pipe comes first."), ("*Food pipe, stomach, small intestine, large intestine", "Yes."), ("Food pipe, small intestine, stomach, large intestine", "The stomach comes before the intestines."), ("Food pipe, liver, small intestine, large intestine", "No food passes through the liver.")],
      ["What comes after the mouth?", "The food pipe.", "Where does it end?", "In the stomach. And which intestine comes first?"], "Food pipe, stomach, small intestine, large intestine."),
    N(2, "o4", "In the small intestine food goes 6 m in 4 hours. How many **centimetres** a minute are that?", 2.5, "", "600/240",
      ["6 m are 600 cm.", "4 hours are 240 minutes.", "$600 \\div 240$.", "2.5."], "$600 \\div 240 = 2.5$ cm a minute."),
    X(2, "o3", "How can you swallow while you are standing on your head? Describe what happens in the food pipe.",
      "Food doesn't fall, it is pushed. The food pipe has muscles that run around it like rings. Behind the bite a ring gets tight and squeezes, and in front of it the pipe is loose and opens. The tight ring moves on towards the stomach and pushes the bite before it. This wave is called peristalsis. It is stronger than the weight of the bite, so it works upwards too. At the entrance to the stomach a ring of muscle closes again, so that nothing runs back.",
      ["Muscles push the food.", "Tight behind the bite, loose in front.", "The ring moves on: peristalsis.", "It works against gravity."],
      ["Does the bite fall?", "No.", "What is the wall of the food pipe made of?", "Muscle. Where does it get tight?"],
      "A ring of muscle gets tight behind the bite and moves on: peristalsis. It is stronger than the weight of the bite.")],
  prediction=PRED("hours", "**Three hours** after a meal of rice and dal, a bite is just leaving the stomach. So far it has come only **0.6 m**: through the mouth, the food pipe and the stomach.",
      "6.6 m! In the first three hours it came only 60 cm, and in the next four hours 6 m, through the whole small intestine. Now comes the slowest part: for the last metre and a half it needs 22 hours, or 44 with little fibre. So the time in an organ has nothing to do with its length, but with what there is to do. Try the fried meal too, and see where it is after four hours.",
      "You see the body with the gut and the bite on its way. Below runs a bar for the stations. The green box gives the place and the metres.",
      frm=3, to=7, set={"meal": 1, "fibre": 1}, question="Four hours later: how many metres of its way has the bite done in all?", caption="From 3 to 7 hours after rice and dal."),
  inv=INV("What is your dental formula, and how much work is a bite?",
      "Number of carrot slices in the mouth: 1, 2, 3 and 4", "Number of chews until you swallow",
      ["Slices of the same carrot, 5 mm thick", "The same person, sitting upright", "Chewing in your usual way, until it goes down easily"],
      ["Wash your hands. With a mirror and a lamp, count the teeth in the upper right quarter: incisors, canine, premolars, molars.", "Do the same with the other three quarters, each twice. Write the formula, and mark any that are missing or still to come.", "If you like, compare it with somebody older and somebody younger in your family.", "Cut a raw carrot into slices 5 mm thick.", "Put one slice into your mouth. Chew as usual, and let somebody else count the chews until you swallow.", "Do this three times and write down the mean.", "Repeat it with 2, 3 and 4 slices at once. Stop if it gets too much for your mouth.", "Plot the chews against the slices."],
      "Chew only while sitting, don't talk or laugh with your mouth full, and never do this alone. A grown-up cuts the carrot. Who has braces, a loose tooth or a nut or carrot allergy takes something soft, or only counts teeth.",
      [("Slices", ""), ("Chews", "")],
      "What is your formula? Which teeth are still missing, and is this normal at your age? How many chews does each extra slice take? Why is it more than zero for the smallest piece?"),
  sample=[[1, 16], [2, 27], [3, 41], [4, 52]],
  vocab=[("Incisor", "A flat front tooth that cuts."), ("Canine", "A pointed tooth that holds and tears."), ("Molar", "A broad back tooth that grinds."), ("Enamel", "The hard white cap of a tooth."),
         ("Dentine", "The layer below the enamel, like bone."), ("Pulp", "The living middle of a tooth, with blood and a nerve."), ("Peristalsis", "Waves of muscle that push food along."), ("Egestion", "What can't be digested leaves the body.")],
  judge=J("Two friends share a large cola during a film.",
      "Kunal: “I sip it slowly through the whole film. That is better for the teeth than drinking it all at once.”",
      "Meera: “Each sip gives the bacteria new sugar. Your teeth sit in acid for two hours.”",
      "b", "Meera is right. After each sip the mouth stays sour for about half an hour, and then spit repairs a little. Who sips all the time never lets it get that far. The same amount drunk with a meal means only one attack. And afterwards a glass of water helps, but don't brush at once, since the softened enamel needs half an hour to harden again."),
  puzzle=("In 1961 doctors argued about a strange question: would a human being in space be able to swallow? On Earth, some of them said, food slides down into the stomach. Without weight it might get stuck in the throat, and the astronaut could choke. Others said that this was nonsense, and that everybody could find out at home in one minute. In August 1961 Gherman Titov ate and drank in orbit as the second man to fly there, and half a year later John Glenn squeezed apple sauce from a tube into his mouth. What had the second group of doctors seen that the first had overlooked, and what might trouble an astronaut's stomach all the same?",
      "They knew peristalsis. Muscles push the bite along, so its weight doesn't matter. Everybody can test it by swallowing while lying down or standing on the head, and giraffes do it every day when they drink. Titov and Glenn swallowed without any trouble, and since then hundreds of people have eaten in space. But one thing really is different up there. On Earth the air in your stomach collects at the top, above the food, and comes out as a burp. Without weight, air and food are mixed like foam. Who burps in space brings up some of the meal as well. That is why astronauts get hardly any fizzy drinks. And crumbs are a bigger problem than swallowing: they float into eyes and machines. So astronauts eat tortillas, the relatives of our roti, instead of bread."),
  toolkit=("Errors and uncertainty", "How sure is your number of chews? You didn't always swallow at exactly the same moment, so three tries give for instance 25, 27 and 30. Write the mean, 27, **and** how far the tries lie apart, here about ±3. If two kinds of food differ by less than this, you can't say which one needs more chewing. The count of your teeth is another matter. There the uncertainty is zero, if two counts agree: a tooth is there or not. So first ask yourself what sort of number you have."))

set_topics(X6, {"o1": "bio.teeth", "o2": "bio.teeth", "o3": "bio.gut", "o4": "bio.gut"})
