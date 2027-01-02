"""Grade 9 Biology, X1 Seeds and germination (ICSE 9, Seeds; IGCSE 16.3; CBSE Class 6).
Two concepts: what is inside a seed of bean and of maize; what a seed needs to sprout, and how it comes up.
Facts: a bean keeps its food in two seed leaves, a grain of maize in the endosperm, and its outer skin is the wall of the fruit; bean comes up with its seed
leaves (epigeal), gram, pea and maize leave them in the soil (hypogeal); a date seed from Masada, about 2000 years old, sprouted in 2005.
Written from ICSE's and Cambridge's syllabuses; no textbook was used."""
from lib import *
from draw import P, ar, box, circ, dim, dot, gl, ic, ln, set_topics, sw, tx
from bio import *

SOIL = "A seed needs soil to sprout."
SUN = "A seed needs light to sprout."
DEAD = "A dry seed is dead, and water brings it to life."
COAT, COATE, MEAT, MEATE = '#a8663f', '#6b3d22', '#f3e3bd', '#b08a4a'

# ---------- pictures ----------
def bean_out(x, y, k=1.0):
    a = dict(x=x, y=y, k=k)
    return [blob(turn([(-34, 4), (-28, 24), (-6, 33), (20, 28), (35, 10), (34, -12), (20, -25), (6, -20), (-4, -13), (-20, -14), (-32, -8)], x, y, 0, k), COAT, COATE, 2), blob(oval(x + 1 * k, y - 15 * k, 8 * k, 3 * k, 12, 8), '#f4f0e4', COATE, 1.4), dot(x + 12 * k, y - 20 * k, 5, 1.6)]
def bean_cut(x, y, k=1.0):
    it = [blob(turn([(-38, 4), (-31, 27), (-7, 37), (22, 32), (39, 11), (38, -14), (22, -29), (6, -24), (-4, -16), (-22, -17), (-36, -9)], x, y, 0, k), COAT, COATE, 2)]
    it += [blob(turn([(-33, 4), (-27, 23), (-6, 32), (20, 27), (34, 10), (33, -12), (21, -24), (8, -19), (-3, -11), (-20, -12), (-31, -6)], x, y, 0, k), MEAT, MEATE, 1.8)]
    it += [blob(turn([(0, -9), (9, -14), (19, -13), (26, -4), (22, -2), (15, -7), (7, -6)], x, y, 0, k), '#f7f4e6', '#7f8f4a', 1.6), blob(turn([(0, -9), (-7, -3), (-14, 7), (-21, 11), (-14, 1), (-8, -7)], x, y, 0, k), '#bcd99a', '#5f8f3a', 1.5), blob(turn([(-4, -6), (-5, 4), (-9, 13), (-1, 6), (0, -5)], x, y, 0, k), '#bcd99a', '#5f8f3a', 1.5)]
    return it
def maize_cut(x, y, k=1.0):
    it = [blob(turn([(-26, 40), (-10, 46), (10, 46), (26, 40), (30, 16), (24, -16), (10, -40), (-10, -40), (-24, -16), (-30, 16)], x, y, 0, k), '#e0a93a', '#8a6508', 2.2), blob(turn([(-22, 36), (-9, 41), (9, 41), (22, 36), (25, 15), (20, -14), (9, -34), (-9, -34), (-20, -14), (-25, 15)], x, y, 0, k), '#fbeebb', '#c9a23a', 1.4)]
    it += [blob(turn([(2, 12), (12, 14), (19, 4), (18, -14), (8, -31), (-2, -32), (-4, -14), (-2, 4)], x, y, 0, k), '#f3dcae', '#a8803f', 1.6), blob(turn([(6, 6), (11, 7), (13, -2), (10, -8), (6, -6)], x, y, 0, k), '#bcd99a', '#5f8f3a', 1.5), blob(turn([(6, -12), (10, -12), (10, -24), (6, -28), (3, -22)], x, y, 0, k), '#f7f4e6', '#7f8f4a', 1.5)]
    return it
INSIDE = P(190, [*bean_out(44, 110, .9), tx('outside', 44, 62), *bean_cut(128, 108, 1.2), tx('BEAN', 86, 172, 1), ln([[146, 90], [162, 62]], 4, 1.2), tx('young root', 168, 46), ln([[112, 116], [104, 74]], 4, 1.2), tx('first leaves', 104, 30), ln([[126, 136], [158, 158]], 4, 1.2), tx('seed leaf: food', 176, 156, 2, 'start')]
           + [*maize_cut(244, 92, 1.06), tx('MAIZE', 306, 172, 1), ln([[232, 118], [290, 130]], 4, 1.2), tx('food', 306, 130, 2), ln([[262, 97], [290, 92]], 4, 1.2), tx('one seed', 312, 96), tx('leaf', 312, 82), ln([[252, 70], [284, 52]], 4, 1.2), tx('root', 304, 46)],
           "A bean from outside and cut in half, and a grain of maize cut in half. In the bean two thick seed leaves hold the food, and between them lie the young root and the first leaves. In maize the food fills most of the grain, and the small plant with its single seed leaf lies at one side.", W=348)
L_BEAN = P(176, [*bean_cut(160, 88, 2.1)], "Half a bean with four things to name.", W=330)
PB = [('seed coat', (38, 150), (84, 104), 'the brown skin', 'It keeps the inside from drying out and from germs.', ['testa', 'skin', 'coat']), ('cotyledon', (276, 146), (200, 124), 'the large pale part', 'It is packed with starch and protein.', ['seed leaf', 'cotyledons', 'food store']), ('radicle', (282, 52), (205, 70), 'the small white peg', 'It comes out first, and grows down.', ['young root', 'root']), ('plumule', (48, 40), (126, 102), 'the two tiny green leaves', 'It becomes the stem with its leaves.', ['young shoot', 'shoot', 'first leaves'])]
def roots(x, y, n=4, L=34, c='#c9a468'):
    return [L_([(x, y), (x + 1, y - L * .5), (x - 1, y - L)], c, 3)] + [L_([(x, y - 8 - 7 * i), (x + s * 9, y - 12 - 7 * i), (x + s * 15, y - 18 - 7 * i)], c, 1.6) for i in range(n - 1) for s in (-1, 1)]
