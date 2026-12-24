// Where each board teaches a lesson, read from content/syllabus.json. A place is "<class> <where>": "10 Electricity",
// "9/ free fall" (that class teaches a part of it) or "8~ air pressure" (the basics only). No places: not covered.
const STAGE = { Y1: ['Year 1', 'IGCSE Year 1'], Y2: ['Year 2', 'IGCSE Year 2'], AS: ['AS Level', 'AS Level, after IGCSE'], AL: ['A Level', 'A Level, after IGCSE'] };

export function readPlace(text, board) {
  const m = /^(\d{1,2}|S[1-9]|Y[12]|AS|AL)([~/]?) (.+)$/.exec(text || ''); if (!m) return null;
  const [, at, flag, where] = m, n = Number(at);
  const [short, long] = STAGE[at] || (at[0] === 'S' ? [`Stage ${at[1]}`, `${at[1] < 7 ? 'Primary' : 'Lower Secondary'}, Stage ${at[1]}`] : [`Class ${at}`, board === 'icse' && n > 10 ? `ISC Class ${at}` : `Class ${at}`]);
  return { at, part: flag === '/', basics: flag === '~', where, short, long, less: flag === '~' ? 'basics' : flag === '/' ? 'part' : '' };
}
// The place a label names: the first class that teaches the lesson, or a part of it. Failing that, the last that teaches its basics.
export function mainPlace(list, board) {
  const all = (list || []).map(t => readPlace(t, board)).filter(Boolean);
  return all.find(p => !p.basics) || all[all.length - 1] || null;
}
// "Class 10", "Class 9, part", "Stage 8, basics", "Year 1" or "Not covered".
export const labelText = p => p ? p.short + (p.less ? ', ' + p.less : '') : 'Not covered';
// The three labels of a lesson, the learner's own board first.
export function labelsOf(lesson, own, boards = ['cbse', 'icse', 'igcse']) {
  if (!lesson) return [];
  return [own, ...boards.filter(b => b !== own)].filter(b => Array.isArray(lesson[b])).map(board => { const p = mainPlace(lesson[board], board); return { board, own: board === own, text: labelText(p), covered: !!p }; });
}
// Everything behind one label: a line for each class that has something of the lesson.
export function placesOf(lesson, board) {
  return ((lesson || {})[board] || []).map(t => readPlace(t, board)).filter(Boolean).map(p => ({ title: p.long + (p.less ? ` (${p.less})` : ''), where: p.where.replace(/^./, c => c.toUpperCase()), year: /^Y/.test(p.at) }));
}
