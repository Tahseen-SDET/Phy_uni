"""Grade 9 Biology, C18 Animals with a backbone (NCERT Class 9 Ch 12; ICSE 4 the animal kingdom; IGCSE 1.3, 18.2), with the mixed set of Unit 4.
Two concepts: the five classes of vertebrates; adaptations, fossils and species in danger.
Facts: about 36,000 species of fish, 8900 amphibians, 12,000 reptiles, 11,000 birds, 6600 mammals; the purple frog was described in 2003, its nearest relatives
live on the Seychelles; first fish about 500 million years ago, amphibians 370, reptiles 320, mammals 220, birds 150; India's tigers: 1411 in 2006, 1706 in 2010,
2226 in 2014, 2967 in 2018, 3682 in 2022; white-rumped vultures fell by more than 99% in fifteen years because of diclofenac, forbidden for cattle in 2006.
Written with NCERT's Chapter 12 (Exploration, 2026-27) at hand."""
from lib import *
from draw import P, ar, box, circ, dim, dot, gl, ic, ln, set_topics, sw, tx
from bio import *
from life import *
from math import cos, pi, sin

COLDB = "Cold-blooded animals always have cold blood."
WANT = "Animals change because they want or need to."
DINO = "The oldest fossils lie at the top, because they have risen with time."
UP, FORE, WRI, FIN = '#e88f8f', '#8fb6e6', '#f4cf5a', '#8cc870'

# ---------- pictures ----------
def classes():
    X = [44, 124, 206, 288, 370]; it = [*carp(46, 142, .68), *frog(124, 138, .7), *lizard(212, 140, .58), *sparrow(290, 140, .68), *tiger(370, 142, .6)]
    rows = [('fish', 'amphibians', 'reptiles', 'birds', 'mammals'), ('scales', 'moist skin', 'dry scales', 'feathers', 'hair'), ('gills', 'gills, lungs', 'lungs', 'lungs', 'lungs'), ('eggs: water', 'eggs: water', 'eggs: land', 'hard eggs', 'milk'), ('cold', 'cold', 'cold', 'warm', 'warm')]
    for r, row in enumerate(rows):
        for x, t in zip(X, row): it.append(tx(t, x, 96 - r * 18 - (6 if r else 0), None if not r else 2 if t.startswith('warm') else 1))
    return P(172, it, "The five classes of vertebrates. Fish: scales, gills, eggs in water, cold-blooded. Amphibians: moist skin, gills and then lungs, eggs in water, cold-blooded. Reptiles: dry scales, lungs, eggs on land, cold-blooded. Birds: feathers, lungs, hard eggs, warm-blooded. Mammals: hair, lungs, milk, warm-blooded.", W=414)
