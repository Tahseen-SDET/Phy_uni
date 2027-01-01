"""Grade 9 Biology, C19 The water, carbon and oxygen cycles (NCERT Class 9 Ch 13; IGCSE 19.3).
Two concepts: Earth's spheres and the water cycle; the carbon and oxygen cycles.
Facts: 97.5% of the water is salty, 2.5% fresh, of that 69% ice; the air holds 13,000 cubic kilometres, and 505,000 fall as rain and snow each year; the air
holds about 900 Gt of carbon (425 ppm in 2025, 2.13 Gt for 1 ppm), land plants take about 130 Gt a year, the sea exchanges about 80 Gt, burning adds about 10 Gt, and
46% of what is added stays in the air; Mauna Loa: 317 ppm in 1960, 326 in 1970, 339 in 1980, 354 in 1990, 370 in 2000, 390 in 2010, 414 in 2020, 427 in 2025.
Written with NCERT's Chapter 13 (Exploration, 2026-27) at hand."""
from lib import *
from draw import P, ar, box, circ, dim, dot, gl, ic, ln, set_topics, sw, tx
from bio import *
from life import *
from math import cos, pi, sin

AWAY = "Water that we use is used up and gone."
NIGHT = "Plants only make oxygen, and never carbon dioxide."
HALF = "If we burn only half as much, the carbon dioxide in the air goes down."
SEA, ICEC, LAND, ROCK = '#8cc8e6', '#f4f9fd', '#b9d68a', '#b98f63'

# ---------- pictures ----------
def cloud_(x, y, k=1.0, c='#e6edf6', e='#8fa3bd'): return B([(-34, -8), (-38, 4), (-26, 12), (-16, 20), (0, 22), (12, 16), (26, 16), (38, 4), (34, -8), (0, -11)], x, y, 0, k, c, e, 1.8)
def land(x0=6, x1=346, sea=116):
    """Mountain with ice, hill, and the sea on the right."""
    return [sw(x1 - sea, 6, sea, 62, SEA), blob([(x0, 20), (x0, 84), (x0 + 30, 116), (x0 + 58, 160), (x0 + 84, 122), (x0 + 128, 92), (x0 + 176, 84), (x1 - sea - 14, 76), (x1 - sea + 8, 58), (x1 - sea + 18, 20), (x0 + 120, 10)], LAND, '#7f9a5a', 2), blob([(x0 + 40, 132), (x0 + 58, 160), (x0 + 74, 137), (x0 + 64, 142), (x0 + 56, 134), (x0 + 48, 141)], ICEC, '#8fb6d6', 1.6), blob([(x0 + 2, 14), (x0 + 2, 46), (x0 + 110, 42), (x1 - sea - 10, 38), (x1 - sea + 12, 16), (x0 + 120, 11)], ROCK, None)]
def spheres():
    it = [*land(), cloud_(186, 164, .8), *pine(150, 88, .36), *pine(172, 86, .42), *carp(300, 34, .4)]
    it += [*name('ice: cryosphere', 20, 188, (62, 150), 'start'), *name('air: atmosphere', 236, 188, (196, 170), 'start'), *name('water: hydrosphere', 236, 96, (290, 58), 'start'), *name('living things: biosphere', 196, 128, (176, 112), 'start'), tx('rock and soil: geosphere', 108, 22)]
    return P(204, it, "A landscape with the five spheres of the Earth: ice on a mountain is the cryosphere, the air the atmosphere, the sea the hydrosphere, trees and fish the biosphere, rock and soil the geosphere.", W=376)
SPH = spheres()
def water(words=True):
    it = [*land(), cloud_(118, 176, .82), cloud_(268, 180, .7), *pine(158, 86, .4), *pine(178, 84, .46), *[L([(98 + i * 12, 158 - (i % 2) * 5), (95 + i * 12, 148 - (i % 2) * 5)], 0, 0, 0, 1, '#3f8fdc', 2.4) for i in range(5)], ar(296, 74, 288, 156, 1, 2.6), ar(318, 74, 312, 160, 1, 2.6), ar(180, 124, 200, 162, 3, 2.6), ar(238, 186, 164, 184, 5, 2.4), L([(112, 96), (150, 82), (196, 76), (232, 66)], 0, 0, 0, 1, '#3f8fdc', 4), ar(98, 84, 110, 52, 1, 2.2), L([(112, 44), (160, 40), (214, 38), (236, 30)], 0, 0, 0, 1, '#3f8fdc', 2.6)]
    if words: it += [tx('evaporation', 304, 62 - 14), tx('condensation', 268, 200), tx('rain, snow', 62, 190), tx('from leaves', 226+8, 140, 3), tx('run-off', 184, 62), tx('groundwater', 130, 22)]
    return it
