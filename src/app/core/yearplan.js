// A year's outline: its units (of any length), each main-path week's slot (code, track, CBSE source), its Extra
// weeks and, where the year has board paths (content/years/g9-paths.json), the learner's own path and the shelf of
// Additional units. Grade 9 has them all; other years have none and keep 9 units of 4 weeks.
// A week keeps one number for good: 1–36 the CBSE main path, 101–199 Extra weeks, 201–299 Additional units (X1 is
// 201), 301 and up open weeks that only a path has. "Week 12" on a page is the week's place on the learner's path.
import { content, indexed } from './content.js';
import * as store from './store.js';
import { applySaved, codesOf, isOpenCode, PATH_WEEKS } from '../engine/boardpath.js';

const yearOf = id => (typeof SCHOOL_YEARS !== 'undefined' ? SCHOOL_YEARS : []).find(y => y.id === id) || null;

// ---------- the board ----------
export const pathData = year => (content().paths || {})[year] || null;
export const hasPaths = year => !!pathData(year);
export const boardList = year => Object.entries((pathData(year) || { boards: {} }).boards).map(([id, b]) => ({ id, ...b }));
// Before the learner's records are open, the copy kept with the quick save (window.PU.savedPath) decides, so the first page is already right.
let early = null;
export const setEarlyPath = p => { early = p && typeof p === 'object' ? p : null; };
export function boardOf(year) {
  const d = pathData(year); if (!d) return 'cbse';
  const b = store.isReady() ? store.get().settings.board : early && early.board;
  return d.boards[b] ? b : 'cbse';
}
export const boardInfo = year => ((pathData(year) || { boards: {} }).boards[boardOf(year)]) || { name: 'CBSE', title: 'CBSE' };
export const savedOrder = (year, board) => {
  const o = store.isReady() ? ((((store.get().course || {})[year] || {}).orders || {})[board] || null) : early && early.board === board ? early.order : null;
  return o && Array.isArray(o.units) ? o : null;
};

// ---------- weeks ----------
const openWeekNo = c => Number(c.slice(1));
export const additionalOf = year => (pathData(year) || {}).additional || [];
const EMPTY = { units: [], weeks: [], pos: new Map(), standIn: {} };
// Every week of a year that has a code, by its code.
export const weekOfCode = (year, code) => {
  if (isOpenCode(code)) return openWeekNo(code);
  const s = ((yearOf(year) || {}).slots || []).find(x => x.code === code) || additionalOf(year).find(x => x.code === code);
  return s ? s.week : null;
};
export const knownCodes = year => new Set([...((yearOf(year) || {}).slots || []).map(s => s.code).filter(Boolean), ...additionalOf(year).map(x => x.code)]);
const unitTitles = (year, board) => Object.fromEntries((((pathData(year) || { boards: {} }).boards[board] || {}).units || []).map(u => [u.key, u.title]));

function mainUnits(y) {
  let w = 0;
  return y.units.map((u, i) => ({ key: i + 1, title: u.title, number: i + 1, weeks: u.weeks.map(t => { w++; return { week: w, title: t, slot: ((y.slots || []).find(s => s.week === w)) || null }; }) }));
}
const finishPath = (board, units, standIn = {}) => {
  const weeks = units.flatMap(u => u.weeks.map(x => x.week));
  return { board, units, weeks, pos: new Map(weeks.map((w, i) => [w, i + 1])), standIn };
};
const memo = {};
// The place of a week on any board's path (another learner's, in the parent view), or 0.
export function placeOn(year, week, board, saved) { return buildPath(yearOf(year), pathData(year), (pathData(year) || { boards: {} }).boards[board] ? board : 'cbse', saved).pos.get(week) || 0; }
// The learner's path: { board, units: [{ key, title, number, weeks: [{ week, title, slot }] }], weeks: [week numbers in order], pos }.
export function pathOf(year) {
  const y = yearOf(year); if (!y) return EMPTY;
  const board = boardOf(year), d = pathData(year), saved = d && savedOrder(year, board);
  if (!d) return finishPath(board, mainUnits(y));   // electives change a year's units in place, so these are never kept
  const k = board + '|' + (saved ? saved.at + JSON.stringify(saved.units) : ''), m = memo[year];
  if (m && m.k === k && m.c === d) return m.path;
  const path = buildPath(y, d, board, saved);
  memo[year] = { k, c: d, path };
  return path;
}
function buildPath(y, d, board, saved) {
  if (!d || board === 'cbse') return finishPath(board, mainUnits(y));
  const year = y.id, b = d.boards[board], titles = unitTitles(year, board), standIn = {};
  const units = applySaved(b.units, saved && saved.units, knownCodes(year)).map((u, i) => ({
    key: u.key, title: titles[u.key], number: i + 1,
    weeks: u.weeks.map(c => {
      if (isOpenCode(c)) return { week: openWeekNo(c), title: 'Open week', slot: { week: openWeekNo(c), track: 'open' }, code: c };
      const own = weekOfCode(year, c), a = additionalOf(year).find(x => x.code === c), old = a && !indexed(year, own) && (b.standIn || {})[c];
      const week = old && indexed(year, old) ? old : own; if (week !== own) standIn[week] = c;
      const s = a ? { week, code: c, track: 'additional', source: a.source, covers: a.covers, ...(week !== own ? { standIn: true } : {}) } : (y.slots || []).find(x => x.code === c);
      return { week, title: week !== own ? (indexed(year, week) || {}).title || a.title : a ? a.title : mainTitle(y, own), slot: s, code: c };
    })
  }));
  return finishPath(board, units, standIn);
}
function mainTitle(y, w) { let n = w; for (const u of y.units) { if (n <= u.weeks.length) return u.weeks[n - 1]; n -= u.weeks.length; } return ''; }

