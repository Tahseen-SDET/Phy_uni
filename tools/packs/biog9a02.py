"""Grade 9 Biology, A2 Seeing smaller still (CBSE Science Advanced Ch 9, sections 9.5 to 9.7). Two concepts: resolution, and what sets its
limit; the two kinds of electron microscope.
Facts: the eye parts points 0.1 mm from each other at 25 cm, light about 0.2 µm, electrons about 0.2 nm. Electrons in such a microscope
have a wavelength of about 0.005 nm, green light 550 nm. Transmission: slices of 50 to 90 nm, stained with heavy metals, up to 50 million
times. Scanning: surface with a thin coat of metal, up to 2 million times. First built by Ruska and Knoll in Berlin in 1931. Written from CBSE's
syllabus for 2026-27. With the mixed set for the whole unit."""
from lib import *
from draw import P, ar, box, circ, dim, dot, gl, ic, ln, set_topics, tx
from bio import *

BIGGER = "If a picture is blurred, you only have to enlarge it."
COLOUR = "The bright colours in electron microscope pictures are the real colours of the cells."
ALIVE = "With an electron microscope you can watch a living cell at work."

# ---------- pictures ----------
G1, G2, G3, G4 = '#eceff4', '#c3cad6', '#8d97a8', '#434c5e'
def soft(pts, r):
    """Blurred spots: rings that get darker towards the middle, the widest ones drawn first."""
    return [blob(oval(x, y, r * k, r * k, 0, 12), c) for k, c in ((1, '#e3e7ef'), (.78, '#bcc4d3'), (.56, '#8891a6'), (.34, '#4a5369')) for x, y in pts]
def spots():
    it = []
    for i, (d, t, a) in enumerate(((46, 'gap above the limit', 'two dots'), (26, 'gap at the limit', 'just two'), (11, 'gap below the limit', 'one blot'))):
        x = 62 + i * 124; it += [blob(roundbox(x - 56, 62, 112, 76, 8), '#ffffff', '#8d97a8', 1.6), *soft([(x - d / 2, 100), (x + d / 2, 100)], 23), tx(t, x, 40), tx(a, x, 20, 3 if i < 2 else 2)]
    return P(144, it, "Three pictures of two blurred dots. On the left they lie well apart. In the middle they touch, and a paler strip between them can just be seen. On the right they run together into one blot.", W=372)
SPOTS = spots()
def twoways(words=True):
    """Light microscope and electron microscope side by side, as columns."""
    it = []; L = lambda p, c, w=1.8: ln([list(q) for q in p], c, w); y = [206, 166, 122, 78, 26]
    for k, x in ((0, 84), (1, 268)):
        src, beam = (('#f8d66a', '#d9a514') if k == 0 else ('#9fb4d8', '#3f6deb')), (2 if k == 0 else 1)
        if k: it.append(blob(roundbox(x - 46, 12, 92, 212, 8), '#eef2f9', METALE, 2.4))
        it += [L([(x, y[0] - 6), (x - 20, y[1]), (x, y[2]), (x - 22, y[3]), (x - 10, y[4] + 6)], beam), L([(x, y[0] - 6), (x + 20, y[1]), (x, y[2]), (x + 22, y[3]), (x + 10, y[4] + 6)], beam)]
        it += [blob(oval(x, y[0], 12, 8, 0, 10), src[0], src[1], 2)]
        for yy in (y[1], y[3]):
            it += [blob([(x - 30, yy), (x, yy + 7), (x + 30, yy), (x, yy - 7)], GLASS, GLASSE, 1.8)] if not k else [blob(roundbox(x + a, yy - 10, 14, 20, 3), '#c98a4b', '#7a4d1e', 1.8) for a in (-40, 26)]
        it += [blob(roundbox(x - 26, y[2] - 2, 52, 4, 1.5), '#d98ab0' if k else GLASS, STAINE if k else GLASSE, 1.6)]
        it += [blob(roundbox(x - 24, y[4] - 4, 48, 7, 2), '#9be3b4', '#1f7a4a', 1.8)] if k else [blob([(x - 16, y[4]), (x, y[4] + 9), (x + 16, y[4]), (x, y[4] - 9)], '#ffffff', '#33415c', 2), blob(oval(x, y[4], 5, 5, 0, 8), '#33415c')]
    if words:
        for t, yy in zip(('source', 'lens', 'specimen', 'lens', 'picture'), y): it.append(tx(t, 176, yy - 4, 5))
        for a, b, yy in zip(('lamp', 'glass', 'slice, slide', 'glass', 'eye'), ('hot wire', 'coils', 'very thin', 'coils', 'screen'), y): it += [tx(a, 44, yy - 4, 1, 'end'), tx(b, 322, yy - 4, 1, 'start')]
        it += [tx('light', 84, -10), tx('electrons, no air', 268, -10)]
    return it, y
TWO = P(232, twoways()[0], "Two microscopes side by side, as columns. In the light microscope light goes from a lamp through a glass lens, the specimen and another glass lens to the eye. In the electron microscope electrons go from a hot wire through magnetic coils, a very thin specimen and more coils to a screen. The whole column is empty of air.", W=384)
def emonly():
    it, y = twoways(False); i = next(n for n, z in enumerate(it) if z.get('blob') and z['blob'][0][0] > 200)
    return [*it[i:]], y
EM_, ey = emonly()
def shift(items, dx):
    out = []
    for z in items:
        z = dict(z)
        for k in ('blob', 'line'):
            if k in z: z[k] = [[round(a + dx, 1), b] for a, b in z[k]]
        out.append(z)
    return out
L_EM = P(232, shift(EM_, -92), "An electron microscope as a column, with five numbered parts: something at the very top, two brown blocks beside the beam, a thin line in the middle, a pale space all round, and a green bar at the bottom.", W=352)
EPIN = [('electron source', (80, 214), (170, 206), 'the small part at the very top', 'The electrons come from here.', ['hot wire', 'electron gun', 'filament', 'source']), ('magnetic lens', (276, 190), (210, 168), 'the brown blocks beside the beam', 'They bend the beam, as glass bends light.', ['coil', 'magnetic coil', 'electromagnet', 'lens', 'coils']), ('specimen', (80, 122), (154, 122), 'the thin line in the middle', 'This is what you look at.', ['slice', 'thin slice', 'sample', 'section']),
        ('vacuum', (276, 118), (212, 140), 'the empty space inside the column', 'Air would throw the electrons off their way.', ['empty space', 'no air']), ('screen', (80, 40), (156, 27), 'the bar at the very bottom', 'It glows where electrons hit it.', ['camera', 'detector', 'glowing screen'])]
