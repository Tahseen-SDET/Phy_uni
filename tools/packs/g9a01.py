"""Grade 9, A1 (week 2 of the main path): Units, conversions and significant figures (a new week, written in stage 4d to
the deeper standard). Its id is the slot's code, g9-a1. CBSE Science Advanced Chapter 1 and IGCSE AO3: SI base units and
prefixes, standard form, converting between SI, cgs and fps units (and km/h and m/s), significant figures and rounding
only at the end, and orders of magnitude. The Day 3 model is the pendulum, read to sensible significant figures. The week
ends Unit 1 (How physics works), so it carries the unit's mixed set, which also draws on T1 (questions, models and fair
tests)."""
from lib import *

def arrow(a, b, label=None, c=1, at=None, dx=None, dy=None, dash=False, side=None, w=None):
    d = dict(arrow=[a, b], c=c)
    if w: d["w"] = w
    if label: d["label"] = label
    if at: d["at"] = at
    if dx is not None: d["dx"] = dx
    if dy is not None: d["dy"] = dy
    if dash: d["dash"] = True
    if side: d["side"] = side
    return d

def text(t, at, c=None, anchor=None, size=None):
    d = dict(text=t, at=at)
    if c: d["c"] = c
    if anchor: d["anchor"] = anchor
    if size: d["size"] = size
    return d

def _prefixes():
    names = ["nano", "micro", "milli", "unit", "kilo", "mega", "giga"]
    syms = ["n", "µ", "m", "", "k", "M", "G"]
    pows = ["10⁻⁹", "10⁻⁶", "10⁻³", "1", "10³", "10⁶", "10⁹"]
    items = []
    for i, (n, s, p) in enumerate(zip(names, syms, pows)):
        items.append(dict(box=[2 * i, 1.0, 1.8, 0.9], c=4 if n == "unit" else 1, fill=True, label=n))
        if s: items.append(text(s, [2 * i + 0.9, 2.3], c=1))
        items.append(text(p, [2 * i + 0.9, 0.55]))
    return DIAG([-0.3, 0.1, 14.1, 2.7], items,
                "Seven boxes in a row: nano, micro, milli, the unit itself, kilo, mega and giga, with their symbols above and their powers of ten below, from 10 to the minus 9 up to 10 to the 9.",
                caption="Each prefix is 1000 times the one before it. Centi (c, 10⁻²) is the odd one out.", w=340, h=110, stretch=True)

def _ruler():
    items = [dict(box=[0, 0, 6.5, 0.9], c=4, fill=True), dict(box=[0, 1.0, 4.35, 0.32], c=2, fill=True)]
    for i in range(0, 66):
        x = i / 10
        top = 0.9
        items.append(dict(line=[[x, top], [x, 0.5 if i % 10 == 0 else (0.62 if i % 5 == 0 else 0.7)]], c=4, w=1))
    for i in range(7):
        items.append(text(str(i), [i, 0.18], size=11))
    items += [dict(line=[[4.35, 1.0], [4.35, 0.62]], c=2, w=2), text("4.35 cm", [4.35, 1.62], c=2)]
    return DIAG([-0.4, -0.15, 6.9, 1.9], items,
                "A ruler marked in centimetres and millimetres, with a bar lying along it from 0 to just past 4.3 cm, about halfway between the 4.3 and 4.4 marks. The reading is labelled 4.35 cm.",
                caption="Read to the nearest millimetre, then estimate one more digit: 4.35 cm has 3 significant figures.", w=340, h=110)

def _magnitudes():
    things = [(-10, "atom", "10⁻¹⁰ m"), (-6, "bacterium", "10⁻⁶ m"), (-3, "ant", "10⁻³ m"), (0, "person", "1 m"), (3, "hill", "10³ m"), (7, "Earth", "10⁷ m")]
    items = [dict(line=[[-11, 0], [8, 0]], c=4, w=2)]
    for x, n, p in things:
        items += [dict(dot=[x, 0], c=2), text(n, [x, 0.55]), text(p, [x, -0.55], c=4)]
    return DIAG([-12, -1.0, 9, 1.0], items,
                "A line of powers of ten with six objects placed along it: an atom at 10 to the minus 10 metres, a bacterium at 10 to the minus 6, an ant at 10 to the minus 3, a person at 1 metre, a hill at 10 to the 3 and the Earth at 10 to the 7.",
                caption="Sizes from an atom to the Earth, each placed at its order of magnitude.", w=340, h=90, stretch=True)

DIGITS = "Copying every digit from the calculator makes an answer more accurate."
SQUARE = "1 m² is 100 cm², because 1 m is 100 cm."
KMH = "To change km/h into m/s, multiply by 3.6."