CLASSES = classes()
def bone(a, b, c, w=7): return [blob([a, b], edge='#4b4038', w=w + 2.6, open=True), blob([a, b], edge=c, w=w, open=True)]
def arm_(x, y):
    it = bone((x, y), (x + 34, y + 2), UP, 8) + bone((x + 40, y + 5), (x + 72, y + 5), FORE, 5) + bone((x + 40, y - 3), (x + 72, y - 2), FORE, 5)
    it += [blob(oval(x + 79 + (i % 2) * 6, y - 5 + 4.4 * (i // 1) % 14, 3.6, 3.2, 0, 7), WRI, '#4b4038', 1.3) for i in range(4)]
    for a, l in ((34, 20), (14, 32), (2, 34), (-10, 32), (-22, 26)): t = a * pi / 180; it += [z for k in range(2 if a == 34 else 3) for n in [2 if a == 34 else 3] for z in bone((x + 90 + l * k / n * cos(t), y + 1 + a * .12 + l * k / n * sin(t)), (x + 90 + l * (k + .78) / n * cos(t), y + 1 + a * .12 + l * (k + .78) / n * sin(t)), FIN, 3.4)]
    return it
def wing_(x, y, k=1.0):
    P_ = lambda a, b: (x + a * k, y + b * k)
    it = [blob([P_(-4, -4), P_(10, 30), P_(44, 58), P_(50, 62), P_(92, 66), P_(140, 34), P_(128, 18), P_(112, 14), P_(98, -6), P_(80, 4), P_(62, -14), P_(36, -2), P_(18, -18)], '#d9cfe2', '#8f7a9a', 1.6)]
    it += bone(P_(0, 0), P_(18, 32), UP, 7) + bone(P_(20, 36), P_(46, 56), FORE, 5) + [blob(oval(*P_(50, 59), 4.4, 4, 0, 7), WRI, '#4b4038', 1.3)] + bone(P_(50, 64), P_(54, 76), FIN, 3.2)
    for pts in ([(54, 60), (78, 66), (92, 66)], [(54, 58), (92, 54), (124, 42), (139, 34)], [(53, 56), (78, 36), (97, 15), (112, 15)], [(52, 55), (64, 26), (72, 8), (80, 5)]): it += [z for a, b in zip(pts, pts[1:]) for z in bone(P_(*a), P_(*b), FIN, 2.8)]
    return it
def flip_(x, y):
    it = [blob([(x - 6, y - 14), (x - 4, y + 16), (x + 30, y + 22), (x + 74, y + 12), (x + 108, y - 8), (x + 104, y - 16), (x + 70, y - 18), (x + 28, y - 18)], '#cfdbe9', '#6f8fb5', 1.6)] + bone((x + 2, y), (x + 15, y + 1), UP, 11) + bone((x + 22, y + 7), (x + 38, y + 8), FORE, 7) + bone((x + 22, y - 6), (x + 38, y - 7), FORE, 7) + [blob(oval(x + 46, y - 6 + 6.5 * i, 3.6, 3, 0, 7), WRI, '#4b4038', 1.3) for i in range(3)]
    for a, n in ((14, 3), (2, 6), (-8, 6), (-22, 3)): t = a * pi / 180; it += [z for i in range(n) for z in bone((x + 53 + i * 8 * cos(t), y + a * .35 + 1 + i * 8 * sin(t) * .5), (x + 58.5 + i * 8 * cos(t), y + a * .35 + 1 + (i * 8 + 5) * sin(t) * .5), FIN, 3)]
    return it
def limbs():
    it = [*arm_(8, 118), *wing_(176, 96, .82)]
    it += flip_(20, 52) + [tx('your arm', 66, 146), tx('wing of a bat', 236, 164), tx('flipper of a whale', 70, 82)]
    for i, (c, t) in enumerate(((UP, 'upper arm'), (FORE, 'forearm'), (WRI, 'wrist'), (FIN, 'fingers'))): it += [*bone((206, 66 - i * 17), (222, 66 - i * 17), c, 5), tx(t, 230, 62 - i * 17, None, 'start')]
    return P(172, it, "The bones of your arm, of a bat's wing and of a whale's flipper. All three have one bone in the upper arm, two in the forearm, small bones in the wrist, and fingers. In the bat the fingers are very long and carry the skin of the wing. In the whale all bones are short and broad.", W=330)
LIMBS = limbs()
L_WING = P(190, wing_(70, 52, 1.5), "The wing of a bat with its bones, with numbered places.", W=340)
WP = [('upper arm', (44, 88), (80, 70), 'the single bone next to the body', 'It is one bone, as in your arm.', ['upper arm bone', 'humerus']), ('forearm', (84, 142), (118, 120), 'the bone in the middle of the front edge', 'In your arm these are two bones.', ['forearm bones', 'radius', 'ulna', 'radius and ulna']), ('wrist', (122, 168), (145, 141), 'the small round bone', 'All fingers start here.', ['wrist bones']), ('finger', (286, 128), (240, 122), 'one of the long thin lines in the skin', 'They are as long as its whole body.', ['fingers', 'finger bones'])]
def timeline():
    it = [ln([[34, 62], [372, 62]], 5, 2.6)] + [z for i, t in enumerate((500, 400, 300, 200, 100, 0)) for z in (ln([[34 + i * 66, 57], [34 + i * 66, 67]], 5, 2), tx(str(t) if t else 'today', 34 + i * 66, 42))]
    F = lambda t: 34 + (500 - t) * .66
    for t, n, d in ((500, 'fish', carp), (370, 'amphibians', frog), (320, 'reptiles', lizard), (220, 'mammals', tiger), (150, 'birds', sparrow)):
        x = F(t); up = {'fish': 0, 'amphibians': 0, 'reptiles': 48, 'mammals': 0, 'birds': 48}[n]; it += [ln([[x, 62], [x, 84 + up]], 2, 1.6), dot(x, 62, 2, 4.5), *d(x + (8 if n == 'fish' else 0), 112 + up, .44), tx(n, x + (4 if n == 'fish' else 0), 86 + up if not up else 138)]
    return P(188, it + [tx('million years ago', 130, 24), ln([[F(66), 62], [F(66), 24]], 2, 2), tx('the large dinosaurs die out', 384, 8, 2, 'end')], "A time line from 500 million years ago until today. The oldest fossils of fish are about 500 million years old, of amphibians 370, of reptiles 320, of mammals 220 and of birds 150. 66 million years ago the large dinosaurs died out.", W=400)
TIME = timeline()
TIGERS = PLOT((0, 20, "years after 2006", 4), (0, 4000, "tigers in India", 1000), [dict(line=[[0, 1411], [4, 1706], [8, 2226], [12, 2967], [16, 3682]], c=2, w=2.6), dict(points=[[0, 1411], [4, 1706], [8, 2226], [12, 2967], [16, 3682]], c=2)], "The number of tigers in India: 1411 in 2006, 1706 in 2010, 2226 in 2014, 2967 in 2018 and 3682 in 2022. The line climbs more and more steeply.", w=350, h=220)

C18 = pack2("C18", year="bio-g9", sim="warmth", covers=["bio.vertebrates", "bio.adaptation"], prereq=["bio.naming", "bio.skeleton", "bio.shelled-animals"], focus="fish, frogs, lizards, birds and mammals, and what ties them together",
  outcomes=["I can tell the five classes of vertebrates apart by their skin, their breathing, their young and their warmth.",
            "I can explain how a feature fits an animal to the place where it lives.",
            "I can say what fossils tell us, and why many species are in danger.",
            "I can work with numbers about warmth, food and populations."],
  hook="In 2003 scientists in the Western Ghats described a frog that nobody had known to science. It is purple and round, has a nose like a pig, and lives deep in the ground. Only for about two weeks a year, when the monsoon begins, does it come up. Its nearest relatives are tiny frogs on the Seychelles, 3000 km away in the middle of the sea. But frogs die in salt water. How did they get there?",
  reveal="They didn't swim. The **land** moved. When the ancestors of these frogs lived, India and the Seychelles were one piece of land. More than 65 million years ago it broke apart. India drifted north, a few centimetres a year, and carried its frogs along, until it ran into Asia and pushed up the Himalayas. The purple frog is a living witness of that journey. People who live in the hills had known it for a long time, by the way. This week is about the animals with a backbone: what they share, how each of them fits its place, and how rocks and bones tell their history.",
  core="**Vertebrates** have a backbone of many small bones that protects a nerve cord. There are five classes: **fish, amphibians, reptiles, birds and mammals**. You tell them apart by their skin, their breathing, their eggs or young, and by whether they heat their own body. Each species has **adaptations**, features that fit its place. They arise over many generations, because those who fit best have the most young. **Fossils** show how one group came from another, and where a species has lost its home it can vanish for ever.",
  chapter=[
    SEC("Five classes",
        "All vertebrates have in their earliest days a soft rod along the back, the **notochord**. A few simple sea animals keep it for life. In vertebrates a backbone replaces it. **Fish** breathe with gills and have scales and fins. **Amphibians**, such as frogs, have a thin moist skin. Their young live in water with gills, the adults mostly on land with lungs. **Reptiles** have a dry skin with scales that keeps the water in, and lay eggs with a tough shell on land. **Birds** have feathers and light, hollow bones. **Mammals** have hair, and the mothers give milk.",
        figure=CLASSES),
    SEC("Who heats the house?",
        "A lizard is about as warm as its surroundings. In the morning it lies on a warm stone to get going. Fish, amphibians and reptiles all do without heating: they are **cold-blooded**. Birds and mammals heat their own bodies, and keep the same temperature in snow and in the desert: they are **warm-blooded**. A sparrow is at 41 °C, you are at 37 °C. This makes them active at any hour and in any country. But it costs food, and the more, the colder it gets. Feathers, hair and fat hold the heat in. A small animal has much skin for its little body, so a sparrow eats a fifth of its weight every day."),
    SEC("Fitted to its place",
        "The wide feet of a camel don't sink into sand, and the fat in its hump is a store of food. A duck has webbed feet, an eagle has claws, a polar bear thick fur and a layer of fat. Such features are **adaptations**. No animal has ordered them. The young of one pair always differ a little. In each generation those who fit the place better live longer and have more young, and they pass their features on. In this way one old plan of bones has become many tools. Your arm, the wing of a bat and the flipper of a whale have the **same bones** in the same order. That shows that we all go back to common ancestors.",
        figure=LIMBS),
    SEC("What the rocks tell",
        "When an animal sinks into mud and is covered fast, its bones can turn to stone: a **fossil**. New layers settle on top of old ones, so the deeper one digs, the older the finds are. In the oldest layers with vertebrates there are only fish. Higher up come amphibians, then reptiles, mammals and birds. Some fossils stand between two groups. *Archaeopteryx* had feathers and wings, but also teeth and a long tail of bones, like a reptile. Early whales with four legs were found in Pakistan and in Kutch. Plants leave fossils too: in Lucknow an institute is named after **Birbal Sahni**, who read the history of India's plants in stone.",
        figure=TIME),
    SEC("Gone for ever, or saved in time",
        "Species have always died out, but today it goes much faster, because of us. Forests become fields, rivers are poisoned, animals are hunted, and new species crowd out the old. From the 1990s on nearly all vultures in India died within fifteen years. The cause was a painkiller given to cattle: it killed the birds that ate the dead cows. Then carcasses lay about, and the number of stray dogs rose. But it can go the other way. When tigers and their forests were protected, their number grew from 1411 in 2006 to 3682 in 2022. Whoever saves the tiger saves the whole forest with all that lives in it.",
        figure=TIGERS)],
  points=["Fish: gills. Amphibians: moist skin. Reptiles: dry scales. Birds: feathers. Mammals: hair and milk.",
          "Warm-blooded: birds and mammals. They pay for their warmth with food.",
          "Adaptations arise over generations: those who fit best have the most young.",
          "Deeper layers are older. Fossils between two groups show where one came from the other.",
          "Losing its home is the greatest danger for a species."],
  eqs=[("\\text{heat lost} \\propto \\frac{T_{\\text{inside}} - T_{\\text{outside}}}{d}", "T is the temperature, d the thickness of the coat. Food has to replace this heat."),
       ("\\text{factor of growth} = \\frac{\\text{number at the end}}{\\text{number at the start}}", "")],
  mis=[(COLDB, "On a stone in the sun a lizard can be at 38 °C, warmer than you. Cold-blooded means that it doesn't make its own heat. It takes the temperature of its surroundings."),
       (WANT, "No giraffe got a long neck by stretching. The young differ by chance. Those with somewhat longer necks found more food and had more young. This takes many generations, and nobody plans it."),
       (DINO, "Mud settles on top of what is already there. So the deepest layer is the oldest, unless the rock has been folded or turned over later.")],
  worked=[
    WX("To which class?", "(a) Moist skin, its young swim with gills; (b) scales, lungs, eggs with a tough shell in the sand; (c) it flies, has fur and feeds its young on milk; (d) it can't fly, has feathers and lays hard eggs; (e) scales, gills, and its young are born alive.",
       [STEP("plan", "Look for the features that only one class has."),
        STEP("solve", "(a) Moist skin and young with gills: **amphibian**."),
        STEP("solve", "(b) Scales and lungs, eggs on land: **reptile**, perhaps a turtle."),
        STEP("solve", "(c) Fur and milk: **mammal**, a bat. (d) Feathers: **bird**, perhaps an ostrich."),
        STEP("solve", "(e) Scales and gills: **fish**. Some, such as the guppy, don't lay eggs."),
        STEP("check", "Flying and laying eggs didn't decide. Skin and breathing did.")],
       "(a) amphibian, (b) reptile, (c) mammal, (d) bird, (e) fish", slip="Putting the bat with the birds because it flies."),
    WX("A sparrow in winter", "A sparrow of 25 g is at 41 °C inside. At 21 °C outside it needs 5 g of seeds a day. The loss of heat grows with the difference in temperature. How much does it need at 1 °C? What share of its own weight is that? How can it save food?",
       [STEP("plan", "Compare the differences between inside and outside."),
        STEP("solve", "At 21 °C: $41 - 21 = 20$ °C. At 1 °C: $41 - 1 = 40$ °C, twice as much."),
        STEP("solve", "So it needs $2 \\times 5 = 10$ g of seeds."),
        STEP("solve", "$10 \\div 25 = 40\\%$ of its weight. For you that would be 20 kg of food a day."),
        STEP("check", "It fluffs up its feathers. This makes the layer of air thicker, and less heat gets out.")],
       "10 g, which is 40% of its weight; fluffing up its feathers saves food"),
    WX("More tigers", "In 2006 there were 1411 tigers in India, in 2022 there were 3682. By what factor did the number grow? How many tigers were added each year on average? Was it the same number in the first four years as in the last four?",
       [STEP("plan", "Factor = end ÷ start. Average = increase ÷ years. Then compare two parts."),
        STEP("solve", "$3682 \\div 1411 = 2.6$ times."),
        STEP("solve", "$(3682 - 1411) \\div 16 = 142$ a year on average."),
        STEP("solve", "First: $(1706 - 1411) \\div 4 = 74$ a year. Last: $(3682 - 2967) \\div 4 = 179$ a year."),
        STEP("check", "More tigers have more cubs, so the line gets steeper. But no forest has room for ever more.")],
       "2.6 times; 142 a year, but 74 at first and 179 at the end", figure=TIGERS),
    WX("Reading the layers", "In a cliff the layers settled at 2 cm in 1000 years. At 30 m below the top there is a fossil fish, at 12 m the tooth of a shark. How old is the fossil fish? How much younger is the tooth?",
       [STEP("plan", "Age = depth ÷ speed of settling. Use the same unit for both."),
        STEP("solve", "$30$ m = 3000 cm, and $3000 \\div 2 = 1500$ thousand years = 1.5 million years."),
        STEP("solve", "The tooth: $1200 \\div 2 = 600$ thousand years."),
        STEP("solve", "$1.5 - 0.6 = 0.9$ million years younger."),
        STEP("check", "This assumes that mud settled equally fast all the time and that nothing was washed away. Scientists check it with other methods.")],
       "1.5 million years; the tooth is 0.9 million years younger",
       your_turn=(1, N(1, "o4", "In another lake 5 cm of mud settle in 1000 years. How old is a bone at a depth of 4 m, in thousands of years?", 80, "", "400/5",
           ["Change 4 m into cm.", "400 cm.", "$400 \\div 5$.", "80 thousand years."], "$400 \\div 5 = 80$ thousand years.")))],
  problems=[
    # ---- Day 1: the five classes ----
    D(1, C(1, "o1", "Which two features do **all** mammals share and no other animals have?", [("Lungs and warm blood", "Birds have both as well."), ("*Hair and milk", "Yes."), ("Four legs and a tail", "Whales have no legs, lizards have both."), ("They live on land and lay no eggs", "Whales live in the sea, and the platypus lays eggs.")],
      ["Think of a whale, a bat and a cow.", "What do their young drink?", "Milk.", "And what covers their skin, at least a little?"], "Hair and milk.")),
    D(1, O(1, "o3", "Put the classes in the order in which their oldest fossils are found, from the oldest to the youngest.", ["Fish", "Amphibians", "Reptiles", "Mammals", "Birds"],
      ["Where did the first vertebrates live?", "In the water.", "Who still needs water for the eggs?", "Amphibians. Birds come last, they stem from reptiles."], "Fish, amphibians, reptiles, mammals, birds.")),
    D(1, N(1, "o4", "About 36,000 of the 74,500 known species of vertebrates are fish. What share is that, in per cent?", 48.3, "%", "36000/74500*100",
      ["Share = part ÷ whole.", "$36\\,000 \\div 74\\,500 = 0.483$.", "Times 100.", "48%."], "$36\\,000 \\div 74\\,500 \\times 100 = 48\\%$: nearly every second vertebrate is a fish.")),
    D(1, S(2, "o1", "Aditi describes frogs. Which line is wrong?", ["They lay their eggs in water.", "Their young have gills and a tail.", "The adults breathe with lungs and through the skin.", "They have a dry skin with scales."], 3, "A dry skin with scales belongs to reptiles. A frog's skin is thin and moist, and it breathes through it.",
      ["How does a frog feel if you touch it?", "Moist and smooth.", "Which class has dry scales?", "Reptiles. So line 4 is wrong."], "Line 4: moist skin, no scales.")),
    D(1, C(2, "o1", "An eel is long and thin like a snake. Why is it a fish and the snake a reptile?", [("The eel lives in water, and no snake does", "Some snakes live in the sea."), ("*The eel has gills and fins, the snake has lungs", "Yes: how they breathe decides."), ("The eel has no backbone", "Both have a long one."), ("The snake is poisonous, and the eel isn't", "Most snakes aren't poisonous, and poison marks no class.")],
      ["Shape is only a way of life.", "How does an eel breathe?", "With gills.", "And a sea snake? It comes up for air."], "Gills and fins: fish. Lungs: reptile.")),
    D(1, X(3, "o1", "A frog and a lizard both have four legs and are cold-blooded, and you can find both in one garden. Why do they belong to two classes? Use this to explain why there are lizards in the desert of Rajasthan, but hardly any frogs.",
      "Their skin and their eggs are different. A frog has a thin moist skin through which it also breathes, and it loses water there all the time. Its eggs have no shell and must lie in water, and its young swim with gills. A lizard has a dry skin with scales that keeps the water in. It breathes only with lungs. Its eggs have a tough shell, and the young lizard has its water with it inside. So a lizard is free from water. In the desert a frog would dry out and would find no pond for its eggs. The few frogs that do live there stay deep in the ground and come out only in the rains.",
      ["Skin: moist and thin against dry with scales.", "Eggs: in water without a shell against on land with a shell.", "Young with gills, or breathing through the skin, against lungs only.", "So a frog would dry out in the desert or find no water for its eggs."],
      ["Touch both in your mind: how does their skin differ?", "Moist and smooth, dry and scaly.", "Where do they lay their eggs?", "In water, and in the sand. So who needs a pond?"],
      "A moist skin and eggs in water tie the frog to water. Dry scales and eggs with a shell set the lizard free.")),
    D(1, N(3, "o4", "A frog lays 4000 eggs in her life. The number of frogs in the pond stays the same over the years, so on average just **two** of them live long enough to have young. What share of the eggs is that, in per cent?", 0.05, "%", "2/4000*100",
      ["Share = part ÷ whole.", "$2 \\div 4000 = 0.0005$.", "Times 100.", "0.05%: one in two thousand."], "$2 \\div 4000 \\times 100 = 0.05\\%$. All the others feed fish, insects, birds and snakes."), ch=True),
    # ---- Day 2: adaptations, fossils, danger ----
    D(2, C(1, "o2", "A camel has very wide, soft feet. What are they good for?", [("They store water for the desert", "Water isn't stored in the feet."), ("*They don't sink into the sand", "Yes: the weight is spread over a large area."), ("They keep the camel warm at night", "Its fur does this."), ("They make it louder, so that the herd can follow", "They make it quieter.")],
      ["What happens if you walk on sand in narrow heels?", "You sink in.", "What changes with a wide sole?", "The pressure is smaller."], "A wide foot spreads the weight.")),
    D(2, LABEL(2, "o2", "The wing of a bat. Name the numbered bones. They are the same as in your arm.", L_WING, WP,
      ["Begin at the body: what is the first part of your arm?", "The upper arm. What comes next?", "The forearm, and then the wrist.", "1 upper arm, 2 forearm, 3 wrist, 4 finger."], "1 upper arm, 2 forearm, 3 wrist, 4 finger.", extra=["rib"])),
    D(2, C(2, "o3", "*Archaeopteryx* had feathers and wings, but also teeth and a long tail of bones. What does this fossil show?", [("That somebody has mixed up two animals", "Several such skeletons have been found, each in one piece."), ("That all birds used to have four wings", "It had two."), ("*That birds come from reptiles", "Yes: it has features of both."), ("That reptiles come from birds", "Reptiles are much older.")],
      ["Which features belong to birds?", "Feathers and wings.", "Which belong to reptiles?", "Teeth and a tail of bones. Who came first?"], "It stands between reptiles and birds, and reptiles are older.")),
    D(2, N(2, "o4", "India has moved about 2800 km away from the Seychelles in 65 million years. How many **centimetres** a year is that on average?", 4.3, "", "2800*100000/65e6",
      ["Change km into cm: 1 km = 100,000 cm.", "$2800 \\times 100\\,000 = 280$ million cm.", "Divide by 65 million years.", "4.3 cm a year, about as fast as your nails grow."], "$280 \\div 65 = 4.3$ cm a year.", tol=0.03)),
    D(2, C(2, "o3", "After the vultures had gone, the number of stray dogs rose, and with it the number of people who got rabies. What links the two?", [("Vultures used to eat dogs", "Vultures eat what is already dead."), ("The dogs took the medicine that was meant for cows", "It wouldn't make them more numerous."), ("*The dead cows that vultures used to eat now fed the dogs", "Yes: more food, more dogs."), ("Nothing: it happened by chance", "Each step can be explained.")],
      ["What do vultures eat?", "Dead animals.", "Who ate them when the vultures had gone?", "Dogs. What does more food do to their number?"], "No vultures, more carcasses, more dogs, more bites.")),
    ADV(2, X(3, "o2", "The fox of the Arctic has small round ears, thick fur and a short nose. The fox of the desert in Rajasthan has large ears, thin fur and a slim body. Explain both with heat. Why would it be wrong to say that the desert fox grew large ears in order to cool itself?",
      "Heat leaves a body through its surface. Thin ears have much surface, and warm blood flows through them. In the cold this would be a loss, so small ears, a short nose and thick fur save heat and food. In the desert the fox has to get rid of heat without losing water by sweating. Large ears work like radiators, and it also hears its prey better with them. But it didn't grow them on purpose. Among the young of every pair some have somewhat larger ears and some have smaller ones, by chance. In the heat those with larger ears got on better and had more young, who had large ears as well. After very many generations all of them had large ears.",
      ["Heat is lost through the surface, and ears have much of it.", "Arctic: small ears save heat. Desert: large ears give it off.", "Differences among the young arise by chance.", "Those who fit better have more young: many generations, no purpose."],
      ["Through what does a body lose heat?", "Through its skin. What do large ears add?", "Much skin with warm blood.", "Who has more young in the heat: those with large or with small ears?"],
      "Large ears give off heat, small ones save it. Nobody planned it: chance makes the differences, and the better fitted have more young.")),
    D(2, C(3, "o3", "Only 20 animals of a species are left, all in one park where nobody hunts them. Why is the species still in great danger?", [("The park is too beautiful, and many visitors disturb them", "That can be forbidden."), ("*They have little variety, and one illness or fire can hit all", "Yes: both are dangers of small numbers."), ("Twenty animals can't find each other in a park", "In one park they can."), ("Animals in parks have no young", "Tigers in parks have many.")],
      ["How many different genes are there in 20 animals?", "Few.", "What happens if an illness comes that one of them can't stand?", "Perhaps none of them can. And what does a fire do to a single park?"], "Few animals mean little variety, and a single accident can end the species. So several parks are needed."), ch=True),
    # ---- Day 3: the model ----
    MODEL(N(1, "o4", "The feathers are 10 mm thick. How many grams of food does the sparrow need a day when the air is at **11 °C**?", 7.5, "", "2.5*(41-11)/10",
      ["Set the air to 11 °C and the feathers to 10 mm.", "Read the orange box at the top.", "The difference is $41 - 11 = 30$ °C.", "7.5 g."], "7.5 g a day: the difference of 30 °C is 1.5 times that at 21 °C.")),
    MODEL(C(2, "o2", "It is 1 °C. The sparrow fluffs up its feathers from 10 mm to **15 mm**. What happens?", [("It gets warmer inside", "It stays at 41 °C."), ("Nothing: feathers only make it look larger", "Read the food again."), ("*It needs about a third less food", "Yes: 6.7 g instead of 10 g."), ("It needs more food for the larger body", "The body is the same, only the layer of air is thicker.")],
      ["Read the food at 10 mm.", "10 g.", "And at 15 mm?", "6.7 g: a third less."], "The thicker layer of air keeps the heat in: 6.7 g instead of 10 g.")),
    D(3, N(2, "o4", "At an air temperature of **30 °C** compare the two in the model (the lizard in the shade, feathers 10 mm). How many times as much food does the sparrow need?", 7.5, "", "3/0.4",
      ["Set the air to 30 °C.", "Sparrow: 3.0 g.", "Lizard: 0.4 g.", "$3 \\div 0.4 = 7.5$."], "$3.0 \\div 0.4 = 7.5$ times as much, although both weigh 25 g.", tol=0.03), usesModel=True),
    D(3, C(2, "o1", "The graph shows the temperature inside two animals. What can you read from it?", [("A is the lizard, because it stays cool", "A stays at 41 °C, and that isn't cool."), ("*A heats itself, and B is as warm as the air", "Yes: A is the sparrow, B the lizard."), ("B is ill, because its temperature keeps changing", "For a lizard this is normal."), ("Both are warm-blooded", "B has no temperature of its own.")],
      ["How warm is A when the air is at 5 °C?", "41 °C.", "And B?", "5 °C. Who heats itself?"], "A level line: warm-blooded. A line that follows the air: cold-blooded."), figure=PLOT((0, 40, "air (°C)", 10), (0, 50, "inside the body (°C)", 10), [dict(line=[[0, 41], [40, 41]], c=2, w=2.8), dict(line=[[0, 0], [40, 40]], c=3, w=2.8), dict(text="A", at=[6, 45], c=2), dict(text="B", at=[16, 23], c=3)], "Temperature inside the body against the temperature of the air. Line A stays at 41 degrees. Line B rises with the air, from 0 to 40 degrees.", w=340, h=220)),
    D(3, K(2, "o4", "Which graph shows the **food** that a sparrow needs, when the air gets warmer from 0 °C to 25 °C?", "food a day (up) against air temperature (across)", ["falling-line", "flat", "rising-line", "hump"], "falling-line",
      "Yes: with each degree the difference gets smaller by the same amount.", {"flat": "This is its temperature, but not its food.", "rising-line": "In the warmth it has to heat less.", "hump": "Try it in the model: the food falls all the way."},
      ["How much food at 0 °C?", "About 10 g.", "And at 25 °C?", "4 g. And in between? It falls evenly."], "The warmer the air, the smaller the difference, and the less food: a falling line.")),
    ADV(3, N(3, "o4", "At 21 °C a sparrow needs 5.0 g a day and a lizard of the same weight 0.21 g. How many lizards can live on what one sparrow eats in a day?", 23.8, "", "5/0.21",
      ["Divide the food of the sparrow by that of the lizard.", "$5.0 \\div 0.21$.", "$500 \\div 21$.", "About 24."], "$5.0 \\div 0.21 \\approx 24$ lizards. That is the price of a warm body.", tol=0.04)),
    D(3, X(3, "o2", "Use the model to compare the sparrow and the lizard on a cold morning of 6 °C and on a warm day of 31 °C. What is good about a warm body, and what is bad about it? Explain why there are no lizards near the South Pole, but penguins are.",
      "At 6 °C the sparrow is at 41 °C and wide awake, but it needs nearly 9 g of food. The lizard is at 6 °C, stiff, and hardly eats anything. At 31 °C both are active, the sparrow needs 3 g and the lizard only 0.4 g. So a warm body lets an animal hunt and flee at any time, at night and in winter, too. The price is food, every day, and without it the animal soon dies. A lizard gets along with very little and can wait for weeks. Near the South Pole it is always cold, so a lizard would never get warm enough to move, and would freeze. A penguin makes its own heat. It has a thick layer of fat and dense feathers, and the sea there is full of fish to pay for it.",
      ["Reads the model for both temperatures.", "Good: active at any time and in any place.", "Bad: needs much food every day.", "South Pole: a lizard never warms up; a penguin heats itself and has fat, feathers and fish."],
      ["How warm is the lizard at 6 °C?", "6 °C, and it can hardly move.", "How much does the sparrow pay for its warmth?", "About 9 g of food. Where does a penguin get its food?"],
      "A warm body works everywhere but needs much food. In endless cold a lizard never wakes up, while a penguin burns fish and is well wrapped up."), ch=True, usesModel=True),
    # ---- Day 4: the investigation ----
    D(4, DATA(2, "o4", "Use your own table. How many birds did you count in ten minutes on average?", "mean", 0, 1, 13, "",
      ["Add up the birds of all days.", "Divide by the number of days.", "Which day was farthest from the mean, and why?", "The mean is {value}."], "The mean is {value} birds in ten minutes.", tol=0.03)),
    D(4, C(2, "o4", "Why do you count at the same hour each day?", [("Birds can read the clock", "Hardly."), ("*Birds are more active at some hours than at others", "Yes: early in the morning you would see far more."), ("You have no time at other hours", "That isn't a reason for the method."), ("So that the numbers are equal every day", "They will differ all the same.")],
      ["When do birds sing and look for food most?", "In the early morning.", "What would happen if you counted at dawn one day and at noon the next?", "You would compare hours and not days."], "The hour changes the number a lot, so it has to stay the same.")),
    TOOL(C(2, "o4", "A flock of about a thousand starlings flies past. How do you estimate their number best?", [("Count them one by one, as fast as you can", "They will be gone before you get to fifty."), ("Say “very many”", "Nobody can work with that."), ("*Count 50, then see how often such a group fits in", "Yes: this is how bird counters do it."), ("Take the number from a book", "The book doesn't know this flock.")],
      ["What can you count quickly?", "A small part.", "How do you get from the part to the whole?", "Ask how many times the part fits into it."], "Count a part, and multiply by how many times it fits.")),
    D(4, X(2, "o2", "Choose a bird that you saw. Describe its beak and its feet, and explain what each of them is good for. If you saw none, take the crow or the kingfisher.",
      "I saw a house sparrow. Its beak is short, thick and pointed like a pair of pliers, and with it it cracks hard seeds. Its feet have three toes in front and one behind, so they close round a twig and hold it even in its sleep. A kingfisher, by contrast, has a long, pointed beak for catching fish, and small weak feet, because it only sits and dives. So from a beak you can guess the food, and from the feet the place where a bird lives.",
      ["Describes the beak.", "Says which food it suits.", "Describes the feet.", "Says for which place or work they are good."],
      ["What shape is the beak: short and thick, long and thin, hooked?", "What can one do with such a tool?", "How do the toes stand?", "Round a twig, flat with webs, or with claws: what for?"],
      "The beak fits the food, the feet fit the place.")),
    ADV(4, M("The table shows how many white-rumped vultures were counted on the same roads in India.",
      [N(2, "o4", "What share of the birds of 1992 was left in 2007, in per cent?", 0.1, "%", "20/20000*100",
         ["Share = part ÷ whole.", "$20 \\div 20\\,000 = 0.001$.", "Times 100.", "0.1%: one in a thousand."], "$20 \\div 20\\,000 \\times 100 = 0.1\\%$."),
       C(3, "o3", "The medicine was forbidden for cattle in 2006. What do the numbers after 2007 tell you?", [("The ban came too late, and the birds are extinct", "There are still some, and not fewer."), ("*The fall has stopped, but the recovery is very slow", "Yes: a pair raises only one chick a year."), ("The birds have come back to their old number", "60 of 20,000 isn't the old number."), ("The ban had no effect at all", "Without it the fall would have gone on.")],
         ["Compare 2007, 2011 and 2015.", "20, 20 and 30.", "And before the ban?", "The number fell to a tenth again and again. What has changed?"], "The fall has stopped. But with one chick a year it takes decades.")],
      table=TABLE(["Year", "Vultures counted"], [["1992", "20,000"], ["2000", "800"], ["2003", "200"], ["2007", "20"], ["2011", "20"], ["2015", "30"]], "Simplified numbers, the same roads each time."))),
    D(4, E(1, "o4", "A pair of sparrows brings its chicks an insect about every 4 minutes, for 14 hours a day. Estimate how many insects that is in the 15 days until they fly, in thousands.", 3.15, "", 1.5, ["How many in an hour?", "15.", "$15 \\times 14 = 210$ a day.", "$210 \\times 15 = 3150$."], "$15 \\times 14 \\times 15 = 3150$ insects for one brood. Gardens with sparrows have fewer pests.")),
    D(4, X(3, "o3", "A town wants to drain a marsh and build a car park on it. The marsh has frogs, herons, dragonflies and a rare turtle. Write to the town council in about eight sentences: what will be lost, what the marsh does for the people, and what could be done instead.",
      "Dear council, please think again before you drain the marsh. Frogs lay their eggs there, and without water there will be no frogs. The herons live on frogs and fish and would go away. The turtle lives in very few places, and where its home is gone it can't be brought back. The marsh is also useful to us. It soaks up heavy rain like a sponge, and without it the streets beside it will flood. It cleans the water that later gets into our wells, and its frogs and dragonflies eat mosquitoes. A car park can be built on the waste ground by the station, or on two floors instead of one. The marsh could get a path and a hide for watching birds, and schools could use it. With kind regards.",
      ["Names at least two species and why they need the marsh.", "Says that a lost species or home can't be brought back.", "Names a use for people: flood, clean water, mosquitoes.", "Suggests another solution."],
      ["Who needs the water, and for what?", "Frogs for their eggs, herons for their food.", "What happens to the rain when the marsh is gone?", "It runs into the streets. Where else could cars stand?"],
      "Frogs, herons and turtle lose their home. The town loses protection from floods, clean water and helpers against mosquitoes. Build elsewhere, or higher."), ch=True)],
  exit=[
    C(1, "o1", "An animal has a dry skin with scales, breathes with lungs and lays its eggs in the sand. Which class?", [("Fish", "Fish have gills."), ("Amphibians", "They have a moist skin."), ("*Reptiles", "Yes."), ("Birds", "Birds have feathers.")],
      ["Scales: which two classes?", "Fish and reptiles.", "Lungs: which of the two?", "Reptiles."], "Dry scales, lungs, eggs on land: a reptile."),
    C(2, "o2", "What is the best explanation for the thick fur of the polar bear?", [("Polar bears wanted to be warm, so they grew it", "No animal can grow fur by wishing."), ("*Bears with thicker fur had more young in the cold, over many generations", "Yes."), ("The cold pulls the hair out of the skin", "It doesn't."), ("Every bear gets thick fur if it is brought to the Arctic", "A bear from the forest can't change its genes.")],
      ["Do all young bears have equally thick fur?", "No, they differ a little.", "Who gets on better in the cold?", "Those with the thicker fur. What do they pass on?"], "Differences by chance, and more young for those who fit."),
    C(2, "o3", "In a cliff that has never been folded, fossil A lies 10 m above fossil B. What do you know?", [("A is older", "Newer layers settle on top."), ("*A is younger", "Yes."), ("Both are of the same age", "Then they would lie in the same layer."), ("A was a bird and B was a fish", "Depth alone doesn't tell you this.")],
      ["Which layer settled first?", "The lowest.", "Which fossil lies lower?", "B, so it is older."], "What lies higher settled later: A is younger."),
    N(2, "o4", "In a park there were 40 tigers in 2010 and 62 in 2022. By how many per cent did their number grow?", 55, "%", "(62-40)/40*100",
      ["Growth = increase ÷ start.", "$62 - 40 = 22$.", "$22 \\div 40 = 0.55$.", "55%."], "$22 \\div 40 \\times 100 = 55\\%$."),
    X(2, "o1", "Why is a bat a mammal although it can fly? And why is a penguin a bird although it can't?",
      "A bat has hair, and its young are born alive and drink milk. Only mammals do this. Its wing is a hand with long fingers and skin between them, and not a wing with feathers. A penguin has feathers and a beak, and it lays eggs with a hard shell. Only birds have feathers. Flying is a way of life and can be found in several groups: insects, birds and bats. So it doesn't decide about the class.",
      ["Bat: hair.", "Bat: milk, or young born alive.", "Penguin: feathers (and hard eggs).", "Flying is a way of life and doesn't decide."],
      ["What covers a bat?", "Hair. And a penguin?", "Feathers.", "Is flying a feature that only one class has?"],
      "Hair and milk: mammal. Feathers: bird. Flying marks no class.")],
  prediction=PRED("air", "A sparrow with feathers 10 mm thick is at 41 °C inside. At **21 °C** outside it needs **5 g** of food a day.",
      "It needs 10 g, twice as much, although the thermometer hasn't fallen to half of anything important. What counts is the **difference** between inside and outside. At 21 °C that is 20 °C, and at 1 °C it is 40 °C, twice as large. Heat then flows out twice as fast, and food has to replace it. Its temperature hasn't changed at all. Now look at the lizard: it is at 1 °C, can't move, and needs nothing.",
      "On the left you see a sparrow and a lizard of the same weight, each with a thermometer for the inside of its body. On the right is the food that each of them needs in a day, for every temperature of the air.",
      frm=21, to=1, set={"coat": 10, "sun": 0}, question="A cold night comes, and the air is at **1 °C**. How much food does the sparrow need now?", caption="The air gets 20 °C colder. What does the sparrow need?"),
  inv=INV("How many birds come past in ten minutes?",
      "The day: 1, 2, 3, 4 and 5", "Number of birds seen in ten minutes",
      ["The same place, with the same view", "The same hour of the day", "The same rule: each bird counts once, unless it has clearly come back"],
      ["Choose a window, a balcony or a bench from which you can see trees or roofs.", "Sit still for two minutes, so that the birds forget you.", "Start a clock. Count all the birds you see or hear in ten minutes.", "For each kind note: size against a sparrow or a crow, colour, beak, and what it is doing.", "Write down the weather as well: sun, wind, rain.", "Do the same at the same hour on four more days.", "Find the names of three of them in a book or with an app."],
      "Never lean out of a window or over a balcony, and don't climb up anywhere. Don't look at the sun, least of all through binoculars. Keep your distance from nests, and don't touch birds that are ill or dead: tell an adult.",
      [("Day", ""), ("Birds in ten minutes", "")],
      "What is the mean? On which day were there fewest, and what was the weather like? Which beaks and feet did you see, and what do they tell you about food and home?"),
  sample=[[1, 14], [2, 9], [3, 12], [4, 17], [5, 13]],
  vocab=[("Vertebrate", "An animal with a backbone."), ("Notochord", "A soft rod along the back, which the backbone replaces in vertebrates."), ("Cold-blooded", "About as warm as its surroundings: fish, amphibians, reptiles."), ("Warm-blooded", "Makes its own heat and keeps one temperature: birds and mammals."),
         ("Adaptation", "A feature that fits a living thing to its surroundings."), ("Fossil", "The remains or the trace of a living thing of long ago, in stone."), ("Extinct", "No living member of the species is left anywhere."), ("Endemic", "Found in one region only, and nowhere else.")],
  judge=J("A brown snake lies in the grass behind the school. Some children shout, and somebody picks up a stone.",
      "Rahul: “Kill it at once. Every snake is dangerous, and it has come here to bite us.”",
      "Sneha: “Stand back, tell an adult, and call the snake helpline. Most snakes here have no poison, and they keep the rats down.”",
      "b", "Sneha is right. Of the roughly 300 species of snakes in India about 60 are venomous, and only a few often bite people. But you can't tell from a distance, so nobody should go near. A snake bites when it feels cornered, and most bites happen to people who try to catch or kill it. A trained person brings it back to the fields. There it eats rats, which would otherwise eat up to a tenth of the harvest. And if somebody is bitten: keep still, and go to a hospital at once."),
  puzzle=("Everybody knows that the dinosaurs died out 66 million years ago, when a rock of ten kilometres hit the Earth. Yet a biologist will tell you that there are more species of dinosaurs today than of mammals, and that you have most likely heard one this morning. Who is right?",
      "Both, in a way. The large dinosaurs are gone. But in China fossils of small dinosaurs have been found that had feathers, although they couldn't fly. They had hollow bones, sat on their nests, and walked on two legs with three toes. Their bones are so much like those of the first birds that there is no sharp border between the two. So biologists count the birds as the branch of the dinosaurs that survived. About 11,000 species of them are alive today, against 6600 of mammals. The crow on your window sill is a dinosaur. This changes how one thinks about sorting. A group is a branch of one large tree with all its twigs, and whoever calls birds something quite different saws one twig off. Look at the foot of a hen some day: three toes in front, with claws and scales. Long ago this was the foot of a hunter."),
  toolkit=("Estimating", "Nobody can count a flock bird by bird. So **count a part**, and see **how many times** that part fits into the whole. First count ten or fifty, and remember how large that group looks. Then lay this picture over the flock in your mind. Write down your estimate **with a range**, such as “about 800, between 600 and 1000”. Practise with rice: throw a handful on a tray, estimate, then count. After ten tries you will be much better than today."),
  unit_set=dict(title="Unit 4 review: the variety of life", intro="Mixed problems from the whole unit: names and ranks, the five kingdoms, microbes, plants, and animals with and without a backbone. Several need ideas from more than one lesson.",
    problems=[
      C(1, "unit", "Which of these belongs to **no** kingdom?", [("The bacterium that makes curd", "It belongs to the Monera."), ("*The virus that causes influenza", "Yes: it has no cells."), ("The sponge on a rock", "It is an animal."), ("The yeast in bread", "It is a fungus.")],
        ["What are all five kingdoms made of?", "Of cells.", "Which one has no cell?", "The virus."], "A virus has no cells.", topic="bio.microbes"),
      O(1, "unit", "Put these groups in order, from the largest to the smallest.", ["Animals", "Vertebrates", "Mammals", "Cats", "Tiger"],
        ["Which group holds all the others?", "Animals.", "Which is a class?", "Mammals. The cats are a family inside it."], "Animals, vertebrates, mammals, cats, tiger.", topic="bio.naming"),
      N(2, "unit", "A key splits its group in half with each question. A book describes 500 kinds of plants. How many questions are enough?", 9, "", "1+8",
        ["$2^8 = 256$. Is that enough?", "No.", "$2^9 = 512$.", "9 questions."], "$2^9 = 512$ is more than 500: 9 questions.", tol=0.001, topic="bio.classifying"),
      C(2, "unit", "What is the same about a fern and a frog?", [("Both have a backbone", "A fern has none."), ("Both make their own food from light and air", "A frog eats insects."), ("*Both live on land but need water to reproduce", "Yes: male cells that swim, and eggs in water."), ("Both are warm-blooded", "Neither is.")],
        ["How do the male cells of a fern reach the egg?", "They swim.", "Where does a frog lay its eggs?", "In water."], "Both are still tied to water when they reproduce.", topic="bio.land-plants"),
      S(2, "unit", "Somebody sorts five finds from a pond. Which line is wrong?", ["One cell with a nucleus and hairs: Protista.", "Threads with walls, no green, on a dead leaf: Fungi.", "A green thread of cells without a nucleus: Plantae.", "Two thin layers, stinging arms, one opening: Animalia."], 2, "Cells without a nucleus belong to the Monera. It is a blue-green bacterium.",
        ["What is the first question in the key?", "Has the cell a nucleus?", "Which line has cells without one?", "Line 3, and they are put with the plants."], "Line 3: no nucleus means Monera, green or not.", topic="bio.naming"),
      N(2, "unit", "An earthworm takes in oxygen through its skin. It is 6 mm thick and 120 mm long. Treat it as a tube: surface = 3.14 × thickness × length. How many square centimetres is that?", 22.6, "", "3.14*0.6*12",
        ["Change mm into cm.", "0.6 cm and 12 cm.", "$3.14 \\times 0.6 \\times 12$.", "22.6."], "$3.14 \\times 0.6 \\times 12 = 22.6$ square centimetres of moist skin, its lung.", topic="bio.soft-animals"),
      X(3, "unit", "A seed, an egg of a lizard and the spore of a mould all have to survive for a while on dry land. Compare them: how many cells are there at the start, what protects each of them, and is there any food inside? Then say what each of them made possible.",
        "The spore of a mould is a single cell with a tough wall and hardly any food. It is so light that the air carries it everywhere, and it only waits for moisture. Because most spores die, the mould makes millions. A seed holds a young plant of many cells, a store of food and a firm coat. It can wait for months and then grow fast. It made plants free from standing water. The egg of a lizard starts as one cell, but it has a large yolk, water and a tough shell. The young animal grows in it as in a small pond. So reptiles could leave the water for good. Seed and egg cost much, so there are only a few. Spores cost little, so there are very many.",
        ["Spore: one cell, tough wall, little food, many of them.", "Seed: young plant, food and coat.", "Lizard's egg: yolk, water and shell.", "Seeds and eggs with a shell made life away from water possible."],
        ["Which of the three is a single cell without much food?", "The spore.", "What is inside a seed, and what inside an egg?", "A young plant with food; yolk and water. What does this make possible?"],
        "Spore: one cell, many of them. Seed: young plant, food, coat. Egg: yolk, water, shell. The last two opened the dry land.", topic="bio.seed-plants"),
      N(3, "unit", "A forest has 300 species of plants, and about 10 species of insects depend on each of them. Suppose 15% of the plants vanish, and with each of them 4 of its 10 insects, which eat nothing else. How many species are lost altogether?", 225, "", "300*0.15+300*0.15*4",
        ["How many plants vanish?", "$300 \\times 0.15 = 45$.", "How many insects go with them?", "$45 \\times 4 = 180$, and $180 + 45 = 225$."], "$45 + 180 = 225$ species. Whoever takes away one species pulls on many threads.", topic="bio.adaptation")]))

set_topics(C18, {"o1": "bio.vertebrates", "o2": "bio.adaptation", "o3": "bio.adaptation", "o4": "bio.vertebrates"})
