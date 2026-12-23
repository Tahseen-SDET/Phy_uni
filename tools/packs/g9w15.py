"""Grade 9, A5 (week 15 of the main path): Orbits and falling through air (version 2, the deeper week standard). First written
as week 15 (satellite orbits); stage 4d rebuilt it for CBSE Science Advanced Chapter 3 and IGCSE 1.2, taking in free fall and
terminal velocity from week 14: an orbit as falling and missing, orbital speed and period, free fall without air, and air
resistance up to terminal velocity. The review's fixes: no problem copies a worked example, o4 is tested, and the
investigation needs no data from the internet (falling paper cases). The Day 3 model is the new Falling through air
animation (from Phase 5's A3). Centripetal and centrifugal force is the Additional section (IGCSE 1.5.1; ICSE 10). The week
ends Unit 5 (Gravitation), so it carries the unit's mixed set."""
from lib import *
import math

GM = "For Earth, use $GM = 3.98 \\times 10^{14}$ N m²/kg."
g98 = "Take g = 9.8 m/s² and ignore air resistance."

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

def _shot(k, r0=1.25, dt=0.002):
    # A cannonball fired sideways from height r0 (Earth radii) at k times the circular speed, followed until it lands.
    x, y, vx, vy = 0.0, r0, k / math.sqrt(r0), 0.0
    pts, n = [[0, r0]], 0
    while x * x + y * y > 1 and n < 6000:
        r3 = (x * x + y * y) ** 1.5
        vx -= x / r3 * dt; vy -= y / r3 * dt
        x += vx * dt; y += vy * dt; n += 1
        if n % 60 == 0: pts.append([round(x, 3), round(y, 3)])
    pts.append([round(x, 3), round(y, 3)])
    return pts

def _cannon():
    ring = [[round(1.25 * math.sin(math.pi * i / 30), 3), round(1.25 * math.cos(math.pi * i / 30), 3)] for i in range(61)]
    return DIAG([-2.3, -1.6, 2.9, 1.7], [
        dict(circle=[0, 0, 1], c=1, fill=True), dict(line=[[-0.12, 0.98], [0, 1.24], [0.12, 0.98]], c=4, w=2), text("Earth", [0, -0.1], c=1),
        dict(line=_shot(0.45), c=4, w=2), dict(line=_shot(0.88), c=2, w=2), dict(line=ring, c=3, w=3),
        text("slow", [0.42, 1.48], c=4, anchor="start"), text("faster", [1.4, 0.45], c=2, anchor="start"), text("fast enough: orbit", [1.0, -1.35], c=3, anchor="start")],
        "Earth with a tall mountain at the top. A slow cannonball curves down and lands nearby, a faster one lands much further round, and the fastest follows a complete circle around Earth.",
        caption="Newton's cannon: fire fast enough, and the ball falls round Earth without ever landing.", w=330, h=210)

def _speed(vt, u):
    return vt * math.tanh(9.8 * u / vt)

def _vt():
    pts = [[u / 2, round(_speed(50, u / 2), 2)] for u in range(0, 51)]
    return PLOT((0, 25, "time (s)", 5), (0, 80, "speed (m/s)", 20),
                [dict(line=[[0, 0], [8, 78.4]], c=4, dash=True), dict(line=pts, c=1), dict(line=[[0, 50], [25, 50]], c=2, dash=True),
                 text("no air", [8.6, 71], anchor="start", c=4), text("terminal velocity", [16.5, 56], c=2)],
                "Speed against time for a skydiver. The dashed line for no air rises steadily and steeply. Her real curve starts along it, bends over, and levels off at a terminal velocity of 50 m/s after about 15 s.",
                caption="A skydiver's speed with air resistance (solid) and what it would be with no air (dashed).", w=320, h=200)

def _jump():
    pts = [[u, round(_speed(50, u), 2)] for u in range(0, 41)] + [[41, 24], [42, 12], [43, 7.5], [44, 5.6], [45, 5.0], [70, 5.0]]
    return PLOT((0, 70, "time (s)", 10), (0, 60, "speed (m/s)", 10), [dict(line=pts, c=1)],
                "Speed against time for a whole parachute jump. The speed rises and levels off at 50 m/s from about 15 s to 40 s, drops quickly when the parachute opens at 40 s, then stays at 5 m/s until 70 s.",
                caption="A parachute jump: the parachute opens at 40 s.", w=330, h=200)

def _stages():
    items = []
    for x, up, t1 in ((0, 0, "just jumped"), (4, 0.75, "speeding up"), (8, 1.5, "terminal velocity")):
        items += [dict(circle=[x, 0, 0.3], c=1, fill=True), arrow([x, -0.32], [x, -1.82], c=2, w=3), text(t1, [x, 2.35])]
        if up: items.append(arrow([x, 0.32], [x, 0.32 + up], c=3, w=3))
    items += [text("weight", [0.25, -1.1], c=2, anchor="start"), text("weight", [4.25, -1.1], c=2, anchor="start"), text("weight", [8.25, -1.1], c=2, anchor="start"),
              text("air resistance", [4.25, 0.75], c=3, anchor="start"), text("air resistance", [8.25, 1.1], c=3, anchor="start")]
    return DIAG([-2.0, -2.1, 11.6, 2.8], items,
                "Three stages of a skydive, with the same weight arrow each time. Just after jumping there is no air resistance; while speeding up the air resistance arrow is half as long as the weight; at terminal velocity the two arrows are equal.",
                caption="The weight never changes; air resistance grows until the two balance.", w=350, h=170)

ENGINE = "Satellites need their engines on to stay in orbit."
FLOAT = "Astronauts float because there is no gravity in orbit."
HEAVY = "Heavier objects always fall faster."

