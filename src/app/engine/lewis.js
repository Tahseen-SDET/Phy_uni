// Dot structures of molecules: the outer electrons as shared pairs between the atoms and lone pairs on them, and the
// question in which the learner places them. Pure functions, no page.
// problem: { type: 'dots', mol: 'CO2' }. A response is { links: [2, 2], lone: [2, 0, 2] }, in the order of the table below.
export const OUTER = { H: 1, Be: 2, B: 3, C: 4, N: 5, O: 6, F: 7, P: 5, S: 6, Cl: 7, Br: 7, Xe: 8 };
export const ATOM = { H: 'hydrogen', Be: 'beryllium', B: 'boron', C: 'carbon', N: 'nitrogen', O: 'oxygen', F: 'fluorine', P: 'phosphorus', S: 'sulfur', Cl: 'chlorine', Br: 'bromine', Xe: 'xenon' };
const row = (...s) => s.map((a, i) => [a, i, 0]), S = 0.62;
const bent = (c, x) => [[x, -0.8, S], [c, 0, 0], [x, 0.8, S]], three = (c, x) => [[c, 0, 0], [x, -1, 0], [x, 1, 0], [x, 0, 1]], four = (c, x) => [[c, 0, 0], [x, 0, -1], [x, 1, 0], [x, 0, 1], [x, -1, 0]];
// Each molecule: its name, its atoms with their places (one bond long = 1, y downwards), and its links [atom, atom, shared pairs].
export const MOLS = {
  H2: ['hydrogen', row('H', 'H'), [[0, 1, 1]]], F2: ['fluorine', row('F', 'F'), [[0, 1, 1]]], Cl2: ['chlorine', row('Cl', 'Cl'), [[0, 1, 1]]],
  O2: ['oxygen', row('O', 'O'), [[0, 1, 2]]], N2: ['nitrogen', row('N', 'N'), [[0, 1, 3]]], HF: ['hydrogen fluoride', row('H', 'F'), [[0, 1, 1]]], HCl: ['hydrogen chloride', row('H', 'Cl'), [[0, 1, 1]]],
  H2O: ['water', bent('O', 'H'), [[0, 1, 1], [1, 2, 1]]], H2S: ['hydrogen sulfide', bent('S', 'H'), [[0, 1, 1], [1, 2, 1]]], Cl2O: ['dichlorine monoxide', bent('O', 'Cl'), [[0, 1, 1], [1, 2, 1]]],
  NH3: ['ammonia', three('N', 'H'), [[0, 1, 1], [0, 2, 1], [0, 3, 1]]], PCl3: ['phosphorus trichloride', three('P', 'Cl'), [[0, 1, 1], [0, 2, 1], [0, 3, 1]]],
  CH4: ['methane', four('C', 'H'), [[0, 1, 1], [0, 2, 1], [0, 3, 1], [0, 4, 1]]], CO2: ['carbon dioxide', row('O', 'C', 'O'), [[0, 1, 2], [1, 2, 2]]], HCN: ['hydrogen cyanide', row('H', 'C', 'N'), [[0, 1, 1], [1, 2, 3]]],
  C2H2: ['ethyne', row('H', 'C', 'C', 'H'), [[0, 1, 1], [1, 2, 3], [2, 3, 1]]], C2H4: ['ethene', [['C', 0, 0], ['C', 1, 0], ['H', -0.7, -0.7], ['H', -0.7, 0.7], ['H', 1.7, -0.7], ['H', 1.7, 0.7]], [[0, 1, 2], [0, 2, 1], [0, 3, 1], [1, 4, 1], [1, 5, 1]]],
  CCl4: ['carbon tetrachloride', four('C', 'Cl'), [[0, 1, 1], [0, 2, 1], [0, 3, 1], [0, 4, 1]]], CS2: ['carbon disulfide', row('S', 'C', 'S'), [[0, 1, 2], [1, 2, 2]]], H2O2: ['hydrogen peroxide', row('H', 'O', 'O', 'H'), [[0, 1, 1], [1, 2, 1], [2, 3, 1]]], N2H4: ['hydrazine', [['N', 0, 0], ['N', 1, 0], ['H', -0.7, -0.7], ['H', -0.7, 0.7], ['H', 1.7, -0.7], ['H', 1.7, 0.7]], [[0, 1, 1], [0, 2, 1], [0, 3, 1], [1, 4, 1], [1, 5, 1]]],
  CH3OH: ['methanol', [['C', 0, 0], ['O', 1, 0], ['H', -1, 0], ['H', 0, -1], ['H', 0, 1], ['H', 1.8, S]], [[0, 1, 1], [0, 2, 1], [0, 3, 1], [0, 4, 1], [1, 5, 1]]],
  BF3: ['boron trifluoride', [['B', 0, 0], ['F', 0, -1], ['F', 0.87, 0.5], ['F', -0.87, 0.5]], [[0, 1, 1], [0, 2, 1], [0, 3, 1]]]
};
export const atomsOf = m => MOLS[m][1].map(a => a[0]);
export const sharedAt = (m, links, i) => MOLS[m][2].reduce((n, [a, b], k) => n + (a === i || b === i ? links[k] : 0), 0);
export const dotsAnswer = m => { const links = MOLS[m][2].map(l => l[2]); return { links, lone: atomsOf(m).map((s, i) => (OUTER[s] - sharedAt(m, links, i)) / 2) }; };
export const dotsTotal = m => atomsOf(m).reduce((n, s) => n + OUTER[s], 0);
export const dotsPlaced = r => 2 * [...r.links, ...r.lone].reduce((a, b) => a + b, 0);
export const roundAtom = (m, r, i) => 2 * sharedAt(m, r.links, i) + 2 * r.lone[i];
// Formula with small figures: 'CO2' → 'CO₂'.
export const sub = m => m.replace(/\d/g, d => '₀₁₂₃₄₅₆₇₈₉'[d]);
const few = n => ['no', 'one', 'two', 'three', 'four'][n] || String(n);
// The structure in words, one entry for each kind of link and of atom.
export function dotsWords(m) {
  const at = atomsOf(m), a = dotsAnswer(m), out = [];
  MOLS[m][2].forEach(([i, j], k) => { const s = `${few(a.links[k])} shared pair${a.links[k] === 1 ? '' : 's'} between ${at[i]} and ${at[j]}`; if (!out.includes(s)) out.push(s); });
  at.forEach((s, i) => { if (s === 'H') return; const w = `${few(a.lone[i])} lone pair${a.lone[i] === 1 ? '' : 's'} on ${at.filter(x => x === s).length > 1 ? 'each ' : ''}${s}`; if (!out.includes(w)) out.push(w); });
  return out.join(', ');
}
export function checkDots(p, r) {
  const wrong = (feedback, status = 'wrong') => ({ correct: false, status, feedback }), m = p.mol;
  if (!r || !Array.isArray(r.links) || !dotsPlaced(r)) return wrong('Put the electrons in place first.', 'format');
  const at = atomsOf(m), key = dotsAnswer(m), L = MOLS[m][2], gap = r.links.findIndex(n => n < 1), total = dotsTotal(m), placed = dotsPlaced(r);
  const which = i => { const same = at.filter(s => s === at[i]).length > 1; return `${same ? (/^[aeiou]/.test(ATOM[at[i]]) ? 'An' : 'A') : 'The'} ${ATOM[at[i]]} atom`; };
  if (gap >= 0) return wrong(`Nothing holds ${at[L[gap][0]]} and ${at[L[gap][1]]} together yet. Give them a shared pair.`);
  for (let i = 0; i < at.length; i++) {
    const have = roundAtom(m, r, i), full = roundAtom(m, key, i);
    if (have > full) return wrong(`${which(i)} has ${have} electrons round it. ${at[i] === 'H' ? 'Its only shell holds 2.' : full < 8 ? `It has only 3 of its own to share, so it stops at ${full}.` : 'Its outer shell holds 8.'}`);
    if (have < full) return wrong(`${which(i)} has only ${have} electron${have === 1 ? '' : 's'} round it. Count its shared pairs and its lone pairs: it needs ${full}.`);
  }
  if (placed !== total) return wrong(`Every atom has a full shell, but you have placed ${placed} electrons. The atoms bring only ${total} outer electrons. Turn lone pairs into shared ones.`);
  const odd = at.findIndex((s, i) => sharedAt(m, r.links, i) !== sharedAt(m, key.links, i));
  if (odd >= 0) return wrong(`The count is right, but the atoms don't share as their valencies say. ${which(odd)} shares ${few(sharedAt(m, key.links, odd))} pair${sharedAt(m, key.links, odd) === 1 ? '' : 's'}.`);
  return { correct: true, status: 'right', feedback: p.feedbackRight || `Right: ${dotsWords(m)}.` };
}
// Where the lone pairs sit round an atom: directions (degrees, 0 = right, 90 = down) as far as possible from its links.
export function loneSpots(m, i, n) {
  const [, atoms, links] = MOLS[m], used = links.filter(l => l[0] === i || l[1] === i).map(([a, b]) => { const o = a === i ? b : a; return Math.atan2(atoms[o][2] - atoms[i][2], atoms[o][1] - atoms[i][1]) * 180 / Math.PI; });
  const gapTo = (a, b) => { const d = Math.abs(((a - b) % 360 + 540) % 360 - 180); return d; }, out = [], spots = [-90, 90, 180, 0, -45, 45, 135, -135];
  for (let k = 0; k < n && k < 6; k++) { let best = null; for (const s of spots) { const d = Math.min(...[...used, ...out].map(u => gapTo(s, u)), 180); if (!best || d > best[1] + 1) best = [s, d]; } out.push(best[0]); }
  return out;
}
