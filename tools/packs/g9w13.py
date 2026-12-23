"""Grade 9, A4 (week 14 of the main path): Gravitation, mass and weight (version 2, the deeper week standard). First written
as weeks 13 (the law of gravitation) and 14 (weight and free fall); stage 4d joined them for CBSE Science Advanced Chapter 3
and IGCSE 1.3: the law of gravitation, the inverse-square law, field strength g = GM/r^2, and mass against weight. Free fall
goes to A5. The review's fixes: no problem copies a worked example, the exit check doesn't repeat a problem's answer, and
every outcome is tested. Fields, spring balances and beam balances are the Additional section (IGCSE 1.3; ICSE 9)."""
from lib import *
import math

GC = "Take $G = 6.67 \\times 10^{-11}$ N m²/kg²."
g98 = "Take g = 9.8 N/kg."

def arrow(a, b, label=None, c=1, at=None, dx=None, dy=None, w=None, dash=False):
    d = dict(arrow=[a, b], c=c)
    for k, v in dict(w=w, label=label, at=at, dx=dx, dy=dy).items():
        if v is not None: d[k] = v
    if dash: d["dash"] = True
    return d

def text(t, at, c=None, anchor=None, size=None):
    d = dict(text=t, at=at)
    if c: d["c"] = c
    if anchor: d["anchor"] = anchor
    if size: d["size"] = size
    return d

def _field():
    items = [dict(circle=[0, 0, 1], c=1, fill=True)]
    for k in range(8):
        a = math.pi * k / 4
        items.append(arrow([round(2.9 * math.cos(a), 3), round(2.9 * math.sin(a), 3)], [round(1.12 * math.cos(a), 3), round(1.12 * math.sin(a), 3)], c=2, w=2))
    items.append(text("Earth", [0, -0.1], c=1))
    return DIAG([-4.6, -3.1, 4.6, 3.1], items,
                "Earth drawn as a circle with eight straight arrows around it, all pointing in towards its centre. The arrows are close together near the surface and further apart away from it.",
                caption="Earth's gravitational field: every arrow points to the centre, and they spread out as the field weakens.", w=300, h=200)

def _gcurve():
    return PLOT((1, 4, "distance from Earth's centre (Earth radii)", 1), (0, 10, "g (N/kg)", 2),
                [dict(curve="9.8/(x*x)", c=1)],
                "A curve of g against distance from Earth's centre. It falls steeply from 9.8 N/kg at 1 Earth radius to about 2.5 N/kg at 2 Earth radii and about 1.1 N/kg at 3.",
                caption="Field strength g at different distances from Earth's centre.", w=320, h=200)

NO_G = "There is no gravity in space."
HALF = "Doubling the distance halves the gravitational force."
SAME = "Mass and weight are the same thing."