// The weeks of the learner's path, grouped by unit.
export const unitsOf = year => pathOf(year).units;
export const posOf = (year, week) => pathOf(year).pos.get(Number(week)) || 0;      // 1–36, or 0 off the path
export const weekAtPos = (year, n) => pathOf(year).weeks[Math.max(1, Math.min(PATH_WEEKS, n)) - 1] || n;
export const onPath = (year, week) => posOf(year, week) > 0;

export function slotOf(year, week) {
  const p = pathOf(year), here = p.board !== 'cbse' && p.pos.has(week) && p.units.flatMap(u => u.weeks).find(x => x.week === week);
  if (here && here.slot && here.slot.track !== 'open') return here.slot;
  const s = ((yearOf(year) || {}).slots || []).find(x => x.week === week); if (s) return s;
  const a = additionalOf(year).find(x => x.week === week); if (a) return { week, code: a.code, track: 'additional', source: a.source, covers: a.covers };
  return week > 300 && hasPaths(year) ? { week, track: 'open' } : null;
}
export const extrasOf = year => (yearOf(year) || {}).extras || [];
export const isExtraWeek = (year, week) => week > 100 && week < 200 && extrasOf(year).some(e => e.week === week);
export const isAdditional = (year, week) => week > 200 && week < 300 && additionalOf(year).some(e => e.week === week);
export const isOpenWeek = (year, week) => { const s = slotOf(year, week); return !!s && s.track === 'open'; };
// A week of the path with no lessons yet: its place is kept, and the next class passes over it.
export const isWaiting = (year, week) => !isOpenWeek(year, week) && !!slotOf(year, week) && !indexed(year, week);
// Written Additional units that follow on from a week and are not on the learner's path: X5 after C6, then X6 after X5. A week can
// have two: after C16 come the heat units (X7 to X12) and the spectrum (X16).
export function goFurther(year, week) {
  const list = additionalOf(year), out = [], s = slotOf(year, week);
  const walk = code => list.filter(a => a.after === code && !onPath(year, a.week)).forEach(a => { if (indexed(year, a.week)) out.push(a); walk(a.code); });
  if (s && s.code) walk(s.code);
  return out;
}

const TRACK = { core: 'Core', advanced: 'Advanced', toolkit: 'Toolkit', open: 'Open week', additional: 'Additional' };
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
  return [slot.code, trackName(slot.track), slot.track === 'additional' ? slot.source : cbseTag(slot) || (slot.track === 'toolkit' ? 'Practical skills' : '')].filter(Boolean).join(' · ');
}

// ---------- naming a week ----------
const offPath = (year, week) => { const s = slotOf(year, week); return isExtraWeek(year, week) ? 'Extra week' : s && s.track === 'additional' ? `Additional unit ${s.code}` : s && s.code ? `${s.code}, off your path` : `Week ${week}`; };
// "Week 3 · C1"; or, for a week off the learner's path, "Extra week", "Additional unit X5" or "C4, off your path".
export function weekLabel(p) {
  const n = posOf(p.year, p.week), s = n ? slotOf(p.year, p.week) : null;
  return n ? `Week ${n}${s && s.code ? ' · ' + s.code : ''}` : p.year && yearOf(p.year) ? offPath(p.year, p.week) : `Week ${p.week}`;
}
// The same inside a sentence: "week 3", "an Extra week", "Additional unit X5", "C4, which is off your path".
export function weekRef(year, week) {
  const n = posOf(year, week); if (n) return `week ${n}`;
  const t = offPath(year, week); return t === 'Extra week' ? 'an Extra week' : t.replace(', off your path', ', which is off your path');
}

// One class on (1) or back (-1) along the path, passing over weeks that are still being written. Off the path, only
// within the week. null at either end.
export function stepClass(year, week, day, by) {
  const p = pathOf(year), d = day + by, i = p.weeks.indexOf(week);
  if (d >= 1 && d <= 5) return { week, day: d };
  if (i < 0) return null;
  for (let k = i + by; k >= 0 && k < p.weeks.length; k += by) if (!isWaiting(year, p.weeks[k])) return { week: p.weeks[k], day: by > 0 ? 1 : 5 };
  return null;
}
