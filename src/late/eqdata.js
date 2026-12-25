// The equation practice of the Lab (chemistry): 28 questions in four steps. Each names its equation; the numbers that
// balance it are worked out and checked by tools/validate.mjs and tests/equation.test.js.
// [id, difficulty, prompt, left, right, where to start]
const B = (id, difficulty, prompt, left, right, answer, start) => ({ id: 'chem-g9-eq-' + id, type: 'equation', ask: 'balance', difficulty, prompt, left, right, answer, start });
const F = (id, difficulty, name, formula, ions, ratio) => ({ id: 'chem-g9-eq-' + id, type: 'equation', ask: 'formula', difficulty, prompt: `Write the formula of **${name}**. Its ions are ${ions}.`, formula, ions, ratio });
const W = (id, difficulty, prompt, left, right, answer, names, start) => ({ id: 'chem-g9-eq-' + id, type: 'equation', ask: 'write', difficulty, prompt, left, right, answer, names, start });

const STEPS = [
  { id: 'warm', name: 'Warm up', about: 'Two or three formulas, small numbers.', items: [
    B('01', 1, 'Hydrogen burns in air and makes water. Balance the equation.', ['H2', 'O2'], ['H2O'], [2, 1, 2], 'Oxygen comes in pairs on the left, and one at a time on the right. Put a 2 in front of H₂O first.'),
    B('02', 1, 'Magnesium ribbon burns with a bright white flame. Balance the equation.', ['Mg', 'O2'], ['MgO'], [2, 1, 2], 'One O₂ has enough oxygen for two MgO.'),
    B('03', 1, 'Ammonia, the start of most nitrogen fertilisers, is made from two gases. Balance the equation.', ['N2', 'H2'], ['NH3'], [1, 3, 2], 'One N₂ makes two NH₃. Then count the hydrogen they need.'),
    B('04', 1, 'Sodium metal reacts with chlorine gas and makes table salt. Balance the equation.', ['Na', 'Cl2'], ['NaCl'], [2, 1, 2], 'Chlorine comes in pairs, so there must be two NaCl.'),
    B('05', 1, 'Hydrogen peroxide slowly breaks up into water and oxygen. Balance the equation.', ['H2O2'], ['H2O', 'O2'], [2, 2, 1], 'With every number at 1 there is one oxygen atom too many on the right. Try 2 in front of H₂O₂.'),
    B('06', 1, 'Zinc fizzes in dilute hydrochloric acid. Balance the equation.', ['Zn', 'HCl'], ['ZnCl2', 'H2'], [1, 2, 1, 1], 'ZnCl₂ needs two chlorine atoms, and each HCl brings one.'),
    B('07', 1, 'Aluminium is protected by the thin layer of oxide that forms on it. Balance the equation.', ['Al', 'O2'], ['Al2O3'], [4, 3, 2], 'Oxygen comes in twos on the left and in threes on the right. The smallest number that both go into is 6.')
  ] },
  { id: 'step', name: 'Step up', about: 'Three or four formulas. Leave an element that stands alone until last.', items: [
    B('08', 2, 'Methane is the main gas in the supply to a gas stove. Balance the equation for it burning.', ['CH4', 'O2'], ['CO2', 'H2O'], [1, 2, 1, 2], 'Balance carbon, then hydrogen. Leave oxygen until last: O₂ stands alone, so changing its number upsets nothing else.'),
    B('09', 2, 'Sodium reacts with water. Balance the equation.', ['Na', 'H2O'], ['NaOH', 'H2'], [2, 2, 2, 1], 'With one of each, the right side has three hydrogen atoms, an odd number, but water brings them in pairs. Try 2 in front of NaOH.'),
    B('10', 2, 'Marble chips fizz in hydrochloric acid. Balance the equation.', ['CaCO3', 'HCl'], ['CaCl2', 'H2O', 'CO2'], [1, 2, 1, 1, 1], 'Start with chlorine: CaCl₂ needs two.'),
    B('11', 2, 'In a blast furnace, carbon monoxide takes the oxygen out of iron ore. Balance the equation.', ['Fe2O3', 'CO'], ['Fe', 'CO2'], [1, 3, 2, 3], 'Each CO can take away one oxygen atom, and Fe₂O₃ has three to lose.'),
    B('12', 2, 'Baking soda gives off a gas in a hot oven, and the cake rises. Balance the equation.', ['NaHCO3'], ['Na2CO3', 'H2O', 'CO2'], [2, 1, 1, 1], 'Na₂CO₃ needs two sodium atoms.'),
    B('13', 2, 'Heated sodium nitrate gives off oxygen. Balance the equation.', ['NaNO3'], ['NaNO2', 'O2'], [2, 2, 1], 'Each NaNO₃ loses one oxygen atom, but oxygen leaves in pairs.'),
    B('14', 2, 'Copper oxide is heated with carbon until copper is left. Balance the equation.', ['CuO', 'C'], ['Cu', 'CO2'], [2, 1, 2, 1], 'CO₂ needs two oxygen atoms, and each CuO brings one.')
  ] },
  { id: 'hard', name: 'Challenge', about: 'Bigger numbers, brackets and charges.', items: [
    B('15', 3, 'Propane, the gas in many cooking cylinders, burns. Balance the equation.', ['C3H8', 'O2'], ['CO2', 'H2O'], [1, 5, 3, 4], 'Balance carbon (3), then hydrogen (8), and count the oxygen on the right last.'),
    B('16', 3, 'A leaf makes glucose from carbon dioxide and water. Balance the equation.', ['CO2', 'H2O'], ['C6H12O6', 'O2'], [6, 6, 1, 6], 'One glucose needs six carbon atoms and twelve hydrogen atoms.'),
    B('17', 3, 'Aluminium reacts with dilute sulfuric acid. Balance the equation.', ['Al', 'H2SO4'], ['Al2(SO4)3', 'H2'], [2, 3, 1, 3], 'Treat SO₄ as one piece, because it stays together. Al₂(SO₄)₃ has three of them.'),
    B('18', 3, 'Iron heated in steam makes iron oxide and hydrogen. Balance the equation.', ['Fe', 'H2O'], ['Fe3O4', 'H2'], [3, 4, 1, 4], 'Fe₃O₄ needs three iron atoms and four oxygen atoms. All of that oxygen comes from the water.'),
    B('19', 3, 'The first step in making nitric acid is to pass ammonia and oxygen over hot platinum. Balance the equation.', ['NH3', 'O2'], ['NO', 'H2O'], [4, 5, 4, 6], 'Hydrogen comes in threes on the left and in twos on the right. If that leaves an odd number of oxygen atoms, double everything.'),
    B('20', 3, 'Copper wire hangs in silver nitrate solution, and silver grows on it. Balance the ionic equation: the atoms and the total charge must both match.', ['Cu', 'Ag^+'], ['Cu^2+', 'Ag'], [1, 2, 1, 2], 'The atoms balance with every number at 1. Now add up the charges: 1+ on the left and 2+ on the right.'),
    B('21', 3, 'Iron pyrites is roasted in air. Balance the equation.', ['FeS2', 'O2'], ['Fe2O3', 'SO2'], [4, 11, 2, 8], 'Balance iron, then sulfur. The oxygen comes to an odd number, so double everything before you finish.')
  ] },
  { id: 'write', name: 'Write it yourself', about: 'Type a formula, or a whole balanced equation.', items: [
    F('22', 1, 'calcium chloride', 'CaCl2', 'Ca²⁺ and Cl⁻', 'Ca²⁺ needs two Cl⁻'),
    F('23', 2, 'aluminium oxide', 'Al2O3', 'Al³⁺ and O²⁻', 'two Al³⁺ (6+) and three O²⁻ (6−)'),
    F('24', 2, 'magnesium hydroxide', 'Mg(OH)2', 'Mg²⁺ and OH⁻', 'Mg²⁺ needs two OH⁻, so OH goes in brackets with a 2 after them'),
    F('25', 3, 'ammonium sulfate', '(NH4)2SO4', 'NH₄⁺ and SO₄²⁻', 'SO₄²⁻ needs two NH₄⁺, so NH₄ goes in brackets with a 2 after them'),
    W('26', 2, 'Carbon burns with too little air and makes **carbon monoxide**. Write the balanced equation.', ['C', 'O2'], ['CO'], [2, 1, 2], { C: 'carbon', O2: 'oxygen', CO: 'carbon monoxide' }, 'The formulas are C, O₂ and CO.'),
    W('27', 3, '**Calcium** reacts with **water** and makes **calcium hydroxide** and **hydrogen**. Write the balanced equation.', ['Ca', 'H2O'], ['Ca(OH)2', 'H2'], [1, 2, 1, 1], { Ca: 'calcium', H2O: 'water', 'Ca(OH)2': 'calcium hydroxide', H2: 'hydrogen' }, 'The formulas are Ca, H₂O, Ca(OH)₂ and H₂.'),
    W('28', 3, '**Sodium hydroxide** solution neutralises **sulfuric acid**, and makes **sodium sulfate** and **water**. Write the balanced equation.', ['NaOH', 'H2SO4'], ['Na2SO4', 'H2O'], [2, 1, 1, 2], { NaOH: 'sodium hydroxide', H2SO4: 'sulfuric acid', Na2SO4: 'sodium sulfate', H2O: 'water' }, 'The formulas are NaOH, H₂SO₄, Na₂SO₄ and H₂O.')
  ] }
];

