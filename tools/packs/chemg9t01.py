"""Grade 9 Chemistry, T1 Working safely and measuring in a chemistry lab (CBSE practical work; ICSE 9 practical work; IGCSE 12.1, AO3).
Four concepts: hazard signs and safe habits; the right instrument; reading a scale (what a mark is worth, the eye at the level, half a
mark, zeros, tare); an observation is not a conclusion.
Hazard signs are those of the Globally Harmonized System (GHS). A 50 mL burette is marked every 0.1 mL and read to 0.05 mL; a drop is
about 0.05 mL. Chemical splashes: rinse with running water for at least 20 minutes. The animation's parallax: an eye 30 cm away, the
level 1.33 cm (cylinder) or 0.56 cm (burette) behind the scale."""
import math
from lib import *
from draw import P, ar, big, box, circ, cyl, dot, gl, ic, ln, sw, tx, set_topics

CLEAR = "A clear liquid with no smell is harmless."
DIGITS = "The more digits a display shows, the better the measurement."
SAW = "An observation is what I think has happened."

# ---------- hazard signs: a red diamond with a picture in it ----------
def sign(x, y, inside, name, what, r=34):
    """A diamond with its middle at (x, y)."""
    return [dict(area=[[x, y - r], [x - r, y], [x, y + r], [x + r, y]], color='#ffffff'), ln([[x, y - r], [x - r, y], [x, y + r], [x + r, y], [x, y - r]], 2, 4), *inside(x, y), tx(name, x, y - r - 17), tx(what, x, y - r - 33, 4)]
FLAME = lambda x, y: [ic('flame', x, y - 17, 24, 2)]
BURNS = lambda x, y: [dict(area=[[x - 8, y + 18], [x + 12, y + 24], [x + 14, y + 17], [x - 6, y + 11]], color='#9db4d0'), ic('drop', x - 9, y - 1, 7), ic('hand', x + 1, y - 21, 30, 4)]
SKULL = lambda x, y: [circ(x, y + 6, 11, 4), box(x - 6, y - 9, 12, 7, 4), dot(x - 4, y + 7, 4, 2.6), dot(x + 4, y + 7, 4, 2.6), ln([[x - 15, y - 18], [x + 15, y - 10]], 4, 3), ln([[x + 15, y - 18], [x - 15, y - 10]], 4, 3)]
BANG = lambda x, y: [sw(x - 3, y - 4, 6, 24, '#263c5f'), dict(circle=[x, y - 13, 3.6], c=4, fill=True)]
SIGNS = P(130, [sign(45, 92, FLAME, 'flammable', 'burns easily'), sign(128, 92, BURNS, 'corrosive', 'eats into skin'), sign(211, 92, SKULL, 'toxic', 'can kill'), sign(294, 92, BANG, 'irritant', 'or harmful')],
    "Four red diamonds. A flame means flammable. Drops that fall on a hand mean corrosive. A skull means toxic. An exclamation mark means irritant or harmful.")

# ---------- a piece of a scale, enlarged ----------
def scale_up(x, y, w, h, lo, hi, major, minor, level, down=False, c=1, curve=True):
    """A scale from lo (bottom) to hi (top), or the other way up for a burette (down=True): numbers every `major`, `minor` spaces between."""
    Y = (lambda v: y + h - (v - lo) / (hi - lo) * h) if down else (lambda v: y + (v - lo) / (hi - lo) * h)
    yl = Y(level); out = [box(x, y, w, yl - y, c)]
    if curve: out += [dict(area=[[x, yl], [x, yl + 7], [x + 5, yl + 2], [x + 14, yl]], c=c), dict(area=[[x + w, yl], [x + w, yl + 7], [x + w - 5, yl + 2], [x + w - 14, yl]], c=c)]
    step = major / minor
    for i in range(math.ceil(lo / step - 1e-6), math.floor(hi / step + 1e-6) + 1):
        v = i * step; on = i % minor == 0; out.append(ln([[x, Y(v)], [x + (22 if on else 15 if i % minor * 2 == minor else 10), Y(v)]], 4, 2.2 if on else 1.4))
        if on: out.append(tx(f'{v:g}', x - 8, Y(v) - 5, 4, 'end'))
    return out + [ln([[x, y], [x, y + h]], 4, 3), ln([[x + w, y], [x + w, y + h]], 4, 3)]

# ---------- the apparatus ----------
def burette(x, y, h, level=0.7, c=1): return [box(x - 5, y + 12, 10, (h - 12) * level, c), ln([[x - 5, y + h], [x - 5, y + 12], [x, y + 6], [x, y]], 4, 2), ln([[x + 5, y + h], [x + 5, y + 12], [x, y + 6]], 4, 2), ln([[x - 9, y + 9], [x + 9, y + 9]], 4, 4)] + [ln([[x - 5, y + 16 + i * (h - 20) / 8], [x, y + 16 + i * (h - 20) / 8]], 4, 1.2) for i in range(9)]
def pipette(x, y, h, c=1): return [ln([[x, y], [x, y + h]], 4, 4), dict(ellipse=[x, y + h * .45, 9, 17], c=c, fill=True), ln([[x - 5, y + h * .8], [x + 5, y + h * .8]], 2, 2)]
TOOLS = P(168, [gl(0, 340, 44), ic('beaker', 34, 46, 54), tx('beaker', 34, 26), tx('±5%', 34, 8, 4), ic('cylinder', 102, 46, 32), tx('cylinder', 102, 26), tx('±0.5 mL', 102, 8, 4), *burette(168, 46, 112), tx('burette', 168, 26), tx('±0.05 mL', 168, 8, 4),
    *pipette(234, 46, 112), tx('pipette', 234, 26), tx('fixed', 234, 8, 4), box(280, 84, 42, 16, 4, False), box(280, 84, 19, 16, 1), ln([[299, 84], [299, 100]], 4, 4), ln([[299, 92], [334, 92]], 4, 3), ln([[334, 84], [334, 100]], 4, 3), ln([[266, 92], [280, 92]], 4, 3), tx('gas syringe', 304, 26), tx('for gases', 304, 8, 4)],
    "Five instruments for a volume. A beaker is right to about 5 per cent, a measuring cylinder to half a millilitre, a burette to 0.05 millilitres. A pipette gives one fixed volume. A gas syringe measures a gas.")