def L_(pts, c, w): return blob(pts, None, c, w, open=True)
def leafpair(x, y, k=1.0): return [blob([(x, y), (x + s * 9 * k, y + 8 * k), (x + s * 22 * k, y + 6 * k), (x + s * 13 * k, y - 2 * k)], '#8cc870', '#3f7f32', 1.5) for s in (-1, 1)]
def ways():
    G = 74; it = [sw(4, 6, 340, G - 6, '#d9b98f')]
    for x, h, st in ((34, 0, 0), (74, 26, 1), (122, 62, 2)):
        it += roots(x, G - 12, 2 + st, 16 + 14 * st)
        if st == 0: it += bean_out(x, G - 8, .32)
        elif st == 1: it += [L_([(x, G - 12), (x, G + 12), (x + 6, G + 22), (x + 13, G + 12)], '#6fae4a', 4), blob(oval(x + 14, G + 6, 7, 10, 0, 9), MEAT, MEATE, 1.6)]
        else: it += [L_([(x, G - 12), (x, G + h)], '#6fae4a', 4), *[blob(oval(x + s * 10, G + 38, 10, 6, s * 14, 9), '#cfd99a', '#6f8f3a', 1.6) for s in (-1, 1)], *leafpair(x, G + h - 2, .95)]
    for x, h, st in ((214, 0, 0), (256, 30, 1), (308, 62, 2)):
        it += roots(x, G - 20, 2 + st, 14 + 12 * st); it += [blob(oval(x, G - 16, 9, 8, 0, 10, .05, 2), '#e8cf8f', '#8a6508', 1.6)]
        if st: it += [L_([(x, G - 12), (x + 1, G + h)], '#6fae4a', 4), *leafpair(x, G + h - 2, .6 if st == 1 else 1.0)]
    return P(172, it + [tx('BEAN', 78, 156, 1), tx('GRAM', 262, 156, 1), tx('seed leaves come up', 84, 14, 2), tx('seed leaves stay down', 262, 14, 2)], "Two ways of coming up, each in three steps. The bean pushes up in a hook and lifts its two seed leaves above the soil. In gram the seed leaves stay in the soil, and only the shoot comes up.", W=348)
WAYS = ways()
def tubes4():
    it = []
    for i, (w, a, b, n) in enumerate((('damp', 'warm', 'sprouts', 1), ('dry', 'warm', 'no', 0), ('no air', 'warm', 'no', 0), ('damp', 'fridge', 'no', 0))):
        x = 44 + 86 * i; it += [blob(oval(x + d, 60 + 3 * (d % 7 == 0), 6, 5, 0, 8), '#7fae4a', '#3f6f24', 1.3) for d in (-9, 3, 12)]
        it += [sw(x - 19, 42, 38, 14, '#dfe9f2' if i != 1 else '#f4f1ea')]
        if n: it += [L_([(x + d, 58), (x + d + 1, 48), (x + d - 1, 40)], '#c9a468', 2) for d in (-9, 3, 12)] + [L_([(x + d, 64), (x + d, 78), (x + d + 4, 84)], '#6fae4a', 2.6) for d in (-9, 3, 12)]
        if i == 2: it += [sw(x - 19, 42, 38, 62, '#bcdcf0'), sw(x - 19, 104, 38, 6, '#f0d080')] + [blob(oval(x + d, 50, 6, 5, 0, 8), '#7fae4a', '#3f6f24', 1.3) for d in (-9, 3, 12)]
        it += [ln([[x - 21, 126], [x - 21, 40], [x + 21, 40], [x + 21, 126]], 1, 2.2), tx(w, x, 24), tx(a, x, 9), tx('ABCD'[i], x, 136, 1)]
    return P(150, it, "Four tubes with moong seeds. A: damp and warm, the seeds sprout. B: dry and warm, nothing. C: under boiled water with a layer of oil, so without air, nothing. D: damp but in the fridge, nothing.", W=346)
NEEDS = tubes4()
MASS = PLOT((0, 14, "days", 2), (0, 400, "mg, without water", 100), [dict(line=[[0, 400], [1, 395], [2, 382], [3, 363], [4, 341], [5, 319], [6, 300], [7, 285], [8, 273], [9, 280], [10, 296], [11, 317], [12, 342], [13, 370], [14, 400]], c=1, w=3, smooth=True), dict(text="leaves turn green", at=[8.2, 222], c=3)], "The dry mass of a bean and its seedling against days. It falls from 400 milligrams to 273 on day 8, when the leaves turn green. Then it rises, and on day 14 it is 400 again.", w=340, h=220)

