"""Grade 9 Biology, X7 Enzymes (ICSE 9, Digestive system in part; IGCSE 5.1; CBSE Class 10 in part).
Two concepts: how an enzyme fits its food and speeds a reaction up; what temperature and acid do to it.
Facts: enzymes are proteins; most human enzymes work best near 37 to 40 °C and are ruined above about 50 °C; amylase likes pH 7, pepsin pH 2, trypsin pH 8;
catalase splits millions of molecules of hydrogen peroxide in a second; the colour enzyme of a Siamese cat works only below about 35 °C.
Written from ICSE's and Cambridge's syllabuses; no textbook was used."""
from lib import *
from draw import P, ar, box, circ, dot, gl, ic, ln, set_topics, sw, tx
from bio import *
from biog9x01 import L_
from biog9x04 import hexa, tube

KILL = "Heat kills enzymes."
USED = "An enzyme is used up when it has done its work."
HOTTER = "The warmer it is, the faster an enzyme works."
ENZC, ENZE, SUBC, SUBE = '#8fb4e6', '#3f6699', '#f2b84b', '#9a6a10'

# ---------- pictures ----------
def enz(x, y, k=1.0, bent=False):
    """An enzyme with its pocket at the top; bent: it has lost its shape."""
    S = [(-44, 6), (-40, 24), (-26, 30), (-20, 26), (-18, 12), (-8, 8), (-4, 14), (4, 14), (8, 8), (18, 12), (20, 26), (26, 30), (40, 24), (44, 6), (36, -20), (12, -32), (-14, -32), (-36, -20)]
    B = [(-50, -2), (-34, 12), (-22, 6), (-10, 20), (2, 10), (12, 24), (22, 8), (38, 14), (50, 0), (38, -12), (44, -26), (20, -22), (6, -34), (-10, -22), (-30, -32), (-36, -14)]
    return [blob(turn(B if bent else S, x, y, 0, k), ENZC, ENZE, 2.2)]
def sub(x, y, k=1.0, cut=0):
    """The food: two halves that fit into the pocket; cut: how far the halves are apart."""
    return ([] if cut else [ln([[x - 4 * k, y + 8 * k], [x + 4 * k, y + 8 * k]], 5, 2.4)]) + [blob(turn([(s * (1 + cut), 16), (s * (1 + cut), 0), (s * (5 + cut), -6), (s * (9 + cut), -7), (s * (17 + cut), -3), (s * (18 + cut), 12), (s * (10 + cut), 19)], x, y, 0, k), SUBC, SUBE, 1.8) for s in (-1, 1)]
STEPS3 = P(160, [*enz(58, 46, .95), *sub(58, 110, .95), ar(58, 98, 58, 82, 4, 2.6), ar(108, 50, 126, 50, 4, 2.6), *enz(174, 46, .95), *sub(174, 60, .95), ar(222, 50, 240, 50, 4, 2.6), *enz(290, 46, .95), *sub(290, 106, .95, 12), ar(276, 82, 268, 94, 2, 2.4), ar(304, 82, 312, 94, 2, 2.4),
            tx('it comes', 58, 146), tx('it fits', 174, 106), tx('it is cut', 290, 146, 2), tx('the same enzyme, again and again', 174, 0, 1)],
            "An enzyme at work in three steps. The food comes to the pocket. It fits into it. It is cut in two and leaves. The enzyme is the same as before and takes the next one.", W=348)
L_ENZ = P(186, [*enz(112, 84, 1.25), *sub(112, 102, 1.25), *sub(252, 104, 1.25, 11), ar(172, 92, 210, 98, 4, 2.8)], "An enzyme with food in its pocket, and beside it the two cut halves. Four things to name.", W=330)
PE = [('enzyme', (40, 22), (88, 66), 'the large blue body', 'It is a protein and isn\'t used up.', []), ('active site', (38, 164), (91, 99), 'the pocket in it', 'Only one kind of food fits in here.', ['pocket']), ('substrate', (168, 168), (124, 116), 'the yellow pair inside', 'This is what the enzyme works on.', ['food']), ('products', (276, 166), (270, 112), 'the two halves that leave', 'This is what comes out.', ['product'])]
HEATC = PLOT((0, 70, "temperature, °C", 10), (0, 100, "speed, % of the best", 25), [dict(line=[[0, 7], [10, 15], [20, 30], [25, 42], [30, 59], [35, 82], [38, 96], [40, 100], [42, 87], [44, 58], [46, 30], [48, 12], [50, 5], [54, 1], [60, 0], [70, 0]], c=1, w=3, smooth=True), dict(text="faster hits", at=[14, 46], c=3), dict(text="loses its shape", at=[57, 46], c=2)], "The speed of a human enzyme against temperature. It rises slowly from 7 per cent at 0 degrees to 100 at 40 degrees. Then it falls steeply: 5 per cent at 50 degrees, and nothing at 60.", w=340, h=220)
def phc():
    def c(best, w): return [[round(best + d * w / 2.5, 2), round(100 * 2.718281828 ** (-(d / 2.5) ** 2), 1)] for d in range(-5, 6) if 0 <= best + d * w / 2.5 <= 11]
    return PLOT((0, 11, "pH (0 is very acid, 7 is neutral)", 1), (0, 100, "speed, % of the best", 25), [dict(line=c(2, 1.4), c=2, w=3, smooth=True), dict(line=c(7, 1.7), c=1, w=3, smooth=True), dict(line=c(8.4, 1.5), c=3, w=3, smooth=True, dash=True), dict(text="pepsin", at=[3.6, 84], c=2), dict(text="amylase", at=[4.5, 62], c=1), dict(text="trypsin", at=[10.1, 84], c=3)], "The speed of three enzymes against pH. Pepsin from the stomach is fastest at pH 2, amylase from spit at pH 7, and trypsin from the small intestine between 8 and 9.", w=340, h=220)
