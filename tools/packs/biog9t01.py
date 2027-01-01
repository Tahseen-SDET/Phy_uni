"""Grade 9 Biology, T1 Slides, drawings and sizes (NCERT Class 9 Ch 2, activities 2.1 and 2.3; CBSE experiment 4; ICSE 9 practical work;
IGCSE 2.2 and AO3). Two concepts: making a temporary slide and drawing it; magnification and real size.
Facts: a cell of onion skin is about 0.25 mm long, a cheek cell about 0.06 mm. With a 10x eyepiece of field number 20 the view is 5 mm
wide at 4x, 2 mm at 10x and 0.5 mm at 40x. Safranin and iodine for onion skin, methylene blue for cheek cells. Written with NCERT's
Chapter 2 (Exploration, 2026-27) at hand."""
from lib import *
from draw import P, ar, box, circ, dim, dot, gl, ic, ln, set_topics, tx
from bio import *

MORE = "The stronger the magnification, the more you see."
ART = "A good biological drawing looks like a photo, with shading and colours."
BUBBLE = "Round black rings on a slide are large cells."

# ---------- pictures ----------
def slide(x, y, w=92): return [blob(roundbox(x, y, w, 6, 2), GLASS, GLASSE, 1.6)]
def steps():
    it = [blob([(8, 96), (20, 128), (52, 140), (84, 128), (96, 96), (52, 84)], '#f6e3ee', '#a0507c', 2), blob([(20, 98), (34, 124), (52, 130)], edge='#d3a3bd', w=1.6, open=True), blob([(84, 98), (70, 124), (52, 130)], edge='#d3a3bd', w=1.6, open=True), blob([(40, 92), (52, 86), (78, 96), (90, 112), (70, 108)], '#fffafd', '#a0507c', 1.6)]
    it += [ln([[112, 126], [88, 108]], 5, 2.4), ln([[116, 120], [90, 106]], 5, 2.4)]                                 # tweezers
    it += slide(128, 88) + [blob([(150, 94), (156, 101), (186, 101), (192, 94)], '#a9d3f3', '#5b93c4', 1.4), blob([(158, 97), (172, 99), (184, 97)], edge='#a0507c', w=3, open=True)]
    it += slide(240, 88) + [blob([(262, 94), (268, 101), (298, 101), (304, 94)], '#e7a3c2', '#a0507c', 1.4), blob(roundbox(278, 118, 10, 26, 4), '#f3dce7', '#a0507c', 1.6), blob([(283, 118), (283, 110)], edge='#a0507c', w=3, open=True), blob([(283, 109), (279.5, 103.5), (283, 101), (286.5, 103.5)], '#c9487f', None)]
    it += slide(352, 88) + [blob([(374, 94), (380, 101), (410, 101), (416, 94)], '#e7a3c2', '#a0507c', 1.4), blob([(374, 95), (424, 126)], edge=GLASSE, w=4, open=True), blob([(440, 142), (425, 127)], edge='#33415c', w=2.6, open=True)]
    return P(160, it + [tx('1 peel off', 60, 62), tx('a thin skin', 60, 44), tx('2 lay it flat', 174, 62), tx('in a drop of water', 174, 44), tx('3 stain it', 286, 62), tx('one drop of dye', 286, 44), tx('4 cover it', 398, 62), tx('lower slowly', 398, 44)],
             "Four steps. Peel a thin skin off a layer of onion with tweezers. Lay it flat in a drop of water on a glass slide. Add one drop of stain. Lower a thin cover slip slowly from one side with a needle, so that no air is caught.", W=460)
STEPS = steps()
def cellgood(x, y, s=1.0):
    return [ln([[x, y], [x + 108 * s, y + 3], [x + 110 * s, y + 46 * s], [x + 3, y + 44 * s], [x, y]], 5, 1.8), ln([[x + 5, y + 5], [x + 103 * s, y + 8], [x + 105 * s, y + 41 * s], [x + 8, y + 39 * s], [x + 5, y + 5]], 5, 1.4), dict(ellipse=[x + 84 * s, y + 24 * s, 9 * s, 7 * s], c=5)]
def sketchy():
    good = cellgood(26, 78) + [ln([[110, 102], [150, 102]], 5, 1.3), tx('nucleus', 154, 97, None, 'start'), ln([[135, 90], [150, 82]], 5, 1.3), tx('cell wall', 154, 77, None, 'start'), ln([[60, 106], [60, 140]], 5, 1.3), tx('cytoplasm', 60, 144), tx('Onion cell, × 400', 82, 56, None), ln([[56, 46], [108, 46]], 5, 2.6), tx('0.1 mm', 82, 30)]
    d = 250; bad = [blob([(d + 4, 80), (d + 56, 74), (d + 112, 84), (d + 108, 126), (d + 50, 130), (d + 2, 122)], '#c9c3d6', '#6b6385', 1.2), blob([(d, 82), (d + 60, 78), (d + 114, 82), (d + 106, 128), (d + 52, 126), (d + 4, 125)], edge='#6b6385', w=1.4, open=True), blob([(d + 6, 78), (d + 58, 80), (d + 110, 80)], edge='#6b6385', w=1.2, open=True), blob(oval(d + 80, 102, 11, 9, 0, 9), '#4f4868', '#2f2a44', 1)]
    bad += [blob([(d + 10 + i * 9, 84), (d + 22 + i * 9, 120)], edge='#8f88a6', w=1, open=True) for i in range(8)] + [ar(d + 150, 130, d + 92, 106, 5, 1.6), tx('nucleus', d + 152, 134, None, 'middle'), ar(d + 140, 70, d + 20, 92, 5, 1.6), tx('wall?', d + 150, 60)]
    return P(168, good + bad + [tx('good', 82, 6, 3), tx('not good', d + 62, 6, 2)],
             "Two drawings of one onion cell. The good one has thin clear lines, no shading, straight label lines without arrowheads, a title with the magnification, and a bar for 0.1 millimetres. The other one has fuzzy double lines, is shaded, has arrows that cross the cell, and no title or scale.", W=430)
