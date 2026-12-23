"""Grade 9, A6 (week 21 of the main path): Springs and elastic energy (a new week, written in stage 4d to the deeper
standard). It has no older pack, so its id is the slot's code: g9-a6. Advanced Chapter 5 and IGCSE 1.5.1. It takes over
the springs that C9 (week 18) keeps in words: Hooke's law, the force–extension graph and its gradient, the energy
½kx² as the area under it, and energy passing from a spring to a moving or rising object. The Day 3 animation is the new
Stretching a spring model. IGCSE's limit of proportionality is the Additional section; Unit 6's mixed set ends the unit.
Uses g = 9.8 m/s²."""
from lib import *

def arrow(a, b, label=None, c=1, at=None, dx=None, dy=None, dash=False, side=None, w=None):
    d = dict(arrow=[a, b], c=c)
    if label: d["label"] = label
    if at: d["at"] = at
    if dx is not None: d["dx"] = dx
    if dy is not None: d["dy"] = dy
    if dash: d["dash"] = True
    if side: d["side"] = side
    if w: d["w"] = w
    return d

def text(t, at, c=None, anchor=None, size=None):
    d = dict(text=t, at=at)
    if c: d["c"] = c
    if anchor: d["anchor"] = anchor
    if size: d["size"] = size
    return d

def coil(x, top, bottom, n=7, r=0.32, c=4):
    """A hanging (or standing) spring drawn as a zigzag from (x, top) to (x, bottom)."""
    lead = 0.12 * (1 if top > bottom else -1)
    a, b = top - lead, bottom + lead
    pts = [[x, top], [x, round(a, 3)]]
    for i in range(2 * n): pts.append([round(x + (r if i % 2 else -r), 3), round(a + (b - a) * (i + 0.5) / (2 * n), 3)])
    return dict(line=pts + [[x, round(b, 3)], [x, bottom]], c=c, w=2)

LENGTH = "Twice the load makes a spring twice as long."
DOUBLE = "Stretching a spring twice as far stores twice the energy."
STIFF = "A stiffer spring always stores more energy."

def _three():
    items = [dict(line=[[-1.0, 0], [8.2, 0]], c=4, w=5)]
    for x, L, w in ((0, 2.0, None), (3.2, 2.9, "2 N"), (6.4, 3.8, "4 N")):
        items.append(coil(x, 0, -L))
        if w: items.append(dict(box=[x - 0.5, -L - 0.8, 1.0, 0.8], c=1, fill=True, label=w))
    items += [dict(line=[[-0.6, -2.0], [8.0, -2.0]], c=4, dash=True, w=1.5),
              arrow([4.1, -2.0], [4.1, -2.9], c=2, w=2), text("x", [4.45, -2.6], c=2),
              arrow([7.3, -2.0], [7.3, -3.8], c=2, w=2), text("2x", [7.75, -3.05], c=2),
              text("unstretched", [0, -2.55], c=4)]
    return DIAG([-1.4, -4.8, 8.6, 0.3], items,
                "Three identical springs hanging from a beam. The first has no load. The second carries 2 N and is stretched by x. The third carries 4 N and is stretched by 2x, twice as far.",
                caption="Twice the load, twice the extension. The extension is measured from the unstretched end.", w=330, h=185)

def _graph2():
    return PLOT((0, 0.4, "extension (m)", 0.1), (0, 20, "force (N)", 5),
                [dict(line=[[0, 0], [0.2, 20]], c=1), dict(line=[[0, 0], [0.4, 10]], c=2),
                 text("stiff: 100 N/m", [0.215, 17.6], c=1, anchor="start"), text("soft: 25 N/m", [0.27, 4.2], c=2, anchor="start")],
                "Force against extension for two springs. Both lines are straight and start at the origin. The stiff spring's line is steep, reaching 20 N at 0.2 m; the soft spring's reaches only 10 N at 0.4 m.",
                caption="A steeper line means a stiffer spring: the gradient is the spring constant.", w=320, h=200)

def _launcher():
    return DIAG([-1.6, -0.4, 8.0, 4.9], [
        dict(line=[[-1.2, 0], [7.4, 0]], c=4, w=4),
        coil(0, 1.0, 0, n=5), dict(circle=[0, 1.3, 0.28], c=1, fill=True), text("squashed", [0.6, 0.75], c=4, anchor="start"),
        coil(4.6, 2.0, 0, n=5), dict(circle=[4.6, 4.4, 0.28], c=1, fill=True), dict(line=[[4.6, 2.2], [4.6, 4.0]], c=4, dash=True, w=1.5),
        arrow([5.7, 1.3], [5.7, 4.4], c=2, w=2), text("height h", [5.95, 2.85], c=2, anchor="start"),
        dict(line=[[0.5, 1.3], [5.9, 1.3]], c=4, dash=True, w=1.2)],
        "On the left, a squashed spring with a ball resting on it. On the right, the spring has opened out and the ball has reached a height h above where it started.",
        caption="The energy stored in the squashed spring lifts the ball to a height h.", w=330, h=180)

