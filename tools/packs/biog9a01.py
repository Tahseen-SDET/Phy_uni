"""Grade 9 Biology, A1 The light microscope (CBSE Science Advanced Ch 9, sections 9.3 and 9.4). Two concepts: how the parts and the two
lenses of a compound microscope work; kinds of slide, stains and light.
Facts: Leeuwenhoek's single lenses enlarged up to about 270 times; a compound microscope up to about 1000 to 1500 times; an objective
of 4, 10, 40 and 100 times parts points about 2.8, 1.1, 0.42 and 0.22 µm apart; Frits Zernike, phase contrast, Nobel Prize 1953;
permanent slides: fixing, taking out the water, staining, sealing in Canada balsam or DPX. Written from CBSE's syllabus for 2026-27."""
from lib import *
from draw import P, ar, box, circ, dim, dot, gl, ic, ln, set_topics, tx
from bio import *

MOREPOWER = "With a strong enough eyepiece one could see atoms in an ordinary microscope."
UPRIGHT = "A microscope shows things the right way up."
DYE = "A stain colours the whole cell in the same way."

# ---------- pictures ----------
M_, m_ = microscope(176, 6, 1.0)
PART = P(240, M_ + [z for i, (k, t) in enumerate((('eyepiece', 'eyepiece'), ('tube', 'body tube'), ('objective', 'objective'), ('stage', 'stage'), ('diaphragm', 'diaphragm'), ('lamp', 'lamp or mirror'))) for z in name(t, 84, 218 - i * 36, m_[k], 'end')]
         + [z for (k, t, y) in (('nosepiece', 'nosepiece', 196), ('arm', 'arm', 156), ('slide', 'slide', 118), ('coarse', 'focus knobs', 78), ('base', 'base', 34)) for z in name(t, 276, y, m_[k], 'start')],
         "A light microscope with its parts named: eyepiece, body tube, nosepiece with its objectives, stage with a slide, diaphragm, lamp or mirror, focus knobs, arm and base.", W=370)
def rays(words=True):
    """The two lenses, the real image between them and the large virtual one: textbook rays, worked out and not guessed."""
    ax, xo, f, m, h = 150, 138, 38, 2.0, 11; u, v = f * (1 + 1 / m), f * (1 + m); xi = xo + v; fe, xv = 66, 22; s = fe * .8
    for _ in range(30): s = 1 / (1 / fe + 1 / (xi + s - xv))
    X = xi + s; M2 = (X - xv) / s; yo, yi, yv = ax + h, ax - h * m, ax - h * m * M2
    def go(pts): a, b = pts[-2:]; k = (b[1] - a[1]) / (b[0] - a[0]); y = yi + k * (X - xi); q = (y - yv) / (X - xv); return pts + [(X, y), (X + 74, y + q * 74)]
    R1, R2 = go([(xo - u, yo), (xo, yo), (xi, yi)]), go([(xo - u, yo), (xi, yi)])
    L = lambda pts, c, w, **k: ln([[round(a, 1), round(b, 1)] for a, b in pts], c, w, **k)
    it = [L([(6, ax), (424, ax)], 5, 1.2, dash=True), L([R1[3], (xv, yv)], 2, 1.3, dash=True), L([R2[2], (xv, yv)], 2, 1.3, dash=True), L(R1, 2, 2.2), L(R2, 2, 2.2), lens(xo, ax, 44), lens(X, ax, 74),
          ar(xo - u, ax, xo - u, yo + 3, 3, 3.5), ar(xi, ax, xi, yi - 2, 3, 3.5), ar(xv, ax, xv, yv, 1, 4.5)]
    spots = dict(object=(xo - u, yo - 2), objective=(xo + 2, ax + 26), mid=(xi, yi + 8), eyepiece=(X + 3, ax + 46), seen=(xv, yv + 22))
    if words: it += [tx('object', xo - u, ax + 22, 3), tx('objective', xo, ax + 52, 1), tx('eyepiece', X, ax + 82, 1), tx('real image', xi - 2, ax + 8, 3), tx('what you see: virtual', xv + 10, max(4, yv - 16), 1, 'start'), tx('to your eye', X + 76, R1[-1][1] - 22, 2)]
    return it, spots
RAYS = P(244, rays()[0], "The way of the light. From an object just outside the focus of the first lens, the objective, rays meet behind it in a real image, upside down and larger. The second lens, the eyepiece, works as a magnifying glass for this image. The rays seem to come from a much larger virtual image far to the left.", W=430)
RL_, rs = rays(False)
L_RAYS = P(244, RL_, "A ray diagram of a microscope with five numbered places: a small arrow on the left, a lens, an upside-down arrow, a larger lens, and a very large arrow at the far left.", W=430)
RP = [('object', (70, 206), rs['object'], 'the small arrow just before the first lens', 'This lies on the slide.', ['specimen']), ('objective', (142, 226), rs['objective'], 'the first lens', 'It stands close to the slide.', ['objective lens']), ('real image', (250, 90), rs['mid'], 'the upside-down arrow between the lenses', 'Light really passes through it. A screen could catch it.', ['image in the tube', 'intermediate image']),
      ('eyepiece', (372, 216), rs['eyepiece'], 'the second lens', 'You look through it.', ['ocular', 'eyepiece lens']), ('virtual image', (76, 40), rs['seen'], 'the very large arrow at the far left', 'The light only seems to come from there. This is what you see.', ['final image'])]