A1 = pack2("A1", sim="pendulum", covers=["meth.units", "meth.sigfigs"], prereq=["math.sci-notation", "math.ratio"],
  outcomes=["I can use SI units and the prefixes from nano to giga, and write very large and very small numbers in standard form.",
            "I can convert between units, including km/h and m/s, the cgs and fps units, and units of area and volume.",
            "I can give an answer to a sensible number of significant figures, rounding only at the end.",
            "I can estimate a quantity to the nearest order of magnitude."],
  hook="In 1999 the Mars Climate Orbiter, a spacecraft that had flown for nine months, burned up in the atmosphere of Mars. Nothing on board broke. What went wrong?",
  reveal="One team's software gave the thrusters' push in pound-force seconds, an fps unit; the other team's expected newton seconds, an SI unit. Every number was about 4.45 times too small, the orbit dipped far too low, and the spacecraft was lost. This week: units, converting between them, and how many digits an answer deserves.",
  core="Every measurement is a number **and a unit**. Scientists use **SI units** (metre, kilogram, second and others) with prefixes such as kilo (10³) and milli (10⁻³), and write very large or small numbers in **standard form**. To **convert**, multiply by a factor equal to one, such as 1 km/1000 m; for areas square the factor and for volumes cube it. An answer can't be more precise than its data, so give it to the same number of **significant figures** as the least precise measurement, rounding only at the end. An **order of magnitude** is the nearest power of ten: a quick check on any answer.",
  chapter=[
    SEC("A number and a unit",
        "\"The table is 2\" means nothing: 2 metres, 2 feet or 2 hands? A measurement needs a unit. Scientists everywhere use the **SI system**. Its base units include the metre (m) for length, the kilogram (kg) for mass, the second (s) for time, the ampere (A) for current and the kelvin (K) for temperature. Every other unit is built from these: speed in m/s, force in newtons, where 1 N = 1 kg m/s². Older systems are still met: the **cgs** system uses centimetres, grams and seconds, and the **fps** system feet, pounds and seconds."),
    SEC("Prefixes and standard form",
        "A prefix scales a unit by a power of ten, so 3.2 km = 3.2 × 10³ m and 450 nm = 450 × 10⁻⁹ m. **Standard form** writes any number as a number from 1 to 10 times a power of ten: 0.000 52 m = 5.2 × 10⁻⁴ m, and 4 500 000 m = 4.5 × 10⁶ m. The power tells you at a glance how big or small a quantity is.",
        figure=_prefixes()),
    SEC("Converting units",
        "To convert, multiply by a fraction that equals one, such as 1000 m/1 km, so the old unit cancels. For a speed in km/h, 1 km/h = 1000 m ÷ 3600 s, so divide by 3.6 to get m/s. For areas, square the factor: 1 m = 100 cm, so 1 m² = 100 × 100 = 10 000 cm². For volumes, cube it: 1 m³ = 1 000 000 cm³. For fps units, 1 foot = 0.3048 m and 1 pound = 0.4536 kg. Try converting speeds below.",
        explore=EXPLORE([("v", "Speed", 9, 144, 9, 72, "km/h")],
            PLOT((0, 150, "speed in km/h", 30), (0, 45, "speed in m/s", 10),
                 [dict(line=[[0, 0], [150, 41.667]], c=1), dict(line=[["=v", 0], ["=v", "=v/3.6"]], c=4, dash=True),
                  dict(line=[[0, "=v/3.6"], ["=v", "=v/3.6"]], c=4, dash=True), dict(points=[["=v", "=v/3.6"]], c=2)],
                 "A straight-line graph turning a speed in km/h into m/s, with the speed set by the slider marked on it.", w=320, h=190),
            readout=[("In m/s, v ÷ 3.6", "v/3.6", "m/s"), ("Time to cover 100 m", "360/v", "s")],
            title="km/h and m/s", text="Every 36 km/h is 10 m/s. A speed in km/h is always the bigger number, because an hour is so much longer than a second.")),
    SEC("Significant figures",
        "Every measurement has a limit to its precision. A ruler marked in millimetres can give 4.35 cm: the 4 and the 3 are certain, and the 5 is your best estimate. That reading has three **significant figures**. Zeros at the front, as in 0.0052, only place the decimal point and are not significant; zeros between other digits, as in 4.05, are. When you calculate, keep every digit until the end, then round the answer to the same number of significant figures as the least precise measurement. A calculator showing 8.130081301 m/s from 100 m and 12.3 s is quoted as 8.13 m/s.",
        figure=_ruler()),
    SEC("Orders of magnitude",
        "An **order of magnitude** is a quantity rounded to the nearest power of ten. An atom is about 10⁻¹⁰ m across and the Earth about 10⁷ m, so the Earth is 17 orders of magnitude bigger. Estimating to the nearest power of ten is a quick way to check an answer: if a calculation says a car weighs 10⁶ kg, something has gone wrong. To estimate, round every input to one significant figure, then multiply.",
        figure=_magnitudes())],
  points=["A measurement is a number and a unit; SI units are built from base units such as the metre, kilogram and second.",
          "Prefixes scale units by powers of ten; standard form writes numbers as (1 to 10) × 10ⁿ.",
          "Convert by multiplying by a factor equal to one; square it for areas, cube it for volumes; km/h ÷ 3.6 = m/s.",
          "Give answers to the number of significant figures of the least precise data, rounding only at the end.",
          "An order of magnitude is the nearest power of ten: a quick check on any answer."],
  eqs=[("1 \\text{ km/h} = \\dfrac{1000 \\text{ m}}{3600 \\text{ s}} = \\dfrac{1}{3.6} \\text{ m/s}", "Changing a speed from km/h to m/s."),
       ("1 \\text{ m}^2 = 10^4 \\text{ cm}^2, \\quad 1 \\text{ m}^3 = 10^6 \\text{ cm}^3", "Square the factor for areas, cube it for volumes.")],
  mis=[(DIGITS, "An answer can't be more precise than the measurements it came from. Give it to the same number of significant figures as the least precise one."),
       (SQUARE, "Each side of 1 m² is 100 cm, so 1 m² = 100 cm × 100 cm = 10 000 cm². Square the conversion factor for areas and cube it for volumes."),
       (KMH, "1 km/h is less than 1 m/s: a kilometre is 1000 m but an hour is 3600 s. So divide by 3.6 to go from km/h to m/s.")],
  worked=[
    WX("Kilometres per hour", "A train runs at 72 km/h. What is its speed in m/s?",
       [STEP("plan", "Change kilometres to metres and hours to seconds."),
        STEP("choose", "72 km/h = 72 × 1000 m ÷ 3600 s."),
        STEP("solve", "$72\\,000 \\div 3600 = 20$ m/s. (Or $72 \\div 3.6 = 20$.)"),
        STEP("check", "The answer in m/s is smaller than in km/h, as it should be.")],
       "20 m/s", slip="Multiplying by 3.6 and getting 259 m/s."),
    WX("How many figures?", "A runner covers 100 m in 12.3 s. What is her average speed, to a sensible number of significant figures?",
       [STEP("plan", "Find speed = distance ÷ time, then decide how many figures the data allow."),
        STEP("solve", "$100 \\div 12.3 = 8.130081\\ldots$ m/s on a calculator."),
        STEP("choose", "The time is given to 3 significant figures (and the 100 m track is measured more precisely), so quote 3."),
        STEP("check", "8.13 m/s: the extra digits would claim a precision the stopwatch never had.")],
       "8.13 m/s", slip="Writing down every digit from the calculator."),
    WX("An area in square metres", "A sheet of A4 paper is 21.0 cm by 29.7 cm. What is its area in m²?",
       [STEP("plan", "Find the area in cm², then convert, remembering to square the factor."),
        STEP("draw", "Sketch the sheet with its sides.", DIAG([-0.7, -0.75, 4.2, 3.35], [
            dict(box=[0, 0, 2.1, 2.97], c=1, fill=True, label="A4"),
            text("21.0 cm", [1.05, -0.38]), text("29.7 cm", [2.3, 1.485], anchor="start")],
            "A rectangle labelled A4, 21.0 cm wide and 29.7 cm tall.", w=200, h=150)),
        STEP("solve", "Area $= 21.0 \\times 29.7 = 623.7$ cm²."),
        STEP("choose", "1 m² = 10 000 cm², so divide by 10 000: 0.06237 m²."),
        STEP("check", "To 3 significant figures, 0.0624 m². Sixteen sheets cover about 1 m², which sounds right.")],
       "0.0624 m²", slip="Dividing by 100 instead of 10 000."),
    WX("A density in SI units", "Water's density is 1 g/cm³. What is it in kg/m³?",
       [STEP("plan", "Convert the grams and the cubic centimetres separately."),
        STEP("choose", "1 g = 10⁻³ kg, and 1 cm³ = 10⁻⁶ m³."),
        STEP("solve", "1 g/cm³ = 10⁻³ kg ÷ 10⁻⁶ m³ = 10³ kg/m³ = 1000 kg/m³."),
        STEP("check", "A cubic metre of water is a tonne: 1000 kg. That matches.")],
       "1000 kg/m³",
       your_turn=(2, N(2, "o2", "Finish it: what is 1 g/cm³ in kg/m³?", 1000, "kg/m³", "1e-3/1e-6",
           ["1 g = 10⁻³ kg.", "1 cm³ = 10⁻⁶ m³.", "Divide: 10⁻³ ÷ 10⁻⁶.", "10³ = 1000 kg/m³."],
           "$10^{-3} \\div 10^{-6} = 10^3$, so 1000 kg/m³.")))],
  problems=[
    # ---- Day 1: SI units, prefixes and standard form ----
    D(1, C(1, "o1", "Which of these is an SI base unit?",
      [("The kilogram", "Yes: mass is measured in kilograms."), ("The gram", "The base unit of mass is the kilogram, not the gram."), ("The newton", "The newton is built from base units: 1 N = 1 kg m/s²."), ("The kilometre per hour", "That is a unit of speed built from two units, neither of them SI base units.")],
      ["SI has a small set of base units; the rest are built from them.", "The base units include the metre, the second and one unit of mass.", "Which unit of mass is the base unit?", "The kilogram."],
      "The kilogram.")),
    D(1, N(1, "o1", "A virus is 120 nm across. What is that in metres?", 1.2e-7, "m", "120e-9",
      ["n means nano, 10⁻⁹.", "120 nm = 120 × 10⁻⁹ m.", "Write it in standard form.", "1.2 × 10⁻⁷ m."],
      "$120 \\times 10^{-9} = 1.2 \\times 10^{-7}$ m.")),
    D(1, N(1, "o1", "The road distance from Delhi to Mumbai is about 1.4 × 10⁶ m. How far is that in kilometres?", 1400, "km", "1.4e6/1000",
      ["1 km = 1000 m = 10³ m.", "Divide the metres by 1000.", "$1.4 \\times 10^6 \\div 10^3 = 1.4 \\times 10^3$.", "1400 km."],
      "$1.4 \\times 10^6 \\div 10^3 = 1.4 \\times 10^3 = 1400$ km.")),
    D(1, O(2, "o1", "Put these prefixes in order, from the smallest to the largest.",
      ["nano (n)", "micro (µ)", "milli (m)", "centi (c)", "kilo (k)", "mega (M)"],
      ["Which prefixes are less than one?", "Nano is 10⁻⁹ and micro 10⁻⁶.", "Then milli, 10⁻³, and centi, 10⁻².", "Kilo is 10³ and mega 10⁶."],
      "Nano, micro, milli, centi, kilo, mega.")),
    D(1, S(2, "o1", "Ravi writes 4500 km in metres, in standard form. Which line is wrong?",
      ["4500 km = 4500 × 1000 m", "= 4 500 000 m", "In standard form the point moves 6 places", "= 4.5 × 10⁵ m"], 3,
      "Line 4 uses the wrong power. Moving the point 6 places gives 4.5 × 10⁶ m.",
      ["Count the zeros in 4 500 000.", "How many places does the point move to give 4.5?", "Six places means 10⁶.", "Line 4 should say 4.5 × 10⁶ m."],
      "Line 4: it should be 4.5 × 10⁶ m.")),
    D(1, N(3, "o1", "Your fingernails grow about 3 mm a month. How fast is that in nanometres per second? Take a month as 30 days.", 1.157, "nm/s", "3e6/(30*24*3600)",
      ["Change 3 mm into nanometres.", "3 mm = 3 × 10⁶ nm.", "A month is $30 \\times 24 \\times 3600 = 2.592 \\times 10^6$ s.", "$3 \\times 10^6 \\div 2.592 \\times 10^6 \\approx 1.2$ nm/s."],
      "$3 \\times 10^6$ nm in $2.59 \\times 10^6$ s: about 1.2 nm every second."), ch=True),
    # ---- Day 2: converting units ----
    D(2, N(1, "o2", "A car travels at 90 km/h. What is its speed in m/s?", 25, "m/s", "90/3.6",
      ["1 km/h = 1000 m ÷ 3600 s.", "So divide by 3.6.", "$90 \\div 3.6$.", "25 m/s."],
      "$90 \\div 3.6 = 25$ m/s.")),
    D(2, N(1, "o2", "A cheetah can run at 30 m/s. What is that in km/h?", 108, "km/h", "30*3.6",
      ["Going from m/s to km/h, multiply by 3.6.", "$30 \\times 3.6$.", "108.", "108 km/h."],
      "$30 \\times 3.6 = 108$ km/h.")),
    D(2, N(1, "o2", "A cricket pitch is 66 feet long. 1 foot = 0.3048 m. How long is it in metres?", 20.12, "m", "66*0.3048",
      ["Multiply the feet by the metres in one foot.", "$66 \\times 0.3048$.", "20.12.", "About 20.1 m."],
      "$66 \\times 0.3048 \\approx 20.1$ m.")),
    D(2, N(2, "o2", "Mercury has a density of 13.6 g/cm³. What is that in kg/m³?", 13600, "kg/m³", "13.6*1e-3/1e-6",
      ["1 g = 10⁻³ kg and 1 cm³ = 10⁻⁶ m³.", "So 1 g/cm³ = 1000 kg/m³.", "Multiply 13.6 by 1000.", "13 600 kg/m³."],
      "$13.6 \\times 1000 = 13\\,600$ kg/m³.")),
    D(2, N(3, "o2", "A floor is 4.0 m by 3.5 m. How many square tiles, each 25 cm by 25 cm, does it take to cover it?", 224, "", "(4.0*3.5)/(0.25*0.25)",
      ["Work in the same units: 25 cm = 0.25 m.", "Floor: $4.0 \\times 3.5 = 14$ m².", "One tile: $0.25 \\times 0.25 = 0.0625$ m².", "$14 \\div 0.0625 = 224$ tiles."],
      "Floor 14 m², tile 0.0625 m²: 224 tiles. (Along the sides: 16 tiles by 14 tiles.)")),
    D(2, C(2, "o2", "Why is 1 m² equal to 10 000 cm² and not 100 cm²?",
      [("Each of its two sides is 100 cm long", "Yes: 100 cm × 100 cm = 10 000 cm²."),
       ("Square centimetres are smaller than centimetres", "Area and length can't be compared; they are different quantities."),
       ("A metre is 10 000 cm when it is squared", "A metre is always 100 cm; it's the area that is 10 000 cm².", SQUARE),
       ("SI units always change by 10 000 at a time", "Prefixes step by powers of ten; areas square them.")],
      ["Picture a square 1 m on each side.", "How long is each side in centimetres?", "What is 100 cm × 100 cm?", "10 000 cm²."],
      "Both sides are 100 cm, so the area is 100 × 100 = 10 000 cm².")),
    D(2, N(3, "o2", "A cyclist in London rides at 15 miles per hour. 1 mile = 1609 m. What is her speed in m/s?", 6.704, "m/s", "15*1609/3600",
      ["Change miles to metres: $15 \\times 1609$.", "That is 24 135 m in one hour.", "An hour is 3600 s.", "$24\\,135 \\div 3600 \\approx 6.70$ m/s."],
      "$15 \\times 1609 \\div 3600 \\approx 6.70$ m/s."), ch=True),
    # ---- Day 3: the model and significant figures ----
    MODEL(N(1, "o3", "In the model, set the length to 0.50 m. The pill shows the period to three significant figures. What is the period to two significant figures?", 1.4, "s", "1.4",
      ["Read the pill: T ≈ 1.42 s.", "Two significant figures keep the 1 and the 4.", "The next digit is 2, so round down.", "1.4 s."],
      "1.42 s to two significant figures is 1.4 s.")),
    MODEL(N(2, "o2", "Now set the length to 1.00 m. What period does the model show, in milliseconds?", 2007, "ms", "2.007*1000",
      ["Read the pill: T ≈ 2.01 s.", "1 s = 1000 ms.", "Multiply by 1000.", "About 2010 ms."],
      "2.01 s × 1000 = 2010 ms.", tol=0.01)),
    D(3, C(1, "o3", "How many significant figures does 0.00520 m have?",
      [("Three", "Yes: 5, 2 and the final 0."), ("Two", "The final zero, after the 2, shows the reading was made to that place, so it counts."), ("Six", "Zeros at the front only place the decimal point."), ("Four", "Only the zero at the end counts, not those at the front.")],
      ["Zeros at the front don't count.", "Which digits are left?", "5, 2 and a final 0.", "A final zero after the decimal point counts: three."],
      "Three: 5, 2 and the final 0.")),
    D(3, N(3, "o3", "A wooden block measures 2.5 cm by 3.1 cm by 4.25 cm. What is its volume, to a sensible number of significant figures?", 33, "cm³", "2.5*3.1*4.25",
      ["Volume = length × width × height.", "$2.5 \\times 3.1 \\times 4.25 = 32.9375$ cm³.", "The least precise measurements have 2 significant figures.", "33 cm³."],
      "$32.9375$ cm³ on a calculator; to 2 significant figures, 33 cm³.")),
    D(3, X(2, "o3", "A calculator gives a runner's speed as 8.130081301 m/s, from 100 m and 12.3 s. Explain why it should be written as 8.13 m/s.",
      "The time was measured to 3 significant figures, the tenth of a second, so it could be out by a few hundredths of a second. That limits the speed to about 3 significant figures too. Writing all the calculator's digits would claim a precision the stopwatch never had, so the answer is rounded at the end to 3 significant figures: 8.13 m/s.",
      ["Says the time is given to 3 significant figures.", "Says the measurement limits how precise the answer can be.", "Says the extra digits claim a precision that isn't there.", "Rounds once, at the end, to 3 significant figures."],
      ["How precisely was the time measured?", "Can a calculated answer be more precise than the data?", "What would all those digits claim?", "When should you round, and to what?"],
      "The data have 3 significant figures, so the answer gets 3.")),
    D(3, C(3, "o3", "Two lengths, 12.3 cm and 0.45 cm, are added. How should the total be written?",
      [("12.8 cm", "Yes: 12.3 is known only to tenths, so the sum is too."), ("12.75 cm", "That claims hundredths, but 12.3 cm is known only to tenths.", DIGITS),
       ("13 cm", "That throws away the tenths, which both lengths do tell you."), ("12.7 cm", "12.75 rounds up to 12.8.")],
      ["For adding, what matters is the last decimal place each number is known to.", "12.3 is known to tenths; 0.45 to hundredths.", "The total can only be known to tenths.", "12.75 rounds to 12.8 cm."],
      "12.8 cm: when adding, keep the decimal places of the least precise number."), ch=True),
    # ---- Day 4: the thickness of a sheet of paper; orders of magnitude ----
    D(4, DATA(2, "o3", "Use your own table: plot the height of the stack (up) against the number of sheets (across), and draw the best straight line through the origin. Its gradient is the thickness of one sheet. What is it, in mm?", "slope0", 0, 1, 0.1015, "mm",
      ["Plot height on the vertical axis and the number of sheets on the horizontal axis.", "Draw the best straight line through the origin.", "Gradient = height ÷ number of sheets, from a large triangle.", "The gradient is {value} mm."],
      "From the data, the gradient is {value} mm: about a tenth of a millimetre, or 100 µm.", tol=0.05)),
    TOOL(C(2, "o3", "Your calculator gives the gradient as 0.10145 mm, and your heights were read to 3 significant figures. How should you quote the thickness of one sheet?",
      [("0.101 mm, to 3 significant figures", "Yes: the same as the heights it came from."),
       ("0.10145 mm, every digit shown", "The heights don't support five figures.", DIGITS),
       ("0.1 mm, to 1 significant figure", "That throws away precision the data do have."),
       ("100 mm, after converting to µm", "0.101 mm is 101 µm, not 100 mm.")],
      ["How many significant figures do the heights have?", "Three.", "So how many should the answer have?", "Three: 0.101 mm."],
      "0.101 mm: three significant figures, like the data.")),
    D(4, E(2, "o4", "A grain of rice has a mass of about 0.02 g. Roughly how many grains are in a 1 kg bag?", 50000, "", 3,
      ["Put both masses in grams.", "1 kg = 1000 g.", "Divide 1000 g by 0.02 g.", "About 50 000 grains."],
      "$1000 \\div 0.02 = 50\\,000$: about 5 × 10⁴ grains.")),
    D(4, C(1, "o4", "Which is closest to the height of a three-storey building?",
      [("10 m", "Yes: about 3 m a storey."), ("1 m", "That is about a child's height."), ("100 m", "That is a 30-storey tower."), ("1000 m", "That is taller than the world's tallest building.")],
      ["How tall is one storey of a building?", "About 3 m.", "Three storeys are about 9 m.", "To the nearest power of ten: 10 m."],
      "About 10 m.")),
    D(4, X(3, "o4", "Estimate how many times your heart beats in a year. Show each step, and give your answer to the nearest order of magnitude.",
      "A resting heart beats about 70 times a minute; round it to 100 for an order of magnitude, or keep 70 for a better estimate. A year has about 60 × 24 × 365 ≈ 500 000 minutes. So the heart beats about 70 × 500 000 = 3.5 × 10⁷ times a year: to the nearest order of magnitude, 10⁷.",
      ["Gives a sensible heart rate, about 60–100 beats a minute.", "Finds the minutes in a year, about 5 × 10⁵.", "Multiplies to get a few times 10⁷.", "Gives the order of magnitude, 10⁷."],
      ["How many beats in a minute?", "How many minutes in an hour, a day, a year?", "Multiply the beats by the minutes.", "Round to the nearest power of ten."],
      "About 70 × 500 000 ≈ 3.5 × 10⁷: order of magnitude 10⁷.")),
    D(4, E(3, "o4", "India has about 1.4 billion people, and each drinks about 2 litres of water a day. Roughly how many litres of drinking water does India need each day?", 2.8e9, "L", 3,
      ["1.4 billion is 1.4 × 10⁹.", "Multiply by 2 litres each.", "About 2.8 × 10⁹ L.", "Roughly 3 × 10⁹ litres."],
      "$1.4 \\times 10^9 \\times 2 \\approx 3 \\times 10^9$ litres a day."), ch=True)],
  exit=[
    N(1, "o1", "Green light has a wavelength of 530 nm. What is that in metres?", 5.3e-7, "m", "530e-9",
      ["n means 10⁻⁹.", "530 × 10⁻⁹ m.", "Standard form: move the point two places.", "5.3 × 10⁻⁷ m."],
      "$530 \\times 10^{-9} = 5.3 \\times 10^{-7}$ m."),
    N(2, "o2", "A bus travels at 54 km/h. How far does it go in 10 s?", 150, "m", "54/3.6*10",
      ["Change the speed to m/s first.", "$54 \\div 3.6 = 15$ m/s.", "Distance = speed × time.", "$15 \\times 10 = 150$ m."],
      "15 m/s × 10 s = 150 m."),
    C(2, "o2", "Which of these is the same as 1 m²?",
      [("10 000 cm²", "Yes: 100 cm × 100 cm."), ("100 cm²", "That uses the length factor without squaring it.", SQUARE), ("1000 cm²", "The factor for areas is 100², not 1000."), ("1 000 000 cm²", "That would be cubing the factor, as for volumes.")],
      ["A square 1 m on each side.", "Each side is 100 cm.", "Multiply the sides.", "10 000 cm²."],
      "10 000 cm²."),
    C(2, "o3", "A calculation from data given to 2 significant figures shows 7.348 on the calculator. How should you write the answer?",
      [("7.3", "Yes: two significant figures."), ("7.348", "That claims more precision than the data have.", DIGITS), ("7.35", "That is three significant figures."), ("7", "That is only one significant figure.")],
      ["How many significant figures did the data have?", "Two.", "Keep the first two figures: 7 and 3.", "The next digit is 4, so round down: 7.3."],
      "7.3."),
    C(1, "o4", "What is the order of magnitude of the mass of an apple?",
      [("10⁻¹ kg", "Yes: about 0.1 kg, or 100 g."), ("10⁻³ kg", "That is a gram: about a paper clip."), ("10¹ kg", "That is 10 kg: a big bag of rice."), ("10³ kg", "That is a tonne: a small car.")],
      ["About how many grams is an apple?", "Roughly 100–200 g.", "100 g = 0.1 kg.", "0.1 kg = 10⁻¹ kg."],
      "About 0.1 kg = 10⁻¹ kg.")],
  prediction=PRED("length",
    "Gravity stays at 9.8 m/s². You will change the length of the pendulum from 0.50 m to 1.00 m, and count the complete swings in one minute.",
    "A longer pendulum swings more slowly: its period grows from 1.42 s to 2.01 s, about 1.4 times longer, not twice. A minute is 60 s, so the number of swings in it falls from 60 ÷ 1.42 ≈ 42 to 60 ÷ 2.01 ≈ 30. Changing minutes to seconds first is what makes the sum work.",
    look="A pendulum swings from its pivot. The pill at the top shows its period, the time for one complete swing, to three significant figures.",
    output="perMin",
    frm=0.5, to=1.0,
    caption="A longer pendulum takes longer over each swing, so fewer swings fit into a minute."),
  inv=INV("How thick is one sheet of paper?",
          "Number of sheets in the stack: 50, 100, 150, 200 and 250", "Height of the stack (mm), read on a ruler",
          ["The same kind of paper, from one new pack", "Sheets squeezed flat, with no gaps", "The same ruler, read at eye level"],
          ["Count out 50 sheets and squeeze them together between two books.", "Read the height of the stack on a ruler to the nearest half millimetre.",
           "Repeat for 100, 150, 200 and 250 sheets.", "One sheet is far too thin to measure on its own; a stack of many is not."],
          "No hazards, but paper edges can cut: handle stacks carefully.",
          [("Number of sheets", ""), ("Height of stack", "mm")],
          "Plot height against the number of sheets and draw the best straight line through the origin. The gradient is the thickness of one sheet. Quote it to a sensible number of significant figures, in mm and in µm."),
  sample=[[50, 5.0], [100, 10.0], [150, 15.5], [200, 20.0], [250, 25.5]],
  vocab=[("SI units", "The international system of units, built from base units such as the metre, kilogram and second."),
         ("Prefix", "A word or letter in front of a unit that multiplies it by a power of ten, such as kilo (10³)."),
         ("Standard form", "A number written as a number from 1 to 10 times a power of ten, such as 4.5 × 10⁶."),
         ("Significant figures", "The digits in a measurement that carry meaning about its precision."),
         ("Conversion factor", "A fraction equal to one, such as 1000 m/1 km, used to change units."),
         ("Order of magnitude", "A quantity rounded to the nearest power of ten.")],
  judge=J("Two students give the speed of a runner who ran 100 m in 12.3 s.",
          "Asha: “8.130081301 m/s. That's what the calculator says, so it's the most accurate answer.”",
          "Ben: “8.13 m/s. The time was only measured to 3 significant figures, so the speed can't be known any better.”",
          "b", "Ben is right. An answer can't be more precise than its data; the extra digits are noise from the calculator.", DIGITS),
  puzzle=("A recipe from the USA says to bake a cake at 350 degrees. Why would setting an Indian oven to 350 °C be a disaster?",
          "American recipes use the Fahrenheit scale. To convert, take away 32 and multiply by 5/9: (350 − 32) × 5/9 ≈ 177 °C. At 350 °C the cake would burn black long before its middle cooked. A number without its unit is only half a measurement."),
  toolkit=("Significant figures", "Count the significant figures in each measurement: leading zeros don't count, zeros between digits and trailing zeros after a decimal point do. Keep every digit while you calculate, then round the final answer to the same number of significant figures as the least precise measurement."),
  unit_set=dict(title="Unit 1 review: how physics works", intro="Mixed problems from the unit: asking questions and planning fair tests, units and conversions, and significant figures.",
    problems=[
      C(1, "unit", "Asha tests whether a pendulum's length changes its period. Which of these must she keep the same?",
        [("The mass of the bob and the size of the swing", "Yes: they are the control variables."), ("The length of the pendulum", "That is what she is changing on purpose."), ("The period of the pendulum", "That is what she measures."), ("Nothing: a fair test changes everything", "A fair test changes one thing and keeps the rest the same.")],
        ["What is she changing on purpose?", "The length.", "What is she measuring?", "The period: everything else must stay the same."],
        "The mass of the bob and the size of the swing.", topic="meth.fair-test"),
      C(2, "unit", "Which of these is a question a science investigation can answer?",
        [("Does a ball bounce higher from a greater height?", "Yes: it can be tested by measuring."), ("Is red the most beautiful colour in the rainbow?", "That is a matter of taste, not measurement."), ("Should everyone play cricket?", "That is a question of values, not of science."), ("Will people like my new invention?", "Opinions can be surveyed, but they aren't a physical measurement.")],
        ["A scientific question can be answered by measuring.", "Which choice names quantities you could measure?", "Drop height and bounce height.", "So the bouncing ball."],
        "Does a ball bounce higher from a greater height?", topic="meth.fair-test"),
      N(1, "unit", "A scooter travels at 36 km/h. What is its speed in m/s?", 10, "m/s", "36/3.6",
        ["Divide km/h by 3.6.", "$36 \\div 3.6$.", "10.", "10 m/s."],
        "$36 \\div 3.6 = 10$ m/s.", topic="meth.units"),
      N(2, "unit", "A pendulum makes 20 swings in 28.4 s. What is its period, to 3 significant figures?", 1.42, "s", "28.4/20",
        ["The period is the time for one swing.", "Divide the total time by the number of swings.", "$28.4 \\div 20 = 1.42$ s.", "1.42 s, to 3 significant figures like the timing."],
        "$28.4 \\div 20 = 1.42$ s.", topic="meth.sigfigs"),
      C(2, "unit", "In an investigation of how a ramp's height affects a ball's speed at the bottom, what is the dependent variable?",
        [("The ball's speed at the bottom", "Yes: it is what you measure."), ("The height of the ramp", "That is the independent variable, the one you change."), ("The mass of the ball that rolls down the ramp", "That should be kept the same: a control variable."), ("The length of the ramp", "That should also be kept the same.")],
        ["Which quantity do you change on purpose?", "The ramp's height.", "Which quantity do you measure as a result?", "The ball's speed: the dependent variable."],
        "The ball's speed at the bottom.", topic="meth.fair-test"),
      N(2, "unit", "A garden is 12.5 m by 8.4 m. What is its area in cm²?", 1.05e6, "cm²", "12.5*8.4*1e4",
        ["Find the area in m² first.", "$12.5 \\times 8.4 = 105$ m².", "1 m² = 10 000 cm².", "$105 \\times 10\\,000 = 1.05 \\times 10^6$ cm²."],
        "105 m² × 10 000 = 1.05 × 10⁶ cm².", topic="meth.units"),
      C(2, "unit", "Why do scientists repeat a measurement several times and take the mean?",
        [("Random errors partly cancel, so the mean is more reliable", "Yes."), ("The first reading is always wrong", "Not always; any single reading may be a little off."), ("Repeating makes every reading exactly the same", "Readings still vary; the mean averages that out."), ("It changes the true value of the quantity", "The true value stays the same; only our estimate improves.")],
        ["Why don't repeated readings agree exactly?", "Small random errors, such as reaction time.", "What happens to random errors when you average?", "They partly cancel."],
        "Random errors partly cancel, so the mean is more reliable.", topic="meth.measure")]))

# Mastery: o3 and o4 (significant figures, orders of magnitude) count towards meth.sigfigs; o1 and o2 towards SI units
# and conversions (the default).
def _topic(pr):
    if pr.get("type") == "multi":
        for q in pr["parts"]: _topic(q)
    elif pr.get("outcome") in ("o3", "o4"): pr["_topic"] = "meth.sigfigs"
for _pr in A1["problems"] + A1["exit"] + [w["_turn"][1] for w in A1["workedExamples"] if w.get("_turn")]: _topic(_pr)