X1 = pack2("X1", year="bio-g9", sim="germinate", covers=["bio.seed-parts", "bio.germination"], prereq=["bio.fruits", "bio.osmosis"], focus="a tiny plant with its lunch box, and what wakes it up",
  outcomes=["I can name the parts of a bean and of a grain of maize, and say what each is for.",
            "I can say what a seed needs to sprout, and plan a fair test for it.",
            "I can put the steps of germination in order, and tell the two ways of coming up apart.",
            "I can explain why a seedling first gets lighter without its water, and work with numbers about it."],
  hook="Put a dry bean on the table. It doesn't move, doesn't breathe that you could notice, doesn't grow. You can leave it in a tin for five years, and nothing happens. Then you lay it on a wet cloth, and three days later something white pushes its way out. Was the bean alive in the tin? And how does it know that now is the time?",
  reveal="It was alive, but asleep. Inside sits a complete small plant with a root and two leaves, thinner than a thread, and beside it a store of food many times its own size. As long as it is dry, its enzymes can do nothing, and it uses hardly any food. Water wakes it. With water, air and warmth the enzymes start to work, turn starch into sugar, and the root comes out. The plant now lives on its packed lunch. It has to reach the light before the box is empty. This week you find out what is in the box, and how the race is won.",
  core="A seed is a young plant with food, in a coat. The **radicle** becomes the root, the **plumule** the shoot, and the food lies in one or two **cotyledons** (seed leaves) or in the **endosperm**. To sprout it needs **water, air and warmth**, but no soil, and mostly no light. First the root comes out, then the shoot. In the bean the cotyledons are lifted into the light (**epigeal**), in gram and maize they stay in the soil (**hypogeal**). Until its leaves are green, the plant lives on its store and gets **lighter** without its water.",
  chapter=[
    SEC("What is in the box",
        "Soak a bean overnight, pull off its brown **coat** and open it like a book. The two thick halves are **cotyledons**, seed leaves full of starch and protein. Between them lies the plant: a white peg, the **radicle**, and two tiny folded leaves, the **plumule**. On the outside you find a pale scar, where the bean hung in its pod, and beside it a pinhole that lets water in. A grain of **maize** is built in another way. It has only one cotyledon, thin as a shield. The food is the **endosperm**, which fills most of the grain. And its skin is two in one, the wall of the fruit grown together with the seed coat. So a grain of maize is really a whole fruit.",
        figure=INSIDE),
    SEC("Three things, no more",
        "**Water** swells the seed until the coat bursts, and lets the enzymes work. **Air** is needed, because the plant has to get energy out of its food. **Warmth** sets the speed: moong likes 30 °C, wheat 20 °C, and below 5 °C hardly anything happens. To show that each of the three is needed, you take one away at a time. In tube C the water was boiled, which drives out the air, and oil on top keeps it out. Soil isn't needed, a wet cloth will do. Most seeds don't ask for light either. A few small ones do, such as lettuce, because their store is too small for a long way up.",
        figure=NEEDS),
    SEC("The root goes first",
        "The seed drinks and gets half as large again. Then the **radicle** breaks through the coat and grows **down**, wherever it points at first. It holds the plant fast and brings more water. Only then does the shoot push up. It doesn't come with its tip in front, because the soil would scrape the tender leaves. The bean makes a **hook** and pulls the leaves after it. Maize wraps its leaves in a pointed sheath, like a spear. As soon as light falls on the shoot, the hook opens, and the leaves turn green."),
    SEC("Two ways up",
        "In the bean the piece of stem **below** the cotyledons gets long. So it lifts them out of the soil. They turn green for a while, shrink as they are emptied, and fall off. This is **epigeal** germination, “above the earth”. You see it in moong, tamarind, castor and cotton. In gram, pea, mango and maize the piece **above** the cotyledons grows. They stay below and empty themselves there. This is **hypogeal** germination, “under the earth”. It has one advantage: if a goat eats the shoot, a new one can come up from the store.",
        figure=WAYS),
    SEC("Lighter and lighter",
        "A seedling looks as if it were gaining. But most of this is water. If you dry it in an oven and weigh what is left, you find less than in the seed. A part of the food has become root and stem. The rest has been burned for energy and has gone into the air as carbon dioxide and water. In the curve the mass falls until about day 8. Then the leaves are green and begin to make food, and the line turns up. If a seed lies too deep, its store runs out before it reaches the light. So small seeds are sown shallow, and large ones may lie deeper.",
        figure=MASS)],
  points=["A seed holds a small plant and its food, inside a coat.",
          "Bean: two cotyledons with the food. Maize: one cotyledon, and the food in the endosperm.",
          "It needs water, air and warmth, and neither soil nor, in most cases, light.",
          "First the radicle, then the shoot. Epigeal: cotyledons come up. Hypogeal: they stay below.",
          "Without its water a seedling loses mass until its leaves are green."],
  eqs=[("\\text{share that sprouted} = \\frac{\\text{sprouted}}{\\text{sown}} \\times 100\\%", ""),
       ("\\text{food used} = \\text{new plant} + \\text{breathed out}", "In the model 60% becomes plant, and 40% is burned for energy.")],
  mis=[(SOIL, "A wet cloth or a plate is enough. Soil holds water and air, and it gives the root something to hold on to. Its minerals are needed only when the store is used up."),
       (SUN, "Most seeds sprout in the dark, under the soil. Light becomes important once the store runs out. A few tiny seeds, such as lettuce, do wait for light."),
       (DEAD, "It is alive, but it rests. It breathes very, very slowly. A seed that has really died, for example one that was boiled, never sprouts, however much water you give it.")],
  worked=[
    WX("Which condition is missing?", "Four dishes with 20 moong seeds each: A damp at 28 °C, 18 sprout. B dry at 28 °C, 0 sprout. C under boiled water with oil on top at 28 °C, 1 sprouts. D damp at 4 °C, 0 sprout. What does each of B, C and D show, and what is A for?",
       [STEP("plan", "Compare each dish with A, and say what is different."),
        STEP("solve", "B and A: only the water differs. So water is needed."),
        STEP("solve", "C and A: both have water and warmth, but C has hardly any air. So air is needed."),
        STEP("solve", "D and A: only the temperature differs. So warmth is needed."),
        STEP("check", "A is the control: it shows that the seeds are good, $18 \\div 20 = 90\\%$. Without A you might think that the seeds were dead. The single seed in C had found a little air.")],
       "B: water, C: air, D: warmth; A shows that the seeds are alive", figure=NEEDS),
    WX("Where has the food gone?", "A bean has 400 mg without its water: 360 mg of food and 40 mg of young plant. On day 8 there are 43 mg of food left, and the plant has 230 mg. How much food was used? How much of it became plant, and how much was breathed out?",
       [STEP("plan", "Food used = before − after. Then see what the plant has gained. The rest is gone."),
        STEP("solve", "Used: $360 - 43 = 317$ mg."),
        STEP("solve", "The plant gained $230 - 40 = 190$ mg."),
        STEP("solve", "Gone: $317 - 190 = 127$ mg, which is $127 \\div 317 = 40\\%$."),
        STEP("check", "The total fell from 400 to $43 + 230 = 273$ mg, and $400 - 273 = 127$. It fits.")],
       "317 mg used: 190 mg became plant, 127 mg were breathed out", figure=MASS,
       your_turn=(1, N(1, "o4", "A grain of maize has 290 mg without its water. After 6 days seed and seedling together have 218 mg. How many milligrams have been breathed out?", 72, "", "290-218",
           ["What was there before?", "290 mg.", "What is there now?", "$290 - 218 = 72$."], "$290 - 218 = 72$ mg."))),
    WX("How many seeds should she sow?", "Meena wants 180 bean plants. On the packet stands: 90% sprout. From her own trial she knows that one in ten seedlings is eaten by snails. How many seeds does she need?",
       [STEP("plan", "Work backwards: plants ← seedlings ← seeds."),
        STEP("solve", "90% of the seedlings are left: $180 \\div 0.9 = 200$ seedlings."),
        STEP("solve", "90% of the seeds sprout: $200 \\div 0.9 \\approx 222$ seeds."),
        STEP("check", "Forwards: $222 \\times 0.9 \\times 0.9 = 180$. Whoever simply adds 20% gets 216 and has five plants too few.")],
       "about 222 seeds"),
    WX("Too deep", "A mustard seed has enough food for a shoot of 4 cm, a bean for one of 15 cm. A farmer sows both 6 cm deep. What happens? How would you sow them?",
       [STEP("plan", "Compare the way to the light with the way for which the food is enough."),
        STEP("solve", "Mustard: 6 cm is more than 4 cm. The store is empty 2 cm below the light, and the plant dies."),
        STEP("solve", "Bean: 6 cm is less than 15 cm. It comes up, with food to spare."),
        STEP("check", "A common rule is to sow a seed two or three times as deep as it is thick: mustard ½ cm, bean 3 cm. Then the soil still keeps it damp.")],
       "mustard dies, bean comes up; sow mustard ½ cm and beans 3 cm deep")],
  problems=[
    # ---- Day 1: inside a seed ----
    D(1, LABEL(1, "o1", "Half a bean. Name the four parts.", L_BEAN, PB,
      ["Which part is the largest, and what is it for?", "The cotyledon: it is the food store.", "Which part will grow down?", "The white peg is the radicle. The two small leaves are the plumule."], "Seed coat, cotyledon, radicle, plumule.", extra=["endosperm"])),
    D(1, C(1, "o1", "Where does a grain of **maize** keep most of its food?", [("In two thick seed leaves", "The bean does this."), ("In its young root", "The root is tiny."), ("*In the endosperm", "Yes: it fills most of the grain."), ("In its yellow outer skin", "The skin only protects it.")],
      ["What fills most of the grain?", "A yellow or white, hard part.", "Is it a leaf?", "No. It is called the endosperm."], "In the endosperm. This is what we grind into flour.")),
    D(1, F(C(2, "o1", "What do a bean and a grain of maize have in **common**?", [("Two seed leaves", "Maize has one."), ("A scar from the pod", "Maize doesn't grow in a pod."), ("*A young root, a young shoot and a store of food", "Yes."), ("A skin that is also the wall of a fruit", "Only maize has this.")],
      ["Look at both pictures.", "Which parts do you find in each of them?", "Root, leaves and food.", "And how many seed leaves?"], "Each seed needs the same three things: root, shoot and food."), figure=INSIDE)),
    D(1, S(2, "o1", "Javed describes a bean. Which line is wrong?", ["The brown coat protects the inside.", "The two thick halves are full of food.", "The plumule becomes the root.", "Through a pinhole near the scar water gets in."], 2, "The plumule becomes the shoot with its leaves. The radicle becomes the root.",
      ["Which part has two tiny leaves?", "The plumule.", "What do leaves grow into?", "The shoot, not the root."], "Line 3: the plumule becomes the shoot.")),
    D(1, N(2, "o1", "A dry bean weighs 0.46 g. Its coat weighs 0.03 g, and the young plant 0.01 g. The rest is food. What share of the bean is food, in per cent?", 91, "%", "(0.46-0.03-0.01)/0.46*100",
      ["How much is food?", "$0.46 - 0.03 - 0.01 = 0.42$ g.", "$0.42 \\div 0.46$.", "91%."], "$0.42 \\div 0.46 = 91\\%$. For each gram of plant there are 42 g of food. No wonder that we like to eat seeds.")),
    D(1, X(3, "o1", "Nearly all that people eat comes from seeds: rice, wheat, maize, dal, oil from mustard and groundnut. Explain why seeds are such good food, and why they keep so well, although milk or fruit go bad within days.",
      "A seed has to feed a young plant until it can make its own food. So the mother plant packs it with starch, protein and often oil, everything that is needed to build new cells. We need the same things, and so we eat what was meant for the young plant. And it all comes in a small space. Seeds keep so well because they are dry, with only about 10% water. Without water neither their own enzymes nor bacteria and moulds can work. The coat also keeps germs and insects out. Milk and fruit are mostly water, and so microbes grow in them quickly. If seeds get wet in a store, they go mouldy too, or they sprout.",
      ["The seed stores food for the young plant.", "We need the same things: starch, protein, oil.", "Seeds are dry, so enzymes and microbes can't work.", "The coat protects them, or: wet seeds go bad too."],
      ["For whom is the food in the seed meant?", "For the young plant.", "How much water is in dry rice, and how much in milk?", "Very little, and very much. What do microbes need?"],
      "They hold all that a young plant needs, and we need the same. They are dry, so neither enzymes nor microbes can work.")),
    D(1, N(3, "o1", "A mustard seed weighs 2 mg, and a coconut 1.5 kg. How many **times** as heavy is the coconut? Give the answer in thousands.", 750, "", "1.5*1000*1000/2/1000",
      ["Write both in milligrams.", "$1.5$ kg = 1500 g = 1,500,000 mg.", "$1\\,500\\,000 \\div 2 = 750\\,000$.", "In thousands: 750."], "750 thousand times. The mustard plant makes thousands of cheap seeds, and the coconut palm a few with food for months at sea."), ch=True),
    # ---- Day 2: what a seed needs ----
    D(2, C(1, "o2", "Which of these does a moong seed **not** need to sprout?", [("Water", "Without it nothing begins."), ("*Soil", "Right: a wet cloth is enough.", SOIL), ("Air", "It has to get energy from its food."), ("Warmth", "In the fridge nothing happens.")],
      ["Where do sprouts for a salad grow?", "On a damp cloth or in a jar.", "Is there any soil?", "No."], "It sprouts on a wet cloth. Soil becomes useful later on.")),
    D(2, F(C(2, "o2", "In tube C the water was **boiled** and covered with oil. Why?", [("To kill the seeds", "They were put in after it had cooled."), ("To keep the seeds warmer than in tube A", "All but D are equally warm."), ("*To drive the air out and keep it out", "Yes."), ("To feed the seeds with fat from the oil", "They have food of their own.")],
      ["What rises from water when it gets hot, before it boils?", "Small bubbles of air.", "What does a layer of oil do?", "It closes the top. What can't get in?"], "Boiling drives the dissolved air out, and the oil doesn't let any new air in."), figure=NEEDS)),
    D(2, N(2, "o2", "Of 250 wheat grains 215 sprout. What share is that, in per cent?", 86, "%", "215/250*100",
      ["Share = sprouted ÷ sown.", "$215 \\div 250$.", "0.86.", "86%."], "$215 \\div 250 = 86\\%$. Seed for sale has to reach a certain share, 85% for wheat in India.")),
    D(2, C(2, "o2", "Farmers say: don't sow gram just before very heavy rain. Why do many seeds die in a flooded field?", [("Rain water is much too cold for the seeds", "It is hardly colder than the soil."), ("*Water fills the gaps, and no air is left", "Yes."), ("They drink until their food is washed away", "Water doesn't take their food away."), ("Rain washes out their colour", "The colour doesn't matter.")],
      ["What is between the crumbs of soil in a good field?", "Air.", "And after a flood?", "Water. What do the seeds lack then?"], "Without air they can't get energy from their food. They drown and rot.")),
    D(2, C(2, "o2", "You want to test whether cress needs **light** to sprout. Which pair of dishes is fair?", [("One in the light and damp, one in the dark and dry", "Two things differ."), ("One in the sun, one in the fridge", "The fridge is dark, but cold as well."), ("*Both damp and warm, one under a clear lid, one under foil", "Yes: only the light differs."), ("Cress seeds on a damp cloth in the light, and beans in the dark", "Different plants can't be compared.")],
      ["How many things may be different?", "One: the light.", "Check each pair for water and warmth.", "Which pair has both the same?"], "Only the light may be different.")),
    D(2, X(3, "o2", "Your neighbour complains: “I watered the seeds every day, but nothing has come up.” Name four possible reasons, and say how you would find out which one it is.",
      "First, the seeds may be old or dead. I would put twenty of them on a damp cloth in a warm place. If hardly any sprout, the seeds are to blame. Second, it may be too cold: I would lay a thermometer into the soil in the morning. Third, he may have watered too much, so that they had no air. Then the soil is wet like mud, smells bad, and the seeds I dig up are soft and rotten. Fourth, they may lie too deep. I would dig one up and measure. If the shoot is long and pale, and the seed empty, it has run out of food on the way. Birds or ants may also have carried them off. Then there is nothing to be found when I dig. The best is to dig first, because the seed itself often tells the reason.",
      ["Seeds are dead: test them on a damp cloth.", "Too cold: measure the temperature of the soil.", "Too wet, no air: look for mud and rotten seeds.", "Too deep, or eaten: dig and look."],
      ["What does a seed need?", "Water, air and warmth. Which of them could be missing although he waters?", "Air, if it is too much water. And warmth.", "What else can go wrong with the seed itself, or with the depth?"],
      "Old seeds (cloth test), too cold (thermometer), too wet (mud, rot), too deep or eaten (dig and look).")),
    D(2, N(3, "o2", "Dry moong holds 10% water. To sprout, it must hold 55%. How many grams of water does 100 g of dry moong have to take up?", 100, "g", "90/0.45-100",
      ["How much of the 100 g is not water?", "90 g, and this doesn't change.", "In the end these 90 g are 45% of the whole.", "$90 \\div 0.45 = 200$ g. So how much water came in?"], "The dry part, 90 g, is 45% at the end: $90 \\div 0.45 = 200$ g. So 100 g of water have come in: a seed has to drink its own weight."), ch=True),
    # ---- Day 3: the model, and coming up ----
    MODEL(N(1, "o4", "Take a bean in damp soil at 28 °C. How many milligrams do seed and seedling have together, without water, on **day 6**?", 300, "", "300",
      ["Set the time to 6 days.", "Read the green box.", "It is the blue line in the graph.", "300."], "300 mg: 100 mg have been breathed out.", tol=0.02)),
    MODEL(C(2, "o2", "Keep the time at **4 days**, and change only the temperature. At which one is the plant furthest?", [("10 °C", "The seed has hardly begun."), ("20 °C", "It grows, but slowly."), ("*28 °C", "Yes."), ("38 °C", "It is already too hot for its enzymes.")],
      ["Move the temperature slowly.", "Watch the root and the shoot.", "They get longer up to a certain point, and then shorter.", "At 28 °C."], "28 °C. Below that everything runs slower, and above it the enzymes begin to fail.")),
    D(3, N(2, "o4", "On which day is the bean at its **lightest**, without its water, at 28 °C in damp soil?", 8, "", "8",
      ["Follow the blue line.", "It falls at first.", "Then it turns up.", "What happens to the leaves on that day?"], "On day 8. From then on the green leaves make more food than the plant uses.", tol=0.07), usesModel=True),
    D(3, F(C(2, "o3", "A bean and a gram plant come up. In which one is the piece of stem **below** the seed leaves the one that gets long?", [("*In the bean", "Yes: that is why it lifts them out of the soil."), ("In gram", "There the piece above them grows."), ("In both", "Then gram's seed leaves would come up too."), ("In neither", "Something must lift the bean's seed leaves.")],
      ["Where are the seed leaves of the bean in the end?", "Above the soil.", "What must have pushed them up?", "The stem below them."], "In the bean: epigeal. In gram the piece above the seed leaves grows: hypogeal."), figure=WAYS)),
    D(3, O(2, "o3", "Put the steps of a sprouting bean in order.", ["The seed drinks and swells", "The coat bursts", "The root comes out and grows down", "The stem pushes up as a hook", "The seed leaves come into the light", "The first real leaves open and turn green"],
      ["What is the very first thing?", "Water goes in.", "Root or shoot, which comes first?", "The root. How does the stem get through the soil?"], "Drink, burst, root, hook, seed leaves, green leaves.")),
    D(3, K(3, "o4", "Which graph shows the **food left** in the seed against the days?", "food in the seed (up) against days (across)", ["falling-curve", "rising-line", "valley", "flat"], "falling-curve",
      "Yes: it is used up, and in the end hardly anything is left.", {"rising-line": "Nobody puts new food into the seed.", "valley": "That is the whole plant with its seed. The store itself isn't filled again.", "flat": "Then the young plant would be living on nothing."},
      ["Who eats the food in the seed?", "The young plant.", "Is it filled up again?", "No. So where does the curve go?"], "It falls and flattens out near zero. The line for the whole plant turns up again, but the store doesn't.")),
    D(3, X(3, "o4", "Sprout a bean in the model, once at 28 °C and once at 17 °C. Compare day 8 of the two. Then explain why a farmer is glad if the soil is warm at sowing time.",
      "At 28 °C the bean is at its lightest on day 8, with 273 mg, and its leaves are turning green. So it can feed itself from now on. At 17 °C it is only about half as far: it has about 335 mg, a large part of the store is still there, and its first leaves are only about to open. It will need about 15 days for the same way. During this time the plant lies in the soil and can't make food. Snails, ants, moulds and heavy rain have twice as many days to harm it. In warm soil the seedlings come up fast and all at about the same time. They shade the weeds and use the whole season. So the farmer waits until the soil is warm enough, and doesn't sow simply by the calendar.",
      ["28 °C: about 273 mg on day 8, leaves turn green.", "17 °C: only about half as far on day 8.", "A slow seedling is in danger for longer.", "Warm soil: fast and even."],
      ["What does the picture show on day 8 at 28 °C?", "Green leaves.", "And at 17 °C?", "About the stage of day 4. What can happen to it in the meantime?"],
      "At 28 °C it is green on day 8, and at 17 °C only half as far. In the cold it lies in the soil for twice as long, in danger from snails, mould and rain."), ch=True, usesModel=True),
    # ---- Day 4: your own results ----
    D(4, DATA(2, "o3", "Use your own table. Plot the mean length of the roots in the damp cup against the days, and draw the best straight line. By how many millimetres do the roots grow in a day?", "slope", 0, 1, 7.7, "mm",
      ["Days go across, length goes up.", "Draw a straight line through the middle of the points.", "Gradient = rise ÷ run.", "The gradient is {value} mm a day."], "About {value} mm a day.", tol=0.12)),
    D(4, C(2, "o2", "In which of your cups did you take away only the **air**?", [("In the dry cup", "There it was the water."), ("*In the cup with the oil on top", "Yes."), ("In the cup in the fridge", "There it was the warmth."), ("In the damp cup in the cupboard", "There nothing was missing: it is the control.")],
      ["What did you do to each cup?", "Dry, boiled water with oil, fridge, damp.", "Which one has water and warmth?", "The one with boiled water and oil, and the control."], "Water and warmth were there, and only the air was missing.")),
    TOOL(C(2, "o2", "After three days 17 of 20 seeds have sprouted in one cup. When do you call a seed “sprouted”, so that two people count the same?", [("When it looks fresh, round and green", "Two people won't agree on that."), ("When it has got clearly larger than the dry ones", "It swells even if it is dead."), ("*When its root is 2 mm long", "Yes: this can be measured."), ("When someone in the family says so", "You need a rule that doesn't depend on a person.")],
      ["Do dead seeds swell as well?", "Yes, they also take up water.", "What do only living ones do?", "They push out a root. How long should it be?"], "A rule with a number makes the count the same for everyone.")),
    D(4, E(1, "o4", "A rice grain weighs about 25 mg. Estimate how many **thousand** grains are in 1 kg of rice.", 40, "", 1.5, ["How many milligrams are 1 kg?", "1,000,000 mg.", "$1\\,000\\,000 \\div 25$.", "40,000."], "$1\\,000\\,000 \\div 25 = 40\\,000$ grains. Each of them could have become a plant.")),
    D(4, M("Seeds from four years were kept in a tin. Of each 100 were laid on a damp cloth.",
      [N(1, "o2", "By how many per cent points has the share that sprouts fallen from seeds of this year to seeds that are 3 years old?", 32, "", "94-62",
         ["Read both values.", "94 and 62.", "$94 - 62$.", "32."], "$94 - 62 = 32$."),
       C(2, "o2", "What is the best advice for somebody with the 6-year-old seeds?", [("Throw them away, none will sprout", "18 of 100 still do."), ("Sow them as usual", "Then there will be large gaps."), ("*Sow about five times as many as usual", "Yes: $94 \\div 18$ is about 5."), ("Boil them first to wake them up", "Then none of them will sprout.")],
         ["How many of 100 come up?", "18.", "And of fresh ones?", "94. How many times as many do you need?"], "$94 \\div 18 \\approx 5$: with five times as many seeds just as many plants come up.")],
      table=TABLE(["Age of the seeds", "Sprouted of 100"], [["this year", "94"], ["1 year", "88"], ["3 years", "62"], ["6 years", "18"]]))),
    D(4, X(2, "o3", "Gram keeps its seed leaves in the soil, and the bean lifts them up. Give one advantage of each way.",
      "If a goat bites off the shoot of a gram plant, its store is still safe in the soil, and a new shoot can grow from it. Frost or hot wind can't harm the store either. The bean lifts its seed leaves into the light. They turn green and make some food themselves until the real leaves are large enough. They also shelter the tender leaves between them on the way up through the soil.",
      ["Hypogeal: the store is safe from animals, heat or frost.", "Hypogeal: a new shoot can grow.", "Epigeal: the seed leaves turn green and make food.", "Epigeal: or they shelter the first leaves."],
      ["What happens if an animal eats everything above the soil?", "Gram still has its store. And the bean?", "What colour do the bean's seed leaves get in the light?", "Green. What can they do then?"],
      "Gram's store stays safe and can send up a new shoot. The bean's seed leaves turn green and make food.")),
    D(4, X(3, "o2", "A seed bank wants to keep the seeds of all crops of the world for hundreds of years. Work out how it should treat and store them, and explain each point with what you know about germination. What does it have to do every ten years or so?",
      "The seeds should sleep as deeply as possible. So I would dry them until they hold only about 5% water. Then their enzymes stand still, and no mould can grow. I would pack them airtight in foil, so that they can't draw water out of the air, and oxygen doesn't spoil their oils. And I would keep them very cold, at −18 °C, because in the cold everything runs slower. As they are so dry, no ice forms that could tear their cells. The store should lie in a place where it stays cold even if the electricity fails, for instance in a mountain in the far north or in Ladakh. Every ten years one takes a few seeds out and lays them on a damp cloth. If fewer than about 85% of them sprout, the rest must be sown, and fresh seeds are harvested. A second copy in another country is wise too.",
      ["Dry: enzymes and moulds can't work.", "Cold: everything runs much slower.", "Airtight: no water and no oxygen gets in.", "Test a sample now and then, and sow again if too few sprout."],
      ["What wakes a seed?", "Water, air and warmth. So what has to be kept away?", "All three.", "How do you find out after ten years whether they are still alive?"],
      "Dry, cold and airtight, so that none of the three things is there that wake a seed. Test a sample every ten years, and grow fresh ones in time."), ch=True)],
  exit=[
    C(1, "o1", "Which part of the seed becomes the **root**?", [("The plumule", "It becomes the shoot."), ("*The radicle", "Yes."), ("The cotyledon", "It is the food store."), ("The seed coat", "It is only the wrapping.")],
      ["Which part comes out first?", "The white peg.", "What is it called?", "The radicle."], "The radicle."),
    C(2, "o2", "Seeds lie on a wet cloth in the fridge at 4 °C for a week, and nothing happens. Then they are put into the warm kitchen. What do you expect?", [("Nothing, they have died in the cold", "4 °C doesn't kill them."), ("*Most of them sprout within a few days", "Yes: only the warmth was missing."), ("They sprout only if soil is added", "A wet cloth is enough.", SOIL), ("They sprout only in bright light", "Most seeds don't need it.", SUN)],
      ["What was missing in the fridge?", "Warmth.", "Were the seeds dead?", "No, they were waiting."], "With water, air and now warmth they begin."),
    C(2, "o3", "In **hypogeal** germination the seed leaves …", [("come up and turn green", "That is epigeal."), ("*stay in the soil", "Yes: “under the earth”."), ("fall off before the root comes", "They are needed first."), ("turn into roots", "Roots come from the radicle.")],
      ["What does hypo mean?", "Under.", "And geal?", "Of the earth."], "They stay below, as in gram, pea and maize."),
    N(2, "o4", "A seedling has used 250 mg of food. 60% of it has become plant. How many milligrams have been breathed out?", 100, "", "250*0.4",
      ["What share is breathed out?", "40%.", "$250 \\times 0.4$.", "100."], "$250 \\times 0.4 = 100$ mg."),
    X(2, "o4", "A sprouted seed is larger than a dry one. Why does it contain **less** food all the same?",
      "It is larger because it has taken up a lot of water. But a part of its food has been burned to get energy for growing. It has become carbon dioxide and water and has gone into the air. Without any green leaves the young plant can't make new food yet. So if both are dried and weighed, the sprouted one is lighter.",
      ["It is larger because of water.", "A part of the food was used for energy.", "It left as carbon dioxide and water.", "Without green leaves no new food is made."],
      ["What has gone into the seed?", "Water.", "What does growing need?", "Energy. Where does it come from, and where does the food go?"],
      "The size is water. A part of the food was burned and breathed out, and there are no green leaves yet to make more.")],
  prediction=PRED("days", "A bean is laid into damp, warm soil. Without its water it weighs **400 mg**. After a few hours it begins to drink, and soon a root, a stem and leaves are growing.",
      "273 mg! A third of it is gone. It looks larger every day, but that is water. The young plant lives on the food in the seed, and burns 40% of what it uses to get energy. This goes into the air as carbon dioxide. Only on day 8 are the leaves green enough to earn more than they spend. Go on to day 14 and see when it has got back to its first weight. Then try what happens in dry soil.",
      "On the left is a cut through the soil with the seed. On the right is the mass without water: the food store, the young plant, and both together in blue.",
      frm=0, to=8, set={"kind": 0, "water": 1, "temp": 28}, question="It grows a root, a stem and leaves. How many milligrams do seed and plant weigh together on **day 8**, without their water?", caption="From day 0 to day 8 at 28 °C in damp soil."),
  inv=INV("What does a moong seed need, and how fast does its root grow?",
      "Time: 1, 2, 3 and 4 days (and what you take away in each cup)", "Mean length of five roots in the damp cup, in millimetres",
      ["20 seeds from the same bag in each cup", "The same cups and the same folded paper", "A, B and C side by side in a warm, dark place"],
      ["Soak nothing beforehand. Put folded paper into four clear cups, and 20 moong seeds on it. Label them A, B, C and D.", "A: wet the paper with two tablespoons of water. This is your control. B: leave it dry.", "C: an adult boils water and lets it cool in a closed pot. Cover the seeds with it, 4 cm deep, and pour a thin layer of cooking oil on top.", "D: wet it like A, and put it into the fridge.", "Put A, B and C into a warm cupboard.", "Each day at the same hour count the sprouted seeds in every cup. A seed counts when its root is at least 2 mm long.", "In cup A measure five roots each day, and write down the mean.", "After four days sow the seedlings of A. Move B to a damp cloth: are its seeds still alive?"],
      "Only an adult boils water. Throw away what smells bad, and wash your hands. Don't eat seeds from cup C.",
      [("Days", ""), ("Mean root in the damp cup", "mm")],
      "How many seeds sprouted in A, B, C and D? What does each cup prove, compared with A? Did the roots grow by the same amount every day? What happened to the seeds from B when they got water?"),
  sample=[[1, 2], [2, 9], [3, 17], [4, 25]],
  vocab=[("Seed coat", "The skin of a seed."), ("Cotyledon", "A seed leaf, often full of food."), ("Endosperm", "A store of food beside the young plant, as in maize."), ("Radicle", "The young root in the seed."),
         ("Plumule", "The young shoot in the seed."), ("Germination", "A seed wakes up and begins to grow."), ("Epigeal", "The seed leaves come up above the soil."), ("Hypogeal", "The seed leaves stay in the soil.")],
  judge=J("Two friends find a jar with beans that is ten years old. They want to know whether the beans are still alive.",
      "Nikhil: “They are hard and don't move, so they are dead. You can see that.”",
      "Sara: “Put twenty of them on a wet cloth in a warm place, and twenty fresh ones beside them.”",
      "b", "Sara's test decides it. A dry seed never moves and never grows, whether it is alive or dead, so looking at it tells nothing. Only water, air and warmth show who wakes up. The fresh beans beside them are the control: if these sprout and the old ones don't, the age is to blame, and not the cloth or the kitchen.", mis=DEAD),
  puzzle=("In the 1960s archaeologists dug on Masada, a fortress on a rock in the desert beside the Dead Sea. Under the ruins they found a jar with date stones, 2000 years old. For forty years the stones lay in a drawer. Then, in 2005, a scientist asked for three of them and put them into water and then into a pot. Six weeks later one of them pushed a green leaf out of the soil. The people who had thrown away the fruit had seen Roman soldiers. What had the seed been doing for 2000 years, and why just there?",
      "Almost nothing, and this was its secret. In the desert it is so dry that the seed held hardly any water. Without water its enzymes stood still, no mould and no insect could live on it, and its food was used so slowly that some was still left after 2000 years. In a damp place it would have sprouted or rotted within a year. The heat there is hard on seeds, but dryness protects them more than heat harms them. All three things that wake a seed have to come together, and on Masada water was missing for twenty centuries. The palm was called Methuselah, after the oldest man in the Bible. It turned out to be male, so it bears no fruit. But meanwhile more of these old seeds have sprouted, a female one among them, and in 2020 people ate dates of a kind that had died out 800 years ago."),
  toolkit=("Repeat readings and averages", "Why do you lay out **twenty** seeds and not two? Because seeds differ. Of two seeds one may be dead by chance, and you would say: half of them sprout. With twenty one dead seed changes the result by only 5%. Count by a clear **rule**, such as “root at least 2 mm”, so that a friend would get the same number. And keep a **control** with everything a seed needs. If the seeds fail there as well, your experiment tells you nothing about water, air or warmth, but only about a bad bag of seeds."))

set_topics(X1, {"o1": "bio.seed-parts", "o2": "bio.germination", "o3": "bio.germination", "o4": "bio.germination"})
