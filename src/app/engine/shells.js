// Electron shells: the first twenty elements, how their electrons fill the shells, and the shell-diagram question, in which
// the learner puts the electrons of an atom or an ion into its shells. Pure functions, no page.
// problem: { type: 'shells', z, charge?, shells? }: the protons, the charge of an ion (+1, −2), and how many shells are drawn.
export const ELEMENTS = 'H hydrogen,He helium,Li lithium,Be beryllium,B boron,C carbon,N nitrogen,O oxygen,F fluorine,Ne neon,Na sodium,Mg magnesium,Al aluminium,Si silicon,P phosphorus,S sulfur,Cl chlorine,Ar argon,K potassium,Ca calcium'.split(',').map(s => s.split(' '));
export const symbolOf = z => (ELEMENTS[z - 1] || ['?'])[0];
export const nameOf = z => (ELEMENTS[z - 1] || ['', 'no element'])[1];
const CAP = [2, 8, 8, 2];
// 11 → [2, 8, 1]. Holds up to 20 electrons: the third shell takes 8 before the fourth one begins.
export function fillShells(n) { const out = []; for (const c of CAP) { if (n <= 0) break; out.push(Math.min(c, n)); n -= c; } return out; }
export const outerOf = n => fillShells(n).pop() || 0;
// How many electrons an atom gives, takes or shares to reach a full outer shell.
export const valencyOf = n => { const v = outerOf(n); return n === 2 ? 0 : n === 1 ? 1 : v <= 4 ? v : 8 - v; };
export const superscript = q => q ? `${Math.abs(q) > 1 ? '⁰¹²³⁴⁵⁶⁷⁸⁹'[Math.abs(q)] : ''}${q > 0 ? '⁺' : '⁻'}` : '';

export const electronsOf = p => p.z - (p.charge || 0);
export const shellCount = p => p.shells || Math.max(3, fillShells(electronsOf(p)).length);
export const shellAnswer = p => { const f = fillShells(electronsOf(p)); return Array.from({ length: shellCount(p) }, (_, i) => f[i] || 0); };
export const shellWords = r => { const a = [...r]; while (a.length > 1 && !a[a.length - 1]) a.pop(); return a.join(', '); };
const ORDINAL = ['first', 'second', 'third', 'fourth'];

export function checkShells(p, r) {
  const wrong = (feedback, status = 'wrong') => ({ correct: false, status, feedback });
  if (!Array.isArray(r) || !r.some(n => n > 0)) return wrong('Put the electrons into the shells first.', 'format');
  const over = r.findIndex((n, i) => n > CAP[i]), gap = r.findIndex((n, i) => n < CAP[i] && r.slice(i + 1).some(m => m > 0)), sum = r.reduce((a, b) => a + b, 0), need = electronsOf(p), q = p.charge || 0;
  if (over === 2) return wrong('For these elements the third shell takes 8 electrons. The next one goes into the fourth.');
  if (over >= 0) return wrong(`The ${ORDINAL[over]} shell holds ${CAP[over]} electrons and no more.`);
  if (gap >= 0) return wrong(`Fill the ${ORDINAL[gap]} shell before you begin the next one.`);
  if (sum !== need) return wrong(`You have placed ${sum} electron${sum === 1 ? '' : 's'}: ${sum > need ? 'too many' : 'too few'}. ${q ? `A charge of ${Math.abs(q)}${q > 0 ? '+' : '−'} means ${Math.abs(q)} electron${Math.abs(q) === 1 ? '' : 's'} ${q > 0 ? 'fewer' : 'more'} than protons.` : 'An atom has as many electrons as protons.'}`);
  return { correct: true, status: 'right', feedback: p.feedbackRight || `Right: ${shellWords(r)}.` };
}

// Where the electrons of a shell sit, as angles: one at the top, right, bottom and left, and then in pairs.
export function spots(n, first) {
  if (first) return [-90, 90].slice(0, n);
  const base = [-90, 0, 90, 180], per = base.map((_, i) => (n > i ? 1 : 0) + (n > i + 4 ? 1 : 0));
  return base.flatMap((a, i) => per[i] === 2 ? [a - 9, a + 9] : per[i] ? [a] : []);
}