W15 = pack2(15, sim="fall", covers=["grav.orbits", "kin.freefall", "dyn.terminal"], prereq=["grav.field", "dyn.circular", "kin.suvat"],
  outcomes=["I can explain that an orbit is falling combined with fast sideways motion.",
            "I can use $v = \\sqrt{GM/r}$ and $T = 2\\pi r/v$ for circular orbits, and explain why higher satellites move more slowly.",
            "I can explain why everything falls with the same acceleration when there is no air, and solve free-fall problems.",
            "I can explain how air resistance grows with speed until a falling object reaches its terminal velocity."],
  hook="In 1971, on the Moon, astronaut David Scott held out a hammer and a feather and let go of both at the same moment. Which landed first?",
  reveal="They landed together. The Moon has no air, so gravity is the only force on a falling object, and it gives everything the same acceleration. On Earth the feather loses, but only because of the air. This week: falling with no air, falling through air, and falling round and round the Earth.",
  core="An **orbit** is a fall that never lands: a satellite falls towards Earth, but moves sideways so fast that the ground curves away beneath it. Gravity is the centripetal force, which gives $v = \\sqrt{GM/r}$: higher satellites move more slowly. With no air, everything falls with the same acceleration, $g$. In air, **air resistance** grows with speed until it equals the weight; the resultant force is then zero, and the object falls at a steady **terminal velocity**.",
  chapter=[
    SEC("Falling and missing",
        "Newton imagined a cannon on top of a very high mountain. Fire a ball sideways and it curves down to the ground. Fire it faster and it lands further away. Fire it fast enough, about 8 km/s near the surface, and the ground curves away as quickly as the ball falls. It never lands: it is in **orbit**. A satellite needs no engine to stay up, because nothing is slowing it down. Astronauts float inside the Space Station not because gravity has gone, but because they and the station are falling together.",
        figure=_cannon()),
    SEC("Speed and period of an orbit",
        "For a circular orbit, gravity supplies exactly the centripetal force needed: $GMm/r^2 = mv^2/r$. The satellite's mass $m$ cancels, leaving $v = \\sqrt{GM/r}$, where $r$ is measured from Earth's centre. One orbit takes $T = 2\\pi r/v$. Further out, gravity is weaker, so the satellite moves more slowly, and it also has further to go. Low satellites a few hundred kilometres up go round in about 90 minutes and are used for photographs and the Space Station. At a height of 36 000 km an orbit takes 24 hours, so a satellite above the equator stays over one spot: a **geostationary** orbit, ideal for television and weather.",
        explore=EXPLORE([("h", "Height above the ground", 1, 36, 1, 12, "thousand km")],
            DIAG([-7.4, -7.4, 7.4, 7.4], [
                dict(circle=[0, 0, 1], c=1, fill=True), dict(circle=[0, 0, "=(6.37+h)/6.37"], c=3),
                dict(dot=["=(6.37+h)/6.37", 0], c=2), arrow(["=(6.37+h)/6.37", 0], ["=(6.37+h)/6.37", "=sqrt(398/(6.37+h))*0.45"], c=2, w=3)],
                "Earth with a circular orbit around it whose size follows the slider. An arrow on the satellite shows its speed: the arrow is shorter for higher orbits.", w=250, h=250),
            readout=[("Speed, √(GM/r)", "sqrt(398/(6.37+h))", "km/s"), ("Time for one orbit", "2*pi*(6.37+h)/sqrt(398/(6.37+h))/3.6", "h")],
            title="Raise the orbit", text="Go higher and the satellite slows down. Find the height at which one orbit takes about 24 hours.")),
    SEC("Falling with no air",
        "When gravity is the only force, an object is in **free fall**. Its acceleration is $a = F/m = mg/m = g$: the mass cancels, so a hammer and a feather fall together. Free fall from rest is just constant acceleration, so $v = gt$ and $s = \\tfrac12 gt^2$. A ball thrown upwards is in free fall too: it loses 9.8 m/s every second on the way up, stops for an instant at the top, and gains 9.8 m/s every second on the way down."),
    SEC("Air resistance",
        "Moving air pushes back. This force, **air resistance**, is bigger at higher speeds and for objects with a bigger area facing the air. A skydiver who has just jumped is moving slowly, so there is almost no air resistance and she accelerates at 9.8 m/s². As she speeds up, air resistance grows. The resultant force, weight minus air resistance, shrinks, and so does her acceleration.",
        figure=_stages()),
    SEC("Terminal velocity",
        "Eventually air resistance becomes as big as the weight. The resultant force is zero, so by Newton's first law she keeps falling at a constant speed: her **terminal velocity**, about 50 m/s. When she opens her parachute, the area is suddenly much bigger, so air resistance is far bigger than her weight. She slows down until the forces balance again, at a new terminal velocity of about 5 m/s, slow enough to land safely.",
        figure=_vt())],
  points=["An orbit is falling combined with fast sideways motion; no engine is needed.",
          "$v = \\sqrt{GM/r}$ and $T = 2\\pi r/v$: higher satellites are slower and take longer; their mass doesn't matter.",
          "With no air everything falls with the same acceleration, $g$: from rest, $v = gt$ and $s = \\tfrac12 gt^2$.",
          "Air resistance grows with speed and with the area facing the air.",
          "At terminal velocity air resistance equals weight: zero resultant force, constant speed."],
  eqs=[("v = \\sqrt{\\dfrac{GM}{r}}, \\qquad T = \\dfrac{2\\pi r}{v}", "Speed and period of a circular orbit of radius $r$, from the centre."),
       ("v = gt, \\qquad s = \\tfrac12 gt^2", "Free fall from rest."),
       ("a = \\dfrac{W - R}{m}", "Falling through air: weight $W$, air resistance $R$.")],
  mis=[(ENGINE, "Gravity alone keeps a satellite in orbit. Engines are used only to change the orbit, or to make up for the thin air in low orbits."),
       (FLOAT, "Gravity at the Space Station is almost 90% as strong as on the ground. Astronauts float because they and the station are falling together."),
       (HEAVY, "With no air everything falls with the same acceleration. In air, heavier objects of the same shape do reach a higher terminal velocity, but that is the air's doing, not gravity's.")],
  worked=[
    WX("The International Space Station", "The Space Station orbits 400 km above the ground. How fast does it move? Earth's radius is $6.37 \\times 10^6$ m. " + GM,
       [STEP("plan", "Find the distance from Earth's centre, then use $v = \\sqrt{GM/r}$."),
        STEP("choose", "$r = 6.37 \\times 10^6 + 0.40 \\times 10^6 = 6.77 \\times 10^6$ m."),
        STEP("solve", "$v = \\sqrt{3.98 \\times 10^{14}/(6.77 \\times 10^6)} \\approx 7670$ m/s."),
        STEP("check", "About 7.7 km/s, a little less than the 8 km/s needed just above the ground.")],
       "About 7.7 km/s", slip="Using 400 km as the radius instead of adding Earth's radius."),
    WX("Off the cliff", "A stone is dropped from a cliff and hits the sea 3.0 s later. How fast is it moving when it lands, and how high is the cliff? " + g98,
       [STEP("plan", "Free fall from rest: $v = gt$ and $s = \\tfrac12 gt^2$."),
        STEP("solve", "$v = 9.8 \\times 3.0 = 29.4$ m/s."),
        STEP("solve", "$s = \\tfrac12 \\times 9.8 \\times 3.0^2 = 44.1$ m."),
        STEP("check", "The average speed is 14.7 m/s, and $14.7 \\times 3.0 = 44.1$ m: the two answers agree.")],
       "29.4 m/s; 44.1 m", slip="Forgetting to square the time."),
    WX("Partway through a skydive", "An 80 kg skydiver feels 500 N of air resistance at one moment of her fall. What is her acceleration? Take g = 9.8 m/s².",
       [STEP("plan", "Find the resultant force, then use $a = F/m$."),
        STEP("draw", "Mark the two forces on her.", DIAG([-2.6, -2.1, 3.2, 1.7], [
            dict(circle=[0, 0, 0.3], c=1, fill=True), arrow([0, 0.32], [0, 1.35], c=3, w=3), arrow([0, -0.32], [0, -1.9], c=2, w=3),
            text("500 N", [0.3, 0.85], c=3, anchor="start"), text("784 N", [0.3, -1.1], c=2, anchor="start")],
            "A skydiver with a 784 N weight arrow pointing down and a shorter 500 N air resistance arrow pointing up.", w=200, h=150)),
        STEP("choose", "Weight $= 80 \\times 9.8 = 784$ N down; resultant $= 784 - 500 = 284$ N down."),
        STEP("solve", "$a = 284/80 \\approx 3.6$ m/s² downwards."),
        STEP("check", "Less than 9.8 m/s² but still downwards: she is speeding up, only more slowly than before.")],
       "About 3.6 m/s² downwards"),
    WX("One lap of the Earth", "A satellite moves at 6000 m/s in a circular orbit of radius $1.1 \\times 10^7$ m. How long does one orbit take?",
       [STEP("plan", "Time = distance ÷ speed, and the distance is one circumference."),
        STEP("solve", "Distance $= 2\\pi r = 2\\pi \\times 1.1 \\times 10^7 = 6.91 \\times 10^7$ m."),
        STEP("choose", "$T = 2\\pi r/v$."),
        STEP("solve", "$T = 6.91 \\times 10^7/6000 \\approx 11\\,500$ s, about 3.2 hours."),
        STEP("check", "Longer than the Space Station's 90 minutes, as it should be for a higher orbit.")],
       "About 11 500 s (3.2 hours)",
       your_turn=(3, N(2, "o2", "Finish it: how long does one orbit take, in seconds?", 11519, "s", "2*pi*1.1e7/6000",
           ["$T = 2\\pi r/v$.", "$2\\pi r = 6.91 \\times 10^7$ m.", "Divide by 6000 m/s.", "About 11 500 s."],
           "$T = 6.91 \\times 10^7/6000 \\approx 11\\,500$ s.")))],
  problems=[
    # ---- Day 1: falling and missing ----
    D(1, C(1, "o1", "Gravity pulls the Moon towards Earth all the time. Why doesn't it crash into us?",
      [("It moves sideways fast enough to keep missing us", "Yes: that is what an orbit is."), ("There is no gravity as far away as the Moon is", "Earth's gravity is what holds the Moon in its orbit.", FLOAT),
       ("An outward force on it balances the pull of gravity", "There is no outward force: gravity is the only force, and it bends the path."), ("The Sun's gravity holds it up, away from the Earth", "The Sun pulls on Earth and Moon together.")],
      ["What would the Moon do if gravity were switched off?", "Fly off in a straight line.", "So what does gravity do to its path?", "It keeps bending it round: the Moon falls, and misses."],
      "It is falling, but moving sideways so fast that it keeps missing.")),
    D(1, C(1, "o1", "Why do astronauts float inside the International Space Station?",
      [("They and the station are falling together", "Yes: both are in free fall round Earth."), ("There is no gravity at that height at all", "It is almost 90% as strong as on the ground.", FLOAT),
       ("The air inside the station holds them up", "Air doesn't hold you up in your room, either."), ("They are too far away for Earth to pull them", "They are only 400 km up.", FLOAT)],
      ["Is there gravity 400 km up?", "Yes, almost as strong as here.", "What is the station itself doing all the time?", "Falling round Earth, and so are the astronauts."],
      "They and the station fall together.")),
    D(1, O(2, "o1", "Newton's cannon fires balls sideways from a high mountain, faster and faster. Put what happens in order, from the slowest shot to the fastest.",
      ["The ball lands near the foot of the mountain", "The ball lands far away, round the curve of the Earth", "The ball goes round Earth in a circle and never lands", "The ball leaves Earth and never comes back"],
      ["What does a slow shot do?", "A faster shot goes further before landing.", "At about 8 km/s the ground curves away as fast as the ball falls.", "Faster still, it escapes altogether."],
      "Lands nearby, lands far away, orbits, escapes.")),
    D(1, N(1, "o2", "A satellite orbits $8.0 \\times 10^6$ m from Earth's centre. What is its speed? " + GM, 7053, "m/s", "sqrt(3.98e14/8.0e6)",
      ["$v = \\sqrt{GM/r}$.", "$3.98 \\times 10^{14}/(8.0 \\times 10^6) = 4.98 \\times 10^7$.", "Take the square root.", "About 7050 m/s."],
      "$v = \\sqrt{4.98 \\times 10^7} \\approx 7050$ m/s.")),
    D(1, X(2, "o2", "Explain why the speed of a satellite in a given orbit doesn't depend on its mass.",
      "Gravity's pull on the satellite, $GMm/r^2$, is proportional to its mass $m$. The centripetal force needed to bend its path into the circle, $mv^2/r$, is also proportional to $m$. When the two are set equal, $m$ cancels, leaving $v = \\sqrt{GM/r}$. A heavier satellite is pulled harder, but it needs exactly that much more force to keep it turning.",
      ["Says gravity's pull is proportional to the satellite's mass.", "Says the centripetal force needed is also proportional to its mass.", "Says the mass cancels when they are set equal.", "Concludes the speed depends only on the planet and the radius."],
      ["How does the pull of gravity depend on $m$?", "How does the centripetal force needed depend on $m$?", "Set them equal: what cancels?", "What is left on the right?"],
      "$m$ cancels in $GMm/r^2 = mv^2/r$.")),
    D(1, N(3, "o2", "GPS satellites orbit $2.66 \\times 10^7$ m from Earth's centre. How many hours does one orbit take? " + GM, 12.0, "h", "2*pi*2.66e7/sqrt(3.98e14/2.66e7)/3600",
      ["Find the speed first: $v = \\sqrt{GM/r}$.", "$v = \\sqrt{1.50 \\times 10^7} \\approx 3870$ m/s.", "$T = 2\\pi r/v = 1.67 \\times 10^8/3870 \\approx 43\\,200$ s.", "Divide by 3600: 12 hours."],
      "$v \\approx 3870$ m/s and $T \\approx 43\\,200$ s = 12 h: each one circles Earth twice a day."), ch=True),
    # ---- Day 2: periods, and falling with no air ----
    D(2, N(2, "o2", "How long does the satellite with $r = 8.0 \\times 10^6$ m and $v = 7050$ m/s take to go round once?", 7130, "s", "2*pi*8.0e6/7050",
      ["One orbit is one circumference: $2\\pi r$.", "$2\\pi \\times 8.0 \\times 10^6 = 5.03 \\times 10^7$ m.", "Divide by the speed.", "About 7130 s."],
      "$T = 5.03 \\times 10^7/7050 \\approx 7130$ s, just under 2 hours.")),
    D(2, C(1, "o2", "Why does a television satellite in a geostationary orbit seem to hang still in the sky?",
      [("It goes round once in the time Earth turns once", "Yes: 24 hours, above the equator."), ("It has stopped moving, so it stays in one place", "It moves at about 3 km/s. If it stopped, it would fall straight down."),
       ("Its engines hold it still above the receiving dish", "Its engines are off almost all the time.", ENGINE), ("It is so far away that its motion can't be seen", "Planets are much further away, and we see them move.")],
      ["How long does Earth take to turn once?", "24 hours.", "How long does a geostationary satellite take to go round?", "Also 24 hours, so it keeps pace with the ground."],
      "It circles once every 24 hours, keeping pace with Earth's rotation.")),
    D(2, N(1, "o3", "A stone falls from rest for 2.5 s. How fast is it moving? " + g98, 24.5, "m/s", "9.8*2.5",
      ["$v = gt$ from rest.", "$9.8 \\times 2.5$.", "24.5.", "24.5 m/s."],
      "$v = 9.8 \\times 2.5 = 24.5$ m/s.")),
    D(2, N(2, "o3", "A ball is dropped from a height of 45 m. How long does it take to reach the ground? " + g98, 3.03, "s", "sqrt(2*45/9.8)",
      ["$s = \\tfrac12 gt^2$, so $t^2 = 2s/g$.", "$2 \\times 45/9.8 = 9.18$.", "Take the square root.", "About 3.0 s."],
      "$t = \\sqrt{9.18} \\approx 3.0$ s.")),
    D(2, S(2, "o3", "A 2 kg stone and a 4 kg stone are dropped together inside a tall tube with no air. Which line of this argument is wrong?",
      ["The 4 kg stone weighs twice as much as the 2 kg stone.", "So its acceleration is twice as big.", "So it takes less time to fall.", "So it lands first."], 1,
      "Line 2 is wrong. The heavier stone is pulled twice as hard, but it also has twice the mass to accelerate, so $a = F/m = g$ for both. They land together.",
      ["Is line 1 true? Compare $W = mg$ for each.", "Yes. Now what is the acceleration of each: $a = F/m$?", "Twice the force on twice the mass gives what?", "The same acceleration: line 2 is the mistake."],
      "Line 2: twice the force on twice the mass gives the same acceleration, $g$.")),
    D(2, N(3, "o3", "A ball is thrown straight up at 19.6 m/s. How long is it in the air before it comes back to the thrower's hand? " + g98, 4.0, "s", "2*19.6/9.8",
      ["It loses 9.8 m/s every second on the way up.", "Time to reach the top: $19.6/9.8 = 2.0$ s.", "Coming down takes as long as going up.", "$2 \\times 2.0 = 4.0$ s."],
      "2.0 s up and 2.0 s down: 4.0 s.")),
    D(2, N(3, "o3", "A stone is dropped from a 78.4 m cliff. One second later a second stone is thrown down, and the two land together. How fast was the second stone thrown? " + g98, 11.43, "m/s", "(78.4-0.5*9.8*3^2)/3",
      ["Find how long the first stone falls: $t = \\sqrt{2 \\times 78.4/9.8} = 4.0$ s.", "The second stone has only 3.0 s.", "$s = ut + \\tfrac12 gt^2$: $78.4 = 3u + 44.1$.", "$u = 34.3/3 \\approx 11.4$ m/s."],
      "The first takes 4.0 s, so the second has 3.0 s: $u = (78.4 - 44.1)/3 \\approx 11.4$ m/s."), ch=True),
    # ---- Day 3: the model; air resistance and terminal velocity ----
    MODEL(N(1, "o4", "In the model, set the mass to 80 kg and the area to 0.8 m². What terminal velocity does it show?", 40.4, "m/s", "sqrt(2*80*9.8/(1.2*0.8))",
      ["Let the fall play until the curve levels off.", "Read the label on the dashed orange line.", "It is a little over 40 m/s.", "40.4 m/s."],
      "The curve levels off at 40.4 m/s.")),
    MODEL(N(2, "o4", "Now set the mass to 100 kg and let her reach terminal velocity. How big is the air resistance on her then? Work it out, then check it on the model.", 980, "N", "100*9.8",
      ["At terminal velocity the speed is constant.", "So the resultant force is zero.", "Air resistance equals her weight, $mg$.", "$100 \\times 9.8 = 980$ N."],
      "At terminal velocity air resistance equals weight: $100 \\times 9.8 = 980$ N, whatever her area.")),
    D(3, FBD(2, "o4", "A skydiver falls straight down at her terminal velocity. Draw the forces acting on her, with sizes that show how they compare.", "skydiver",
      [("weight", "Weight", "down", 3), ("air", "Air resistance", "up", 3)],
      [("motion", "Force of her motion", "Motion isn't a force. Nothing pushes her down except gravity."), ("ground", "Push of the ground", "She isn't touching the ground yet.")],
      ["What pulls her down?", "What does the air do as she falls through it?", "At terminal velocity her speed is constant: what is the resultant force?", "Zero, so the two forces are equal: weight down, air resistance up."],
      "Weight down and air resistance up, the same size, so the resultant is zero.", sizes=[("air", "=", "weight")])),
    D(3, N(2, "o4", "An 80 kg skydiver has 294 N of air resistance acting on her as she speeds up. What is her acceleration? Take g = 9.8 m/s².", 6.125, "m/s²", "(80*9.8-294)/80",
      ["Her weight is $80 \\times 9.8 = 784$ N.", "Resultant: $784 - 294 = 490$ N down.", "$a = F/m = 490/80$.", "About 6.1 m/s²."],
      "$a = (784 - 294)/80 \\approx 6.1$ m/s² downwards.")),
    D(3, N(3, "o4", "Use the graph of a parachute jump. How much further does she fall between 20 s and 40 s than between 50 s and 70 s?", 900, "m", "50*20-5*20",
      ["From 20 s to 40 s her speed is steady. Read it off.", "50 m/s for 20 s: 1000 m.", "From 50 s to 70 s it is 5 m/s for 20 s: 100 m.", "$1000 - 100 = 900$ m."],
      "$50 \\times 20 = 1000$ m, then $5 \\times 20 = 100$ m: 900 m further.", tol=0.04), figure=_jump()),
    D(3, X(3, "o4", "When a skydiver opens her parachute, she slows down sharply but keeps moving downwards. Explain why, and what happens next.",
      "The open parachute has a much bigger area, so at her high speed the air resistance is suddenly far bigger than her weight. The resultant force is upwards, opposite to her motion, so she slows down, though she is still moving down. As she slows, air resistance falls. When it equals her weight again the resultant is zero, and she falls at a new, much lower terminal velocity.",
      ["Says the bigger area gives much more air resistance than weight.", "Says the resultant is upwards, against her motion, so she slows down (she doesn't go up).", "Says air resistance falls as she slows.", "Says she reaches a new, lower terminal velocity when the forces balance."],
      ["What changes when the parachute opens?", "Which force is bigger now, so which way is the resultant?", "Does an upward resultant mean she moves upwards?", "What happens to air resistance as she slows, and when does the slowing stop?"],
      "Air resistance exceeds weight, so she slows until they balance at a lower terminal velocity."), ch=True),
    # ---- Day 4: falling paper cases; hammer and feather ----
    D(4, DATA(2, "o4", "Use your own table: plot distance fallen (up) against mean time (across), and draw the best straight line. Its gradient is the paper case's terminal velocity. What is it?", "slope", 0, 1, 1.307, "m/s",
      ["Plot distance on the vertical axis and mean time on the horizontal axis.", "Draw the best straight line; it needn't go through the origin.", "Gradient = distance ÷ time, from a large triangle on the line.", "The gradient is {value} m/s."],
      "From the data, the gradient is {value} m/s. A straight line means a steady speed: the case has reached terminal velocity.", tol=0.05)),
    TOOL(C(2, "o4", "Your five times for one height are 1.30 s, 1.33 s, 1.95 s, 1.29 s and 1.32 s. What should you do about them?",
      [("Leave out 1.95 s, repeat it, and average the others", "Yes: it is anomalous, far from the rest."), ("Average all five times, as every reading is equal", "One wild reading would pull the mean well away from the others."),
       ("Use only 1.29 s, because the shortest time is best", "There's no reason to trust one reading over the rest."), ("Use only 1.95 s, as the case fell properly that time", "It disagrees with four close readings: more likely a slip or a draught.")],
      ["Do the five times agree?", "Four are within 0.04 s of each other.", "What do we call a reading far from the others?", "An anomaly: leave it out and repeat it."],
      "1.95 s is an anomaly: leave it out, repeat it, and average the rest (1.31 s).")),
    D(4, N(1, "o4", "A paper case of mass 0.00040 kg falls at its terminal velocity. How big is the air resistance on it? Take g = 9.8 N/kg.", 3.92e-3, "N", "0.00040*9.8",
      ["At terminal velocity air resistance equals weight.", "$W = mg$.", "$0.00040 \\times 9.8$.", "0.0039 N."],
      "Air resistance = weight $= 0.00040 \\times 9.8 \\approx 0.0039$ N.")),
    D(4, N(1, "o2", "A geostationary satellite orbits $4.22 \\times 10^7$ m from Earth's centre, once every 86 400 s. What is its speed?", 3069, "m/s", "2*pi*4.22e7/86400",
      ["Speed = distance ÷ time.", "One orbit is $2\\pi r = 2.65 \\times 10^8$ m.", "Divide by 86 400 s.", "About 3070 m/s."],
      "$v = 2.65 \\times 10^8/86\\,400 \\approx 3070$ m/s: less than half the Space Station's speed.")),
    D(4, E(2, "o3", "A coin falls from a fourth-floor balcony, about 12 m up. Roughly how long does it take to land? (That's why nothing should ever be dropped from one!)", 1.6, "s", 2,
      ["$t = \\sqrt{2s/g}$.", "Take $g \\approx 10$ m/s².", "$2 \\times 12/10 = 2.4$.", "$\\sqrt{2.4}$: about 1.5 s."],
      "$\\sqrt{2 \\times 12/9.8} \\approx 1.6$ s, by which time it is moving at about 15 m/s.")),
    D(4, X(3, "o3", "On Earth a hammer lands long before a feather. On the Moon they land together. Explain both results.",
      "On the Moon there is no air, so the only force on each object is its weight. $a = mg/m = g$ for both, whatever the mass, so they fall together. On Earth there is also air resistance. The feather has a tiny weight and a large area, so air resistance balances its weight at a very low speed and it drifts down at a low terminal velocity. The hammer's weight is far bigger than the air resistance on it, so it keeps accelerating at almost $g$ and lands first.",
      ["Says the Moon has no air, so weight is the only force.", "Says the acceleration is then the same, $g$, for any mass.", "Says that in air the feather soon reaches a low terminal velocity.", "Says air resistance is small compared with the hammer's weight."],
      ["What forces act on each object on the Moon?", "What does $a = F/m$ give for both?", "What extra force acts on Earth?", "Compare that force with each object's weight."],
      "No air on the Moon: both fall at $g$. On Earth air resistance quickly balances the feather's small weight.")),
    D(4, N(3, "o4", "Air resistance on a skydiver is proportional to the square of her speed. She has 196 N of air resistance on her at 25 m/s and weighs 784 N. What is her terminal velocity?", 50, "m/s", "25*sqrt(784/196)",
      ["At terminal velocity air resistance must be 784 N.", "That is $784/196 = 4$ times bigger.", "It goes as the square of the speed, so the speed must be $\\sqrt4 = 2$ times bigger.", "$2 \\times 25 = 50$ m/s."],
      "Four times the force needs twice the speed: 50 m/s."), ch=True)],
  exit=[
    C(2, "o1", "What keeps a satellite moving round the Earth once it is in orbit?",
      [("Its own motion, bent into a circle by gravity", "Yes: no engine is needed."), ("Its engines, which push it forward all the time", "Nothing slows it down, so no push is needed.", ENGINE),
       ("The absence of gravity, which lets it float freely", "Without gravity it would fly off in a straight line.", FLOAT), ("An outward force that balances the pull of gravity", "If the forces balanced, it would move in a straight line.")],
      ["Is there anything to slow it down?", "Almost nothing: so it needs no push.", "What force acts on it?", "Only gravity, which bends its path."],
      "Its own motion, bent into a circle by gravity."),
    N(2, "o2", "A probe orbits the Moon ($GM = 4.9 \\times 10^{12}$ N m²/kg) $2.0 \\times 10^6$ m from its centre. What is its speed?", 1565, "m/s", "sqrt(4.9e12/2.0e6)",
      ["$v = \\sqrt{GM/r}$.", "$4.9 \\times 10^{12}/(2.0 \\times 10^6) = 2.45 \\times 10^6$.", "Take the square root.", "About 1570 m/s."],
      "$v = \\sqrt{2.45 \\times 10^6} \\approx 1570$ m/s."),
    C(1, "o2", "Which of these satellites takes the longest to go round Earth?",
      [("The one furthest from Earth", "Yes: it is slower and has further to go."), ("The one closest to Earth", "Close satellites are the fastest."), ("The one with the most mass", "Mass doesn't matter: it cancels."), ("They all take the same time", "The period depends on the radius.")],
      ["How does speed change with distance?", "Further out is slower.", "And how does the length of the path change?", "It is longer too."],
      "The one furthest from Earth."),
    N(1, "o3", "A key falls from rest for 1.2 s. How far does it fall? " + g98, 7.056, "m", "0.5*9.8*1.2^2",
      ["$s = \\tfrac12 gt^2$.", "$1.2^2 = 1.44$.", "$4.9 \\times 1.44$.", "About 7.1 m."],
      "$s = 4.9 \\times 1.44 \\approx 7.1$ m."),
    C(1, "o4", "A raindrop falls at a steady terminal velocity. The air resistance on it is:",
      [("equal to its weight", "Yes: the resultant force is zero."), ("zero, as its speed is steady", "The resultant is zero, not the air resistance."), ("bigger than its weight", "Then it would be slowing down."), ("smaller than its weight", "Then it would still be speeding up.")],
      ["Its speed is constant: what is the resultant force?", "Zero.", "Which two forces act on it?", "Weight and air resistance: they must be equal."],
      "Equal to its weight.")],
  prediction=PRED("area",
    "A skydiver has a mass of 80 kg. You will change the area facing the air from 0.8 m², when she falls flat, to 3.2 m², when she opens a small slowing parachute.",
    "Her weight, 784 N, doesn't change, so at terminal velocity the air resistance must be 784 N both times. With four times the area the air can push that hard at a lower speed. Air resistance goes with the square of the speed, so the terminal velocity halves, from 40.4 to 20.2 m/s. Now switch Place to the Moon: there is no air to balance her weight, so her speed never levels off, whatever her mass or area.",
    look="On the left, the orange arrow is the skydiver's weight and the teal arrow is the air resistance on her. The purple curve on the right is her speed; the dashed grey line shows a fall with no air.",
    frm=0.8, to=3.2,
    caption="A bigger area lets air resistance balance the weight at a lower speed.",
    more=[("cannon", "Fire a ball sideways faster and faster, until its fall never reaches the ground: an orbit."), ("orbit", "Watch a planet orbit close to its star, and farther out.")]),
  inv=INV("Does a falling paper cake case reach a terminal velocity?",
          "Distance fallen (m): 0.40, 0.80, 1.20, 1.60 and 2.00", "Time to fall (s), the mean of several drops",
          ["The same paper case, kept the same shape", "Released from rest, open side up", "Still air: windows shut and fans off"],
          ["Mark heights of 0.40 m to 2.00 m on a wall with small pieces of tape.", "Hold the paper case level with a mark, open side up, and let go without pushing.",
           "Time the fall to the floor with a stopwatch. Drop it at least five times from each height.", "Leave out any anomaly, such as a case that tips over, and work out the mean time."],
          "Reach the top mark from the floor or have an adult help; don't stand on chairs or lean over stairs.",
          [("Mean time", "s"), ("Distance fallen", "m")],
          "Plot distance against time and draw the best line. A straight line means a steady speed: its gradient is the terminal velocity. Why might the line miss the origin slightly? Try two cases stacked together: they weigh twice as much, but have the same area."),
  sample=[[0.40, 0.4], [0.71, 0.8], [1.02, 1.2], [1.31, 1.6], [1.63, 2.0]],
  vocab=[("Orbit", "The curved path of an object falling round a planet or star."),
         ("Geostationary orbit", "A 24-hour orbit above the equator, so the satellite stays over one spot."),
         ("Free fall", "Falling with gravity as the only force."),
         ("Air resistance", "The force of the air against a moving object; it grows with speed and with area."),
         ("Terminal velocity", "The steady velocity reached when air resistance balances weight."),
         ("Period", "The time for one complete orbit.")],
  judge=J("Two students explain how a satellite stays up.",
          "Asha: “Its engines keep pushing it up against gravity.”",
          "Ben: “It doesn't stay up. It falls all the time, but moves sideways so fast that it keeps missing the Earth.”",
          "b", "Ben is right. Gravity is the only force needed: it bends the satellite's fast sideways motion into an orbit. Most satellites run no engines at all for months.", ENGINE),
  puzzle=("Raindrops fall from clouds about 2 km up. With no air, how fast would one hit your head? Why doesn't rain hurt?",
          "With no air, $v^2 = 2gs$ gives $v = \\sqrt{2 \\times 9.8 \\times 2000} \\approx 200$ m/s, as fast as some bullets. In air a large raindrop reaches its terminal velocity, about 9 m/s, after falling only a few metres, and falls the rest of the way at that steady speed. The energy it would have gained goes into stirring and warming the air."),
  toolkit=("Repeat readings and averages", "Time each drop several times. Leave out an anomaly, a reading far from the others, only if you can see it is out of line, and repeat it. The mean of the rest is more reliable than any one reading, because random errors, such as your reaction time, partly cancel."),
  additional=[ADD("Centripetal or centrifugal?", "IGCSE 1.5.1; ICSE 10",
    "An object moving in a circle needs a resultant force towards the centre: the **centripetal** force. It isn't a new kind of force, but a job done by one you already know: gravity for a satellite, friction for a car on a bend, the pull of the string for a whirled stone. With more mass, more speed or a tighter circle, the force must be bigger. On a turning bus you feel thrown outwards, and people speak of a **centrifugal** force. Seen from the ground, no such force acts: your body tries to go straight on while the bus turns under you. The centrifugal force appears only when you describe things from the turning bus itself, which is why it is called a pseudo force.",
    problems=[
      C(1, "o1", "A stone is whirled in a circle on a string. Which force is the centripetal force?",
        [("The pull of the string on the stone", "Yes: it points to the centre."), ("The pull of the stone on the string", "That acts on the string, not on the stone."), ("An outward force on the stone", "Seen from the ground, no outward force acts."), ("The weight of the stone", "Weight points down, not to the centre of the circle.")],
        ["Which way must the force point?", "Towards the centre.", "What is attached to the stone and leads to the centre?", "The string."],
        "The pull of the string on the stone."),
      C(2, "o1", "The string suddenly breaks. Seen from above, which way does the stone go at that moment?",
        [("Straight on, along the edge of the circle", "Yes: at a tangent, by Newton's first law."), ("Straight outwards, away from the centre", "That would need an outward force, and there isn't one."), ("Inwards, towards the centre of the circle", "The inward pull has gone."), ("On round the circle, but more slowly", "Nothing is left to bend its path.")],
        ["What force acts on it sideways once the string has broken?", "None.", "What does Newton's first law say then?", "It carries on in the direction it was moving: at a tangent."],
        "Straight on, at a tangent to the circle.")])],
  unit_set=dict(title="Unit 5 review: gravitation", intro="Mixed problems from the unit: the law of gravitation, mass and weight, orbits, and falling with and without air. Several need ideas from both weeks.",
    problems=[
      N(1, "unit", "Earth pulls a satellite with 1200 N when it is 1 Earth radius from the centre, just before launch. How strong is the pull at 2 Earth radii from the centre?", 300, "N", "1200/2^2",
        ["The distance from the centre doubles.", "Inverse square: divide by $2^2$.", "$1200/4$.", "300 N."],
        "$1200/4 = 300$ N.", topic="grav.law"),
      N(2, "unit", "A 90 kg astronaut and her suit weigh 333 N on Mars. What is $g$ on Mars?", 3.7, "N/kg", "333/90",
        ["$W = mg$.", "$g = W/m$.", "$333/90$.", "3.7 N/kg."],
        "$g = 333/90 = 3.7$ N/kg.", topic="grav.field"),
      C(2, "unit", "The Space Station's orbit is lowered a little. What happens to its speed and to the pull of gravity on it?",
        [("Both get bigger", "Yes: closer in, gravity is stronger and the orbit is faster."), ("Both get smaller", "Closer means stronger gravity."), ("Its speed grows; the pull stays the same", "The pull depends on distance."), ("The pull grows; its speed stays the same", "$v = \\sqrt{GM/r}$ grows as $r$ shrinks.")],
        ["Does it move closer to or further from Earth?", "Closer: what happens to the pull?", "It grows. Now look at $v = \\sqrt{GM/r}$.", "A smaller $r$ gives a bigger $v$ too."],
        "Both get bigger.", topic="grav.orbits"),
      N(2, "unit", "On the Moon, where $g = 1.6$ m/s², an astronaut drops a rock from 1.8 m. How long does it take to land?", 1.5, "s", "sqrt(2*1.8/1.6)",
        ["There is no air, so $s = \\tfrac12 gt^2$, with the Moon's $g$.", "$t^2 = 2 \\times 1.8/1.6 = 2.25$.", "Take the square root.", "1.5 s."],
        "$t = \\sqrt{2.25} = 1.5$ s.", topic="kin.freefall"),
      C(2, "unit", "Would a parachute help a spacecraft land on the Moon?",
        [("No: there is no air to push against it", "Yes, that's right: with no air there is no air resistance."), ("No: there is no gravity to pull it down", "The Moon has gravity, about a sixth of Earth's.", "There is no gravity in space."), ("Yes: it works better in weaker gravity", "A parachute needs air."), ("Yes: it works just as it does on Earth", "The Moon has no atmosphere.")],
        ["How does a parachute slow a fall?", "It increases air resistance.", "What does air resistance need?", "Air, and the Moon has none."],
        "No: with no air there is no air resistance.", topic="dyn.terminal"),
      N(3, "unit", "A 70 kg skydiver has 238 N of air resistance on her. What is her acceleration? Take g = 9.8 m/s².", 6.4, "m/s²", "(70*9.8-238)/70",
        ["Weight: $70 \\times 9.8 = 686$ N.", "Resultant: $686 - 238 = 448$ N down.", "$a = F/m = 448/70$.", "6.4 m/s²."],
        "$a = 448/70 = 6.4$ m/s² downwards.", topic="dyn.terminal"),
      X(3, "unit", "“Astronauts on the Space Station are weightless because they have left Earth's gravity behind.” Explain what is wrong with this, using the law of gravitation and the idea of free fall.",
        "The station is only 400 km up, so its distance from Earth's centre is about 6770 km instead of 6370 km. By the inverse-square law gravity there is $(6370/6770)^2$, almost 90%, of its value on the ground, so the astronauts still have most of their weight. They float because they and the station are in free fall together: both accelerate towards Earth at the same rate, so nothing presses the astronauts against the floor.",
        ["Says gravity at the station isn't zero.", "Uses the inverse-square law or the distances to show it is nearly 90% as strong.", "Says the astronauts and the station fall together, with the same acceleration.", "Says that nothing presses them against the floor, so they feel weightless."],
        ["How far is the station from Earth's centre, compared with the ground?", "What does the inverse-square law give for gravity there?", "What are the station and the astronauts both doing?", "So does the floor push on them?"],
        "Gravity there is nearly 90% as strong; they float because everything falls together.", topic="grav.orbits")]))

# Mastery: o3 counts towards free fall and o4 towards terminal velocity; o1 and o2 towards orbits.
def _topic(pr):
    if pr.get("type") == "multi":
        for q in pr["parts"]: _topic(q)
    elif pr.get("outcome") == "o3": pr["_topic"] = "kin.freefall"
    elif pr.get("outcome") == "o4": pr["_topic"] = "dyn.terminal"
for _pr in W15["problems"] + W15["exit"] + [w["_turn"][1] for w in W15["workedExamples"] if w.get("_turn")]: _topic(_pr)
