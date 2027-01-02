"""Grade 9 Biology, X9 Skin and body temperature (ICSE 9, Skin; IGCSE 14.4).
Two concepts: the layers of the skin with hair, nails and glands; how the body stays at 37 °C.
Facts: about 1.7 m² of skin, 3 to 5 kg; a gram of sweat takes about 2400 J with it when it dries; a person at rest makes about 75 W; Blagden stayed in a
room of more than 100 °C for some minutes in 1774, with a steak that was cooked.
Written from ICSE's and Cambridge's syllabuses; no textbook was used."""
from lib import *
from draw import P, ar, box, circ, dot, gl, ic, ln, set_topics, sw, tx
from bio import *
from biog9x01 import L_

COOLSWEAT = "Sweat cools because it is cold."
WRAP = "A warm blanket makes heat."
FEVER = "A fever means that the body can't control its temperature."
EPI, EPIE, DER, FATC, FATE2, VES_, VESE_, DUCT, DUCTE, HAIR = '#f0c3aa', '#b98a6a', '#f9ddd0', '#f6e29a', '#d9bd5a', '#d9545e', '#8a2a38', '#9fd0ee', '#3f7fb5', '#5f3a22'

# ---------- pictures ----------
def skin_(x, y, w=226, k=1.0, wide=.5, up=False, sweat=False):
    """A piece of skin cut from the side: outer skin, inner skin and fat, with a vessel, a sweat gland and a hair."""
    X = lambda a: x + a * k; Y = lambda b: y + b * k
    it = [sw(x, y, w * k, 34 * k, FATC), sw(x, y + 34 * k, w * k, 66 * k, DER), sw(x, y + 100 * k, w * k, 17 * k, EPI)]
    it += [blob(oval(X(20 + 43 * i), Y(18), 18 * k, 9 * k, 0, 9), '#f9ecb8', FATE2, 1.2) for i in range(int(w // 38) + (1 if w % 38 > 30 else 0))] + [L_([(X(0), Y(100)), (X(w * .2), Y(97)), (X(w * .4), Y(101)), (X(w * .6), Y(97)), (X(w * .8), Y(101)), (X(w), Y(99))], EPIE, 1.6)]
    V = [(22, 34), (24, 62), (34, 84), (52, 90), (70, 84), (78, 62), (80, 34)]; r = (3 + 7 * wide) * k
    it += [L_([(X(a), Y(b)) for a, b in V], VESE_, r + 2.2), L_([(X(a), Y(b)) for a, b in V], VES_, r)]
    D = [(118, 44), (108, 52), (118, 60), (130, 54), (122, 44), (112, 48), (124, 62), (120, 80), (122, 98), (120, 117)]
    it += [L_([(X(a), Y(b)) for a, b in D], DUCTE, 4.4 * k), L_([(X(a), Y(b)) for a, b in D], DUCT, 2.2 * k)]
    H = [(176, 44), (182, 84), (186, 117), (182, 152)] if up else [(176, 44), (184, 84), (194, 117), (216, 136)]
    it += [L_([(X(a), Y(b)) for a, b in H], HAIR, 3.6 * k), blob(oval(X(175), Y(42), 6 * k, 8 * k, 0, 8), '#c98a6a', '#7c4a30', 1.5), blob([(X(a), Y(b)) for a, b in ((184, 92), (196, 96), (200, 84), (188, 76))], '#f0cf7a', '#9c7c1c', 1.4), L_([(X(a), Y(b)) for a, b in ((178, 50), (200, 66), (214, 90))], '#b5414c' if up else '#d99a90', (5 if up else 3) * k)]
    if sweat: it += [blob(oval(X(a), Y(b), 3.4 * k, 4.2 * k, n=7), '#8fc4ea', '#3f8fdc', 1.2) for a, b in ((112, 122), (121, 124), (130, 121), (104, 120))]
    return it
SKIN = P(178, [*skin_(66, 18, 218, 1), ln([[90, 126], [56, 142]], 4, 1.2), tx('outer skin', 34, 152, 1), ln([[104, 104], [104, 148]], 4, 1.2), tx('blood vessel', 118, 160, 1), ln([[189, 90], [198, 148]], 4, 1.2), tx('sweat gland', 204, 160, 1), ln([[276, 150], [290, 158]], 4, 1.2), tx('hair', 306, 166, 1), ln([[262, 104], [290, 124]], 4, 1.2), tx('oil gland', 318, 130, 1), ln([[276, 98], [292, 92]], 4, 1.2), tx('muscle', 318, 94, 1), tx('inner', 32, 92), tx('skin', 32, 76), tx('fat', 40, 34)],
           "A piece of skin cut from the side. On top the thin outer skin, below it the thick inner skin with a blood vessel, a sweat gland, and a hair with its oil gland and its little muscle, and at the bottom the fat.", W=348)
L_SKIN = P(170, [*skin_(56, 10, 218, 1)], "A piece of skin cut from the side with five things to name.", W=330)
PK_ = [('blood vessel', (64, 158), (92, 100), 'the red loop', 'It gets wide in the heat and narrow in the cold.', ['vessel', 'capillary']), ('sweat gland', (176, 158), (176, 62), 'the blue coil with its tube', 'Salty water comes out of it.', ['gland']), ('hair', (300, 158), (262, 140), 'the brown thread', 'It stands up when you are cold.', []), ('oil gland', (304, 112), (250, 98), 'the small yellow bag', 'It keeps hair and skin soft.', ['sebaceous gland']), ('fat', (26, 40), (72, 22), 'the yellow layer at the bottom', 'It keeps the warmth in and is a store.', ['fat layer'])]
HOTCOLD = P(182, [*skin_(4, 34, 218, .72, 1, False, True), *skin_(188, 34, 218, .72, 0, True), tx('hot', 76, 156, 2), tx('cold', 258, 156, 1), tx('vessel wide, sweat', 82, 16), tx('vessel narrow, hair up', 266, 16)],
            "The same piece of skin twice. In the heat the blood vessel is wide and sweat comes out. In the cold the vessel is narrow, nothing comes out, and the hair stands up.", W=348)
LOOP = P(174, [box(112, 66, 124, 42, 1, True), tx('brain: is it 37 °C?', 174, 88, 1), box(6, 128, 118, 36, 2, True), tx('too warm', 65, 146, 2), box(224, 128, 118, 36, 1, True), tx('too cold', 283, 146, 1), box(6, 8, 118, 40, 2, False), tx('sweat, wide', 65, 36, 2), tx('vessels', 65, 19, 2), box(224, 8, 118, 40, 1, False), tx('shiver, narrow', 283, 36, 1), tx('vessels', 283, 19, 1), ar(118, 126, 138, 110, 2, 2.6), ar(138, 64, 118, 50, 2, 2.6), ar(230, 126, 210, 110, 1, 2.6), ar(210, 64, 230, 50, 1, 2.6), L_([(4, 28), (-4, 60), (-4, 110), (4, 146)], '#7d8797', 2.4), L_([(344, 28), (352, 60), (352, 110), (344, 146)], '#7d8797', 2.4)],
          "A control loop. The brain compares the blood with 37 degrees. Too warm: sweat and wide vessels. Too cold: shivering and narrow vessels. Both bring the temperature back, and the brain measures again.", W=348)
BAL = PLOT((0, 45, "temperature of the air, °C", 10), (0, 1200, "sweat, g in an hour", 300), [dict(line=[[0, 0], [28.6, 0], [45, 344]], c=1, w=3), dict(line=[[0, 0], [16.1, 0], [45, 606]], c=3, w=3), dict(line=[[0, 186], [45, 1131]], c=2, w=3), dict(text="sitting", at=[41, 90], c=1), dict(text="walking", at=[31, 420], c=3), dict(text="running", at=[22, 800], c=2)], "Sweat in an hour against the temperature of the air, for somebody who sits, walks or runs. Sitting: nothing up to 29 degrees, 344 grams at 45. Walking: from 16 degrees on, 606 at 45. Running: 186 grams even at 0 degrees, and 1131 at 45.", w=340, h=220)

X9 = pack2("X9", year="bio-g9", sim="skin", covers=["bio.skin", "bio.body-temperature"], prereq=["bio.animal-tissues", "bio.respiration"], focus="your largest organ, and how it holds 37 °C",
  outcomes=["I can name the layers of the skin and the things that lie in it, and say what each is for.",
            "I can explain what the skin does in heat and in cold.",
            "I can explain why drying sweat cools, and why damp heat is dangerous.",
            "I can work with watts, grams of sweat and areas."],
  hook="In January 1774 a doctor in London had a room heated to more than 100 °C, hotter than boiling water. He went in with some friends, a dog in a basket, some eggs and a steak. After a quarter of an hour the eggs were hard, and the steak was cooked. The doctor, his friends and the dog walked out again, hot, but well. How can it be that the same air cooks a steak and not a man?",
  reveal="The steak is dead, and the men were alive. Their skin opened its blood vessels, and millions of tiny glands poured out water. In the dry air this dried at once, and for each gram of it a large amount of heat went away. So they stayed near 37 °C, as long as they could sweat. If the air had been damp, it would have ended badly within minutes. The skin isn't just a wrapping. It is an organ of nearly two square metres with its own heating, its own cooling and a control system in the brain. This week you find out how it works, and when it fails.",
  core="The **skin** has an **outer layer** of dead cells that keeps germs and water out, an **inner layer** with blood vessels, nerves, hairs, oil and sweat glands, and **fat** below. The **brain** compares the blood with **37 °C**. **Too warm:** the vessels get **wide**, and **sweat** dries and takes heat away. **Too cold:** the vessels get **narrow**, the hairs stand up, and the muscles **shiver**. This is a control loop. Sweat cools only if it can **dry**: in damp heat it can't.",
  chapter=[
    SEC("Two layers and a cushion",
        "On top lies the **outer skin**, no thicker than paper. At its bottom new cells are made all the time. They move up, fill with a hard protein, and die. So what you see of a person is dead. It rubs off, and after four weeks it is all new. There is also a brown pigment in it that protects from the sun. Below lies the **inner skin**, tough and elastic; leather is made of it. In here are blood vessels, nerves for touch, warmth and pain, the roots of the hairs, and the glands. At the bottom is a layer of **fat**, which keeps warmth in, softens blows and is a store.",
        figure=SKIN),
    SEC("Hairs, nails and glands",
        "**Hairs** and **nails** are made of the same hard protein as the outer skin, and grow from living roots. That is why cutting them doesn't hurt. Each hair has a tiny muscle that can pull it upright. In a cold cat the fur gets thicker in this way. We only get goose bumps. Beside each hair sits an **oil gland** that keeps hair and skin soft. Three million **sweat glands**, coiled tubes, give out water with a little salt. And in mammals there is one more kind of skin gland, from which they have their name: the **mammary glands**, which make milk."),
    SEC("The brain keeps watch",
        "Deep in the brain there is a place that measures how warm the blood is. Nerves from the skin tell it what it is like outside. If the blood gets **warmer** than 37 °C, orders go out: open the vessels of the skin, sweat! If it gets **colder**: close the vessels, shiver! When 37 °C is reached, the orders stop. Such a loop, in which each change calls up what undoes it, is called **negative feedback**. An air conditioner works in the same way. Why just 37 °C? There our enzymes are fast, and still safe from losing their shape. In a **fever** the brain sets the goal higher for some days, because many germs don't like that.",
        figure=LOOP),
    SEC("Cooling with water",
        "Water needs heat to dry, about 2400 joules for each gram. It takes this from the skin. That is the whole secret of **sweat**. It isn't cold when it comes out, it is as warm as you are. In air below about 30 °C a person who sits still hardly needs it: opening the vessels is enough. But if the air is warmer than the skin, heat comes **in** from outside, and sweat is the only way left. When you run, it can be a litre an hour. This has to be drunk again, with a little salt. A pinch of salt and some sugar in lemon water does very well.",
        figure=BAL),
    SEC("When it goes wrong",
        "In damp air sweat can't dry. It only runs off and cools nothing. So 35 °C in humid Chennai is harder to bear than 42 °C in dry Jaisalmer. If somebody works there in the sun, the body gets warmer and warmer: first cramps, headache, dizziness, and then the skin may get dry and hot, and the mind confused. This is **heat stroke**, and it can kill. Bring the person into the shade, take off heavy clothes, pour water over the skin, **fan**, and call 112. In the cold it is the other way round: who gets wet and sits in the wind loses heat faster than shivering can make it.",
        figure=HOTCOLD)],
  points=["Outer skin: dead cells that protect. Inner skin: vessels, nerves, hairs, glands. Below: fat.",
          "The brain measures the blood and holds it at 37 °C: a loop with negative feedback.",
          "Too warm: vessels wide, sweat. Too cold: vessels narrow, hairs up, shivering.",
          "Each gram of sweat that dries takes about 2400 J with it.",
          "Damp air stops sweat from drying, and this is how heat becomes dangerous."],
  eqs=[("\\text{heat taken away} = \\text{grams of sweat that dry} \\times 2400\\,\\mathrm{J}", ""),
       ("\\text{heat made} = \\text{heat through the skin} + \\text{heat taken by sweat}", "then the body stays at 37 °C")],
  mis=[(COOLSWEAT, "It is as warm as the skin. It cools because it takes heat with it when it dries. That is why wiping it off or wrapping up helps little."),
       (WRAP, "A blanket makes no heat at all. It only slows down the loss of the heat that you make yourself. Around a bottle of ice it keeps the ice cold."),
       (FEVER, "It is under control, but the goal is set higher. That is why you shiver at first, although you are already warm. Above about 40 °C, or if it lasts, ask a doctor.")],
  worked=[
    WX("How much sweat for a run?", "Ishaan runs at 30 °C and makes 600 W of heat. Through the skin 56 W get out. The rest must go with sweat, and a gram takes 2400 J with it. How much does he sweat in an hour?",
       [STEP("plan", "First: what is left for the sweat? Then joules in an hour, and then grams."),
        STEP("solve", "$600 - 56 = 544$ W, so 544 J each second."),
        STEP("solve", "In an hour: $544 \\times 3600 \\approx 1\\,958\\,000$ J."),
        STEP("solve", "$1\\,958\\,000 \\div 2400 \\approx 816$ g."),
        STEP("check", "About 0.8 L. On the graph you find the same at 30 °C on the line for running. That is four glasses to drink, for each hour.")],
       "about 816 g, or 0.8 L an hour", figure=BAL,
       your_turn=(1, N(1, "o4", "Fatima sits at 40 °C. Her sweat has to take away 160 J each second. How many grams of sweat must dry in an hour?", 240, "g", "160*3600/2400",
           ["How many joules are that in an hour?", "$160 \\times 3600 = 576\\,000$ J.", "A gram takes 2400 J.", "$576\\,000 \\div 2400$."], "$576\\,000 \\div 2400 = 240$ g."))),
    WX("Why a small child cools faster", "Model a child as a cube with an edge of 20 cm, and an adult as one of 40 cm. Work out surface and volume of both, and the surface for each litre. Who loses heat faster?",
       [STEP("plan", "Surface = 6 × edge², volume = edge³. Then divide."),
        STEP("solve", "Child: $6 \\times 400 = 2400$ cm², and $8000$ cm³ = 8 L. That is 300 cm² for each litre."),
        STEP("solve", "Adult: $6 \\times 1600 = 9600$ cm², and $64\\,000$ cm³ = 64 L. That is 150 cm² for each litre."),
        STEP("check", "The child has twice as much surface for each litre. So it cools faster in the cold, and heats up faster in a closed car in the sun. Never leave a child in one.")],
       "the child: 300 against 150 cm² for each litre"),
    WX("Damp or dry?", "In Jaisalmer it is 42 °C and dry, and at most 570 W can go off with sweat. In Chennai it is 35 °C and very damp, and at most 70 W can. A woman walks and makes 250 W. Through her skin come in 110 W in Jaisalmer and 14 W in Chennai. Where can she keep 37 °C?",
       [STEP("plan", "Add what has to go: heat made plus heat that comes in. Compare this with the most that sweat can do."),
        STEP("solve", "Jaisalmer: $250 + 110 = 360$ W have to go. Possible are 570 W. It works."),
        STEP("solve", "Chennai: $250 + 14 = 264$ W have to go. Possible are 70 W. 194 W stay in her body."),
        STEP("check", "So she gets warmer by about 3.3 °C an hour in the cooler town. Weather reports that give only the temperature leave out half of the danger.")],
       "only in Jaisalmer; in the damp heat of Chennai she must rest and cool down"),
    WX("The cut that doesn't hurt", "Cutting hair doesn't hurt, but pulling one out does. A burn that reaches only the outer skin heals without a scar, and a deep one doesn't. Explain both with the layers of the skin.",
       [STEP("plan", "Ask each time: which layer is hit, and what is in it?"),
        STEP("solve", "The hair above the skin is dead protein without nerves. Its root lies in the inner skin, among nerves."),
        STEP("solve", "New outer skin grows from its lowest cells. If these are still there, it heals as before."),
        STEP("solve", "If the inner skin is destroyed too, scar tissue fills the gap, without hairs or glands."),
        STEP("check", "So it fits that a scar on the head stays bald and can't sweat.")],
       "nerves and roots lie in the inner skin; only the outer skin renews itself fully", figure=SKIN)],
  problems=[
    # ---- Day 1: the layers ----
    D(1, LABEL(1, "o1", "Skin, cut from the side. Name the five parts.", L_SKIN, PK_,
      ["Which part is red and full of blood?", "The blood vessel.", "Which blue coil ends at the surface?", "The sweat gland. The small yellow bag at the hair makes oil."], "Blood vessel, sweat gland, hair, oil gland and fat.", extra=["nail"])),
    D(1, C(1, "o1", "What is the **outer skin** mainly for?", [("It makes sweat", "The glands for this lie deeper."), ("It feels warmth and pain", "The nerves lie in the inner skin."), ("*It keeps germs out and water in", "Yes."), ("It stores fat", "This lies at the very bottom.")],
      ["What is it made of at the top?", "Of dead, hard cells.", "What can such a layer do?", "Protect."], "It is a wall of dead cells against germs, rubbing and drying out.")),
    D(1, C(2, "o1", "Why doesn't it hurt to cut your **nails**?", [("The scissors are faster than the nerves", "No scissors are that fast."), ("*They are dead protein without nerves", "Yes."), ("They are made of bone", "They are made of the same stuff as hair."), ("The brain doesn't listen to the fingers", "Fingertips are among the most sensitive places.")],
      ["What is a nail made of?", "Of hard protein, like hair.", "Are there living cells or nerves in it?", "Only at its root."], "Only the root in the skin is alive.")),
    D(1, S(1, "o1", "Gauri makes notes. Which line is wrong?", ["New cells are made at the bottom of the outer skin.", "Blood vessels lie in the inner skin.", "The oil gland gives out salty water.", "Fat keeps warmth in."], 2, "Salty water comes from the sweat gland. The oil gland gives out oil that keeps hair and skin soft.",
      ["Which two glands are there in the skin?", "For sweat and for oil.", "What does each give out?", "Salty water, and oil."], "Line 3: the oil gland gives out oil.")),
    D(1, N(2, "o4", "1 cm² of skin has about 180 sweat glands. An adult has 1.7 m² of skin. How many **million** glands are that? (1 m² = 10,000 cm²)", 3.06, "", "180*17000/1e6",
      ["How many cm² are 1.7 m²?", "$17\\,000$.", "$17\\,000 \\times 180$.", "$3\\,060\\,000$."], "$17\\,000 \\times 180 \\approx 3.1$ million.", tol=0.03)),
    D(1, N(3, "o4", "Each day about 500 million dead skin cells fall off, each with a mass of 0.3 billionths of a gram… in a year this is 55 g. A family of four lives in a flat. How many **grams** of skin fall off in the flat in 8 weeks? Round to a whole number.", 34, "g", "4*55*8/52",
      ["How much falls off one person in a week?", "$55 \\div 52 \\approx 1.06$ g.", "Times 8 weeks and 4 people.", "$1.06 \\times 8 \\times 4$."], "$4 \\times 55 \\times 8 \\div 52 \\approx 34$ g. A good part of house dust is skin, and mites live on it.", tol=0.03)),
    D(1, X(3, "o1", "A man has bad burns over half of his body. The doctors are worried about two things above all: that he loses too much water, and that he gets infections. Explain both from the structure of the skin. Why do they cover the wounds with skin from his own leg?",
      "The outer skin with its dead, hard cells is waterproof and a wall against germs. Where it is burned away, water from the tissue below evaporates all the time, and with it salts and heat. So he has to get a lot of fluid, and a warm room. At the same time bacteria can get in directly, and the damp, warm wound is a good place for them. That is why everything there has to be sterile. If the burn is deep, the cells that make new outer skin are gone, and so are hair roots and glands, from which it could grow again. Then it can only close slowly from the edges, with a scar. Skin from his leg brings such living cells with it. Only a thin layer is taken, so that the leg heals again from what is left. It must be his own, because his defence would attack the skin of another person.",
      ["The outer skin keeps water in.", "It keeps germs out.", "In a deep burn the cells that renew it are gone.", "His own skin brings living cells and isn't attacked."],
      ["What does the dead layer keep in, and what out?", "Water in, germs out.", "From where does new outer skin grow?", "From its lowest cells. And if these are gone?"],
      "Without the outer skin water gets out and germs get in. In a deep burn the cells that renew it are gone, and thin skin from his leg brings them back."), ch=True),
    # ---- Day 2: heat and cold ----
    D(2, F(C(1, "o2", "What do the blood vessels of the skin do in the **cold**?", [("They get wider", "This is for the heat."), ("*They get narrower", "Yes: so less heat gets lost."), ("They stop working for ever", "They open again in the warmth."), ("They move deeper into the body", "They stay where they are.")],
      ["Compare the two pictures.", "In which one is the loop thin?", "On the right.", "What is the good of it?"], "They get narrow, so less warm blood comes near the cold air. The skin turns pale."), figure=HOTCOLD)),
    D(2, F(C(2, "o2", "What makes the loop in the picture a **negative feedback**?", [("It makes the body cold", "It works in both directions."), ("It gives the person bad feelings", "“Negative” isn't meant like this."), ("*Each change calls up what undoes it", "Yes."), ("It can only switch things off", "It switches sweat and shivering on as well.")],
      ["What happens if it gets too warm?", "Sweat and wide vessels.", "What does this do to the warmth?", "It falls. So is the change made larger or smaller?"], "Too warm calls up cooling, and too cold calls up warming."), figure=LOOP)),
    D(2, C(2, "o2", "You come out of the pool on a warm, windy day and **shiver**. Why does it stop as soon as you are dry?", [("The water was colder than the air", "Even warm water would do it."), ("*The drying water takes heat with it", "Yes, and the wind makes it faster."), ("Water closes the pores of the skin", "Sweat would still come out."), ("The towel makes warmth", "It only takes the water away.", WRAP)],
      ["What happens to the water on your skin?", "It dries.", "What does it need for this?", "Heat. From where does it take it?"], "Drying water takes heat from your skin, whether it is sweat or pool water.")),
    D(2, O(1, "o2", "You run upstairs in the heat. Put the steps in order.", ["The muscles make more heat", "The blood gets a little warmer", "The brain notices it", "Glands give out sweat, and the vessels get wide", "The sweat dries and takes heat away", "The blood is at 37 °C again"],
      ["Where does the heat come from?", "From the muscles.", "Who notices that the blood is too warm?", "The brain. What does it order?"], "Muscles, blood, brain, sweat and vessels, drying, 37 °C.")),
    D(2, N(2, "o4", "On a hot day a worker loses 3.5 L of sweat. Each litre holds 2.4 g of salt. How many **grams** of salt does he lose?", 8.4, "g", "3.5*2.4",
      ["How much is in one litre?", "2.4 g.", "$3.5 \\times 2.4$.", "8.4."], "$3.5 \\times 2.4 = 8.4$ g, about one and a half teaspoons. Who drinks only pure water then gets cramps.")),
    D(2, C(3, "o2", "At the beginning of a fever you **shiver** with cold, although your temperature is already 38 °C. How does this fit?", [("The thermometer is wrong at the beginning", "It is right."), ("*The brain has set its goal higher, to 39 °C", "Yes."), ("The blood has become thinner", "It is the same blood."), ("The body can't control anything any more", "It controls very well, to a new goal.", FEVER)],
      ["When do you shiver?", "When the blood is colder than the goal.", "What must the goal be if 38 °C is too cold?", "Higher than 38 °C."], "The goal has been moved up. When it goes down again, you sweat.")),
    D(2, X(3, "o3", "Two traffic policemen do their duty on the same road: one in Delhi in May, 42 °C and dry, and the other in Mumbai in June, 34 °C and very damp. Who is in greater danger, and what would you order for both of them?",
      "In Delhi the air is hotter than the skin, so heat even comes in from outside. But the air is dry, and sweat dries fast. As long as he drinks enough, he can get rid of his heat. He hardly notices how much he sweats, because it dries at once, and so his danger is that he drinks too little. In Mumbai it is eight degrees cooler, but sweat can't dry in the damp air. It runs down and cools hardly at all. So his body can get warmer and warmer although he is dripping wet, and this can end in heat stroke. I think the man in Mumbai is in greater danger if he has to move a lot, and the one in Delhi if he has no water. For both I would order: shifts of one hour, a shady place, a light, loose uniform and a hat, water with a little salt and sugar every twenty minutes even without thirst, and for Mumbai a fan. And each should know the signs: headache, dizziness, confusion.",
      ["Delhi: heat comes in, but sweat dries.", "Delhi: danger of drinking too little.", "Mumbai: sweat can't dry, so the body heats up.", "Shade, short shifts, water with salt, fan, know the signs."],
      ["What does sweat need to cool?", "It has to dry.", "Where can it do this?", "In Delhi. And what does each of them have to watch out for?"],
      "In Mumbai sweat can't dry, and so he heats up. In Delhi it dries, but he has to drink very much. Both need shade, short shifts, water with salt, and somebody who knows the signs."), ch=True),
    # ---- Day 3: the model ----
    MODEL(N(1, "o4", "Somebody sits in air of 40 °C with 40% damp. How many **grams** of sweat in an hour does the model show?", 239, "g", "239",
      ["Set the three sliders.", "Read the sweat.", "It is the middle number.", "239."], "About 239 g, a large glass of water.", tol=0.03)),
    MODEL(C(2, "o2", "Somebody sits at 20 °C, and then it gets **8 °C**. What does the model switch on?", [("Sweat and wide vessels", "This is for the heat."), ("*Narrow vessels and shivering", "Yes."), ("Only the fat under the skin", "It is always there."), ("Nothing at all", "Look at the picture of the skin.")],
      ["Move the temperature to 8 °C.", "Look at the vessel and the hair.", "Read the line below.", "81 W from shivering."], "Narrow vessels, hairs up, and 81 W from shivering.")),
    D(3, F(C(2, "o4", "From the graph: at about which temperature does a person who is **walking** begin to sweat?", [("At 0 °C", "This is somebody who runs."), ("*At about 16 °C", "Yes."), ("At about 29 °C", "This is somebody who sits."), ("Only at 37 °C", "Long before that.")],
      ["Find the line for walking.", "Where does it leave the bottom?", "Go down to the axis.", "Between 10 and 20."], "At about 16 °C. Moving makes three times as much heat as sitting."), figure=BAL)),
    D(3, N(2, "o4", "Of 396 g of sweat in an hour only 158 g can dry, because the air is damp. What share **runs off** without any use, in per cent?", 60, "%", "(396-158)/396*100",
      ["How much runs off?", "$396 - 158 = 238$ g.", "$238 \\div 396$.", "60%."], "$238 \\div 396 = 60\\%$. It is lost for cooling, but has to be drunk again all the same.", tol=0.02)),
    D(3, K(2, "o2", "You sit still while the air is slowly warmed from 10 °C to 45 °C. Which graph shows your **body temperature**, in dry air?", "body temperature (up) against temperature of the air (across)", ["flat", "rising-line", "rising-curve-up", "falling-line"], "flat",
      "Yes: that is what all the effort is for.", {"rising-line": "This would be a lizard, or a steak.", "rising-curve-up": "In dry air the sweat can keep up.", "falling-line": "Nothing makes it fall."},
      ["What does the brain hold?", "37 °C.", "What changes instead?", "Vessels and sweat. So the temperature of the blood …"], "Flat at 37 °C, while sweat and blood vessels change all the time.")),
    D(3, C(3, "o3", "Set walking, 35 °C, and raise the **damp** from 40% to 85%. What happens, and why?", [("The person sweats less, because the air is wet already", "The glands give out just as much."), ("*The same sweat comes, but it can't dry, and the body gets warmer", "Yes: by 2.7 °C an hour."), ("The body cools down, because damp air is cooler", "Look at the third number."), ("Nothing, only the temperature of the air matters", "Look again.")],
      ["Watch the sweat.", "It stays the same.", "And the temperature of the body?", "It rises. What is different about the sweat?"], "As much sweat, but it runs off instead of drying. So the heat stays in.")),
    D(3, X(3, "o4", "Use the model to find out at which temperature of the air somebody who **runs** still holds 37 °C, with 40% damp and with 80% damp. Then write a rule for a school sports day in May.",
      "With 40% damp the runner holds 37 °C up to about 28 °C. Above that the third number says that the body gets warmer. With 80% damp it already begins at about 23 °C. So for running, 30 °C is already a lot, and damp makes it much worse. Somebody who sits is still fine at 40 °C. Long runs are the dangerous thing, because the muscles make 600 W, and only a few minutes of it are harmless. My rule for the sports day: begin at six in the morning and stop at nine. No run longer than a few minutes above 30 °C, and none at all if it is hot and damp. Shade and water for everybody, a break after each event, and nobody has to run who doesn't feel well. There should be a place with a fan and wet cloths, and a teacher who knows the signs of heat stroke.",
      ["40% damp: up to about 28 °C.", "80% damp: only up to about 23 °C.", "Long runs make most heat.", "Early in the morning, short events, shade, water."],
      ["Set running and 40%, and raise the temperature.", "From where on does the body get warmer?", "A little below 30 °C. And with 80%?", "About 23 °C. What does this mean for a day in May?"],
      "Up to about 28 °C with 40% and about 23 °C with 80% damp. So run early, only for a short time, with shade and water, and not at all in damp heat."), ch=True, usesModel=True),
    # ---- Day 4: your own results ----
    D(4, DATA(2, "o3", "Use your own table. By how many degrees did the **wet** cloth cool the thermometer on average, over your four tries?", "mean", 0, 1, 6.5, "°C",
      ["Add up the four numbers.", "Divide by 4.", "Check: it lies between the smallest and the largest.", "About {value} °C."], "About {value} °C below the air.", tol=0.03)),
    D(4, C(3, "o3", "The **dry** cloth didn't cool the thermometer at all. What does this show?", [("The thermometer was broken", "With the wet cloth it worked."), ("Cloth keeps things warm, so it heats up", "It makes no heat.", WRAP), ("*It is the drying water that cools", "Yes: it is the control."), ("Dry air is warmer than damp air", "Both hung in the same air.")],
      ["What is the same in both tries?", "The cloth, the air and the fan.", "What is different?", "The water. So what does the cooling?"], "Cloth and wind alone do nothing to a thermometer. Only drying water takes heat away.")),
    TOOL(C(2, "o3", "You hang up the wet thermometer. When do you **read** it?", [("At once, before it changes", "Then it hasn't begun to cool."), ("After exactly ten seconds", "It is still falling then."), ("*When it has stopped falling for a minute", "Yes."), ("The next morning, when all is dry", "Then it shows the air again.")],
      ["What does the thermometer do at first?", "It falls.", "Does it go on falling for ever?", "No, it comes to rest. So when is the reading worth something?"], "When it stands still, as much heat comes in as is taken out.")),
    D(4, E(2, "o4", "A dog has about 0.8 m² of skin, and a mouse 0.008 m². Estimate how many **times** as much surface an elephant with 20 m² has as the mouse.", 2500, "", 1.4, ["Divide the elephant by the mouse.", "$20 \\div 0.008$.", "$20\\,000 \\div 8$.", "2500."], "$20 \\div 0.008 = 2500$ times. But it has 200,000 times as much mass. So an elephant has trouble getting rid of heat, and uses its ears for it.")),
    D(4, M("Four people stand in different places. The numbers are watts.",
      [C(2, "o4", "Who of them is getting **warmer**?", [("Asha", "$90 + 0 = 90$: just balanced."), ("Babu", "$-20 + 120 = 100$: balanced."), ("*Chitra", "Yes: 260 are made, and only $20 + 150 = 170$ go."), ("Dorje", "He loses more than he makes.")],
         ["For each: what goes out in all?", "Skin plus sweat.", "Compare it with what is made.", "Where is less going out than is made?"], "Chitra: 260 W made, 170 W out. 90 W stay in her body."),
       N(2, "o4", "By how many **watts** must Dorje's shivering add to his heat?", 70, "W", "150-80",
         ["How much does he lose?", "150 W.", "How much does he make?", "80 W. The difference has to come from shivering."], "$150 - 80 = 70$ W.")],
      table=TABLE(["", "Heat made, W", "Out through the skin, W", "Out with sweat, W"], [["Asha", "90", "90", "0"], ["Babu", "100", "−20", "120"], ["Chitra", "260", "20", "150"], ["Dorje", "80", "150", "0"]]))),
    D(4, C(1, "o1", "Which glands give mammals their **name**?", [("The sweat glands", "Not all mammals have many of them."), ("The oil glands", "They only keep the fur soft."), ("*The mammary glands", "Yes: they make milk."), ("The salivary glands", "These belong to the mouth.")],
      ["What do all mammals give their young?", "Milk.", "Where does it come from?", "From glands in the skin."], "The mammary glands. They are glands of the skin too.")),
    D(4, X(3, "o3", "In many old houses in North India wet mats of khus grass hang in the windows in summer, and people sleep under a fan. Explain both with what you have learned. Why doesn't the mat help during the monsoon, while the fan still does a little?",
      "The hot, dry wind blows through the wet mat. The water in it dries and takes the heat for this out of the air. So the air that comes into the room is cooler, often by ten degrees. It is the same thing that sweat does on the skin. The fan makes no cold at all, and a thermometer in front of it shows the same as before. But it blows away the damp air that lies close to your skin and brings drier air, so your sweat dries faster. In the monsoon the air is already full of water. Then hardly anything can dry from the mat, and the room only gets damper, which even makes things worse. The fan still helps a little, because right at the skin the air is even damper than in the room, and some sweat can still dry. But if the air is hotter than the skin and very damp, a fan brings more heat than it takes away.",
      ["Mat: drying water takes heat out of the air.", "Fan: it makes no cold, but sweat dries faster.", "Monsoon: the air is full, so nothing dries.", "Fan: it still removes the dampest air at the skin."],
      ["What happens to the water in the mat?", "It dries.", "From where does it take the heat?", "From the air. And what happens if the air is already full of water?"],
      "Water drying from the mat cools the air, and the fan lets sweat dry faster. In the monsoon the air is full of water: the mat does nothing, and the fan only moves the damp air away from your skin."), ch=True)],
  exit=[
    C(1, "o1", "In which layer do the **blood vessels** of the skin lie?", [("In the outer skin", "It has none: a graze on top doesn't bleed."), ("*In the inner skin", "Yes."), ("Only in the nails", "Nails have none."), ("In the hairs", "Hairs are dead above the root.")],
      ["Does a very slight scratch bleed?", "No.", "So are there vessels at the top?", "No, they lie deeper."], "In the inner skin."),
    C(2, "o2", "You are **too warm**. What does the skin do?", [("The vessels get narrow and the hairs stand up", "This is for the cold."), ("*The vessels get wide and sweat comes out", "Yes."), ("The muscles shiver", "This would make even more heat."), ("The fat melts and flows away", "It stays where it is.")],
      ["Should more or less warm blood get to the skin?", "More.", "And what else takes heat away?", "Sweat."], "Wide vessels and sweat."),
    C(2, "o3", "Why does sweat cool?", [("It comes out ice-cold", "It is as warm as you are.", COOLSWEAT), ("*It takes heat with it when it dries", "Yes."), ("It closes the skin against the sun", "It doesn't."), ("It contains salt, and salt is cold", "Salt has no temperature of its own.")],
      ["Is sweat cold?", "No.", "What happens to it on the skin?", "It dries. What does it need for that?"], "Drying needs heat, and this comes from the skin."),
    N(2, "o4", "50 g of sweat dry on the skin. Each gram takes 2400 J with it. How many **kilojoules** are that?", 120, "kJ", "50*2400/1000",
      ["$50 \\times 2400$.", "$120\\,000$ J.", "1 kJ = 1000 J.", "120."], "$50 \\times 2400 = 120\\,000$ J = 120 kJ."),
    X(2, "o3", "Explain why 34 °C in damp air can be more dangerous than 42 °C in dry air.",
      "If the air is warmer than about 34 °C, the body can lose its heat only with sweat. But sweat cools only when it dries. In dry air at 42 °C it dries quickly and takes much heat with it, if one drinks enough. In damp air there is already so much water that hardly any sweat can dry. It runs off and cools nothing. So the heat that the body makes stays inside, and its temperature rises.",
      ["Near 34 °C only sweat can still take heat away.", "Sweat cools only if it dries.", "In damp air it can't dry.", "So the heat stays in the body."],
      ["How can the body lose heat if the air is as warm as the skin?", "Only with sweat.", "What does sweat need?", "Dry air. What happens without it?"],
      "Only sweat can cool then, and in damp air it can't dry. So the body keeps its heat.")],
  prediction=PRED("air", "Somebody sits quietly in a room at **20 °C**, in light clothes. The body makes 75 W of heat, and 9 W more by shivering a little. All of it gets out through the skin. **No sweat** is needed. Now the room is heated to **40 °C**, and the air stays dry.",
      "239 g in an hour, a large glass of water, only for sitting still! At 20 °C the heat simply flowed out. At 40 °C the air is hotter than the skin, so 84 W even come in from outside. Now everything has to go with the sweat. Notice that the blood vessels did the work alone up to nearly 30 °C. Then let the person run, and then make the air damp.",
      "On the left is the skin with a blood vessel, a sweat gland and a hair. On the right is the sweat against the temperature of the air, with thin lines for the other kinds of work.",
      frm=20, to=40, set={"work": 0, "damp": 40}, question="At 20 °C it was 0 g. How many grams of sweat does somebody need in an hour at 40 °C, only for sitting?", caption="From 20 °C to 40 °C while sitting, with 40% damp."),
  inv=INV("How much does a wet cloth cool a thermometer?",
      "Try: 1 to 4 (and the cloth: wet or dry)", "How far the thermometer falls below the air, in °C",
      ["The same thermometer, and the same piece of cloth", "The same place, out of the sun, with the same fan", "Water that has stood in the room for an hour"],
      ["Let a glass of water stand in the room until it is as warm as the air.", "Hang up a thermometer out of the sun, and read the temperature of the air.", "Wrap a piece of **dry** cotton cloth round its bulb. Let a fan blow on it from one metre away.", "Wait until it stands still, and read it. This is your control.", "Now wet the cloth with the water from the glass, and hang it up at the same place.", "Watch how it falls. Wait until it has stood still for a minute, and read it.", "Write down the difference from the air.", "Do this four times with freshly wetted cloth, and once in the bathroom after a hot shower."],
      "Keep the fan and all plugs away from water. Use a thermometer without mercury, and let it hang so that it can't fall.",
      [("Try", ""), ("Cooler than the air", "°C")],
      "By how many degrees did it fall? Did the dry cloth do anything? What was different in the damp bathroom, and why? The water was as warm as the air: where did the cold come from?"),
  sample=[[1, 6.5], [2, 7], [3, 6], [4, 6.5]],
  vocab=[("Epidermis", "The outer skin, mostly dead cells."), ("Dermis", "The inner skin with vessels, nerves and glands."), ("Sweat gland", "A coiled tube that gives out salty water."), ("Sebaceous gland", "The oil gland at a hair."),
         ("Homeostasis", "Keeping the inside of the body the same."), ("Negative feedback", "Each change calls up what undoes it."), ("Vasodilation", "The vessels of the skin get wide."), ("Vasoconstriction", "The vessels of the skin get narrow.")],
  judge=J("On a winter night in the hills two friends sit in a cold hut.",
      "Arnav: “Let's drink some rum. It warms you up at once.”",
      "Tenzin: “It only makes you feel warm. Really you lose more heat.”",
      "b", "Tenzin is right. Alcohol opens the blood vessels of the skin. Warm blood rushes to the surface, where the sensors for warmth are, and so you feel warm. But from there the heat goes straight into the cold air, and the inside of the body cools down. On top of this, drunken people shiver less and fall asleep outdoors. A hot drink, dry clothes and moving about really help.", mis=WRAP),
  puzzle=("In 1774 Charles Blagden, a doctor, went into a room that was heated to more than 100 °C. He stayed in it for about a quarter of an hour. Beside him lay a raw steak, which was well done at the end. He also put two equal pots of water into the heat. On one of them he poured a thin layer of oil. After an hour and a half the water without oil was hot, but it didn't boil, and it never would have. The water under the oil was boiling hard. What did the two pots show him, and what had they to do with the steak and with himself?",
      "The open water could dry, and drying takes heat away. The more the room heated it, the faster it dried, until as much heat went out as came in. So it stayed far below boiling. Under the oil nothing could dry, and so the water got as hot as the room allowed. Blagden understood that he himself was like the open pot: sweat dried on his skin and kept him cool. The steak had some water of its own and dried out on the surface, but it had no glands that brought new water, and no blood that carried the heat to the skin. He also noticed that it got much harder to bear when the air was made damp with steam. And when he blew on the thermometer, it fell, but when he blew on his fingers, they burned: each puff drove the thin layer of cooler air away from them. Please don't repeat this: above about 50 °C it is dangerous even for healthy people."),
  toolkit=("Reading instruments", "A thermometer shows its **own** temperature, and not that of the air. It takes a while until both are the same. So wait until the reading stands still. Keep it out of the sun, or it shows how warm sunshine makes glass. Don't touch the bulb, and don't breathe on it. And take the temperature of the air just before **and** just after each try: if the room got warmer by one degree in between, this degree would otherwise be in your result."))

set_topics(X9, {"o1": "bio.skin", "o2": "bio.body-temperature", "o3": "bio.body-temperature", "o4": "bio.body-temperature"})