PHC = phc()
SHAPES = P(128, [*enz(66, 62, .95), *enz(174, 62, .95), *enz(284, 62, .95, True), *sub(174, 76, .95), *sub(284, 108, .95), tx('5 °C: slow', 66, 10, 1), tx('37 °C: fast', 174, 10, 3), tx('60 °C: bent', 284, 10, 2)], "The same enzyme at three temperatures. At 5 degrees it has its shape, but little happens. At 37 degrees the food fits in. At 60 degrees it is bent, and the food doesn't fit any more.", W=348)
def race():
    it = []
    for j, (t, s) in enumerate((('37 °C', (1, .7, .35, 0, 0)), ('20 °C', (1, .95, .78, .7, .5)), ('boiled first', (1, 1, 1, 1, 1)))):
        y = 108 - 44 * j; it += [tx(t, 44, y + 6, 1)]
        for i, v in enumerate(s):
            c = ('#22264f', '#3d3f72', '#6a5f7f', '#96784f', '#c98a3a')[min(4, int((1 - v) * 4.9))]; it += [blob(oval(118 + 52 * i, y + 6, 16, 11, 0, 10), c, '#8aa0c0', 1.6)]
    return P(160, it + [tx(f'{2 * i}', 118 + 52 * i, 148) for i in range(5)] + [tx('minutes', 44, 148)], "Drops of starch with spit, tested with iodine every two minutes. At 37 degrees they turn from blue-black to brown within 6 minutes. At 20 degrees they are still darkish after 8 minutes. With boiled spit they stay blue-black.")
RACE = race()

