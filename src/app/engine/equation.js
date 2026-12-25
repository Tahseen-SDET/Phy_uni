// Chemical formulas and equations: reading what a learner types, counting atoms, and checking that both sides balance.
// Pure functions, no page. A problem of type "equation" has:
//   ask: 'balance' (the formulas are given; the answer is the number in front of each),
//        'write'   (the learner types the whole equation) or
//        'formula' (the learner types one formula, `formula`)
//   left, right: formulas, in order; answer: the smallest whole numbers, left then right
//   names: { formula: 'calcium chloride' }, used in feedback instead of giving the formula away
// Formulas are plain text: Ca(OH)2, (NH4)2SO4, CuSO4·5H2O, SO4^2-, Na^+. State symbols such as (aq) are allowed.

const SYMBOLS = 'H He Li Be B C N O F Ne Na Mg Al Si P S Cl Ar K Ca Sc Ti V Cr Mn Fe Co Ni Cu Zn Ga Ge As Se Br Kr Rb Sr Y Zr Nb Mo Tc Ru Rh Pd Ag Cd In Sn Sb Te I Xe Cs Ba La Ce Pr Nd Pm Sm Eu Gd Tb Dy Ho Er Tm Yb Lu Hf Ta W Re Os Ir Pt Au Hg Tl Pb Bi Po At Rn Fr Ra Ac Th Pa U Np Pu Am Cm Bk Cf Es Fm Md No Lr Rf Db Sg Bh Hs Mt Ds Rg Cn Nh Fl Mc Lv Ts Og'.split(' ');
const KNOWN = new Set(SYMBOLS);
const NAMES = { H: 'hydrogen', He: 'helium', Li: 'lithium', B: 'boron', C: 'carbon', N: 'nitrogen', O: 'oxygen', F: 'fluorine', Na: 'sodium', Mg: 'magnesium', Al: 'aluminium', Si: 'silicon', P: 'phosphorus', S: 'sulfur', Cl: 'chlorine', K: 'potassium', Ca: 'calcium', Cr: 'chromium', Mn: 'manganese', Fe: 'iron', Ni: 'nickel', Cu: 'copper', Zn: 'zinc', Br: 'bromine', Ag: 'silver', Sn: 'tin', I: 'iodine', Ba: 'barium', Hg: 'mercury', Pb: 'lead' };
export const elementName = s => NAMES[s] || s;

const SUB = '₀₁₂₃₄₅₆₇₈₉', SUP = '⁰¹²³⁴⁵⁶⁷⁸⁹';
// One way of writing for everything the keyboard, a phone or a pasted text may bring.
export function tidy(text) {
  let s = String(text ?? '').replace(/[₀-₉]/g, c => String(SUB.indexOf(c)));
  s = s.replace(/[⁰¹²³⁴-⁹]*[⁺⁻]/g, m => '^' + [...m].map(c => c === '⁺' ? '+' : c === '⁻' ? '-' : String(SUP.indexOf(c))).join(''));
  return s.replace(/[−–—]/g, '-').replace(/[•*⋅∙]/g, '·').replace(/\[/g, '(').replace(/\]/g, ')').replace(/\s+/g, ' ').trim();
}

