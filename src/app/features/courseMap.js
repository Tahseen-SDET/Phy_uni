// The course map (J3): a year as its units, each with its weeks, progress and milestone; and each unit's own opening
// page. Years without their own outline show the same map with nine units of four weeks.
import { esc, toast } from '../core/dom.js';
import { indexed, visibleIndexed, graphNode, coverage, ensureYear, yearReady } from '../core/content.js';
import * as store from '../core/store.js';
import { subject, yearName, isTrial } from '../core/subjects.js';
import { slotOf, trackName, isOpenWeek, isWaiting, posOf, goFurther, weekRef, hasBoards, boardInfo, pathLength, termsOf } from '../core/yearplan.js';
import { optionalHtml, lessonCard } from './optional.js';
import { weekTags, tagsHtml, tagLine } from '../core/boards.js';
import { topicMastery } from '../engine/mastery.js';
import { firstOpenDay } from '../engine/path.js';
import { units, unitOutline, hasUnitPages, startWeek, setStart, setWeek, unitTest, canTestOut, isDone, nextFor, openPlan, courseOf, classCount } from './course.js';

const STATE = { done: ['✓ Finished', 'good'], tested: ['✓ Tested out', 'good'], now: ['You are here', 'now'], started: ['Started', ''], known: ['You know this', ''], todo: ['', ''] };
const dates = () => dateSequence();
const span = (u, ds) => `${prettyDate(ds[(u.from - 1) * 5])} to ${prettyDate(ds[(u.to - 1) * 5 + 4])}`;
const weeksOf = u => u.from === u.to ? `Week ${u.from}` : `Weeks ${u.from}–${u.to}`;
const dots = (y, w) => `<span class="pu-dots" aria-hidden="true">${[1, 2, 3, 4, 5].map(d => `<i class="${isDone(y)(w, d) ? 'on' : ''}"></i>`).join('')}</span>`;

function weekTile(y, x, nx) {
  const s = slotOf(y.id, x.week), n = [1, 2, 3, 4, 5].filter(d => isDone(y.id)(x.week, d)).length, skip = x.covered && n < 5;
  const written = !isWaiting(y.id, x.week), tags = weekTags(y.id, x.week);
  const status = !written ? 'being written' : n === 5 ? 'finished' : skip ? 'passed over' : nx && nx.week === x.week ? 'next' : n ? `${n} of 5 days` : '';
  return `<button type="button" class="pu-tile ${n === 5 ? 'done' : ''} ${nx && nx.week === x.week ? 'next' : ''} ${s ? s.track : ''}" data-jump="${x.week}:${firstOpenDay(isDone(y.id), x.week)}"><span class="pu-tile-top"><b>Week ${posOf(y.id, x.week)}${s && s.code ? ' · ' + esc(s.code) : ''}</b>${dots(y.id, x.week)}</span><strong>${esc(s && s.track === 'open' && openPlan(y.id, x.week) ? 'Open week' : x.title)}</strong>${tags.length ? `<small>${esc(tagLine(tags))}</small>` : isOpenWeek(y.id, x.week) ? `<small>${esc((openPlan(y.id, x.week) || {}).purpose || 'Catch up and revise')}</small>` : ''}${written ? '' : `<small>Being written. Your next class passes over it.</small>`}<span class="sr-only">${status}</span></button>`;
}
// Optional lessons that build on this unit's weeks (momentum, after Newton's laws), on the unit's page.
function furtherHtml(y, u) {
  const list = u.weeks.flatMap(x => goFurther(y.id, x.week)); if (!list.length) return '';
  return `<div class="pu-further"><h3>Optional lessons that follow this unit</h3><p class="small muted">Not on your path. All of them are at the foot of the <button type="button" class="pu-linkbtn" data-nav="year">course map</button>.</p><div class="pu-opts">${list.map(a => lessonCard(y.id, a, `<small>After ${esc(a.after)}</small>`)).join('')}</div></div>`;
}
// What stands at the end of a unit: its mixed set, and the term exam if a term ends in it.
function milestone(y, u) {
  const t = unitTest(y.id, u), set = setWeek(y.id, u), exams = termsOf(y.id).map(([, w], i) => [w, i + 1]).filter(([w]) => w >= u.from && w <= u.to);
  const term = exams.map(([w, n]) => { const best = Object.values(store.get().exams).filter(e => e.year === y.id && e.term === n).reduce((m, e) => Math.max(m, e.pct), 0); return `<button type="button" class="pu-mark ${best >= 0.6 ? 'got' : ''}" data-nav="exams">📝 Term ${n} exam, after week ${w}${best ? ` · best ${Math.round(best * 100)}%` : ''}</button>`; }).join('');
  const own = `<span class="pu-mark ${u.finished ? 'got' : ''}">🏁 ${u.finished ? 'Unit finished' : 'Finish the unit'}${t && t.passedAt ? ` · test ${Math.round(t.pct * 100)}%` : ''}</span>`;
  return `<div class="pu-marks">${own}${set ? `<button type="button" class="pu-mark" data-pu-set="${u.number}">🧩 Mixed problem set</button>` : ''}${term}</div>`;
}