X7 = pack2("X7", year="bio-g9", sim="enzyme", covers=["bio.enzymes", "bio.enzyme-conditions"], prereq=["bio.biomolecules", "bio.enzymes-clean"], focus="tiny tools that fit only one thing",
  outcomes=["I can explain how an enzyme works, with its active site, its substrate and its products.",
            "I can explain why it works best at one temperature, and why heat ruins it.",
            "I can say what acid does, and which enzyme works where in the body.",
            "I can read and work out how fast an enzyme works."],
  hook="Your stomach turns a piece of paneer into soup within three hours. In a laboratory a chemist can do the same. He boils it with strong acid, at more than 100 °C, for a whole day. Your stomach has only 37 °C, and nothing in you boils. How can a body do things so gently and so fast for which a chemist needs fire? And if you have a fever of 42 °C, why is that so dangerous, although it is only five degrees more?",
  reveal="Your body has tools for it: enzymes. Each one is a large, folded protein with a small pocket. One kind of molecule fits into the pocket, and only this one. There it is bent a little, so that it breaks easily, and the next one can come, a thousand times a second or more. With such a tool no fire is needed. But the pocket only works as long as the protein keeps its shape, and heat shakes it loose. At 42 °C the first ones begin to lose their shape, and at 60 °C nearly all are gone, like the white of an egg in the pan. This week you find out what an enzyme can do, and what it can't bear.",
  core="An **enzyme** is a protein that **speeds up** one reaction and isn't used up. Its pocket, the **active site**, fits one **substrate**, as a lock fits one key. The substrate is turned into **products**, and the enzyme is free again. Warmth makes it faster, up to about **40 °C** for ours. Above that it loses its shape for good: it is **denatured**. Cold only slows it down. Each enzyme also has its best **pH**: amylase in the mouth 7, pepsin in the stomach 2, trypsin in the small intestine about 8.",
  chapter=[
    SEC("One pocket, one job",
        "A starch molecule would fall apart by itself in water, but this would take years. **Amylase** in your spit does it within minutes. It is a **catalyst**: it makes a reaction faster without being used up. The secret lies in its shape. In the large protein there is a small pocket, the **active site**. The molecule it works on, the **substrate**, fits in there like a key into a lock. It is held, bent and cut, and the **products** leave. Amylase fits starch. It can do nothing with protein or fat, and not even with cellulose, though that is made of the same glucose. So your body needs thousands of different enzymes.",
        figure=STEPS3),
    SEC("Warmer is faster",
        "Molecules are always moving, and the warmer it is, the faster. So at 20 °C a starch molecule bumps into an amylase more often than at 10 °C, and hits harder. Up to about 40 °C the speed roughly **doubles** for every 10 °C. That is why milk turns sour within hours on the table, and within days in the fridge, for the bacteria in it have enzymes too. **Cold doesn't ruin** an enzyme. It only waits. Frozen peas that thaw go on ageing just where they stopped. So they are dipped in boiling water for a minute before they are frozen.",
        figure=HEATC),
    SEC("Too hot",
        "An enzyme is a long chain of amino acids, folded up into a ball. Only weak bonds hold it in this shape. If it gets too hot, the chain shakes so hard that these bonds break. The pocket gets out of shape, and the substrate doesn't fit any more. The enzyme is **denatured**. The chain is still there, but it doesn't fold back when it cools, just as a boiled egg never gets runny again. Ours begin to suffer above 42 °C. That is why a very high fever has to be brought down. Bacteria in hot springs have enzymes that stand 90 °C. So “too hot” isn't the same for all.",
        figure=SHAPES),
    SEC("Acid and its opposite",
        "The bonds that hold the pocket in shape also depend on the **pH**. Each enzyme has one at which it is best, and that is always the pH of the place where it works. In the mouth it is about 7, and there is **amylase**. When you swallow, it gets into the acid of the stomach, pH 2, and stops. There **pepsin** begins, which cuts protein and likes acid. In the small intestine the juice of the pancreas takes the acid away. At pH 8 **trypsin** goes on with the protein, and a second amylase with the starch. So acid can keep food as well: in pickle with vinegar the enzymes of bacteria stand still.",
        figure=PHC),
    SEC("How to measure it",
        "Mix thin starch water with spit, and test a drop with **iodine** every minute. At first it turns blue-black, then paler, and in the end it stays brown. Now all the starch has been cut. The **shorter** this takes, the **faster** the enzyme. Do this at two temperatures. And do it with spit that was boiled before, as a control: it stays blue-black for ever, because its enzyme has lost its shape. Everything else has to be equal: the same starch, the same amount of spit, the same acid. Or else you don't know what made the difference.",
        figure=RACE)],
  points=["An enzyme is a protein that speeds up one reaction and isn't used up.",
          "Only its own substrate fits into the active site.",
          "Warmth makes it about twice as fast for every 10 °C, up to about 40 °C.",
          "Too much heat, or the wrong pH, bends it out of shape: it is denatured. Cold only slows it.",
          "Amylase: pH 7. Pepsin: pH 2. Trypsin: about pH 8."],
  eqs=[("\\text{substrate} \\xrightarrow{\\ \\text{enzyme}\\ } \\text{products}", "the enzyme comes out as it went in"),
       ("\\text{speed} = \\frac{1}{\\text{time until all is cut}}", "half the time means twice the speed")],
  mis=[(KILL, "An enzyme is a molecule and was never alive, so it can't be killed. Heat bends it out of shape. The right word is: it is denatured."),
       (USED, "It comes out of each reaction as it went in, and takes the next molecule. That is why a tiny amount is enough."),
       (HOTTER, "Only up to a certain point. Above about 40 °C human enzymes lose their shape, and then they do nothing at all.")],
  worked=[
    WX("How fast is it?", "With amylase, starch is cut in 4 minutes at 27 °C and in 2 minutes at 37 °C. How much faster is it at 37 °C? What would you expect at 17 °C, and what at 57 °C?",
       [STEP("plan", "Half the time means twice the speed. In the cold part of the curve use “twice as fast for every 10 °C”."),
        STEP("solve", "From 27 to 37 °C: $4 \\div 2 = 2$, so twice as fast."),
        STEP("solve", "At 17 °C it is half as fast as at 27 °C: $4 \\times 2 = 8$ minutes."),
        STEP("solve", "At 57 °C the rule would say half a minute. But there the enzyme has lost its shape: it never gets done."),
        STEP("check", "A rule holds only in the range where it was found. The curve shows where it ends: a little above 40 °C.")],
       "twice as fast; 8 minutes at 17 °C; never at 57 °C", figure=HEATC,
       your_turn=(1, N(1, "o4", "An enzyme needs 12 minutes at 10 °C. Its speed doubles for every 10 °C. How many minutes does it need at 30 °C?", 3, "", "12/2/2",
           ["How many steps of 10 °C are there from 10 to 30 °C?", "Two.", "After one step: 6 minutes.", "After two: 3 minutes."], "$12 \\div 2 \\div 2 = 3$ minutes."))),
    WX("One enzyme, how many cuts?", "One molecule of an enzyme cuts 1000 substrate molecules in a second. How many does it cut in an hour? Why is a drop of spit enough for a whole chapati?",
       [STEP("plan", "Number = cuts in a second × seconds."),
        STEP("solve", "An hour has 3600 seconds: $1000 \\times 3600 = 3\\,600\\,000$ cuts."),
        STEP("solve", "And in a drop of spit there are millions of millions of such molecules."),
        STEP("check", "If an enzyme were used up after each cut, you would need as much enzyme as starch. Then you would have to eat a plate of enzyme with each plate of rice.")],
       "3.6 million cuts an hour; it isn't used up, so a little is enough", figure=STEPS3),
    WX("Where does it stop?", "A bite of roti with paneer: amylase in the mouth (pH 7), then the stomach (pH 2), then the small intestine (pH 8). Use the curves to say in which place the starch is cut, and in which the protein.",
       [STEP("plan", "Look for each place on the axis, and read which curve is high there."),
        STEP("solve", "Mouth, pH 7: amylase is at its best, and pepsin is at zero. Starch is cut."),
        STEP("solve", "Stomach, pH 2: amylase stops, and pepsin is at its best. Protein is cut."),
        STEP("solve", "Small intestine, pH 8: trypsin for the protein, and amylase from the pancreas for the rest of the starch."),
        STEP("check", "In between there is a break for the starch: for three hours nothing cuts it. That fits: a test of stomach juice still shows starch.")],
       "mouth: starch; stomach: protein; small intestine: both", figure=PHC),
    WX("The pineapple jelly", "On a packet of jelly (gelatine, a protein) it says: “Don't use fresh pineapple. Tinned pineapple is fine.” Explain it.",
       [STEP("plan", "What could be in fresh pineapple, but no longer in tinned fruit?"),
        STEP("solve", "Gelatine holds the jelly together, and it is made of long protein chains."),
        STEP("solve", "Fresh pineapple has an enzyme that cuts protein. So the jelly never sets."),
        STEP("solve", "Tinned fruit has been heated to keep it. Its enzyme is denatured."),
        STEP("check", "Then pineapple that you have boiled yourself should work too, and it does. And raw papaya makes meat tender for the same reason.")],
       "an enzyme cuts the gelatine; in tinned fruit heat has denatured it", figure=SHAPES)],
  problems=[
    # ---- Day 1: how it works ----
    D(1, LABEL(1, "o1", "An enzyme at work. Name the four things.", L_ENZ, PE,
      ["What is the large body called?", "The enzyme, and its pocket is the active site.", "What lies in the pocket?", "The substrate. What leaves are the products."], "Enzyme, active site, substrate, products.", extra=["cell wall"])),
    D(1, C(1, "o1", "What are enzymes **made of**?", [("Starch", "This is what amylase cuts."), ("Fat", "Fats have no pockets."), ("*Protein", "Yes: folded chains of amino acids."), ("Minerals", "Some have a metal atom inside, but most of it is protein.")],
      ["Which molecules can have thousands of different shapes?", "Chains of 20 kinds of links.", "What are these links called?", "Amino acids."], "Protein. Only proteins can have so many different shapes.")),
    D(1, C(2, "o1", "Amylase cuts starch, but leaves paper (cellulose) alone. Why?", [("Paper is too dry for it", "It doesn't work on wet paper either."), ("*Cellulose doesn't fit into its active site", "Yes: its joints are turned the other way."), ("Cellulose isn't made of glucose", "It is, just like starch."), ("It is used up before it gets to the paper", "It isn't used up at all.", USED)],
      ["What must fit for an enzyme to work?", "The substrate into the pocket.", "Are the joints the same in starch and cellulose?", "No."], "The shape doesn't fit. Termites and cows need bacteria that have another enzyme.")),
    D(1, S(2, "o1", "Nisha writes about enzymes. Which line is wrong?", ["An enzyme speeds up a reaction.", "Each enzyme fits only one kind of substrate.", "After the reaction the enzyme is used up.", "The products leave the active site."], 2, "The enzyme comes out unchanged and takes the next molecule.",
      ["What happens to scissors when they have cut paper?", "They can cut again.", "And an enzyme?", "It is free for the next one."], "Line 3: it isn't used up.")),
    D(1, N(2, "o1", "One molecule of catalase splits 4 million molecules of hydrogen peroxide a second. How many **million** does it split in one minute?", 240, "", "4*60",
      ["How many seconds has a minute?", "60.", "$4 \\times 60$.", "240."], "$4 \\times 60 = 240$ million. It is one of the fastest enzymes, and it foams when you put peroxide on a wound.")),
    D(1, F(C(3, "o1", "You double the amount of starch, but not the amount of enzyme. All of it is to be cut. What happens?", [("It takes the same time, as enzymes work at once", "Each one can hold only one molecule at a time."), ("*It takes about twice as long", "Yes: the same tools have twice as much work."), ("Half of the starch is left over for ever", "The enzyme isn't used up, it just goes on.", USED), ("It goes twice as fast as before", "The number of tools is the same.")],
      ["How many molecules fit into one pocket at once?", "One.", "How many pockets are there now?", "As many as before. And how much work?"], "About twice as long. Only with twice the enzyme would it take the same time."), figure=STEPS3)),
    D(1, X(3, "o1", "Washing powders contain enzymes. Explain, with what you know about locks and keys, why a good powder has at least three different ones. Why does a pinch of each do for a whole wash, and why does the packet say: 30 to 40 °C, and not for wool or silk?",
      "Stains are made of different things: egg and blood are protein, sauce and porridge hold starch, and ghee is fat. One enzyme fits only one kind of substrate. So you need one that cuts protein, one for starch and one for fat. A pinch is enough, because an enzyme isn't used up. Each molecule cuts one stain molecule after the other, thousands a second, for the whole wash. At 30 to 40 °C these enzymes work fast, and they keep their shape. In hotter water many of them would be denatured and would do nothing, and in cold water they would be slow. Wool and silk are proteins themselves. The enzyme can't tell the egg from the jumper, and would make holes in both. Cotton is cellulose, and none of the three fits that.",
      ["Different stains: protein, starch, fat.", "Each enzyme fits only one of them.", "It isn't used up, so a little is enough.", "Heat denatures it; wool and silk are protein."],
      ["What are stains made of?", "Protein, starch or fat.", "Can one key open three locks?", "No. And what is wool made of?"],
      "Three kinds of stain need three keys. They aren't used up. Too hot would denature them, and wool and silk are protein and would be cut as well."), ch=True),
    # ---- Day 2: temperature and pH ----
    D(2, F(C(1, "o2", "At about which temperature is the enzyme in the graph **fastest**?", [("0 °C", "There it is very slow."), ("20 °C", "There it reaches less than a third."), ("*40 °C", "Yes."), ("60 °C", "There it does nothing any more.")],
      ["Look for the top of the curve.", "Go straight down to the axis.", "It is between 35 and 45.", "40."], "At about 40 °C, close to the temperature of the body."), figure=HEATC)),
    D(2, C(2, "o2", "Juice is kept in the freezer for a month and then warmed to 30 °C. What do its enzymes do?", [("*They work again as before", "Yes: cold only slows them."), ("Nothing, they were killed by the frost", "They were never alive, and cold doesn't bend them.", KILL), ("Nothing, they were used up in the cold", "They hardly worked at all there.", USED), ("They work much faster than ever", "They are the same as before.")],
      ["What does cold do to the shape?", "Nothing.", "What does it do to the speed?", "It gets very slow. And when it is warm again?"], "They go on as if nothing had happened.")),
    D(2, C(2, "o2", "An enzyme was at 60 °C for ten minutes. Then it is cooled to 37 °C. Why does it **still** not work?", [("It needs some time to get warm again", "It is at its best temperature."), ("*Its pocket has lost its shape for good", "Yes: it is denatured."), ("It is dead", "A molecule can't die.", KILL), ("All of it has gone up in steam", "Proteins don't evaporate.")],
      ["What happened at 60 °C?", "The folds came apart.", "Does a boiled egg get runny when it cools?", "No."], "It is denatured, and cooling doesn't fold it back.")),
    D(2, F(C(2, "o3", "At **pH 2** only one of the three enzymes works. Which one, and where in the body is that?", [("Amylase, in the mouth", "The mouth has about pH 7."), ("*Pepsin, in the stomach", "Yes."), ("Trypsin, in the small intestine", "There it is about pH 8."), ("Trypsin, in the stomach", "At pH 2 its curve is at zero.")],
      ["Find 2 on the axis.", "Which curve is high there?", "The first one: pepsin.", "Where is it that sour?"], "Pepsin in the stomach, where there is hydrochloric acid."), figure=PHC)),
    D(2, N(2, "o4", "At 20 °C an enzyme reaches 30% of its best speed, and at 30 °C 59%. How many **times** as fast is it at 30 °C?", 1.97, "", "59/30",
      ["Divide the larger by the smaller.", "$59 \\div 30$.", "About 2.", "This fits the rule for 10 °C."], "$59 \\div 30 \\approx 2$: twice as fast for 10 °C more.", tol=0.05)),
    D(2, C(3, "o3", "Pickles with vinegar (pH 3) keep for months without a fridge. What does the acid do?", [("It eats all the bacteria up", "It doesn't eat anything."), ("It makes the vegetables harder than bacteria can bite", "Bacteria don't bite."), ("*It stops the enzymes of the bacteria, so they can't grow", "Yes."), ("It takes all the water out of the jar", "There is plenty of water in it.")],
      ["What do bacteria need to live and grow?", "Enzymes.", "At which pH do most of these work?", "Near 7. And at pH 3?"], "At pH 3 most of their enzymes stand still, and some are denatured.")),
    D(2, X(3, "o2", "Before vegetables are frozen, factories put them into boiling water for one minute and then into ice water. Explain why both steps are done. What would happen without the first, and what if the boiling lasted ten minutes?",
      "Vegetables are full of their own enzymes. These go on working after the harvest: they turn sugar into starch, break down vitamin C and colour, and make the peas taste like hay. Cold only slows them down and doesn't stop them altogether. So without the first step the peas would still lose taste and colour in the freezer over the months, and when they thaw, the enzymes would be as busy as before. One minute in boiling water denatures them, and kills many germs as well. The ice water stops the cooking at once, so that the peas stay firm. If the boiling lasted ten minutes, the enzymes would be just as denatured, but the cell walls would get soft, and much of the vitamin C would be destroyed or go into the water. So it has to be just long enough for the enzymes.",
      ["The vegetables' own enzymes spoil taste, colour and vitamins.", "Cold only slows enzymes.", "A minute of heat denatures them.", "Ice water stops the cooking; ten minutes would cost vitamin C."],
      ["What is still working in a picked pea?", "Its enzymes.", "Does freezing ruin them?", "No, it only slows them. And boiling?"],
      "Heat denatures the enzymes that would go on spoiling the peas even in the cold. Ice water stops the cooking. Ten minutes would cost firmness and vitamin C."), ch=True),
    # ---- Day 3: the model ----
    MODEL(N(1, "o4", "Set amylase, pH 7 and 27 °C. What **per cent** of its best speed does it reach?", 48, "%", "48",
      ["Choose amylase.", "Set pH to 7 and the temperature to 27 °C.", "Read the green box.", "48."], "48%, about half.", tol=0.05)),
    MODEL(C(2, "o3", "Switch to **pepsin** and leave pH 7 and 37 °C. What must you change so that it works?", [("Make it warmer", "At pH 7 it does nothing at any temperature."), ("*Bring the pH down to about 2", "Yes."), ("Bring the pH up to about 10", "Then it is even further from its best."), ("Make it colder", "37 °C is already near its best.")],
      ["In which organ does pepsin work?", "In the stomach.", "What is special there?", "It is very acid. So where do you move the pH?"], "To pH 2: then it goes up from 0 to 93%.")),
    MODEL(C(2, "o2", "Switch on “boiled before” for amylase at 37 °C and pH 7. What does the model show?", [("It works more slowly than before", "Look at the number: it is 0."), ("It needs some minutes, and then it works", "It doesn't come back."), ("*It does nothing, whatever you set", "Yes: its shape is gone."), ("It works, but only in acid", "Try it: nothing.")],
      ["Read the speed.", "0%.", "Change temperature and pH.", "Still 0."], "Nothing at any setting. It is denatured.")),
    D(3, K(2, "o2", "You warm an enzyme slowly from 10 °C to 70 °C. Which graph shows its **speed**?", "speed (up) against temperature (across)", ["hump", "rising-curve-up", "falling-line", "flat"], "hump",
      "Yes: faster and faster up to about 40 °C, and then it falls steeply.", {"rising-curve-up": "This is how it begins. But what happens above 40 °C?", "falling-line": "In the cold part it gets faster.", "flat": "Temperature matters a great deal."},
      ["What happens between 10 and 40 °C?", "It gets faster.", "And above that?", "It loses its shape. So up, and then?"], "Up and then down again, and the fall is steeper than the rise.")),
    D(3, F(N(2, "o4", "Look at the drops. At 37 °C the starch is gone after 6 minutes. At 20 °C it takes three times as long. How many **minutes** is that?", 18, "", "6*3",
      ["At 37 °C: 6 minutes.", "Three times as long.", "$6 \\times 3$.", "18."], "$6 \\times 3 = 18$ minutes, so you would have to go on dropping for a while."), figure=RACE)),
    D(3, C(3, "o3", "A man takes tablets that make his stomach less acid: pH 5 instead of 2. What will most likely happen to his meal of egg?", [("The egg is digested faster, as less acid is in the way", "Pepsin needs the acid."), ("*The stomach hardly cuts it, but the intestine does", "Yes: trypsin does the work."), ("The protein can't be digested at all any more", "Trypsin and others work later."), ("Amylase takes over and cuts the protein", "It fits only starch.")],
      ["What does pepsin do at pH 5?", "Look at the curve: about 1%.", "Is there another enzyme for protein?", "Trypsin, in the small intestine. So is the protein lost?"], "Pepsin stands still, and trypsin has to do it alone. The acid also kills germs, so he catches a stomach bug more easily.")),
    D(3, X(3, "o2", "Find with the model how fast amylase is at 37, 40, 42, 45, 47 and 50 °C. Then explain why doctors worry about a fever of 41 °C, although the enzyme is fastest close to there.",
      "I read about 93, 100, 87, 42, 19 and 5%. So the top is at 40 °C, and only five degrees further less than half is left. At 41 °C most enzymes are still working fast. But it is like standing at the edge of a cliff. One or two degrees more, and they lose their shape one after the other, and this can't be undone. Not all enzymes are equally tough. Some of the thousands in our cells give way even earlier, above all in the brain. Besides, reactions in the body have to fit together. If some run faster and others already slower, things get out of step. And the body needs more water and more oxygen in a fever. A little fever helps against germs, and need not always be brought down. But at 40 °C and more a doctor should be asked, and above 41 °C it is an emergency.",
      ["About 93, 100, 87, 42, 19, 5%.", "The fall is steep: 40 to 45 °C halves it.", "Denaturing can't be undone.", "41 °C is close to the edge; some enzymes give way earlier."],
      ["Read the numbers from 37 to 50 °C.", "Where is the top?", "At 40 °C. And how much is left at 45 °C?", "42%. Does it come back when the fever is over?"],
      "93, 100, 87, 42, 19 and 5%. 41 °C is at the edge of a steep fall, and what has lost its shape doesn't come back."), ch=True, usesModel=True),
    # ---- Day 4: your own results ----
    D(4, DATA(2, "o4", "Use your own table. Plot the cool time against the warm time for each try, and draw the best line through **zero**. How many **times** as long does the enzyme need in the cool?", "slope0", 0, 1, 2.9, "",
      ["Warm time goes across, cool time goes up.", "The line has to go through zero.", "Gradient = cool ÷ warm.", "The gradient is {value}."], "About {value} times as long.", tol=0.12)),
    D(4, C(2, "o4", "In one of your cups the iodine **never** stopped turning blue-black. In which one, and why is this useful?", [("In the warm one: it was too hot for it", "37 °C is fine for it."), ("In the cool one: cold ruins it", "It only takes longer there."), ("*In the one with boiled spit: it is the control", "Yes: it shows that the enzyme did the work."), ("In all of them: starch can't be cut", "In two of them it was.")],
      ["What does boiling do to an enzyme?", "It denatures it.", "So what is left in this cup?", "Starch. What does this prove?"], "Without a working enzyme the starch stays. So it wasn't the water or the warmth that cut it.")),
    TOOL(C(2, "o4", "You want to compare the enzyme at 20 °C and at 37 °C. What must be **the same** in both cups?", [("The temperature", "This is what you change."), ("The time until the starch is gone", "This is what you measure."), ("*The amount of starch and the amount of spit", "Yes."), ("Nothing, as long as both are written down", "Then two causes are mixed up.")],
      ["What do you change?", "The temperature.", "What do you measure?", "The time. And everything else?"], "One thing is changed, one is measured, and all the rest is kept equal.")),
    D(4, E(2, "o4", "An adult makes about 1 mL of spit a minute for 16 waking hours. Estimate how many **litres** this is in a day.", 1, "", 1.6, ["How many minutes are 16 hours?", "$16 \\times 60 = 960$.", "So about 960 mL.", "In litres?"], "$960$ mL, about 1 litre a day. All of it is swallowed and taken back in the gut.")),
    D(4, M("Small cubes of egg white lie in four tubes at 37 °C. After a day somebody looks at them.",
      [C(2, "o3", "Why is the egg gone only in tube **C**?", [("Acid alone dissolves egg", "Tube B has acid, and the egg is still there."), ("Pepsin alone is enough", "Tube A has pepsin, and hardly anything happened."), ("*Pepsin works only together with acid", "Yes."), ("Egg dissolves in warm water by itself", "Tube D shows that it doesn't.")],
         ["Compare A and C.", "Both have pepsin. What is different?", "The acid.", "And B has acid without pepsin."], "Pepsin needs acid. Each alone does next to nothing."),
       N(1, "o4", "What share of the egg is left in tube A, in per cent, if 9.5 g of 10 g are left?", 95, "%", "9.5/10*100",
         ["Share = left ÷ beginning.", "$9.5 \\div 10$.", "0.95.", "95%."], "$9.5 \\div 10 = 95\\%$.")],
      table=TABLE(["Tube", "What is in it", "Egg after a day"], [["A", "pepsin, water", "nearly all there"], ["B", "acid, water", "all there, a little soft"], ["C", "pepsin, acid", "gone"], ["D", "water", "all there"]]))),
    D(4, C(1, "o2", "What does **denatured** mean?", [("Cooled down", "Then it is only slow."), ("*Bent out of shape for good", "Yes: the pocket doesn't fit any more."), ("Used up by too much work", "It isn't used up.", USED), ("Cut into single amino acids", "The chain is still whole.")],
      ["Is the chain still there?", "Yes.", "What is different?", "Its folds."], "The chain is whole, but its shape is lost, and with it the pocket.")),
    D(4, X(3, "o3", "Somebody sells “enzyme water” against bad skin and says: “Drink a glass each day, and the enzymes will go into your skin.” Check this claim with what you know about enzymes and about digestion.",
      "Enzymes are proteins. What I drink gets into the stomach first. There it has a pH of about 2, and most enzymes are denatured at once. Then pepsin and later trypsin cut them into amino acids, like any other protein from dal or egg. Only the amino acids get into the blood. From there the body builds its own proteins, in the order that stands in its own genes. So no enzyme from the glass can reach the skin, and even if one got there, it would fit only its own substrate, and nobody says which that should be. Besides, in water on a shelf an enzyme soon loses its shape. What I would be paying for is water with a trace of protein. To convince me, they would have to show a test with two large groups, where one gets plain water without knowing it.",
      ["Enzymes are proteins: acid denatures them.", "They are digested into amino acids.", "They don't get into the skin as enzymes.", "It would take a fair test with a group on plain water."],
      ["What are enzymes made of?", "Protein.", "What does the stomach do with protein?", "It denatures and cuts it. So what gets into the blood?"],
      "They are proteins: the acid denatures them, and pepsin and trypsin cut them into amino acids. None gets to the skin. Only a fair test with plain water as a control would count."), ch=True)],
  exit=[
    C(1, "o1", "The pocket of an enzyme into which its substrate fits is called …", [("the product", "This is what comes out."), ("*the active site", "Yes."), ("the nucleus", "This is part of a cell."), ("the catalyst", "This is the enzyme as a whole.")],
      ["Where is the substrate held?", "In the pocket.", "It is where the work is done.", "The active site."], "The active site."),
    C(2, "o2", "What happens to human enzymes at **5 °C**?", [("They are denatured", "Only heat or the wrong pH does this."), ("They are killed", "They aren't alive.", KILL), ("*They work, but slowly", "Yes."), ("They work at their fastest", "This is at about 40 °C.")],
      ["Look at the left end of the curve.", "Is the speed zero?", "No, but low.", "And when it is warmed again?"], "Slow, but whole. Warm them and they work as before."),
    C(2, "o3", "Why does amylase **stop** in the stomach?", [("The stomach is too warm for it", "It is 37 °C everywhere in there."), ("There is no starch in the stomach", "The roti has just come in."), ("*It is far too acid for it there", "Yes: pH 2."), ("It has been used up in the mouth", "It isn't used up.", USED)],
      ["Which pH does amylase like?", "7.", "Which pH has the stomach?", "2."], "At pH 2 it loses its shape."),
    N(2, "o4", "An enzyme needs 16 minutes at 7 °C. Its speed doubles for every 10 °C. How many minutes does it need at 27 °C?", 4, "", "16/2/2",
      ["How many steps of 10 °C?", "Two.", "$16 \\div 2 = 8$.", "$8 \\div 2 = 4$."], "$16 \\div 4 = 4$ minutes."),
    X(2, "o1", "Explain with the picture of lock and key why there are thousands of different enzymes in your body, and why you need only a little of each.",
      "An enzyme has a pocket with a certain shape, and only one kind of molecule fits into it, as a key fits only its own lock. In the body thousands of different reactions have to happen, so there must be thousands of different enzymes. But each one isn't used up. When the substrate has been changed, the products leave, and the pocket is free for the next one, often a thousand times a second. So a little of each does a lot of work.",
      ["Each enzyme fits only one substrate.", "Many reactions need many enzymes.", "It isn't used up.", "It works again and again, very fast."],
      ["How many keys fit one lock?", "One.", "How many different reactions are there in the body?", "Thousands. And what happens to the enzyme afterwards?"],
      "One pocket fits one substrate, so many are needed. None is used up, so a little is enough.")],
  prediction=PRED("temp", "Amylase cuts starch. At 27 °C it reaches **48%** of its best speed, and it has got faster with every degree so far. At 37 °C it is 93%. Now the tube is put into a bath of **57 °C**.",
      "0%! Twenty degrees more, and it does nothing at all. Up to about 40 °C warmth helps, because the molecules meet more often. Above that the enzyme itself is shaken until it loses its shape, and the pocket doesn't fit any more. This can't be undone: switch on “boiled before” and cool it down as far as you like. Then find out which pH pepsin needs.",
      "You see enzymes with their pockets and starch molecules that come and are cut. On the right is the curve of speed against temperature, with a dot for where you are.",
      frm=27, to=57, set={"kind": 0, "ph": 7, "boiled": 0}, question="With every 10 °C it has become about twice as fast. What per cent of its best speed does it reach at 57 °C?", caption="From 27 °C to 57 °C with amylase at pH 7."),
  inv=INV("How much faster does your spit cut starch when it is warm?",
      "Temperature: warm water (about 37 °C) or cool water (about 20 °C)", "Minutes until iodine stays brown",
      ["The same starch water, 2 tablespoons", "The same amount of spit, 1 teaspoon, from one person", "One drop on the plate every half minute, with the same iodine"],
      ["An adult boils half a teaspoon of flour or cornflour in a glass of water for a minute, and lets it cool.", "Rinse your mouth. Then collect a few teaspoons of your own spit in a cup, and add as much water.", "Put a row of iodine drops (from the chemist, thinned with water) onto a white plate.", "Put 2 tablespoons of starch water into a small cup, and stand it in a bowl of warm water, like a baby's bath.", "Add 1 teaspoon of spit, stir, and start the clock.", "Every half minute take one drop out and put it into an iodine drop. Stop when the iodine stays brown. Write down the minutes.", "Do the same with a cup in cool water. Repeat both three more times.", "Control: boil some of the spit for a minute, let it cool and try it in warm water for 15 minutes."],
      "Use only your own spit, and don't share it. Don't do this when you are ill. Only an adult boils things. Iodine stains, and mustn't get into the mouth. Wash everything with soap afterwards.",
      [("Warm, about 37 °C", "min"), ("Cool, about 20 °C", "min")],
      "How many times as long did it take in the cool? Which colours did you see in between? What happened with the boiled spit, and what does it prove? Why must the starch water be cool before the spit goes in?"),
  sample=[[3, 9], [3.5, 10], [4, 11.5], [3, 8.5]],
  vocab=[("Enzyme", "A protein that speeds up one reaction and isn't used up."), ("Catalyst", "Anything that speeds up a reaction without being used up."), ("Active site", "The pocket of an enzyme."), ("Substrate", "The molecule that an enzyme works on."),
         ("Product", "What comes out of a reaction."), ("Denatured", "Bent out of shape for good."), ("Amylase", "Cuts starch. In spit and from the pancreas."), ("Pepsin", "Cuts protein, in the acid of the stomach.")],
  judge=J("A washing powder has been forgotten on a hot tin roof in May, at 70 °C. It doesn't clean well any more.",
      "Rishi: “I'll put it into the fridge for a day. Then the enzymes will recover.”",
      "Aditi: “They have lost their shape. Cooling doesn't fold them back.”",
      "b", "Aditi is right. Above about 60 °C most of these enzymes are denatured, and that is for good, like a boiled egg. In the fridge they would only have stayed fresh if they had been put there before. The soap in the powder still works. What is lost is what the enzymes did: egg, blood and sauce. That is why such packets say: keep cool and dry.", mis=KILL),
  puzzle=("A Siamese kitten is born nearly white. After some weeks its ears, its nose, its paws and the tip of its tail turn dark brown, while the body stays cream-coloured. Cats that live in cold rooms get darker than those that sleep by the stove. A researcher once shaved a small patch on the back of such a cat and kept it cool with an ice pack while the fur grew back. The new hair was dark. Before she was born, every kitten was white from nose to tail. What has all this to do with a broken enzyme?",
      "The brown colour is made by an enzyme. In Siamese cats it has a small fault in its chain, and so it can't bear warmth: above about 35 °C it loses its shape and makes no colour. In most of the cat's body it is 38 °C, so the fur stays pale. But ears, nose, paws and tail are far out and a few degrees cooler. There the enzyme keeps its shape and works. Inside the mother it is warm everywhere, and so the kittens are born white. The cooled patch on the back grew dark for the same reason. You could call such a cat a living thermometer: its fur shows where it is cold. The same gene is found in Himalayan rabbits and in some mice. A single wrong amino acid in a chain of about 500 is enough for all this."),
  toolkit=("Planning an investigation", "In your test with spit there are many things that could change the time: how warm it is, how much starch, how much spit, how acid. Choose **one** that you change, here the temperature. Choose one that you **measure**, here the time. Keep **all the others** equal, and write them down. And think of a **control** that should show nothing: boiled spit. If the starch disappears there as well, then something other than the enzyme is at work, and you have to look for your mistake before you believe your result."))

set_topics(X7, {"o1": "bio.enzymes", "o2": "bio.enzyme-conditions", "o3": "bio.enzyme-conditions", "o4": "bio.enzyme-conditions"})