def kinds():
    it = [blob(roundbox(8, 40, 160, 112, 8), '#f6f7fa', '#8d97a8', 1.6), blob(roundbox(196, 40, 160, 112, 8), '#2f3646', '#8d97a8', 1.6)]
    grey = lambda z, c: {**z, **({'color': c[0]} if z.get('color') else {}), **({'edge': c[1]} if z.get('edge') else {})}
    M_ = mito_cut(88, 96, 64, 40)[0]; it += [grey(z, ('#dfe3ea' if i == 0 else '#bcc4d1', '#4a5369')) for i, z in enumerate(M_)]
    x, y = 276, 96; sp = [(x + 41 * a, y + 41 * b) for a, b in ((1, 0), (.87, .5), (.5, .87), (0, 1), (-.5, .87), (-.87, .5), (-1, 0), (-.87, -.5), (-.5, -.87), (0, -1), (.5, -.87), (.87, -.5))]
    it += [blob([(x + (a - x) * .86 - (b - y) * .12, y + (b - y) * .86 + (a - x) * .12), (x + (a - x) * 1.16, y + (b - y) * 1.16), (x + (a - x) * .86 + (b - y) * .12, y + (b - y) * .86 - (a - x) * .12)], '#c3cad6', '#5b6579', 1.2) for a, b in sp]
    it += [blob(oval(x, y, 38, 38, 0, 16), '#8d97a8', '#5b6579', 1.4), blob(oval(x - 6, y + 6, 29, 29, 0, 14), '#aab3c3'), blob(oval(x - 11, y + 11, 18, 18, 0, 12), '#cdd3de'), *[blob([(x + a - 4, y + b - 3), (x + a, y + b + 6), (x + a + 4, y + b - 3)], '#eceff4', '#5b6579', 1.1) for a, b in ((-20, 14), (-4, 20), (-16, -2), (2, 3), (14, 14), (-2, -16), (16, -6), (-22, -12))]]
    return P(160, it + [tx('TEM: through a slice', 88, 20), tx('flat, the inside', 88, 2, 1), tx('SEM: over the surface', 276, 20), tx('looks solid, the outside', 276, 2, 1)],
             "Two grey pictures. On the left a mitochondrion cut open, flat, with its folds: made with a transmission electron microscope. On the right a round grain of pollen with spikes that looks solid: made with a scanning electron microscope.", W=364)
KIND = kinds()