A6 = pack2("A6", sim="spring", covers=["en.elastic", "dyn.hooke"], prereq=["en.work", "en.conservation"],
  outcomes=["I can use Hooke's law, $F = kx$, to find the force on a spring, its extension or its spring constant.",
            "I can plot and read a force–extension graph, and find the spring constant from its gradient.",
            "I can calculate the energy stored in a spring, $\\tfrac12 kx^2$, and explain why twice the stretch stores four times as much.",
            "I can use conservation of energy to find the speed or height a spring gives an object."],
  hook="A toy launcher fires a ball straight up when a squashed spring is let go. You squash the spring twice as far as before. Does the ball go twice as high?",
  reveal="No: about four times as high. Squashing the spring twice as far takes twice the force at the end, so the average force is doubled, and you push through twice the distance. That stores four times the energy, which lifts the ball four times as high.",
  core="A spring's **extension** is proportional to the force stretching it: $F = kx$, **Hooke's law**. The **spring constant** $k$, in N/m, tells you how stiff it is, and it is the gradient of the force–extension graph. The work done stretching the spring is stored as **elastic potential energy**, $E = \\tfrac12 kx^2$, the area under that graph. Double the stretch and you store four times the energy.",
  chapter=[
    SEC("Stretching a spring",
        "Hang a load on a spring and it stretches until the spring's upward pull equals the load. How much longer it gets is its **extension**: the stretched length minus the unstretched length. Add a second equal load and the spring stretches by the same amount again. It is the *extension* that doubles, not the whole length of the spring.",
        figure=_three()),
    SEC("Hooke's law",
        "Robert Hooke found this pattern in the 1600s: the extension of a spring is proportional to the force on it. **Hooke's law** says $F = kx$, where $x$ is the extension in metres and $k$ is the **spring constant** in newtons per metre. A spring with $k = 100$ N/m needs 100 N for each metre of stretch, or 1 N for each centimetre. A stiff spring has a big $k$: a car's suspension spring may have $k = 20\\,000$ N/m, and a soft toy spring less than 1 N/m. The law works for squashing as well as stretching, as long as you don't go too far."),
    SEC("The force–extension graph",
        "Plot the force against the extension and you get a straight line through the origin. Its gradient is force ÷ extension, which is the spring constant. The steeper the line, the stiffer the spring. This is how a **spring balance** works: because the stretch is proportional to the force, its scale has evenly spaced marks. Each extra newton moves the pointer on by the same distance.",
        figure=_graph2()),
    SEC("Energy in a stretched spring",
        "To stretch a spring you must do work. The force isn't steady, though: it starts at zero and grows to $kx$, so its average is $\\tfrac12 kx$. Work is average force × distance, so the energy stored is $E = \\tfrac12 kx \\times x = \\tfrac12 kx^2$. On the graph this is the area of the triangle under the line. Move the sliders and watch the triangle: double the extension and it becomes twice as wide *and* twice as tall, so its area, and the energy, is four times as big.",
        explore=EXPLORE([("k", "Spring constant", 20, 100, 10, 50, "N/m"), ("x", "Extension", 0.05, 0.2, 0.05, 0.1, "m")],
            PLOT((0, 0.25, "extension (m)", 0.05), (0, 24, "force (N)", 4), [
                dict(area=[[0, 0], ["=x", "=k*x"], ["=x", 0]], c=2),
                dict(line=[[0, 0], ["=min(0.24,23/k)", "=k*min(0.24,23/k)"]], c=1), dict(dot=["=x", "=k*x"], c=2)],
                "Force against extension: a straight line from the origin whose steepness follows the spring constant, with the triangle under it shaded up to the chosen extension.", w=330, h=200),
            readout=[("Force", "k*x", "N"), ("Energy stored", "0.5*k*x*x", "J")],
            title="Area under the line", text="Set the extension to 0.05 m, then 0.1 m, then 0.2 m, and compare the energies.")),
    SEC("Giving the energy back",
        "Let go, and the spring does work as it returns to its natural length. A squashed spring under a ball turns its elastic energy into the ball's kinetic energy, and then into gravitational potential energy as the ball rises. If nothing is lost, $\\tfrac12 kx^2 = \\tfrac12 mv^2$ gives the launch speed and $\\tfrac12 kx^2 = mgh$ gives the height, measured from where the ball started. A good steel spring gives back nearly all its energy. A rubber band gives back less: some of the energy warms the rubber. That is why a squash ball feels warm after a long rally.",
        figure=_launcher())],
  points=["Extension = stretched length − unstretched length.",
          "Hooke's law: $F = kx$. A stiffer spring has a bigger spring constant $k$, in N/m.",
          "On a force–extension graph, the gradient is $k$ and the area under the line is the energy stored.",
          "Elastic potential energy: $E = \\tfrac12 kx^2$. Twice the extension stores four times the energy.",
          "Letting go turns elastic energy into kinetic or gravitational potential energy."],
  eqs=[("F = kx", "Hooke's law: force = spring constant × extension."),
       ("E = \\tfrac12 kx^2 = \\tfrac12 Fx", "The energy stored in a stretched or squashed spring."),
       ("\\tfrac12 kx^2 = \\tfrac12 mv^2 = mgh", "Energy passed on to a launched object, if nothing is lost.")],
  mis=[(LENGTH, "Twice the load doubles the extension, not the length. A 10 cm spring that stretches by 3 cm becomes 13 cm, and with twice the load 16 cm, not 26 cm."),
       (DOUBLE, "The force also doubles, so the average force and the distance both double: four times the energy. $E = \\tfrac12 kx^2$."),
       (STIFF, "It depends on what is kept the same. Stretched the same distance, the stiffer spring stores more. Under the same load it stretches less, and stores less.")],
  worked=[
    WX("Finding the spring constant", "A spring is 12.0 cm long. With a 2.0 N load hanging on it, it is 17.0 cm long. What is its spring constant?",
       [STEP("plan", "Find the extension in metres, then use $k = F/x$."),
        STEP("draw", "Mark the extension from the unstretched end.", DIAG([-1.2, -4.6, 5.0, 0.3], [
            dict(line=[[-0.8, 0], [4.4, 0]], c=4, w=5), coil(0, 0, -2.2), coil(2.8, 0, -3.1), dict(box=[2.15, -3.9, 1.3, 0.8], c=1, fill=True, label="2.0 N"),
            dict(line=[[-0.5, -2.2], [4.2, -2.2]], c=4, dash=True, w=1.5), arrow([3.7, -2.2], [3.7, -3.1], c=2, w=2), text("x", [4.0, -2.8], c=2),
            text("12.0 cm", [0, -2.75], c=4), text("17.0 cm", [2.8, -4.4], c=4)],
            "Two springs side by side: 12.0 cm long with no load, and 17.0 cm long with a 2.0 N load. The extra length is marked x.", w=240, h=170)),
        STEP("choose", "$x = 17.0 - 12.0 = 5.0$ cm $= 0.050$ m."),
        STEP("solve", "$k = F/x = 2.0/0.050 = 40$ N/m."),
        STEP("check", "40 N/m means 0.4 N for each centimetre, and $0.4 \\times 5.0 = 2.0$ N. Correct.")],
       "40 N/m", slip="Dividing by the whole length, 0.17 m, instead of the extension."),
    WX("Energy in a bow", "A bow behaves like a spring with $k = 400$ N/m. An archer draws the string back 0.50 m. How big is the force at full draw, and how much energy is stored?",
       [STEP("plan", "Use $F = kx$ for the force and $E = \\tfrac12 kx^2$ for the energy."),
        STEP("solve", "$F = 400 \\times 0.50 = 200$ N."),
        STEP("solve", "$E = \\tfrac12 \\times 400 \\times 0.50^2 = 50$ J."),
        STEP("check", "The average force is 100 N, over 0.50 m: $100 \\times 0.50 = 50$ J. The same.")],
       "200 N; 50 J", slip="Forgetting to square the extension, or using the full force for the whole distance and getting 100 J."),
    WX("Launch speed", "A spring with $k = 400$ N/m is squashed by 5.0 cm behind a 50 g ball on a smooth, level table. How fast does the ball leave?",
       [STEP("plan", "All the elastic energy becomes kinetic energy. Work in metres and kilograms."),
        STEP("choose", "$E = \\tfrac12 kx^2 = \\tfrac12 \\times 400 \\times 0.050^2 = 0.50$ J."),
        STEP("choose", "$\\tfrac12 mv^2 = 0.50$, so $v^2 = 2 \\times 0.50/0.050 = 20$."),
        STEP("solve", "$v = \\sqrt{20} = 4.5$ m/s."),
        STEP("check", "About as fast as a jog: sensible for a toy launcher.")],
       "4.5 m/s", slip="Leaving 5.0 cm in centimetres, or 50 g in grams."),
    WX("How high?", "A spring with $k = 250$ N/m is squashed by 4.0 cm and fires a 20 g ball straight up. How high does the ball rise from where it started? Take $g = 9.8$ m/s² and ignore air resistance.",
       [STEP("plan", "Elastic energy becomes gravitational potential energy: $\\tfrac12 kx^2 = mgh$."),
        STEP("choose", "$E = \\tfrac12 \\times 250 \\times 0.040^2 = 0.20$ J."),
        STEP("choose", "The ball's weight is $mg = 0.020 \\times 9.8 = 0.196$ N."),
        STEP("solve", "$h = 0.20/0.196 = 1.0$ m."),
        STEP("check", "J ÷ N = m, so the unit is right.")],
       "1.0 m",
       your_turn=(3, N(2, "o4", "Finish the calculation: how high does the ball rise?", 1.02, "m", "0.2/0.196",
           ["All 0.20 J becomes $mgh$.", "$mg = 0.196$ N, so $0.196 \\times h = 0.20$.", "$h = 0.20/0.196$.", "1.0 m."],
           "$h = 0.20/0.196 = 1.0$ m.")))],
  problems=[
    # ---- Day 1: extension and Hooke's law ----
    D(1, N(1, "o1", "A spring is 8.0 cm long. With a load hanging on it, it is 11.5 cm long. What is its extension?", 3.5, "cm", "11.5-8.0",
      ["Extension is the extra length.", "Stretched length minus unstretched length.", "$11.5 - 8.0$.", "3.5 cm."],
      "$11.5 - 8.0 = 3.5$ cm.")),
    D(1, N(1, "o1", "A spring has a spring constant of 50 N/m. What force stretches it by 0.12 m?", 6, "N", "50*0.12",
      ["Use Hooke's law: $F = kx$.", "$50 \\times 0.12$.", "6.0.", "6.0 N."],
      "$F = 50 \\times 0.12 = 6.0$ N.")),
    D(1, N(1, "o1", "How far does a 30 N force stretch a spring with $k = 200$ N/m?", 0.15, "m", "30/200",
      ["Rearrange $F = kx$ to find $x$.", "$x = F/k$.", "$30/200$.", "0.15 m."],
      "$x = 30/200 = 0.15$ m.")),
    D(1, C(2, "o1", "A spring is 10 cm long. A 2 N load makes it 14 cm long. How long will it be with a 4 N load? Hooke's law still holds.",
      [("18 cm", "Yes: the extension doubles from 4 cm to 8 cm."), ("28 cm", "That doubles the whole length. Only the extension doubles.", LENGTH),
       ("20 cm", "That doubles the unstretched length."), ("16 cm", "That adds 2 cm for the extra 2 N, but 2 N stretches it 4 cm.")],
      ["What is the extension with 2 N?", "$14 - 10 = 4$ cm.", "Twice the load gives twice the extension: 8 cm.", "$10 + 8 = 18$ cm."],
      "The extension doubles to 8 cm, so the length is 18 cm.")),
    D(1, S(2, "o1", "Meera works out a spring's constant. It is 0.20 m long, and a 6.0 N load makes it 0.25 m long. Which line is wrong?",
      ["The load is 6.0 N.", "The spring is 0.25 m long with the load on.", "So $k = 6.0/0.25$.", "$k = 24$ N/m."], 2,
      "Line 3 divides by the length. It should divide by the extension, 0.05 m: $k = 6.0/0.05 = 120$ N/m.",
      ["What does $x$ stand for in $F = kx$?", "The extension, not the length.", "The extension is $0.25 - 0.20 = 0.05$ m.", "Line 3: $k = 6.0/0.05 = 120$ N/m."],
      "Line 3: use the extension, 0.05 m, which gives $k = 120$ N/m.")),
    D(1, K(1, "o2", "A spring obeys Hooke's law. Which graph shows how the force depends on the extension?", "force (up) against extension (across)",
      ["through-origin", "rising-curve-up", "rising-curve-down", "flat"], "through-origin", "Correct. The force is proportional to the extension: a straight line through the origin.",
      {"rising-curve-up": "That would mean the spring gets stiffer as it stretches.", "rising-curve-down": "That would mean the spring gets easier to stretch as it goes.", "flat": "A flat line would mean the same force at every extension."},
      ["What does Hooke's law say?", "$F = kx$: twice the extension, twice the force.", "What does a proportional graph look like?", "A straight line through the origin."],
      "$F = kx$: a straight line through the origin.")),
    D(1, N(3, "o1", "A spring is 13 cm long with a 3.0 N load and 21 cm long with a 7.0 N load. How long is it with no load?", 7, "cm", "13-3*(21-13)/(7-3)",
      ["How much does the extra 4.0 N stretch it?", "$21 - 13 = 8$ cm, so 2 cm for each newton.", "3.0 N stretches it by 6 cm.", "$13 - 6 = 7$ cm."],
      "2 cm per newton, so 3.0 N gives 6 cm of extension: unstretched, $13 - 6 = 7$ cm."), ch=True),
    # ---- Day 2: the graph, and the energy stored ----
    D(2, N(2, "o2", "The graph shows the force on a spring against its extension. What is the spring constant?", 40, "N/m", "8/0.2",
      ["The spring constant is the gradient.", "Pick a point far along the line, such as (0.20 m, 8.0 N).", "$k = 8.0/0.20$.", "40 N/m."],
      "Gradient $= 8.0/0.20 = 40$ N/m."),
      figure=PLOT((0, 0.25, "extension (m)", 0.05), (0, 10, "force (N)", 2), [dict(line=[[0, 0], [0.25, 10]], c=1), dict(points=[[0.05, 2], [0.1, 4], [0.15, 6], [0.2, 8]], c=1)],
                  "Force against extension: a straight line from the origin through (0.05, 2), (0.10, 4), (0.15, 6) and (0.20, 8).", w=310, h=190)),
    D(2, N(1, "o3", "A spring with $k = 100$ N/m is stretched by 0.20 m. How much energy does it store?", 2, "J", "0.5*100*0.2^2",
      ["Use $E = \\tfrac12 kx^2$.", "$x^2 = 0.20^2 = 0.040$.", "$\\tfrac12 \\times 100 \\times 0.040$.", "2.0 J."],
      "$E = \\tfrac12 \\times 100 \\times 0.20^2 = 2.0$ J.")),
    D(2, C(2, "o3", "A spring stretched by 3 cm stores 0.10 J. How much does it store when stretched by 6 cm?",
      [("0.40 J", "Yes: twice the extension stores $2^2 = 4$ times the energy."), ("0.20 J", "The force doubles as well as the distance, so the energy more than doubles.", DOUBLE),
       ("0.10 J", "Stretching it further takes more work, so more is stored."), ("0.80 J", "That is eight times: the energy goes with $x^2$, not $x^3$.")],
      ["Which part of $\\tfrac12 kx^2$ has changed?", "$x$ has doubled.", "So $x^2$ is four times as big.", "$4 \\times 0.10 = 0.40$ J."],
      "Twice the extension, four times the energy: 0.40 J.")),
    D(2, C(2, "o3", "A stiff spring and a soft spring are both stretched by 5 cm. Which stores more energy?",
      [("The stiff spring: it needs a bigger force over the same distance", "Yes: in $\\tfrac12 kx^2$, $x$ is the same and $k$ is bigger."),
       ("The soft spring: it stretches more easily, so it takes in more energy", "Easier to stretch means less work for the same distance."),
       ("They store the same, because both are stretched by the same distance", "The force matters too, and the stiff spring's is bigger."),
       ("Neither stores any until it is let go", "The work done stretching a spring is stored at once.")],
      ["What is the same for both springs?", "The extension, 5 cm.", "What is different in $\\tfrac12 kx^2$?", "$k$ is bigger for the stiff spring, so it stores more."],
      "The stiff spring: the same $x$ but a bigger $k$.")),
    D(2, N(2, "o3", "A 12 N load hangs on a spring with $k = 300$ N/m. How much energy does the spring store?", 0.24, "J", "0.5*300*(12/300)^2",
      ["First find the extension: $x = F/k$.", "$x = 12/300 = 0.040$ m.", "$E = \\tfrac12 kx^2 = \\tfrac12 \\times 300 \\times 0.040^2$.", "0.24 J."],
      "$x = 0.040$ m, so $E = \\tfrac12 \\times 300 \\times 0.040^2 = 0.24$ J.")),
    D(2, X(3, "o3", "A spring is stretched slowly until the force on it is $F$ and its extension is $x$. Explain why the energy stored is $\\tfrac12 Fx$ and not $Fx$.",
      "Work is force × distance, but the force on a spring isn't steady. It starts at zero and grows in proportion to the extension until it reaches $F$. So the average force over the whole stretch is half the final force, $\\tfrac12 F$, and the work done is $\\tfrac12 F \\times x$. On a force–extension graph this is the area of the triangle under the line, which is half the rectangle $F \\times x$.",
      ["Says the force starts at zero and grows as the spring stretches.", "Says the average force is half the final force.", "Says work = average force × distance, giving ½Fx.", "Links it to the triangle's area under the graph."],
      ["Is the force the same all the way through the stretch?", "What is it at the start, and at the end?", "So what is its average?", "Work = average force × distance: $\\tfrac12 F \\times x$."],
      "The force grows from 0 to $F$, so its average is $\\tfrac12 F$, and the work done is $\\tfrac12 Fx$: the triangle under the line.")),
    D(2, N(3, "o3", "A spring with $k = 60$ N/m is already stretched by 10 cm. How much more work must you do to stretch it to 20 cm?", 0.9, "J", "0.5*60*(0.2^2-0.1^2)",
      ["Find the energy at each extension, then subtract.", "At 0.10 m: $\\tfrac12 \\times 60 \\times 0.010 = 0.30$ J.", "At 0.20 m: $\\tfrac12 \\times 60 \\times 0.040 = 1.20$ J.", "$1.20 - 0.30 = 0.90$ J."],
      "$1.20 - 0.30 = 0.90$ J: the second 10 cm takes three times the work of the first."), ch=True),
    # ---- Day 3: the model, and launching things ----
    MODEL(N(1, "o1", "In the model, set the load to 6 N and the spring constant to 30 N/m. What extension does it show, in centimetres? Check it with Hooke's law.", 20, "cm", "100*6/30",
      ["Read the extension from the first pill.", "Hooke's law: $x = F/k$.", "$6/30 = 0.20$ m.", "20 cm, as the model shows."],
      "$x = 6/30 = 0.20$ m $= 20$ cm.")),
    MODEL(N(2, "o3", "Set the spring constant to 50 N/m. Read the energy stored with a 5 N load, then with a 10 N load. How many times bigger is the second?", 4, "", "(10^2)/(5^2)",
      ["Read the orange pill for each load.", "5 N gives 0.25 J; 10 N gives 1.00 J.", "$1.00/0.25$.", "4 times."],
      "0.25 J and 1.00 J: twice the load stretches it twice as far and stores four times the energy.")),
    D(3, N(1, "o4", "A squashed spring stores 0.49 J. It fires a 0.10 kg ball straight up. How high does the ball rise from where it started? Take $g = 9.8$ m/s² and ignore air resistance.", 0.5, "m", "0.49/(0.1*9.8)",
      ["All the elastic energy becomes $mgh$.", "$mg = 0.10 \\times 9.8 = 0.98$ N.", "$h = 0.49/0.98$.", "0.50 m."],
      "$h = 0.49/0.98 = 0.50$ m.")),
    D(3, N(2, "o4", "A spring stores 0.80 J and fires a 0.10 kg ball along a smooth, level table. How fast does the ball leave the spring?", 4, "m/s", "sqrt(2*0.8/0.1)",
      ["The elastic energy becomes kinetic energy: $\\tfrac12 mv^2 = 0.80$.", "$v^2 = 2 \\times 0.80/0.10 = 16$.", "Take the square root.", "4.0 m/s."],
      "$v^2 = 1.6/0.10 = 16$, so $v = 4.0$ m/s.")),
    D(3, C(3, "o4", "You squash a launcher's spring twice as far and fire the same ball along a smooth, level table. What happens to its launch speed?",
      [("It doubles", "Yes: four times the energy, and energy goes with $v^2$, so twice the speed."), ("It becomes four times as big", "The energy is four times as big; the speed isn't."),
       ("It stays the same", "More energy is stored, so the ball leaves faster."), ("It becomes 1.4 times as big", "That would need only twice the energy.", DOUBLE)],
      ["How much more energy is stored?", "Four times as much.", "Kinetic energy is $\\tfrac12 mv^2$. What must happen to $v^2$?", "It is four times as big, so $v$ doubles."],
      "Four times the energy means four times $v^2$: twice the speed.")),
    D(3, X(2, "o4", "A spring-launched ball never rises quite as high as $\\tfrac12 kx^2 = mgh$ predicts. Explain why, and say where the missing energy goes.",
      "The equation assumes that all the elastic energy ends up as the ball's gravitational potential energy. In fact some is shared out on the way: air resistance does work on the ball and warms the air, the spring itself is left moving and vibrating, and friction in the launcher makes a little heat and sound. Energy is still conserved, but less of it is left for height.",
      ["Says the equation assumes no energy is lost.", "Names air resistance or friction.", "Says some energy ends up warming the air, spring or launcher, or in the moving spring.", "Says energy is conserved overall."],
      ["What does the equation assume?", "Name a force that acts on the ball as it rises.", "Is the spring perfectly still after the launch?", "Where does that energy end up?"],
      "Some of the energy warms the air and the launcher or stays in the vibrating spring, so less is left for height.")),
    D(3, N(3, "o4", "A 0.50 kg trolley moving at 2.0 m/s runs into a spring buffer with $k = 800$ N/m on a smooth, level track. How far is the spring squashed when the trolley stops?", 0.05, "m", "sqrt(0.5*2^2/800)",
      ["The trolley's kinetic energy becomes elastic energy.", "$\\tfrac12 \\times 0.50 \\times 2.0^2 = 1.0$ J.", "$\\tfrac12 \\times 800 \\times x^2 = 1.0$, so $x^2 = 0.0025$.", "$x = 0.050$ m."],
      "$\\tfrac12 kx^2 = 1.0$ J gives $x^2 = 0.0025$, so $x = 0.050$ m, or 5.0 cm."), ch=True),
    # ---- Day 4: measuring a spring ----
    D(4, DATA(2, "o2", "Use your own table: plot the load (up) against the extension (across), and find the gradient of the best straight line through the origin, in N/cm. Multiply it by 100 to get the spring constant in N/m.", "slope0", 1, 0, 0.25, "N/cm",
      ["Plot load on the vertical axis and extension on the horizontal axis.", "Draw the best straight line through the origin, or use the data notebook's proportional fit.", "Gradient = load ÷ extension, from a point far along the line.", "The gradient is {value} N/cm."],
      "From the data, the gradient is {value} N/cm. Multiply by 100 to get the spring constant in N/m.", tol=0.05)),
    TOOL(C(1, "o2", "You read the pointer of a stretched spring against a ruler. How do you get the best reading?",
      [("Have your eye level with the pointer, and the ruler close behind it", "Yes: looking straight across avoids parallax error."),
       ("Look down on it from above, so you can see the whole scale", "Looking at an angle shifts the reading: parallax."),
       ("Read it as quickly as you can, while the load is still bouncing", "Wait until it is still."),
       ("Hold the ruler as far behind the spring as you can", "The further back the ruler, the bigger the parallax error.")],
      ["What happens to the reading if you move your head up and down?", "The pointer seems to move against the scale.", "This is parallax error.", "So look straight across, with the ruler close to the pointer."],
      "Eye level with the pointer and the ruler close behind it, so there is no parallax.")),
    D(4, M("A student hung loads on a spring and measured its length each time.",
      [N(2, "o2", "What is the spring constant?", 50, "N/m", "4/(0.20-0.12)",
         ["Choose two rows far apart, such as 0 N and 4.0 N.", "The extension at 4.0 N is $20.0 - 12.0 = 8.0$ cm $= 0.080$ m.", "$k = 4.0/0.080$.", "50 N/m."],
         "$k = 4.0/0.080 = 50$ N/m."),
       C(2, "o2", "She plots the *length* against the load instead of the extension. What does the graph look like?",
         [("A straight line that starts at 12.0 cm", "Yes: with no load the length is 12.0 cm, not zero."),
          ("A straight line through the origin", "With no load the spring still has a length.", LENGTH),
          ("A curve that gets steeper", "Each newton adds the same 2.0 cm, so it is straight."),
          ("A flat line at 12.0 cm", "The length grows as the load grows.")],
         ["How long is the spring with no load?", "12.0 cm.", "Does each newton add the same length?", "Yes, 2.0 cm: a straight line starting at 12.0 cm."],
         "A straight line that cuts the length axis at 12.0 cm, the unstretched length.")],
      table=TABLE([("Load", "N"), ("Length", "cm")], [[0, 12.0], [1.0, 14.0], [2.0, 16.0], [3.0, 18.0], [4.0, 20.0]]))),
    D(4, N(3, "o3", "Use the shaded area to find the energy stored when this spring is stretched by 0.15 m.", 0.45, "J", "0.5*0.15*6",
      ["The energy is the area under the line.", "It is a triangle: ½ × base × height.", "$\\tfrac12 \\times 0.15 \\times 6.0$.", "0.45 J."],
      "Area $= \\tfrac12 \\times 0.15 \\times 6.0 = 0.45$ J."),
      figure=PLOT((0, 0.2, "extension (m)", 0.05), (0, 8, "force (N)", 2), [dict(area=[[0, 0], [0.15, 6], [0.15, 0]], c=2), dict(line=[[0, 0], [0.2, 8]], c=1), dict(dot=[0.15, 6], c=2)],
                  "Force against extension: a straight line from the origin to (0.20, 8). The triangle under it is shaded as far as 0.15 m, where the force is 6 N.", w=310, h=190)),
    D(4, E(2, "o1", "Estimate the spring constant of the spring in a click pen. You press with about 5 N, and it is squashed by roughly 1 cm.", 500, "N/m", 3,
      ["Use $k = F/x$, with $x$ in metres.", "1 cm = 0.01 m.", "$5/0.01$.", "About 500 N/m."],
      "$k \\approx 5/0.01 = 500$ N/m.")),
    D(4, O(2, "o1", "Put these springs in order of extension, smallest first.",
      ["2 N on a 100 N/m spring", "3 N on a 50 N/m spring", "4 N on a 40 N/m spring", "5 N on a 25 N/m spring"],
      ["Use $x = F/k$ for each.", "$2/100 = 0.02$ m and $3/50 = 0.06$ m.", "$4/40 = 0.10$ m and $5/25 = 0.20$ m.", "They are in order: 2, 6, 10 and 20 cm."],
      "The extensions are 2 cm, 6 cm, 10 cm and 20 cm.")),
    D(4, N(3, "o1", "Two identical springs, each with $k = 50$ N/m, are joined end to end, and a 10 N load hangs from the lower one. How far does the load move down in total? Ignore the springs' own weight.", 0.4, "m", "2*10/50",
      ["What force does each spring feel?", "The load pulls on the lower spring with 10 N, and that pulls on the upper one with 10 N.", "Each stretches by $10/50 = 0.20$ m.", "Together, 0.40 m: the pair is half as stiff as one spring."],
      "Each spring carries the full 10 N and stretches 0.20 m, so the load moves down 0.40 m."), ch=True)],
  exit=[
    N(2, "o1", "A spring is 15.0 cm long. A 4.5 N load makes it 18.0 cm long. What is its spring constant?", 150, "N/m", "4.5/0.03",
      ["Find the extension first.", "$18.0 - 15.0 = 3.0$ cm $= 0.030$ m.", "$k = 4.5/0.030$.", "150 N/m."],
      "$k = 4.5/0.030 = 150$ N/m."),
    C(1, "o2", "On a force–extension graph, spring A's line is steeper than spring B's. What does that tell you?",
      [("A is stiffer: it has the bigger spring constant", "Yes: the gradient is the spring constant."), ("A is softer: it stretches further for each newton", "A steep line means a big force for a small extension."),
       ("A is longer than B when neither is loaded", "The graph shows extension, not length.", LENGTH), ("A has been stretched further than B has", "Steepness is about force for each metre, not how far it went.")],
      ["What is the gradient of a force–extension graph?", "Force ÷ extension: the spring constant.", "A steeper line has a bigger gradient.", "So A has the bigger $k$: it is stiffer."],
      "The gradient is the spring constant, so A is stiffer."),
    N(1, "o3", "A spring with $k = 80$ N/m is stretched by 0.10 m. How much energy does it store?", 0.4, "J", "0.5*80*0.1^2",
      ["Use $E = \\tfrac12 kx^2$.", "$0.10^2 = 0.010$.", "$\\tfrac12 \\times 80 \\times 0.010$.", "0.40 J."],
      "$E = \\tfrac12 \\times 80 \\times 0.010 = 0.40$ J."),
    N(2, "o4", "A spring with $k = 200$ N/m is squashed by 0.10 m and fires a 0.50 kg trolley along a smooth, level track. How fast does the trolley leave?", 2, "m/s", "sqrt(200*0.1^2/0.5)",
      ["Find the energy stored: $\\tfrac12 kx^2$.", "$\\tfrac12 \\times 200 \\times 0.010 = 1.0$ J.", "$\\tfrac12 \\times 0.50 \\times v^2 = 1.0$, so $v^2 = 4.0$.", "2.0 m/s."],
      "1.0 J of elastic energy becomes kinetic energy: $v^2 = 4.0$, so $v = 2.0$ m/s.")],
  prediction=PRED("k",
    "The same 8 N load hangs on the spring each time. You will swap a soft spring, 20 N/m, for a stiffer one, 80 N/m.",
    "The stiffer spring stretches only a quarter as far under the same load: 10 cm instead of 40 cm. The final force is 8 N both times, so the energy, ½ × force × extension, is a quarter as big: 0.40 J instead of 1.60 J.",
    look="A load is lowered gently onto a hanging spring. The graph draws the spring's pull against its extension, and the shaded area under the line is the energy stored.",
    output="energy", frm=20, to=80,
    caption="Under the same load, a stiffer spring stretches less and stores less energy."),
  inv=INV("How does the extension of a spring depend on the load?",
          "Load (N): add equal masses one at a time, from 1.0 N to 6.0 N", "Extension (cm): the stretched length minus the unstretched length",
          ["The same spring all the way through", "The ruler upright and kept in the same place", "Loads small enough that the spring goes back to its first length"],
          ["Hang a spring from a stand, clamped to the table, with a ruler upright close behind it.", "Read the position of the spring's lower end with no load. Look straight across at it.",
           "Hang a 1.0 N load (100 g). Wait until it is still, and read the position again.", "Add 1.0 N at a time up to 6.0 N, working out the extension each time.",
           "Take the loads off one at a time and check that the readings repeat."],
          "Wear eye protection, because a stretched spring can fly off its hook. Keep your feet clear of the loads. No lab spring? Use a soft spring from a hardware shop, with coins or a bag of water you have weighed.",
          [("Load", "N"), ("Extension", "cm")],
          "Plot the load against the extension. A straight line through the origin shows Hooke's law, and its gradient is the spring constant. Did the spring go back to its first length when you took the loads off?"),
  sample=[[1.0, 4.1], [2.0, 7.9], [3.0, 12.1], [4.0, 15.9], [5.0, 20.1], [6.0, 24.0]],
  vocab=[("Extension", "How much longer a spring is than when unstretched."),
         ("Hooke's law", "The extension of a spring is proportional to the force on it, up to a limit."),
         ("Spring constant", "The force needed for each metre of extension, in N/m; bigger for a stiffer spring."),
         ("Elastic potential energy", "Energy stored in a stretched or squashed object."),
         ("Proportional", "Growing in step: double one and the other doubles. Its graph is a straight line through the origin."),
         ("Limit of proportionality", "The point on a load–extension graph where the straight line ends.")],
  judge=J("A 12 cm spring stretches to 15 cm with a 2 N load. Two students predict its length with 4 N.",
          "Asha: “Twice the load makes it twice as long as it is now, so it will be 30 cm.”",
          "Ben: “It stretched 3 cm for the first 2 N, so it stretches another 3 cm for the next 2 N. It will be 18 cm.”",
          "b", "Ben is right. Hooke's law is about the extension: 3 cm with 2 N, so 6 cm with 4 N, and $12 + 6 = 18$ cm.", LENGTH),
  puzzle=("A spring has a spring constant of 40 N/m. You cut it into two equal halves. What is the spring constant of each half?",
          "80 N/m: twice as stiff. Hang 4 N on the whole spring and it stretches 10 cm. Every part of the spring feels the same 4 N, so each half stretches by 5 cm. A half on its own therefore stretches 5 cm for 4 N, and $k = 4/0.05 = 80$ N/m. A shorter spring has fewer coils to share the stretching."),
  toolkit=("Reading instruments", "Put the ruler close behind the spring and look straight across at the pointer, so there is no parallax error. Always read the same part of the spring, wait until it is still, and read to the nearest half division if you can. Write down the reading with no load: every extension is measured from it."),
  additional=[ADD("The limit of proportionality", "IGCSE 1.5.1",
    "Keep loading a spring and Hooke's law eventually fails. On a load–extension graph the line is straight at first, then bends: each extra newton now stretches the spring more than the one before. The point where the straight part ends is the **limit of proportionality**. Up to it, $F = kx$ holds; beyond it, it does not. To find it in a table, look at how much the extension grows for each equal step of load. While the steps are equal the spring is still in the straight part; the limit lies where they start to grow.",
    figure=PLOT((0, 12, "extension (cm)", 2), (0, 10, "load (N)", 2),
                [dict(line=[[0, 0], [6, 7.2], [7, 8.0], [8.5, 8.7], [10.2, 9.1], [11.6, 9.3]], c=1), dict(dot=[6, 7.2], c=2),
                 text("limit of proportionality", [6.2, 6.1], c=2, anchor="start"), text("straight: F = kx", [3.6, 2.6], c=1, anchor="start")],
                "Load against extension. The graph is a straight line from the origin to a marked point, the limit of proportionality at about 6 cm and 7 N, and then bends over towards the extension axis.",
                caption="Beyond the limit, each extra newton stretches the spring further than the last.", w=320, h=200),
    problems=[
      N(2, "o2", "Loads of 0, 2, 4, 6, 8 and 10 N give extensions of 0, 1.5, 3.0, 4.5, 6.4 and 9.0 cm. What is the biggest load in the table for which Hooke's law still holds?", 6, "N", "6",
        ["Work out how much the extension grows for each 2 N.", "1.5, 1.5, 1.5, then 1.9, then 2.6 cm.", "The steps are equal up to 6 N.", "6 N: the limit lies between 6 N and 8 N."],
        "The steps are 1.5 cm up to 6 N, then grow. The limit of proportionality lies between 6 N and 8 N."),
      C(1, "o2", "What happens to a spring's load–extension graph beyond the limit of proportionality?",
        [("It curves: each extra newton stretches the spring more", "Yes: the extension is no longer proportional to the load."),
         ("It stays straight, but starts to slope the other way", "Adding load never makes the spring shorter."),
         ("It stops, because the spring has always snapped by then", "The spring can stretch well beyond the limit before it breaks."),
         ("It becomes a straight line through the origin", "That is the part below the limit.")],
        ["Is the extension still proportional to the load?", "No.", "Does each newton stretch the spring more or less than before?", "More, so the line bends."],
        "It curves, because each extra newton stretches the spring more than the last.")])],
  unit_set=dict(title="Unit 6 review: work, energy and power", intro="Mixed problems from the unit: work, kinetic and potential energy, conservation, power, and springs. Several need ideas from more than one week. Take g = 9.8 m/s².",
    problems=[
      N(1, "unit", "You drag a suitcase 40 m across an airport with a horizontal pull of 25 N. How much work do you do?", 1000, "J", "25*40",
        ["Work = force × distance along the force.", "$25 \\times 40$.", "1000.", "1000 J."],
        "$W = 25 \\times 40 = 1000$ J.", topic="en.work"),
      N(2, "unit", "A 1200 kg car is moving at 20 m/s when its brakes apply a steady 6000 N. How far does it travel before it stops?", 40, "m", "0.5*1200*20^2/6000",
        ["The brakes must do work equal to the car's kinetic energy.", "$\\tfrac12 \\times 1200 \\times 20^2 = 240\\,000$ J.", "$6000 \\times d = 240\\,000$.", "40 m."],
        "$d = 240\\,000/6000 = 40$ m.", topic="en.kinetic"),
      N(2, "unit", "A 50 kg student runs up stairs 3.0 m high in 4.2 s. What is her useful power?", 350, "W", "50*9.8*3/4.2",
        ["Work against gravity: $mgh$.", "$50 \\times 9.8 \\times 3.0 = 1470$ J.", "Power = work ÷ time: $1470/4.2$.", "350 W."],
        "$P = 1470/4.2 = 350$ W.", topic="en.power"),
      C(2, "unit", "A ball falls from rest from a height $h$. When it is a quarter of the way down, how do its energies compare? Ignore air resistance.",
        [("Its potential energy is three times its kinetic energy", "Yes: it has lost a quarter of its potential energy, and that quarter is now kinetic."),
         ("Its kinetic energy is three times its potential energy", "That is true three quarters of the way down."),
         ("Its kinetic energy and its potential energy are equal", "That happens half-way down."),
         ("Its kinetic energy is still zero, because it has only just started", "It gains kinetic energy from the moment it starts to fall.")],
        ["What fraction of the potential energy has it lost?", "A quarter.", "Where has it gone?", "Into kinetic energy: ¼ kinetic, ¾ potential."],
        "¾ of the energy is still potential and ¼ is kinetic.", topic="en.conservation"),
      N(2, "unit", "An electric winch uses 500 J of electrical energy to lift a 4.0 kg load by 10 m. How efficient is it, as a percentage?", 78.4, "%", "100*4*9.8*10/500",
        ["Useful work: $mgh$.", "$4.0 \\times 9.8 \\times 10 = 392$ J.", "Efficiency $= 392/500$.", "78%."],
        "$392/500 = 78\\%$.", topic="en.efficiency"),
      N(3, "unit", "A spring with $k = 500$ N/m is squashed by 0.080 m and fires a 0.10 kg ball straight up. The ball rises only 1.2 m. How much energy went to heating the air, the ball and the launcher?", 0.424, "J", "0.5*500*0.08^2-0.1*9.8*1.2",
        ["Energy stored: $\\tfrac12 \\times 500 \\times 0.080^2 = 1.60$ J.", "Energy at the top: $0.10 \\times 9.8 \\times 1.2 = 1.18$ J.", "Subtract.", "0.42 J."],
        "$1.60 - 1.18 = 0.42$ J.", topic="en.elastic"),
      X(3, "unit", "A bungee jumper steps off a bridge, falls, is slowed by the stretching cord, and stops for a moment at the lowest point. Describe the energy changes from the bridge to the lowest point, and explain why she doesn't bounce back to the bridge.",
        "On the bridge she has gravitational potential energy. As she falls freely it becomes kinetic energy. Once the cord starts to stretch, both her kinetic energy and the potential energy she is still losing go into the cord's elastic store. At the lowest point her kinetic energy is zero, and almost all the energy she has lost is elastic. On the way back up the cord gives it back, but not all of it: the rubber warms up and air resistance warms the air, so she has too little energy left to reach the bridge.",
        ["Potential energy becomes kinetic energy as she falls.", "The stretching cord gains elastic energy.", "At the lowest point her kinetic energy is zero and the cord holds the energy.", "Some energy warms the rubber and the air, so she can't get back to the same height."],
        ["Which store empties as she falls?", "Which store fills once the cord stretches?", "What is her speed at the lowest point?", "Does the cord give back all the energy?"],
        "Potential → kinetic → elastic; some energy warms the cord and the air, so she doesn't return to the bridge.", topic="en.conservation")]))

# Mastery: o1 and o2 (Hooke's law and its graph) count towards springs; o3 and o4 towards elastic energy (the default).
def _topic(pr):
    if pr.get("type") == "multi":
        for q in pr["parts"]: _topic(q)
    elif pr.get("outcome") in ("o1", "o2"): pr["_topic"] = "dyn.hooke"
for _pr in A6["problems"] + A6["exit"] + [w["_turn"][1] for w in A6["workedExamples"] if w.get("_turn")] + [q for a in A6["additional"] for q in a.get("problems", [])]: _topic(_pr)
