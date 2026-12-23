"""Grade 9, A7 (week 24 of the main path): Turning forces, moments and centre of gravity (a new week, written in stage 4d
to the deeper standard). It has no older pack, so its id is the slot's code: g9-a7. Advanced Chapter 3 and IGCSE
1.5.2-1.5.3. C12 (week 22) met levers through work and the lever rule; this week names the moment, balances beams with
the principle of moments, puts an object's own weight at its centre of gravity, and gives the two conditions for
equilibrium. The Day 3 animation is the new Moments and balance model. Several forces with an irregular card, and
stability, are the two Additional sections. No trigonometry: distances are at right angles or found by Pythagoras."""
import math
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

def support(x, y=0.0, c=4, h=0.7):
    """A small triangle under a beam, its tip at (x, y)."""
    return dict(line=[[x, y], [x - 0.4, y - h], [x + 0.4, y - h], [x, y]], c=c, w=2)

HEAVY = "The heavier side of a beam always goes down."
INSIDE = "An object's centre of gravity is always inside its material."
NORES = "If the forces on an object add up to zero, it must be in equilibrium."

def _spanner():
    return DIAG([-1.2, -1.6, 5.2, 2.3], [
        dict(line=[[0, 0], [4.2, 0]], c=4, w=8), dict(circle=[0, 0, 0.55], c=4, fill=True), dict(dot=[0, 0], c=4),
        arrow([4.0, 1.9], [4.0, 0.15], c=2), text("30 N", [4.2, 1.3], c=2, anchor="start"),
        arrow([0, -1.0], [4.0, -1.0], "0.25 m", c=1, at="mid", dy=2, w=2), dict(line=[[0, -0.6], [0, -1.2]], c=1, w=1.5), text("pivot", [-0.1, 0.9], c=4)],
        "A spanner on a nut. The nut is the pivot. A 30 N force pushes straight down on the end of the handle, 0.25 m from the nut.",
        caption="The force and the distance to the pivot are at right angles.", w=310, h=150)

def _beam_weight():
    return DIAG([-0.6, -1.9, 8.6, 1.9], [
        dict(line=[[0, 0], [8, 0]], c=4, w=6), support(3.0, -0.08), dict(dot=[4, 0], c=3),
        arrow([4.0, -0.1], [4.0, -1.6], c=3), text("rule's weight", [4.35, -1.3], c=3, anchor="start"),
        arrow([1.0, 1.7], [1.0, 0.12], c=2), text("load", [1.2, 1.3], c=2, anchor="start"),
        arrow([3.0, 0.65], [4.0, 0.65], c=3, w=2), arrow([3.0, 0.65], [1.0, 0.65], c=2, w=2), text("centre of gravity", [5.7, 0.55], c=3)],
        "A uniform rule balanced on a pivot to the left of its middle. The rule's weight acts at its middle, just to the right of the pivot, and a small load further out on the left balances it.",
        caption="All of the rule's weight acts at its centre of gravity, so it has a moment about an off-centre pivot.", w=330, h=150)

def _plank():
    return DIAG([-0.9, -2.3, 8.5, 2.6], [
        dict(line=[[0, 0], [7.6, 0]], c=4, w=6), arrow([0.3, -1.9], [0.3, -0.12], c=1), arrow([7.3, -1.9], [7.3, -0.12], c=1),
        text("push from A", [0.55, -1.5], c=1, anchor="start"), text("push from B", [7.05, -1.5], c=1, anchor="end"),
        dict(dot=[3.8, 0], c=2), arrow([3.8, 2.3], [3.8, 0.14], c=2), text("weight", [4.05, 1.7], c=2, anchor="start")],
        "A plank resting on two supports, A and B, at its ends. The plank's weight acts down at its middle; each support pushes up with half the weight.",
        caption="In equilibrium the upward pushes add up to the weight, and the moments about any point balance.", w=330, h=160)

def _box(px, deg, w=1.7, h=2.6):
    """A box tilted clockwise by deg about its lower right corner at (px, 0): its outline and its centre of gravity."""
    a = math.radians(deg); co, si = math.cos(a), math.sin(a)
    at = lambda u, v: [round(px + u * co + v * si, 3), round(-u * si + v * co, 3)]
    return [at(0, 0), at(-w, 0), at(-w, h), at(0, h), at(0, 0)], at(-w / 2, h / 2)

def _stability():
    items = [dict(line=[[-0.4, 0], [9.6, 0]], c=4, w=3)]
    for px, deg, c, t in ((2.4, 15, 1, "drops back"), (6.6, 44, 3, "topples")):
        out, cg = _box(px, deg)
        items += [dict(line=out, c=c, w=2.5), dict(dot=cg, c=2), arrow(cg, [cg[0], 0.06], c=2, w=2.5), text(t, [px, -0.6], c=c)]
    return DIAG([-0.6, -0.9, 9.8, 3.4], items,
                "Two tilted boxes, each standing on its lower right edge. The first is tilted a little: the line of its weight falls on the base side of that edge. The second is tilted further: the line falls beyond the edge.",
                caption="The arrow shows the line of the weight. Beyond the edge it stands on, the box topples.", w=330, h=165)

_T = "max(-9,min(9,6*(2.4-w*d)))"   # the beam's tilt in degrees; positive turns it anticlockwise