DRAW = sketchy()
def fieldview():
    it = [circ(84, 92, 74, 5, False)]; R = 74
    for j in range(-4, 5):
        y = 92 + j * 17; h = max(0, R * R - (j * 17) ** 2) ** .5
        if h: it.append(blob([(84 - h, y), (84 + h, y)], edge=STAINE, w=1.6, open=True))
        for i in range(-4, 5):
            x = 84 + i * 37 + (18 if j % 2 else 0) - 8; 
            if all((x - 84) ** 2 + (v - 92) ** 2 < R * R for v in (y, y + 17)): it += [blob([(x, y), (x, y + 17)], edge=STAINE, w=1.6, open=True)]
            if (x + 24 - 84) ** 2 + (y + 8 - 92) ** 2 < (R - 5) ** 2: it.append(blob(oval(x + 24, y + 8, 2.6, 2.2, 0, 6), NUCS))
    return P(184, it + [dim(10, 178, 158, 178, '', 0, 0), tx('view: 1 mm', 84, 184 - 2, 3), tx('4 cells from side to side', 176, 112, None, 'start'), tx('1 mm = 1000 µm', 176, 84, None, 'start'), tx('1000 µm ÷ 4 = 250 µm', 176, 62, 1, 'start')],
             "A round view 1 millimetre wide, filled with long onion cells. Four of them fit from side to side. So one is 1000 micrometres divided by 4, which is 250 micrometres.", W=340)
VIEW = fieldview()
S_ = [blob(roundbox(40, 62, 260, 26, 3), GLASS, GLASSE, 2), blob([(92, 88), (104, 112), (150, 118), (190, 118), (236, 112), (248, 88)], '#c9e3f7', '#5b93c4', 1.6), blob([(116, 97), (150, 101), (186, 97), (222, 100)], edge=STAINE, w=8, open=True), blob(roundbox(94, 117, 152, 9, 2), '#eef7fd', GLASSE, 1.8), blob(oval(210, 109, 7, 5.5, 0, 9), '#ffffff', '#33415c', 2)]
MOUNT = P(184, S_, "A slide seen from the side, much enlarged, with five numbered parts: the thick glass at the bottom, a drop of liquid on it, a thick pink line in the drop, a thin glass on top, and a small empty ring in the liquid.")
PINS = [('slide', (60, 30), (74, 74), 'the thick glass at the bottom', 'It carries everything.', ['glass slide']), ('water', (24, 124), (108, 107), 'the liquid between the two glasses', 'It keeps the cells from drying out.', ['water with stain', 'drop of water', 'stain']), ('specimen', (170, 30), (160, 100), 'the coloured layer in the liquid', 'This is what you want to look at.', ['onion skin', 'cells', 'onion peel', 'skin']),
        ('cover slip', (170, 160), (170, 121.5), 'the thin glass on top', 'It presses everything flat, and keeps the lens clean.', ['coverslip', 'cover glass']), ('air bubble', (316, 124), (213, 109), 'the small empty ring', 'It got in because the glass was dropped too fast.', ['bubble', 'air'])]
SNAP = lambda um, mm, t: P(118, [blob(oval(170, 66, 84, 38, 0, 14, .05, 4), '#cfe6d8', '#3f8f6a', 2), blob(oval(146, 68, 15, 13, 0, 9), NUCE), dim(86, 18, 254, 18, '', 0, 0), tx(t, 170, -2, 3)], f"A cell in a photo. In the photo it is {mm} millimetres long.")