WATER = P(212, water(), "The water cycle. Water evaporates from the sea and from the leaves of trees. It condenses to clouds, which the wind drives over the land. Rain and snow fall. Part of the water runs off over the ground to the sea, and part seeps down and becomes groundwater.", W=362)
L_WAT = P(212, water(False), "The water cycle with numbered arrows.", W=362)
WP_ = [('evaporation', (340, 112), (316, 112), 'the two arrows that rise from the sea', 'Water becomes a gas without boiling.', ['evaporates', 'evaporating']), ('condensation', (330, 192), (284, 184), 'the cloud above the sea', 'Gas becomes tiny drops again.', ['condensing', 'cloud formation']), ('rain', (62, 176), (98, 152), 'the short blue lines under the cloud', 'It falls when the drops have become heavy.', ['precipitation', 'rainfall', 'snow']), ('run-off', (206, 102), (190, 77), 'the thick blue line on the ground', 'It flows over the land to the sea.', ['runoff', 'run off', 'river']), ('groundwater', (136, 22), (160, 40), 'the thin blue line in the rock', 'It feeds the wells.', ['ground water'])]
def currents():
    it = [sw(20, 30, 320, 88, SEA), sw(20, 30, 320, 34, '#5f9fc9'), B([(292, 118), (296, 134), (318, 138), (340, 130), (340, 118)], 0, 0, 0, 1, ICEC, '#8fb6d6', 1.6), ar(60, 104, 262, 104, 2, 4), ar(292, 96, 300, 54, 1, 4), ar(276, 44, 74, 44, 1, 4), ar(44, 54, 42, 92, 2, 3), *[ar(70 + i * 62, 138, 108 + i * 62, 138, 5, 2) for i in range(3)], tx('wind', 236, 142, None, 'start')]
    it += [tx('warm water at the surface', 156, 84, 2), tx('cold water, rich in minerals', 176, 20, 1), tx('equator', 40, 158 - 4, 2), tx('pole', 322, 154, 1)]
    return P(168, it, "A cut through the ocean from the equator to the pole. Wind and heat drive warm water at the surface towards the pole. There it cools, becomes heavy and sinks. Cold water with many minerals flows back along the bottom and rises near the equator.", W=362)
CURR = currents()
def carbon():
    it = [box(118, 158, 116, 34, 5, False), tx('air: 900', 176, 170), box(14, 70, 110, 40, 3, False), tx('plants: 450', 69, 94), tx('soil: 1700', 69, 77), box(236, 70, 116, 40, 1, False), tx('sea: 38,000', 294, 84), box(126, 2, 110, 40, 5, False), tx('coal, oil, gas', 181, 26), tx('10,000', 181, 9)]
    it += [ar(124, 154, 66, 114, 3, 3), ar(90, 114, 142, 154, 2, 3), ar(226, 154, 284, 114, 1, 3), ar(262, 114, 212, 154, 1, 3), ar(176, 44, 176, 154, 2, 4)]
    it += [tx('130', 78, 142, 3), tx('130', 132, 126, 2), tx('80', 276, 142, 1), tx('80', 224, 126, 1), tx('10', 190, 80, 2), tx('in thousand million tonnes of carbon; arrows: each year', 181, 206)]
    return P(218, it, "The stores of carbon, in thousand million tonnes: air 900, plants 450, soil 1700, sea 38,000, coal, oil and gas 10,000. Each year plants take 130 from the air, and living things and decay give 130 back. The sea takes and gives about 80. Burning brings 10 from underground into the air, and nothing brings it back as fast.", W=366)
CARB = carbon()
KP = [[0, 317], [10, 326], [20, 339], [30, 354], [40, 370], [50, 390], [60, 414], [65, 427]]
KEEL = PLOT((0, 70, "years after 1960", 10), (300, 440, "carbon dioxide (ppm)", 20), [dict(line=KP, c=2, w=2.8, smooth=True), dict(points=KP, c=2)], "Carbon dioxide in the air, measured on a mountain in Hawaii. It rises from 317 ppm in 1960 to 427 ppm 65 years later, and the curve gets steeper.", w=350, h=230)