export function renderCourseMap(v) {
  const y = currentYear(), us = units(y.id), nx = nextFor(y.id), ds = dates(), pages = hasUnitPages(y.id), cov = coverage(y.id), start = posOf(y.id, startWeek(y.id)) || 1, count = classCount(y.id), trial = isTrial(y.id), n = pathLength(y.id), b = hasBoards(y.id) && boardInfo(y.id);
  const all = (window.PU.mapOpen || (window.PU.mapOpen = {}))[y.id];
  const unit = u => {
    const [word, kind] = STATE[u.state], pc = u.state === 'tested' ? 100 : Math.round(u.done / u.total * 100), here = u.weeks.some(x => x.week === state.week);
    return `<details class="card pu-unit pu-u-${u.state}" data-pu-udet="${u.number}" ${all || u.state === 'now' || (here && !us.some(q => q.state === 'now')) ? 'open' : ''}><summary><span class="pu-unum" aria-hidden="true">${u.finished ? '✓' : u.number}</span><span class="pu-uname"><strong>${pages ? `Unit ${u.number}: ` : ''}${esc(u.title)}</strong><small>${weeksOf(u)} · ${span(u, ds)}</small></span><span class="pu-uprog"><span class="bar"><i style="width:${pc || 0}%"></i></span><small>${u.total ? `${u.done} of ${u.total} classes` : 'Being written'}</small></span>${word ? `<span class="pill ${kind}">${word}</span>` : ''}</summary><div class="pu-ubody"><div class="pu-tiles">${u.weeks.map(x => weekTile(y, x, nx)).join('')}</div>${pages ? milestone(y, u) + `<button type="button" class="btn sm secondary" data-pu-unit="${u.number}">Open the unit page</button>` : ''}</div></details>`;
  };
  v.innerHTML = `<div class="eyebrow">COURSE MAP · ${esc(yearName(y.id))}</div><h1>${trial ? `A first taste of ${esc(subject(y.id).study)}` : 'Your year, unit by unit'}</h1><p class="muted">${trial ? `This is a trial: ${cov.written === 1 ? 'one lesson of five days' : `${cov.written} lessons of five days each`}, to try before the rest is written.${cov.waiting ? ` The other ${cov.waiting} weeks show what will come.` : ''} ` : `${us.length} units, ${n} weeks. `}${count.done} of ${count.total} classes done. ${trial ? '' : cov.written ? `${cov.written} weeks have full lessons${cov.open ? ` and ${cov.open} ${cov.open === 1 ? 'is' : 'are'} open, for catching up and exploring` : ''}${cov.waiting ? `. ${cov.waiting} ${cov.waiting === 1 ? 'is' : 'are'} still being written` : ''}.` : 'This year shows its syllabus so far.'}${start > 1 ? ` You started at week ${start}.` : ''}</p>
  ${b ? `<p class="pu-pathline"><span aria-hidden="true">🧭</span> <span>Your path: <strong>${esc(b.title)}</strong></span> <button type="button" class="pu-linkbtn" data-nav="board">${b.rearrange ? 'Change the board or the order' : 'Change the board'}</button></p>` : ''}
  <div class="row pu-mapbar">${nx ? `<button class="btn" data-jump="${nx.week}:${nx.day}">▶ Next class: week ${nx.n}, day ${nx.day}</button>` : ''}<button class="btn sm outline" data-pu-mapall>${all ? 'Close all units' : 'Open all units'}</button><button class="btn sm outline" data-syllabus>⬇ Syllabus as a spreadsheet</button><button class="btn sm outline" data-nav="settings">Change the start date</button></div>
  <div class="pu-units">${us.map(unit).join('')}</div>
  ${optionalHtml(y.id)}`;
}