const small = f => f.replace(/\^(\d*)([+-])$/, (m, n, c) => [...n].map(d => '⁰¹²³⁴⁵⁶⁷⁸⁹'[d]).join('') + (c === '+' ? '⁺' : '⁻')).replace(/\d/g, d => '₀₁₂₃₄₅₆₇₈₉'[d]);
const whole = q => { const s = (l, o) => l.map((f, i) => (q.answer[o + i] > 1 ? q.answer[o + i] : '') + small(f)).join(' + '); return `${s(q.left, 0)} → ${s(q.right, q.left.length)}`; };
// Four hints each, like every problem in the app: how to begin, where to begin here, one number, and the full solution.
function finish(q) {
  if (q.ask === 'formula') return { ...q, hints: ['Write down each ion with its charge.', 'The charges in a formula add up to zero. How many of each ion does that take?', `Here, ${q.ratio}.`, `${small(q.formula)}: ${q.ratio}.`], solution: `The charges must add up to zero: ${q.ratio}. The formula is ${small(q.formula)}.` };
  const all = [...q.left, ...q.right], big = q.answer.reduce((b, n, i) => n > q.answer[b] ? i : b, 0), first = q.ask === 'write' ? 'Write the formulas first, without any numbers in front. Then count the atoms on each side.' : 'Count the atoms of each element on both sides, with every number at 1. Which ones don’t match?';
  return { ...q, hints: [first, q.start, `The number in front of ${small(all[big])} is ${q.answer[big]}.`, whole(q)], solution: `${q.start} Then count every element again, on both sides. ${whole(q)}` };
}
export const EQUATIONS = STEPS.map(s => ({ ...s, items: s.items.map(finish) }));