A2 = pack2("A2", year="bio-g9", sim="twodots", covers=["bio.resolution", "bio.electron-microscope"], prereq=["bio.light-microscope", "bio.sizes"], focus="why light stops at a fifth of a micrometre, and how electrons go on",
  outcomes=["I can tell magnification and resolution apart.",
            "I can say how small a gap the eye, light and electrons can show, and why there is a limit.",
            "I can explain how the two kinds of electron microscope work, and what each one shows.",
            "I can choose the right microscope for a job, and name what it can't do."],
  hook="Open a photo on a phone and zoom in on a face in the last row. It gets larger and larger. First you see a face, then a pale patch, then a few square tiles. You can go on as long as you like, and no nose will appear. For about two hundred years people made better and better lenses. Then, in the 1870s, the picture in the microscope stopped getting better, just like the face in your photo. Nobody had made a mistake. What had stopped them?",
  reveal="Light itself. Light is a wave, and green light has waves about half a micrometre long. A wave can't draw anything much finer than itself, as a thick brush can't paint a thin line. Ernst Abbe worked this out in 1873: two points closer than about half a wavelength run together into one blot, however good the glass is. So to see smaller things people needed a finer brush. They found it in electrons. Moving electrons are waves too, a hundred thousand times shorter than those of light. In 1931 Ernst Ruska and Max Knoll sent a beam of them through a magnetic coil instead of a lens. A new world opened.",
  core="**Magnification** makes a picture larger. **Resolution** says how fine it is: the smallest gap at which two points are still two. Your **eye** parts points 0.1 mm from each other, **light** 0.2 µm, **electrons** 0.2 nm. Each step is about five hundred or a thousand times finer. An **electron microscope** sends electrons through a thin slice (**TEM**) or over a surface (**SEM**). But it needs an empty tube, so nothing in it can be alive.",
  chapter=[
    SEC("Two dots or one?",
        "Under a microscope a tiny point doesn't look like a point. It looks like a small blurred spot. Two points near each other make two spots, and if they are too near, the spots run together. The smallest gap that still shows two is the **resolution**. The smaller this number, the better the microscope.\n\nEnlarging doesn't help. It makes the spots larger **and** the gap larger, both in the same way. One blot stays one blot.",
        figure=SPOTS),
    SEC("The limit of light",
        "The size of the spot depends on the wavelength. With the best lenses the limit is a little less than half of it. Green light of 550 nm parts points 200 nm from each other, which is 0.2 µm. Blue light is somewhat better. That is enough for a nucleus or a mitochondrion, but not for a ribosome, a membrane or most viruses. For the same reason a picture beyond about 1000 times shows nothing new. People call this **empty magnification**."),
    SEC("A finer brush",
        "In an **electron microscope** a hot wire sends out electrons, and a high voltage makes them fast. Their waves are only about 0.005 nm long. Glass would stop them, so **magnetic coils** take the place of lenses. Air would stop them as well, so the tube is pumped empty. At the bottom they fall on a screen that glows, or on a camera.",
        figure=TWO),
    SEC("Through it, or over it",
        "In a **transmission electron microscope** (TEM) the beam goes **through** the specimen. So the slice must be extremely thin: 50 to 90 nm, a thousandth of a hair. Salts of heavy metals are used as a stain. Where they stick, electrons are held back, and the picture is dark. It is flat, and shows the **inside** in the finest detail.\n\nIn a **scanning electron microscope** (SEM) a fine beam runs **over** the surface, line by line. The specimen has a very thin coat of metal. Electrons that come back from it make a picture of the **outside** that looks solid.",
        figure=KIND, after="Both pictures are grey. Any colours have been added on a computer."),
    SEC("The right tool",
        "An electron microscope costs as much as a house, fills a room and shows only dead, dry things. A light microscope is cheap and shows living cells in colour. So doctors look for malaria with light, and researchers look for new viruses with electrons. Factories check metals and computer chips, and the police compare fibres and traces from a gun.\n\nThe line isn't fixed. With dyes that blink one after another, newer light microscopes part points only 20 to 50 nm from each other.")],
  points=["Resolution is the smallest gap at which two points are seen as two.",
          "Eye 0.1 mm, light 0.2 µm, electrons 0.2 nm.",
          "The limit comes from the wavelength. A stronger lens can't beat it.",
          "TEM: through a very thin slice; flat; the inside. SEM: over the surface; looks solid; the outside.",
          "Electrons need an empty tube, so nothing alive can be seen with them."],
  eqs=[("\\text{smallest gap} \\approx \\frac{\\text{wavelength}}{2.7}", "For the best lenses of a light microscope."),
       ("\\text{useful magnification} \\approx \\frac{0.1\\,\\text{mm}}{\\text{smallest gap}}", "Enough to make the smallest gap visible to your eye.")],
  mis=[(BIGGER, "Enlarging makes the blur larger too. What the lens hasn't parted, no screen and no eyepiece can part afterwards. First comes resolution, then magnification."),
       (COLOUR, "Electrons have no colour. Colour is a thing of light. The pictures are grey, and somebody has painted them on a computer, to make parts easier to find."),
       (ALIVE, "There is no air in the tube, and the specimen has been dried, cut or coated with metal. It is dead. For living cells you need light.")],
  worked=[
    WX("Light with a limit", "What is the smallest gap that blue light of 450 nm can show with the best lens? Can it show a ribosome of 25 nm?",
       [STEP("plan", "Use the rule: wavelength ÷ 2.7."),
        STEP("solve", "$450 \\div 2.7 = 167$ nm."),
        STEP("solve", "A ribosome is 25 nm wide, which is about 7 times smaller. So two ribosomes side by side make one blot."),
        STEP("check", "Green light gives $550 \\div 2.7 = 204$ nm. Blue is a little better, as its waves are shorter.")],
       "167 nm; no", slip="Thinking that a stronger lens would do it. The rule already takes the best lens.",
       figure=P(116, [ln([[20 + i * 2.5, 78 + 15 * (0, .59, .95, .95, .59, 0, -.59, -.95, -.95, -.59)[i % 10]] for i in range(121)], 1, 2.4), dim(70, 48, 95, 48, '', 0, 0), tx('one wave: 450 nm', 104, 43, None, 'start'), dot(150, 22, 2, 2), dot(154, 22, 2, 2), tx('two ribosomes, to scale', 166, 17, None, 'start')], "A wave with a wavelength of 450 nanometres, and two ribosomes drawn to the same scale. They are tiny dots, far smaller than one wave.", W=340)),
    WX("How much is enough?", "A light microscope can part points 0.2 µm from each other. Your eye needs 0.1 mm. What is the useful magnification? A seller offers a microscope “with 3000 times”. Is it better?",
       [STEP("plan", "The smallest gap has to be enlarged until your eye can see it."),
        STEP("solve", "$0.1\\,\\text{mm} = 100$ µm, and $100 \\div 0.2 = 500$ times."),
        STEP("solve", "A bit more is comfortable, so 1000 times is fine. At 3000 times the same spots are only larger and paler."),
        STEP("check", "Ask the seller for the resolution, not for the magnification. He won't be able to promise less than 0.2 µm.")],
       "About 500 times, 1000 at most. 3000 shows nothing new", slip="Believing the larger number. More than about 1000 times is called empty magnification."),
    WX("TEM or SEM?", "Choose for each: (a) the folds inside a mitochondrion, (b) how the claws of a tick hold on to a hair, (c) how thick a cell membrane is, (d) the pattern on a grain of pollen.",
       [STEP("plan", "Ask: inside or outside? Through it, or over it?"),
        STEP("solve", "(a) Inside: TEM, with a thin slice."),
        STEP("solve", "(b) Outside, and in depth: SEM."),
        STEP("solve", "(c) A cut through the membrane: TEM. It is about 7 nm thick."),
        STEP("solve", "(d) Surface: SEM."),
        STEP("check", "None of these is alive in the picture, and none of them has its own colours.")],
       "TEM, SEM, TEM, SEM"),
    WX("How many slices?", "A liver cell is 20 µm thick. For a TEM it is cut into slices of 80 nm. How many slices are that? Each slice is enlarged 50,000 times. How wide would the picture of the whole cell be?",
       [STEP("plan", "Put both lengths into one unit, and divide. Then multiply the width by the magnification."),
        STEP("solve", "$20$ µm $= 20\\,000$ nm, and $20\\,000 \\div 80 = 250$ slices."),
        STEP("solve", "Width: $20$ µm $\\times 50\\,000 = 1\\,000\\,000$ µm $= 1$ m."),
        STEP("check", "So one picture shows only a small piece of one slice of one cell. To know the whole cell you need many.")],
       "250 slices, and a picture 1 m wide",
       your_turn=(1, N(1, "o3", "A cell 20 µm thick is cut into slices of 80 nm. How many slices are that?", 250, "", "20000/80",
           ["Change 20 µm to nanometres.", "20,000 nm.", "Divide by the thickness of a slice.", "$20\\,000 \\div 80 = 250$."], "$20\\,000 \\div 80 = 250$ slices.")))],
  problems=[
    # ---- Day 1: resolution ----
    D(1, C(1, "o1", "What does “resolution” mean?", [("How many times a picture is larger than the thing", "That is magnification."), ("*The smallest gap that still shows two points", "Yes."), ("How bright the picture is at its edge", "This has to do with the lamp and the diaphragm."), ("How thick the slice may be so that light gets through", "That is something else again.")],
      ["Think of two headlights of a car far away at night.", "From very far they look like one.", "When do you begin to see two?", "When the gap is large enough for your eye: that is its resolution."], "Resolution is the smallest gap that still shows two points as two.")),
    D(1, O(1, "o2", "Put these in order, from the coarsest to the finest resolution.", ["Your eye", "A magnifying glass", "A light microscope", "An electron microscope"],
      ["Coarse means: only large gaps can be seen.", "The eye alone needs 0.1 mm.", "A magnifying glass helps a little: about 0.01 mm.", "Eye, magnifying glass, light microscope, electron microscope."], "Eye 0.1 mm, magnifying glass about 0.01 mm, light 0.2 µm, electrons 0.2 nm.")),
    D(1, N(1, "o2", "Your eye parts points 0.1 mm from each other, and light 0.2 µm. How many times finer is a light microscope?", 500, "", "100/0.2",
      ["Put both into micrometres.", "0.1 mm = 100 µm.", "$100 \\div 0.2$.", "500 times."], "$100 \\div 0.2 = 500$ times.")),
    D(1, S(2, "o1", "Meera explains why her photo of bacteria is blurred. Which line is wrong?", ["The bacteria lie 0.1 µm from each other.", "My lens can part points 0.3 µm from each other.", "So two bacteria run together in the picture.", "If I print it larger, I will see them apart."], 3, "Printing it larger makes the blot larger. The gap isn't in the picture any more.",
      ["Is the gap larger or smaller than what the lens can part?", "Smaller. So line 3 is right.", "Does a large print add anything that the lens hasn't caught?", "No. Line 4 is wrong."], "Line 4. What the lens hasn't parted stays one blot in every print.")),
    D(1, N(2, "o2", "Red light has a wavelength of 650 nm. What is the smallest gap that it can show with the best lens, in nanometres? Divide by 2.7.", 241, "nm", "650/2.7",
      ["The limit is the wavelength divided by 2.7.", "$650 \\div 2.7$.", "About 241 nm.", "It is coarser than green light with 204 nm."], "$650 \\div 2.7 = 241$ nm.")),
    D(1, X(3, "o2", "A friend says: “Light can show us bacteria, so with a better lens it will show us viruses as well. We only have to work harder.” Explain to him why this isn't so.",
      "The limit doesn't come from the lens but from the light. Light is a wave, and green light has waves about 550 nm long. Even a perfect lens makes a spot about half as wide out of each point. Points closer than about 200 nm run together. A bacterium is about 1000 nm wide or more, so light can show it. Most viruses are about 100 nm, so they are below the limit. To see them one needs waves that are far shorter: electrons.",
      ["Says that the limit comes from the light, or its wavelength, and not from the lens.", "Gives the limit: about 200 nm or 0.2 µm, or half a wavelength.", "Compares bacteria (about 1 µm) with viruses (about 0.1 µm).", "Says that shorter waves, such as electrons, are needed."],
      ["Where does the limit come from: from glass or from light?", "From light, because it is a wave.", "How large is the limit, and how large is a virus?", "200 nm and about 100 nm."],
      "The wavelength of light sets a limit of about 200 nm. Viruses are smaller. So one needs shorter waves: electrons.")),
    D(1, N(3, "o1", "A screen has points that are 0.25 mm wide. A photo from a light microscope, with a resolution of 0.2 µm, is shown on it. At least two points of the screen are needed for the smallest gap. What magnification on the screen is just enough?", 2500, "", "500/0.2",
      ["How wide are two points of the screen?", "0.5 mm = 500 µm.", "This width should stand for 0.2 µm.", "$500 \\div 0.2 = 2500$ times."], "$500 \\div 0.2 = 2500$ times. If you show it even larger, you see the same detail with more points."), ch=True),
    # ---- Day 2: electron microscopes ----
    D(2, LABEL(2, "o3", "This is an electron microscope of the kind in which the beam goes through the specimen. Name its parts.", L_EM, EPIN,
      ["The beam starts at the top and ends at the bottom.", "Glass lenses can't bend electrons. What can?", "4 points to the space inside. What is missing there?", "1 electron source, 2 magnetic lens, 3 specimen, 4 vacuum, 5 screen."], "1 electron source, 2 magnetic lens, 3 specimen, 4 vacuum, 5 screen.", extra=["glass lens", "lamp"])),
    D(2, C(1, "o3", "Why is there no air in the tube of an electron microscope?", [("The air would make the thin specimen wet", "Dry air wouldn't, and it isn't the reason."), ("*The air would scatter the electrons", "Yes: they would bump into molecules of air."), ("The air would burn in the hot tube", "Only the wire is hot. But it's true that it would burn through."), ("The air would bend the beam of light", "There is no beam of light here.")],
      ["How light is an electron?", "Thousands of times lighter than a molecule of air.", "What happens when it hits one?", "It is thrown off its way."], "Electrons are so light that molecules of air would scatter them.")),
    D(2, C(1, "o3", "Which picture was made with a **scanning** electron microscope?", [("A flat grey picture of a nucleus with its double membrane", "The inside, flat: a TEM."), ("A moving picture of an Amoeba in pond water", "It is alive: a light microscope."), ("*A grey picture of an ant's head that looks solid", "Yes: the surface, in depth."), ("A picture of onion cells in pink and violet", "Colours of a stain: a light microscope.")],
      ["What does a scanning microscope look at?", "At the surface.", "And how does its picture look?", "Solid, as if you could touch it, and grey."], "SEM shows surfaces, and its pictures look solid.")),
    D(2, N(2, "o3", "A slice for a TEM is 60 nm thick. A hair is 0.09 mm thick. How many slices on top of each other make the thickness of the hair?", 1500, "", "90000/60",
      ["Change 0.09 mm to nanometres.", "1 mm = 1,000,000 nm, so 90,000 nm.", "$90\\,000 \\div 60$.", "1500 slices."], "$90\\,000 \\div 60 = 1500$ slices.")),
    D(2, N(2, "o2", "The electrons in a microscope have a wavelength of 0.005 nm, and green light has 550 nm. How many times shorter are the waves of the electrons?", 110000, "", "550/0.005",
      ["Divide the longer by the shorter.", "$550 \\div 0.005$.", "That is the same as $550 \\times 200$.", "110,000 times."], "$550 \\div 0.005 = 110\\,000$ times shorter.")),
    D(2, X(3, "o3", "For a light microscope you use dyes such as iodine, and for a TEM salts of lead or uranium. Why would iodine solution or food colour be of little use in a TEM? What do the heavy metals do?",
      "Dyes work because they take some colours out of white light. Electrons have no colours, so a red or a blue part would look no different from a clear one. In a TEM a part looks dark if it holds electrons back or throws them aside. Heavy atoms such as lead do that much better than the light atoms in a cell, carbon, hydrogen and oxygen. So the salts stick to membranes and ribosomes, and these parts become dark on the screen. The rest lets the electrons pass and stays bright.",
      ["Says that dyes work with the colours of light.", "Says that electrons have no colour, so dyes don't show.", "Says that heavy atoms stop or scatter electrons well.", "Says that the parts where they stick look dark."],
      ["How does a dye make something visible?", "It changes the colour of the light.", "Is there any colour in a beam of electrons?", "No. A part can only hold electrons back or let them pass. Heavy atoms hold them back."],
      "Electrons have no colour. Heavy atoms hold them back, so the parts to which they stick look dark.")),
    D(2, N(3, "o4", "An SEM scans a square of 20 µm by 20 µm in 1000 lines with 1000 points in each. How far apart are two points, in nanometres? It resolves 5 nm at best. How many times smaller would the sides of the square have to be, to use this fully?", 4, "", "20000/1000/5",
      ["First find the distance from point to point.", "20 µm = 20,000 nm, and $20\\,000 \\div 1000 = 20$ nm.", "The microscope could part 5 nm.", "$20 \\div 5 = 4$: so a square of 5 µm."], "The points lie 20 nm apart. To reach 5 nm the sides have to be 4 times smaller: 5 µm."), ch=True),
    # ---- Day 3: the model ----
    MODEL(N(1, "o2", "In the model choose light, 550 nm. Make the gap smaller step by step. What is the smallest gap, in nanometres, at which the model still says “two dots”?", 200, "nm", "200",
      ["Start with a gap of 1 µm.", "Move the gap one step to the left each time: 500 nm, 200 nm, 100 nm.", "Read the line under the curve.", "At 200 nm there is a small dip left. At 100 nm it is one blot."], "At 200 nm a dip of about a quarter is left. At 100 nm the dots have become one blot.")),
    MODEL(C(2, "o2", "Set the gap to **200 nm** and the light to red, **700 nm**. You see one blot. Which change turns it into two dots?", [("Make the picture larger on the screen", "The blot gets larger, too."), ("*Use light of 500 nm in place of 700 nm", "Yes: the limit falls from 259 nm to 185 nm."), ("Change from light to the naked eye", "The eye needs 0.1 mm, five hundred times more."), ("None: no light can show a gap of 200 nm", "Try shorter waves.")],
      ["The limit must not be larger than the gap.", "The limit is the wavelength divided by 2.7.", "For 700 nm that is 259 nm, which is too much.", "For 500 nm it is 185 nm, which is enough."], "$700 \\div 2.7 = 259$ nm is too coarse. $500 \\div 2.7 = 185$ nm is fine enough for 200 nm.")),
    D(3, N(2, "o2", "Choose the electrons in the model, and make the gap as small as you can while there are still two dots. What is this gap, in nanometres?", 0.2, "nm", "0.2",
      ["Move the gap to the very left and come back step by step.", "0.1 nm: one blot.", "The next step is 0.2 nm.", "Two dots: about the width of an atom."], "0.2 nm, the width of one or two atoms."), usesModel=True),
    D(3, C(2, "o2", "The graph shows the smallest gap for light of different wavelengths. What can you read from it?", [("The longer the waves are, the finer is the detail", "The line goes up: the gap gets larger, so the detail is coarser."), ("All colours show equally fine detail", "Then the line would be flat."), ("*Waves half as long show gaps half as large", "Yes: 300 nm gives 111 nm, and 600 nm gives 222 nm."), ("Below 400 nm there is no limit any more", "The line goes on down in the same way. It reaches zero only for waves of no length.")],
      ["Read two points: at 300 nm and at 600 nm.", "About 110 nm and 220 nm.", "How do these compare?", "Half the wavelength, half the gap."], "The line is straight and would pass through zero: half the wavelength, half the gap.", ), figure=PLOT((0, 800, "wavelength (nm)", 200), (0, 300, "smallest gap (nm)", 100), [dict(line=[[200, 74], [750, 278]], c=1, w=2.5), dict(points=[[300, 111], [400, 148], [550, 204], [600, 222], [700, 259]], c=2)], "The smallest gap that can be shown against the wavelength of the light: a straight line, from 111 nanometres at 300 to 259 nanometres at 700.", w=350, h=230)),
    D(3, K(2, "o1", "You enlarge one photo on a screen more and more. Which graph shows the **detail that can be seen** in it?", "detail in the picture (up) against magnification on the screen (across)", ["rising-curve-down", "rising-line", "rising-curve-up", "falling-line"], "rising-curve-down",
      "Yes: at first your eye finds more, and then there is nothing new to find.", {"rising-line": "Then you could go on for ever, down to the atoms.", "rising-curve-up": "More and more detail out of one photo? It holds only so much.", "falling-line": "At first enlarging does help your eye."},
      ["When the photo is as small as a stamp, can you see all that is in it?", "No, so enlarging helps at first.", "And when the blur itself can be seen?", "Then nothing new appears. The curve levels off."], "It rises until your eye sees everything that the photo holds, and then it stays level.")),
    D(3, E(2, "o4", "An electron microscope enlarges 100,000 times. Estimate how large a virus of 0.1 µm looks in the picture, in millimetres.", 10, "mm", 1.3, ["Real size × magnification.", "$0.1 \\times 100\\,000 = 10\\,000$ µm.", "1000 µm are 1 mm.", "10 mm: as wide as a fingernail."], "$0.1 \\times 100\\,000 = 10\\,000$ µm = 10 mm.")),
    D(3, X(3, "o2", "Blue light shows a little more than red light. Why don't people use light with much shorter waves, such as ultraviolet or X-rays, in an ordinary microscope? Use the model for the numbers, and think about your eye, glass and living cells.",
      "In the model the limit goes down with the wavelength: 259 nm for red light and 148 nm for violet of 400 nm. Ultraviolet of 200 nm would give about 74 nm, which would be better. But the eye can't see it, so one needs a camera. Ordinary glass doesn't let such short waves through, so the lenses must be made of another material. And ultraviolet damages DNA, so it kills living cells. X-rays have far shorter waves still, but they go straight through lenses, and hardly anything bends them. So for very fine detail electrons are the better choice, because coils can bend them.",
      ["Uses numbers: a shorter wavelength gives a smaller limit.", "Says that the eye can't see ultraviolet, or X-rays.", "Says that glass stops ultraviolet or that X-rays can't be bent well by lenses.", "Says that they harm living cells."],
      ["Would shorter waves be better in principle?", "Yes: the limit would be lower.", "Can your eye see ultraviolet? Does window glass let all of it through?", "No and no. And what does it do to skin?"],
      "They would show finer detail, but the eye can't see them, glass stops them or can't bend them, and they harm cells."), ch=True, usesModel=True),
    # ---- Day 4: the investigation ----
    D(4, DATA(2, "o2", "Use your own table. Plot the distance at which you first see two dots against the gap between them, and draw the best straight line through zero. What is its gradient, in metres for each millimetre?", "slope0", 0, 1, 2.9, "m/mm",
      ["The gap goes across, the distance goes up.", "Draw the line from zero through the middle of your points.", "Rise ÷ run: metres ÷ millimetres.", "The gradient is {value} m for each mm."], "The gradient is {value} m/mm: a gap of 1 mm can be seen from {value} m.", tol=0.08)),
    D(4, N(2, "o2", "A pupil's eye parts two dots with a gap of 1 mm from 2.9 m. How small a gap can it part from 25 cm, the distance for reading? Give it in millimetres.", 0.086, "mm", "0.25/2.9",
      ["Nearer by so many times: the gap is smaller by as many times.", "$2.9\\,\\text{m} \\div 0.25\\,\\text{m} = 11.6$.", "$1 \\div 11.6$.", "0.086 mm: close to the 0.1 mm in the chapter."], "$1 \\times 0.25 \\div 2.9 = 0.086$ mm, about 0.1 mm.", tol=0.04)),
    TOOL(C(2, "o2", "You test your friend. She always knows that there are two dots on the paper. How can you make the test fair?", [("Tell her to be honest, and ask again", "She is honest. But her brain helps her without asking."), ("Use larger dots, so that she can see them better", "That changes something else."), ("*Mix in papers with one dot only", "Yes: now she has to look, and can't guess."), ("Let her stand closer", "Then you don't measure the limit.")],
      ["What does she know before she looks?", "That there are two dots.", "How can you take this away from her?", "Mix in papers with a single dot, and say nothing."], "If some papers have only one dot, she can't know the answer before she looks.")),
    D(4, X(3, "o4", "A hospital has money for one microscope. It can buy ten good light microscopes or one electron microscope. Most of its work is to look for malaria in blood, for cancer cells in thin slices, and for bacteria. What do you advise? For which patients would this choice be a pity?",
      "I advise the light microscopes. Malaria parasites, cancer cells and bacteria are all larger than 0.2 µm, so light shows them. The preparation takes minutes, stains help, and ten people can work at the same time. An electron microscope needs a large room, trained people and hours for each specimen, and it can't show living cells. It would be a pity for patients with illnesses that only show in finer detail, such as an unknown virus or certain illnesses of the kidney. Their specimens can be sent to a larger hospital.",
      ["Advises light microscopes.", "Says that parasites, cancer cells and bacteria are large enough for light.", "Names an advantage: quick, cheap, living cells, many people at once.", "Names a case for electrons: viruses or very fine detail."],
      ["How large are the things that they look for?", "A malaria parasite 1 to 2 µm, a bacterium 1 µm, a cancer cell 20 µm.", "Can light show these?", "Yes. What can't it show? Viruses, for example."],
      "Light microscopes: everything on the list is larger than 0.2 µm. Only for viruses and the finest detail would electrons be needed.")),
    D(4, C(2, "o4", "You want to see how pond animals swim, and you want to count the hairs on the leg of a flea as sharply as possible. Which two do you choose?", [("TEM for both, because it is the strongest", "It needs thin, dead slices."), ("SEM for the pond animals, light for the flea", "In an SEM the animals would be dead."), ("*Light for the pond animals, SEM for the flea", "Yes: alive, and surface."), ("Light for the pond animals, TEM for the flea", "A TEM would show a slice of the leg, and not its hairs.")],
      ["Which of the two must be alive?", "The pond animals: so light.", "What do you want to see of the flea: inside or outside?", "Its outside: SEM."], "Living things need light. Surfaces in fine detail need an SEM.")),
    D(4, C(2, "o1", "A newspaper shows a virus in bright red and green, “as seen with the electron microscope”. What do you think of the colours?", [("They show which parts are warm and which are cold", "No such microscope measures that."), ("They come from the stain that was used", "The stain is a metal salt, and gives light and dark only."), ("They prove that the virus is alive", "Nothing in the tube is alive."), ("*Somebody has added them on a computer", "Yes: the picture itself was grey.")],
      ["What is a picture made of in an electron microscope?", "Of places where more or fewer electrons arrive.", "So which shades can it have?", "Only light and dark. Colours are added later."], "Electrons have no colour. The colours were added to make the parts easier to see.")),
    D(4, X(3, "o3", "Before it goes into the TEM, a piece of liver is fixed, freed from water, set in hard resin, cut with a diamond into slices of 70 nm, and treated with lead. Somebody asks: “How do you know that what you see is the cell, and not the damage you have done to it?” Give two ways to find out.",
      "First, one can prepare the same tissue in quite a different way, for example by freezing it very fast without any chemicals. If the same structure shows up in both, it was probably there in the living cell. Second, one can compare with a light microscope. Large parts such as mitochondria can be seen in living cells with phase contrast, and their number and shape can be compared. Third, one can look at many cells from different animals. Damage looks different each time, but a real part is always there. It is a good question, and scientists have been wrong in this way before.",
      ["Suggests another way of preparing, such as quick freezing.", "Suggests comparing with living cells in a light microscope.", "Suggests looking at many cells or animals.", "Gives the idea behind it: what shows up in different ways is real."],
      ["What if you prepared it in quite a different way?", "If the same thing shows up, it is probably real.", "Could you compare the large parts with living cells?", "Yes, with light. And in many cells damage would differ each time."],
      "Prepare it in another way, such as quick freezing, and compare with living cells in light. What shows up each time is real."), ch=True)],
  exit=[
    C(1, "o1", "Two photos of one cell are equally large. In the first you can see the two membranes of a mitochondrion, in the second only one thick line. What is better in the first?", [("The magnification", "They are equally large."), ("*The resolution", "Yes: it parts two things that lie close together."), ("The brightness", "This wouldn't make two lines out of one."), ("The stain", "Without resolution it would only make the line darker.")],
      ["What do the two photos have in common?", "The size, so the magnification.", "What does the first one do that the second can't?", "It parts two lines: resolution."], "Equal magnification, but better resolution."),
    N(2, "o2", "Violet light has a wavelength of 405 nm. What is the smallest gap that it can show with the best lens, in nanometres?", 150, "nm", "405/2.7",
      ["Use the rule from the chapter.", "Wavelength ÷ 2.7.", "$405 \\div 2.7$.", "150 nm."], "$405 \\div 2.7 = 150$ nm."),
    LABEL(2, "o3", "Somebody has labelled this electron microscope. Two of the names have been mixed up. Which two?", L_EM, EPIN,
      ["Follow the beam: where does it begin, and where does it end?", "It begins at the top, and the picture is at the bottom.", "So which part is the screen?", "1 and 5 have been mixed up."], "1 is the electron source and 5 the screen: these two were mixed up.", ask="wrong", given=["screen", "magnetic lens", "specimen", "vacuum", "electron source"]),
    C(2, "o4", "Which of these can **only** be seen with an electron microscope?", [("The nucleus of an onion cell", "Light shows it after a stain."), ("A living bacterium that swims", "Light shows it, and electrons would kill it."), ("*The ribosomes on the rough ER", "Yes: 25 nm is far below the limit of light."), ("The chloroplasts in a leaf of pondweed", "Light shows them, and they are green.")],
      ["Which of the four is smaller than 0.2 µm?", "A ribosome is about 25 nm = 0.025 µm.", "The others are 1 µm or more.", "So it is the ribosomes."], "Ribosomes are about 25 nm wide, below the limit of light."),
    X(2, "o3", "What is the difference between a TEM and an SEM? Say how each works, and what its picture looks like.",
      "In a TEM the electrons go through the specimen. It has to be cut into extremely thin slices and is stained with heavy metals. The picture is flat and shows the inside of a cell in the finest detail. In an SEM a fine beam runs over the surface of the specimen, which has a thin coat of metal. Electrons that come back from it make the picture. It looks solid and shows the outside. Both pictures are grey.",
      ["TEM: electrons pass through a very thin slice.", "TEM: a flat picture of the inside.", "SEM: a beam runs over a surface coated with metal.", "SEM: a picture of the outside that looks solid."],
      ["T stands for transmission: what does the beam do?", "It goes through.", "S stands for scanning: what does the beam do here?", "It runs over the surface, line by line."],
      "TEM: through a thin slice, flat, inside. SEM: over the surface, looks solid, outside.")],
  prediction=PRED("gap", "Two dots lie **1 µm** from each other, in green light of 550 nm. You see two clear dots, with a deep dip between them.",
      "The dip is gone: you see one blot. The limit for this light is about 200 nm, and 100 nm is only half of it. Each dot has become a blurred spot wider than the gap, and the two spots fill the space between them. The lens wasn't bad. The waves of light are too long to draw anything finer. With electrons the same two dots would stand far apart.",
      "On the left you see the two dots as the chosen tool shows them. The curve on the right says how dark the picture is from left to right: two hills with a dip mean two dots. Below it is a ruler with the limits of the eye, of light and of electrons. Each mark is ten times as large as the one before.",
      frm=12, to=9, set={"tool": 1, "wave": 550}, question="Now the gap is made ten times as small: **100 nm**. What happens to the dip between the dots?", caption="Two dots, ten times closer: is there still a dip?"),
  inv=INV("From how far can you tell two dots from one?",
      "Gap between the dots: 1, 1.5, 2, 2.5 and 3 mm", "Distance at which you first see two dots",
      ["The same eye, with your usual glasses", "The same bright light on the paper", "Dots always half as wide as the gap"],
      ["On five cards draw two black dots side by side. From middle to middle they are 1, 1.5, 2, 2.5 and 3 mm apart, and each dot is half as wide as that. On a sixth card draw a single dot. Use a fine black pen, or print them.", "Fix a card to a wall at the height of your eyes. Stand about 12 m away, in a corridor or outside, and close one eye.", "Walk slowly towards the card. Stop as soon as you are sure that you see two dots. A helper measures the distance to the wall.", "Your helper now and then puts up the card with one dot, without telling you.", "Do this three times for each card and take the average.", "Plot the distance against the gap."],
      "Clear the way before you walk, so that you can't trip. Don't do this on a road.",
      [("Gap", "mm"), ("Distance", "m")],
      "Is it a straight line through zero? Its gradient says from how many metres your eye can part 1 mm. Work out which gap you could part from 25 cm. How does this compare with 0.1 mm?"),
  sample=[[1, 2.8], [1.5, 4.4], [2, 5.8], [2.5, 7.3], [3, 8.7]],
  vocab=[("Resolution", "The smallest gap at which two points are seen as two."), ("Wavelength", "The length of one wave. For green light it is about 550 nm."), ("Electron microscope", "A microscope that uses electrons in place of light."), ("TEM", "Transmission electron microscope: the beam goes through a thin slice."),
         ("SEM", "Scanning electron microscope: the beam runs over a surface."), ("Vacuum", "A space from which the air has been pumped out."), ("Magnetic lens", "A coil that bends a beam of electrons."), ("Empty magnification", "A picture made larger without any new detail.")],
  judge=J("An advertisement says: “Our school microscope enlarges 5000 times, five times more than others!” It works with light.",
      "Aman: “Great. Then we can see things five times smaller than with the old one.”",
      "Zoya: “No. We see the same things five times larger, and five times as blurred.”",
      "b", "Zoya is right. Light can't part points closer than 0.2 µm, and 1000 times is enough to show that. Anything beyond it is empty magnification: a larger blur, and a darker one."),
  puzzle=("Bees and butterflies have quite different eyes from ours. Each is made of thousands of tiny tubes, and each tube sees one single point. A bee has about 5000 in each eye. You have about six million cells for colour in one eye, most of them packed into a tiny spot. How does a flower look to a bee, and why must she come so close to see what you see from across the garden?",
      "With so few points the bee's picture is like a photo with very few tiles. Two petals whose tubes are next to each other run together. Her eye parts points only if they are about one degree apart, and ours manages a sixtieth of that. So she has to come about sixty times closer to see the same detail: what you see from 6 metres, she sees from 10 centimetres. Why doesn't she just have more tubes? They would have to be thinner, and then light itself would blur the picture, as in a microscope. An eye of her kind with our sharpness would have to be at least a metre wide. So large simple patterns suit her better, such as lines that lead to the nectar. In compensation she sees very fast movements, and ultraviolet, which you can't see at all."),
  additional=None,
  toolkit=("Handling information", "Advertisements, newspapers and the net are full of large numbers. Three questions help. **What exactly has been measured?** “5000 times” is a size and not a quality. **Compared with what?** “Five times better” needs a second number. **Who says so, and what do they want from me?** A seller wants to sell. Then look for the number that is missing. For a microscope it is the resolution, for a phone's camera the size of its chip."),
  unit_set=dict(title="Unit 1 review: the living cell", intro="Mixed problems from the whole unit: how cells were found and how large they are, the parts of a cell, what passes through its membrane, how it divides, and how we look at it. Several need ideas from more than one lesson.",
    problems=[
      C(1, "unit", "A cell in a photo has a wall, but no nucleus. It is 2 µm long. What is it?", [("A plant cell, because it has a wall", "A plant cell would have a nucleus, and be much larger."), ("*A bacterium, because its DNA lies free", "Yes: wall, no nucleus, 1 to 10 µm."), ("A virus, because it is so small", "A virus has no wall, and is about 0.1 µm."), ("A red blood cell, because it has no nucleus", "It has no wall, and is 8 µm wide.")],
        ["Two clues: a wall, but no nucleus.", "Which kind of cell has no nucleus at all?", "A prokaryotic one.", "And 2 µm fits a bacterium."], "Wall, no nucleus, 2 µm: a bacterium.", topic="bio.cell-types"),
      N(1, "unit", "In a photo that is enlarged 2000 times a mitochondrion is 5 mm long. How long is it in life, in micrometres?", 2.5, "µm", "5000/2000",
        ["Real size = size in the picture ÷ magnification.", "5 mm = 5000 µm.", "$5000 \\div 2000$.", "2.5 µm."], "$5000 \\div 2000 = 2.5$ µm.", topic="bio.sizes"),
      O(2, "unit", "A cell in your stomach makes a protein and sends it out. Put the stations in order.", ["A copy of the plan leaves the nucleus", "A ribosome builds the protein", "The Golgi body packs it", "It leaves through the membrane"],
        ["Where is the plan kept?", "In the nucleus.", "Who reads it and builds?", "A ribosome. Then it is packed and sent off."], "Nucleus, ribosome, Golgi body, membrane.", topic="bio.cell-work"),
      C(2, "unit", "Onion skin lies under the microscope in strong salt solution. After ten minutes the membrane has come away from the wall. What do you do to make the cells full again?", [("Add a stain such as iodine", "It colours them, but they stay limp."), ("Add more salt to the drop", "Then even more water leaves."), ("*Rinse it with plain water", "Yes: now water moves back in by osmosis."), ("Warm the slide with a lamp", "The drop dries up, and the salt gets stronger.")],
        ["Which way has the water gone?", "Out of the cells, towards the salt.", "How do you turn it round?", "With less salt outside than inside: plain water."], "In plain water, water moves into the cells again by osmosis, and they fill up.", topic="bio.osmosis"),
      N(2, "unit", "A cell with 24 chromosomes divides by mitosis three times in a row. How many cells are there, and how many chromosomes do they have **together**? Give the number of chromosomes.", 192, "", "8*24",
        ["How many cells are there after three rounds?", "$2 \\times 2 \\times 2 = 8$.", "How many chromosomes has each one?", "24, because they are copied every time: $8 \\times 24 = 192$."], "8 cells with 24 each: 192.", topic="bio.mitosis"),
      S(2, "unit", "Arjun writes about how a seed of a mango tree came into being. The leaf cells have 40 chromosomes. Which line is wrong?", ["The egg cell was made by meiosis.", "It has 20 chromosomes.", "The male cell in the pollen has 40.", "The first cell of the seed has 40."], 2, "The male cell is made by meiosis as well, so it has 20. Then 20 + 20 = 40.",
        ["How many has an egg cell?", "20: half.", "And a male cell?", "20 as well, or the first cell of the seed would have 60."], "Line 3: the male cell has 20, too.", topic="bio.meiosis"),
      X(3, "unit", "You find a tiny green thing in pond water, 30 µm long. How would you find out whether it is alive, whether it is one cell, and whether it is a plant or an animal cell? Say which slide and light you would use, and what you would look for.",
        "I would make a temporary slide in pond water, without a stain, because most stains kill. I would use 400 times and phase contrast if there is one. If it moves by itself, feeds or divides, it is alive. If I see one membrane all round and one nucleus, it is a single cell, and 30 µm fits that. Then I look for a wall, a large vacuole and green chloroplasts: these speak for a plant cell. To find the nucleus I could stain a second slide afterwards. I would be careful, because some single cells, such as Euglena, have chloroplasts and no wall, so they don't fit into either group.",
        ["A temporary slide in pond water, without stain, for a living thing.", "Names a sign of life: moving, feeding, growing or dividing.", "One membrane and one nucleus mean one cell.", "Looks for a wall, chloroplasts or a large vacuole to tell plant from animal."],
        ["What must you not do, if it should stay alive?", "Stain or dry it.", "How do you see whether it is a single cell?", "One nucleus, one membrane. And for a plant: wall, chloroplasts, large vacuole."],
        "A wet slide without stain. Movement or division shows life, one nucleus one cell, and a wall with chloroplasts a plant cell.", topic="bio.cell-theory"),
      N(3, "unit", "With a 10× objective the view is 2 mm wide, and 25 cells fit across it. A single membrane of such a cell is 8 nm thick. How many times thicker is the cell than its membrane?", 10000, "", "2000/25*1000/8",
        ["How wide is one cell?", "$2000 \\div 25 = 80$ µm.", "Change it to nanometres: 80,000 nm.", "$80\\,000 \\div 8 = 10\\,000$."], "One cell is 80 µm = 80,000 nm wide, and $80\\,000 \\div 8 = 10\\,000$. That is why light shows the cell, but not the two layers of its membrane.", topic="bio.resolution")]))

set_topics(A2, {"o1": "bio.resolution", "o2": "bio.resolution", "o3": "bio.electron-microscope", "o4": "bio.electron-microscope"})