READ_IT = DIAG([-3, -0.2, 9, 2.25], [
    dict(box=[0, 0, 3.2, "=22.05-v"], c=1, fill=True), *[dict(line=[[0, round(2.05 - .1 * i, 2)], [1.5 if i % 10 == 0 else 1.0 if i % 5 == 0 else 0.65, round(2.05 - .1 * i, 2)]], c=4, w=2 if i % 10 == 0 else 1.3) for i in range(21)],
    dict(text="20", at=[-0.4, 2.0], anchor="end"), dict(text="21", at=[-0.4, 1.0], anchor="end"), dict(text="22", at=[-0.4, 0.0], anchor="end"), dict(line=[[0, 0], [0, 2.2]], c=4, w=3), dict(line=[[3.2, 0], [3.2, 2.2]], c=4, w=3),
    dict(arrow=[[6.4, "=22.05-v"], [3.4, "=22.05-v"]], c=2), dict(text="read here", at=[6.6, "=22.0-v"], c=2, anchor="start")],
    "Part of a burette, from 20 to 22 millilitres, with the numbers growing downwards and a mark every tenth. An arrow points at the level.", w=330, h=250, stretch=True)

def slant(x, y, L, w, full=0.33):
    """A test tube at a slant: its round end at (x, y), its mouth L away, up and to the right."""
    u, n = (0.84, 0.542), (-0.542, 0.84); at = lambda s, t: [x + u[0] * s + n[0] * t, y + u[1] * s + n[1] * t]; r = w / 2
    end = [at(-r * math.sin(math.radians(a)), r * math.cos(math.radians(a))) for a in range(0, 181, 30)]
    return [dict(area=[at(L, r), *end, at(L, -r)], color='#ffffff'), dict(area=[at(L * full, r), *end, at(L * full, -r)], color='#a9d3f3'), ln([at(L, r + 2), at(L, r), *end, at(L, -r), at(L, -r - 2)], 4, 2.6)]
TUBE_ = P(150, [gl(0, 340, 14), ic('burner', 96, 16, 44), ic('flame', 96, 50, 20, 2), *slant(78, 84, 74, 15), ln([[126, 112], [176, 84]], 4, 4), tx('holder', 182, 78, 4, 'start'),
    ar(150, 125, 196, 144, 3, 3), tx('away from everyone', 202, 138, 3, 'start'), tx('a third full, never more', 182, 50, 1, 'start'), tx('move it in the flame', 182, 30, 4, 'start')],
    "A test tube is held at a slant in a holder over a burner flame. Its open end points away from everyone. It is about a third full.")