// "Ca(OH)2(aq)" → { atoms: { Ca: 1, O: 2, H: 2 }, charge: 0, state: 'aq', text: 'Ca(OH)2' }, or { error }.
export function parseFormula(input) {
  let s = tidy(input).replace(/ /g, ''), state = '', charge = 0;
  const st = /\((s|l|g|aq)\)$/.exec(s);
  if (st) { state = st[1]; s = s.slice(0, st.index); }
  const ch = /\^\(?(\d*)([+-])\)?$/.exec(s) || /\^\(?([+-])(\d+)\)?$/.exec(s);
  if (ch) { const sign = /[+-]/.test(ch[1]) ? ch[1] : ch[2], n = Number((/[+-]/.test(ch[1]) ? ch[2] : ch[1]) || 1); charge = sign === '+' ? n : -n; s = s.slice(0, ch.index); }
  if (!s) return { error: 'empty' };
  const atoms = {}, add = (into, from, k) => { for (const e of Object.keys(from)) into[e] = (into[e] || 0) + from[e] * k; };
  for (const [i, part] of s.split('·').entries()) {
    const lead = i ? /^\d+/.exec(part) : null, r = group(part.slice(lead ? lead[0].length : 0));
    if (r.error) return r;
    add(atoms, r.atoms, lead ? Number(lead[0]) : 1);
  }
  return { atoms, charge, state, text: s + (charge ? '^' + (Math.abs(charge) > 1 ? Math.abs(charge) : '') + (charge > 0 ? '+' : '-') : '') };

  function group(t) {
    let i = 0;
    const run = depth => {
      const out = {};
      while (i < t.length) {
        if (t[i] === '(') { i++; const g = run(depth + 1); if (g.error) return g; if (t[i] !== ')') return { error: 'bracket' }; i++; add(out, g, count()); continue; }
        if (t[i] === ')') { if (!depth) return { error: 'bracket' }; if (!Object.keys(out).length) return { error: 'bracket' }; return out; }
        const two = t.slice(i, i + 2), one = t[i], el = /^[A-Z][a-z]$/.test(two) ? two : /^[A-Z]$/.test(one) ? one : null;
        if (!el) return { error: /[a-z]/.test(one) ? 'case' : 'format' };
        if (!KNOWN.has(el)) return { error: 'element', symbol: el };
        i += el.length; out[el] = (out[el] || 0) + count();
      }
      return depth ? { error: 'bracket' } : out;
    };
    const count = () => { const m = /^\d+/.exec(t.slice(i)); if (!m) return 1; i += m[0].length; return Number(m[0]); };
    const r = run(0);
    if (r.error) return r;
    return Object.keys(r).length && Object.values(r).every(n => n > 0) ? { atoms: r } : { error: 'format' };
  }
}
const sameAtoms = (a, b) => a.charge === b.charge && Object.keys(a.atoms).length === Object.keys(b.atoms).length && Object.keys(a.atoms).every(e => a.atoms[e] === b.atoms[e]);

const ARROW = /<[-=]+>|⇌|⇄|⟶|→|➝|-+>|=+>?/g;
// "2H2 + O2 -> 2H2O" → { left: [{ n, f }], right: [...] }, or { error, at }. A plus sign in a charge doesn't split it.
export function parseEquation(input) {
  let s = tidy(input);
  if (!s) return { error: 'empty' };
  s = s.replace(/\^\(?(\d*)\+\)?/g, '^$1p');
  const arrows = s.match(ARROW) || [];
  if (arrows.length !== 1) return { error: arrows.length ? 'arrows' : 'arrow' };
  const sides = s.split(ARROW).map(side => side.split('+').map(x => x.replace(/\^(\d*)p/g, '^$1+').trim()));
  const out = [];
  for (const side of sides) {
    const list = [];
    for (const x of side) {
      if (!x) return { error: 'gap' };
      const m = /^(\d*)\s*(.*)$/.exec(x), f = parseFormula(m[2]);
      if (f.error) return { error: 'formula', why: f.error, symbol: f.symbol, at: x };
      const n = m[1] === '' ? 1 : Number(m[1]);
      if (!n) return { error: 'zero', at: x };
      const same = list.find(q => sameAtoms(q.f, f) && q.f.text === f.text);
      if (same) same.n += n; else list.push({ n, f });
    }
    out.push(list);
  }
  return { left: out[0], right: out[1] };
}

