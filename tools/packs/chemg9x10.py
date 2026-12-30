"""Grade 9 Chemistry, X10 Giant structures (written for IGCSE 2.6 with its Supplement; ICSE has a part of it in Class 8, CBSE in Class 10).
Two concepts: giant covalent structures (diamond, graphite, silica); and how the structure decides what a solid can do.
Facts used: diamond: density 3.5 g/cm³, C–C 0.154 nm, hardness 10, the best conductor of heat of all common solids; without air it turns to graphite from about 1700 °C;
graphite: density 2.3 g/cm³, 0.142 nm inside
a layer, 0.335 nm from layer to layer, turns to gas at about 3600 °C; silica melts at about 1710 °C, hardness 7; iodine melts at 114 °C; C60 has 12 pentagons and
20 hexagons (1985); a carbon atom weighs 2.0 × 10^-23 g; Smithson Tennant burnt diamond in 1797; graphene from sticky tape, Geim and Novoselov, 2004."""
from lib import *
from draw import P, ar, big, box, circ, dot, gl, ic, ln, sw, tx, set_topics
import math

WEAK = "Graphite is soft because the bonds between its atoms are weak."
MOLE = "Diamond and silica are made of small molecules."
EASY = "All substances with covalent bonds melt easily."

# ---------- pictures: atoms in space, seen a little from above ----------
def net(A, B, X, Y, s, th=0.5, ph=0.3, r=7, cols=(4, 2, 1)):
    Q = []
    for x, y, z, k in A:
        a = x * math.cos(th) + z * math.sin(th); b = -x * math.sin(th) + z * math.cos(th)
        Q.append((X + s * a, Y + s * (y * math.cos(ph) - b * math.sin(ph)), b * math.cos(ph) + y * math.sin(ph), k))
    parts = [(Q[i][2], 'a', i) for i in range(len(Q))] + [((Q[i][2] + Q[j][2]) / 2 - .02, 'b', (i, j)) for i, j in B]
    out = []
    for z, k, i in sorted(parts, key=lambda p: p[0]):
        if k == 'a': out.append(circ(round(Q[i][0], 1), round(Q[i][1], 1), r if Q[i][3] != 1 else r * .8, cols[Q[i][3]]))
        else: out.append(ln([[round(Q[n][0], 1), round(Q[n][1], 1)] for n in i], 4, 2.2))
    return out
def near(A, d, same=False): return [(i, j) for i in range(len(A)) for j in range(i + 1, len(A)) if math.dist(A[i][:3], A[j][:3]) < d and (not same or A[i][1] == A[j][1])]
def diamond(lim=0.92):
    A = []
    for i in range(2):
        for j in range(2):
            for k in range(2):
                for a, b, c in ((0, 0, 0), (.5, .5, 0), (.5, 0, .5), (0, .5, .5), (.25, .25, .25), (.75, .75, .25), (.75, .25, .75), (.25, .75, .75)):
                    q = (i + a - .875, j + b - .875, k + c - .875)
                    if math.hypot(*q) < lim: A.append((*q, 0))
    B = near(A, .45); keep = [i for i in range(len(A)) if any(i in b for b in B)]; A = [A[i] for i in keep]
    return A, near(A, .45)
def layers(n=3, gap=1.55, R=1.95):
    A = []
    for m in range(n):
        for i in range(-3, 4):
            for j in range(-3, 4):
                for q in (0, 1):
                    x = math.sqrt(3) * (i + j / 2) + (m % 2) * math.sqrt(3) / 2; z = 1.5 * j + q + (m % 2) * .5 - .5
                    if math.hypot(x, z) < R: A.append((x, (m - (n - 1) / 2) * gap, z, 0))
    B = near(A, 1.06, True); keep = [i for i in range(len(A)) if any(i in b for b in B)]; A = [A[i] for i in keep]
    return A, near(A, 1.06, True)
def silica():
    A, B = diamond(.8); n = len(A)
    O = [tuple((A[i][k] + A[j][k]) / 2 for k in range(3)) + (1,) for i, j in B]
    return A + O, [p for m, (i, j) in enumerate(B) for p in ((i, n + m), (n + m, j))]
DA, DB = diamond(); GA, GB = layers(); SA, SB = silica()
DIA = P(214, [*net(DA, DB, 112, 104, 92), tx('each atom: 4 bonds', 268, 156, 1), tx('in all directions,', 268, 122, 4), tx('without end', 268, 104, 4), tx('no free electrons', 268, 70, 2), tx('diamond', 112, 0, None)],
        "A piece of diamond: every carbon atom is joined to four others, in all directions. It has no free electrons.")
GRA = P(214, [*net(GA, GB, 112, 108, 38, th=.35, ph=.42), tx('each atom: 3 bonds', 268, 160, 1), tx('strong inside a layer', 268, 126, 4), tx('weak between them,', 268, 98, 2), tx('so they slide', 268, 80, 2), tx('1 free electron each', 268, 46, 3), tx('graphite', 112, 0, None)],
        "A piece of graphite: three flat layers of hexagons. Every carbon atom is joined to three others in its layer. The layers are held together only weakly, and one electron of each atom is free.")