// ---------- a unit's opening page ----------
export function openUnit(n) { window.PU.unit = n; navigate('unit'); }
export function renderUnit(v) {
  const y = currentYear(), us = units(y.id), u = us.find(x => x.number === Number(window.PU.unit)) || us.find(x => x.state === 'now') || us[0], o = unitOutline(y.id, u.number);
  if (!o) { renderCourseMap(v); return; }
  const at = store.get().attempts, nx = nextFor(y.id), [word, kind] = STATE[u.state], t = unitTest(y.id, u), set = setWeek(y.id, u), wait = t && !t.passedAt && testWait(t);
  const needs = o.needs.map(id => { const m = topicMastery(at, id), node = graphNode(id), w = us.flatMap(q => q.weeks).find(x => ((indexed(y.id, x.week) || {}).covers || []).includes(id)); return `<li><button type="button" class="pu-node ${m.mastered ? 'ok' : m.value === null ? 'none' : m.value < 0.6 ? 'low' : 'mid'}" ${w ? `data-jump="${w.week}:1"` : 'disabled'}>${esc(node ? node.name : id)}${w ? ` · ${weekRef(y.id, w.week)}` : ''}<span class="sr-only">, ${m.mastered ? 'mastered' : m.value === null ? 'not started' : m.value < 0.6 ? 'needs work' : 'getting there'}</span></button></li>`; }).join('');
  const go = u.weeks.find(x => !x.covered && !x.waiting) || u.weeks.find(x => !x.waiting) || u.weeks[0], ready = u.weeks.some(x => !x.waiting);
  const row = x => { const s = slotOf(y.id, x.week), isOpen = isOpenWeek(y.id, x.week); return `<li><button type="button" class="pu-wrow ${x.covered ? 'done' : ''} ${nx && nx.week === x.week ? 'next' : ''}" data-jump="${x.week}:${firstOpenDay(isDone(y.id), x.week)}"><span class="pu-unum" aria-hidden="true">${x.covered ? '✓' : posOf(y.id, x.week)}</span><span class="pu-uname"><strong>${esc(isOpen ? 'Open week' : x.title)}</strong><small>Week ${posOf(y.id, x.week)}${s && s.code ? ' · ' + [esc(s.code), trackName(s.track)].filter(Boolean).join(' · ') : ''} · ${x.waiting ? 'being written' : `${x.done} of 5 days`}</small>${isOpen ? `<small>${esc((openPlan(y.id, x.week) || {}).purpose || '')}</small>` : tagsHtml(weekTags(y.id, x.week))}</span></button></li>`; };
  v.innerHTML = `<div class="eyebrow">UNIT ${u.number} OF ${us.length} · ${weeksOf(u).toUpperCase()} · ${esc(yearName(y.id))}</div><div class="between"><h1>${esc(u.title)}</h1>${word ? `<span class="pill ${kind}">${word}</span>` : ''}</div>
  <section class="card pad pu-uopen"><p class="pu-uq">${esc(o.question)}</p><p>${esc(o.intro)}</p>${ready ? '' : '<p class="small"><strong>This unit is still being written.</strong> Your next class passes over it.</p>'}<div class="row">${ready ? `<button class="btn" data-jump="${go.week}:${firstOpenDay(isDone(y.id), go.week)}">▶ ${u.done ? 'Continue the unit' : 'Start the unit'}</button>` : ''}${u.number > 1 ? `<button class="btn sm outline" data-pu-unit="${u.number - 1}">← Unit ${u.number - 1}</button>` : ''}${u.number < us.length ? `<button class="btn sm outline" data-pu-unit="${u.number + 1}">Unit ${u.number + 1} →</button>` : ''}</div></section>
  <div class="grid2 section"><section class="card pad"><h2>By the end you can</h2><ul class="pu-outcomes">${o.can.map(c => `<li>${esc(c)}</li>`).join('')}</ul><p class="small muted">${esc(o.leads)}</p></section>
  <section class="card pad"><h2>Before you start</h2>${needs ? `<p class="small muted">This unit builds on these. Tap one to go over it.</p><ul class="pu-needs">${needs}</ul>` : u.number === 1 ? '<p>Nothing from before. This is where the year begins.</p>' : '<p>Nothing special. You can start here.</p>'}${set && canTestOut(y.id, u) ? `<h3>Know it already?</h3><p class="small">${t && t.passedAt ? `You tested out of this unit on ${new Date(t.passedAt).toLocaleDateString(undefined, { day: 'numeric', month: 'long' })}, with ${Math.round(t.pct * 100)}%. Its weeks are passed over, and still open to you.` : 'Take the unit\'s mixed set as a test, with no hints. Get 80% or more and the unit counts as done, so your next class moves on.'}</p>${t && t.passedAt ? '' : wait ? `<p class="small muted">Last try: ${Math.round(t.pct * 100)}%. You can try again ${wait}.</p>` : `<button class="btn sm outline" data-pu-testout="${u.number}">Test out of this unit</button>`}` : ''}${startWeek(y.id) !== u.first && !u.finished && !u.done && (u.number > 1 || startWeek(y.id) > 1) ? `<p class="small" style="margin-top:12px"><button type="button" class="pu-linkbtn" data-pu-startat="${u.first}">${u.number === 1 ? 'Start my year from the beginning' : 'Start my year from this unit'}</button></p>` : ''}</section></div>
  <section class="card pad section"><h2>The weeks</h2><ol class="pu-wlist">${u.weeks.map(row).join('')}</ol>${furtherHtml(y, u)}${milestone(y, u)}</section>`;
}
export function testWait(t) {
  const ms = (t.at || 0) + 86400000 - Date.now();
  return ms > 0 ? (ms > 3600000 ? `in ${Math.ceil(ms / 3600000)} hours` : 'within the hour') : '';
}

document.addEventListener('click', e => {
  const b = e.target.closest && e.target.closest('button'); if (!b) return;
  if (b.dataset.puUnit) { openUnit(Number(b.dataset.puUnit)); return; }
  if (b.hasAttribute('data-pu-mapall')) { window.PU.mapOpen[state.year] = !window.PU.mapOpen[state.year]; draw(); return; }
  if (b.dataset.puStartat) { const w = Number(b.dataset.puStartat); setStart(state.year, w); toast(`Your year now starts at week ${posOf(state.year, w)}.`); draw(); return; }
  // The unit's mixed set sits on Day 5 of the unit's last taught week.
  if (b.dataset.puSet) {
    const u = units(state.year).find(x => x.number === Number(b.dataset.puSet)), w = u && setWeek(state.year, u); if (!w) return;
    const show = () => { jump(w, 5); setTimeout(() => { const d = document.querySelector('#puStage-practise'); if (d) d.open = true; const s = document.querySelector('.pu-unitset'); if (s) s.scrollIntoView({ block: 'start' }); }, 60); };
    if (yearReady(state.year, w)) show(); else ensureYear(state.year, w).then(show);
  }
});
export { courseOf };