A7 = pack2("A7", sim="moments", covers=["dyn.moments", "dyn.cog"], prereq=["en.levers", "dyn.balanced"],
  outcomes=["I can calculate the moment of a force, force × perpendicular distance from the pivot, and say which way it turns.",
            "I can use the principle of moments to find the force or the distance that balances a beam.",
            "I can say what an object's centre of gravity is, and include a beam's own weight in a moments calculation.",
            "I can explain the two conditions for equilibrium and use them to find the pushes from two supports."],
  hook="Sit upright on a chair with your feet flat on the floor in front of you and your arms folded. Now try to stand up without leaning forward. Why can't you do it?",
  reveal="Your weight acts at your centre of gravity, somewhere near your stomach. When you sit upright that point is behind your feet, so as soon as you lift off, your weight turns you backwards about your feet and you sit down again. Leaning forward moves your centre of gravity over your feet, and then you can stand.",
  core="The turning effect of a force is its **moment**: force × perpendicular distance from the pivot, in newton metres (N m). A beam balances when the clockwise moments equal the anticlockwise moments: the **principle of moments**. An object's whole weight seems to act at one point, its **centre of gravity**. An object is in **equilibrium** when there is no resultant force on it *and* no resultant moment.",
  chapter=[
    SEC("The turning effect of a force",
        "Push a door near its hinges and it barely moves; push at the handle and it swings easily. A force can turn an object about a **pivot**, and its turning effect depends on how big it is *and* how far from the pivot it acts. This turning effect is the **moment** of the force: moment = force × perpendicular distance from the pivot, measured in **newton metres** (N m). A moment can be **clockwise** or **anticlockwise**.",
        figure=_spanner()),
    SEC("The perpendicular distance",
        "The distance that counts is measured from the pivot, at right angles to the line of the force. A 30 N push straight down on a level spanner 0.25 m long has a moment of $30 \\times 0.25 = 7.5$ N m. Push along the handle, straight at the nut, and nothing turns: the line of the force passes through the pivot, so the distance is zero. A newton metre isn't a joule, although both come from force × distance. In work the distance is *along* the force; in a moment it is at *right angles* to it."),
    SEC("The principle of moments",
        "When an object is balanced, the total clockwise moment about any pivot equals the total anticlockwise moment. This is the **principle of moments**, and week 22's lever rule is one use of it. A small force can balance a big one if it acts further out. Below, a 6 N weight hangs 0.4 m to the left of the pivot, giving 2.4 N m anticlockwise. Find different ways to balance it.",
        explore=EXPLORE([("w", "Right weight", 1, 10, 1, 3, "N"), ("d", "Right distance", 0.2, 1.0, 0.1, 0.4, "m")],
            DIAG([-5.0, -4.0, 5.0, 1.6], [
                dict(line=[[f"=-4.4*cos({_T})", f"=-4.4*sin({_T})"], [f"=4.4*cos({_T})", f"=4.4*sin({_T})"]], c=4, w=6), support(0, -0.1, h=1.4),
                arrow([f"=-1.6*cos({_T})", f"=-1.6*sin({_T})"], [f"=-1.6*cos({_T})", f"=-1.6*sin({_T})-1.5"], c=1), text("6 N", [f"=-1.6*cos({_T})", f"=-1.6*sin({_T})-2.05"], c=1),
                arrow([f"=4*d*cos({_T})", f"=4*d*sin({_T})"], [f"=4*d*cos({_T})", f"=4*d*sin({_T})-0.25*w"], c=2), text("{w} N", [f"=4*d*cos({_T})", f"=4*d*sin({_T})-0.25*w-0.55"], c=2)],
                "A beam on a pivot. A 6 N weight pulls down 0.4 m to the left; the chosen weight pulls down at the chosen distance to the right. The beam tilts towards the side with the bigger moment and is level when both are 2.4 N m.", w=340, h=190),
            readout=[("Anticlockwise moment", "2.4", "N m"), ("Clockwise moment", "w*d", "N m")],
            title="Balance the beam", text="The beam is level only when the two moments are equal.")),
    SEC("Centre of gravity",
        "Gravity pulls on every part of an object, but the pulls add up to one weight that seems to act at a single point, the **centre of gravity**. For a uniform rule it is at the middle, which is why the rule balances there on one finger. For a hammer it is close to the heavy head. For a ring it is at the centre, where there is no metal at all. If the pivot isn't under the centre of gravity, the object's own weight has a moment too, and you must count it.",
        figure=_beam_weight()),
    SEC("Equilibrium",
        "An object at rest that stays at rest is in **equilibrium**. Two things must be true. First, there is no resultant force, so it doesn't start to move off. Second, there is no resultant moment about any point, so it doesn't start to turn. You need both: push the two ends of a ruler with equal forces in opposite directions and the forces cancel, but the ruler spins. For a plank on two supports, the upward pushes add up to the total weight, and taking moments about one support gives the push from the other.",
        figure=_plank())],
  points=["Moment = force × perpendicular distance from the pivot, in N m.",
          "A force whose line passes through the pivot has no moment.",
          "Principle of moments: when balanced, total clockwise moment = total anticlockwise moment.",
          "An object's weight acts at its centre of gravity: the middle of a uniform beam.",
          "Equilibrium needs both: no resultant force and no resultant moment."],
  eqs=[("\\text{moment} = F \\times d", "Force × perpendicular distance from the pivot, in N m."),
       ("F_1 d_1 = F_2 d_2", "Principle of moments for a beam with one force on each side.")],
  mis=[(HEAVY, "It is the moment that counts, not the weight alone. A 4 N weight 1.0 m from the pivot (4 N m) beats a 10 N weight at 0.3 m (3 N m)."),
       (INSIDE, "The centre of gravity of a ring, a horseshoe or a hollow ball is in the empty space inside it."),
       (NORES, "Equal and opposite forces on different lines still turn an object. Equilibrium also needs the moments to balance.")],
  worked=[
    WX("A tight nut", "You push down with 30 N on a level spanner, 0.25 m from the nut. What is the moment? The nut needs 18 N m to turn. How far from the nut should you push with 60 N?",
       [STEP("plan", "Use moment = force × distance, then rearrange it to find a distance."),
        STEP("solve", "Moment $= 30 \\times 0.25 = 7.5$ N m, clockwise. Not enough."),
        STEP("choose", "For 18 N m with 60 N: $60 \\times d = 18$."),
        STEP("solve", "$d = 18/60 = 0.30$ m."),
        STEP("check", "Twice the force with a slightly longer distance gives a bit more than twice 7.5 N m. Sensible.")],
       "7.5 N m; 0.30 m from the nut", slip="Dividing the force by the distance."),
    WX("A tower crane", "A tower crane lifts a 20 000 N load at a distance of 30 m from its tower. The counterweight on the other side is 6.0 m from the tower. How heavy must it be to balance the load? Ignore the weight of the crane's arm.",
       [STEP("plan", "Treat the tower as the pivot and make the two moments equal."),
        STEP("draw", "Mark each force and its distance.", DIAG([-2.6, -2.6, 8.4, 1.9], [
            dict(line=[[-2.0, 0], [8.0, 0]], c=4, w=5), dict(line=[[0, 0], [0, -2.4]], c=4, w=6),
            arrow([7.6, -0.1], [7.6, -1.5], c=2), text("20 000 N", [7.2, -1.1], c=2, anchor="end"), arrow([-1.6, -0.1], [-1.6, -2.3], c=1), text("?", [-2.1, -1.4], c=1),
            arrow([0, 0.6], [7.6, 0.6], "30 m", c=2, at="mid", dy=0, w=2), arrow([0, 0.6], [-1.6, 0.6], c=1, w=2), text("6.0 m", [-0.9, 1.0], c=1)],
            "A crane's arm on its tower. The load pulls down 30 m to the right of the tower, and the counterweight pulls down 6.0 m to the left.", w=320, h=150)),
        STEP("choose", "$W \\times 6.0 = 20\\,000 \\times 30 = 600\\,000$ N m."),
        STEP("solve", "$W = 600\\,000/6.0 = 100\\,000$ N."),
        STEP("check", "The counterweight is five times nearer, so it must be five times heavier. Correct.")],
       "100 000 N", slip="Putting the lighter weight on the shorter side."),
    WX("A plank with its own weight", "A uniform plank 2.0 m long weighs 60 N. It rests on a pivot 0.40 m from its left end. What downward force on the left end keeps it level?",
       [STEP("plan", "Put the plank's weight at its middle, then balance the moments about the pivot."),
        STEP("choose", "The middle is 1.0 m from the left end, so it is $1.0 - 0.40 = 0.60$ m to the right of the pivot."),
        STEP("choose", "Clockwise: $60 \\times 0.60 = 36$ N m. Anticlockwise: $F \\times 0.40$."),
        STEP("solve", "$F = 36/0.40 = 90$ N."),
        STEP("check", "The force acts nearer the pivot than the weight does, so it must be bigger than 60 N. It is.")],
       "90 N", slip="Leaving out the plank's own weight, or measuring from the end of the plank instead of the pivot."),
    WX("A painter on a plank", "A uniform 3.0 m plank weighs 120 N and rests on supports A and B at its ends. A 600 N painter stands 1.0 m from A. How hard does each support push up?",
       [STEP("plan", "Take moments about A, so that the push from A drops out. Then use: total up = total down."),
        STEP("choose", "Clockwise about A: $120 \\times 1.5 + 600 \\times 1.0 = 780$ N m. Anticlockwise: $B \\times 3.0$."),
        STEP("solve", "$B = 780/3.0 = 260$ N."),
        STEP("solve", "Total down is 720 N, so $A = 720 - 260 = 460$ N."),
        STEP("check", "The painter is nearer A, so A pushes harder. Correct.")],
       "460 N from A; 260 N from B",
       your_turn=(3, N(2, "o4", "Finish the calculation: how hard does support A push up?", 460, "N", "120+600-260",
           ["The plank is in equilibrium, so there is no resultant force.", "Total down: $120 + 600 = 720$ N.", "$A + 260 = 720$.", "460 N."],
           "$A = 720 - 260 = 460$ N.")))],
  problems=[
    # ---- Day 1: the moment of a force ----
    D(1, N(1, "o1", "A 12 N force acts at right angles to a lever, 0.40 m from its pivot. What is its moment?", 4.8, "N m", "12*0.4",
      ["Moment = force × perpendicular distance.", "$12 \\times 0.40$.", "4.8.", "4.8 N m."],
      "$12 \\times 0.40 = 4.8$ N m.")),
    D(1, N(1, "o1", "A nut needs a moment of 18 N m to loosen it. Your spanner is 0.20 m long. What force must you use at its end?", 90, "N", "18/0.2",
      ["Force = moment ÷ distance.", "$18/0.20$.", "90.", "90 N."],
      "$F = 18/0.20 = 90$ N.")),
    D(1, C(1, "o1", "You push a door with a steady 20 N. Where should you push to open it most easily?",
      [("At the edge furthest from the hinges", "Yes: the longest distance gives the biggest moment."), ("Half-way between the hinges and the edge", "That gives half the moment."),
       ("As close to the hinges as you can", "A short distance gives a tiny moment."), ("Anywhere: 20 N is 20 N", "The force is the same, but its moment isn't.")],
      ["What does the turning effect depend on?", "The force and its distance from the pivot.", "Where is the pivot of a door?", "At the hinges, so push as far from them as you can."],
      "Furthest from the hinges: the biggest distance gives the biggest moment.")),
    D(1, S(2, "o1", "Dev finds the moment of a 50 N push at the end of a 20 cm spanner. Which line is wrong?",
      ["Moment = force × distance.", "The force is 50 N and the distance is 20 cm.", "So the moment is $50 \\times 20 = 1000$ N m.", "It turns the nut clockwise."], 2,
      "Line 3 mixes units. In metres the distance is 0.20 m, so the moment is $50 \\times 0.20 = 10$ N m.",
      ["What unit goes with N m?", "Metres.", "What is 20 cm in metres?", "0.20 m, so the moment is 10 N m, not 1000."],
      "Line 3: change 20 cm to 0.20 m first. The moment is 10 N m.")),
    D(1, X(2, "o1", "Explain why a door's handle is put on the edge furthest from the hinges, and why pushing a door edge-on, straight towards its hinges, doesn't open it.",
      "The hinges are the pivot. The moment of a push is the force times its perpendicular distance from the hinges, so a handle far from the hinges gives a big moment from a small push. If you push edge-on, the line of your force goes straight through the hinges. Its perpendicular distance from the pivot is zero, so it has no moment, and the door doesn't turn however hard you push.",
      ["Names the hinges as the pivot.", "Says moment = force × perpendicular distance.", "Says a bigger distance needs a smaller force.", "Says a force through the pivot has zero distance, so no moment."],
      ["Where is the pivot?", "How does the moment depend on the distance?", "Where does the line of an edge-on push go?", "Through the hinges: what is its distance from them?"],
      "A big distance gives a big moment; a force through the hinges has no distance, so no moment.")),
    D(1, N(2, "o1", "The graph shows the moment of one steady force at different distances from a pivot. How big is the force?", 25, "N", "10/0.4",
      ["Moment = force × distance, so the force is the gradient.", "Pick a point far along the line, such as (0.40 m, 10 N m).", "$10/0.40$.", "25 N."],
      "Gradient $= 10/0.40 = 25$ N."),
      figure=PLOT((0, 0.5, "distance (m)", 0.1), (0, 12, "moment (N m)", 2), [dict(line=[[0, 0], [0.48, 12]], c=1), dict(points=[[0.08, 2], [0.16, 4], [0.24, 6], [0.32, 8], [0.4, 10]], c=1)],
                  "Moment against distance from the pivot: a straight line from the origin through (0.40, 10).", w=310, h=190)),
    D(1, N(3, "o1", "Asha pushes a gate with 60 N at 1.2 m from its hinges. Ben pushes back on the other side with 90 N at 0.70 m from the hinges. What is the size of the resultant moment?", 9, "N m", "60*1.2-90*0.7",
      ["Find each moment.", "Asha: $60 \\times 1.2 = 72$ N m.", "Ben: $90 \\times 0.70 = 63$ N m the other way.", "$72 - 63 = 9$ N m: Asha's way."],
      "$72 - 63 = 9$ N m, so the gate moves the way Asha is pushing, though Ben pushes harder."), ch=True),
    # ---- Day 2: balancing, and an object's own weight ----
    D(2, N(1, "o2", "A 6.0 N weight hangs 0.30 m to the left of a beam's pivot. How far to the right must a 4.5 N weight hang to balance it?", 0.4, "m", "6*0.3/4.5",
      ["Make the moments equal.", "$4.5 \\times d = 6.0 \\times 0.30 = 1.8$.", "$d = 1.8/4.5$.", "0.40 m."],
      "$d = 1.8/4.5 = 0.40$ m.")),
    D(2, N(2, "o2", "A small crane lifts a 15 000 N load 24 m from its tower. Its counterweight is 8.0 m from the tower. How heavy must the counterweight be?", 45000, "N", "15000*24/8",
      ["The tower is the pivot.", "$W \\times 8.0 = 15\\,000 \\times 24$.", "$360\\,000/8.0$.", "45 000 N."],
      "$W = 360\\,000/8.0 = 45\\,000$ N.")),
    D(2, C(2, "o2", "A 4 N weight hangs 1.0 m to the left of a beam's pivot, and a 10 N weight hangs 0.3 m to the right. What does the beam do when you let go?",
      [("Its left side goes down", "Yes: 4 N m anticlockwise beats 3 N m clockwise."), ("Its right side goes down", "The right weight is heavier, but its moment is only 3 N m.", HEAVY),
       ("It stays level", "4 N m and 3 N m aren't equal."), ("It turns right round and round", "It turns until something stops it.")],
      ["Work out each moment.", "Left: $4 \\times 1.0 = 4$ N m.", "Right: $10 \\times 0.3 = 3$ N m.", "The left moment is bigger, so the left side goes down."],
      "Left 4 N m, right 3 N m: the left side goes down.")),
    D(2, C(1, "o3", "You balance a hammer across one finger. Where is your finger?",
      [("Close to the heavy head", "Yes: the hammer's centre of gravity is near its head."), ("Exactly half-way along", "Only a uniform object balances at its middle."),
       ("Close to the end of the handle", "Most of the weight is at the other end."), ("Anywhere: it balances at every point", "It balances only with your finger under its centre of gravity.")],
      ["Where must your finger be for the weight to have no moment?", "Directly under the centre of gravity.", "Which end of a hammer is heavier?", "The head, so the centre of gravity is close to it."],
      "Close to the head, under the centre of gravity.")),
    D(2, N(3, "o3", "A uniform metre rule weighs 1.2 N. It is pivoted at the 30 cm mark. What load at the 14 cm mark balances it?", 1.5, "N", "1.2*20/16",
      ["The rule's weight acts at the 50 cm mark.", "That is 20 cm from the pivot; the load is $30 - 14 = 16$ cm from it.", "$W \\times 16 = 1.2 \\times 20 = 24$.", "$24/16 = 1.5$ N."],
      "$W = 1.2 \\times 20/16 = 1.5$ N.")),
    D(2, N(3, "o3", "A uniform plank 4.0 m long weighs 200 N. It lies on a flat roof with 1.5 m sticking out over the edge. A 500 N roofer walks out along it. How far past the edge can she go before the plank tips?", 0.2, "m", "200*(2-1.5)/500",
      ["The edge of the roof is the pivot.", "The plank's middle is 2.0 m from its outer end, so it is 0.50 m inside the edge.", "$500 \\times d = 200 \\times 0.50 = 100$.", "$d = 0.20$ m."],
      "$d = 100/500 = 0.20$ m: hardly a step past the edge."), ch=True),
    # ---- Day 3: the model, and equilibrium ----
    MODEL(N(1, "o2", "In the model, hang 6 N at 0.4 m on the left and 3 N on the right. At what distance does the 3 N weight balance the beam? Check it with the principle of moments.", 0.8, "m", "6*0.4/3",
      ["Move the right-hand weight until the last pill says Balanced.", "Left moment: $6 \\times 0.4 = 2.4$ N m.", "$3 \\times d = 2.4$.", "0.8 m, as the model shows."],
      "$d = 2.4/3 = 0.8$ m.")),
    MODEL(N(2, "o1", "Set 8 N at 0.3 m on the left and 2 N at 0.9 m on the right. What is the size of the resultant moment?", 0.6, "N m", "8*0.3-2*0.9",
      ["Read the two moments from the pills.", "Left: 2.4 N m anticlockwise.", "Right: 1.8 N m clockwise.", "$2.4 - 1.8 = 0.6$ N m, anticlockwise."],
      "$2.4 - 1.8 = 0.6$ N m anticlockwise, so the left side goes down.")),
    D(3, N(1, "o4", "A plank carrying a pile of bricks weighs 900 N in all. It rests on two supports. One pushes up with 380 N. How hard does the other push?", 520, "N", "900-380",
      ["The plank is in equilibrium, so there is no resultant force.", "Total up = total down.", "$900 - 380$.", "520 N."],
      "$900 - 380 = 520$ N.")),
    D(3, C(2, "o4", "Two hands push a ruler with 10 N each, in opposite directions, one at each end. Is the ruler in equilibrium?",
      [("No: the forces cancel, but both of them turn it the same way", "Yes, that's right: there is no resultant force, but there is a resultant moment."),
       ("Yes: the two forces are equal and opposite, so they cancel out", "They cancel as forces, but their moments add up.", NORES),
       ("Yes: the ruler is light, so its weight doesn't matter", "Its weight isn't the question: the pushes turn it."),
       ("No: two forces on one object can never balance each other", "They can, if they act along the same line.")],
      ["What is the resultant force?", "Zero.", "Does each push turn the ruler about its middle?", "Yes, and both the same way, so there is a resultant moment."],
      "There is no resultant force, but a resultant moment: it spins, so it isn't in equilibrium.")),
    D(3, N(3, "o4", "A uniform shelf 2.0 m long weighs 40 N and rests on brackets at its two ends. A 60 N box stands 0.50 m from the left end. How hard does the right bracket push up?", 35, "N", "(40*1+60*0.5)/2",
      ["Take moments about the left bracket.", "Clockwise: $40 \\times 1.0 + 60 \\times 0.50 = 70$ N m.", "Anticlockwise: $R \\times 2.0$.", "$R = 70/2.0 = 35$ N."],
      "$R = 70/2.0 = 35$ N.")),
    D(3, X(3, "o4", "Two people carry a long ladder, one at each end. A bucket of paint hangs close to the front end. Explain, using moments, who carries more of the load.",
      "The ladder is in equilibrium, so the two upward pushes add up to the weight of the ladder and the bucket. Take moments about the front person's shoulder. The bucket is close to it, so its moment is small, and the back person needs only a small extra push, acting a whole ladder's length away, to balance it. Almost all of the bucket's weight is therefore carried by the front person. The uniform ladder's own weight acts at its middle, so the two share that equally.",
      ["Says the two pushes add up to the total weight.", "Takes moments about one of the people.", "Says the bucket's moment about the front person is small, because it is close.", "Concludes that the front person carries more, and that the ladder's own weight is shared equally."],
      ["What must the two pushes add up to?", "Take moments about the front person. Is the bucket's moment big or small?", "So how hard must the back person push because of the bucket?", "Hardly at all: who carries the rest?"],
      "The front person: the bucket is close to them, so its moment about them is small and the back person needs only a small extra push.")),
    D(3, N(3, "o4", "A uniform 3.0 m plank weighs 120 N and rests on supports A and B at its ends. How far from A must a 600 N painter stand for A to push up twice as hard as B?", 0.9, "m", "(3*240-120*1.5)/600",
      ["The pushes add up to 720 N, so A is 480 N and B is 240 N.", "Take moments about A: $240 \\times 3.0 = 720$ N m.", "$120 \\times 1.5 + 600 \\times d = 720$.", "$600d = 540$, so $d = 0.90$ m."],
      "B = 240 N. About A: $180 + 600d = 720$, so $d = 0.90$ m."), ch=True),
    # ---- Day 4: weighing a rule without a balance ----
    D(4, DATA(2, "o3", "Use your own table: plot the load's distance from the pivot (up) against the distance from the pivot to the rule's centre of gravity (across), and find the gradient of the best straight line through the origin. Multiply it by the load, 2.0 N, to get the rule's weight.", "slope0", 0, 1, 0.6, "",
      ["Plot the load's distance on the vertical axis.", "Draw the best straight line through the origin, or use the data notebook's proportional fit.", "Weight × distance to the centre of gravity = load × its distance, so gradient = weight ÷ load.", "The gradient is {value}."],
      "From the data, the gradient is {value}. The rule's weight is the gradient times the load of 2.0 N.", tol=0.05)),
    TOOL(C(2, "o3", "The rule really weighs 1.20 N. Which group's results are precise but not accurate?",
      [("Group B", "Yes: its results agree closely with each other, but all are too high."), ("Group A", "Close together and close to 1.20 N: precise and accurate."),
       ("Group C", "Spread out: not precise."), ("None of them", "One group's results agree with each other but miss the true value.")],
      ["What does precise mean?", "Repeated results are close together.", "What does accurate mean?", "Close to the true value. Which group is close together but far from 1.20 N?"],
      "Group B: close together, but all about 0.11 N too high, perhaps because the pivot was misread each time."),
      table=TABLE([("Group", ""), ("Try 1", "N"), ("Try 2", "N"), ("Try 3", "N")], [["A", 1.19, 1.21, 1.20], ["B", 1.31, 1.32, 1.31], ["C", 1.08, 1.33, 1.19]])),
    D(4, M("A student pivots a uniform metre rule at different places and balances it with a 2.0 N load on the short side.",
      [N(2, "o3", "Use the last row of the table to find the weight of the rule.", 1.21, "N", "2*15.1/25",
         ["The rule's weight acts at the 50 cm mark, 25.0 cm from the pivot.", "$W \\times 25.0 = 2.0 \\times 15.1$.", "$W = 30.2/25.0$.", "1.2 N."],
         "$W = 30.2/25.0 = 1.21$ N, or 1.2 N to two significant figures."),
       C(3, "o3", "Why does she balance the rule on its own first, before using the load?",
         [("To check that its centre of gravity really is at the 50 cm mark", "Yes: a worn or chipped rule isn't quite uniform."),
          ("To find how much the rule weighs before the load is added on", "Balancing it at its middle doesn't tell you its weight."),
          ("To make the wood bend, so that it will balance more easily later on", "A bent rule would be harder to use."),
          ("To make sure that the pivot is strong enough to carry the rule", "The rule is light; strength isn't the problem.")],
         ["Where does a uniform rule balance?", "At its middle, over its centre of gravity.", "What if the rule isn't quite uniform?", "It balances somewhere else, and that is the point to measure from."],
         "It shows where the centre of gravity really is, which may not be exactly 50 cm.")],
      table=TABLE([("Pivot at", "cm"), ("Centre of gravity to pivot", "cm"), ("Load to pivot", "cm")], [[40.0, 10.0, 6.0], [35.0, 15.0, 9.1], [30.0, 20.0, 12.0], [25.0, 25.0, 15.1]]))),
    D(4, E(2, "o1", "Estimate the moment you use to push open an ordinary door. You push with roughly 20 N, near the handle.", 16, "N m", 3,
      ["How wide is a door?", "About 0.9 m, with the handle about 0.8 m from the hinges.", "$20 \\times 0.8$.", "About 16 N m."],
      "$20 \\times 0.8 \\approx 16$ N m.")),
    D(4, O(2, "o1", "Put these moments in order, smallest first.",
      ["4 N at 0.20 m", "2 N at 0.60 m", "10 N at 0.15 m", "5 N at 0.40 m"],
      ["Work out force × distance for each.", "$4 \\times 0.20 = 0.8$ and $2 \\times 0.60 = 1.2$.", "$10 \\times 0.15 = 1.5$ and $5 \\times 0.40 = 2.0$.", "0.8, 1.2, 1.5, 2.0 N m."],
      "0.8, 1.2, 1.5 and 2.0 N m: the biggest force doesn't have the biggest moment.")),
    D(4, N(1, "o2", "A 5.0 N weight hangs 0.24 m from a pivot. What force, 0.60 m from the pivot on the other side, balances it?", 2, "N", "5*0.24/0.6",
      ["Make the moments equal.", "$F \\times 0.60 = 5.0 \\times 0.24 = 1.2$.", "$1.2/0.60$.", "2.0 N."],
      "$F = 1.2/0.60 = 2.0$ N.")),
    D(4, N(3, "o1", "A wheel weighs 80 N and has a radius of 0.50 m. It stands against a kerb 0.20 m high. What level push at its axle just lifts it off the ground, turning it about the edge of the kerb?", 107, "N", "80*sqrt(0.5^2-0.3^2)/0.3",
      ["The edge of the kerb is the pivot. Find the perpendicular distance of each force from it.", "The axle is $0.50 - 0.20 = 0.30$ m above the edge: that is the push's distance.", "By Pythagoras, the weight's line passes $\\sqrt{0.50^2 - 0.30^2} = 0.40$ m from the edge.", "$F \\times 0.30 = 80 \\times 0.40$, so $F = 107$ N."],
      "$F = 80 \\times 0.40/0.30 = 107$ N: more than the wheel's weight, which is why kerbs are hard for wheelchairs."), ch=True,
      figure=DIAG([-3.2, -0.5, 3.6, 5.6], [
        dict(line=[[-3.0, 0], [2.0, 0], [2.0, 1.0], [3.4, 1.0]], c=4, w=4), dict(circle=[0, 2.5, 2.5], c=4), dict(dot=[0, 2.5], c=4), dict(dot=[2.0, 1.0], c=3),
        arrow([-2.3, 2.5], [-0.15, 2.5], c=2), text("push", [-1.3, 2.9], c=2), arrow([0, 2.35], [0, 0.7], c=1), text("80 N", [-0.2, 1.3], c=1, anchor="end"),
        dict(line=[[0, 2.5], [2.0, 1.0]], c=4, dash=True, w=1.5), text("0.50 m", [1.15, 2.2], c=4, anchor="start"), text("kerb", [2.75, 0.45], c=3)],
        "A wheel of radius 0.50 m standing against a kerb 0.20 m high. Its 80 N weight acts down from the axle, and a level push acts at the axle towards the kerb.", w=260, h=230))],
  exit=[
    N(1, "o1", "A 25 N force acts at right angles to a spanner, 0.30 m from the nut. What is its moment?", 7.5, "N m", "25*0.3",
      ["Moment = force × perpendicular distance.", "$25 \\times 0.30$.", "7.5.", "7.5 N m."],
      "$25 \\times 0.30 = 7.5$ N m."),
    N(2, "o2", "An 8.0 N weight hangs 0.25 m to the left of a pivot. How far to the right must a 5.0 N weight hang to balance it?", 0.4, "m", "8*0.25/5",
      ["Make the moments equal.", "$5.0 \\times d = 8.0 \\times 0.25 = 2.0$.", "$2.0/5.0$.", "0.40 m."],
      "$d = 2.0/5.0 = 0.40$ m."),
    C(2, "o3", "A uniform rule is pivoted at its 40 cm mark with nothing hanging from it. What happens when you let go?",
      [("The long side goes down: its weight acts at 50 cm", "Yes: the weight has a clockwise moment about the 40 cm mark."),
       ("It stays level, because no loads hang from it", "The rule's own weight still has a moment."),
       ("The short side goes down, because it is stiffer", "Stiffness doesn't decide it: moments do."),
       ("It stays level, because the rule is uniform", "A uniform rule balances only at its middle.")],
      ["Where does the weight of a uniform metre rule act?", "At the 50 cm mark.", "Is that at the pivot?", "No: it is 10 cm along the long side, so that side goes down."],
      "The rule's weight acts at 50 cm, 10 cm from the pivot on the long side, so the long side goes down."),
    C(2, "o4", "What must be true for an object to be in equilibrium?",
      [("No resultant force on it, and no resultant moment about any point", "Yes: it then neither starts to move off nor starts to turn."),
       ("No resultant force on it; its moments don't matter", "Then it could still start to spin.", NORES),
       ("No forces acting on it at all, anywhere", "Forces can act, as long as they balance."),
       ("Its weight is exactly equal to one other single force", "There may be many forces, and their moments must balance too.")],
      ["What stops an object starting to move off?", "No resultant force.", "What stops it starting to turn?", "No resultant moment. You need both."],
      "No resultant force and no resultant moment.")],
  prediction=PRED("d2",
    "A 4 N weight hangs 0.5 m to the left of the pivot. A 5 N weight hangs on the right. You will move it outwards, from 0.2 m to 0.4 m.",
    "On the left the moment is 4 × 0.5 = 2.0 N m anticlockwise all the time. On the right it grows from 5 × 0.2 = 1.0 to 5 × 0.4 = 2.0 N m clockwise. The two now cancel, so the resultant moment falls from 1.0 N m to zero and the beam stays level.",
    look="Two weights hang from a beam on a pivot. The blue and orange bars show their moments. The beam is held level for a moment, then let go.",
    output="net", frm=0.2, to=0.4,
    caption="Moving the weight outwards raises its moment until the two moments are equal."),
  inv=INV("How heavy is a metre rule? Find out without a balance.",
          "Distance from the pivot to the rule's centre of gravity (cm): 5.0 to 30.0 cm", "Distance from the pivot to the 2.0 N load when the rule balances (cm)",
          ["The same 2.0 N load", "The same rule", "The load's thread hanging straight down, not touching the pivot"],
          ["Balance the rule on its own on a pivot, such as the edge of a triangular block. This point is its centre of gravity; it should be close to 50 cm.",
           "Move the pivot 5.0 cm from that point. The longer side goes down.", "Hang the 2.0 N load (200 g) on the shorter side with a loop of thread, and slide it until the rule balances.",
           "Measure from the pivot to the thread.", "Repeat with the pivot 10, 15, 20, 25 and 30 cm from the centre of gravity."],
          "Keep your feet clear of the load. No metre rule? A 30 cm ruler and a coin you have weighed work too.",
          [("Centre of gravity to pivot", "cm"), ("Load to pivot", "cm")],
          "Balance means weight × (centre of gravity to pivot) = 2.0 N × (load to pivot). So a graph of the load's distance against the centre of gravity's is a straight line through the origin with gradient weight ÷ 2.0 N. Find the weight, then check it on kitchen scales (100 g weighs about 1 N)."),
  sample=[[5.0, 3.1], [10.0, 5.9], [15.0, 9.1], [20.0, 12.0], [25.0, 14.9], [30.0, 18.1]],
  vocab=[("Moment", "The turning effect of a force: force × perpendicular distance from the pivot, in N m."),
         ("Pivot", "The point an object turns about."),
         ("Principle of moments", "When an object is balanced, clockwise moments = anticlockwise moments."),
         ("Centre of gravity", "The point where all of an object's weight seems to act."),
         ("Uniform", "The same all the way along, so its centre of gravity is in the middle."),
         ("Equilibrium", "No resultant force and no resultant moment.")],
  judge=J("A 3 N toy hangs 40 cm from a mobile's thread on one side, and a 6 N toy hangs 20 cm from it on the other side.",
          "Asha: “The 6 N toy is twice as heavy, so that side will drop.”",
          "Ben: “It will hang level. The heavier toy is only half as far out, so the two moments are the same.”",
          "b", "Ben is right. $3 \\times 40 = 120$ N cm and $6 \\times 20 = 120$ N cm, so the moments balance. It is the moment that counts, not the weight alone.", HEAVY),
  puzzle=("You balance a broom on one finger and mark the point. Then you saw the broom in two exactly at the mark. Do the two pieces weigh the same?",
          "No: the short piece with the brush is heavier. When the broom balanced, the *moments* of its two sides were equal, not their weights. The brush end's weight acts close to your finger, while the long handle's weight acts far from it. To give the same moment at a smaller distance, the brush end must weigh more."),
  toolkit=("Accuracy and precision", "**Precise** results agree closely with each other; **accurate** results are close to the true value. You can have one without the other. Repeat a balance point three times to see how precise you are, then compare your answer with the kitchen scales to see how accurate it is. If every result is off the same way, look for a systematic error, such as a pivot that isn't quite where you think."),
  additional=[
    ADD("Several forces, and an irregular card", "IGCSE 1.5.2–1.5.3",
      "With several forces on each side, add up all the clockwise moments and all the anticlockwise moments: the beam balances when the two totals are equal. To find the centre of gravity of an **irregular card**, make small holes near its edge and hang it from a pin so that it swings freely. When it stops, its centre of gravity is directly below the pin, because only then does its weight have no moment about the pin. Hang a plumb line (a weight on a thread) from the same pin and draw its line on the card. Do it again from another hole. The centre of gravity is where the lines cross; a third hole checks it.",
      figure=DIAG([-3.4, -2.9, 5.2, 2.6], [
        dict(line=[[-2.4, 1.4], [-0.6, 2.2], [1.6, 1.5], [2.6, -0.2], [1.4, -2.0], [-0.8, -1.4], [-2.0, -2.2], [-2.8, -0.4], [-2.4, 1.4]], c=4, w=2.5),
        dict(dot=[-0.6, 1.9], c=1), dict(line=[[-0.6, 1.9], [0.1, -1.6]], c=1, dash=True, w=2), dict(dot=[2.2, -0.1], c=2), dict(line=[[2.2, -0.1], [-2.5, -0.3]], c=2, dash=True, w=2),
        dict(dot=[-0.18, -0.2], c=3, r=6), text("centre of gravity", [2.9, -1.4], c=3, anchor="start"), dict(line=[[2.8, -1.3], [0.05, -0.3]], c=3, w=1.2)],
        "An irregular card with two holes near its edge. A dashed line runs from each hole to where the plumb line hung. The two lines cross at the centre of gravity.",
        caption="Two plumb-line drawings cross at the centre of gravity.", w=320, h=180),
      problems=[
        N(2, "o2", "On the left of a pivot, a 2.0 N weight hangs at 0.40 m and a 5.0 N weight at 0.20 m. How far to the right must a 3.0 N weight hang to balance both?", 0.6, "m", "(2*0.4+5*0.2)/3",
          ["Add up the anticlockwise moments.", "$2.0 \\times 0.40 + 5.0 \\times 0.20 = 1.8$ N m.", "$3.0 \\times d = 1.8$.", "0.60 m."],
          "$d = 1.8/3.0 = 0.60$ m."),
        C(2, "o3", "A card hangs freely from a pin and comes to rest. Why must its centre of gravity be directly below the pin?",
          [("Only there does its weight have no moment about the pin", "Yes: anywhere else its weight would turn it."), ("Gravity is stronger on the lower half of a card", "Gravity is the same all over the card."),
           ("The pin pulls the centre of gravity down towards itself", "The pin pushes up on the card."), ("The centre of gravity is always at the bottom of a card", "It is somewhere in the middle, not at the edge.")],
          ["What would the weight do if it acted to one side of the pin?", "It would have a moment, and the card would turn.", "When it is at rest there is no moment.", "So the line of the weight passes through the pin."],
          "Directly below the pin, the weight's line passes through the pivot, so it has no moment.")]),
    ADD("Stability", "IGCSE 1.5.3; ICSE 10",
      "Tilt a box a little and let go: it drops back. Tilt it too far and it topples. What decides is the line of its weight. While the line from the centre of gravity straight down still passes through the **base**, the weight's moment about the edge brings the box back. Once the line passes outside the base, the moment tips it over. So an object is more **stable** with a **low centre of gravity** and a **wide base**: it must tilt further before the line leaves the base. Racing cars are low and wide, and heavy luggage goes at the bottom of a bus, not on its roof.",
      figure=_stability(),
      problems=[
        C(1, "o3", "Why are racing cars built low and wide?",
          [("A low centre of gravity and a wide base make them hard to tip", "Yes: they would have to tilt a long way before toppling."), ("It makes their weight smaller, so that they can go round bends", "The shape doesn't change the weight."),
           ("It raises the centre of gravity, which gives the tyres more grip", "Low means a lower centre of gravity."), ("It moves the centre of gravity outside the car, away from the driver", "It stays inside the car, close to the road.")],
          ["When does an object topple?", "When the line of its weight falls outside its base.", "How does a low centre of gravity help? And a wide base?", "Both let it tilt further before that happens."],
          "A low centre of gravity and a wide base: the car would have to tilt a long way before toppling."),
        C(2, "o3", "A bus is carrying ten passengers. Where should they sit to make it most stable: all on the lower deck, or all on the upper deck?",
          [("All downstairs: the centre of gravity is lower", "Yes: it can tilt further before it topples."), ("All upstairs: the centre of gravity is higher", "A higher centre of gravity makes it easier to topple."),
           ("It makes no difference: their weight is the same", "The weight is the same, but where it acts isn't."), ("All upstairs: they press the bus down harder", "They press down equally hard on either deck.")],
          ["Does it change the total weight?", "No.", "Does it change where the weight acts?", "Yes: downstairs lowers the centre of gravity."],
          "Downstairs: a lower centre of gravity makes the bus more stable.")])])

# Mastery: o3 (the centre of gravity) counts towards centre of gravity and stability; the rest towards moments (the default).
def _topic(pr):
    if pr.get("type") == "multi":
        for q in pr["parts"]: _topic(q)
    elif pr.get("outcome") == "o3": pr["_topic"] = "dyn.cog"
for _pr in A7["problems"] + A7["exit"] + [w["_turn"][1] for w in A7["workedExamples"] if w.get("_turn")] + [q for a in A7["additional"] for q in a.get("problems", [])]: _topic(_pr)