T1 = pack2("T1", year="chem-g9", sim="instruments", covers=["chem.lab-safety", "chem.instruments"], prereq=["meth.measure", "math.arith"],
  outcomes=["I can say what a hazard sign means and what I should do about it, and heat something safely.",
            "I can choose the right instrument for a volume, a mass or a temperature.",
            "I can read a measuring cylinder, a burette, a thermometer and a balance, with my eye in the right place and every digit written down.",
            "I can write down what I saw, and keep it apart from what I think it means."],
  hook="Two bottles stand on a bench. Both hold a clear, colourless liquid. One is water. The other is a drain cleaner that burns holes in skin. The labels have come off. How would you find out which is which?",
  reveal="You wouldn't, and that is the answer. Not by touching, not by smelling, and never by tasting. Water and drain cleaner look exactly alike, and so do hundreds of other liquids. In a lab, a bottle without a label is treated as dangerous: you leave it closed and tell the teacher. That is why the first thing a chemist does with a new bottle is to write on it, and the first thing to do with any bottle is to read it.",
  core="A lab is safe when everyone in it reads the **signs**, wears **goggles** and thinks one step ahead. It is useful when the numbers can be trusted. So a chemist picks the instrument that is good enough for the job, brings the **eye to the level**, and reads to **half of the smallest mark**. Then comes the notebook: what you **saw**, with numbers and units, on one side, and what you **think** it means on the other.",
  chapter=[
    SEC("Read the label first",
        "Every bottle of a dangerous substance carries **hazard signs**. They are the same in every country, so you need no language to read them.\n\nEach sign asks you to do something. **Flammable**: no flame anywhere near. **Corrosive**: goggles and gloves. **Toxic**: only with a teacher, and never near food. **Irritant**: keep it off your skin and don't breathe it in. If something splashes on you, hold the place under running water at once, for at least twenty minutes, and call the teacher.",
        figure=SIGNS, after="Nothing in a lab is for tasting. If you are asked to smell something, wave a little of the air towards your nose with your hand."),
    SEC("Heating without surprises",
        "Tie back long hair and loose sleeves. Fill a test tube to a third at most, hold it in a holder, move it in the flame, and point its mouth away from everyone, yourself too. A boiling liquid can jump out.\n\nNever heat a flammable liquid such as alcohol over a flame. Stand its tube in a beaker of hot water, with every flame out. And hot glass looks exactly like cold glass: let it cool before you touch it.",
        figure=TUBE_),
    SEC("The right instrument",
        "For “about 200 mL of water” a beaker will do. For 46.5 mL you need a **measuring cylinder**. A **burette** lets out any volume you like through a tap, and shows it to 0.05 mL. A **pipette** gives one fixed volume, such as 25.0 mL, very exactly. A **gas syringe** catches a gas and measures it.",
        figure=TOOLS),
    SEC("Reading a scale",
        "First find out **what one mark is worth**: take two numbers on the scale and divide their difference by the number of spaces between them.\n\nWater climbs a little up the glass, so its surface is curved. Bring your **eye to the level** and read the **bottom of the curve**. Then read to **half of a mark**. On a burette the marks are 0.1 mL apart, so its readings end in 0 or 5: 21.30 or 21.35, never 21.3.\n\nA burette's numbers start at the top, because it shows how much has run **out**. Read it before and after, and subtract.",
        explore=EXPLORE([("v", "Reading", 20, 22, 0.05, 20.6, "mL")], READ_IT, title="Read a burette", text="Bring the level to 21.35 mL. Between which two marks does it lie?")),
    SEC("What you saw, and what you think",
        "“The blue solution became colourless, and the thermometer rose from 24 °C to 31 °C.” That is an **observation**: anyone who stood there would agree. “A reaction took place” is a **conclusion**. It may be right, but it is your idea about what you saw.\n\nWrite both, and keep them apart. Put numbers in a table you drew **before** you began, with the quantity and its unit in the heading. Write them down at once, zeros too, and never rub out a reading that looks odd. Cross it out with one line and say why.")],
  points=["Read the signs before you open a bottle, and do what they ask: no flames, goggles, gloves.",
          "Point a test tube away from everyone, and never heat alcohol over a flame.",
          "One mark is worth the difference between two numbers ÷ the spaces between them.",
          "Eye at the level, bottom of the curve, half of the smallest mark. On a balance: empty dish, zero, then the powder.",
          "An observation is what anyone would have seen. A conclusion is what you think it means."],
  eqs=[("\\text{one mark} = \\frac{\\text{difference}}{\\text{spaces}}", "What the smallest division is worth: the difference between two numbers on the scale, divided by the number of spaces between them."),
       ("V_{\\text{used}} = V_{\\text{after}} - V_{\\text{before}}", "The volume that has run out of a burette: the second reading minus the first.")],
  mis=[(CLEAR, "Looks tell you nothing. Drain cleaner, strong acid and water are all clear and colourless. Only the label tells you, and a bottle without one counts as dangerous."),
       (DIGITS, "A balance shows two decimals even when the dish was forgotten. Digits tell you how finely the display is divided, not whether you used it properly."),
       (SAW, "An observation is what your eyes, ears, nose or instruments told you. “It fizzed” is an observation. “It gave off oxygen” is a conclusion, until you have tested the gas.")],
  worked=[
    WX("What is one mark worth?", "On a measuring cylinder there are five spaces between 30 and 40. The bottom of the curve is at the third mark above 30. What is the volume?",
       [STEP("plan", "Find what one space is worth. Then count up from the number below the level."),
        STEP("solve", "One space: $(40 - 30) \\div 5 = 2$ mL."),
        STEP("solve", "Three spaces above 30: $30 + 3 \\times 2 = 36$ mL."),
        STEP("check", "36 lies between 30 and 40, a little nearer to 40. So does the level.")],
       "36 mL", slip="Counting each mark as 1 mL and reading 33 mL. Count the spaces first, every time.",
       figure=P(170, [*scale_up(110, 14, 70, 140, 24, 44, 10, 5, 36), ] , "placeholder")),
    WX("How much has run out?", "A burette reads 2.35 mL. You open the tap, let some of the solution run into a flask, and close it. Now it reads 25.60 mL. How much is in the flask?",
       [STEP("plan", "A burette shows what has run out since the top. Subtract the first reading from the second."),
        STEP("solve", "$25.60 - 2.35 = 23.25$ mL."),
        STEP("check", "Both readings end in 0 or 5, as they should. Filling the burette to exactly 0 would have saved the sum, but it isn't needed.")],
       "23.25 mL", slip="Writing 25.60 mL, as if the burette had started at zero."),
    WX("Plan it safely", "To take the green out of a leaf, you have to warm it in alcohol until the alcohol almost boils. The bottle shows the flame sign. How do you do it?",
       [STEP("plan", "Ask what could go wrong. Alcohol burns, and its vapour spreads over the bench. So: heat it, but without any flame."),
        STEP("choose", "Alcohol boils at 78 °C. Water from a kettle is hotter than that, so hot water will do the heating."),
        STEP("solve", "Put out every burner in the room and open a window. Boil the water in an electric kettle."),
        STEP("solve", "Put the leaf and a little alcohol in a test tube. Stand the tube in a beaker of the hot water. Wear goggles."),
        STEP("check", "Is there still a flame anywhere? No. Is anyone's face above the tube? No. And the rest of the alcohol is closed and put away.")],
       "Heat it in a beaker of hot water, with every flame out", slip="Being careful with the burner instead of doing without it. The vapour can catch fire a metre away."),
    WX("Weighing out a powder", "You need 5.00 g of salt. The empty dish weighs 31.40 g, and this old balance has no zero button. What should the display show? And how much salt ends up in the beaker?",
       [STEP("plan", "Without a zero button the display shows the dish and the salt together."),
        STEP("solve", "Add salt until it shows $31.40 + 5.00 = 36.40$ g."),
        STEP("solve", "Tip the salt into the beaker. A few grains stick to the dish, so weigh the dish again."),
        STEP("solve", "It shows 31.47 g. So $36.40 - 31.47 = 4.93$ g is in the beaker."),
        STEP("check", "4.93 g is a little less than 5.00 g, as it must be. This is called weighing by difference: it finds what really left the dish.")],
       "Stop at 36.40 g; 4.93 g reaches the beaker",
       your_turn=(3, N(2, "o3", "After tipping, the dish with the grains that stuck to it weighs 31.47 g. How many grams of salt are really in the beaker?", 4.93, "g", "36.40-31.47",
           ["Before tipping, the dish and all of the salt weighed 36.40 g.", "Afterwards the dish and the grains weigh 31.47 g.", "What is missing has gone into the beaker.", "$36.40 - 31.47 = 4.93$ g."],
           "$36.40 - 31.47 = 4.93$ g.")))],
  problems=[
    # ---- Day 1: signs, heating, instruments ----
    D(1, C(1, "o1", "A bottle has this sign. What should you do before you open it?",
      [("Put on thick gloves, because it eats into the skin", "That is the sign with drops falling on a hand."),
       ("*Put out every flame near the bench", "Yes: the liquid burns easily, and so does its vapour."),
       ("Cool the bottle, because it is very hot", "The sign says nothing about its temperature. The bottle is as cool as the room."),
       ("Keep it away from water, so that it stays strong", "The flame has nothing to do with water.")],
      ["What is drawn on the sign?", "A flame: the substance is flammable.", "What must a flammable substance never meet?", "A flame or a spark. Put them all out first."],
      "The flame means flammable: put out all flames before you open it."),
      figure=P(118, [sign(170, 72, FLAME, '', '', 42)][0:1], "A red diamond with a flame in it.")),
    D(1, O(1, "o1", "You want to light a gas burner. Put the steps in order.",
      ["Check that the rubber tube has no cracks and sits tightly", "Close the air hole of the burner", "Light a match and hold it beside the top of the burner", "Open the gas tap", "Open the air hole to get a hot blue flame"],
      ["The gas should have no time to spread before it burns.", "So the match burns before the tap is opened.", "With the air hole closed the flame is yellow and easy to see: light it that way.", "Check, close the air hole, match, gas, then air."],
      "Check the tube, close the air hole, light the match, open the gas, open the air hole.")),
    D(1, C(1, "o2", "You need 46 mL of water, right to within 1 mL. What do you take?",
      [("A 250 mL beaker with marks on it", "Its marks are only a guide: at 50 mL it may be out by 5 mL or more."),
       ("*A 100 mL measuring cylinder", "Yes: it can be read to half a millilitre."),
       ("A 25 mL pipette, filled twice", "That gives exactly 50 mL. A pipette measures one fixed volume."),
       ("A test tube, filled to the top", "A test tube has no scale at all.")],
      ["How exact does the volume have to be?", "To within 1 mL.", "Which one has a scale that is good enough?", "The measuring cylinder: it is right to about 0.5 mL."],
      "A measuring cylinder: its readings are good to about 0.5 mL.")),
    D(1, N(1, "o2", "The marks on a beaker are right to within 5%. You fill it to its 200 mL mark. By how many millilitres could the volume be wrong?", 10, "mL", "0.05*200",
      ["What is 5% of 200 mL?", "1% of 200 mL is 2 mL.", "$5 \\times 2$ mL.", "10 mL, too much or too little."],
      "$0.05 \\times 200 = 10$ mL.")),
    D(1, S(2, "o1", "Neha writes down what she did. Which line describes something unsafe?",
      ["I tied my hair back and put my goggles on.", "I filled the test tube to about a third.", "I held it in a holder with its mouth towards the wall.", "When it boiled, I bent over the tube to see if it smelled."], 3,
      "Boiling liquid can jump out of the tube, and she doesn't know what the vapour is. To smell something, stay back and wave a little of the air towards you.",
      ["Think of the tube as something that may spit at any moment.", "Where should your face be?", "Never above the open end.", "Line 4."],
      "Line 4: never bend over a tube that is boiling.")),
    D(1, X(2, "o1", "Sanjay wants to warm some alcohol in a test tube over a small flame. “I'll be careful,” he says. Explain why being careful isn't enough, and what he should do.",
      "Alcohol is flammable, and it turns to vapour easily, even more so when it is warm. The vapour comes out of the tube, spreads over the bench without being seen, and can catch fire when it reaches the flame. However steadily he holds the tube, he can't hold back the vapour. He should put out every flame and heat the alcohol without one: stand the tube in a beaker of hot water from an electric kettle. Alcohol boils at 78 °C, so hot water is hot enough.",
      ["Says that alcohol is flammable.", "Says that its vapour leaves the tube and can reach the flame.", "Says that no flame should burn nearby.", "Suggests hot water, or an electric heater, for the heating."],
      ["What does warm alcohol give off?", "Vapour, which burns.", "Can he keep the vapour away from the flame?", "No. So he needs a way of heating without a flame, such as a beaker of hot water."],
      "The vapour of the alcohol spreads and can catch fire at the flame. Heat it in hot water instead, with every flame out.")),
    D(1, N(3, "o2", "You need 5.0 mL of a solution. A 100 mL cylinder can be read to ±0.5 mL, and a 10 mL cylinder to ±0.1 mL. How many times smaller is the percentage error with the small cylinder?", 5, "", "(0.5/5)/(0.1/5)",
      ["Work out each error as a percentage of 5.0 mL.", "Large cylinder: $0.5/5.0 = 10\\%$.", "Small cylinder: $0.1/5.0 = 2\\%$.", "$10 \\div 2 = 5$ times smaller. Use the smallest cylinder that holds the whole volume."],
      "10% against 2%: five times smaller."), ch=True),
    # ---- Day 2: reading the scales ----
    D(2, READ(N(1, "o3", "What volume does this measuring cylinder show, in millilitres?", 43, "mL", "40+3*10/10",
      ["Look at two numbers on the scale, and count the spaces between them.", "Ten spaces for 10 mL: one mark is 1 mL.", "Read the bottom of the curve.", "Three marks above 40: 43 mL."],
      "One mark is 1 mL, and the bottom of the curve is three marks above 40: 43 mL.", tol=0.001)),
      figure=P(180, [scale_up(120, 12, 84, 154, 33, 53, 10, 10, 43)][0], "placeholder")),
    D(2, READ(N(1, "o3", "What does this burette read? Give two decimals.", 17.35, "mL", "17.35",
      ["The numbers grow downwards. Which number is above the level?", "17. From there count downwards.", "Each mark is 0.1 mL, and the level is between the third and the fourth.", "Half-way between 17.3 and 17.4: 17.35 mL."],
      "Between 17.3 and 17.4, counted downwards: 17.35 mL.", tol=0.0005)),
      figure=P(180, [scale_up(130, 12, 60, 154, 16.6, 18.2, 1, 10, 17.35, True)][0], "placeholder")),
    D(2, N(1, "o3", "A burette reads 1.20 mL before you open the tap and 24.75 mL afterwards. How many millilitres have run out?", 23.55, "mL", "24.75-1.20",
      ["A burette shows how much has run out since the top.", "Subtract the first reading from the second.", "$24.75 - 1.20$.", "23.55 mL."],
      "$24.75 - 1.20 = 23.55$ mL.")),
    D(2, C(2, "o3", "You read a measuring cylinder that stands on a low table, without bending down. What happens to your reading?",
      [("It is too small, because the water looks lower from above", "Follow the line from your eye to the water: it crosses the scale on the front of the glass above the level."),
       ("*It is too large, because you look down through a higher mark", "Yes: the level lies behind the scale, so from above it lines up with a higher mark."),
       ("It is right, because the water doesn't move", "The water doesn't, but the mark that you see in front of it does. Try it with a glass."),
       ("It is right to half a mark, as always", "Reading to half a mark helps only when your eye is at the level.")],
      ["Draw a line from your eye to the middle of the water's surface.", "It passes through the front of the glass, where the scale is.", "From above, does it cross the scale higher or lower than the water?", "Higher, so the number you read is too large."],
      "From above, your line of sight crosses the scale above the level: the reading is too large.")),
    D(2, S(2, "o3", "Ritu weighs some salt. Which of her lines is wrong?",
      ["The empty dish weighs 28.52 g.", "I press zero with the dish on it. The display shows 0.00 g.", "I add salt until the display shows 4.50 g.", "So the salt weighs 4.50 + 28.52 = 33.02 g."], 3,
      "After zero has been pressed, the display leaves out the dish. The salt weighs 4.50 g. The dish and the salt together weigh 33.02 g.",
      ["What does the zero button do?", "From then on the balance doesn't count the dish.", "So what is the 4.50 g?", "The salt alone. Line 4 adds the dish a second time."],
      "Line 4: the display already shows the salt alone, 4.50 g.")),
    D(2, N(2, "o3", "Three times a solution is run out of a burette until a dye changes colour. Use the table. What is the mean volume that was used, in millilitres?", 24.27, "mL", "(24.30-0+48.50-24.30+25.40-1.10)/3",
      ["Subtract for each run first.", "24.30 mL, 24.20 mL and 24.30 mL.", "Add them up and divide by 3.", "$72.80 \\div 3 = 24.27$ mL."],
      "24.30, 24.20 and 24.30 mL: the mean is 24.27 mL.", tol=0.002),
      table=TABLE(["Run", "Before (mL)", "After (mL)"], [["1", "0.00", "24.30"], ["2", "24.30", "48.50"], ["3", "1.10", "25.40"]])),
    D(2, N(3, "o3", "While 20 drops fall from a burette, its reading goes from 12.35 mL to 13.35 mL. The dye should change after 0.35 mL more. How many drops is that?", 7, "", "0.35/((13.35-12.35)/20)",
      ["How much did the 20 drops take?", "1.00 mL, so one drop is $1.00/20 = 0.05$ mL.", "How many times 0.05 mL is 0.35 mL?", "Seven drops. One drop is also half a mark on the scale, so a finer scale would be of no use."],
      "One drop is 0.05 mL, so 0.35 mL is $0.35/0.05 = 7$ drops."), ch=True),
    # ---- Day 3: the model ----
    MODEL(N(1, "o3", "In the model choose the burette, set the slider to 62.5% and your eye to the level. What does the burette read, in millilitres?", 31.25, "mL", "50*0.625",
      ["Set the instrument, then the second slider, then your eye at 0 cm.", "Read the large picture, not the chip.", "It lies between 31.2 and 31.3.", "31.25 mL."],
      "31.25 mL: half-way between 31.2 and 31.3.", tol=0.0005)),
    MODEL(C(2, "o3", "Keep the burette. Now raise your eye to 12 cm above the level. What happens to the reading?",
      [("It becomes too large, as it did with the cylinder", "The line of sight crosses the scale higher up, as before. But what numbers are higher up on a burette?"),
       ("*It becomes too small, because its numbers grow downwards", "Yes: from above you look through a mark that is higher up, and on a burette that is a smaller number."),
       ("It stays right, because a burette is so narrow", "It is narrow, so the mistake is smaller than with a cylinder. But look at the digits: it is there."),
       ("It jumps up and down, so it can't be read at all", "It is quite steady, and wrong.")],
      ["Try it, and compare “You read” with “It really is”.", "From above, your line of sight crosses the scale above the level.", "Which way do the numbers grow on a burette?", "Downwards. So higher up means a smaller number."],
      "The line of sight crosses the scale higher up, and on a burette the numbers there are smaller.")),
    MODEL(N(3, "o3", "Choose the measuring cylinder at 40%, with your eye 12 cm above the level. By what percentage of the true volume is the reading too large?", 7.5, "%", "(43-40)/40*100",
      ["Read both numbers: what you read, and what it really is.", "43 mL and 40 mL.", "The mistake is 3 mL. Compare it with the true volume.", "$3/40 \\times 100 = 7.5\\%$. With 80 mL in it, the same 3 mL would be only half as bad."],
      "$(43 - 40)/40 \\times 100 = 7.5\\%$.")),
    D(3, READ(N(1, "o3", "What temperature does this thermometer show, in °C?", 67, "°C", "60+3.5*10/5",
      ["How many spaces are there between 60 and 70?", "Five, so one mark is 2 °C.", "The top of the thread is half-way between the third and the fourth mark.", "$60 + 3 \\times 2 + 1 = 67$ °C."],
      "One mark is 2 °C, and the thread ends 3½ marks above 60: 67 °C.", tol=0.001)),
      figure=P(180, [scale_up(130, 12, 26, 154, 52, 78, 10, 5, 67, c=2, curve=False)][0], "placeholder")),
    D(3, K(2, "o3", "You read a cylinder from higher and higher above the level. Which graph shows the error of the reading against the height of your eye above the level?", "error of the reading (up) against height of the eye (across)",
      ["flat", "through-origin", "falling-line", "rising-curve-up"], "through-origin",
      "Yes. At the level there is no error, and every centimetre higher adds the same amount.",
      {"flat": "That would mean that the height of your eye makes no difference.", "falling-line": "The error is smallest at the level, not largest.", "rising-curve-up": "In the model, going from 0 to 6 cm adds as much as going from 6 to 12 cm. So the line is straight."},
      ["What is the error when your eye is at the level?", "Zero, so the graph starts at the origin.", "Try 6 cm and 12 cm in the model.", "Twice the height gives about twice the error: a straight line from the origin."],
      "No error at the level, and then in proportion to the height: a straight line through the origin.")),
    D(3, E(2, "o2", "A drop of water is about 0.05 mL. Estimate how many drops there are in a 200 mL glass of water.", 4000, "", 2,
      ["How many drops make 1 mL?", "$1/0.05 = 20$ drops.", "Then multiply by the number of millilitres.", "$200 \\times 20 = 4000$ drops."],
      "$200/0.05 = 4000$ drops. Anything from 2000 to 8000 is a sensible estimate.")),
    D(3, N(3, "o3", "In the model choose the balance. Someone wants 35.00 g of powder but forgets the zero button, and stops when the display shows 35.00 g. The dish weighs 31.40 g. What percentage of the powder that was wanted is really in the dish?", 10.3, "%", "(35-31.4)/35*100",
      ["What does the display show when zero wasn't pressed?", "The dish and the powder together.", "The powder is $35.00 - 31.40 = 3.60$ g.", "$3.60/35.00 \\times 100 = 10.3\\%$: hardly a tenth."],
      "$35.00 - 31.40 = 3.60$ g, which is $10.3\\%$ of 35.00 g."), ch=True),
    # ---- Day 4: the investigation; saw or think ----
    D(4, DATA(2, "o3", "Use your own table. The last column says by how many per cent the jug was wrong. What is its average?", "mean", 0, 2, 2.16, "%",
      ["Work out the last column for each row: the difference between grams and millilitres, divided by the millilitres, times 100.", "Add up the column.", "Divide by the number of rows.", "The average is {value}%."],
      "On average your jug is out by {value}%. Many kitchen jugs are right only to about 5%.", tol=0.06)),
    TOOL(C(1, "o1", "A little concentrated acid splashes on your hand. What do you do first?",
      [("Rub it off with a dry cloth, and then look for the teacher", "Rubbing presses the acid into the skin, and it goes on burning meanwhile."),
       ("*Hold your hand under running water, and call the teacher", "Yes: at once, and for at least twenty minutes."),
       ("Put baking soda paste on it, to use up the acid", "That wastes time and makes heat on the skin. Water, and plenty of it, is always first."),
       ("Wait and see whether it begins to hurt", "By then the acid has already done its damage. Every second counts.")],
      ["What has to happen to the acid?", "It must leave your skin as fast as possible.", "What is close by and washes it off?", "Running water: at once, and for at least twenty minutes."],
      "Rinse at once under running water, for at least twenty minutes, and call the teacher.")),
    D(4, S(2, "o4", "Four lines from a lab notebook. Which one is not an observation?",
      ["The solid is a light green powder.", "When it was heated, it turned black.", "Drops of a clear liquid appeared near the mouth of the tube.", "The powder lost its water and became copper oxide."], 3,
      "Nobody can see that a black powder is copper oxide, or that the clear drops are water. It may well be true, but it is a conclusion and needs a test.",
      ["Which lines would anyone in the room have written?", "Colours, drops and places can be seen.", "Which line says what the substances are?", "Line 4: that is a conclusion."],
      "Line 4 is a conclusion: it says what the substances are, which nobody saw.")),
    D(4, X(3, "o4", "Aarav writes: “I put the tablet in water and it reacted and made carbon dioxide and the water got colder.” Which part did he see, which part did he conclude, and what is missing? Rewrite it as a chemist would.",
      "What he saw: the tablet fizzed, and the water felt colder. What he concluded: that it reacted, and that the gas was carbon dioxide. He never saw either of those. Numbers are missing: how much water, and the temperature before and after. Rewritten: “A tablet was dropped into 100 mL of water at 26.0 °C. Bubbles rose at once, and for two minutes. Then the thermometer showed 23.5 °C. Conclusion: a gas formed, perhaps carbon dioxide, which I could test with lime water.”",
      ["Names something he saw or measured: bubbles, or that the water got colder.", "Names “reacted” or “carbon dioxide” as a conclusion.", "Says that numbers with units are missing.", "Rewrites it with what was seen first and the conclusion apart."],
      ["Could you see that a gas is carbon dioxide?", "No: you see bubbles. The name of the gas is a conclusion.", "How would someone else know how much colder it got?", "He should give both temperatures and the volume of water, and write the conclusion on a line of its own."],
      "Seen: bubbles, colder water. Concluded: a reaction, carbon dioxide. Missing: volumes, temperatures, units.")),
    D(4, N(2, "o4", "A beaker of water is heated steadily, and the temperature is written down every minute. In one reading two digits were swapped. What should it have been, in °C?", 45, "°C", "38+7",
      ["By how much does the temperature rise each minute?", "By 7 °C, in most of the rows.", "Which reading breaks the pattern?", "54 °C after 3 minutes. $38 + 7 = 45$ °C, with its digits swapped."],
      "The temperature rises by 7 °C a minute, so after 3 minutes it was 45 °C, not 54 °C.", tol=0.001),
      table=TABLE(["Time (min)", "Temperature (°C)"], [["0", "24"], ["1", "31"], ["2", "38"], ["3", "54"], ["4", "52"], ["5", "59"]])),
    D(4, N(3, "o3", "Each reading of a burette may be wrong by 0.05 mL. You use the difference of two readings, 24.30 mL. In the worst case both mistakes add up. How large is that, as a percentage of the volume?", 0.41, "%", "0.1/24.30*100",
      ["In the worst case one reading is too low and the other too high.", "Then the difference is wrong by $2 \\times 0.05 = 0.10$ mL.", "Compare 0.10 mL with 24.30 mL.", "$0.10/24.30 \\times 100 = 0.41\\%$."],
      "$0.10/24.30 \\times 100 = 0.41\\%$, more than ten times better than a beaker.", tol=0.03)),
    D(4, N(3, "o3", "You found that your jug always holds 2.5% more water than its mark says. A recipe needs 250 g of water. To which mark should you fill the jug, in millilitres?", 244, "mL", "250/1.025",
      ["At the mark 100 mL the jug holds 102.5 g.", "So the water is 1.025 times the mark.", "Mark = $250/1.025$.", "244 mL. A known, steady error can be put right with a sum."],
      "$250/1.025 = 244$ mL."), ch=True)],
  exit=[
    C(1, "o1", "The sign on a bottle shows drops falling on a hand and on a block. What does it mean, and what do you do?",
      [("It is wet: carry the bottle with a dry cloth", "The drops aren't water. Look at what they do to the hand."), ("It burns easily: put out every flame near it", "That is the sign with the flame."),
       ("*It eats into skin and metal: wear goggles and gloves", "Yes: the sign means corrosive."), ("It is only for washing hands: use it at the sink", "The sign is a warning. The drops are eating into the hand.")],
      ["What do the drops do to the hand and to the block?", "They eat into them.", "The word for that is corrosive.", "Protect your eyes and hands: goggles and gloves."],
      "Corrosive: it eats into skin and metal, so wear goggles and gloves."),
    C(1, "o2", "You have to let a solution run into a flask, stop when a dye changes colour, and then say how much you used, to 0.05 mL. Which instrument do you need?",
      [("A beaker with marks", "You can pour from it, but not drop by drop, and its marks are rough."), ("A measuring cylinder", "It is read to 0.5 mL, and you can't stop it with a tap."),
       ("A 25 mL pipette", "It gives one fixed volume. You don't know yet how much you will need."), ("*A 50 mL burette", "Yes: it has a tap, and a scale that is read to 0.05 mL.")],
      ["It must have a tap, or you can't stop in time.", "It must show any volume, not just one.", "To 0.05 mL.", "The burette does all three."],
      "A burette: it has a tap and is read to 0.05 mL."),
    READ(N(1, "o3", "What volume does this cylinder show, in millilitres?", 17, "mL", "10+3.5*10/5",
      ["Count the spaces between 10 and 20.", "Five, so one mark is 2 mL.", "The bottom of the curve is half-way between the third and the fourth mark above 10.", "$10 + 3 \\times 2 + 1 = 17$ mL."],
      "One mark is 2 mL: $10 + 3.5 \\times 2 = 17$ mL.", tol=0.001)),
    N(2, "o3", "A dish with sugar weighs 45.10 g. You tip the sugar into a cup and weigh the dish again, with a few grains still on it: 32.85 g. How many grams of sugar are in the cup?", 12.25, "g", "45.10-32.85",
      ["What was on the balance the first time?", "The dish, all the sugar and the grains.", "The second time the sugar in the cup is missing.", "$45.10 - 32.85 = 12.25$ g."],
      "$45.10 - 32.85 = 12.25$ g."),
    X(2, "o4", "A student heats a white solid and writes: “It melted and gave off water.” Which part is an observation and which a conclusion? What could the student write instead of the conclusion?",
      "“It melted” is an observation: anyone could see the solid turn into a liquid. “It gave off water” is a conclusion, because the student only saw something like steam, or drops of a clear liquid on the cool part of the tube. Instead the student should write what was seen: “Drops of a clear, colourless liquid formed near the mouth of the tube.” Then, on another line: “This may be water. I would test it.”",
      ["Names the melting as an observation.", "Names “gave off water” as a conclusion.", "Says what was really seen: drops, mist or steam.", "Keeps the conclusion apart, or suggests a test."],
      ["Which part would everyone in the room agree on?", "That the solid melted.", "How does the student know that it was water?", "He doesn't: he saw drops or mist. Write that, and put the idea about water on its own line."],
      "Melting was seen. “Water” is a conclusion: what was seen is drops of a clear liquid.")],
  prediction=PRED("eye", "A **measuring cylinder** holds 46.5 mL of water. At first your eye is level with the water. Then you stand up a little, and look down at it from 12 cm higher. The water doesn't change.",
      "The reading goes up, from 46.5 mL to 49.5 mL, although nothing has happened to the water. The scale is on the front of the glass, and the middle of the water's surface is a little behind it. From above, your line of sight to the water crosses the scale higher up, at a larger number. With your eye at the level the two are in line.",
      "On the left you see the instrument from the side, with your eye and the line from it to the level. On the right is what you see: the scale, enlarged, with the level in front of a mark. “It really is” gives the true value.",
      frm=0, to=12, set={"tool": 0, "amount": 46.5, "zero": 1}, question="Move your eye from **0 cm** to **12 cm** above the level. What happens to the reading?", caption="Watch where the red line crosses the scale."),
  inv=INV("How well does a kitchen jug measure?",
      "The mark to which you fill the jug: 100, 200, 300, 400 and 500 mL", "The mass of the water, which tells you its true volume",
      ["The same jug, on a level table", "The same scale, set to zero with the empty jug on it", "Your eye at the level, every time"],
      ["Put the empty, dry jug on a kitchen scale and press zero.", "Fill it with water to the 100 mL mark. Bend down, so that your eye is at the level.", "Read the scale: 1 g of water is 1 mL, so the grams are the true millilitres.", "Go on in the same way to 200, 300, 400 and 500 mL.", "Now empty it, fill it to 200 mL again, but look down from above while you do it. What does the scale say this time?"],
      "Use cold tap water. Wipe up spills at once: wet floors are slippery, and water doesn't belong near a plug. No scale? Fill the jug from a medicine cup or a syringe with a scale, and count the millilitres.",
      [("Mark on the jug", "mL"), ("Water in it", "g"), ("Jug is wrong by", "%")],
      "For the last column, take the difference between the first two, divide it by the first, and multiply by 100. Is the jug wrong by the same percentage everywhere? How much worse was the reading from above?"),
  sample=[[100, 104, 4], [200, 205, 2.5], [300, 304, 1.3], [400, 407, 1.8], [500, 506, 1.2]],
  vocab=[("Hazard sign", "A red diamond on a bottle that says what is dangerous about it."), ("Corrosive", "Eats into skin, eyes or metal."), ("Meniscus", "The curved surface of a liquid in a tube; read its lowest point."),
         ("Burette", "A long tube with a tap and a fine scale, for letting out a measured volume."), ("Tare", "To set a balance to zero with the empty dish on it."), ("Observation", "What you saw, heard, smelled or measured, without explaining it.")],
  judge=J("Two students weigh the same coin three times. Kabir's balance shows 3.79 g, 3.80 g and 3.79 g, but it already showed 0.50 g before he put the coin on. Zoya's cheaper balance was set to zero. It shows 3.3 g, 3.2 g and 3.3 g. Whose result is closer to the coin's real mass?",
      "Kabir: “Mine. It has two decimals, and my three readings agree.”",
      "Zoya: “Mine. Yours are all half a gram too high.”",
      "b", "Zoya is right. Kabir's readings agree, but each contains the same 0.50 g that was there before the coin: really it is about 3.29 g. More digits, and readings that agree, don't show an error that is the same every time. If he subtracts 0.50 g, his result becomes the better one.", DIGITS),
  puzzle=("Marie Curie worked for years with radium, carried it in her pocket and admired its glow in the dark. No bottle in her lab had a hazard sign. Her notebooks of the 1890s are kept in boxes lined with lead in Paris, and whoever wants to read them has to wear protective clothing. Half of any piece of radium is left after 1600 years. How much of the radium on their pages is still there today? And why did she have no signs?",
      "Nearly all of it. 1600 years take away half. The notebooks are about 130 years old, which is less than a tenth of 1600 years, so only a few per cent has gone: about 95% is left. She had no signs because nobody knew. She and her husband had only just discovered radium, and the harm it does shows after years, not at once. Signs hold what people before us had to find out, often by being hurt. That is why a chemist who doesn't know a substance treats it as dangerous until it has been shown to be safe."),
  toolkit=("Working safely", "Before you start, go through the plan and ask three things at every step: **What could go wrong? How bad would it be? What will I do about it?** The first two are the hazard and the risk, and the third is your precaution. “Hot water, could scald, so the kettle stands at the back of the table” is worth more than “I will be careful”. Write the precautions into the method, where they are needed."))

# The pictures of scales get their descriptions here.
for w in T1["workedExamples"][:1]: w["figure"]["alt"] = "Part of a measuring cylinder with the numbers 30 and 40 and five spaces between them. The bottom of the curve is at the third mark above 30."
_alts = {"43": "Part of a measuring cylinder with the numbers 40 and 50 and ten spaces between them. The bottom of the curve is three marks above 40.", "17.35": "Part of a burette with the numbers 17 and 18, growing downwards, and ten spaces between them. The level is between the third and the fourth mark below 17.", "67": "Part of a thermometer with the numbers 60 and 70 and five spaces between them. The red thread ends half-way between the third and the fourth mark above 60."}
for q in T1["problems"]:
    if q.get("figure", {}).get("alt") == "placeholder": q["figure"]["alt"] = _alts[f'{q["answer"]["value"]:g}']

# Mastery: safe habits; reading the instruments (and choosing them, and writing down what they say).
set_topics(T1, {"o1": "chem.lab-safety", "o2": "chem.instruments", "o3": "chem.instruments", "o4": "chem.lab-safety"})