C19 = pack2("C19", year="bio-g9", sim="carbon", covers=["bio.water-cycle", "bio.carbon-cycle"], prereq=["bio.microbes", "bio.xylem-phloem"], focus="how water, carbon and oxygen go round and round, and where we have bent the circle",
  outcomes=["I can name Earth's five spheres and show how a change in one of them reaches the others.",
            "I can follow water round its cycle, and say what a forest does for rain and rivers.",
            "I can follow carbon and oxygen through living things, air, sea and rock.",
            "I can read the curve of carbon dioxide and work with amounts that flow in and out."],
  hook="Pour yourself a glass of water and look at it. This water is older than the Himalayas. Dinosaurs have drunk it, and it has been snow, sweat and sap more often than anybody can count. And the carbon in the roti that you eat with it was in the air a few months ago. Part of it may have come out of a lorry in another country. How did it all get onto your table, and where will it go tomorrow?",
  reveal="Earth gets light from the Sun every day, but hardly any matter from space. So everything that living things are made of has to be used again and again. Water rises as vapour, falls as rain and stays in the air for only nine days on average. A carbon atom from the air is built into a wheat grain, goes through you, and is breathed out again, perhaps tonight. Nothing is lost, and nothing is ever waste. For millions of years as much went in as came out. Now one pipe has been opened too far: we bring carbon out of the ground that had lain there for 300 million years.",
  core="Earth has five **spheres**: rock, water, ice, air and living things. Matter goes round between them in **cycles**. **Water** evaporates, condenses, falls and flows back. **Carbon** goes from the air into plants, from there into animals and microbes, and back by **respiration**, decay and burning. **Oxygen** goes the opposite way: plants set it free, and living things and fires use it. Today burning coal, oil and gas adds more carbon dioxide to the air than plants and the sea can take up, so its share rises from year to year.",
  chapter=[
    SEC("Five spheres, one system",
        "Scientists divide the Earth into five **spheres**: the **geosphere** (rock and soil), the **hydrosphere** (liquid water), the **cryosphere** (ice and snow), the **atmosphere** (air) and the **biosphere** (all living things). None of them stands alone. When little snow falls in the Himalayas in one winter, the rivers carry less water in spring. Then the fields get less, and there is less fodder for the cows. When the Arabian Sea is warmer than usual, more water evaporates, and the monsoon pours down in one place and misses another. So whoever changes one sphere will meet the change again in all the others.",
        figure=SPH),
    SEC("Water on its way",
        "The Sun lifts water from the sea: it **evaporates**. Leaves give off water too, a large tree several hundred litres on a hot day. High up the vapour cools and **condenses** to clouds. Rain and snow bring it back. Part **runs off** to the rivers, and part seeps into the ground and becomes **groundwater**. A forest slows this down. Its leaves and its loose soil catch the rain, and roots hold the ground. Where it has been cut down, water rushes off at once and takes the soil along. After the rain comes the flood, and after the flood the wells run dry. Warm air holds more vapour, so a warmer world has heavier rain and longer droughts.",
        figure=WATER),
    SEC("Rivers in the sea",
        "The sea moves, too. Winds drag the surface water along, and the turning Earth bends its path into huge rings. Besides, warm water is light and cold, salty water is heavy. Near the poles it sinks and creeps back along the bottom. Such **ocean currents** carry heat from the equator towards the poles. The coast of Norway stays free of ice in winter, although it lies as far north as Greenland. Where deep water rises, it brings minerals with it. There tiny green algae thrive, fish follow them, and fishing boats follow the fish.",
        figure=CURR),
    SEC("Carbon and oxygen",
        "Plants take carbon dioxide from the air and build sugar, wood and protein out of it. In doing so they set **oxygen** free. Animals, fungi, bacteria and the plants themselves burn these substances in **respiration**. They use oxygen and give carbon dioxide back. So the two gases go round in opposite directions. This round is fast: it takes days or years. A second one is slow. Dead plants and algae that were buried in mud became coal, oil and gas in millions of years, and shells on the sea floor became limestone. The sea holds about forty times as much carbon as the air, and it takes up part of what is too much.",
        figure=CARB),
    SEC("A curve that everybody should know",
        "Since 1958 the air has been measured on a high mountain in the middle of the Pacific. In 1960 there were 317 parts of carbon dioxide in a million parts of air (**ppm**). In 2025 there were 427. Each year the curve makes a small wave, because in the northern summer the plants take more than they give. But each wave lies higher than the last. We burn about 10 thousand million tonnes of carbon a year, and a little less than half of it stays in the air. Carbon dioxide holds back heat, so the Earth gets warmer, glaciers melt, and the sea turns slightly acidic, which harms corals and shells. This has happened once in our hands, and it can be stopped by them: with sun and wind, with trees, and with less waste.",
        figure=KEEL)],
  points=["Spheres: geo-, hydro-, cryo-, atmo- and biosphere. A change in one reaches all.",
          "Water: evaporation, condensation, rain, run-off or groundwater, and back to the sea.",
          "Carbon: photosynthesis takes it from the air; respiration, decay and burning bring it back.",
          "Oxygen goes the other way round.",
          "As long as more goes into the air than comes out, the share of carbon dioxide rises, even if we burn less than today."],
  eqs=[("\\text{average time in a store} = \\frac{\\text{amount in the store}}{\\text{amount that flows through in a year}}", ""),
       ("\\text{change in a store} = \\text{what flows in} - \\text{what flows out}", "")],
  mis=[(AWAY, "Water from the tap goes down the drain, into a river or the ground, into the sea and into the air, and comes back as rain. It isn't used up. But clean water can become dirty, and it can go away from where we need it."),
       (NIGHT, "Plants breathe day and night, as we do, and give off carbon dioxide. In the light they take in far more than they give. In the dark you notice only the breathing."),
       (HALF, "Think of a bath with the tap half open and a plug that leaks only a little. The water goes on rising, only more slowly. It stops rising when no more flows in than flows out.")],
  worked=[
    WX("How long does a drop stay in the air?", "The air holds about 13,000 cubic kilometres of water. In a year 505,000 cubic kilometres fall as rain and snow. How many days does a water molecule spend in the air on average? What follows for the rain of next month?",
       [STEP("plan", "Average time = store ÷ flow. Change the year into days."),
        STEP("solve", "$13\\,000 \\div 505\\,000 = 0.0257$ years."),
        STEP("solve", "$0.0257 \\times 365 = 9.4$ days."),
        STEP("solve", "So all the water in the air is renewed about 39 times a year. The rain of next month is still in the sea, in the soil and in the leaves."),
        STEP("check", "In the sea the same sum gives about 3000 years, in a glacier hundreds to thousands. Air is a small store with a large flow.")],
       "about 9 days; next month's rain hasn't even evaporated yet"),
    WX("Where does the carbon stay?", "Burning brings 10 thousand million tonnes of carbon into the air each year, and cutting forests about 1 more. 46% of this stays in the air. Each ppm of carbon dioxide stands for 2.13 thousand million tonnes of carbon. By how many ppm does the air rise in a year?",
       [STEP("plan", "Work out how much stays in the air, then change it into ppm."),
        STEP("solve", "$(10 + 1) \\times 0.46 = 5.06$ thousand million tonnes stay."),
        STEP("solve", "$5.06 \\div 2.13 = 2.4$ ppm a year."),
        STEP("solve", "The rest, 54%, goes into plants, soils and the sea."),
        STEP("check", "From 2020 to 2025 the measured curve rose from 414 to 427 ppm, 2.6 ppm a year. That fits.")],
       "2.4 ppm a year"),
    WX("Reading the curve", "Read from the graph how fast the carbon dioxide rose from 1960 to 1970 and from 2010 to 2020. How many times as fast was it? When would 450 ppm be reached at the speed of 2010 to 2020?",
       [STEP("plan", "Speed = rise ÷ years, for both pieces of the curve."),
        STEP("solve", "1960 to 1970: $(326 - 317) \\div 10 = 0.9$ ppm a year."),
        STEP("solve", "2010 to 2020: $(414 - 390) \\div 10 = 2.4$ ppm a year, 2.7 times as fast."),
        STEP("solve", "From 427 to 450 are 23 ppm: $23 \\div 2.4 \\approx 10$ years after 2025."),
        STEP("check", "The curve gets steeper, so it could be sooner. If we burn less, it will be later.")],
       "0.9 and 2.4 ppm a year; 450 ppm about 2035", figure=KEEL,
       your_turn=(1, N(1, "o4", "From 1990 to 2000 the carbon dioxide rose from 354 to 370 ppm. How many ppm is that in a year?", 1.6, "", "(370-354)/10",
           ["Rise ÷ years.", "$370 - 354 = 16$.", "$16 \\div 10$.", "1.6."], "$16 \\div 10 = 1.6$ ppm a year."))),
    WX("Breath in a closed room", "A person at rest breathes out about 0.3 litres of carbon dioxide a minute. Thirty students sit for 45 minutes in a closed classroom of 180,000 litres. By how many ppm does the carbon dioxide rise? Outside there are 427 ppm. How much is there at the end?",
       [STEP("plan", "Work out the litres of carbon dioxide, then the share of the room in millionths."),
        STEP("solve", "$30 \\times 0.3 \\times 45 = 405$ litres."),
        STEP("solve", "$405 \\div 180\\,000 = 0.00225 = 2250$ ppm."),
        STEP("solve", "$427 + 2250 = 2677$ ppm."),
        STEP("check", "Above about 1500 ppm people get tired and can't think well. Open the windows between lessons!")],
       "2250 ppm more, about 2700 ppm altogether")],
  problems=[
    # ---- Day 1: spheres and water ----
    D(1, C(1, "o1", "To which sphere does a glacier in the Himalayas belong?", [("The atmosphere", "That is the air."), ("The geosphere", "That is rock and soil."), ("*The cryosphere", "Yes: ice and snow."), ("The biosphere", "That is all living things.")],
      ["What is a glacier made of?", "Ice.", "Which sphere is named after the cold?", "The cryosphere."], "Ice and snow are the cryosphere.")),
    D(1, LABEL(1, "o2", "The water cycle. Name the numbered steps.", L_WAT, WP_,
      ["What rises from the sea?", "Water vapour: evaporation. What does it become high up?", "A cloud: condensation. And where does the rain go?", "1 evaporation, 2 condensation, 3 rain, 4 run-off, 5 groundwater."], "1 evaporation, 2 condensation, 3 rain, 4 run-off, 5 groundwater.", extra=["respiration"])),
    D(1, N(1, "o4", "Of 1000 litres of water on Earth only 25 are fresh, and 69% of these are ice. How many litres of fresh water are **not** ice?", 7.75, "L", "25*0.31",
      ["What share isn't ice?", "$100 - 69 = 31\\%$.", "$25 \\times 0.31$.", "7.75 litres."], "$25 \\times 0.31 = 7.75$ litres out of 1000, and most of it lies deep in the ground.")),
    D(1, S(2, "o2", "Anil writes about rain on a hill. Which line is wrong?", ["Leaves catch part of the rain.", "Loose soil under trees soaks up water.", "Without trees more water runs off at once.", "So without trees the wells get fuller."], 3, "What runs off can't seep in. Less groundwater is made, and the wells fall.",
      ["Where does well water come from?", "From water that has seeped in.", "What happens to it if most runs off?", "Little seeps in. So line 4 is wrong."], "Line 4: what runs off is missing in the ground.")),
    D(1, C(2, "o1", "Why are there so many fish where cold deep water rises?", [("Fish like cold water better than food", "They go where there is food."), ("*It brings minerals, and on these algae grow", "Yes: algae feed small animals, and these feed fish."), ("Deep water has more salt, which fish eat", "Fish don't live on salt."), ("There are no boats in such places", "On the contrary: most boats go there.")],
      ["What do algae need besides light?", "Minerals.", "Where do minerals collect when things die and sink?", "At the bottom. What brings them up again?"], "Minerals come up, algae grow, and the fish follow.")),
    D(1, X(3, "o2", "A company wants to cut down the forest above a village for its timber. Explain to the village what may change for the river, the wells, the soil and the rain within the next years.",
      "In the forest the leaves slow the rain down, and the loose soil soaks it up like a sponge. Then it comes out of springs bit by bit, in the dry months as well. Without the forest the rain hits bare ground and runs off at once. The river rises fast after each storm and can flood the village, and some weeks later it is nearly dry. Less water seeps in, so the wells fall. No roots hold the soil, and it is washed down into the river and onto the fields, or the slope slides. The trees also gave off a lot of water from their leaves, which fell again as rain. So there may be less rain, too. Timber can be sold only once, but the forest works every year.",
      ["River: floods after rain, little water later.", "Wells: less water seeps in.", "Soil: it is washed away, or landslides.", "Rain: less water from leaves; or the forest works every year."],
      ["What does forest soil do with rain?", "It soaks it up. And bare ground?", "Lets it run off.", "What holds the soil on a slope? What do leaves give to the air?"],
      "More floods, lower wells, lost soil and perhaps less rain. The forest works every year, timber brings money once.")),
    D(1, N(3, "o4", "A town lies under 60 mm of rain in one night. 1 mm of rain is 1 litre on each square metre. On 2 square kilometres of roofs and roads 90% runs off. How many **million** litres flow into the drains?", 108, "", "60*2e6*0.9/1e6",
      ["How many square metres are 2 square kilometres?", "$2\\,000\\,000$.", "$2\\,000\\,000 \\times 60 = 120$ million litres of rain.", "90% of it: 108 million."], "$120 \\times 0.9 = 108$ million litres, as much as 40 large swimming pools. On a wooded hill perhaps a tenth would run off."), ch=True),
    # ---- Day 2: carbon and oxygen ----
    D(2, C(1, "o3", "How does carbon get from the air into your body?", [("You breathe it in with the air and then keep it", "You breathe out more than you breathe in."), ("*Plants take it up, and you eat plants or their eaters", "Yes."), ("It gets in through the skin", "No."), ("You drink it with water", "Only a trace.")],
      ["Who can build sugar from carbon dioxide?", "Plants.", "How do you get hold of the sugar?", "By eating."], "From the air into plants, and from there into you.")),
    D(2, O(2, "o3", "A carbon atom has an adventurous year. Put the stations in order.", ["Carbon dioxide in the air", "Sugar in a blade of grass", "Milk of a cow", "Muscle of a child who drinks the milk", "Carbon dioxide in the breath of the child"],
      ["Where does the journey begin?", "In the air.", "Who eats grass?", "The cow. And how does the atom get out of the child again?"], "Air, grass, milk, muscle, breath. And then it starts again.")),
    D(2, C(2, "o3", "All living things on land breathe out about 130 thousand million tonnes of carbon a year, and we burn only 10. Why is it the burning that makes the air change?", [("Breathing makes no real carbon dioxide, only steam", "It is the same gas."), ("Burning makes a stronger kind of gas", "It is the same gas."), ("*Plants take the 130 back, but hardly any of the 10", "Yes: it comes on top of what was in balance."), ("The 130 are only an old guess", "They have been measured in many ways.")],
      ["How much do plants take from the air each year?", "About 130.", "What is the balance of living things?", "Zero. And what about the 10 from underground?"], "Breathing was taken from the air before. Coal comes from a store that was shut.")),
    D(2, N(2, "o4", "The air holds 900 thousand million tonnes of carbon. Plants and the sea take out 210 a year and give back nearly as much. How many years does a carbon atom stay in the air on average?", 4.3, "years", "900/210",
      ["Time = store ÷ flow.", "$900 \\div 210$.", "A little more than 4.", "4.3 years."], "$900 \\div 210 = 4.3$ years. But another atom comes back for each that leaves, so the total doesn't fall.", tol=0.03)),
    D(2, C(2, "o3", "A plant stands in a closed glass jar in the dark. What happens to the gases in the jar?", [("Oxygen rises, carbon dioxide falls", "This would need light."), ("Nothing changes in the dark", "The plant is alive and breathes."), ("*Oxygen falls, carbon dioxide rises", "Yes: it only breathes."), ("Both of them rise", "Where should both come from?")],
      ["What can a plant do only in light?", "Make sugar and oxygen.", "What does it do all the time?", "It breathes. What does breathing use, and what does it make?"], "In the dark it only breathes: less oxygen, more carbon dioxide.")),
    ADV(2, X(3, "o3", "“Carbon dioxide is plant food. So more of it in the air can only be good.” Write a fair answer. What is right about it, and what does it leave out?",
      "It is right that plants need carbon dioxide, and some of them grow faster when there is more of it, if they have enough water and minerals. It is also right that without any of it the Earth would be frozen. But it leaves out the rest. Carbon dioxide holds back heat. When it gets warmer, rain falls at other times and in other places, there are more heatwaves, and harvests fall in hot countries such as India. Ice melts, the sea rises and threatens towns on the coast. The sea takes up part of the gas and becomes slightly acidic, and corals and shells suffer. Food is good for us too, but ten meals a day would make us ill. What matters is the amount, and how fast it changes.",
      ["Right: plants need it, some grow faster.", "Left out: it holds back heat, climate and rain change.", "Left out: sea level, or acid sea and corals.", "Judges fairly: the amount and the speed matter."],
      ["What do plants do with carbon dioxide?", "They build sugar. So what is right?", "What does the gas do with heat?", "It holds it back. What happens then to ice, rain and the sea?"],
      "True: plants need it. But it also warms the Earth, shifts the rain, lifts the sea and makes it acidic. Amount and speed matter.")),
    D(2, N(3, "o4", "A mango tree adds 40 kg of dry wood in a year, and half of this is carbon. Burning 1 litre of petrol sets 0.63 kg of carbon free. How many litres of petrol does the tree make up for in a year?", 31.7, "L", "40*0.5/0.63",
      ["How much carbon does the tree store?", "$40 \\times 0.5 = 20$ kg.", "Divide by the carbon in one litre.", "$20 \\div 0.63 = 32$ litres."], "$20 \\div 0.63 \\approx 32$ litres: one tree for a whole year against one full tank. Trees help, but they can't do it alone."), ch=True),
    # ---- Day 3: the model ----
    MODEL(N(1, "o4", "In the model burn **10** thousand million tonnes a year and cut forests for **1**. What is the share of carbon dioxide after **40** years, in ppm?", 520, "", "425+11*0.46/2.13*40",
      ["Set burning to 10, forests to 1 cut, and the years to 40.", "Read the orange box.", "It rises by 2.4 ppm a year.", "$425 + 95 = 520$."], "$425 + 40 \\times 2.4 = 520$ ppm.", tol=0.01)),
    MODEL(C(2, "o4", "Set the forests to 0 and the years to 40. How much may be burned so that the carbon dioxide doesn't rise any more?", [("Half as much as today", "Try 5: the curve still rises."), ("A quarter of today", "Try 2 or 3."), ("*Nothing at all", "Yes: then as much leaves the air as gets in."), ("As much as today, if nobody burns more", "Try 10.")],
      ["Try 10, then 5, then 2.", "Does the line become flat?", "Only when one of them is reached.", "At 0."], "As long as something is added from underground, the curve rises.")),
    D(3, N(2, "o4", "Somebody burns 2 thousand million tonnes a year, and everybody else nothing. How much carbon must new forests take up each year, so that the line becomes flat? (In thousand million tonnes.)", 2, "", "2",
      ["Set burning to 2 and the years to 40.", "Plant forests: move the forest slider to the left.", "When does the number stay at 425?", "At 2."], "In and out must be equal: 2. This is what people mean by **net zero**."), usesModel=True),
    D(3, C(2, "o4", "The graph shows two plans for the years after 2025. Which plan is B?", [("We go on as today", "That is the steeper line."), ("*We burn half as much from now on", "Yes: it still rises, but half as fast."), ("We stop burning at once", "Then the line would be flat."), ("We plant forests and burn nothing", "Then it would fall a little.")],
      ["Does line B rise?", "Yes, but less than A.", "How much does it rise in 40 years?", "About 43 ppm, half of A."], "Half the burning: half the rise, but still a rise."), figure=PLOT((0, 40, "years from now", 10), (400, 540, "carbon dioxide (ppm)", 20), [dict(line=[[0, 425], [40, 511]], c=2, w=2.8), dict(line=[[0, 425], [40, 468]], c=3, w=2.8), dict(text="A", at=[30, 499], c=2), dict(text="B", at=[30, 447], c=3)], "Carbon dioxide against the years from now. Line A rises from 425 to 511 ppm in 40 years. Line B rises from 425 to 468 ppm.", w=340, h=220)),
    D(3, K(2, "o4", "From one year to the next we stop burning anything. Forests stay as they are. Which graph fits the carbon dioxide in the air **in the model** after that?", "carbon dioxide (up) against time (across)", ["flat", "falling-line", "rising-line", "falling-curve"], "flat",
      "Yes: nothing is added any more, but what is there stays for a long time.", {"falling-line": "It would be nice. But plants give back nearly all they take.", "rising-line": "Nothing is added any more.", "falling-curve": "In the real world it falls a little, because the sea goes on taking some. In this simple model it stays."},
      ["Set burning to 0 and forests to 0.", "Move the years.", "Does the number change?", "No."], "The line becomes flat: what is in the air stays for centuries.")),
    ADV(3, N(3, "o4", "The air shouldn't go beyond 450 ppm. Each ppm stands for 2.13 thousand million tonnes of carbon, and 46% of what we burn stays in the air. How many years can we go on burning 10 thousand million tonnes a year, starting from 425 ppm?", 11.6, "", "(450-425)*2.13/0.46/10",
      ["How many ppm are left?", "25.", "$25 \\times 2.13 = 53$ may stay in the air, so $53 \\div 0.46 = 116$ may be burned.", "$116 \\div 10 = 11.6$ years."], "$25 \\times 2.13 \\div 0.46 \\div 10 \\approx 11.6$ years.", tol=0.03)),
    D(3, X(3, "o4", "Compare the air with a bath: water runs in from a tap and out through a small drain. Use this picture and the model to explain why the carbon dioxide still rises when we burn only half as much. What are tap, water level and drain? Name one point in which the picture doesn't fit.",
      "The tap stands for the burning, which brings carbon from underground into the air. The water level stands for the amount of carbon dioxide in the air. The drain stands for plants and the sea, which take some of it away. If I close the tap halfway, less water runs in, but it is still more than runs out. So the level goes on rising, only more slowly. In the model 10 gives 511 ppm after 40 years, and 5 gives 468 ppm, which is still more than 425. Only when no more runs in than runs out does the level stay the same. The picture doesn't fit in everything: a drain takes away the water for ever, but plants give their carbon back when they die. And a fuller bath drains faster, while a warmer sea takes up less gas.",
      ["Tap = burning, level = carbon dioxide in the air, drain = plants and sea.", "Half the burning: still more in than out.", "Reads numbers from the model, such as 511 and 468.", "Names a point that doesn't fit."],
      ["What fills the bath, and what empties it?", "Tap and drain.", "When does the level stay the same?", "When in and out are equal. Are they, at half the burning?"],
      "Tap: burning. Level: gas in the air. Drain: plants and sea. At half the burning more still flows in than out, so it rises."), ch=True, usesModel=True),
    # ---- Day 4: the investigation ----
    D(4, DATA(2, "o2", "Use your own table. Plot the water in the bag against the number of leaves, and draw the best straight line through zero. How many millilitres does one leaf give off in a day?", "slope0", 0, 1, 0.343, "",
      ["Leaves go across, millilitres go up.", "The line begins at zero: no leaf, no water.", "Gradient = rise ÷ run.", "The gradient is {value}."], "One leaf gives off about {value} mL a day.", tol=0.12)),
    D(4, C(2, "o2", "Why is one bag put over a twig **without** leaves?", [("To save some leaves for another day", "That isn't the reason."), ("*To see how much comes from air and bark", "Yes: this is the control."), ("Because this twig needs to be kept warm", "It doesn't."), ("To show that bags are waterproof", "You would see this with any bag.")],
      ["Could there be water in the bag that isn't from leaves?", "Yes, from the air inside.", "How do you find out how much?", "With a bag in which everything is the same, but without leaves."], "Without this bag you couldn't be sure that the water comes from the leaves.")),
    TOOL(C(2, "o4", "The line goes through 10 mL at 30 leaves. What is the gradient, with its unit?", [("3 mL", "A gradient has two units: mL for each leaf."), ("*0.33 mL for each leaf", "Yes: $10 \\div 30$."), ("300 mL for each leaf", "You have multiplied."), ("3 leaves for each mL", "That is the other way round.")],
      ["Gradient = rise ÷ run.", "The rise is 10 mL, the run 30 leaves.", "$10 \\div 30 = 0.33$.", "0.33 mL for each leaf."], "$10 \\div 30 = 0.33$ mL for each leaf.")),
    D(4, X(2, "o2", "On a hot afternoon it is up to 8 °C cooler in a park than in a street between concrete houses. Explain this with what you have seen in the bag. Why do the streets stay warm at night as well?",
      "The leaves give off water, as I saw in the bag. When water evaporates it takes heat from its surroundings, as sweat does on the skin. So the trees cool the air, and they give shade as well. In the street nothing evaporates. Concrete and asphalt take up the heat of the Sun all day, and dark surfaces take up most of it. At night they give it back to the air, so it stays warm between the houses. That is why trees in a town are worth more than air conditioners, which only carry the heat out into the street.",
      ["Leaves give off water.", "Evaporation takes heat away.", "Concrete and asphalt store heat.", "At night they give it back; or trees give shade."],
      ["What was in the bag?", "Water from the leaves.", "What does evaporating water do to your skin?", "It cools it. And what does concrete do all day?"],
      "Water that evaporates cools the park. Concrete stores the heat of the day and gives it back at night.")),
    ADV(4, M("Water was measured on two slopes of the same size during the same storm of 80 mm.",
      [N(2, "o2", "What share of the rain ran off the bare slope, in per cent?", 60, "%", "48/80*100",
         ["Share = part ÷ whole.", "$48 \\div 80 = 0.6$.", "Times 100.", "60%."], "$48 \\div 80 = 60\\%$."),
       C(3, "o2", "Which conclusion is well supported by the table?", [("The forest made it rain more on its own slope", "Both slopes got the same rain."), ("*Under the forest four times as much seeped in", "Yes: 56 against 14 mm."), ("The bare slope loses no soil", "It loses 30 kg, the forest 1 kg."), ("All the rain on the bare slope ran off", "Only 48 of 80 mm did.")],
         ["Compare the rows one by one.", "Into the ground: 56 and 14.", "How many times as much?", "$56 \\div 14 = 4$."], "$56 \\div 14 = 4$ times as much groundwater under the forest.")],
      table=TABLE(["", "Forest", "Bare slope"], [["Ran off (mm)", "8", "48"], ["Into the ground (mm)", "56", "14"], ["Evaporated (mm)", "16", "18"], ["Soil lost (kg)", "1", "30"]]))),
    D(4, E(1, "o4", "A large banyan gives off about 400 litres of water on a hot day. Estimate how many buckets of 15 litres that is.", 26.7, "", 1.4, ["$400 \\div 15$.", "$15 \\times 20 = 300$.", "100 litres are left, about 7 buckets more.", "About 27."], "$400 \\div 15 \\approx 27$ buckets, lifted up by the Sun without a sound.")),
    D(4, X(3, "o1", "Your school wants to do something for the cycles of water and carbon on its own ground. Suggest three measures. For each, say which sphere it helps, how it works, and how you could measure after a year whether it has worked.",
      "First, we could let the rain from the roof run into a pit with gravel instead of into the drain. This helps the hydrosphere, because the water seeps in and becomes groundwater. We could measure the water level in the school well each month. Second, we could plant twenty trees of kinds that grow here. They take carbon from the air, cool the yard and make homes for birds. That helps atmosphere and biosphere. We could measure their height and girth every year and the temperature in their shade. Third, we could put solar panels on the roof, and turn off lights and fans when nobody is in the room. Then less coal is burned. The electricity bill shows how many units we have saved.",
      ["Three measures that can really be done at a school.", "Names a sphere for each.", "Says how each one works.", "Says what could be measured."],
      ["Where does the rain from your school roof go?", "Mostly into a drain.", "What could take up carbon or save coal?", "Trees, solar panels, switches. What can you read off or measure for each?"],
      "For instance: let rain seep in (level of the well), plant trees (girth, shade), save electricity (the bill)."), ch=True)],
  exit=[
    C(1, "o1", "Warm sea water leads to heavier rain on land, and the rain washes soil away. Which spheres are linked here?", [("Hydrosphere and cryosphere only", "Rain comes through the air, and soil is part of the land."), ("*Hydrosphere, atmosphere, geosphere", "Yes: sea, air and soil."), ("Cryosphere and biosphere", "There is no ice in this story."), ("Only the atmosphere", "The sea and the soil take part as well.")],
      ["Where does it begin?", "In the sea.", "Where does the vapour go, and what does the rain hit?", "Into the air, and onto the soil."], "Sea, air and soil: three spheres."),
    C(2, "o2", "What happens to most of the rain when a wooded slope has been cleared?", [("*It runs off at once", "Yes: floods follow, and then dry wells."), ("It evaporates before it lands", "No."), ("It sinks in faster than before", "Bare soil gets hard and lets little in."), ("It turns into ice", "Not in a warm country.")],
      ["What held the water back before?", "Leaves and loose soil.", "They are gone. So?", "It runs off."], "Without leaves, roots and loose soil it runs off."),
    C(2, "o3", "Which process takes carbon dioxide **out of** the air?", [("Respiration", "It brings it into the air."), ("Burning", "It brings it into the air."), ("Decay", "It brings it into the air."), ("*Photosynthesis", "Yes: in all green plants and algae.")],
      ["Three of them set the gas free.", "Who uses it to build sugar?", "Green plants.", "By photosynthesis."], "Only photosynthesis takes it out."),
    N(2, "o4", "Carbon dioxide rose from 339 ppm in 1980 to 414 ppm in 2020. By how many per cent did it grow?", 22.1, "%", "(414-339)/339*100",
      ["Growth = increase ÷ start.", "$414 - 339 = 75$.", "$75 \\div 339 = 0.221$.", "22%."], "$75 \\div 339 \\times 100 = 22\\%$ in forty years."),
    X(2, "o3", "Explain with the two gases why animals couldn't live without plants, and why plants would soon be in trouble without animals, fungi and bacteria.",
      "Plants make oxygen in the light, and animals need it to breathe. Plants also make all the food. Without them animals would starve and later suffocate. But plants need carbon dioxide. It comes back into the air when animals, fungi and bacteria breathe and break down dead things. Without them carbon would stay locked up in dead leaves and wood, and minerals, too. After some time the plants would lack both.",
      ["Plants make oxygen.", "Plants make food.", "Animals and microbes give back carbon dioxide.", "Without decay carbon or minerals stay locked up."],
      ["What do you breathe in that plants make?", "Oxygen.", "What do plants need that you breathe out?", "Carbon dioxide. Who else gives it back?"],
      "Plants give oxygen and food. Animals, fungi and bacteria give back carbon dioxide and minerals.")],
  prediction=PRED("years", "Today the air holds **425 ppm** of carbon dioxide, and the world burns 10 thousand million tonnes of carbon a year. Suppose that from now on it burns only **half**: 5.",
      "It goes on rising, to about 468 ppm. Half as much is still more than nothing, and it all comes on top of what is there already. The air is like a bath with a running tap: if you close the tap halfway, the water doesn't fall, it only rises more slowly. To stop the rise, as little must go in as comes out. Now set the burning to 0, and then try out how much forests can do.",
      "On the left you see the stores of carbon and what flows between them in a year. Follow the black dot: it is one carbon atom on its way. On the right is the carbon dioxide in the air for the next 75 years.",
      frm=0, to=40, set={"burn": 5, "woods": 0}, question="What has happened to the carbon dioxide in the air **40 years** later?", caption="The world burns half as much from now on.",
      more=[("hillrain", "See what a forest does to the rain on a hill, and to the river below.")]),
  inv=INV("How much water do leaves give off in a day?",
      "Number of leaves in the bag: 0, 10, 20, 30 and 40", "Water collected in the bag after one day",
      ["The same plant, leaves of about the same size", "The same kind of bag, tied in the same way", "The same day, with the same sunshine"],
      ["Choose a healthy bush or tree with leaves that you can reach from the ground. Tulsi, hibiscus or guava will do.", "Count 10, 20, 30 and 40 leaves on four twigs. Choose a fifth twig, and let an adult take off its leaves.", "Early in the morning put a dry, clear plastic bag over each twig and tie it round the stem, so that no air gets out. One corner should hang down.", "Leave the bags on for the whole day.", "In the evening cut off the lowest corner of each bag over a small measuring cup, or suck up the water with a syringe without a needle.", "Write down the millilitres. Then take off all bags, so that the plant can breathe.", "Draw the graph."],
      "Only use bags that are out of reach of small children: a bag over the head kills. Don't use oleander or plants with milky juice. Ask before you use somebody's plant, and take all the plastic home.",
      [("Leaves", ""), ("Water", "mL")],
      "How much does one leaf give off? How much would a tree with 50,000 leaves give off? What was in the bag without leaves? On which days would you expect more, and on which less?"),
  sample=[[0, 0], [10, 3], [20, 7], [30, 10], [40, 14]],
  vocab=[("Biosphere", "All living things on Earth and the places where they live."), ("Cryosphere", "The ice and snow of the Earth."), ("Transpiration", "Water that leaves give off as vapour."), ("Run-off", "Rain that flows away over the ground."),
         ("Groundwater", "Water in the gaps of soil and rock."), ("Ocean current", "A huge stream of water in the sea."), ("Fossil fuel", "Coal, oil and gas from living things of long ago."), ("ppm", "Parts in a million parts.")],
  judge=J("A newspaper writes: “If everybody in the world burned only half as much coal and oil from tomorrow, the air would soon be as it was in our grandparents' time.”",
      "Pooja: “That is right. Half as much burning means half as much carbon dioxide in the air.”",
      "Imran: “No. It would go on rising, only half as fast. What is already up there stays.”",
      "b", "Imran is right. Burning is what flows in, and the air is the store. As long as more flows in than out, the store gets larger. Half as much is a great step all the same, because it gives us time. To get back to an older value, more would have to come out of the air than goes in, and that for a very long time.", mis=HALF),
  puzzle=("In the last ice age people lived on coasts that today lie deep under the sea. Since then it has risen by more than 100 metres, and then it stood nearly still for about 6000 years. In this quiet time all the great ports of the world were built: Mumbai, Kolkata, Alexandria, New York. Now it rises again, by about 4 millimetres a year. Ice that swims melts without lifting the sea. So where does the water come from?",
      "From two sources. First, from ice that lies on **land**: the glaciers of the mountains and the huge sheets on Greenland and Antarctica. Their water wasn't in the sea before. Ice that swims already pushes aside as much water as it gives when it melts, as you can test with ice cubes in a full glass. The second source surprises most people: water expands when it gets warmer. By far most of the extra heat of the Earth has gone into the sea, and this alone accounts for more than a third of the rise. Four millimetres sound like nothing. In a hundred years they are forty centimetres, and the rise is getting faster. And it isn't the average day that matters, but the storm that comes on top of it. So towns on the coast have to plan today for the sea of our grandchildren."),
  toolkit=("Graphs and gradients", "The gradient of a line tells you **how much of one thing comes with each piece of the other**. Here it is the water for each leaf. Draw the line with a ruler so that the points lie evenly on both sides. If nothing in must give nothing out, let it go **through zero**. Then take two points far apart **on the line**, not two of your measured points. Divide the rise by the run, and write the unit as well: mL for each leaf. A gradient without a unit says nothing."))

set_topics(C19, {"o1": "bio.water-cycle", "o2": "bio.water-cycle", "o3": "bio.carbon-cycle", "o4": "bio.carbon-cycle"})
