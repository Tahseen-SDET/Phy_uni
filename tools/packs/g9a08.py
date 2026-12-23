"""Grade 9, A8 (week 25 of the main path): Wheel and axle, gears, efficiency and tension (a new week, written in stage 4d
to the deeper standard). It has no older pack, so its id is the slot's code: g9-a8. Advanced Chapter 4. The wheel and
axle is a lever that keeps turning, so moments (A7) give its rule; gears trade speed for turning effect; efficiency
compares mechanical advantage with velocity ratio; tension in light strings is found from Newton's second law. Day 3
uses the pulley model with friction, whose strands carry the tension. Unit 7's mixed set ends the unit.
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

ENERGY = "A low gear gives you extra energy for climbing."
SUM = "If both ends of a string are pulled with 10 N, its tension is 20 N."
BIGMA = "A machine with a big mechanical advantage must be very efficient."

def _gears():
    s = "0.05"
    d = "a*n1/n2"
    return DIAG([-4.4, -2.9, 4.4, 2.2], [
        dict(circle=[f"=-{s}*n1", 0, f"={s}*n1"], c=1, fill=True), dict(circle=[f"={s}*n2", 0, f"={s}*n2"], c=2, fill=True),
        dict(dot=[f"=-{s}*n1", 0], c=1), dict(dot=[f"={s}*n2", 0], c=2),
        dict(line=[[f"=-{s}*n1", 0], [f"=-{s}*n1+{s}*n1*cos(a)", f"=-{s}*n1*sin(a)"]], c=1, w=4),
        dict(line=[[f"={s}*n2", 0], [f"={s}*n2-{s}*n2*cos({d})", f"=-{s}*n2*sin({d})"]], c=2, w=4),
        text("driver: {n1} teeth", [-2.2, -2.7], c=1), text("driven: {n2} teeth", [2.2, -2.7], c=2)],
        "Two gears touching at their rims, the driver on the left and the driven gear on the right, with sizes in proportion to their teeth. A mark on each shows how far it has turned; they turn in opposite directions.", w=340, h=200)

def _lifts():
    items = []
    for x, up in ((0, 1.6), (4.2, 2.3), (8.4, 0.9)):
        items += [dict(box=[x - 0.6, -0.5, 1.2, 1.0], c=4, fill=True), arrow([x, 0.5], [x, 0.5 + up], c=1), arrow([x, -0.5], [x, -2.1], c=2)]
    items += [text("tension", [0.25, 1.5], c=1, anchor="start"), text("weight", [0.25, -1.6], c=2, anchor="start"),
              text("at rest", [0, -2.7], c=4), text("speeding up", [4.2, -2.7], c=4), text("speeding up", [8.4, -2.7], c=4), text("upwards", [4.2, -3.5], c=4), text("downwards", [8.4, -3.5], c=4)]
    return DIAG([-1.6, -3.8, 10.2, 3.0], items,
                "The same box hanging from a string three times, with the same weight arrow. At rest the tension arrow equals the weight; speeding up upwards it is longer; speeding up downwards it is shorter.",
                caption="The weight never changes. The tension is bigger or smaller when the box speeds up.", w=330, h=180)

def _trolleys():
    return DIAG([-0.6, -1.3, 9.0, 1.7], [
        dict(line=[[-0.4, 0], [8.8, 0]], c=4, w=3), dict(box=[0, 0.05, 1.8, 1.1], c=1, fill=True, label="2.0 kg"), dict(box=[4.4, 0.05, 2.2, 1.1], c=1, fill=True, label="4.0 kg"),
        dict(line=[[1.8, 0.6], [4.4, 0.6]], c=4, w=2), arrow([1.85, 0.6], [2.75, 0.6], c=3), arrow([4.35, 0.6], [3.45, 0.6], c=3), text("tension T", [3.1, 1.15], c=3),
        arrow([6.6, 0.6], [8.6, 0.6], c=2), text("12 N", [7.8, 1.0], c=2)],
        "A 2.0 kg trolley joined by a string to a 4.0 kg trolley, which is pulled to the right with 12 N. The string pulls the 2.0 kg trolley forwards and the 4.0 kg trolley back, with equal tension.",
        caption="The string pulls equally on both trolleys, in opposite directions.", w=320, h=120)

A8 = pack2("A8", sim="pulley", covers=["en.gears", "dyn.tension"], prereq=["en.machines", "dyn.newton2"],
  outcomes=["I can explain why a wheel and axle multiplies force, and find its ideal effort from the two radii.",
            "I can use tooth numbers to find how a pair of gears changes speed, direction and turning effect.",
            "I can calculate a machine's efficiency from work or from its mechanical advantage and velocity ratio.",
            "I can find the tension in a string that holds, lifts or pulls objects."],
  hook="A cyclist reaches a steep hill and changes to a low gear. The pedals suddenly feel easy, but her legs spin fast and the cycle only crawls. What did the gears change, and what couldn't they change?",
  reveal="In a low gear the back wheel turns less for each turn of the pedals, so she moves less far with each push but pushes the road harder. The gears trade distance for force. They can't change the energy needed to climb the hill: her legs still do at least that much work, just in more, easier pushes.",
  core="A **wheel and axle** is a lever that keeps turning: an effort at the big radius $R$ balances a bigger load at the small radius $r$, with an ideal mechanical advantage of $R/r$. **Gears** trade speed for turning effect in the ratio of their teeth. A real machine's **efficiency** is useful work out ÷ work in, which equals mechanical advantage ÷ velocity ratio. The pull in a light string, its **tension**, is the same all along it.",
  chapter=[
    SEC("The wheel and axle",
        "A steering wheel, a screwdriver, a round tap and the windlass over a well are all a **wheel and axle**: a big wheel fixed to a thin axle, so that both turn together. Think of it as a lever that never runs out of turn. The effort acts at the wheel's radius $R$ and the load at the axle's radius $r$. When the moments balance, effort × $R$ = load × $r$, so the ideal mechanical advantage is $R/r$. The price is distance: in one turn the effort moves round the big circle while the load moves only round the small one.",
        explore=EXPLORE([("R", "Wheel radius", 0.2, 0.6, 0.1, 0.4, "m"), ("r", "Axle radius", 0.05, 0.15, 0.05, 0.1, "m")],
            DIAG([-4.0, -5.0, 6.2, 3.3], [
                dict(circle=[0, 0, "=5*R"], c=4), dict(circle=[0, 0, "=5*r"], c=4, fill=True), dict(dot=[0, 0], c=4), dict(line=[["=-5*r", 0], ["=-5*r", -3.4]], c=1, w=2),
                dict(box=["=-5*r-0.95", -4.7, 1.9, 1.3], c=1, fill=True, label="300 N"),
                arrow(["=5*R", 0], ["=5*R", "=-0.5-4.4*r/R"], c=2), text("effort", ["=5*R+0.25", -0.9], c=2, anchor="start")],
                "A large wheel fixed to a small axle. A 300 N load hangs from a rope round the axle on the left, and the effort pulls down at the rim of the wheel on the right. The effort arrow is shorter when the wheel is bigger or the axle is thinner.", w=330, h=230),
            readout=[("Ideal effort", "300*r/R", "N"), ("Mechanical advantage", "R/r", "")],
            title="A big wheel on a small axle", text="Make the wheel bigger, or the axle thinner, and the effort falls.")),
    SEC("Gears",
        "Gears are toothed wheels that mesh, so the teeth can't slip: for every tooth of the **driver** that passes, one tooth of the **driven** gear passes too. If the driver has 20 teeth and the driven gear 40, the driven gear makes half a turn for each turn of the driver, in the opposite direction. It turns more slowly, but with twice the turning effect. A big gear driving a small one does the reverse: more speed, less turning effect. A cycle's chain joins two gears so that they turn the *same* way.",
        explore=EXPLORE([("n1", "Driver teeth", 10, 40, 10, 20, ""), ("n2", "Driven teeth", 10, 40, 10, 40, ""), ("a", "Turn the driver", 0, 360, 30, 90, "°")], _gears(),
            readout=[("Driver has turned", "a/360", "turns"), ("Driven gear has turned", "a/360*n1/n2", "turns"), ("Turning effect", "n2/n1", "times")],
            title="Turn a pair of gears", text="Turn the driver once round, then try different teeth.")),
    SEC("Efficiency, two ways",
        "A machine's **velocity ratio** (VR) is effort distance ÷ load distance. It depends only on the machine's shape: $R/r$ for a wheel and axle, or the number of supporting strands for a pulley system. The mechanical advantage also depends on friction, so it is always a little less than the velocity ratio. **Efficiency** is useful work out ÷ work in, and because work is force × distance this is the same as MA ÷ VR. When machines work one after another, multiply their efficiencies: 0.90 and then 0.80 gives 0.72, or 72%."),
    SEC("Tension in a string",
        "A string can only pull. If it is light, it pulls equally hard on whatever is at each end, and that pull is its **tension**. For a lamp hanging still, the tension equals the weight. To make a load speed up on its way up, the tension must be bigger than the weight: $T - mg = ma$. If it speeds up downwards, the tension is smaller. At a steady speed, up or down, the tension equals the weight again. In a pulley system without friction the tension is the same in every strand, which is why the strands share the load equally.",
        figure=_lifts()),
    SEC("Objects joined by a string",
        "Pull two trolleys joined by a string and they speed up together. First treat them as one object to find the acceleration: resultant force ÷ total mass. Then look at the trailing trolley alone: only the string pulls it, so the tension is its own mass times that acceleration. The tension is less than your pull, because your pull must also speed up the front trolley.",
        figure=_trolleys())],
  points=["Wheel and axle: ideal MA = wheel radius ÷ axle radius.",
          "Gears: turns of driven gear = turns of driver × driver teeth ÷ driven teeth.",
          "A slower driven gear has a bigger turning effect; meshed gears turn in opposite directions.",
          "Efficiency = useful work out ÷ work in = MA ÷ VR, always below 100% for a real machine.",
          "A light string has the same tension all along. For a lifted load, $T - mg = ma$."],
  eqs=[("\\text{MA} = \\dfrac{R}{r}", "Ideal wheel and axle: wheel radius ÷ axle radius."),
       ("\\text{efficiency} = \\dfrac{\\text{useful work out}}{\\text{work in}} = \\dfrac{\\text{MA}}{\\text{VR}}", "Times 100 for a percentage."),
       ("T = m(g + a)", "Tension in a string lifting a mass with an upward acceleration $a$.")],
  mis=[(ENERGY, "Gears can't create energy. A low gear lets you push with a smaller force, but you must turn the pedals more times to climb the same hill."),
       (SUM, "The tension is 10 N. If one end were tied to a wall, the wall would pull with 10 N too: a string always pulls equally at both ends."),
       (BIGMA, "They are different things. A windlass can multiply force ten times and still waste a third of your work as heat.")],
  worked=[
    WX("A windlass over a well", "A windlass has a crank handle that turns in a circle of radius 0.40 m, fixed to an axle of radius 0.080 m. What is the ideal effort to raise a 150 N bucket, and how far does the hand move to raise it 1.0 m?",
       [STEP("plan", "Find the mechanical advantage, $R/r$. Use it for the force, and again for the distance."),
        STEP("choose", "MA $= 0.40/0.080 = 5.0$."),
        STEP("solve", "Effort $= 150/5.0 = 30$ N."),
        STEP("solve", "The hand moves $5.0 \\times 1.0 = 5.0$ m."),
        STEP("check", "Work in $= 30 \\times 5.0 = 150$ J; work out $= 150 \\times 1.0 = 150$ J. Equal, as for any ideal machine.")],
       "30 N; 5.0 m", slip="Dividing the radii the wrong way round and getting an effort bigger than the load."),
    WX("Cycle gears", "A cycle's front gear has 48 teeth and the chosen rear gear has 16. The back wheel is 2.1 m round its rim. How far does the cycle go for one turn of the pedals? What about a 32-tooth rear gear?",
       [STEP("plan", "Find the turns of the wheel from the teeth, then multiply by the distance for each turn."),
        STEP("choose", "Turns of the wheel $= 48/16 = 3.0$."),
        STEP("solve", "Distance $= 3.0 \\times 2.1 = 6.3$ m."),
        STEP("solve", "With 32 teeth: $48/32 = 1.5$ turns, so $1.5 \\times 2.1 = 3.2$ m."),
        STEP("check", "Half the distance for each turn of the pedals: a lower gear, with about twice the push on the road.")],
       "6.3 m; 3.2 m", slip="Dividing the rear teeth by the front teeth."),
    WX("How efficient is it?", "A real windlass has a velocity ratio of 5.0. It takes an effort of 40 N to raise a 150 N bucket. How efficient is it?",
       [STEP("plan", "Find the actual mechanical advantage and compare it with the velocity ratio."),
        STEP("choose", "MA $= 150/40 = 3.75$."),
        STEP("solve", "Efficiency $= 3.75/5.0 = 0.75$, or 75%."),
        STEP("check", "Raise the bucket 1.0 m: work out $= 150$ J, work in $= 40 \\times 5.0 = 200$ J. $150/200 = 75\\%$, the same. The other 50 J warms the bearings.")],
       "75%", slip="Using the ideal effort of 30 N instead of the real one."),
    WX("Two trolleys", "A 4.0 kg trolley is joined by a light string to a 2.0 kg trolley behind it. You pull the front trolley with 12 N along a smooth, level bench. What is the tension in the string?",
       [STEP("plan", "Find the acceleration of the pair, then use the trailing trolley alone."),
        STEP("draw", "Mark the forces along the bench.", _trolleys()),
        STEP("choose", "Together: $a = 12/(4.0 + 2.0) = 2.0$ m/s²."),
        STEP("solve", "Only the string pulls the 2.0 kg trolley: $T = 2.0 \\times 2.0 = 4.0$ N."),
        STEP("check", "The front trolley feels $12 - 4.0 = 8.0$ N, and $8.0/4.0 = 2.0$ m/s². The same acceleration, so it fits.")],
       "4.0 N",
       your_turn=(3, N(2, "o4", "Finish the calculation: what is the tension in the string?", 4, "N", "2*12/6",
           ["Look at the 2.0 kg trolley on its own.", "Only the string pulls it forwards.", "$T = ma = 2.0 \\times 2.0$.", "4.0 N."],
           "$T = 2.0 \\times 2.0 = 4.0$ N.")))],
  problems=[
    # ---- Day 1: the wheel and axle ----
    D(1, N(1, "o1", "A wheel of radius 0.30 m is fixed to an axle of radius 0.050 m. What is its ideal mechanical advantage?", 6, "", "0.3/0.05",
      ["MA = wheel radius ÷ axle radius.", "$0.30/0.050$.", "6.", "6, with no unit."],
      "MA $= 0.30/0.050 = 6$.")),
    D(1, N(1, "o1", "A windlass with an ideal mechanical advantage of 8 raises a 360 N bucket. What effort does it need, if there is no friction?", 45, "N", "360/8",
      ["MA = load ÷ effort.", "Effort = load ÷ MA.", "$360/8$.", "45 N."],
      "Effort $= 360/8 = 45$ N.")),
    D(1, C(1, "o1", "Why does a screwdriver with a fat handle turn a stiff screw more easily?",
      [("Your push acts further from the centre, so its moment is bigger", "Yes: the handle is the wheel and the blade is the axle."), ("A fat handle weighs more, so it pushes down harder on the screw", "Weight isn't what turns the screw."),
       ("A fat handle turns the screw further for each turn of your hand", "Handle and blade turn together, through the same angle."), ("It stores up energy, which is let out into the screw", "The handle stores no energy.")],
      ["Which part is the wheel, and which is the axle?", "The handle is the wheel; the blade is the axle.", "What happens to the moment when the radius grows?", "It grows, for the same push."],
      "A bigger radius gives your push a bigger moment.")),
    D(1, N(2, "o1", "A windlass has a wheel of radius 0.36 m and an axle of radius 0.090 m. What length of rope must you pull from the wheel to raise the load by 0.50 m?", 2, "m", "0.5*0.36/0.09",
      ["Find how many times bigger the wheel is than the axle.", "$0.36/0.090 = 4.0$.", "The effort moves 4.0 times as far as the load.", "$4.0 \\times 0.50 = 2.0$ m."],
      "$4.0 \\times 0.50 = 2.0$ m of rope.")),
    D(1, S(2, "o1", "Karan finds the effort for a windlass with $R = 0.50$ m and $r = 0.10$ m raising 200 N. Which line is wrong?",
      ["The moments balance: effort × $R$ = load × $r$.", "MA $= R/r = 0.50/0.10 = 5$.", "Effort = load × MA $= 200 \\times 5 = 1000$ N.", "The hand moves 5 times as far as the load."], 2,
      "Line 3 should divide: effort = load ÷ MA = 200/5 = 40 N. A mechanical advantage of 5 makes the effort smaller.",
      ["Should the effort be bigger or smaller than the load here?", "Smaller: the MA is 5.", "MA = load ÷ effort, so effort = load ÷ MA.", "Line 3: $200/5 = 40$ N."],
      "Line 3: effort $= 200/5 = 40$ N.")),
    D(1, C(2, "o1", "A well's windlass is hard to turn. Which change would make it easier?",
      [("Fit a longer crank handle, or a thinner axle", "Yes: both make $R/r$ bigger."), ("Fit a shorter crank handle and a thicker axle", "Both make $R/r$ smaller."),
       ("Use a longer rope with the same handle and axle", "The rope's length doesn't change the radii."), ("Wind the rope round the axle the other way", "That only changes the direction of turning.")],
      ["What sets the mechanical advantage?", "$R/r$.", "How can you make $R/r$ bigger?", "Bigger $R$ or smaller $r$."],
      "A longer handle or a thinner axle raises $R/r$.")),
    D(1, N(3, "o1", "A windlass's axle has a radius of 0.080 m. You turn the handle once every 2.0 s. How fast does the bucket rise?", 0.251, "m/s", "2*pi*0.08/2",
      ["In one turn, how much rope winds onto the axle?", "One circumference: $2\\pi \\times 0.080 = 0.50$ m.", "That takes 2.0 s.", "$0.50/2.0 = 0.25$ m/s."],
      "One turn winds in $2\\pi \\times 0.080 = 0.50$ m in 2.0 s: 0.25 m/s."), ch=True),
    # ---- Day 2: gears, and efficiency ----
    D(2, N(1, "o2", "A driver gear with 40 teeth turns a gear with 10 teeth. How many turns does the small gear make for each turn of the driver?", 4, "", "40/10",
      ["The same number of teeth pass on both gears.", "40 teeth pass in one turn of the driver.", "$40/10$.", "4 turns."],
      "$40/10 = 4$ turns.")),
    D(2, C(2, "o2", "Three gears mesh in a row: A turns B, and B turns C. Gear A turns clockwise. Which way does C turn?",
      [("Clockwise, the same way as A", "Yes: each meshing reverses the direction, and two reversals bring it back."), ("Anticlockwise, the opposite way to A", "That is gear B."),
       ("It depends on how many teeth B has", "B's teeth don't change the direction."), ("It can't turn, because the gears lock", "In a row they turn freely; three gears lock only if each one meshes with both the others.")],
      ["Which way does B turn?", "Anticlockwise, opposite to A.", "Which way does C turn?", "Opposite to B: clockwise."],
      "A clockwise, B anticlockwise, C clockwise.")),
    D(2, N(3, "o2", "A cyclist turns her pedals 60 times a minute. The front gear has 44 teeth and the rear gear 22. The back wheel is 2.0 m round its rim. How fast is she going?", 4, "m/s", "60*44/22*2/60",
      ["Turns of the wheel for each turn of the pedals: $44/22 = 2.0$.", "So the wheel turns 120 times a minute, or 2.0 times a second.", "Each turn is 2.0 m.", "$2.0 \\times 2.0 = 4.0$ m/s."],
      "2.0 turns a second × 2.0 m = 4.0 m/s.")),
    D(2, C(2, "o2", "A cyclist wants the easiest pedalling for a steep hill. Which gears should she choose, and what is the cost?",
      [("Small front, large rear; more turns of the pedals", "Yes: a big push on the road, but a short distance for each turn."), ("Large front, small rear; more turns of the pedals", "That is a high gear, which is hard to push uphill."),
       ("Small front, large rear; there is no cost at all", "Each turn of the pedals takes her less far.", ENERGY), ("Large front, small rear; there is no cost at all", "That is a high gear, and every gear has a cost.")],
      ["Which gear makes the wheel turn least for each pedal turn?", "Small front, large rear.", "What happens to the distance for each turn of the pedals?", "It is shorter, so she must turn them more times."],
      "Small front and large rear: an easier push, but more turns.")),
    D(2, N(1, "o3", "You do 600 J of work turning a winch, and it does 450 J of useful work lifting a crate. What is its efficiency, as a percentage?", 75, "%", "100*450/600",
      ["Efficiency = useful work out ÷ work in.", "$450/600$.", "0.75.", "75%."],
      "$450/600 = 75\\%$.")),
    D(2, N(2, "o3", "A chain hoist has a velocity ratio of 8. It lifts a 480 N engine with an effort of 75 N. What is its efficiency, as a percentage?", 80, "%", "100*(480/75)/8",
      ["Find the mechanical advantage: $480/75 = 6.4$.", "Efficiency = MA ÷ VR.", "$6.4/8 = 0.80$.", "80%."],
      "MA $= 6.4$, so the efficiency is $6.4/8 = 80\\%$.")),
    D(2, N(3, "o3", "An electric motor that is 85% efficient drives a winch that is 70% efficient. How much electrical energy is needed to lift a 200 N load by 6.0 m?", 2017, "J", "200*6/(0.85*0.7)",
      ["Useful work: $200 \\times 6.0 = 1200$ J.", "Multiply the efficiencies: $0.85 \\times 0.70 = 0.595$.", "Energy in × 0.595 = 1200 J.", "$1200/0.595 \\approx 2020$ J."],
      "$1200/0.595 \\approx 2020$ J."), ch=True),
    # ---- Day 3: the pulley model with friction, and tension ----
    MODEL(N(1, "o3", "In the model, set the load to 120 N, 4 supporting strands and 25% friction. What effort does it show? Check it: ideal effort ÷ efficiency.", 40, "N", "120/4/0.75",
      ["Read the effort pill.", "Ideal effort: $120/4 = 30$ N.", "The efficiency is 75%, so divide by 0.75.", "$30/0.75 = 40$ N, as the model shows."],
      "$30/0.75 = 40$ N.")),
    MODEL(N(2, "o3", "Set the load to 90 N, 3 strands and 25% friction. How much work do you do on the rope to raise the load by 1.0 m?", 120, "J", "90/3/0.75*3",
      ["The model shows an effort of 40 N.", "It also shows how far the effort moves: 3 m for each metre.", "Work in $= 40 \\times 3.0$.", "120 J: 90 J lifts the load, and 30 J warms the pulleys."],
      "Work in $= 40 \\times 3.0 = 120$ J, for 90 J of useful work: 75% efficient.")),
    D(3, N(1, "o4", "A 3.0 kg lamp hangs still from a light cord. What is the tension in the cord? Take g = 9.8 m/s².", 29.4, "N", "3*9.8",
      ["The lamp is at rest, so the forces balance.", "Tension = weight = $mg$.", "$3.0 \\times 9.8$.", "29 N."],
      "$T = 3.0 \\times 9.8 = 29$ N.")),
    D(3, N(2, "o4", "A crane's cable lifts a 10 kg box so that it speeds up at 1.2 m/s² upwards. What is the tension in the cable? Take g = 9.8 m/s².", 110, "N", "10*(9.8+1.2)",
      ["Resultant force = $ma$, upwards.", "$T - mg = ma$.", "$T = 98 + 12$.", "110 N."],
      "$T = 10 \\times (9.8 + 1.2) = 110$ N.")),
    D(3, C(2, "o4", "In a tug-of-war, two teams each pull on the rope with 500 N, and nobody moves. What is the tension in the rope?",
      [("500 N", "Yes: a string pulls equally at both ends, here with 500 N."), ("1000 N", "Adding the two pulls counts the tension twice.", SUM),
       ("0 N, because the pulls cancel", "The resultant force on the rope is zero, but the rope is tight."), ("250 N, shared between the teams", "Each team feels the rope's full 500 N.")],
      ["Imagine one end tied to a wall instead. How hard would the wall pull?", "500 N, to keep the rope still.", "Would the rope feel any different?", "No: the tension is 500 N."],
      "500 N, just as if one end were tied to a wall.")),
    D(3, X(3, "o4", "A thread can just hold a 1 kg mass hanging still. Explain why it may snap if you jerk the mass upwards.",
      "While the mass hangs still the forces on it balance, so the tension equals its weight, about 9.8 N, and the thread can just hold that. To jerk the mass upwards you must give it an upward acceleration, which needs a resultant force upwards. The tension must then be bigger than the weight: $T = m(g + a)$. A sudden jerk means a big acceleration, so the tension goes well above what the thread can stand, and it snaps.",
      ["Says that at rest the tension equals the weight.", "Says speeding up upwards needs a resultant force upwards.", "Says the tension must then be bigger than the weight, T = m(g + a).", "Says a jerk means a big acceleration, so a big tension."],
      ["What is the tension while the mass hangs still?", "What does Newton's second law say about speeding up upwards?", "Which force must grow?", "How big is the acceleration in a sudden jerk?"],
      "The tension must exceed the weight to speed the mass up: $T = m(g + a)$, and a jerk makes $a$ large.")),
    D(3, N(3, "o4", "A light string runs over a smooth, light pulley with a 3.0 kg mass on one end and a 2.0 kg mass on the other. You let go. What is the tension in the string? Take g = 9.8 m/s².", 23.5, "N", "2*(9.8+9.8*(3-2)/(3+2))",
      ["The masses speed up together. The resultant force is the difference in weights: $1.0 \\times 9.8 = 9.8$ N.", "$a = 9.8/5.0 = 1.96$ m/s².", "The 2.0 kg mass speeds up upwards: $T = m(g + a)$.", "$2.0 \\times 11.76 = 23.5$ N."],
      "$a = 1.96$ m/s², so $T = 2.0 \\times (9.8 + 1.96) = 23.5$ N: between the two weights."), ch=True),
    # ---- Day 4: a cycle's gears ----
    D(4, DATA(2, "o2", "Use your own table: plot the distance for one turn of the pedals (up) against front teeth ÷ rear teeth (across), and find the gradient of the best straight line through the origin. What does it tell you about the back wheel?", "slope0", 0, 1, 2.07, "m",
      ["Plot distance on the vertical axis and the gear ratio on the horizontal axis.", "Draw the best straight line through the origin, or use the data notebook's proportional fit.", "A ratio of 1 means one turn of the wheel for one turn of the pedals.", "The gradient is {value} m: the distance round the wheel."],
      "From the data, the gradient is {value} m. It is the wheel's circumference, the distance rolled in one turn.", tol=0.05)),
    TOOL(C(2, "o2", "Which statement does the table support?",
      [("Doubling the rear teeth halves the distance", "Yes: 14 to 28 teeth takes 6.3 m down to 3.15 m."), ("Doubling the rear teeth doubles the distance", "Compare 14 and 28 teeth: the distance gets smaller."),
       ("Adding 7 rear teeth always takes off the same distance", "From 14 to 21 it falls by 2.1 m, but from 21 to 28 by only 1.05 m."), ("The distance doesn't depend on the rear teeth", "It changes in every row.")],
      ["Find two rows where the teeth double.", "14 and 28 teeth.", "What happens to the distance?", "It halves, from 6.3 m to 3.15 m: inverse proportion."],
      "Doubling the rear teeth from 14 to 28 halves the distance: they are inversely proportional."),
      table=TABLE([("Rear gear", "teeth"), ("Distance for one pedal turn", "m")], [[14, 6.30], [21, 4.20], [28, 3.15], [42, 2.10]], caption="A front gear with 42 teeth and a wheel 2.1 m round.")),
    D(4, M("The graph shows the efficiency of one pulley system as it lifts different loads.",
      [N(2, "o3", "The system has a velocity ratio of 4. What effort does it need to lift a 100 N load?", 41.7, "N", "100/(0.6*4)",
         ["Read the efficiency at 100 N: 60%.", "MA = efficiency × VR $= 0.60 \\times 4 = 2.4$.", "Effort = load ÷ MA $= 100/2.4$.", "42 N."],
         "MA $= 0.60 \\times 4 = 2.4$, so the effort is $100/2.4 = 42$ N."),
       C(3, "o3", "Why is the system more efficient with bigger loads?",
         [("Lifting the pulley block is a smaller share of the work", "Yes: the block weighs the same whatever the load, so it matters less and less."),
          ("There is no friction at all when the load is a heavy one", "Friction doesn't vanish; it usually grows a little."),
          ("The velocity ratio gets bigger as the load gets heavier", "The velocity ratio depends only on the strands."),
          ("A heavy load has more energy, so it helps to lift itself", "Loads don't lift themselves.")],
         ["What else must the effort lift, besides the load?", "The moving pulley block.", "Does its weight change when the load does?", "No, so it matters less when the load is big."],
         "The moving block's weight is fixed, so it is a smaller share of the work when the load is big.")],
      figure=PLOT((0, 400, "load (N)", 100), (0, 100, "efficiency (%)", 20), [dict(curve="90*x/(x+50)", c=1, **{"from": 0, "to": 400}), dict(points=[[50, 45], [100, 60], [200, 72], [300, 77.1], [400, 80]], c=1)],
                  "Efficiency against load for a pulley system. The curve rises quickly from zero to 60% at 100 N, then levels off, reaching 80% at 400 N.", w=320, h=200))),
    D(4, E(2, "o2", "Estimate how many times an adult cycle's wheel turns in a ride of 1 km.", 480, "", 2,
      ["How far does the wheel roll in one turn?", "Its circumference: a wheel about 0.7 m across is about 2.1 m round.", "$1000/2.1$.", "About 500 turns."],
      "$1000/2.1 \\approx 500$ turns.")),
    D(4, O(1, "o3", "Put these machines in order of efficiency, least efficient first.",
      ["100 J in, 40 J of useful work out", "200 J in, 100 J of useful work out", "50 J in, 35 J of useful work out", "400 J in, 360 J of useful work out"],
      ["Efficiency = useful work out ÷ work in.", "$40/100 = 40\\%$ and $100/200 = 50\\%$.", "$35/50 = 70\\%$ and $360/400 = 90\\%$.", "40%, 50%, 70%, 90%."],
      "40%, 50%, 70% and 90%.")),
    D(4, X(2, "o3", "You oil a rusty cycle chain and pedalling becomes easier. Which changes: the velocity ratio, the mechanical advantage, or both? Explain what happens to the efficiency.",
      "The velocity ratio depends only on the numbers of teeth, and oil doesn't change those, so it stays the same. Oil reduces friction, so a smaller push on the pedals gives the same push on the road: the mechanical advantage goes up. Efficiency is mechanical advantage ÷ velocity ratio, so it goes up too. Less of your work is wasted warming the chain.",
      ["Says the velocity ratio stays the same, because the teeth don't change.", "Says oil reduces friction.", "Says the mechanical advantage goes up.", "Says the efficiency goes up, because less work is wasted as heat."],
      ["What does the velocity ratio depend on?", "Does oil change the number of teeth?", "What does less friction do to the effort?", "Efficiency = MA ÷ VR: what happens to it?"],
      "The velocity ratio stays the same; less friction raises the mechanical advantage, so the efficiency rises.")),
    D(4, N(3, "o4", "A 10 kg sledge pulls a 5.0 kg sledge behind it on a light rope. You pull the front one with 60 N. Friction on the front sledge is 20 N and on the back one 10 N. What is the tension in the rope?", 20, "N", "5*(60-30)/15+10",
      ["Treat both as one object: the resultant force is $60 - 30 = 30$ N.", "$a = 30/15 = 2.0$ m/s².", "Back sledge alone: $T - 10 = 5.0 \\times 2.0$.", "$T = 20$ N."],
      "$a = 2.0$ m/s², so $T = 5.0 \\times 2.0 + 10 = 20$ N."), ch=True)],
  exit=[
    N(2, "o1", "A windlass has a wheel of radius 0.45 m and an axle of radius 0.090 m. What is the ideal effort to raise a 250 N load?", 50, "N", "250*0.09/0.45",
      ["MA $= R/r$.", "$0.45/0.090 = 5.0$.", "Effort $= 250/5.0$.", "50 N."],
      "MA 5.0, so the effort is $250/5.0 = 50$ N."),
    C(2, "o2", "A 12-tooth gear drives a 36-tooth gear. How does the driven gear compare with the driver?",
      [("A third of the speed, three times the turning effect", "Yes: slower, but with a bigger turning effect."), ("Three times the speed, a third of the turning effect", "That is a big gear driving a small one."),
       ("Three times the speed, three times the turning effect", "That would create energy.", ENERGY), ("The same speed, and the same turning effect", "Only equal gears do that.")],
      ["How many turns does it make for one turn of the driver?", "$12/36$: a third.", "What is gained when speed is lost?", "Turning effect: three times as much."],
      "A third of the speed, with three times the turning effect."),
    N(2, "o3", "A pulley system with a velocity ratio of 5 lifts a 300 N load with an effort of 80 N. What is its efficiency, as a percentage?", 75, "%", "100*(300/80)/5",
      ["MA $= 300/80 = 3.75$.", "Efficiency = MA ÷ VR.", "$3.75/5$.", "75%."],
      "$3.75/5 = 75\\%$."),
    N(2, "o4", "A rope pulls a 20 kg bucket upwards so that it speeds up at 0.70 m/s². What is the tension in the rope? Take g = 9.8 m/s².", 210, "N", "20*(9.8+0.7)",
      ["$T - mg = ma$.", "$T = m(g + a)$.", "$20 \\times 10.5$.", "210 N."],
      "$T = 20 \\times 10.5 = 210$ N.")],
  prediction=PRED("friction",
    "Two supporting strands hold up a 120 N load. You will raise the friction in the pulleys from 0% to 30%.",
    "The number of strands doesn't change, so the effort still moves 2 m for each metre the load rises: the velocity ratio stays at 2. But friction makes the effort bigger, 86 N instead of 60 N, so the mechanical advantage falls from 2.0 to 1.4 and the efficiency from 100% to 70%.",
    look="A pulley system lifts a load. The strands share its weight, so each one's tension is half the load here when there is no friction. The pills show the effort, the mechanical advantage and the efficiency.",
    output="ma", frm=0, to=30,
    caption="Friction raises the effort, so the mechanical advantage falls below the number of strands."),
  inv=INV("How does a cycle's gear change the distance it goes for one turn of the pedals?",
          "Gear ratio: front teeth ÷ rear teeth, for six different gears", "Distance rolled (m) for one full turn of the pedals",
          ["The same cycle, with the same tyre pressure", "Level ground, in a straight line", "The chain kept tight, so the wheel can't roll on ahead of the pedals"],
          ["With the cycle standing still, count the teeth on the front gear and on each rear gear.", "Choose a gear, and start with one pedal straight down. Mark the ground under the back wheel's axle.",
           "Walk the cycle slowly *backwards*. The pedals turn backwards too. Stop when the same pedal is straight down again, and mark the ground.", "Measure the distance between the marks.",
           "Repeat for six gears. Work out front teeth ÷ rear teeth for each."],
          "Count the teeth only while the cycle is still, and keep fingers, laces and loose clothes away from the chain. Work away from traffic. No cycle with gears? Use the sample readings, or measure one gear on several cycles.",
          [("Front teeth ÷ rear teeth", ""), ("Distance for one pedal turn", "m")],
          "Plot the distance against the gear ratio. A straight line through the origin shows that they are proportional, and the gradient is the distance round the wheel. Check it by rolling the wheel once along a tape measure."),
  sample=[[1.50, 3.08], [1.75, 3.65], [2.00, 4.12], [2.33, 4.85], [2.63, 5.42], [3.00, 6.22]],
  vocab=[("Wheel and axle", "A large wheel fixed to a thinner axle, so that both turn together."),
         ("Gear", "A toothed wheel that turns another by meshing with its teeth."),
         ("Driver", "In a pair of gears, the one that turns the other."),
         ("Velocity ratio", "The distance the effort moves ÷ the distance the load moves."),
         ("Efficiency", "Useful work out ÷ work in, often given as a percentage."),
         ("Tension", "The pull in a stretched string or rope.")],
  judge=J("Two people hold the ends of a rope, and each pulls with 200 N. Nobody moves.",
          "Asha: “There are two pulls of 200 N, so the tension in the rope is 400 N.”",
          "Ben: “The tension is 200 N. It would be the same if one of them let go and tied that end to a tree.”",
          "b", "Ben is right. The tree would pull back with 200 N, just as the other person does. The tension is the pull at either end, not the sum of the two.", SUM),
  puzzle=("In a clock, the minute hand goes round 12 times while the hour hand goes round once. You have small gears with 10 teeth, and bigger ones with 30 and 40 teeth. How can you join them to slow the turning down by 12 times?",
          "Use two pairs, one after the other. A 10-tooth gear drives the 30-tooth gear, which slows the turning by 3 times. Fix another 10-tooth gear to the same axle as the 30-tooth one, and let it drive the 40-tooth gear, which slows it by 4 times. Together that is $3 \\times 4 = 12$. Two meshings also reverse the direction twice, so the hour hand turns the same way as the minute hand."),
  toolkit=("Handling information", "Physics information comes as words, tables, graphs and equations, and you need to move between them. In a table, compare rows where one quantity doubles: if the other doubles too, they are proportional; if it halves, they are inversely proportional. Then check a third row before you trust the pattern."),
  unit_set=dict(title="Unit 7 review: machines and turning forces", intro="Mixed problems from the unit: levers, pulleys and ramps, moments and stability, gears, efficiency and tension. Several need ideas from more than one week. Take g = 9.8 m/s².",
    problems=[
      N(1, "unit", "In a nutcracker, the nut is 3.0 cm from the hinge and you squeeze 15 cm from the hinge with 40 N. How big is the force on the nut?", 200, "N", "40*15/3",
        ["The hinge is the fulcrum.", "Load × 3.0 = 40 × 15.", "$600/3.0$.", "200 N."],
        "$40 \\times 15/3.0 = 200$ N.", topic="en.levers"),
      N(1, "unit", "A 250 N box is pushed up a smooth ramp 3.0 m long to a platform 0.90 m high. What is the ideal effort?", 75, "N", "250*0.9/3",
        ["Effort × ramp length = weight × height.", "Effort × 3.0 = 250 × 0.90.", "$225/3.0$.", "75 N."],
        "$250 \\times 0.90/3.0 = 75$ N.", topic="en.machines"),
      N(2, "unit", "A uniform beam 1.0 m long weighs 5.0 N and is pivoted 0.20 m from its left end. What load on the left end balances it?", 7.5, "N", "5*0.3/0.2",
        ["The beam's weight acts at its middle.", "That is $0.50 - 0.20 = 0.30$ m from the pivot.", "$W \\times 0.20 = 5.0 \\times 0.30$.", "7.5 N."],
        "$W = 1.5/0.20 = 7.5$ N.", topic="dyn.moments"),
      C(1, "unit", "Why should you fill the bottom shelves of a tall bookcase before the top ones?",
        [("It keeps the centre of gravity low, so it is harder to topple", "Yes: it can tilt further before its weight acts outside the base."), ("It makes the whole bookcase lighter, so the floor holds it", "The books weigh the same on any shelf."),
         ("It moves the centre of gravity outside the base of the bookcase", "Outside the base it would topple."), ("It makes the moments of the books about the top shelf bigger", "What matters is the tilt about the bottom edge.")],
        ["What decides whether it topples?", "Whether the line of its weight stays inside the base.", "How does a low centre of gravity help?", "It can tilt further before that happens."],
        "A low centre of gravity makes it more stable.", topic="dyn.cog"),
      N(2, "unit", "A motor turns a 12-tooth gear 300 times a minute. It drives a 60-tooth gear on a winch. How many turns does the winch make in a minute?", 60, "", "300*12/60",
        ["The driven gear has five times as many teeth.", "So it turns five times more slowly.", "$300 \\times 12/60$.", "60 turns a minute."],
        "$300 \\times 12/60 = 60$ turns a minute.", topic="en.gears"),
      N(3, "unit", "A winch that is 80% efficient raises a 640 N load at a steady 0.25 m/s. What power must be supplied to it?", 200, "W", "640*0.25/0.8",
        ["Useful power: force × speed.", "$640 \\times 0.25 = 160$ W.", "Power in × 0.80 = 160 W.", "200 W."],
        "$160/0.80 = 200$ W.", topic="en.efficiency"),
      N(2, "unit", "A 500 kg lift speeds up downwards at 0.80 m/s². What is the tension in its cable?", 4500, "N", "500*(9.8-0.8)",
        ["The resultant force is downwards: $mg - T = ma$.", "$T = m(g - a)$.", "$500 \\times 9.0$.", "4500 N, less than its weight of 4900 N."],
        "$T = 500 \\times (9.8 - 0.80) = 4500$ N.", topic="dyn.tension"),
      X(3, "unit", "“With enough pulleys, levers and gears you could build a machine that does more work than you put in.” Explain what is wrong with this, using mechanical advantage and velocity ratio.",
        "A machine can multiply force, and enough pulleys or gears can multiply it enormously. But the velocity ratio grows as well: the effort has to move correspondingly further. For an ideal machine the mechanical advantage equals the velocity ratio, so the work out equals the work in. In a real one friction makes the mechanical advantage smaller than the velocity ratio, so the useful work out is always less than the work in. Joining machines together multiplies their efficiencies, each below 100%, so it only wastes more.",
        ["Says machines can multiply force.", "Says the effort then has to move further (a bigger velocity ratio).", "Says that at best work out = work in, when MA = VR.", "Says friction makes the efficiency less than 100%, and adding machines lowers it further."],
        ["What can a machine multiply?", "What happens to the distance the effort moves?", "How do MA and VR compare for an ideal machine, and for a real one?", "So can the work out ever be more than the work in?"],
        "Force can be multiplied, but only by moving the effort further: at best MA = VR and work out = work in, and friction makes it less.", topic="en.machines")]))

# Mastery: o1 and o2 count towards the wheel and axle, and gears (the default); o3 towards efficiency; o4 towards tension.
def _topic(pr):
    if pr.get("type") == "multi":
        for q in pr["parts"]: _topic(q)
    elif pr.get("outcome") == "o3": pr["_topic"] = "en.efficiency"
    elif pr.get("outcome") == "o4": pr["_topic"] = "dyn.tension"
for _pr in A8["problems"] + A8["exit"] + [w["_turn"][1] for w in A8["workedExamples"] if w.get("_turn")]: _topic(_pr)
