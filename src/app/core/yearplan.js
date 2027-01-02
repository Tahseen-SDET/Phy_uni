// A year's outline: its units (of any length), each main-path week's slot (code, track, CBSE source) and, where the year
// has board paths (content/years/g9-paths.json), the learner's own path and the lessons off it: the optional ones, and
// those for higher classes. Grade 9 has them all; other years have none and keep 9 units of 4 weeks.
// A week keeps one number for good: 1–36 the CBSE main path, 101–199 lessons for higher classes (and deleted ones), 201–299
// the lessons written for ICSE and IGCSE (X1 is 201), 301 and up open weeks that only a path has. "Week 12" on a page is
// the week's place on the learner's path.
import { content, indexed, visibleIndexed } from './content.js';
import * as store from './store.js';
import { applySaved, isOpenCode } from '../engine/boardpath.js';
import { termRanges } from '../engine/path.js';
import { yearInfo, subjectOf, isTrial } from './subjects.js';

const yearOf = yearInfo;

// ---------- the board ----------
export const pathData = year => (content().paths || {})[year] || null;
export const hasPaths = year => !!pathData(year);
export const boardList = year => Object.entries((pathData(year) || { boards: {} }).boards).map(([id, b]) => ({ id, ...b }));
// Is there a choice of board? A subject whose ICSE and IGCSE lessons are still being written has optional lessons, but one path.
export const hasBoards = year => boardList(year).length > 1;
// Before the learner's records are open, the copy kept with the quick save (window.PU.savedPath) decides, so the first page is already right.
let early = null;
export const setEarlyPath = p => { early = p && typeof p === 'object' ? p : null; };
export function boardOf(year) {
  const d = pathData(year); if (!d) return 'cbse';
  const b = chosen();
  return d.boards[b] ? b : 'cbse';
}
const chosen = () => store.isReady() ? store.get().settings.board : early && early.board;
// The learner's board, for labels, also in a year that has no board paths yet (a subject's trial lesson).
export const learnerBoard = () => ['cbse', 'icse', 'igcse'].includes(chosen()) ? chosen() : 'cbse';
export const boardInfo = year => ((pathData(year) || { boards: {} }).boards[boardOf(year)]) || { name: 'CBSE', title: 'CBSE' };
export const savedOrder = (year, board) => {
  const o = store.isReady() ? ((((store.get().course || {})[year] || {}).orders || {})[board] || null) : early && early.board === board ? early.order : null;
  return o && Array.isArray(o.units) ? o : null;
};

// ---------- weeks ----------
const openWeekNo = c => Number(c.slice(1));
export const additionalOf = year => (pathData(year) || {}).additional || [];
const EMPTY = { units: [], weeks: [], pos: new Map() };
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
const finishPath = (board, units) => {
  const weeks = units.flatMap(u => u.weeks.map(x => x.week));
  return { board, units, weeks, pos: new Map(weeks.map((w, i) => [w, i + 1])) };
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
  const year = y.id, b = d.boards[board], titles = unitTitles(year, board);
  const units = applySaved(b.units, saved && saved.units, knownCodes(year)).map((u, i) => ({
    key: u.key, title: titles[u.key], number: i + 1,
    weeks: u.weeks.map(c => {
      if (isOpenCode(c)) return { week: openWeekNo(c), title: 'Open week', slot: { week: openWeekNo(c), track: 'open' }, code: c };
      const week = weekOfCode(year, c), a = additionalOf(year).find(x => x.code === c);
      const s = a ? { week, code: c, track: 'additional', source: a.source, covers: a.covers } : (y.slots || []).find(x => x.code === c);
      return { week, title: a ? a.title : mainTitle(y, week), slot: s, code: c };
    })
  }));
  return finishPath(board, units);
}
function mainTitle(y, w) { let n = w; for (const u of y.units) { if (n <= u.weeks.length) return u.weeks[n - 1]; n -= u.weeks.length; } return ''; }

// The weeks of the learner's path, grouped by unit.
export const unitsOf = year => pathOf(year).units;
export const posOf = (year, week) => pathOf(year).pos.get(Number(week)) || 0;      // 1–36, or 0 off the path
export const pathLength = year => pathOf(year).weeks.length;   // 36, or fewer in a subject that needs fewer
export const weekAtPos = (year, n) => pathOf(year).weeks[Math.max(1, Math.min(pathLength(year), n)) - 1] || n;
// The terms of the learner's path as [first, last] places: four in a full year, two in a short one, none in a few lessons.
// A subject on trial has only some of its lessons, so no exams either.
export const termsOf = year => isTrial(year) ? [] : termRanges(pathLength(year), boardInfo(year).terms);
export const onPath = (year, week) => posOf(year, week) > 0;