T1 = pack2("T1", year="bio-g9", sim="scope", covers=["bio.slides", "bio.sizes"], prereq=["bio.cell-types", "meth.units", "math.ratio"], focus="making a slide, drawing it, and working out real sizes",
  outcomes=["I can make a temporary slide, and give the reason for every step.",
            "I can set a microscope, and say what goes wrong when the picture is dark, blurred or full of rings.",
            "I can draw what I see by the rules, with a title, labels and a scale.",
            "I can work out a magnification, and the real size of something from its picture."],
  hook="Put a whole onion under a microscope and you see nothing at all: a dark shadow. Peel off the thinnest skin you can find, and lay it in a drop of water. Now you see pale lines, and hardly anything inside. Add one drop of red dye, and there they are: hundreds of cells, each with its nucleus. What did the peeling do, and what did the dye do?",
  reveal="The light in a microscope comes from below, and has to pass through whatever you look at. A whole onion stops it. One single layer of cells lets it through, and no cell hides behind another. But cells are mostly water, and water is clear. So you see glass on glass. A stain sticks to some parts more than to others, above all to the nucleus, and these parts become dark. Thin lets you look in. Stain lets you tell things apart. This week you learn both, and then how to measure what you see.",
  core="To see cells you need them **thin**, **wet** and **stained**, flat under a cover slip. This is a **temporary slide**. Begin with the weakest lens, focus, and only then turn to a stronger one. **Draw** what you see, not what you expect: clear lines, no shading, straight label lines, a title and a scale. And **measure**: real size = size in the picture ÷ magnification. If you know how wide the view is, you can also count the cells across it.",
  chapter=[
    SEC("Four steps to a slide",
        "Cut a layer out of an onion. On its inner side is a skin as thin as tissue paper. Peel off a small piece with tweezers, and lay it at once into a drop of water on a **glass slide**. Spread it with a needle. Folds are two layers thick, and dark. Add a drop of **stain**: safranin or iodine for plant cells. Then put one edge of the **cover slip** into the drop and lower it slowly.",
        figure=STEPS, after="For your own cells, stroke the inside of your cheek with a cotton bud, and wipe it over a slide. Stain them with methylene blue."),
    SEC("Why so careful?",
        "**Water** keeps the cells from drying out and shrivelling. The **stain** makes the nucleus show. The **cover slip** presses the cells flat and keeps the lens clean. If it falls down flat, air is caught, and **air bubbles** look like perfect black rings. Real cells are never so round and so dark at the edge. Too much liquid lets everything float about. Soak up the rest with a strip of filter paper."),
    SEC("Setting the microscope",
        "Turn the weakest objective into place first. It shows the largest piece of the slide, so you find your cells easily. Look from the side and bring the lens close to the slide. Then look through the eyepiece and turn the knob so that the lens moves **away**, until the picture is sharp. In this way you can't push the lens through the glass. Move the cells to the middle, and turn to the next lens.\n\nA stronger lens needs more light, and it shows less: a smaller piece, larger. Only a thin slice of the cells is sharp at a time. Turn the fine knob a little up and down, and you look through the cell from top to bottom, like a lift that goes from floor to floor."),
    SEC("Draw it",
        "Use a sharp pencil. Draw large, with single clear lines. Don't shade. Draw two or three cells carefully rather than fifty badly, and only what you really see. Label lines are straight, touch the part they name, and have no arrowheads. Write what it is, and how many times it is enlarged.",
        figure=DRAW),
    SEC("How large is it really?",
        "**Magnification** says how many times as large the picture is as the thing itself. Put both lengths into one unit and divide.\n\nYou can also count. Lay a clear ruler under the weakest lens and read how wide the **field of view** is. Count the cells from side to side, and divide.",
        figure=VIEW, after="On the microscope itself, multiply: a 10× eyepiece and a 40× objective enlarge 400 times.")],
  points=["Thin, wet, stained, covered: then light can pass and the parts show.",
          "Lower the cover slip from one side. Black rings are air bubbles.",
          "Weakest lens first. A stronger one shows a smaller piece and needs more light.",
          "Draw clear single lines, no shading, straight label lines, a title and the magnification.",
          "Magnification = size in the picture ÷ real size, both in one unit."],
  eqs=[("\\text{magnification} = \\frac{\\text{size in the picture}}{\\text{real size}}", "Both lengths in the same unit. The magnification has no unit."),
       ("\\text{size of one cell} = \\frac{\\text{width of the view}}{\\text{cells across it}}", "For cells that lie side by side from edge to edge.")],
  mis=[(MORE, "You see it larger, but you see less of it: at 40× only a hundredth of the area that you saw at 4×. The picture is also darker, and only a thin slice is sharp. Good workers use the weakest lens that shows what they need."),
       (ART, "A drawing for science shows where things are and how large they are. Shading hides the edges, and colours that you didn't see are invented. A plain line says: here is the wall. Keep the shading for the art class."),
       (BUBBLE, "A perfectly round ring with a thick black edge is an air bubble. Light is bent at its edge and misses your eye. Cells have corners or soft, uneven outlines, and something inside.")],
  worked=[
    WX("From a photo to the real cell", "In a photo a cell is 42 mm long. Beside it stands “× 600”. How long is the cell in life, in micrometres?",
       [STEP("plan", "Real size = size in the picture ÷ magnification. Change to µm first, because the answer will be small."),
        STEP("solve", "$42\\,\\text{mm} = 42\\,000$ µm."),
        STEP("solve", "$42\\,000 \\div 600 = 70$ µm."),
        STEP("check", "Plant and animal cells are 10 to 100 µm long, so 70 µm is sensible.")],
       "70 µm", slip="Multiplying by 600. That would give a cell 25 metres long. In life it is always smaller than in the picture.", figure=SNAP(70, 42, '42 mm in the photo')),
    WX("How many times enlarged?", "Ravi's drawing of a cheek cell is 9 cm wide. The real cell is 60 µm wide. What magnification does he write under it?",
       [STEP("plan", "Picture ÷ real size, in one unit. Take micrometres."),
        STEP("solve", "$9\\,\\text{cm} = 90\\,\\text{mm} = 90\\,000$ µm."),
        STEP("solve", "$90\\,000 \\div 60 = 1500$."),
        STEP("check", "He looked through the microscope at 400 times, but he drew larger than he saw. So “× 400” would be wrong. The magnification belongs to the drawing.")],
       "× 1500", slip="Writing the magnification of the microscope under the drawing. Measure your drawing instead."),
    WX("What went wrong?", "Four pupils look at their slides. Anu sees only black rings. Bilal sees pale lines and no nuclei. Chitra sees dark, blurred heaps. Dev sees nothing but white light. Help them.",
       [STEP("plan", "For each picture ask: which step would cause exactly this?"),
        STEP("solve", "Anu: air bubbles. She dropped the cover slip. Lift it, add water, and lower it slowly from one side."),
        STEP("solve", "Bilal: no stain. Put a drop at one edge of the cover slip and draw it through with filter paper at the other edge."),
        STEP("solve", "Chitra: the skin is folded, several layers thick. She needs a new, flat piece."),
        STEP("solve", "Dev: his cells aren't in the view, or the lamp is far too bright. Back to the weakest lens, and search."),
        STEP("check", "Each has changed one step only. So each will see whether the guess was right.")],
       "Bubbles, no stain, folds, and no cells in the view"),
    WX("Counting cells across", "With the 10× objective the view is 2 mm wide. Eight onion cells fit from side to side. How long is one cell? How many would you count with the 40× objective, whose view is 0.5 mm wide?",
       [STEP("plan", "Length of a cell = width of the view ÷ number of cells. Then use this length for the other view."),
        STEP("solve", "$2\\,\\text{mm} = 2000$ µm, and $2000 \\div 8 = 250$ µm."),
        STEP("solve", "$0.5\\,\\text{mm} = 500$ µm, and $500 \\div 250 = 2$ cells."),
        STEP("check", "The lens is four times as strong, so the view is a quarter as wide, and you see a quarter of the cells: 8 ÷ 4 = 2.")],
       "250 µm, and 2 cells at 40×",
       your_turn=(1, N(1, "o4", "The view is 2 mm wide, and 8 cells fit across it. How long is one cell, in micrometres?", 250, "µm", "2000/8",
           ["Change 2 mm to micrometres.", "2000 µm.", "8 cells share this length.", "$2000 \\div 8 = 250$ µm."], "$2000 \\div 8 = 250$ µm.")))],
  problems=[
    # ---- Day 1: making the slide ----
    D(1, O(1, "o1", "Put the steps for a slide of onion skin in order.", ["Peel a thin skin off the onion", "Lay it flat in a drop of water", "Add a drop of stain", "Lower the cover slip from one side"],
      ["Which step makes the cells thin enough?", "Peeling. What must happen at once, so that they don't dry out?", "They go into water. Then comes the colour.", "Peel, water, stain, cover."], "Peel, water, stain, cover slip.")),
    D(1, LABEL(1, "o1", "This is a slide seen from the side, much enlarged. Give each numbered part its name.", MOUNT, PINS,
      ["There are two pieces of glass, a thick one and a thin one.", "The cells lie between them, in a drop of liquid.", "One part shouldn't be there at all.", "1 slide, 2 water, 3 specimen, 4 cover slip, 5 air bubble."], "1 slide, 2 water, 3 specimen (the onion skin), 4 cover slip, 5 air bubble.", extra=["lens"])),
    D(1, C(1, "o1", "Why must the piece of onion be so thin?", [("So that it fits under the cover slip", "A thicker piece would fit as well, with some pressure."), ("*So that light can pass through it", "Yes: and so that no cell hides behind another."), ("So that it takes up less stain", "You want it to take up stain."), ("So that the cells in it stay alive", "Thin pieces dry out faster, not slower.")],
      ["Where does the light in a microscope come from?", "From below the slide.", "Where does it have to go?", "Through the onion and into the lens."], "The light comes from below and has to pass through.")),
    D(1, C(1, "o1", "Why do you lower the cover slip from one side and not let it fall?", [("So that the thin glass doesn't break when it lands", "It is light. It wouldn't break."), ("So that the stain can't run out", "A little always runs out. Filter paper takes it up."), ("So that the cells don't move away", "They move a little in any case."), ("*So that the air can get out at the other side", "Yes: or it is caught, and forms bubbles.")],
      ["What lies between the two glasses at first?", "Water, and air.", "Where can the air go, if the glass comes down like a closing book?", "Out at the open side."], "The water pushes the air out at the open side, and no bubbles are left.")),
    D(1, N(1, "o4", "A microscope has a 10× eyepiece and a 40× objective. How many times does it enlarge?", 400, "", "10*40",
      ["The objective enlarges first, and the eyepiece enlarges that image again.", "So are the numbers added or multiplied?", "Multiplied.", "$10 \\times 40 = 400$."], "$10 \\times 40 = 400$ times.")),
    D(1, X(3, "o1", "Sana wants to save time. She takes cells from her cheek, lets them dry on the slide, and looks at them without water, stain and cover slip. Describe what she will see, and why.",
      "She will see very little. Without water the cells dry out and shrink, so they lose their shape. Without stain they are nearly as clear as the glass, and she can't find a nucleus. Without a cover slip the cells lie at different heights, so only a part of them is sharp at a time, and the lens can touch them and become dirty.",
      ["Says that the cells dry out or shrink without water.", "Says that without stain the cells or nuclei can hardly be seen.", "Says that without a cover slip they aren't flat, or the lens gets dirty.", "Says that the picture is poor: pale, shrunken or not sharp."],
      ["Take the three missing things one by one.", "What does water do for a cell?", "It keeps it from drying out. And the stain?", "It makes the nucleus visible. The cover slip makes everything flat."],
      "Dried, shrunken, nearly clear cells, and only some of them sharp.")),
    D(1, X(3, "o2", "Look at a letter **e** cut from a newspaper, and the microscope shows it upside down and turned round. You want to follow a tiny animal that swims out of the view to the **right**. Which way do you push the slide, and why?",
      "The microscope turns everything round: left and right, up and down. The animal seems to swim to the right, so in life it swims to the left. To bring it back into the middle I have to push the slide to the right, in the direction in which it seems to leave. This feels wrong at first. Without a microscope I would push it to the left to bring it back.",
      ["Says that the microscope swaps left and right.", "Says that the animal really swims to the left.", "Says to push the slide to the right.", "Gives the reason: the picture moves the opposite way to the slide."],
      ["If you push the slide to the right, which way does the picture move?", "To the left, because everything is turned round.", "The animal is at the right edge, and you want it in the middle.", "So the picture must move to the left: push the slide to the right."],
      "Push it to the right. The picture then moves to the left, and brings the animal back to the middle."), ch=True),
    # ---- Day 2: sizes ----
    D(2, N(1, "o4", "A cell is 35 mm long in a photo that is enlarged 500 times. How long is it in life, in micrometres?", 70, "µm", "35000/500",
      ["Real size = size in the picture ÷ magnification.", "35 mm = 35,000 µm.", "$35\\,000 \\div 500$.", "70 µm."], "$35\\,000 \\div 500 = 70$ µm.")),
    D(2, N(1, "o4", "A red blood cell is 8 µm wide. In a book it is drawn 4 cm wide. What is the magnification of the drawing?", 5000, "", "40000/8",
      ["Both lengths in micrometres, please.", "4 cm = 40 mm = 40,000 µm.", "Picture ÷ real size: $40\\,000 \\div 8$.", "5000."], "$40\\,000 \\div 8 = 5000$.")),
    D(2, C(2, "o2", "Your slide is sharp with the 10× objective. You turn to 40×, and the picture becomes dark. What do you do first?", [("*Open the diaphragm, or turn up the lamp", "Yes: the stronger lens looks at a tiny spot and gets little light from it."), ("Add more stain at the edge of the glass", "That would make it darker still."), ("Turn the coarse knob until it gets lighter", "That changes the focus, and you could break the slide."), ("Make a new slide, because this one is used up", "It was fine a moment ago.")],
      ["What did you change?", "The lens.", "How much of the slide does the new lens see?", "Only a small spot, so little light comes from it. Give it more."], "A stronger objective takes light from a smaller spot, so it needs more light.")),
    D(2, S(1, "o3", "Ishaan has written down rules for drawings. Which one is wrong?", ["Use a sharp pencil and single lines.", "Shade the cells to make them look round.", "Draw label lines without arrowheads.", "Write the magnification beside it."], 1, "No shading. It hides the edges, and edges are what you want to show.",
      ["Which rule makes the drawing prettier, but not clearer?", "Think of what shading does to an edge.", "It hides it.", "Line 2 is wrong."], "Line 2: biological drawings are not shaded.")),
    D(2, N(2, "o4", "You lay a clear ruler under the 4× objective and count 5 mm from side to side. 20 onion cells fit across. How long is one of them, in micrometres?", 250, "µm", "5000/20",
      ["How many micrometres are 5 mm?", "5000 µm.", "Divide by the number of cells.", "$5000 \\div 20 = 250$ µm."], "$5000 \\div 20 = 250$ µm.")),
    D(2, C(2, "o3", "You drew an onion cell 125 mm long. In life it is 250 µm long. Your microscope was set to 100×. What do you write under the drawing?", [("× 100, because this is how you saw it", "You didn't draw it as large as you saw it."), ("*× 500, because this is how large you drew it", "Yes: 125,000 µm ÷ 250 µm = 500."), ("× 1250, because you divide 125 by 0.1", "Where does the 0.1 come from? Change 125 mm to µm."), ("Nothing, because a drawing has no magnification", "Then nobody could work out the real size.")],
      ["The number belongs to the drawing, not to the microscope.", "Put both lengths into micrometres.", "$125\\,\\text{mm} = 125\\,000$ µm.", "$125\\,000 \\div 250 = 500$."], "$125\\,000 \\div 250 = 500$: write × 500.")),
    D(2, N(3, "o4", "On a photo there is a bar 18 mm long, and above it stands “30 µm”. A chloroplast in the same photo is 3 mm long. How long is it in life, in micrometres?", 5, "µm", "3*30/18",
      ["You don't need the magnification. Compare with the bar.", "18 mm in the photo are 30 µm in life.", "So how much is 1 mm?", "$30 \\div 18 = 1.67$ µm, and 3 mm are 5 µm."], "$3 \\times 30 \\div 18 = 5$ µm."), ch=True),
    # ---- Day 3: the model ----
    MODEL(N(1, "o4", "In the model choose onion skin and the 10× objective, and set focus and lamp until the picture is sharp and clear. How many cells lie side by side across the view?", 8, "", "2/0.25",
      ["Three things must fit: the lens, the knob and the lamp.", "The coloured box at the top says when it is sharp and clear.", "Read the red number on the right, or count.", "8 cells."], "The view is 2 mm wide and a cell 0.25 mm long: 8 cells.")),
    MODEL(C(2, "o2", "Turn from the 4× to the 40× objective, and leave lamp and knob as they are. What is the first thing that you have to change?", [("The knob, because the picture is always blurred after a change", "Look: it is at 50, and it stays sharp."), ("The slide, because the cells have gone", "They are there, only hard to see."), ("*The lamp, because the picture is too dark", "Yes: 25% is enough at 4×, but not at 40×."), ("Nothing: it is as good as before", "Read the coloured box at the top.")],
      ["Read the coloured box at the top.", "It says that the picture is too dark.", "Which slider helps?", "The lamp: about 80% is right for 40×."], "The stronger lens needs more light.")),
    D(3, N(3, "o4", "Put cheek cells on the slide in the model, and choose 40×. Use the width of the view and the size of one cell: how many cells would fit side by side?", 8.3, "", "0.5/0.06",
      ["How wide is the view at 40×?", "0.5 mm.", "How wide is a cheek cell?", "0.06 mm, and $0.5 \\div 0.06 = 8.3$: about 8."], "$0.5 \\div 0.06 = 8.3$, so about 8 cells.", tol=0.05), usesModel=True),
    D(3, C(2, "o4", "The graph shows how wide the view is with objectives of different strength. What does it say?", [("A stronger objective shows a wider view", "Follow the curve from left to right."), ("The width of the view goes down in even steps", "From 4 to 10 it falls by 3 mm, and from 10 to 40 by only 1.5 mm."), ("The view is always about 2 mm wide", "Only at 10×."), ("*Twice the strength, half the width", "Yes: 5 mm at 4×, and 2.5 mm at 8×.")],
      ["Read two points: 4× and 8×.", "5 mm and 2.5 mm.", "Strength times width: what do you get each time?", "20 mm. So twice as strong means half as wide."], "Strength × width is always 20 mm: twice the strength, half the width.", ), figure=PLOT((0, 40, "objective (times)", 10), (0, 6, "width of the view (mm)", 1), [dict(line=[[3.4, 5.88], [4, 5], [5, 4], [6.5, 3.08], [8, 2.5], [10, 2], [14, 1.43], [20, 1], [30, .67], [40, .5]], c=2, w=2.5, smooth=True), dict(points=[[4, 5], [8, 2.5], [10, 2], [20, 1], [40, .5]], c=1)], "The width of the view against the strength of the objective. It is 5 millimetres at 4 times, 2 millimetres at 10 times, 1 millimetre at 20 times and half a millimetre at 40 times.", w=350, h=230)),
    D(3, K(2, "o4", "You look at one slide with stronger and stronger objectives. Which graph shows how **long one cell looks**?", "length of the cell in the eyepiece (up) against strength of the objective (across)", ["rising-line", "falling-curve", "flat", "hump"], "rising-line",
      "Yes: twice the strength, twice as long.", {"falling-curve": "That is the width of the view.", "flat": "Then a stronger lens would be of no use.", "hump": "It doesn't shrink again."},
      ["How long does a cell of 0.25 mm look at 40 times, and at 80 times?", "10 mm and 20 mm.", "Twice as strong: twice as long.", "A straight line through zero."], "The length grows in step with the strength.")),
    D(3, E(2, "o4", "A hair is about 0.08 mm thick. Estimate how thick it looks, in millimetres, when it is enlarged 400 times.", 32, "mm", 1.3, ["Round 0.08 to 0.1, or calculate straight away.", "Multiply by the magnification.", "$0.08 \\times 400 = 32$ mm.", "About 3 cm: as thick as a broom handle."], "$0.08 \\times 400 = 32$ mm.")),
    D(3, N(3, "o4", "At 4× the view is 5 mm wide, and at 40× it is 0.5 mm. How many times as large is the **area** that you see at 4×?", 100, "", "10*10",
      ["How many times as wide is the larger view?", "10 times.", "And how many times as high?", "10 times as well, so the area is $10 \\times 10 = 100$ times as large."], "$10 \\times 10 = 100$ times the area. So start with 4× when you are looking for something."), ch=True),
    # ---- Day 4: the investigation ----
    D(4, DATA(2, "o4", "Use your own table. Plot the height of the letter in the drop against its height on paper, and draw the best straight line. What is the gradient? It is the magnification of your drop.", "slope", 0, 1, 1.5, "",
      ["Height on paper goes across, height in the drop goes up.", "Take two points on the line, far from each other.", "Rise ÷ run. The unit cancels.", "The gradient is {value}: your drop enlarges {value} times."], "The gradient is {value}, and so the drop enlarges {value} times.", tol=0.08)),
    D(4, C(2, "o4", "A small, high drop enlarges more than a wide, flat one. Why?", [("It has more water in it, and water makes things larger", "It has less water."), ("*It is more strongly curved, like a thicker lens", "Yes: the more it is curved, the more it bends the light."), ("It lies nearer to the paper", "Both lie on the same film."), ("It is colder, so it is denser", "A few degrees change next to nothing.")],
      ["What does the drop do to the light?", "It bends it, like a lens.", "What makes a lens strong?", "Its curve."], "A drop is a lens, and a stronger curve makes a stronger lens.")),
    D(4, C(1, "o3", "Two pupils measured the same letter in the same drop: 4.5 mm and 5.5 mm. What should they do next?", [("Take the larger value, because drops enlarge", "That isn't a reason. Either could be wrong."), ("Write down 5 mm and go on", "The average of two values that don't agree may be wrong, too."), ("*Measure again, each several times", "Yes: then they see which one was the odd one."), ("Use a thicker pencil for the next letter", "That changes something else.")],
      ["How far apart are the two values?", "A millimetre, a fifth of the whole. That is a lot.", "Can two readings tell you which one is right?", "No. Repeat them."], "When readings don't agree, repeat them.")),
    D(4, X(3, "o2", "The steps for using a microscope say: “Look from the side while you bring the lens close to the slide. Then focus by moving it **away** from the slide.” What could go wrong if you did it the other way round?",
      "If I look through the eyepiece and turn the lens down towards the slide, I can't see how close it is. I may miss the moment when the picture is sharp, and go on turning. Then the lens hits the cover slip. The glass can break, the slide is lost, and the lens can be scratched for ever. If I start close and move away, the lens can't touch anything. The worst that can happen is that I miss the sharp picture and have to start again.",
      ["Says that through the eyepiece you can't see how near the lens is.", "Says that the lens can hit the slide.", "Names the damage: a broken slide or a scratched lens.", "Says that moving away is safe, because nothing can be hit."],
      ["Where are your eyes while you turn the knob?", "At the eyepiece. Can you see the gap between lens and glass?", "No. What happens if you turn too far down?", "The lens hits the glass. Moving away, this can't happen."],
      "You can't see the gap while you look through the eyepiece, so the lens could crush the slide. Moving away is safe.")),
    TOOL(X(3, "o1", "You want to show your class cells from your own cheek. Name three rules for working safely and cleanly, with the reasons.",
      "I use only cells from my own mouth, because germs could pass from one person to another. I take a new cotton bud, stroke gently, and throw it away at once, or put it into disinfectant together with the used slide. I wash my hands before and after. Methylene blue stains skin and clothes, so I wear gloves or an apron, and keep it away from my eyes and mouth. I hold slides and cover slips by their edges, because thin glass breaks and cuts.",
      ["Uses only his or her own cells, or doesn't share cotton buds, because of germs.", "Throws used things away or disinfects them.", "Is careful with the stain: skin, eyes or clothes.", "Is careful with glass, or washes hands."],
      ["What could pass from one mouth to another?", "Germs. So whose cells do you take?", "Only your own. What about the stain and the glass?", "Stain marks skin and clothes, and thin glass cuts."],
      "Only your own cells, used things into the disinfectant, and care with stain and glass.")),
    D(4, C(2, "o3", "Two pupils draw the same slide. Ela draws three cells, each 6 cm long. Firoz draws the whole round view with ninety tiny cells. Which drawing is more useful, and why?", [("Firoz's, because he shows everything that he saw", "Nobody can see a nucleus or a wall in it."), ("*Ela's, because walls, nuclei and sizes can be seen in it", "Yes: a few cells, large and exact."), ("Firoz's, because it took more time", "Time isn't a measure of use."), ("Neither: only a photo is useful", "A drawing makes you look closely, and it can leave out dirt and bubbles.")],
      ["What should somebody learn from the drawing?", "How a cell is built, and how large it is.", "In which one can this be seen?", "In the one with three large cells."], "A few cells, drawn large, show more than many small ones.")),
    D(4, X(3, "o4", "An old photo of cells has no magnification and no bar. Written on the back is only: “Pollen of pine, very large.” How could you still find out how many times it is enlarged? Give a way, and say what makes your answer uncertain.",
      "I need the real size of something in the photo. I could look up how large pollen of pine is, or measure some with a microscope and a ruler. Then I measure the pollen in the photo and divide: size in the photo ÷ real size. The answer is uncertain, because grains of pollen aren't all equally large, and I don't know whether this is one of the larger or the smaller ones. So I would measure many grains in the photo and use the average. The photo may also have been cut or printed in another size.",
      ["Says that the real size of pine pollen must be found.", "Says to measure it in the photo and divide by the real size.", "Says that grains differ in size, so the answer is uncertain.", "Suggests measuring several grains, or names another source of error."],
      ["What do you need besides the size in the photo?", "The real size. Where could you get it?", "From a book, or by measuring pollen of pine yourself.", "Then divide. And are all grains equally large?"],
      "Find the real size of pine pollen, measure the grains in the photo, and divide. It is uncertain, because grains differ."), ch=True)],
  exit=[
    O(1, "o2", "Put these steps in order, from a finished slide to a sharp picture at 40×.", ["Turn the weakest objective into place", "Focus by moving the lens away from the slide", "Move the cells to the middle of the view", "Turn to the 40× objective and add light"],
      ["Which lens finds the cells most easily?", "The weakest one. What do you do with it first?", "Focus. And before you change the lens?", "Bring the cells to the middle. Then turn to 40× and add light."], "Weakest lens, focus, centre, then the strong lens with more light."),
    LABEL(2, "o1", "Somebody has labelled a slide, seen from the side. Two of the names have been mixed up. Which two?", MOUNT, PINS,
      ["Say the right names first: thick glass, liquid, cells, thin glass, ring.", "Which glass is the thick one?", "The one at the bottom is the slide. The thin one on top is the cover slip.", "1 and 4 have been mixed up."], "1 is the slide and 4 the cover slip: these two were mixed up.", ask="wrong", given=["cover slip", "water", "specimen", "slide", "air bubble"]),
    N(2, "o4", "A mite is 0.3 mm long. In a drawing it is 12 cm long. What is the magnification?", 400, "", "120/0.3",
      ["Both lengths in millimetres.", "12 cm = 120 mm.", "$120 \\div 0.3$.", "400."], "$120 \\div 0.3 = 400$."),
    C(2, "o3", "Which of these belongs under a good drawing?", [("“Cell, seen on Monday, 400×, very nice”", "The day and the praise don't help. 400× may be the microscope only."), ("“Nucleus →”", "No arrows, and this is a label and not a title."), ("“My first slide”", "Nobody knows what it shows."), ("*“Cells of onion skin, × 500”", "Yes: what it is, and how many times enlarged.")],
      ["What does a reader need to know?", "What it shows, and how large it is.", "Which line says both?", "“Cells of onion skin, × 500”."], "The title says what it is and how many times it is enlarged."),
    X(2, "o2", "Your neighbour calls you: “I see beautiful round cells with thick black walls!” You look, and all of them are perfect circles with nothing inside. Tell her what they are, how they got there, and what to do.",
      "These are air bubbles and not cells. Air was caught when the cover slip fell flat onto the water. Cells have corners or an uneven outline, and something inside, such as a nucleus. She should lift the cover slip, add a drop of water, and lower it again slowly from one side with a needle. Then the air can escape.",
      ["Says that they are air bubbles.", "Says that air was caught under the cover slip.", "Gives a sign: perfectly round, black edge or nothing inside.", "Says to lower the cover slip again slowly from one side."],
      ["Are real cells perfect circles?", "Hardly ever. And what would be inside?", "A nucleus. What is perfectly round and empty?", "An air bubble. It got in when the cover slip was dropped."],
      "Air bubbles, caught because the cover slip was dropped. Lift it, add water and lower it slowly from one side.")],
  prediction=PRED("obj", "A slide of onion skin lies under the **4×** objective. The picture is sharp, and about **20 cells** lie side by side across the view.",
      "They become fewer: 8 instead of 20. The 10× lens is two and a half times as strong as the 4× lens, so a cell looks two and a half times as long. But the round window of the microscope stays the same. So only a smaller piece of the slide fits into it: 2 mm instead of 5 mm. A stronger lens shows less, but larger.",
      "On the left is the microscope, with its objective, knob and lamp. On the right is what you would see. The blue numbers give the width of the view and the size of one cell, and the red one how many cells lie side by side.",
      frm=0, to=1, set={"focus": 50, "light": 45, "sample": 0}, question="Turn from the **4×** to the **10×** objective. What happens to the number of cells across the view?", caption="From 4× to 10×: how many cells are left?"),
  inv=INV("How many times does a drop of water enlarge?",
      "Height of the letter on paper: 2, 3, 4, 6 and 8 mm", "Height of the letter seen through the drop",
      ["The same drop, or drops of the same size", "The same clear film", "Your eye straight above it, 25 cm away"],
      ["Write or print the letter h in five sizes: 2, 3, 4, 6 and 8 mm high. Measure each one.", "Lay a piece of clear film, such as cling film, smoothly over the paper.", "Put one drop of water on the film with a straw or a dropper. Aim for a round drop about 1 cm wide.", "Slide the film until the drop sits over the smallest letter. Look from straight above. Hold a ruler close beside the drop and read how high the letter looks.", "Do the same for the other letters, with the same drop. Read each one three times and take the average.", "Plot the height in the drop against the height on paper."],
      "Wipe up water at once, so that nobody slips. Keep the drop away from plugs and phones. Never look at the sun through a drop or a lens.",
      [("On paper", "mm"), ("In the drop", "mm")],
      "Do your points lie on one straight line? Its gradient is the magnification of your drop. What happens with a smaller, higher drop?"),
  sample=[[2, 3], [3, 4.5], [4, 6], [6, 9.1], [8, 12]],
  vocab=[("Specimen", "The thing that you look at under a microscope."), ("Temporary slide", "A slide made with water, for one lesson. It dries out."), ("Cover slip", "The thin glass on top of a slide."), ("Stain", "A dye that colours some parts of a cell more than others."),
         ("Objective", "The lens close to the slide."), ("Field of view", "The round piece of the slide that you can see."), ("Magnification", "How many times as large the picture is as the real thing."), ("Scale bar", "A line in a picture with its real length written on it.")],
  judge=J("Under a drawing of a cheek cell stands “× 400”. The drawing is 9 cm wide. Two friends want to know how large the real cell is.",
      "Aman: “9 cm is 90,000 µm. Divided by 400 that gives 225 µm. But cheek cells are about 60 µm wide. So I think that the number under the drawing is wrong.”",
      "Zoya: “The number is there, so it must be right. Then this is simply a very large cheek cell, 225 µm.”",
      "a", "Aman is right. He works it out and then asks whether the answer makes sense. Somebody has probably written down the magnification of the microscope instead of that of the drawing. With 60 µm it should be × 1500."),
  puzzle=("You have a microscope, but no ruler fits under it, and nobody knows how wide its view is. You do have a hair of your own, a coil of thin copper wire and a pencil. How can you find out how long a cell is?",
      "You need something small whose width you can measure in another way. Wind the wire tightly round the pencil, say 50 turns side by side, and measure the length of the whole coil with an ordinary ruler. If 50 turns are 10 mm long, one turn is 0.2 mm wide. Now lay a piece of the wire on the slide beside the cells, and compare: a cell that is as long as the wire is wide is 200 µm long. Your hair works as a second check, once you have compared it with the wire. This trick, measuring many to know one, is old and good. People who made the first microscopes did just that. Leeuwenhoek used a grain of sand, and a hair of his own beard."),
  toolkit=("Working safely", "Before you begin, go through the work in your mind and ask at each step: **what could hurt someone, and how do I prevent it?** In biology three things come up again and again. **Germs**: use only your own cells, wash your hands, and throw used things away at once. **Sharp things**: cut away from your fingers, and hold thin glass by its edges. **Dyes and chemicals**: keep them off skin, clothes and eyes, and wipe up drops. Write the answers into your plan, next to the step."),
  additional=[ADD("Magnification with very small and very large numbers", "IGCSE 2.2",
      "In exam questions the two lengths often come in different units. Three habits help.\n\nFirst, **measure in millimetres**, never in centimetres, and write the unit down. Second, **change the millimetres to micrometres** by multiplying by 1000. Third, write the formula as a triangle in your mind: picture on top, magnification and real size below. Cover what you look for. What is left tells you whether to divide or to multiply.\n\nFor large numbers use powers of ten: a virus of 0.1 µm that is 50 mm long in a photo is enlarged $50\\,000 \\div 0.1 = 500\\,000$ times, or $5 \\times 10^5$.",
      problems=[
        N(2, "o4", "A photo from an electron microscope is enlarged 20,000 times. A mitochondrion is 1.5 µm long. How long is it in the photo, in millimetres?", 30, "mm", "1.5*20000/1000",
          ["What do you look for: the picture or the real size?", "The picture. So multiply.", "$1.5 \\times 20\\,000 = 30\\,000$ µm.", "30 mm."], "$1.5 \\times 20\\,000 = 30\\,000$ µm $= 30$ mm."),
        N(3, "o4", "A virus is 0.12 µm wide. In a photo it is 24 mm wide. What is the magnification?", 200000, "", "24000/0.12",
          ["Change 24 mm to micrometres.", "24,000 µm.", "Divide by the real width.", "$24\\,000 \\div 0.12 = 200\\,000$."], "$24\\,000 \\div 0.12 = 200\\,000$ times.")])])

set_topics(T1, {"o1": "bio.slides", "o2": "bio.slides", "o3": "bio.slides", "o4": "bio.sizes"})