const gcd = (a, b) => b ? gcd(b, a % b) : Math.abs(a);
const total = (list, nums) => { const t = {}; let q = 0; list.forEach((f, i) => { for (const e of Object.keys(f.atoms)) t[e] = (t[e] || 0) + f.atoms[e] * nums[i]; q += f.charge * nums[i]; }); return { atoms: t, charge: q }; };
// The atoms on each side: [{ el, left, right }], then the total charge when any formula has one.
export function countAtoms(left, right, nums) {
  const L = left.map(f => parseFormula(f)), R = right.map(f => parseFormula(f)), a = total(L, nums.slice(0, L.length)), b = total(R, nums.slice(L.length));
  const rows = [...new Set([...L, ...R].flatMap(f => Object.keys(f.atoms)))].map(el => ({ el, left: a.atoms[el] || 0, right: b.atoms[el] || 0 }));
  if ([...L, ...R].some(f => f.charge)) rows.push({ el: 'charge', left: a.charge, right: b.charge });
  return rows;
}
// The smallest whole numbers that balance an equation, or null when none or more than one independent set does.
export function balance(left, right) {
  const all = [...left, ...right].map(f => parseFormula(f)); if (all.some(f => f.error)) return null;
  const n = all.length, sign = i => i < left.length ? 1 : -1, els = [...new Set(all.flatMap(f => Object.keys(f.atoms)))];
  const M = els.map(e => all.map((f, i) => sign(i) * (f.atoms[e] || 0)));
  if (all.some(f => f.charge)) M.push(all.map((f, i) => sign(i) * f.charge));
  // Whole-number elimination: each row is divided by its common factor, so the numbers stay small.
  const less = row => { const g = row.reduce((a, b) => gcd(a, b), 0); return g > 1 ? row.map(v => v / g) : row; };
  const lead = []; let r = 0;
  for (let c = 0; c < n && r < M.length; c++) {
    const k = M.findIndex((row, i) => i >= r && row[c]); if (k < 0) continue;
    [M[r], M[k]] = [M[k], M[r]];
    for (let i = 0; i < M.length; i++) if (i !== r && M[i][c]) { const a = M[r][c], b = M[i][c]; M[i] = less(M[i].map((v, j) => v * a - M[r][j] * b)); }
    lead.push(c); r++;
  }
  if (lead.length !== n - 1) return null;
  const free = [...Array(n).keys()].find(c => !lead.includes(c)), scale = lead.reduce((m, c, i) => { const p = Math.abs(M[i][c]); return m / gcd(m, p) * p; }, 1);
  let x = Array(n).fill(0); x[free] = scale; lead.forEach((c, i) => { x[c] = -M[i][free] * scale / M[i][c]; });
  if (x.some(v => v < 0)) x = x.map(v => -v);
  if (x.some(v => v <= 0)) return null;
  const g = x.reduce((a, b) => gcd(a, b), 0);
  return x.map(v => Math.round(v / g));
}

// "2 H₂ + O₂ → 2 H₂O" in plain characters, for screen readers, notes and the attempt log.
const subs = f => f.replace(/\^(\d*)([+-])$/, (m, n, c) => [...n].map(d => SUP[d]).join('') + (c === '+' ? '⁺' : '⁻')).replace(/(^|·)(\d+)|(\d+)/g, (m, a, lead, n) => lead !== undefined ? a + lead : [...n].map(d => SUB[d]).join(''));
export const formulaText = f => { const p = parseFormula(f); return p.error ? String(f) : subs(p.text) + (p.state ? `(${p.state})` : ''); };
export const equationText = (left, right, nums) => { const side = (l, o) => l.map((f, i) => (nums[o + i] > 1 ? nums[o + i] : '') + formulaText(f)).join(' + '); return `${side(left, 0)} → ${side(right, left.length)}`; };
export const eqWords = p => p.ask === 'formula' ? formulaText(p.formula) : equationText(p.left, p.right, p.answer);

