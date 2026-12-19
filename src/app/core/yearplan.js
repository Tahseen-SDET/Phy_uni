// A year's outline: its units (of any length), each main-path week's slot (code, track, CBSE source) and its
// Extra weeks. Grade 9 has slots and Extra weeks (content/years/g9-order.json, written into SCHOOL_YEARS by
// tools/packs/build_packs.py); other years have neither and keep 9 units of 4 weeks.
const yearOf = id => (typeof SCHOOL_YEARS !== 'undefined' ? SCHOOL_YEARS : []).find(y => y.id === id) || null;

export const slotOf = (year, week) => ((yearOf(year) || {}).slots || []).find(s => s.week === week) || null;
export const extrasOf = year => (yearOf(year) || {}).extras || [];
export const isExtraWeek = (year, week) => week > 100 && extrasOf(year).some(e => e.week === week);
export const isOpenWeek = (year, week) => { const s = slotOf(year, week); return !!s && s.track === 'open'; };

// The weeks of a year's main path, grouped by unit: [{ title, number, weeks: [{ week, title, slot }] }].
export function unitsOf(year) {
  const y = yearOf(year); if (!y) return [];
  let w = 0;
  return y.units.map((u, i) => ({ title: u.title, number: i + 1, weeks: u.weeks.map(t => { w++; return { week: w, title: t, slot: slotOf(year, w) }; }) }));
}

const TRACK = { core: 'Core', advanced: 'Advanced', toolkit: 'Toolkit', open: 'Open week' };
export const trackName = t => TRACK[t] || '';
// The CBSE part of a week's source: the NCERT chapter, the CBSE Science Advanced chapter, the CBSE
// experiment or curricular goal, such as "NCERT Ch 4 · CBSE Exp 13" (Toolkit weeks may have none).
const CBSE_PART = [[/^NCERT\b/, ''], [/^Advanced\b/, 'CBSE '], [/^Exp\b/, 'CBSE '], [/^CBSE\b/, '']];
export function cbseTag(slot) {
  if (!slot || !slot.source) return '';
  return slot.source.split(/;\s*/).flatMap(part => part.split(/,\s*(?=Exp\b)/))
    .map(x => { const r = CBSE_PART.find(([re]) => re.test(x)); return r ? r[1] + x : null; }).filter(Boolean).join(' · ');
}
// "C1 · Core · NCERT Ch 4": the line shown above a Grade 9 week's title.
export function slotLine(slot) {
  if (!slot) return '';
  if (slot.track === 'open') return 'Open week';
  return [slot.code, trackName(slot.track), cbseTag(slot) || (slot.track === 'toolkit' ? 'Practical skills' : '')].filter(Boolean).join(' · ');
}

// "Week 3 · C1", or "Extra week" for a week off the main path.
export const weekLabel = p => p.extra || p.week > 100 ? 'Extra week' : `Week ${p.week}${p.code ? ' · ' + p.code : ''}`;