def para(x, y, k, body, edge, parts=True, glow=False):
    """A slipper-shaped Paramecium."""
    p = [(-44, 2), (-34, 14), (-10, 17), (16, 13), (38, 15), (46, 4), (38, -10), (8, -16), (-20, -14), (-38, -8)]; it = [blob(turn(p, x, y, 18, k), body, edge, 2.2)]
    if parts: it += [blob(oval(x + 4 * k, y + 1 * k, 11 * k, 7 * k, 18, 10), *(('#4fd08a', None) if glow else (edge, None) if body else (None, edge)), 1.6)] + [blob(oval(*turn([(a, b)], x, y, 18, k)[0], 3.4 * k, 3.4 * k, 0, 7), None, '#ffb13d' if glow else edge, 1.5) for a, b in ((-24, 2), (28, 2))]
    return it
def three():
    it = []
    for i, (bg, t, s) in enumerate((('#fdfbf0', 'bright field', 'pale and clear'), ('#9aa3ad', 'phase contrast', 'alive, no stain'), ('#0c1320', 'fluorescence', 'dyes that glow'))):
        x = 62 + i * 120; it += [blob(oval(x, 98, 52, 52, 0, 18), bg, '#33415c', 3)] + [para(x, 98, .92, None, '#d5cfb6'), para(x, 98, .92, '#6d757f', '#eef1f4'), para(x, 98, .92, None, '#3f78d8', True, True)][i] + [tx(t, x, 26), tx(s, x, 8, 1)]
    return P(160, it, "One living Paramecium, seen in three ways. In ordinary bright light it is almost invisible. With phase contrast its outline and its parts stand out in grey. With glowing dyes on a dark ground its nucleus shines green.", W=364)
THREE = three()
SEAL = P(132, [z for i, (t, a) in enumerate((('fix', 'stop decay'), ('dry', 'water out'), ('stain', 'colour in'), ('seal', 'in resin'))) for z in (blob(roundbox(8 + i * 92, 54, 78, 50, 8), ['#fdeadd', '#eef3f8', '#fffafd', '#f6e7bd'][i], ['#d4835a', '#6f9fc2', '#a0507c', '#b98b12'][i], 2), *cheek(47 + i * 92, 79, 18, 2, *[('#f3d3c0', '#b0765a', '#8a5a44'), ('#e6e9ee', '#8a93a8', '#6b7280'), ('#efc3d6', STAINE, NUCS), ('#efc3d6', STAINE, NUCS)][i]), tx(t, 47 + i * 92, 34), tx(a, 47 + i * 92, 16, 1), *([ar(87 + i * 92, 79, 99 + i * 92, 79, 5, 2)] if i < 3 else []))],
         "Four boxes in a row. Fix: the cell is killed and nothing decays. Dry: alcohol takes the water out. Stain: the nucleus becomes dark. Seal: the cell lies in clear resin under a cover slip.", W=376)
PT = {'eyepiece': ('eyepiece', 'the short dark piece at the very top', 'You put your eye to it.', ['ocular']), 'nosepiece': ('nosepiece', 'the round plate under the tube', 'It turns, and brings another lens into place.', ['revolving nosepiece']), 'objective': ('objective', 'the lens that points down at the slide', 'It makes the first image.', ['objective lens']),
      'stage': ('stage', 'the flat table in the middle', 'The slide lies on it.', []), 'diaphragm': ('diaphragm', 'the small piece under the table', 'It lets more or less light through.', ['condenser', 'iris diaphragm']), 'coarse': ('focus knob', 'the round wheel at the side', 'It changes the distance between lens and slide.', ['focusing knob', 'coarse adjustment', 'focus knobs']), 'arm': ('arm', 'the curved part at the back', 'You hold it when you carry the microscope.', []), 'lamp': ('lamp', 'the round thing on the foot', 'All the light comes from here.', ['mirror', 'light source'])}
L_MIC = P(240, M_, "A light microscope with numbered parts.", W=352)
AT = {'eyepiece': (84, 226), 'nosepiece': (282, 190), 'objective': (70, 158), 'stage': (60, 110), 'diaphragm': (66, 66), 'coarse': (306, 82), 'arm': (306, 140), 'lamp': (306, 34)}
def pinm(keys): return [(PT[k][0], AT[k], m_[k], PT[k][1], PT[k][2], *([PT[k][3]] if PT[k][3] else [])) for k in keys]