W13 = pack2(13, sim="gravity", covers=["grav.law", "grav.field"], prereq=["dyn.newton2", "math.sci-notation"],
  outcomes=["I can use $F = Gm_1m_2/r^2$ to find the gravitational pull between two masses, and explain why it is only noticeable when a mass is huge.",
            "I can use the inverse-square law: twice the distance, a quarter of the force.",
            "I can explain gravitational field strength $g$, find it with $g = GM/r^2$, and use $W = mg$ on different worlds.",
            "I can tell mass from weight, and say what a beam balance and a spring balance each measure."],
  hook="You and a friend, each 60 kg, stand 1 m apart. Do you attract each other gravitationally? If so, roughly how strong is the pull?",
  reveal="Yes, but the pull is only about 2.4 × 10⁻⁷ N, about the weight of one small grain of sand. Earth pulls each of you with nearly 600 N, because Earth's mass is enormous. This week: the law behind both pulls, and the difference between your mass and your weight.",
  core="Every mass attracts every other mass. **Newton's law of gravitation** gives the size of the pull: $F = Gm_1m_2/r^2$, where $r$ is the distance between the centres and $G$ is tiny. The force follows an **inverse-square law**: twice as far, a quarter of the pull. A planet's **gravitational field strength** $g = GM/r^2$ is its pull on each kilogram, 9.8 N/kg at Earth's surface. **Mass** is the amount of matter, in kg, the same everywhere; **weight** $W = mg$ is a force, in N, and changes from world to world.",
  chapter=[
    SEC("Every mass attracts every other mass",
        "Drop a ball and Earth pulls it down. Newton's great idea was that the same pull keeps the Moon in its orbit, and that it acts between **all** masses. The law of gravitation says $F = Gm_1m_2/r^2$, where $m_1$ and $m_2$ are the masses, $r$ is the distance between their centres, and $G = 6.67 \\times 10^{-11}$ N m²/kg² is the gravitational constant. By Newton's third law each mass pulls the other equally hard: you pull Earth up exactly as hard as it pulls you down. Because $G$ is so tiny, the pull is noticeable only when at least one mass is huge. Two people, two cars or even two ships attract each other, but it takes delicate apparatus to detect it. Henry Cavendish first measured such a pull in 1798, using lead balls hung from a fine wire.",
        figure=DIAG([-1.6, -1.75, 7.2, 1.5], [
            dict(circle=[0, 0, 1.1], c=1, fill=True), dict(circle=[6, 0, 0.6], c=2, fill=True),
            text("m₁", [0, 0.35], c=1), text("m₂", [6, 0.95], c=2),
            arrow([1.15, 0], [2.6, 0], "F", c=3, w=3, at="mid", dy=2), arrow([5.35, 0], [3.9, 0], c=3, w=3), text("F", [4.62, 0.32], c=3),
            arrow([3, -1.35], [0, -1.35], c=4, w=2), arrow([3, -1.35], [6, -1.35], c=4, w=2), text("r", [3, -1.05], c=4)],
            "Two spheres, a large one of mass m1 and a small one of mass m2, pulling on each other with equal arrows labelled F. A double arrow marked r runs from the centre of one to the centre of the other.",
            caption="Equal and opposite pulls; r is measured from centre to centre.", w=330, h=130)),
    SEC("The inverse-square law",
        "The $r^2$ in the law means the pull weakens quickly with distance. Double the distance and the force is divided by $2^2 = 4$; triple it and the force is divided by $3^2 = 9$. The pull never reaches zero, however far you go. At the height of the International Space Station, 400 km up, gravity is still almost 90% as strong as on the ground. Always measure the distance from the planet's centre, not from its surface: standing on the ground, you are already one Earth radius away. Try it below.",
        explore=EXPLORE([("d", "Distance from Earth's centre", 1, 5, 0.5, 2, "Earth radii")],
            PLOT((1, 5, "distance (Earth radii)", 1), (0, 100, "pull (% of surface)", 25),
                 [dict(curve="100/(x*x)", c=1), dict(line=[["=d", 0], ["=d", "=100/(d*d)"]], c=4, dash=True), dict(points=[["=d", "=100/(d*d)"]], c=2)],
                 "A steeply falling curve of Earth's pull against distance from its centre, with a point at the distance set by the slider.", w=320, h=190),
            readout=[("Pull, as a share of the surface value", "100/(d*d)", "%"), ("Weight of a 50 kg student there", "490/(d*d)", "N")],
            title="Moving away from Earth", text="From 1 to 2 Earth radii the pull drops to a quarter. From 2 to 4 it drops to a quarter again.")),
    SEC("Field strength",
        "A mass changes the space around it: any other mass placed there feels a pull. We call this region a **gravitational field**. Its strength, $g$, is the force on each kilogram. Put $m_2 = 1$ kg into the law and you get $g = GM/r^2$, where $M$ is the planet's mass. At Earth's surface this gives 9.8 N/kg. A smaller, lighter world has a weaker field: 1.6 N/kg on the Moon and 3.7 N/kg on Mars. Drawn as arrows, Earth's field points straight in towards the centre from every side, which is why “down” is a different direction in India and in Brazil.",
        figure=_field()),
    SEC("Mass and weight",
        "Your **mass** is the amount of matter in you, measured in kilograms. It is the same everywhere. Your **weight** is the gravitational force on you, $W = mg$, measured in newtons. It depends on where you are. A 50 kg student weighs 490 N on Earth but only 80 N on the Moon, with exactly the same 50 kg of matter. She would jump higher there, but she would be just as hard to push sideways, because that depends on her mass.",
        figure=DIAG([-2.6, 0, 9.6, 4.4], [
            dict(box=[0, 3.4, 0.4, 0.6], c=1, fill=True), dict(box=[0, 2.4, 0.93, 0.6], c=1, fill=True), dict(box=[0, 1.4, 2.45, 0.6], c=2, fill=True), dict(box=[0, 0.4, 6.2, 0.6], c=1, fill=True),
            text("Moon", [-0.2, 3.62], anchor="end"), text("Mars", [-0.2, 2.62], anchor="end"), text("Earth", [-0.2, 1.62], anchor="end"), text("Jupiter", [-0.2, 0.62], anchor="end"),
            text("80 N", [0.6, 3.62], anchor="start", c=4), text("185 N", [1.13, 2.62], anchor="start", c=4), text("490 N", [2.65, 1.62], anchor="start", c=4), text("1240 N", [6.4, 0.62], anchor="start", c=4)],
            "A bar chart of the weight of a 50 kg student: 80 N on the Moon, 185 N on Mars, 490 N on Earth and 1240 N at Jupiter.",
            caption="The weight of a 50 kg student on four worlds. Her mass is 50 kg on all of them.", w=330, h=160, stretch=True))],
  points=["Every mass attracts every other mass: $F = Gm_1m_2/r^2$, with $r$ from centre to centre.",
          "The two pulls are equal and opposite, whatever the masses.",
          "Inverse square: twice the distance, a quarter of the pull; it never reaches zero.",
          "Field strength $g = GM/r^2$ is the pull on each kilogram: 9.8 N/kg at Earth's surface.",
          "Mass (kg) is the same everywhere; weight $W = mg$ (N) depends on where you are."],
  eqs=[("F = \\dfrac{Gm_1m_2}{r^2}", "Newton's law of gravitation, with $G = 6.67 \\times 10^{-11}$ N m²/kg²."),
       ("g = \\dfrac{GM}{r^2}", "Field strength at distance $r$ from the centre of a mass $M$."),
       ("W = mg", "Weight, the gravitational force on a mass $m$.")],
  mis=[(NO_G, "Gravity acts at every distance, getting weaker with the square of the distance. At the Space Station's height it is still almost 90% as strong as on the ground."),
       (HALF, "The force depends on $1/r^2$, so doubling the distance divides it by $2^2 = 4$."),
       (SAME, "Mass (kg) is the amount of matter, the same everywhere. Weight (N) is the pull of gravity on it, and changes from world to world.")],
  worked=[
    WX("Earth and Moon", "Earth ($5.97 \\times 10^{24}$ kg) and the Moon ($7.35 \\times 10^{22}$ kg) are $3.84 \\times 10^8$ m apart, centre to centre. How strong is the pull between them? " + GC,
       [STEP("plan", "Use the law of gravitation. Deal with the top and the bottom separately."),
        STEP("solve", "Top: $6.67 \\times 10^{-11} \\times 5.97 \\times 10^{24} \\times 7.35 \\times 10^{22} = 2.93 \\times 10^{37}$."),
        STEP("solve", "Bottom: $(3.84 \\times 10^8)^2 = 1.47 \\times 10^{17}$."),
        STEP("solve", "$F = 2.93 \\times 10^{37}/(1.47 \\times 10^{17}) \\approx 2.0 \\times 10^{20}$ N."),
        STEP("check", "Huge, as it must be to bend the path of something as massive as the Moon.")],
       "About $2.0 \\times 10^{20}$ N", slip="Forgetting to square the distance."),
    WX("Twice as far out", "A satellite weighs 800 N on Earth's surface. What is Earth's pull on it at a height of one Earth radius above the ground?",
       [STEP("plan", "Find the distance from Earth's centre, then use the inverse-square law."),
        STEP("draw", "Sketch the two distances from the centre.", DIAG([-1.3, -1.75, 3.0, 1.2], [
            dict(circle=[0, 0, 1], c=1, fill=True), dict(dot=[0, 0], c=4), dict(dot=[2, 0], c=2),
            text("satellite", [2.1, 0.35], c=2),
            arrow([0.5, -1.3], [0, -1.3], c=4, w=2), arrow([0.5, -1.3], [1, -1.3], c=4, w=2), arrow([1.5, -1.3], [1, -1.3], c=3, w=2), arrow([1.5, -1.3], [2, -1.3], c=3, w=2),
            text("R", [0.5, -1.55], c=4), text("R", [1.5, -1.55], c=3)],
            "Earth with a satellite one Earth radius above its surface. The distance from the centre to the ground is R, and from the ground to the satellite another R.", w=250, h=170)),
        STEP("choose", "From the centre: $R + R = 2R$, twice the distance at the surface."),
        STEP("solve", "The pull is divided by $2^2 = 4$: $800/4 = 200$ N."),
        STEP("check", "A quarter, not zero: gravity still acts well above the ground.")],
       "200 N", slip="Measuring the distance from the ground, or halving the pull instead of quartering it."),
    WX("g on Mars", "Mars has a mass of $6.42 \\times 10^{23}$ kg and a radius of $3.39 \\times 10^6$ m. Find $g$ at its surface. " + GC,
       [STEP("plan", "Use $g = GM/r^2$, with $r$ equal to the planet's radius."),
        STEP("solve", "$GM = 6.67 \\times 10^{-11} \\times 6.42 \\times 10^{23} = 4.28 \\times 10^{13}$."),
        STEP("solve", "$r^2 = (3.39 \\times 10^6)^2 = 1.15 \\times 10^{13}$, so $g \\approx 3.7$ N/kg."),
        STEP("check", "Less than Earth's 9.8 N/kg, as expected for a smaller, lighter planet.")],
       "About 3.7 N/kg"),
    WX("Weight on two worlds", "An astronaut in her suit weighs 1470 N on Earth. What does she weigh on the Moon, where $g = 1.6$ N/kg? " + g98,
       [STEP("plan", "Her mass doesn't change, so find it first, then use the Moon's $g$."),
        STEP("solve", "$m = W/g = 1470/9.8 = 150$ kg."),
        STEP("choose", "On the Moon, $W = mg$ with the same 150 kg."),
        STEP("solve", "$W = 150 \\times 1.6 = 240$ N."),
        STEP("check", "About a sixth of her weight on Earth, which is why astronauts could bound along in heavy suits.")],
       "240 N",
       your_turn=(3, N(1, "o3", "Finish it: what does she weigh on the Moon?", 240, "N", "150*1.6",
           ["Use $W = mg$.", "Her mass is still 150 kg.", "$150 \\times 1.6$.", "240 N."],
           "$W = 150 \\times 1.6 = 240$ N.")))],
  problems=[
    # ---- Day 1: the law of gravitation ----
    D(1, C(1, "o1", "In $F = Gm_1m_2/r^2$, what does $r$ stand for?",
      [("The distance between the centres of the masses", "Yes."), ("The radius of the larger of the two masses", "Only for something on a planet's surface does $r$ equal the radius."),
       ("The gap between the surfaces of the two masses", "Measure from centre to centre, not surface to surface."), ("The radius of the orbit, whatever the masses do", "The law works for any two masses, orbiting or not.")],
      ["Between which two points is the distance measured?", "Not from surface to surface.", "Each mass acts as if it were all at one point.", "From centre to centre."],
      "The distance between the centres of the two masses.")),
    D(1, N(1, "o1", "Two cars, each of mass 1200 kg, are parked with their centres 3.0 m apart. What is the gravitational pull between them? " + GC, 1.067e-5, "N", "6.67e-11*1200*1200/3.0^2",
      ["$F = Gm_1m_2/r^2$.", "$m_1m_2 = 1.44 \\times 10^6$ and $r^2 = 9.0$.", "$6.67 \\times 10^{-11} \\times 1.44 \\times 10^6/9.0$.", "About $1.07 \\times 10^{-5}$ N."],
      "$F \\approx 1.07 \\times 10^{-5}$ N: far too small to notice.")),
    D(1, C(1, "o1", "Why don't you feel the gravitational pull of the person sitting next to you?",
      [("The pull is far too weak, because G is so tiny", "Yes: it is around $10^{-7}$ N."), ("Gravity acts only between planets and stars", "It acts between all masses, however small."),
       ("The air between the two of you blocks the pull", "Nothing blocks gravity."), ("Your two pulls are opposite, so they cancel out", "They act on different people, so they can't cancel.")],
      ["Do two people attract each other at all?", "Yes: all masses do.", "Estimate $Gm_1m_2/r^2$ for two 60 kg people 1 m apart.", "About $2 \\times 10^{-7}$ N: too weak to feel."],
      "The pull exists, but G is so tiny that it's far too weak to feel.")),
    D(1, O(2, "o1", "Put these gravitational pulls in order, from the weakest to the strongest.",
      ["Two apples on a table pulling on each other", "The Moon pulling on a 1 kg rock on its surface", "Earth pulling on a 1 kg book on your desk", "Earth pulling on the Moon"],
      ["Which pair has no huge mass in it?", "Compare the 1 kg rock and the 1 kg book: which world has the bigger g?", "1.6 N on the Moon, 9.8 N on Earth.", "Two huge masses together give the strongest pull of all."],
      "Two apples (about $10^{-10}$ N), the rock on the Moon (1.6 N), the book on Earth (9.8 N), Earth and Moon ($2 \\times 10^{20}$ N).")),
    D(1, S(2, "o1", "Riya finds the pull between two 500 kg masses 2 m apart. Which line is wrong?",
      ["$F = Gm_1m_2/r^2$", "$m_1m_2 = 500 \\times 500 = 250\\,000$", "$F = 6.67 \\times 10^{-11} \\times 250\\,000/2$", "$F \\approx 8.3 \\times 10^{-6}$ N"], 2,
      "Line 3 divides by $r$ instead of $r^2$. It should divide by $2^2 = 4$, giving about $4.2 \\times 10^{-6}$ N.",
      ["Compare each line with the law.", "Are the masses multiplied correctly? Yes.", "What should the bottom of the fraction be when $r = 2$?", "Line 3: divide by $2^2 = 4$, not by 2."],
      "Line 3: the distance must be squared, so $F \\approx 4.2 \\times 10^{-6}$ N.")),
    D(1, N(3, "o2", "Earth's mass is 81 times the Moon's, and their centres are $3.84 \\times 10^8$ m apart. How far from Earth's centre, on the line to the Moon, do their pulls on a spacecraft balance?", 3.456e8, "m", "3.84e8*9/10",
      ["At that point the two pulls are equal, though Earth's mass is 81 times bigger.", "So the square of the distance from Earth must be 81 times the square of the distance from the Moon.", "$\\sqrt{81} = 9$: the point is 9 times further from Earth than from the Moon.", "That is $9/10$ of the way: $0.9 \\times 3.84 \\times 10^8 \\approx 3.46 \\times 10^8$ m."],
      "The distances are in the ratio $\\sqrt{81} : 1 = 9 : 1$, so the point is $\\tfrac{9}{10}$ of the way to the Moon: $3.46 \\times 10^8$ m."), ch=True),
    # ---- Day 2: inverse square and field strength ----
    D(2, N(1, "o2", "Earth pulls a probe with 900 N at the surface, one Earth radius from the centre. How strong is the pull at 3 Earth radii from the centre?", 100, "N", "900/3^2",
      ["The distance from the centre is 3 times bigger.", "Inverse square: divide by $3^2$.", "$900/9$.", "100 N."],
      "$900/3^2 = 100$ N.")),
    D(2, N(1, "o3", "A 12 kg rover is on Mars, where $g = 3.7$ N/kg. What is its weight there?", 44.4, "N", "12*3.7",
      ["$W = mg$, with Mars's $g$.", "$12 \\times 3.7$.", "44.4.", "44.4 N."],
      "$W = 12 \\times 3.7 = 44.4$ N.")),
    D(2, N(3, "o3", "The Moon has a mass of $7.35 \\times 10^{22}$ kg and a radius of $1.74 \\times 10^6$ m. What is $g$ at its surface? " + GC, 1.619, "N/kg", "6.67e-11*7.35e22/(1.74e6)^2",
      ["$g = GM/r^2$.", "$GM = 6.67 \\times 10^{-11} \\times 7.35 \\times 10^{22} = 4.90 \\times 10^{12}$.", "$r^2 = (1.74 \\times 10^6)^2 = 3.03 \\times 10^{12}$.", "$4.90/3.03 \\approx 1.62$ N/kg."],
      "$g = 4.90 \\times 10^{12}/(3.03 \\times 10^{12}) \\approx 1.6$ N/kg.")),
    D(2, N(2, "o1", "A 500 kg satellite is $7.0 \\times 10^6$ m from Earth's centre. How hard does Earth ($5.97 \\times 10^{24}$ kg) pull on it? " + GC, 4063, "N", "6.67e-11*5.97e24*500/(7.0e6)^2",
      ["$F = Gm_1m_2/r^2$.", "$Gm_1 = 6.67 \\times 10^{-11} \\times 5.97 \\times 10^{24} = 3.98 \\times 10^{14}$; multiply by 500.", "$r^2 = 4.9 \\times 10^{13}$.", "$1.99 \\times 10^{17}/(4.9 \\times 10^{13}) \\approx 4060$ N."],
      "$F \\approx 4060$ N: more than 80% of its weight on the ground, 4900 N.")),
    D(2, X(2, "o2", "Light, sound and gravity all spread out equally in every direction from a small source. Explain why that makes their strength follow an inverse-square law.",
      "At a distance $r$ from the source, whatever is spreading out covers a sphere of area $4\\pi r^2$. At twice the distance the sphere has $2^2 = 4$ times the area, so the same amount is shared over four times as much area. Its strength on each square metre is therefore a quarter. In general the strength falls as $1/r^2$.",
      ["Says it spreads over the surface of a sphere.", "Says a sphere's area grows with $r^2$.", "Says twice the distance gives four times the area.", "Concludes the strength is a quarter: it falls as $1/r^2$."],
      ["What shape is made by all the points at one distance from the source?", "How does a sphere's area change when its radius doubles?", "The same amount is shared over how much more area?", "So what happens to the strength on each square metre?"],
      "It spreads over a sphere, whose area grows as $r^2$, so its strength falls as $1/r^2$.")),
    D(2, N(3, "o3", "A planet has twice Earth's mass and twice Earth's radius. What is $g$ at its surface? " + g98, 4.9, "N/kg", "9.8*2/2^2",
      ["$g = GM/r^2$: look at what each change does.", "Twice the mass doubles $g$.", "Twice the radius divides $g$ by $2^2 = 4$.", "$9.8 \\times 2/4 = 4.9$ N/kg."],
      "$9.8 \\times 2/2^2 = 4.9$ N/kg: a heavier planet with a weaker pull at its surface."), ch=True),
    # ---- Day 3: the model; how g changes; mass and weight ----
    MODEL(N(1, "o2", "In the model, move the satellite to 3 Earth radii from the planet's centre. How many times weaker is the pull than at 1 Earth radius? Check it with the readings.", 9, "", "3^2",
      ["Read the pull at 1 Earth radius and at 3.", "It falls from 9800 N to about 1090 N.", "Inverse square: three times as far divides the pull by $3^2$.", "9 times weaker."],
      "Three times the distance divides the pull by $3^2 = 9$.")),
    MODEL(N(2, "o3", "Set the distance to 2 Earth radii and the satellite's mass to 500 kg, and read the pull on it. What is the gravitational field strength there?", 2.45, "N/kg", "9.8/2^2",
      ["The model shows a pull of about 1225 N (1230 N to three figures).", "Field strength is the pull on each kilogram: $g = F/m$.", "$1225/500$.", "2.45 N/kg: a quarter of the 9.8 N/kg at the surface."],
      "$g = F/m = 1225/500 = 2.45$ N/kg, a quarter of its value at the surface.")),
    D(3, N(3, "o3", "A 60 kg astronaut is 2 Earth radii from Earth's centre. Use the graph to find how strongly Earth pulls on her.", 147, "N", "60*9.8/4",
      ["Find 2 on the distance axis and go up to the curve.", "Read across: $g$ is about 2.5 N/kg.", "$W = mg$ with that value of $g$.", "$60 \\times 2.45 \\approx 147$ N."],
      "From the graph $g \\approx 2.45$ N/kg, so $W = 60 \\times 2.45 \\approx 147$ N.", tol=0.08), figure=_gcurve()),
    D(3, C(1, "o4", "An astronaut travels from Earth to the Moon. What happens to her mass and her weight?",
      [("Her mass stays the same; her weight gets smaller", "Yes: the same matter, in a weaker field."), ("Her mass gets smaller; her weight stays the same", "It's the other way round.", SAME),
       ("Both get smaller, as the Moon's pull is weaker", "She is still made of the same amount of matter.", SAME), ("Both stay the same, wherever she travels", "Weight depends on $g$, which is smaller on the Moon.", SAME)],
      ["What does mass measure?", "The amount of matter: does the journey change it?", "What does weight depend on?", "On $g$, which is smaller on the Moon."],
      "The same mass, a smaller weight.")),
    D(3, N(1, "o4", "A backpack weighs 78.4 N on Earth. What is its mass? " + g98, 8, "kg", "78.4/9.8",
      ["$W = mg$, so $m = W/g$.", "$78.4/9.8$.", "8.0.", "8.0 kg."],
      "$m = 78.4/9.8 = 8.0$ kg.")),
    D(3, X(3, "o3", "Earth pulls a 10 kg rock ten times as hard as a 1 kg rock. Explain why, with no air, they still fall with the same acceleration.",
      "The pull on a rock is its weight, $mg$, so ten times the mass gives ten times the force. But a rock with ten times the mass also needs ten times the force to give it the same acceleration, because $a = F/m$. The two effects cancel: $a = mg/m = g$ for both rocks, whatever their mass.",
      ["Says the pull (weight) is proportional to mass.", "Uses $a = F/m$, or says more mass is harder to accelerate.", "Says the two effects cancel, or that $m$ cancels in $mg/m$.", "Concludes both have acceleration $g$."],
      ["How does the pull depend on the rock's mass?", "How does the force needed for an acceleration depend on the mass?", "Put $F = mg$ into $a = F/m$.", "What cancels?"],
      "$a = F/m = mg/m = g$: the mass cancels, so both fall with acceleration $g$."), ch=True),
    # ---- Day 4: an inverse-square law measured; measuring mass and weight ----
    D(4, DATA(2, "o2", "Use your own table: plot brightness (up) against 1/distance² (across), and draw the best straight line through the origin. What is its gradient?", "slope0", 1, 2, 9.96, "",
      ["Plot brightness on the vertical axis and 1/distance² on the horizontal axis.", "Draw the best straight line through the origin.", "Gradient = rise ÷ run, from a large triangle on the line.", "The gradient is {value}."],
      "From the data, the gradient is {value}. A straight line through the origin shows that brightness is proportional to 1/distance².", tol=0.05)),
    TOOL(C(2, "o2", "You think brightness B follows an inverse-square law with distance d. Which graph would be a straight line through the origin if you are right?",
      [("B against 1/d²", "Yes: if B is proportional to 1/d², that graph is straight."), ("B against d", "That would be a falling curve, not a straight line."), ("B against d²", "B gets smaller as d² gets bigger: another falling curve."), ("B against 1/d", "That is straight only if B is proportional to 1/d.")],
      ["An inverse-square law says B = constant × what?", "B = k × 1/d².", "Compare with $y = mx$: what should go on the horizontal axis?", "1/d², and the gradient is k."],
      "B against 1/d²: since B = k × 1/d², its gradient is k.")),
    D(4, C(2, "o4", "A beam balance and a spring balance (marked in newtons) each hold a 1 kg stone on Earth. Both are taken to the Moon. What do they show there?",
      [("The beam still balances 1 kg; the spring reads about 1.6 N", "Yes: one compares masses, the other measures weight."), ("The beam needs a smaller mass; the spring still reads 9.8 N", "It's the other way round.", SAME),
       ("Both show about a sixth of what they showed on Earth", "The Moon pulls less on both pans equally, so the beam still balances.", SAME), ("Both show exactly what they showed back on Earth", "The spring is stretched less by a smaller weight.")],
      ["What does each balance really do?", "A beam balance compares the pulls on two pans.", "On the Moon both pans are pulled less, by the same share.", "The beam still balances; the spring stretches less."],
      "The beam balance still balances 1 kg; the spring balance reads about 1.6 N.")),
    D(4, E(2, "o4", "Roughly what is the weight of a small family car on Earth?", 1.0e4, "N", 3,
      ["Estimate its mass first.", "About a tonne: 1000 kg.", "$W = mg$, with $g \\approx 10$ N/kg.", "About 10 000 N."],
      "A small car is about 1000 kg, so it weighs about $1000 \\times 10 = 10^4$ N.")),
    D(4, X(3, "o4", "A friend steps off the bathroom scales and says, “I weigh 50 kilograms.” Explain what is wrong with that in physics, and what the scales would show on the Moon.",
      "Kilograms measure mass, not weight. Weight is a force, so it should be in newtons: about $50 \\times 9.8 = 490$ N. Bathroom scales are really pressed by the weight, and they are marked to turn it into kilograms using Earth's $g$. On the Moon $g$ is about a sixth as big, so the scales would be pressed with only about 80 N and would show about 8 kg, though the friend's mass would still be 50 kg.",
      ["Says kilograms are a unit of mass, and weight is a force in newtons.", "Finds the weight, about 490 N.", "Says the scales respond to weight and assume Earth's $g$.", "Says they'd show about a sixth (8 kg) on the Moon, though the mass is unchanged."],
      ["What does a kilogram measure?", "What unit should weight be in, and how big is it here?", "What actually presses on the scales?", "What would press on them on the Moon?"],
      "50 kg is a mass; the weight is about 490 N. On the Moon the scales would show about 8 kg.")),
    D(4, N(3, "o3", "Everest's summit is 8.8 km above sea level. Earth's radius is 6370 km. By what percentage is $g$ smaller at the summit than at sea level?", 0.276, "%", "100*(1-(6370/6378.8)^2)",
      ["Find the distance from Earth's centre at the summit: 6378.8 km.", "$g$ is multiplied by $(6370/6378.8)^2$.", "$(0.99862)^2 \\approx 0.99724$.", "About 0.28% smaller."],
      "$(6370/6378.8)^2 \\approx 0.9972$, so $g$ is about 0.28% smaller: climbers gain almost nothing.", tol=0.08), ch=True)],
  exit=[
    N(2, "o1", "Two ships, each of mass $5.0 \\times 10^7$ kg, float with their centres 200 m apart. What is the gravitational pull between them? " + GC, 4.17, "N", "6.67e-11*(5.0e7)^2/200^2",
      ["$F = Gm_1m_2/r^2$.", "$m_1m_2 = 2.5 \\times 10^{15}$ and $r^2 = 4.0 \\times 10^4$.", "$6.67 \\times 10^{-11} \\times 2.5 \\times 10^{15}/(4.0 \\times 10^4)$.", "About 4.2 N."],
      "$F \\approx 4.2$ N: less than the weight of a bag of rice."),
    C(2, "o1", "Earth pulls the Moon with a force F. How hard does the Moon pull Earth?",
      [("With F, towards the Moon", "Yes: Newton's third law."), ("With less than F, being smaller", "The two pulls are always equal, whatever the masses."), ("With more than F, being nearer", "The distance is the same for both."), ("It doesn't pull on Earth at all", "Every mass attracts every other mass.")],
      ["Which of Newton's laws is about pairs of forces?", "The third law.", "How do the sizes of the two forces compare?", "Equal: F, towards the Moon."],
      "With the same force F, towards the Moon."),
    C(1, "o2", "The distance between two masses is halved. The gravitational pull between them becomes:",
      [("4 times as big", "Yes: $1/(\\tfrac12)^2 = 4$."), ("2 times as big", "The force depends on $1/r^2$, not $1/r$.", HALF), ("Half as big", "Closer means stronger."), ("A quarter as big", "Closer means stronger, not weaker.")],
      ["Closer: stronger or weaker?", "Stronger.", "What is $1/(\\tfrac12)^2$?", "4."],
      "4 times as big."),
    N(1, "o3", "A 4.0 kg instrument is lowered into Jupiter's atmosphere, where $g = 25$ N/kg. What is its weight there?", 100, "N", "4.0*25",
      ["$W = mg$.", "$4.0 \\times 25$.", "100.", "100 N."],
      "$W = 4.0 \\times 25 = 100$ N."),
    C(1, "o4", "Which statement about mass and weight is true?",
      [("Mass is in kg; weight is a force, in N", "Yes."), ("Mass is a force; weight is in kg", "It's the other way round.", SAME), ("Both are measured in kilograms", "Weight is a force, so it's in newtons.", SAME), ("Weight is the same on every planet", "Weight depends on $g$; it's mass that stays the same.", SAME)],
      ["Which one is the pull of gravity?", "Weight: so it is a force.", "What unit are forces measured in?", "Newtons."],
      "Mass is in kilograms; weight is a force, in newtons.")],
  prediction=PRED("r",
    "A 1000 kg satellite is on the ground, 1 Earth radius from the Earth's centre. You will move it to 2 Earth radii from the centre: twice as far.",
    "Gravity follows an inverse-square law, $F = Gm_1m_2/r^2$. Twice the distance divides the pull by $2^2 = 4$, so it drops from 9800 N to 2450 N. The satellite pulls back on the Earth just as hard at every distance: the two arrows always match.",
    look="A planet and a satellite, with the distance measured between their centres. The orange arrow is the planet's pull on the satellite; the blue one is the satellite's pull on the planet. The graph shows how the pull changes with distance.",
    frm=1, to=2,
    caption="Gravity weakens with the square of the distance: twice as far, a quarter of the pull.",
    more=[("orbit", "See gravity hold a planet in its orbit, close to its star and farther out.")]),
  inv=INV("Does the brightness of a small lamp follow an inverse-square law, as gravity does?",
          "Distance from the lamp (m): 0.20, 0.25, 0.30, 0.40, 0.50 and 0.80", "Brightness reading on a light meter",
          ["The same lamp at the same power", "A dark room with no other light", "The meter pointed straight at the lamp"],
          ["In a dark room, stand a small LED torch on a table with the front glass or reflector removed if you can.", "Take a reading at 0.20 m with the phone light meter (Data & Labs) or a light sensor.",
           "Move back in steps to 0.80 m, taking a reading at each distance.", "Work out 1/distance² for each row."],
          "Never point a torch into anyone's eyes. Use an LED, not a hot bulb.",
          [("Distance", "m"), ("1/distance²", "1/m²"), ("Brightness", "")],
          "Plot brightness against 1/distance² and draw the best straight line through the origin. If the points lie on it, the law is inverse square. A phone camera adjusts its own exposure and a torch has a beam, so your points may drift off the line: say why in your conclusion.", "light"),
  sample=[[0.2, 25.0, 247], [0.25, 16.0, 163], [0.3, 11.1, 109], [0.4, 6.25, 64], [0.5, 4.0, 39], [0.8, 1.56, 17]],
  vocab=[("Gravitational force", "The attraction between any two masses."),
         ("Gravitational constant (G)", "$6.67 \\times 10^{-11}$ N m²/kg²; it sets how strong gravity is."),
         ("Inverse-square law", "A rule in which something falls as $1/r^2$: twice as far, a quarter as strong."),
         ("Gravitational field strength (g)", "The gravitational force on each kilogram, in N/kg."),
         ("Mass", "The amount of matter in an object, in kilograms; the same everywhere."),
         ("Weight", "The gravitational force on an object, $W = mg$, in newtons.")],
  judge=J("Two students explain why the Moon doesn't fly off into space.",
          "Asha: “There's no gravity that far from Earth, so the Moon just keeps going round by itself.”",
          "Ben: “Earth's gravity at the Moon is weaker than it is here, but it isn't zero. It is what bends the Moon's path round us.”",
          "b", "Ben is right. The Moon is 60 Earth radii away, so Earth's pull on each kilogram there is $60^2 = 3600$ times weaker, but it still holds the Moon in its orbit.", NO_G),
  puzzle=("Newton tested his law with the Moon. The Moon is 60 Earth radii from Earth's centre, so its acceleration should be $9.8/60^2$. Its orbit has a radius of $3.84 \\times 10^8$ m and takes 27.3 days. Does its acceleration, $v^2/r$, match?",
          "Its speed is $v = 2\\pi r/T = 2\\pi \\times 3.84 \\times 10^8/(27.3 \\times 86\\,400) \\approx 1020$ m/s, so $v^2/r \\approx 2.7 \\times 10^{-3}$ m/s². And $9.8/3600 \\approx 2.7 \\times 10^{-3}$ m/s². They match: the pull that drops an apple also holds the Moon."),
  toolkit=("Maths for physics", "When one quantity is proportional to another, their graph is a straight line through the origin. If you expect a different rule, choose axes that would make it straight: for an inverse-square law, plot against 1/distance², not distance. A straight line then supports the rule, and its gradient gives the constant."),
  additional=[ADD("Weighing and gravitational fields", "IGCSE 1.3; ICSE 9 Laws of Motion",
    "IGCSE defines weight as the effect of a gravitational field on a mass, and field strength as the force on each unit of mass: $g = W/m$. It also gives $g$ two units with the same value, 9.8 N/kg and 9.8 m/s². A **beam balance** compares an unknown mass with known ones; both pans are in the same field, so it gives the same answer on any world. A **spring balance** or an electronic scale responds to weight, so its reading changes with $g$. On Earth $g$ changes slightly from place to place: about 9.78 N/kg at the equator and 9.83 N/kg at the poles.",
    problems=[
      N(1, "o3", "A 0.50 kg mass hangs from a spring balance on a distant moon. The balance reads 0.65 N. What is the gravitational field strength there?", 1.3, "N/kg", "0.65/0.50",
        ["Field strength is the force on each kilogram.", "$g = W/m$.", "$0.65/0.50$.", "1.3 N/kg."],
        "$g = 0.65/0.50 = 1.3$ N/kg."),
      N(2, "o4", "A gold bar weighs 98.3 N at the North Pole, where $g = 9.83$ N/kg. What does the same bar weigh at the equator, where $g = 9.78$ N/kg?", 97.8, "N", "98.3/9.83*9.78",
        ["Its mass doesn't change. Find it first.", "$m = 98.3/9.83 = 10.0$ kg.", "At the equator, $W = 10.0 \\times 9.78$.", "97.8 N."],
        "$m = 10.0$ kg, so $W = 97.8$ N. A trader using a spring balance would lose half a newton of gold!", tol=0.002)])])

# Mastery: o3 and o4 (field strength, weight and mass) count towards grav.field; o1 and o2 towards the law of gravitation.
def _topic(pr):
    if pr.get("type") == "multi":
        for q in pr["parts"]: _topic(q)
    elif pr.get("outcome") in ("o3", "o4"): pr["_topic"] = "grav.field"
for _pr in W13["problems"] + W13["exit"] + [w["_turn"][1] for w in W13["workedExamples"] if w.get("_turn")]: _topic(_pr)
