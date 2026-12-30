// Board tags (Syllabus plan): where a week or a question sits in CBSE, ICSE and IGCSE. Topics carry the tags
// (content/boards.json); a week adds its CBSE chapter from the year's order file. The learner's own board comes first.
import { content, indexed, packById } from './content.js';
import { slotOf, cbseTag, learnerBoard } from './yearplan.js';
import { esc } from './dom.js';

const B = () => content().boards || { topics: {}, packs: {} };
const tagsOf = (topic, packId) => ({ ...(B().topics[topic] || {}), ...(((B().packs || {})[packId] || {})[topic] || {}) });
const CBSE = t => t.replace(/^(Advanced|CG|Class)\b/, 'CBSE $1');
const join = list => {
  const parts = x => /^\d+\.\d+(, \d+\.\d+)+$/.test(x) ? x.split(', ') : [x];   // "9.1, 9.4" is two sections
  const u = [...new Set(list.filter(Boolean).flatMap(parts))], nums = u.filter(x => /^\d/.test(x) && /\./.test(x)).sort((a, b) => a.localeCompare(b, 'en', { numeric: true }));
  const rest = u.filter(x => !nums.includes(x));
  return [...nums, ...(rest.every(x => /^Class \d/.test(x)) ? rest.sort((a, b) => a.localeCompare(b, 'en', { numeric: true })) : rest)].join(', ');
};
const pretty = t => [t.cbse && { board: 'cbse', text: CBSE(t.cbse) }, t.icse && { board: 'icse', text: 'ICSE ' + t.icse }, t.igcse && { board: 'igcse', text: 'IGCSE ' + t.igcse }].filter(Boolean);

const mine = tags => { const b = learnerBoard(); return b === 'cbse' ? tags : [...tags.filter(t => t.board === b), ...tags.filter(t => t.board !== b)]; };

export function weekTags(year, week) {
  const e = indexed(year, week); if (!e) return [];
  const list = (e.covers || []).map(t => tagsOf(t, e.id)), slot = slotOf(year, week), own = cbseTag(slot);
  const out = pretty({ icse: join(list.map(x => x.icse)), igcse: join(list.map(x => x.igcse)) });
  const cbse = slot && slot.track !== 'additional' ? own : join(list.map(x => x.cbse)).replace(/\b(Advanced|Class)\b/, 'CBSE $1');
  return mine(cbse ? [{ board: 'cbse', text: cbse }, ...out] : out);
}
// A question's tags. One from an Additional section belongs to the boards that ask for that section.
export const problemTags = (p, packId) => mine(tagsFor(p, packId));
function tagsFor(p, packId) {
  const topic = p.topic, t = topic ? tagsOf(topic, packId) : {};
  const pk = /-a\d+[a-z]?$/.test(p.id || '') ? packById(packId || p.id.replace(/-a\d+[a-z]?$/, '')) : null;
  const sec = pk && (pk.additional || []).find(s => (s.problems || []).some(q => q.id === p.id || (q.parts || []).some(r => r.id === p.id)));
  if (sec && sec.from) return sec.from.split(/;\s*/).map(x => ({ board: /^IGCSE/.test(x) ? 'igcse' : /^ICSE/.test(x) ? 'icse' : 'cbse', text: x }));
  if (p.tier === 'advanced' && t.cbse) return pretty({ ...t, cbse: 'Advanced level' });
  return pretty(t);
}
export const tagLine = tags => tags.map(t => t.text).join(' · ');
export const tagsHtml = (tags, cls = '') => tags.length ? `<span class="pu-boards ${cls}"><span class="sr-only">Boards: </span>${tags.map(t => `<span class="pu-board ${t.board}">${esc(t.text)}</span>`).join('')}</span>` : '';