SIL = P(214, [*net(SA, SB, 112, 104, 100), tx('silicon: 4 bonds', 268, 156, 4), tx('oxygen: 2 bonds', 268, 134, 2), tx('twice as many', 268, 98, 1), tx('oxygen atoms: SiO₂', 268, 80, 1), tx('silica', 112, 0, None)],
        "A piece of silica: every silicon atom is joined to four oxygen atoms, and every oxygen atom to two silicon atoms.")
STACK = DIAG([-0.5, -2.2, 11, 9], [dict(line=[[0, 0], [10.6, 0]], c=4, w=2), dict(box=[1.4, 0, 4, "=max(0.12,8*t/500)"], c=4, fill=True), dict(text="pencil line, {t} nm", at=[5.8, 4], anchor="start", c=1), dict(text="paper", at=[3.4, -1.3], c=4)],
             "A block of graphite on paper. Its height is the thickness of a pencil line.", w=340, h=190, stretch=True)

X10 = pack2("X10", year="chem-g9", sim="giants", covers=["chem.giant", "chem.structure-props"], prereq=["chem.covalent", "chem.molecules", "chem.metallic"], focus="giant structures",
  outcomes=["I can describe how the atoms are joined in diamond and in graphite.",
            "I can explain the hardness, the melting point, the current and the uses of both from their structures.",
            "I can describe silica, and compare it with diamond.",
            "I can tell from its properties whether a solid is a giant structure, or made of small molecules."],
  hook="Your aunt has a diamond in her ring, and you have a pencil in your hand. Heat them both to white heat in pure oxygen. Both begin to glow, get smaller and are gone. From each comes nothing but carbon dioxide. So both are pure carbon, and nothing else. Then why does one of them scratch glass, and the other one rub off on paper?",
  reveal="The atoms are the same. It is how they hold on to one another that is different. In diamond each atom has four strong bonds, up, down and to all sides, in one huge net. To scratch it you would have to break millions of them. In graphite each atom has only three, all in one flat sheet, and the sheets lie on each other like the pages of a book. Your pencil leaves whole sheets behind. An Englishman, Smithson Tennant, proved in 1797 that it is one element: equal masses of both gave equal amounts of carbon dioxide.",
  core="Most covalent substances are made of small molecules. A few are not: in a **giant covalent structure** the strong bonds go on from atom to atom without end. The whole crystal is one piece. In **diamond** each carbon atom has four bonds, and that makes it hard. In **graphite** it has three, in layers that slide, and its fourth electron is free, so graphite conducts. **Silica**, SiO₂, is built like diamond. To melt any of them, strong bonds must break, and so they melt only at very high temperatures.",
  chapter=[
    SEC("One element, two solids",
        "Diamond and graphite are **allotropes**: different forms of the same element. A diamond isn't made of molecules. Where would one of them end? Every carbon atom shares its four outer electrons with four neighbours, and each of these with four more. In a ring stone of one carat, 0.2 g, that goes on for $10^{22}$ atoms. The formula of diamond is simply C.\n\nBecause the bonds point in all directions and are all equally strong, no part of it can give way. Diamond is the hardest natural material. Drills and glass cutters have diamonds on their tips. All its outer electrons are used up in bonds. None is free, so diamond doesn't conduct electricity.",
        figure=DIA),
    SEC("The book of layers",
        "In graphite each atom has three neighbours, in flat sheets of hexagons. Inside a sheet the bonds are even stronger than in diamond. But from sheet to sheet the distance is more than twice as large, and only weak forces act there. So the sheets slide. That is why graphite writes, and why locks and hot machines are greased with it, where oil would burn.\n\nEach atom uses three of its four outer electrons for bonds. The fourth is free to run along the sheet. So graphite **conducts**, as a metal does. It is used for electrodes, because it conducts, doesn't melt and hardly reacts.",
        figure=GRA, explore=EXPLORE([("t", "Thickness of the line", 10, 500, 10, 100, "nm")], STACK, [("Layers of carbon atoms", "t/0.335", "")], title="How thick is a pencil line?", text="The layers are 0.335 nm apart. How many lie on top of each other in a line of 100 nm? A hair is 70,000 nm thick.")),
    SEC("Sand is a giant, too",
        "Quartz, and with it most of the sand on a beach, is **silica**, silicon(IV) oxide. Each silicon atom has four oxygen neighbours, and each oxygen atom sits between two silicon atoms. So there are twice as many oxygen atoms, and we write SiO₂. This formula gives the ratio. It doesn't mean that there are molecules of three atoms.\n\nThe net is built like that of diamond, and it has the same effects: silica is hard, melts only at about 1700 °C, doesn't conduct and doesn't dissolve in water. Furnaces are lined with it, and sandpaper used to be made with it.",
        figure=SIL),
    SEC("What has to break?",
        "Carbon dioxide has covalent bonds, too, and yet it is a gas. When dry ice turns to gas, the bonds **inside** the molecules stay whole. Only the weak forces **between** the molecules give way. In a giant structure there is no between. To melt it, the strong bonds themselves must break, and that takes a lot of heat. So ask of each solid: what has to break? Weak forces between molecules: soft, melts easily, as with iodine and wax. A net of strong bonds: hard, melts at thousands of degrees."),
    SEC("Reading the signs",
        "Four kinds of solids can be told apart by a few tests. **Small molecules**: low melting point, never a current. **Ions**: high melting point, a current when melted or dissolved. **Metals**: a current at any time, and they can be hammered flat. **Giant covalent**: a very high melting point, insoluble in everything, and no current. Graphite is the exception, for its current. There is even a kind of carbon with small molecules: C₆₀, a ball of sixty atoms with the pattern of a football. It is soft and dissolves in oil.")],
  points=["Diamond: four strong bonds for each atom, in all directions. Hard, no current.",
          "Graphite: three bonds, in layers that slide, and one free electron. Soft, conducts.",
          "Silica, SiO₂: built like diamond, with an oxygen atom in every bond.",
          "To melt a giant structure, strong bonds must break: a very high melting point.",
          "In small molecules only the weak forces between them break: a low melting point."],
  eqs=[("C + O_2 \\rightarrow CO_2", "It holds for diamond and for graphite: equal masses of both give equal masses of the same gas."),
       ("\\text{Si} : \\text{O} = 1 : 2", "Four bonds for each silicon atom, two for each oxygen atom.")],
  mis=[(WEAK, "Inside a layer they are stronger than those in diamond. It is the layers that hardly hold on to each other."),
       (MOLE, "The bonds go on through the whole crystal. SiO₂ is the ratio of the atoms, and not a molecule."),
       (EASY, "That holds for small molecules. In a giant structure the strong bonds themselves would have to break.")],
  worked=[
    WX("Why is it SiO₂?", "In silica each silicon atom has four bonds to oxygen, and each oxygen atom has two bonds to silicon. Why is the formula SiO₂?",
       [STEP("plan", "Count the bonds from both sides. It must be the same number."),
        STEP("solve", "100 silicon atoms have $100 \\times 4 = 400$ bonds."), STEP("solve", "Each oxygen atom takes 2 of them: $400/2 = 200$ oxygen atoms."), STEP("solve", "100 : 200 = 1 : 2."),
        STEP("check", "With the valencies: silicon 4, oxygen 2. Crossing them gives SiO₂ as well.")],
       "One silicon for two oxygen atoms: SiO₂", slip="Writing SiO₄, because each silicon atom has four oxygen neighbours. They belong half to the next one."),
    WX("What kind of solid is it?", "Solid A melts at 80 °C, and never conducts. B melts at 801 °C, and conducts when melted. C melts at 2730 °C, is very hard, and never conducts. What are they?",
       [STEP("plan", "Look at the melting point first, then at the current."),
        STEP("solve", "A: melts easily, no current: small molecules."), STEP("solve", "B: high, and a current when melted: ions."), STEP("solve", "C: extremely high, hard, no current: a giant covalent structure."),
        STEP("check", "They could be naphthalene, common salt and silicon carbide. It fits.")],
       "A small molecules, B ions, C giant covalent", slip="Calling B a metal. A metal would conduct as a solid, too."),
    WX("How many atoms are in the ring?", "A diamond of one carat weighs 0.20 g. A carbon atom weighs $2.0 \\times 10^{-23}$ g. How many atoms are joined in this one crystal, and how many bonds hold them?",
       [STEP("plan", "Atoms: mass divided by the mass of one. Bonds: four for each atom, but each bond belongs to two atoms."),
        STEP("solve", "$0.20/(2.0 \\times 10^{-23}) = 1.0 \\times 10^{22}$ atoms."), STEP("solve", "$4/2 = 2$ bonds for each atom: $2.0 \\times 10^{22}$ bonds."),
        STEP("check", "All of them hang together. That is why we say: a giant.")],
       "$1.0 \\times 10^{22}$ atoms and $2.0 \\times 10^{22}$ bonds", slip="Counting every bond twice, once from each end.",
       figure=P(120, [circ(80, 60, 13, 4), *[z for a in (90, 180, 270, 0) for z in (ln([[80 + 13 * math.cos(math.radians(a)), 60 + 13 * math.sin(math.radians(a))], [80 + 40 * math.cos(math.radians(a)), 60 + 40 * math.sin(math.radians(a))]], 1, 4),)], tx('4 bonds', 80, 4, 1), circ(206, 60, 13, 4), circ(286, 60, 13, 4), ln([[219, 60], [273, 60]], 1, 4), tx('one bond, two owners', 246, 90, 1), tx('so 2 for each atom', 246, 24, 3)], "An atom with four bonds. Beside it a single bond that belongs to two atoms: so there are two bonds for each atom.")),
    WX("Pencil or wire?", "Copper has about $8.5 \\times 10^{22}$ free electrons in 1 cm³. Graphite has one free electron for each atom, and $1.1 \\times 10^{23}$ atoms in 1 cm³. But copper conducts far better. How can that be?",
       [STEP("plan", "Compare how many electrons are free, and then ask how freely they move."),
        STEP("solve", "Graphite: one for each atom, so $1.1 \\times 10^{23}$ in 1 cm³. That is even more than in copper."), STEP("solve", "But they run only along the layers. From layer to layer they can hardly cross."), STEP("solve", "A pencil lead is made of countless tiny flakes that point in all directions, with clay between them."),
        STEP("check", "So the number isn't everything. Along a single perfect sheet graphite conducts very well.")],
       "The electrons in graphite are free only along the layers", slip="Thinking that more free electrons always mean a better conductor.",
       your_turn=(1, N(1, "o2", "How many of its four outer electrons does a carbon atom in graphite **not** use for bonds?", 1, "", "4-3",
           ["How many bonds has each atom?", "Three.", "One electron for each bond.", "$4 - 3 = 1$."], "$4 - 3 = 1$.", tol=0.001)))],
  problems=[
    # ---- Day 1: diamond and graphite ----
    D(1, N(1, "o1", "How many other carbon atoms is each carbon atom in diamond joined to?", 4, "", "4",
      ["How many outer electrons has carbon?", "Four.", "In diamond it shares all of them.", "Four bonds, four neighbours."],
      "Four.", tol=0.001)),
    D(1, C(1, "o1", "Which sentence about **graphite** is right?",
      [("Each atom has four bonds in all directions", "That is diamond."), ("*Each atom has three bonds, all in one flat layer", "Yes: a sheet of hexagons."), ("Its atoms are joined in pairs", "Pairs are found in iodine or oxygen."), ("Its layers are held together by strong bonds", "Between the layers the forces are weak. That is why they slide.")],
      ["What shape do the atoms make in a layer?", "Hexagons.", "How many neighbours has a corner of a honeycomb?", "Three."],
      "Three bonds in a flat layer.")),
    D(1, C(1, "o1", "Diamond and graphite are allotropes. What does that mean?",
      [("They are two elements that look alike", "They look quite different, and they are one element."), ("*They are two forms of the same element", "Yes: both are pure carbon."), ("They are two compounds of carbon", "There is nothing but carbon in them."), ("They are two isotopes of carbon", "Isotopes differ in the nucleus. Here only the bonds are different.")],
      ["What do you get when you burn each of them?", "Only carbon dioxide.", "So what are they made of?", "Only carbon."],
      "Two forms of one element.")),
    D(1, C(1, "o2", "What does a pencil leave on the paper?",
      [("single atoms of lead", "There is no lead in a pencil. It is graphite with clay."), ("*thin flakes of graphite", "Yes: the layers slide off."), ("a black liquid that dries", "It is solid all the time."), ("molecules of carbon dioxide", "That would be an invisible gas.")],
      ["What is a pencil lead made of?", "Graphite and clay.", "What can the layers of graphite do?", "Slide off each other, and stay on the paper."],
      "Flakes of graphite.")),
    D(1, S(2, "o2", "Yusuf explains why graphite is soft. Which line is wrong?",
      ["Its atoms form flat layers.", "Inside a layer the bonds are weak.", "Between the layers there are only weak forces.", "So the layers slide over each other."], 1,
      "The bonds inside a layer are strong, even stronger than in diamond. Only the forces between the layers are weak.",
      ["At what temperature does graphite turn to gas?", "At about 3600 °C.", "Would weak bonds stand that?", "No. So line 2 is wrong."],
      "Line 2: inside a layer the bonds are strong.")),
    D(1, X(3, "o2", "A mechanic greases the lock of a furnace door with graphite powder, and not with oil. Explain with its structure why graphite works there, and why oil wouldn't.",
      "Graphite consists of layers that are held together only by weak forces, so they slide over each other. The powder lies between the metal parts and lets them slide. Inside each layer the atoms are joined by strong bonds, so graphite neither melts nor boils away in the heat of the door. Oil is made of small molecules. Near the furnace it would get thin, turn to vapour or burn, and then nothing would be left to grease the lock.",
      ["Says that the layers of graphite slide.", "Says that the bonds inside the layers are strong.", "Concludes that graphite stands the heat.", "Says that oil has small molecules, and evaporates or burns."],
      ["What must a grease do?", "Let two surfaces slide.", "What must it stand here?", "Great heat. Oil burns, and graphite doesn't melt."],
      "Its layers slide, and its strong bonds stand the heat.")),
    D(1, N(3, "o1", "In 1 cm³ of diamond there are 3.5 g of carbon, and in 1 cm³ of graphite 2.3 g. A carbon atom weighs $2.0 \\times 10^{-23}$ g. How many more atoms are packed into the cubic centimetre of diamond, in units of $10^{22}$?", 6, "", "(3.5-2.3)/2.0e-23/1e22",
      ["Diamond: $3.5/(2.0 \\times 10^{-23}) = 17.5 \\times 10^{22}$.", "Graphite: $2.3/(2.0 \\times 10^{-23}) = 11.5 \\times 10^{22}$.", "Take the difference.", "$6 \\times 10^{22}$: the wide gaps between the layers cost room."],
      "$(3.5 - 2.3)/(2.0 \\times 10^{-23}) = 6 \\times 10^{22}$.", tol=0.02), ch=True),
    # ---- Day 2: silica, small or giant ----
    D(2, C(1, "o3", "What does the formula SiO₂ tell you about silica?",
      [("It is made of molecules with three atoms", "There are no molecules. The net goes on through the whole grain.", MOLE), ("*There are two oxygen atoms for each silicon atom", "Yes: it is the ratio."), ("Each silicon atom has two bonds", "It has four."), ("Silicon and oxygen are mixed in it", "They are joined by strong bonds.")],
      ["Are there molecules in a giant structure?", "No.", "So what can the small 2 mean?", "Only the ratio of the atoms."],
      "It gives the ratio 1 : 2.")),
    D(2, N(1, "o3", "In a grain of quartz there are 500 million silicon atoms. How many million oxygen atoms are there?", 1000, "", "500*2",
      ["What is the ratio of Si to O?", "1 to 2.", "$500 \\times 2$.", "1000 million."],
      "$500 \\times 2 = 1000$ million.", tol=0.001)),
    D(2, C(2, "o4", "Carbon dioxide and silica are both oxides, with the formulas CO₂ and SiO₂, and with covalent bonds. Why is one a gas and the other a stone?",
      [("The bonds in carbon dioxide are weak", "They are very strong. But they needn't break to make it a gas."), ("*CO₂ is made of small molecules, SiO₂ is one giant net", "Yes: only weak forces act between the CO₂ molecules."), ("Silicon atoms are heavier and fall together", "Mass alone doesn't do it. Look at how they are joined."), ("Carbon is a gas, and silicon is a stone", "Carbon is a solid. Think of coal.")],
      ["What breaks when dry ice becomes a gas?", "Only the weak forces between the molecules.", "And when silica melts?", "The strong bonds of the net."],
      "Small molecules against a giant net.")),
    D(2, O(2, "o4", "Order these by how much heat they stand before they melt or turn to gas, the least first.",
      ["oxygen, small molecules", "iodine, larger molecules", "common salt, ions", "silica, a giant net", "graphite, a giant net in layers"],
      ["Which is a gas at room temperature?", "Oxygen.", "Iodine melts at 114 °C, salt at 801 °C.", "Silica at 1710 °C. Graphite stands about 3600 °C."],
      "Oxygen, iodine, salt, silica, graphite.")),
    D(2, S(2, "o4", "Deepa explains why iodine melts at 114 °C. Which line is wrong?",
      ["Iodine is made of I₂ molecules.", "Between the molecules there are weak forces.", "On melting, the two atoms of each molecule part.", "That takes little heat, so it melts easily."], 2,
      "The pairs stay together. Only the weak forces between the pairs are overcome. Even the violet vapour is made of I₂ molecules.",
      ["What is liquid iodine made of?", "Of I₂ molecules, as before.", "So which bonds haven't broken?", "The ones inside the molecules. Line 3 is wrong."],
      "Line 3: the molecules stay whole.")),
    D(2, X(3, "o3", "Sand and sugar look alike. Sugar melts in a pan and dissolves in tea. Sand does neither, not even in a potter's kiln at 1200 °C. Explain the difference with the way their atoms are joined.",
      "Sugar is made of molecules. The bonds inside a molecule are strong, but between the molecules there are only weaker forces. A little heat is enough to part them, so sugar melts, and water molecules can pull them away one by one, so it dissolves. Sand is silica, a giant structure. Every silicon atom has four strong bonds to oxygen atoms, and it goes on like that through the whole grain. To melt or dissolve it, these bonds would have to break. That takes about 1700 °C, and water can't do it at all.",
      ["Says that sugar is made of molecules.", "Says that only the forces between them must be overcome.", "Says that sand is a giant structure with strong bonds everywhere.", "Says that these bonds would have to break."],
      ["What parts when sugar dissolves?", "Its molecules, from each other.", "Has sand any molecules that could part?", "No. Its bonds would have to break."],
      "Sugar’s molecules part easily. Sand would have to break its bonds.")),
    D(2, N(3, "o3", "Silica holds 28 u of silicon for 32 u of oxygen. How many kilograms of silicon can be made from 3.0 t of pure quartz sand for solar cells, if a fifth of it is lost on the way?", 1120, "kg", "3000*28/60*0.8",
      ["SiO₂: $28 + 32 = 60$ u.", "Silicon in 3000 kg: $3000 \\times 28/60 = 1400$ kg.", "A fifth is lost, so four fifths are left.", "$1400 \\times 0.8 = 1120$ kg."],
      "$3000 \\times 28/60 \\times 0.8 = 1120$ kg.", tol=0.01), ch=True),
    # ---- Day 3: the model ----
    MODEL(C(1, "o2", "Go through all four solids in the model. Which of them carries an electric current?",
      [("diamond", "All its electrons are used in bonds."), ("*graphite", "Yes: one electron of each atom is free."), ("silica", "No free electrons."), ("iodine", "Its electrons stay in the pairs.")],
      ["Watch the lamp.", "It is dark for three of them.", "Which one has only three bonds for each carbon atom?", "Graphite: its fourth electron is free."],
      "Only graphite.")),
    MODEL(N(2, "o4", "Set the temperature to 1500 °C. How many of the four solids still hold together?", 3, "", "4-1",
      ["Set 1500 °C and change the solid.", "Iodine has melted long ago, at 114 °C.", "Diamond, graphite and silica hold.", "3: the three giant structures."],
      "Diamond, graphite and silica: 3.", tol=0.001)),
    D(3, C(2, "o2", "An electrode in a bath of molten salt must conduct, stand 1000 °C and not react. Why is graphite taken, and not copper or diamond?",
      [("Graphite is cheaper than both, that is all", "It is cheap. But copper would melt, and diamond wouldn't conduct."), ("*It conducts and stands the heat, and the others fail in one", "Yes: only graphite does all of it."), ("Copper doesn't conduct when it is hot", "It does. But it melts at 1085 °C, and it would react."), ("Graphite is harder than copper, and even than diamond", "It is much softer than both.")],
      ["Which of the three conduct?", "Graphite and copper.", "Which of these stands the hot salt?", "Graphite. Copper would soften and react."],
      "Graphite conducts, doesn't melt and hardly reacts.")),
    D(3, N(2, "o2", "A pencil line is 134 nm thick. The layers of graphite are 0.335 nm apart. How many layers lie on top of each other?", 400, "", "134/0.335",
      ["How often does 0.335 go into 134?", "$134/0.335$.", "Multiply both by 1000: $134{,}000/335$.", "400."],
      "$134/0.335 = 400$.", tol=0.01)),
    D(3, K(2, "o4", "Quartz is heated steadily from room temperature until it is a liquid, and further. Pure crystals have a sharp melting point. Which graph shows the temperature **while the quartz melts**?", "temperature (up) against time (across)",
      ["flat", "rising-line", "rising-curve-up", "falling-line"], "flat",
      "Yes: all the heat goes into breaking bonds, and none into making the atoms faster.",
      {"rising-line": "That is before and after. What is the heat used for while the bonds break?", "rising-curve-up": "It doesn't get hotter faster. The heat is used up elsewhere.", "falling-line": "It is still being heated."},
      ["What happens to the bonds while it melts?", "They break.", "Where does the energy for that come from?", "From the flame. So nothing is left to raise the temperature: flat."],
      "Flat, at about 1710 °C.")),
    D(3, E(3, "o2", "With a pencil lead of 2 mm across and 170 mm long you could draw a line 35 km long and 0.5 mm wide, if nothing broke off. Estimate how thick the line is, in nanometres. The lead has $5.3 \\times 10^{-7}$ m³.", 30, "nm", 1.6,
      ["Volume = length × width × thickness.", "The area: $35{,}000 \\times 0.0005 = 17.5$ m².", "$5.3 \\times 10^{-7}/17.5 = 3.0 \\times 10^{-8}$ m.", "30 nm: about ninety layers of atoms."],
      "$5.3 \\times 10^{-7}/17.5 \\approx 3 \\times 10^{-8}$ m = 30 nm.")),
    D(3, X(3, "o2", "Since the 1950s engineers have made diamonds from graphite, at about 1500 °C and 50,000 to 60,000 times the pressure of the air. Explain with the two structures why the pressure is needed, and why the heat.",
      "In graphite the layers are far apart, so 1 cm³ holds fewer atoms than in diamond. High pressure pushes the atoms together and favours the form that takes up less room, and that is diamond. But pressure alone isn't enough. To build the new net, bonds in the layers must break, so that every atom can make four new ones. These bonds are very strong. Only at a high temperature do the atoms shake hard enough to break them and change their places.",
      ["Says that diamond is denser, or packs its atoms closer.", "Says that pressure favours the denser form.", "Says that strong bonds in the graphite must break.", "Says that the heat gives the atoms the energy for it."],
      ["Which of the two takes up less room?", "Diamond.", "What does pressure like?", "Less room. And what does heat do? It breaks bonds."],
      "Pressure favours the denser diamond, and heat lets bonds break and form again."), ch=True),
    # ---- Day 4: the investigation ----
    D(4, DATA(2, "o2", "Use your own table. Plot the height at which the coin slips against the number of coats of pencil. By how many centimetres does the height change with each new coat?", "slope", 0, 1, -0.52, "cm",
      ["Draw the best straight line through your points.", "Take two points far apart on the line.", "Divide the change of the height by the number of coats.", "The gradient is {value} cm for each coat. A minus means: less."],
      "{value} cm for each coat: with more graphite the coin slips sooner.", tol=0.12)),
    TOOL(N(2, "o2", "A coin on two coats of graphite slips at 9.4, 9.7, 9.5, 9.8 and 9.6 cm. Half of the distance between the largest and the smallest reading is a good measure of the uncertainty. How large is it, in centimetres?", 0.2, "cm", "(9.8-9.4)/2",
      ["The largest reading: 9.8.", "The smallest: 9.4.", "$9.8 - 9.4 = 0.4$.", "Half of it: 0.2 cm. So you write 9.6 ± 0.2 cm."],
      "$(9.8 - 9.4)/2 = 0.2$ cm.", tol=0.01)),
    D(4, C(2, "o2", "After many coats the paper is black and shiny, and the slipping height doesn't fall any further. Why?",
      [("The graphite has turned into diamond", "That would take an enormous pressure, and it wouldn't be slippery."), ("*The coin slides on graphite everywhere now", "Yes: once the paper is covered, more layers don't help."), ("The coin has rubbed off all the graphite", "It is still there, black and shiny."), ("Each new coat is weaker than the last", "The coats are the same. But the paper is already covered.")],
      ["What did the coin touch at first?", "Partly paper, and partly graphite.", "And now?", "Only graphite. So the next coat makes no difference."],
      "The paper is covered: the coin slides on graphite alone.")),
    D(4, N(2, "o4", "The table shows four solids. How many of them are giant covalent structures?", 2, "", "2",
      ["Look for a very high melting point.", "P, R and S are high.", "S conducts and can be hammered: a metal.", "P and R: 2. R conducts too, as graphite does, but it crumbles."],
      "P and R: 2.", tol=0.001), table=TABLE(["Solid", "Melts at (°C)", "Current as a solid?", "When hit with a hammer"], [["P", "2600", "no", "breaks, very hard"], ["Q", "146", "no", "breaks, soft"], ["R", "above 3000", "yes", "crumbles into flakes"], ["S", "1535", "yes", "gets flat"]])),
    D(4, C(2, "o2", "A line drawn with a soft pencil can carry a small current, and light a tiny lamp from a 9 V battery. The longer the line, the weaker the light. A drawing in blue ink doesn't conduct at all. Why does the pencil line conduct?",
      [("The pencil has pressed metal into the paper", "There is no metal in it."), ("*It is graphite, with some free electrons", "Yes. But the flakes hardly touch, so a long line is a poor conductor."), ("Black things conduct, and blue ones don't", "Colour has nothing to do with it. Black plastic doesn't conduct."), ("The paper under the line has become wet", "It is dry.")],
      ["What is a pencil line made of?", "Graphite.", "What has graphite that ink hasn't?", "Free electrons."],
      "Graphite has free electrons.")),
    D(4, M("C₆₀ is a ball of 60 carbon atoms with 12 pentagons and 20 hexagons, like a football. In it each atom is joined to three others.",
      [N(2, "o4", "How many bonds between neighbours does one ball have?", 90, "", "60*3/2",
         ["60 atoms with 3 each: 180.", "Each bond has two ends.", "$180/2$.", "90."], "$60 \\times 3/2 = 90$.", tol=0.001),
       C(2, "o4", "C₆₀ turns to vapour at about 600 °C, graphite only at 3600 °C. Why so much earlier?",
         [("Its bonds are weaker than those in graphite", "They are nearly the same. They don't break at 600 °C."), ("*It is made of molecules, and only these must part", "Yes: the balls stay whole."), ("It is lighter, because it is hollow", "A hollow shape doesn't lower the boiling point by itself."), ("It isn't made of carbon alone", "It is: C₆₀.")],
         ["Is C₆₀ a giant or a molecule?", "A molecule, with 60 atoms.", "What must break to part the molecules?", "Only the weak forces between them."], "Small molecules with weak forces between them.")])),
    D(4, N(3, "o2", "A layer of graphite one atom thick is called graphene. One square metre of it has $3.8 \\times 10^{19}$ atoms, each of $2.0 \\times 10^{-23}$ g. How many square metres could you cover with one gram?", 1316, "m²", "1/(3.8e19*2.0e-23)",
      ["The mass of 1 m²: $3.8 \\times 10^{19} \\times 2.0 \\times 10^{-23}$ g.", "$= 7.6 \\times 10^{-4}$ g.", "$1/(7.6 \\times 10^{-4})$.", "1300 m²: three basketball courts from one gram of pencil lead."],
      "$1/(7.6 \\times 10^{-4}) = 1300$ m².", tol=0.02), ch=True)],
  exit=[
    C(1, "o1", "What do diamond and graphite have in common?",
      [("the number of bonds of each atom", "Four in one, three in the other."), ("*the kind of atoms", "Yes: only carbon."), ("the hardness", "They are at the two ends of the scale."), ("the way they conduct", "Only graphite conducts.")],
      ["What are they made of?", "Carbon.", "And how are the atoms joined?", "Differently."], "Both are pure carbon."),
    C(2, "o2", "Why can graphite carry a current, and diamond not?",
      [("Graphite is black, and black things conduct", "Colour doesn't decide it."), ("*In graphite one outer electron of each atom is free", "Yes: only three are used for bonds."), ("Graphite has weaker bonds than diamond", "Inside the layers they are stronger.", WEAK), ("Graphite holds traces of metal", "Pure graphite conducts, too.")],
      ["What carries a current in a solid?", "Free electrons.", "How many are left over in graphite?", "One for each atom."], "One free electron for each atom."),
    N(1, "o3", "How many silicon atoms is each oxygen atom in silica joined to?", 2, "", "2",
      ["Where does an oxygen atom sit?", "Between two silicon atoms.", "What is the valency of oxygen?", "Two."], "Two: it has two bonds.", tol=0.001),
    C(2, "o4", "A white solid melts at 2050 °C, is very hard, and doesn't dissolve in water. What is it **not**?",
      [("a giant structure", "It could well be one."), ("*a substance of small molecules", "Yes: these would melt far below 2050 °C."), ("a substance with strong bonds", "It must have them."), ("a good lining for a furnace", "It would be a very good one.")],
      ["What do small molecules do on heating?", "They part easily.", "At what temperature?", "Mostly below 300 °C. So it can't be that."], "Not small molecules."),
    X(2, "o4", "Water has very strong bonds between hydrogen and oxygen. Why does ice melt at 0 °C all the same?",
      "Ice is made of small molecules. When it melts, the strong bonds inside the molecules don't break: liquid water is still H₂O. Only the much weaker forces between the molecules give way, and for that 0 °C is warm enough.",
      ["Says that water is made of small molecules.", "Says that the bonds inside the molecules stay whole.", "Says that only the forces between them are overcome."],
      ["Is liquid water still H₂O?", "Yes.", "So which bonds haven't broken?", "Those inside the molecules."],
      "Only the weaker forces between the molecules give way.")],
  prediction=PRED("solid", "**Graphite** is dark and shiny, and so soft that it rubs off on your fingers. It stands 3600 °C. Now take **iodine**: it is dark, shiny and soft as well.",
      "It falls from 3600 °C to 114 °C. Both are soft, but for different reasons. In graphite the layers slide, but every atom sits in a net of strong bonds. Iodine is made of small pairs, and only weak forces hold them together. So being soft tells you little about how much heat a solid can stand.",
      "On the left atoms are drawn as balls and bonds as sticks. Turn the piece round with the last slider. The bars on the right show what follows from the structure.",
      frm=1, to=3, set={"temp": 0, "turn": 30}, question="Go from **graphite** to **iodine**. What happens to the temperature at which it comes apart?", caption="Four solids, seen from inside."),
  inv=INV("How slippery is graphite?",
      "The coats of soft pencil on the paper: 1, 2, 3, 4 and 5", "The height of the board's end at which a coin begins to slide, in centimetres",
      ["The same board, 30 cm long, and the same coin", "The same soft pencil, pressed equally hard", "The end is lifted slowly, always in the same way"],
      ["Tape a strip of smooth paper to a board. Shade a wide band on it with a soft pencil (6B or 4B): that is one coat.", "Put a coin at the upper end. Lift this end slowly until the coin begins to slide.", "Measure the height of the end above the table. Do it five times and take the average.", "Shade the band once more, across the first lines. That is the second coat. Measure again.", "Go on until you have five coats."],
      "Graphite powder makes hands, clothes and tables black: lay newspaper under the board. Don't blow the dust about, and keep it away from sockets and electronic devices, because it conducts.",
      [("Coats", ""), ("Height", "cm")],
      "Does the coin slip sooner with more graphite? Does each coat help as much as the one before? Try the same with a very hard pencil (2H), which has more clay in it. What is different, and why? What slides when the coin slides?"),
  sample=[[1, 10.5], [2, 9.6], [3, 9.0], [4, 8.6], [5, 8.4]],
  vocab=[("Giant covalent structure", "A net of atoms joined by strong bonds, on and on, without molecules."), ("Allotropes", "Different forms of the same element, such as diamond and graphite."), ("Diamond", "Carbon with four bonds for each atom."), ("Graphite", "Carbon in flat layers, with three bonds for each atom."),
         ("Silica", "Silicon(IV) oxide, SiO₂: quartz and most sand."), ("Lubricant", "Something that lets surfaces slide over each other."), ("Electrode", "A rod or plate through which a current enters or leaves a liquid."), ("Graphene", "A single layer of graphite, one atom thick.")],
  judge=J("Graphite is soft, but it doesn't melt even at 3000 °C. The class looks for an explanation.",
      "Manpreet: “Its bonds are weak, but there are very many of them.”",
      "Leela: “Its bonds are strong, but only inside the layers.”",
      "b", "Leela is right. Inside a layer each atom holds on to three others with bonds that are stronger than those in diamond. To melt graphite, these would have to break, and 3000 °C isn't enough for that. To write with it, none of them has to break. The layers only slide apart, because hardly anything holds one to the next.", WEAK),
  puzzle=("In 2004 two physicists in Manchester stuck a piece of ordinary sticky tape on a lump of graphite and pulled it off. A grey flake stayed on it. They folded the tape, pressed it together and pulled it open: now the flake was on both sides. They did it again and again. In the end they had, on a chip, a single layer of carbon, one atom thick. It was the thinnest material that anyone had ever held, and stronger than steel. Six years later they got the Nobel Prize for it. Why does sticky tape work here? Would it work with a diamond? And about how many times must you pull, if the first flake has a thousand layers?",
      "The glue is stronger than the forces between two layers, but far weaker than the bonds inside one. So the flake splits between two layers and never through one. With a diamond the tape would simply come off: its net has no weak place anywhere. Each pull splits the flake in two, and the parts have about half as many layers: 1000, 500, 250, 125, and so on. After ten times halving there is about one left, because $2^{10} = 1024$. In truth the flakes don't split just in the middle, so it takes a few more. The hard part wasn't the splitting. It was to find one invisible layer among thousands of thick flakes. The two saw it under a microscope, because on a special chip even one layer of atoms changes the colour a little."),
  toolkit=("Errors and uncertainty", "The coin never slips at exactly the same height. So one number isn't the whole truth. Give the average, and with it the **uncertainty**: half the distance between your largest and your smallest reading. 9.6 ± 0.2 cm means: the true value most likely lies between 9.4 and 9.8. That helps you to compare. If the next coat gives 9.0 ± 0.2 cm, the two ranges don't touch, and the coat has really changed something. If it gives 9.5 ± 0.2, you can't tell. Then measure more often, or admit it."))

# Mastery: the giant structures; what follows from them.
set_topics(X10, {"o1": "chem.giant", "o2": "chem.structure-props", "o3": "chem.giant", "o4": "chem.structure-props"})
