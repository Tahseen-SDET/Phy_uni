// Labelled diagrams: a picture with numbered pins, and a name for each part. Pure functions, no page.
// problem: { type: 'label', ask, figure, pins: [{ name, at, to, where, hint, also }], extra, shown }
//   ask 'choose': pick the names from a list (the right ones and `extra`); 'write': type them; 'wrong': the picture carries the
//   names in `shown`, and the learner marks the ones that are wrong.
//   at, to: where the number stands and the spot it points to; where: that spot in words, for screen readers and for the hint line.
// response: a name for each pin, or for 'wrong' true for each pin that is marked.
const norm = s => String(s ?? '').normalize('NFKD').replace(/[\u0300-\u036f]/g, '').toLowerCase().replace(/[-–_]/g, ' ').replace(/[^a-z0-9 ]/g, '').replace(/\s+/g, ' ').trim().replace(/^(the|a|an) /, '');
const bare = s => norm(s).replace(/s\b/g, '');
// How many letters have to change, be added or go to turn one word into the other.
export function distance(a, b) {
  let row = Array.from({ length: b.length + 1 }, (_, i) => i);
  for (let i = 1; i <= a.length; i++) { const next = [i]; for (let j = 1; j <= b.length; j++) next[j] = Math.min(row[j] + 1, next[j - 1] + 1, row[j - 1] + (a[i - 1] === b[j - 1] ? 0 : 1)); row = next; }
  return row[b.length];
}
// 'right', 'spelling' (close enough to know what is meant) or ''.
export function nameFits(pin, typed, others = []) {
  const t = bare(typed), all = [pin.name, ...(pin.also || [])].map(bare);
  if (!t) return '';
  if (all.includes(t)) return 'right';
  if (others.some(o => [o.name, ...(o.also || [])].map(bare).includes(t))) return '';
  return all.some(n => distance(n, t) <= (n.length >= 10 ? 2 : n.length >= 5 ? 1 : 0)) ? 'spelling' : '';
}
export const wrongPins = p => p.pins.map((q, i) => bare((p.shown || [])[i]) !== bare(q.name));
export const labelAnswer = p => p.ask === 'wrong' ? wrongPins(p) : p.pins.map(q => q.name);
export const labelWords = p => p.ask === 'wrong'
  ? p.pins.map((q, i) => wrongPins(p)[i] ? `${i + 1} is the ${q.name}, not the ${p.shown[i]}` : '').filter(Boolean).join('; ')
  : p.pins.map((q, i) => `${i + 1} ${q.name}`).join(', ');
const list = a => a.length < 2 ? a.join('') : a.slice(0, -1).join(', ') + ' and ' + a[a.length - 1];
const nums = (marks, v) => marks.map((m, i) => m === v ? i + 1 : 0).filter(Boolean);

export function checkLabels(p, r) {
  const n = p.pins.length, bad = (feedback, status = 'wrong', marks) => ({ correct: false, status, feedback, ...(marks ? { marks } : {}) });
  if (p.ask === 'wrong') {
    const W = wrongPins(p), k = W.filter(Boolean).length, on = p.pins.map((_, i) => !!(r || [])[i]), m = on.filter(Boolean).length;
    if (m !== k) return bad(`Mark ${k === 1 ? 'one label' : ['', '', 'two', 'three'][k] + ' labels'}. You have marked ${m || 'none'}.`, 'format');
    const marks = on.map((v, i) => v ? W[i] : null), no = nums(marks, false);
    if (no.length) return bad(`${no.length === k ? 'Not these.' : 'One of them is wrong indeed.'} ${no.length === 1 ? 'Number' : 'Numbers'} ${list(no)} ${no.length === 1 ? 'has its' : 'have their'} right name${no.length === 1 ? '' : 's'}. ${p.pins[W.findIndex((w, i) => w && !on[i])].hint}`, 'wrong', marks);
    return { correct: true, status: 'right', marks, feedback: p.feedbackRight || `Right: ${labelWords(p)}.` };
  }
  const given = p.pins.map((_, i) => String((r || [])[i] ?? '').trim()), gaps = given.map((g, i) => g ? 0 : i + 1).filter(Boolean);
  if (gaps.length) return bad(gaps.length === n ? 'Give each number a name first.' : `${gaps.length === 1 ? 'Number' : 'Numbers'} ${list(gaps)} ${gaps.length === 1 ? 'has' : 'have'} no name yet.`, 'format');
  const fits = p.pins.map((q, i) => nameFits(q, given[i], p.pins.filter(o => o !== q))), marks = fits.map(f => f !== ''), no = nums(marks, false);
  if (no.length) return bad(`${no.length === n ? 'None of them is right yet.' : `${n - no.length} of ${n} ${n - no.length === 1 ? 'is' : 'are'} right.`} Look again at ${list(no)}. ${p.pins[no[0] - 1].hint}`, 'wrong', marks);
  const spelt = p.pins.filter((_, i) => fits[i] === 'spelling').map(q => q.name);
  return { correct: true, status: 'right', marks, feedback: `${p.feedbackRight || `Right: all ${n} parts have their names.`}${spelt.length ? ` Mind the spelling: ${list(spelt)}.` : ''}` };
}