A1 = pack2("A1", year="bio-g9", sim="lenses", covers=["bio.light-microscope", "bio.staining"], prereq=["bio.sizes", "bio.slides", "opt.lenses"], focus="following the light through two lenses, and choosing the right slide and light",
  outcomes=["I can name the parts of a light microscope and say what each one does.",
            "I can follow the light through both lenses, and say which image is real and which is virtual.",
            "I can work out total magnification, field of view and what a lens can still tell apart.",
            "I can choose the kind of slide, stain and light that fits what I want to see."],
  hook="Antonie van Leeuwenhoek saw bacteria through a single glass bead, hardly larger than a pinhead. It enlarged about 270 times. Other people of his time already had microscopes with two lenses in a row, and they saw less than he did: blurred shapes with coloured edges. Today every school microscope has two lenses, and no one uses a bead. Shouldn't two lenses always be better than one?",
  reveal="Two lenses are better only if both are good. The second lens enlarges the image that the first one has made, with all its faults. In the 1670s glass was full of bubbles, and a simple lens bends blue light more than red, so every edge had a coloured border. One small, perfect bead had few faults. Two poor lenses had many, and the second one enlarged those of the first. Only after 1830 did people learn to join lenses of different glass so that their faults cancel. An objective today has up to fifteen of them. This week you follow the light through both.",
  core="A **compound microscope** has two lenses. The **objective** makes a **real image** inside the tube, upside down and larger. The **eyepiece** is a magnifying glass for that image, and you see a **virtual** one, larger still. The two magnifications are multiplied. But only the objective decides how fine a detail you can see. And since cells are clear, you need a trick to make them visible: a **stain**, or a special kind of light.",
  chapter=[
    SEC("From the lamp to your eye",
        "The **lamp** or mirror sends light upwards. The **diaphragm** lets more or less of it through, and a condenser gathers it on the slide. The slide lies on the **stage**, held by clips. Above it hangs the **objective**, one of three or four on a **nosepiece** that turns. The light goes up through the **body tube** to the **eyepiece**. The large **focus knob** moves the lens quickly, the small one finely. Carry the microscope by its **arm**, with the other hand under the **base**.",
        figure=PART),
    SEC("Two lenses, two images",
        "The object lies just outside the focus of the objective. So light from each of its points meets again behind the lens, in the tube. There stands a **real image**: upside down, left and right swapped, and larger.\n\nThis image lies just inside the focus of the eyepiece. So the eyepiece works as a magnifying glass. The rays leave it as if they came from a far larger image in front of you. Nothing is really there: it is a **virtual image**. It is not turned round once more, so what you see is upside down compared with the slide.",
        figure=RAYS),
    SEC("What a stronger lens costs",
        "Total magnification = objective × eyepiece. With 40× and 10× you get 400×. But the view becomes ten times narrower than at 40×, and darker.\n\nAnd there is a limit. The smallest gap that an objective can show is its **resolution**. A 4× objective parts points that lie 2.8 µm from each other, a 40× objective 0.42 µm, and the best ones 0.2 µm. A stronger eyepiece adds nothing to this. It only enlarges the blur. Above about 1000 times there is nothing new to see."),
    SEC("Making the invisible visible",
        "In ordinary light, called **bright field**, living cells look like glass in water. A **stain** helps. It sticks to some parts more than to others, but most stains kill the cell.\n\n**Phase contrast** needs no stain. Light is a little slower in a nucleus than in the jelly round it. Frits Zernike found a way to turn this tiny delay into light and dark, and got the Nobel Prize for it in 1953. Now one can watch a living cell divide.\n\nIn **fluorescence** a dye sticks to one kind of molecule only, and glows when blue light falls on it. Everything else stays black.",
        figure=THREE),
    SEC("Slides for an hour, slides for a century",
        "A **temporary slide**, with water, is made in minutes and dries out the same day. It is right for living things. A **permanent slide** keeps for many years. First the cells are **fixed**: alcohol or formalin kills them quickly and stops all decay. Then alcohol takes out the **water**, because the resin that follows won't mix with it. They are **stained**, and sealed in clear **resin**, such as Canada balsam or DPX.",
        figure=SEAL, after="Leave out the drying, and the resin turns cloudy. Leave out the fixing, and the cells rot.")],
  points=["Objective: real image in the tube, upside down. Eyepiece: virtual image, larger still.",
          "Total magnification = objective × eyepiece. The stronger it is, the narrower and darker the view.",
          "The objective alone decides how fine a detail shows: about 0.2 µm at best.",
          "Stain for dead cells, phase contrast for living ones, fluorescence for one kind of molecule.",
          "Permanent slides: fix, take out the water, stain, seal in resin."],
  eqs=[("M = M_\\text{objective} \\times M_\\text{eyepiece}", "The two are multiplied, never added."),
       ("\\text{view}_2 = \\text{view}_1 \\times \\frac{M_1}{M_2}", "Ten times the magnification, a tenth of the width.")],
  mis=[(MOREPOWER, "Magnification makes a picture larger, and resolution makes it finer. Light can't show gaps under about 0.2 µm, and an atom is a thousand times smaller. A stronger eyepiece only turns a small blur into a large one."),
       (UPRIGHT, "The objective turns the picture upside down and swaps left and right, and the eyepiece leaves it so. Push the slide to the left, and the picture moves to the right."),
       (DYE, "Then a stain would be useless. It helps because it sticks to some molecules more than to others. Methylene blue clings to the DNA in the nucleus, and iodine turns starch blue-black.")],
  worked=[
    WX("How large does it look?", "A cell 50 µm long lies under a 40× objective. The eyepiece is a 10× one. How long is the image in the tube, and how long does the cell look?",
       [STEP("plan", "First lens first: it enlarges the cell. Then the eyepiece enlarges that image."),
        STEP("solve", "In the tube: $50 \\times 40 = 2000$ µm, which is 2 mm. Real, and upside down."),
        STEP("solve", "What you see: $2 \\times 10 = 20$ mm. Virtual."),
        STEP("check", "Straight away: $40 \\times 10 = 400$, and $50 \\times 400 = 20\\,000$ µm = 20 mm. The same.")],
       "2 mm in the tube, and it looks 20 mm long", slip="Adding 40 and 10. The eyepiece doesn't add anything to the cell. It enlarges what is already 40 times as large."),
    WX("The view gets narrower", "At 40 times in all, the view is 4 mm wide. You change to a stronger objective and now have 400 times. How wide is the view? About how many cells of 50 µm fit across it?",
       [STEP("plan", "As many times as the magnification grows, the view shrinks."),
        STEP("solve", "$400 \\div 40 = 10$, so the view is $4 \\div 10 = 0.4$ mm wide."),
        STEP("solve", "$0.4\\,\\text{mm} = 400$ µm, and $400 \\div 50 = 8$ cells."),
        STEP("check", "Before, 80 cells fitted across. A tenth of them is 8.")],
       "0.4 mm, about 8 cells", figure=P(118, [blob(oval(84, 62, 50, 50, 0, 18), STAIN, '#33415c', 3), *[blob(oval(84 + a, 62 + b, 3.1, 2.3, 0, 6), '#d98ab0', STAINE, .9) for a, b in [(7.6 * i - 45, 7 * j - 42) for i in range(13) for j in range(13)] if a * a + b * b < 2050], circ(84, 62, 5, 1, False, w=2.4), ar(140, 62, 192, 62, 5, 2.4), blob(oval(252, 62, 50, 50, 0, 18), STAIN, '#3f6deb', 3), *[blob(oval(252 + a, 62 + b, 11, 8, 0, 9), '#f3c3d8', STAINE, 1.6) for a, b in [(25 * i - 25, 22 * j - 22) for i in range(3) for j in range(3)]], *[blob(oval(252 + a, 62 + b, 2.6, 2.2, 0, 6), NUCS) for a, b in [(25 * i - 23, 22 * j - 21) for i in range(3) for j in range(3)]], tx('4 mm', 84, -6), tx('0.4 mm', 252, -6, 1)],
       "Two round views. The left one is 4 millimetres wide and full of tiny cells. A small ring in its middle marks the piece that fills the right view, 0.4 millimetres wide, where a few large cells can be seen.")),
    WX("Which method?", "A doctor looks for malaria parasites in dried blood. A student watches how a living Amoeba feeds. A researcher wants to know where one single protein sits in a cell. Which kind of slide and light does each of them need?",
       [STEP("plan", "Ask two questions. Must it be alive? And what has to stand out?"),
        STEP("solve", "Doctor: the blood may be dead, and the parasite must stand out. So: a dried film, a stain, bright light."),
        STEP("solve", "Student: the Amoeba must live, and stains would kill it. So: a temporary slide in pond water, and phase contrast."),
        STEP("solve", "Researcher: one molecule among thousands. So: a dye that sticks only to this protein, and fluorescence."),
        STEP("check", "None of them needed the strongest magnification to decide. First comes what you want to see, then the lens.")],
       "Stain and bright light; temporary slide and phase contrast; fluorescence"),
    WX("Enough, or too much?", "A 40× objective can just part two points that lie 0.42 µm from each other. Your eye needs a gap of at least 0.1 mm. Is a 10× eyepiece strong enough to show everything that this objective can do? Would a 20× eyepiece show more?",
       [STEP("plan", "How far apart do the two points look? Gap × total magnification."),
        STEP("solve", "10×: $0.42 \\times 400 = 168$ µm = 0.17 mm. That is more than 0.1 mm, so the eye sees two points."),
        STEP("solve", "20×: $0.42 \\times 800 = 336$ µm = 0.34 mm. Further apart, but the same two points."),
        STEP("check", "Points closer than 0.42 µm are one blot in the tube already. No eyepiece can part them again.")],
       "10× is enough. 20× shows it larger, but nothing new",
       your_turn=(1, N(2, "o3", "Two points lie 0.42 µm from each other. How far apart do they look at 400 times, in millimetres?", 0.168, "mm", "0.42*400/1000",
           ["Multiply the gap by the magnification.", "$0.42 \\times 400 = 168$ µm.", "Change to millimetres.", "0.17 mm."], "$0.42 \\times 400 = 168$ µm = 0.17 mm.", tol=0.04)))],
  problems=[
    # ---- Day 1: the parts ----
    D(1, LABEL(1, "o1", "Give each numbered part of the microscope its name.", L_MIC, pinm(['eyepiece', 'nosepiece', 'objective', 'stage', 'coarse', 'lamp']),
      ["Begin at the two ends of the light: where it starts, and where your eye is.", "The slide lies on a flat table.", "Two parts hang under the tube: a plate that turns, and the lens itself.", "1 eyepiece, 2 nosepiece, 3 objective, 4 stage, 5 focus knob, 6 lamp."], "1 eyepiece, 2 nosepiece, 3 objective, 4 stage, 5 focus knob, 6 lamp.", extra=["diaphragm", "arm"])),
    D(1, O(1, "o1", "Put the places in order in which the light passes them.", ["Lamp", "Diaphragm", "Slide", "Objective", "Eyepiece"],
      ["Where does the light start?", "At the lamp, at the bottom.", "What does it meet before the slide, and what after it?", "Lamp, diaphragm, slide, objective, eyepiece."], "Lamp, diaphragm, slide, objective, eyepiece.")),
    D(1, N(1, "o3", "The eyepiece is a 15× one and the objective a 40× one. What is the total magnification?", 600, "", "15*40",
      ["Add or multiply?", "Multiply: the second enlarges what the first has made.", "$15 \\times 40$.", "600."], "$15 \\times 40 = 600$.")),
    D(1, C(2, "o1", "Which part do you change if the picture is sharp, but so bright that the cells look washed out?", [("The focus knob", "The picture is sharp already."), ("The nosepiece", "That brings another lens."), ("*The diaphragm", "Yes: close it a little, and edges stand out better."), ("The eyepiece", "It would be just as bright.")],
      ["What is wrong: the sharpness, the size or the light?", "The light: there is too much.", "Which part lets less of it through?", "The diaphragm."], "The diaphragm controls how much light reaches the slide.")),
    D(1, S(2, "o2", "Nikhil explains the way of the light. Which line is wrong?", ["The objective makes an image in the tube.", "This image is real and upside down.", "The eyepiece works as a magnifying glass.", "It turns the image the right way up again."], 3, "The eyepiece makes a virtual image and doesn't turn it round. So you see the cell upside down.",
      ["How many times is the picture turned over?", "Once, by the objective.", "Does a magnifying glass turn things over?", "No. So line 4 is wrong."], "Line 4. A magnifying glass doesn't turn an image round.")),
    D(1, X(3, "o1", "At 400 times the lens is less than a millimetre above the slide. Why must you turn only the **small** knob now? What can happen if you take the large one?",
      "The large knob moves the lens by several millimetres with one turn. At 400 times the lens is so close to the slide that a small turn would push it into the cover slip. The glass would break, and the lens could be scratched. Also, only a layer of about a thousandth of a millimetre is sharp at this magnification. With the large knob I would jump past it without noticing. The small knob moves the lens so finely that I can find this layer.",
      ["Says that the large knob moves the lens too far.", "Says that the lens could hit the slide and break it or be scratched.", "Says that only a very thin layer is sharp, so one jumps past it.", "Says that the small knob moves the lens finely enough."],
      ["How far does the lens move with one turn of the large knob?", "Several millimetres. And how much room is there?", "Less than a millimetre.", "So it would hit the glass. And the thin sharp layer would be passed in no time."],
      "The large knob moves too far: the lens would hit the slide, or jump past the thin layer that is sharp.")),
    D(1, LABEL(3, "o1", "No list this time. Write the names from memory.", L_MIC, pinm(['diaphragm', 'nosepiece', 'stage', 'arm', 'objective']),
      ["1 sits under the table and lets light through.", "2 turns, and 3 carries the slide.", "4 is where you hold the microscope when you carry it.", "1 diaphragm, 2 nosepiece, 3 stage, 4 arm, 5 objective."], "1 diaphragm, 2 nosepiece, 3 stage, 4 arm, 5 objective.", ask="write"), ch=True),
    # ---- Day 2: images, views, methods ----
    D(2, LABEL(2, "o2", "This is the ray diagram of a microscope. Give each number its name.", L_RAYS, RP,
      ["Two of the five are lenses. The first one stands close to the object.", "An image that light really passes through is real.", "An image that light only seems to come from is virtual.", "1 object, 2 objective, 3 real image, 4 eyepiece, 5 virtual image."], "1 object, 2 objective, 3 real image, 4 eyepiece, 5 virtual image.", extra=["lamp"])),
    D(2, N(1, "o3", "A grain of pollen 30 µm wide lies under a 10× objective. How wide is its image in the tube, in millimetres?", 0.3, "mm", "30*10/1000",
      ["Only the first lens has worked so far.", "$30 \\times 10 = 300$ µm.", "1000 µm are 1 mm.", "0.3 mm."], "$30 \\times 10 = 300$ µm = 0.3 mm.")),
    D(2, N(2, "o3", "At 100 times the view is 1.8 mm wide. How wide is it at 400 times, in millimetres?", 0.45, "mm", "1.8/4",
      ["How many times as strong is the new magnification?", "$400 \\div 100 = 4$ times.", "So the view is a quarter as wide.", "$1.8 \\div 4 = 0.45$ mm."], "$1.8 \\div 4 = 0.45$ mm.")),
    D(2, C(2, "o2", "You take the eyepiece out and hold a piece of greaseproof paper in the tube. A small picture of the cells appears on it. What does this prove?", [("That the picture in the tube is virtual", "A virtual image can't be caught on paper."), ("That the eyepiece isn't needed at all", "The picture is small. The eyepiece makes it large."), ("*That the objective makes a real image", "Yes: light really meets there, so paper can catch it."), ("That the paper works like a lens", "It only shows what is there.")],
      ["Which kind of image can be caught on a screen?", "A real one.", "Which lens has made it, now that the eyepiece is gone?", "The objective."], "Only a real image can be caught on paper, and the objective has made it.")),
    D(2, C(2, "o4", "For a permanent slide the water is taken out of the cells with alcohol. Why?", [("Because water makes the cells too heavy", "Weight doesn't matter on a slide."), ("*Because resin and water don't mix", "Yes: the slide would turn cloudy."), ("Because alcohol gives the nucleus its colour", "That is the job of the stain."), ("Because dry cells are larger", "They are, if anything, a little smaller.")],
      ["What comes after the drying?", "The stain, and then the resin.", "What happens if you stir oil or resin into water?", "They don't mix, and it turns cloudy."], "The resin doesn't mix with water, so all the water has to go first.")),
    D(2, X(3, "o4", "A student wants to see how a living white blood cell swallows a bacterium. His friend hands him a bottle of stain and says that without it he won't see anything. What would you advise, and why?",
      "I would leave the stain out. Most stains kill the cell, and a dead cell swallows nothing. The friend is right that a living cell is hard to see in ordinary light, because it is nearly as clear as water. But there is another way: phase contrast. Light is a little slower in some parts of the cell than in others, and this kind of microscope turns the difference into light and dark. So he can watch the living cell without a stain. He needs a temporary slide with salt water as strong as blood, kept warm.",
      ["Says that most stains kill the cell.", "Says that the friend is right about one thing: living cells are nearly invisible in ordinary light.", "Names phase contrast as the way to see living, unstained cells.", "Says how it works, or that a temporary slide in suitable liquid is needed."],
      ["What does the cell have to do, to swallow something?", "It has to be alive. What does a stain do to it?", "It kills it. But without a stain the cell is almost invisible.", "Which kind of light shows cells without a stain?"],
      "No stain, because it would kill the cell. Phase contrast shows it alive, on a temporary slide.")),
    D(2, N(3, "o3", "Two microscopes both enlarge 600 times. One has a 40× objective with a 15× eyepiece. The other has a 60× objective with a 10× eyepiece. The first can just part points 0.42 µm from each other, the second 0.34 µm. How many more pairs of lines would the second show in 100 µm?", 56, "", "100/0.34-100/0.42",
      ["How many lines, each one gap from the next, fit into 100 µm?", "First: $100 \\div 0.42 = 238$.", "Second: $100 \\div 0.34 = 294$.", "$294 - 238 = 56$ more, although both enlarge 600 times."], "$294 - 238 = 56$. Equal magnification, but the second one shows finer detail.", tol=0.05), ch=True),
    # ---- Day 3: the model ----
    MODEL(N(1, "o3", "In the model set a 40× objective, a 10× eyepiece and an object of 50 µm. How large does it look, in millimetres?", 20, "mm", "50*400/1000",
      ["Set the three sliders.", "Read the orange bar.", "It is given in centimetres: 2 cm.", "That is 20 mm."], "$50 \\times 400 = 20\\,000$ µm = 20 mm.")),
    MODEL(C(2, "o3", "Keep the 10× objective. Change the eyepiece from 10× to 20×, and read the line about points that can just be parted. What happens?", [("The gap gets half as small, because the magnification is doubled", "Read the line again: the number doesn't move."), ("*The gap stays 1.1 µm, and you only see it larger", "Yes: the eyepiece can't add detail."), ("The gap gets larger, because the picture is darker", "The number stays as it is."), ("Nothing at all changes in the picture", "What you see becomes twice as large.")],
      ["Read the line below the bars before and after.", "“This objective parts points that are … apart.”", "It says 1.1 µm both times.", "Only the objective decides that."], "The gap depends on the objective only: 1.1 µm.")),
    D(3, N(3, "o3", "Look for the pair of lenses in the model with the **smallest** total magnification that the model calls “a good pair” for a 40× objective. What is this total magnification?", 400, "", "400",
      ["Set the objective to 40× and try each eyepiece.", "With 5× the eye misses details.", "With 15× and 10× the box at the top says “a good pair”.", "The smallest of them is $40 \\times 10 = 400$."], "With 5× the gap looks smaller than 0.1 mm. 10× is the first that is enough: 400 times."), usesModel=True),
    D(3, C(2, "o3", "The graph shows the smallest gap that different objectives can part. Which sentence is right?", [("Twice the strength parts a gap half as large, all the way to 100×", "From 40× to 80× the curve falls by much less than half."), ("The strongest objective parts gaps of any size", "The curve levels off above zero."), ("Weak objectives part finer gaps than strong ones", "Read the curve at 4× and at 40×."), ("*Beyond about 60× there is little left to gain", "Yes: the curve levels off near 0.2 µm.")],
      ["Look at the right half of the graph.", "How much does the curve fall between 60× and 100×?", "Hardly at all.", "Light itself sets a limit near 0.2 µm."], "The curve levels off near 0.2 µm: the limit of light.", ), figure=PLOT((0, 100, "objective (times)", 20), (0, 3, "smallest gap (µm)", 1), [dict(line=[[4, 2.75], [6, 1.83], [10, 1.1], [15, .8], [20, .62], [30, .49], [40, .42], [60, .3], [80, .24], [100, .22]], c=2, w=2.5, smooth=True), dict(points=[[4, 2.75], [10, 1.1], [20, .62], [40, .42], [60, .3], [100, .22]], c=1)], "The smallest gap that an objective can part against its strength. It falls steeply from 2.75 micrometres at 4 times to 0.42 at 40 times, and then levels off near 0.2 micrometres at 100 times.", w=350, h=230)),
    D(3, K(2, "o3", "The same slide is seen with more and more magnification. Which graph shows the **width of the view**?", "width of the view (up) against total magnification (across)", ["falling-curve", "falling-line", "rising-line", "flat"], "falling-curve",
      "Yes: twice as strong, half as wide, and never quite zero.", {"falling-line": "Then the view would be zero at some magnification.", "rising-line": "That is how large a cell looks.", "flat": "The view does change: try it with your fingers as a frame."},
      ["40 times: 4 mm. 80 times: 2 mm. 400 times?", "0.4 mm.", "Does it fall in even steps?", "No: steeply at first, then slowly."], "Width × magnification stays the same, so the curve falls and levels off.")),
    D(3, E(2, "o3", "At 400 times a cell looks about as wide as your thumb, 2 cm. Estimate how wide the real cell is, in micrometres.", 50, "µm", 1.3, ["Real size = what you see ÷ magnification.", "2 cm = 20,000 µm.", "$20\\,000 \\div 400$.", "50 µm."], "$20\\,000 \\div 400 = 50$ µm.")),
    D(3, N(3, "o2", "An objective has a focal length of 4 mm. It makes its image 160 mm behind its focus. The magnification of an objective is this distance divided by its focal length. How strong is it, and what is the total with a 10× eyepiece? Give the total.", 400, "", "160/4*10",
      ["First the objective alone.", "$160 \\div 4 = 40$ times.", "Then the eyepiece.", "$40 \\times 10 = 400$."], "$160 \\div 4 = 40$, and $40 \\times 10 = 400$ times."), ch=True),
    # ---- Day 4: the investigation ----
    D(4, DATA(2, "o3", "Use your own table. Plot the length on the screen against the real length, and draw the best straight line. What is its gradient? It is the magnification of your phone microscope.", "slope", 0, 1, 15, "",
      ["Real length goes across, length on the screen goes up.", "Use millimetres for both.", "Rise ÷ run, with two points far apart. The unit cancels.", "The gradient is {value}: {value} times."], "The gradient is {value}, so your phone microscope enlarges {value} times.", tol=0.08)),
    D(4, C(2, "o2", "In your phone microscope, which part does the job of the **eyepiece**?", [("The drop of water", "It is close to the object: it works like the objective."), ("The paper with the marks", "That is the object."), ("*The screen of the phone", "Yes: it takes the small image from the chip and makes it large for your eye."), ("The camera's flash", "That is the lamp.")],
      ["Which part lies close to the object and makes the first image?", "The drop, together with the camera's lens.", "Where does this image fall?", "On a small chip. And what makes it large enough for your eye? The screen."], "The screen enlarges the small image on the chip, as an eyepiece does.")),
    TOOL(C(2, "o3", "You zoom in with two fingers until a mark of 1 mm fills the whole screen, 60 mm. What happens?", [("You see more detail, because the magnification is higher", "Look closely: the edges are blurred or made of small squares."), ("*The marks are larger, but no finer detail appears", "Yes: this is empty magnification, as with too strong an eyepiece."), ("The phone makes a new, sharper photo", "It only stretches what it has."), ("The real size of the mark changes", "It stays 1 mm.")],
      ["What does the phone have to work with?", "Only the picture that the lenses have made.", "Can stretching add what wasn't there?", "No: it is larger, and not finer."], "Stretching a picture adds size, not detail.")),
    D(4, X(3, "o3", "Two groups measured the same phone microscope. One found 15 times, the other 19 times. Give two reasons why careful people can get different values here, and say how they could find out which is right.",
      "The drops may not be equal. A smaller, rounder drop is a stronger lens, so it enlarges more, and a drop also gets smaller as it dries. The distance can differ too: if the phone is held higher, the picture changes. Or one group zoomed in a little without noticing. To find out, both groups should use the same drop one after the other, without any zoom, with the phone lying on two equal piles of coins. Then each of them repeats the measurement three times. If the values agree now, the difference came from the drop or the distance.",
      ["Names a difference in the drops: size, shape or drying.", "Names another reason: distance, zoom or reading the ruler.", "Suggests keeping these things the same.", "Suggests repeating, or measuring the same drop in both groups."],
      ["What makes a drop a stronger lens?", "A stronger curve, so a smaller drop.", "What else can differ between two groups?", "The height of the phone, and the zoom. Keep both the same and repeat."],
      "Drops and distances differ. Use the same drop, the same height and no zoom, and repeat.")),
    D(4, N(2, "o3", "A phone microscope enlarges 15 times. The eye needs a gap of 0.1 mm on the screen. What is the smallest gap in life, in micrometres, that could be seen in this way?", 6.67, "µm", "100/15",
      ["What is 0.1 mm in micrometres?", "100 µm on the screen.", "The screen is 15 times as large as life.", "$100 \\div 15 = 6.7$ µm."], "$100 \\div 15 = 6.7$ µm: smaller than most plant cells. So you may see cells of onion skin.", tol=0.05)),
    D(4, C(1, "o4", "You want to look at onion skin with your phone microscope and have no stain. Which household thing could help?", [("*A drop of food colour or ink", "Yes: try it on a small piece, and rinse it after a few minutes."), ("Cooking oil, to make it shine", "It makes the skin clearer still, and nothing stands out."), ("Salt, to make the cells firm", "Salt draws the water out, and the cells shrink."), ("Flour, so that it gets white all over", "It covers the cells.")],
      ["What should a stain do?", "Stick to some parts and colour them.", "Which of the four is a dye?", "Food colour or ink."], "Dyes such as food colour or ink stick to parts of the cell.")),
    D(4, X(3, "o4", "A museum has slides of insects' wings that were made in 1890. They are as clear as on the first day. Explain which steps have kept them so, and what would have happened if each step had been left out.",
      "The wings were fixed first, so bacteria and the cells' own enzymes couldn't destroy them. Without fixing they would have rotted within days. Then the water was taken out with alcohol. Without this the resin would have turned cloudy, and mould could have grown. They were stained, if they needed it; otherwise their parts would be hard to tell apart. In the end they were sealed in resin under a cover slip. Without the resin air and dust would have got in, and the wings would have dried, curled and broken.",
      ["Fixing stops decay; without it they rot.", "Taking out the water lets the resin stay clear.", "Staining makes the parts visible.", "Resin and cover slip keep out air, dust and damp."],
      ["There are four steps. Which is the first?", "Fixing. What would bacteria do without it?", "Then the water goes. What does resin do with water?", "It turns cloudy. And at the end the resin keeps the air out."],
      "Fixed: no rot. Dried: the resin stays clear. Stained: parts show. Sealed: no air, dust or damp."), ch=True)],
  exit=[
    C(1, "o1", "Which part changes the distance between lens and slide?", [("The nosepiece", "It changes the lens."), ("The diaphragm", "It changes the light."), ("*The focus knob", "Yes."), ("The stage clip", "It holds the slide.")],
      ["What happens when you focus?", "The lens moves up or down.", "Which part do you turn for that?", "The focus knob."], "The focus knobs move the lens closer or farther away."),
    LABEL(2, "o2", "Somebody has labelled this ray diagram. Two of the names have been mixed up. Which two?", L_RAYS, RP,
      ["Say first which lens is close to the object.", "Then look at the two images: which one does the light really pass through?", "The one between the lenses is real.", "3 and 5 have been mixed up."], "3 is the real image and 5 the virtual one: these two were mixed up.", ask="wrong", given=["object", "objective", "virtual image", "eyepiece", "real image"]),
    N(2, "o3", "A cell of 80 µm is seen with a 10× eyepiece and a 40× objective. How long does it look, in millimetres?", 32, "mm", "80*400/1000",
      ["What is the total magnification?", "400.", "$80 \\times 400 = 32\\,000$ µm.", "32 mm."], "$80 \\times 400 = 32\\,000$ µm = 32 mm."),
    C(2, "o4", "You want to watch a living yeast cell bud for two hours. What do you take?", [("A permanent slide, stained", "Its cells have been dead for a long time."), ("*A temporary slide and phase contrast", "Yes: nothing is killed, and the outlines show."), ("A temporary slide with a lot of stain", "Most stains would kill the yeast."), ("A dried film of yeast in bright light", "Dried cells don't bud.")],
      ["Must the yeast be alive?", "Yes, for two hours.", "What kills cells?", "Drying, fixing and most stains. Phase contrast needs none of them."], "Living cells: temporary slide, no stain, phase contrast."),
    X(2, "o3", "Ananya says: “If we put a 100× eyepiece on the school microscope, we can see viruses.” Explain why this won't work, although the picture would be far larger.",
      "The eyepiece only enlarges the image that the objective has made. What the objective hasn't parted stays one blot, however large it is made. A 40× objective parts points that are about 0.4 µm from each other, and even the best one only 0.2 µm. A virus is about 0.1 µm wide. So it is below the limit, and nothing of it shows. With the 100× eyepiece she would see a large, dark blur.",
      ["Says that the eyepiece only enlarges the image of the objective.", "Says that the objective, or light, sets the limit for detail.", "Compares the limit of about 0.2 µm with a virus of about 0.1 µm.", "Says that the picture would be larger but not sharper."],
      ["Which lens decides how fine a detail is shown?", "The objective. How fine can light show things at best?", "About 0.2 µm. And how large is a virus?", "About 0.1 µm: too small. The blur only gets larger."],
      "The eyepiece enlarges the blur too. Light can't part points closer than 0.2 µm, and a virus is smaller.")],
  prediction=PRED("obj", "A cell of **50 µm** lies under the **10×** objective. The eyepiece is a 10× one. The cell looks **5 mm** long.",
      "It looks four times as long: 20 mm. The 40× objective makes the image in the tube four times as long as the 10× one did, 2 mm instead of 0.5 mm. The eyepiece enlarges whatever it gets by 10. So four times at the first lens is four times at the end: the two magnifications are multiplied.",
      "On the left is the way of the light: from the small red object through the objective to the green image in the tube, and through the eyepiece to your eye. The dashed lines show where the light seems to come from. On the right the three bars compare the sizes. Each mark on their scale is ten times as large as the one before.",
      frm=1, to=2, set={"eye": 1, "size": 50}, question="Change the objective from **10×** to **40×**. What happens to the size that the cell seems to have?", caption="From 10× to 40×: how large does the cell look?"),
  inv=INV("Build a microscope from a phone and a drop of water. How many times does it enlarge?",
      "Real length of a mark: 0.5, 1, 1.5, 2 and 2.5 mm", "Length of the same mark on the screen",
      ["One drop, or drops of the same size", "The same distance between drop and paper", "No zoom"],
      ["Ask the owner of the phone first. Open the camera app. Then lay the phone on a soft cloth with its screen down, so that the camera on its back looks up.", "Dip a clean straw or a pen cap in water, and touch the glass over the lens with it. One tiny drop should stay there, 3 to 4 mm wide.", "Turn the phone over quickly and smoothly. The drop stays and hangs down. Lay the phone on two equal piles of coins, screen up, so that the lens is about 5 mm above the paper.", "On the paper lies a strip with thin marks: 0.5, 1, 1.5, 2 and 2.5 mm long. The millimetre lines of a ruler will do. Light it well from the side.", "Change the height with one coin more or less until the picture is sharp. Take a photo of each mark.", "Measure each mark on the screen with a ruler, without zooming. Plot the length on the screen against the real length. Wipe the phone dry."],
      "Use one tiny drop, keep it away from the sockets, and dry the phone at once. Never point a lens at the sun.",
      [("Real length", "mm"), ("On the screen", "mm")],
      "Do the points lie on a straight line through zero? Its gradient is the magnification. Look at onion skin, salt or a leaf with your microscope, and use your number to work out their real sizes."),
  sample=[[0.5, 7], [1, 15], [1.5, 23], [2, 30], [2.5, 37]],
  vocab=[("Compound microscope", "A microscope with two sets of lenses, one behind the other."), ("Objective", "The lens close to the slide. It makes the first image."), ("Eyepiece", "The lens that you look through."), ("Real image", "An image where light really meets. Paper can catch it."),
         ("Virtual image", "An image that light only seems to come from."), ("Resolution", "The smallest gap at which two points are still seen as two."), ("Phase contrast", "A way to see living cells without a stain."), ("Fluorescence", "A dye that glows when blue light falls on it.")],
  judge=J("A school has money for one new part for its microscope. It has a 40× objective and a 10× eyepiece. The pupils want to see bacteria more clearly.",
      "Aman: “Buy a 25× eyepiece. Then we have 1000 times instead of 400, and that is what counts.”",
      "Zoya: “Buy a 100× objective. Then we have 1000 times as well, and we can part points that are twice as close.”",
      "b", "Zoya is right. Both ways give 1000 times, but only the objective adds detail: 0.22 µm instead of 0.42 µm. With the stronger eyepiece the bacteria would be larger and just as blurred as before."),
  puzzle=("You learned to keep the lens of a microscope clean and dry. But with the strongest objective, 100×, people do something odd: they put a drop of oil on the cover slip and lower the lens right into it. The picture gets brighter and sharper. Water would help a little, air is worst. What could the oil do?",
      "It has to do with the edge between glass and air. When light leaves the glass at a slant, it is bent outwards, and the more slanted it is, the more. The most slanted rays don't get out at all. They are thrown back into the glass. So with air in between, much of the light that carries the finest detail never reaches the lens. The oil is chosen so that light goes just as fast in it as in glass. For the light there is no edge any more. It runs straight on from the slide into the lens, and the widest rays arrive as well. Water lies between air and glass, so it helps by half. The lesson behind it is that a lens shows fine detail only if it gathers light from a wide angle. It isn't the magnification that matters but how much of the light it catches."),
  toolkit=("Accuracy and precision", "Two people can be **precise** and still be wrong. Precise means that repeated readings lie close together. **Accurate** means that they lie close to the true value. If one group reads 15.1, 15.2 and 15.0 and the other 19.0, 18.9 and 19.1, both are precise, but at least one of them is not accurate. Repeating doesn't help against that. You have to look for something that is always wrong in the same way: another drop, a zoom that was left on, a ruler that starts at 1."),
  additional=None)

set_topics(A1, {"o1": "bio.light-microscope", "o2": "bio.light-microscope", "o3": "bio.light-microscope", "o4": "bio.staining"})