const wrong = (feedback, status = 'wrong') => ({ correct: false, status, feedback });
function judge(left, right, nums, p) {
  const off = countAtoms(left, right, nums).filter(r => r.left !== r.right);
  if (off.length) {
    const atoms = off.filter(x => x.el !== 'charge'), r = atoms[0];
    if (!r) return wrong(`The atoms balance, but the charges don’t: the total is ${off[0].left} on the left and ${off[0].right} on the right.`);
    return wrong(`Count the ${elementName(r.el)} atoms: ${r.left} on the left and ${r.right} on the right.${atoms.length > 1 ? ' Other atoms are out as well.' : ''}`);
  }
  const g = nums.reduce((a, b) => gcd(a, b), 0);
  if (g > 1) return wrong(`It balances, but these aren’t the smallest whole numbers. Divide every number by ${g}.`, 'close');
  return { correct: true, status: 'right', feedback: p.feedbackRight || 'Balanced: the same atoms on both sides, in the smallest whole numbers.' };
}
function unreadable(e) {
  const at = e.at ? `“${e.at}”` : 'That';
  if (e.why === 'case') return `${at} can’t be read. The symbol of an element starts with a capital letter: CO is carbon monoxide, Co is cobalt.`;
  if (e.why === 'element') return `${at} has “${e.symbol}” in it, which isn’t the symbol of an element.`;
  if (e.why === 'bracket') return `${at} has a bracket that doesn’t open or close.`;
  return `${at} can’t be read as a formula. Write it like H2O or Ca(OH)2.`;
}
export function checkEquation(p, r) {
  if (p.ask === 'formula') {
    if (!String(r ?? '').trim()) return wrong('Type the formula first.', 'format');
    const f = parseFormula(r), t = parseFormula(p.formula);
    if (f.error) return wrong(/^\s*\d/.test(tidy(r)) ? 'Write the formula alone, with no number in front of it.' : unreadable({ why: f.error, symbol: f.symbol, at: tidy(r) }), 'format');
    if (sameAtoms(f, t)) return f.text === t.text ? { correct: true, status: 'right', feedback: p.feedbackRight || 'Right: the charges cancel.' } : wrong('The numbers of atoms are right, but that isn’t the usual way to write it. Check the order, and what belongs in brackets.', 'close');
    const same = Object.keys(f.atoms).sort().join() === Object.keys(t.atoms).sort().join();
    return wrong(same ? 'Those are the right elements. Now check how many of each: the charges of the ions have to add up to zero.' : 'Check which elements are in it: the name tells you both ions.');
  }
  if (p.ask === 'write') {
    if (!String(r ?? '').trim()) return wrong('Type the equation first.', 'format');
    const e = parseEquation(r);
    if (e.error) return wrong(e.error === 'arrow' ? 'Put an arrow between the two sides. You can type it as ->.' : e.error === 'arrows' ? 'Use one arrow, between what reacts and what is made.' : e.error === 'gap' ? 'There is a plus sign with nothing beside it.' : e.error === 'zero' ? 'A number in front of a formula can’t be zero.' : unreadable(e), 'format');
    const say = f => (p.names || {})[f] || formulaText(f), sides = [[p.left, e.left, 'left'], [p.right, e.right, 'right']];
    const want = { left: p.left.map(f => parseFormula(f)), right: p.right.map(f => parseFormula(f)) }, has = (list, f) => list.some(q => sameAtoms(q, f));
    if (e.left.every(q => has(want.right, q.f)) && e.right.every(q => has(want.left, q.f))) return wrong('Your equation runs backwards. What reacts goes on the left, and what is made goes on the right.');
    for (const [, got, side] of sides) for (const q of got) if (!has(want[side], q.f)) return wrong(has(want[side === 'left' ? 'right' : 'left'], q.f) ? `${formulaText(q.f.text)} is on the wrong side of the arrow.` : `${formulaText(q.f.text)} isn’t the formula of anything in this reaction. Check the name again.`);
    for (const [list, got, side] of sides) for (const f of list) if (!has(got.map(q => q.f), parseFormula(f))) return wrong(`The ${say(f)} is missing from the ${side} side.`);
    for (const [list, got] of sides) for (const q of got) if (!list.some(f => parseFormula(f).text === q.f.text)) return wrong(`The atoms in ${formulaText(q.f.text)} are right, but that isn’t the usual way to write it.`, 'close');
    const nums = sides.flatMap(([list, got]) => list.map(f => got.find(q => sameAtoms(q.f, parseFormula(f))).n));
    return judge(p.left, p.right, nums, p);
  }
  const n = p.left.length + p.right.length;
  if (!Array.isArray(r) || r.length !== n || r.some(v => !Number.isInteger(v) || v < 1)) return wrong('Put a whole number in front of every formula first.', 'format');
  return judge(p.left, p.right, r, p);
}