export function slotOf(year, week) {
  const p = pathOf(year), here = p.board !== 'cbse' && p.pos.has(week) && p.units.flatMap(u => u.weeks).find(x => x.week === week);
  if (here && here.slot && here.slot.track !== 'open') return here.slot;
  const s = ((yearOf(year) || {}).slots || []).find(x => x.week === week); if (s) return s;
  const a = additionalOf(year).find(x => x.week === week); if (a) return { week, code: a.code, track: 'additional', source: a.source, covers: a.covers };
  return week > 300 && hasPaths(year) ? { week, track: 'open' } : null;
}
// Lessons for higher classes, and the old lessons that newer ones replaced (deleted; `to` names the newer ones).
export const extrasOf = year => (yearOf(year) || {}).extras || [];
export const isExtraWeek = (year, week) => week > 100 && week < 200 && extrasOf(year).some(e => e.week === week);
export const retiredOf = year => (yearOf(year) || {}).retired || [];
export const retired = (year, week) => retiredOf(year).find(e => e.week === Number(week)) || null;
// A lesson's name in content/syllabus.json: its code, or its week number if it is for a higher class.
export const syllabusKey = (year, week) => { const s = slotOf(year, week); return s && s.code ? s.code : String(week); };
// The syllabus map of a year: physics has the main one, every other subject its own.
export const syllabusOf = year => (content().syllabi || {})[year] || (subjectOf(year) === 'physics' ? content().syllabus : null) || {};
const themeOf = (year, key) => { const m = syllabusOf(year), l = (m.lessons || {})[key]; return l ? { theme: m.themes[l.theme], order: l.theme } : { theme: 'More', order: 99 }; };
// Every written lesson that is not on the learner's path, by subject. Within a subject they keep the order they build on each other.
export function optionalOf(year) {
  if (!hasPaths(year)) return [];
  const y = yearOf(year), all = [...(y.slots || []).filter(s => s.code).map(s => ({ week: s.week, code: s.code, title: mainTitle(y, s.week) })), ...additionalOf(year).map(a => ({ week: a.week, code: a.code, title: a.title }))];
  return all.filter(x => !onPath(year, x.week) && visibleIndexed(year, x.week)).map(x => ({ ...x, ...themeOf(year, x.code) })).sort((a, b) => a.order - b.order || a.week - b.week);
}
export const higherOf = year => extrasOf(year).filter(e => visibleIndexed(year, e.week)).map(e => ({ week: e.week, title: e.title, theme: e.unit }));
export const isAdditional = (year, week) => week > 200 && week < 300 && additionalOf(year).some(e => e.week === week);
// In a subject on trial the open weeks wait with the lessons that are not written yet: there is nothing to catch up on.
export const isOpenWeek = (year, week) => { const s = slotOf(year, week); return !!s && s.track === 'open' && !isTrial(year); };
// A week of the path with no lessons yet: its place is kept, and the next class passes over it.
export const isWaiting = (year, week) => !isOpenWeek(year, week) && !!slotOf(year, week) && !indexed(year, week);
// Written lessons that follow on from a week and are not on the learner's path: X5 after C6, then X6 after X5. A week can
// have two: after C16 come the heat units (X7 to X12) and the spectrum (X16).
export function goFurther(year, week) {
  const list = additionalOf(year), out = [], s = slotOf(year, week);
  const walk = code => list.filter(a => a.after === code && !onPath(year, a.week)).forEach(a => { if (indexed(year, a.week)) out.push(a); walk(a.code); });
  if (s && s.code) walk(s.code);
  return out;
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
  return [slot.code, trackName(slot.track), slot.track === 'additional' ? slot.source : cbseTag(slot) || (slot.track === 'toolkit' ? 'Practical skills' : '')].filter(Boolean).join(' · ');
}

// ---------- naming a week ----------
const offPath = (year, week) => { const s = slotOf(year, week), r = retired(year, week); return isExtraWeek(year, week) ? 'For higher classes' : r ? `Older lesson, ${r.title}` : s && s.code ? `Optional lesson ${s.code}` : `Week ${week}`; };
// "Week 3 · C1"; or, for a lesson off the learner's path, "Optional lesson X5" or "For higher classes".
export function weekLabel(p) {
  const n = posOf(p.year, p.week), s = n ? slotOf(p.year, p.week) : null;
  return n ? `Week ${n}${s && s.code ? ' · ' + s.code : ''}` : p.year && yearOf(p.year) ? offPath(p.year, p.week) : `Week ${p.week}`;
}
// The same inside a sentence: "week 3", "optional lesson X5", "a lesson for higher classes".
export function weekRef(year, week) {
  const n = posOf(year, week); if (n) return `week ${n}`;
  return isExtraWeek(year, week) ? 'a lesson for higher classes' : offPath(year, week).replace(/^O/, 'o');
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
