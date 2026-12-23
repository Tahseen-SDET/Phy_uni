// The weekly parent summary (J7): time, classes, topics mastered, where the learner struggled, and one thing to ask
// this week. It opens under Progress, and can be shared as a message or printed; nothing is sent by itself.
import { esc, toast } from '../core/dom.js';
import { pack, allPacks, yearReady, ensureYear } from '../core/content.js';
import * as store from '../core/store.js';
import { SUBJECTS, manySubjects } from '../core/subjects.js';
import { isOpenWeek, slotOf, posOf, weekLabel, weekRef } from '../core/yearplan.js';
import { weekSummary } from '../engine/parent.js';
import { hoursText, dayStart } from '../engine/study.js';
import { graphName } from './atlasMap.js';
import { currentStreak } from './badges.js';
import { openPlan, nextFor } from './course.js';
import { weekGoal } from './today.js';

let back = 0;   // how many weeks ago
const day = iso => { const d = new Date(dayStart(iso)); return d.toLocaleDateString(undefined, { day: 'numeric', month: 'long' }); };
const who = () => isDefaultLearnerName(currentProfile().name) ? 'Your child' : currentProfile().name;
const plural = (n, a, b) => `${n} ${n === 1 ? a : b}`;

// The week of the course the learner was in: the last class finished that week, or the next one on their path.
function courseWeek(s) {
  const k = s.finished[s.finished.length - 1];
  if (k) { const [y, w] = k.split(':'); return { year: y, week: Number(w) }; }
  const nx = nextFor(state.year); return { year: state.year, week: !posOf(state.year, state.week) || !nx ? state.week : nx.week };
}
export function talkFor({ year, week }) {
  const p = pack(year, week); if (p && p.talk) return p.talk;
  return isOpenWeek(year, week) ? (openPlan(year, week) || {}).talk || null : null;
}
export function summaryFor(now) {
  const s = weekSummary(store.get(), { now }), at = courseWeek(s), y = YEAR_BY_ID[at.year], w = y && getWeek(y, at.week), slot = slotOf(at.year, at.week);
  return { ...s, at, title: w ? w.weekTitle : '', code: slot && slot.code, talk: talkFor(at) };
}
function classNames(s) {
  const by = {};
  for (const k of s.finished) { const [y, w, d] = k.split(':'); const yr = YEAR_BY_ID[y]; if (!yr) continue; const n = posOf(y, Number(w)), t = `${n ? `Week ${n}` : weekLabel({ year: y, week: Number(w) })}: ${getWeek(yr, Number(w)).weekTitle}`; (by[t] = by[t] || []).push(d); }
  return Object.entries(by).map(([t, ds]) => `${t} (day${ds.length > 1 ? 's' : ''} ${ds.sort().join(', ')})`);
}
export function summaryText(s) {
  const l = [`${who()}'s physics week, ${day(s.from)} to ${day(s.to)}`, '', `Time: ${hoursText(s.minutes.total)} on ${plural(s.studyDays, 'day', 'days')}. Classes finished: ${s.finished.length}. Problems tried: ${s.problems}${s.answered ? `, ${s.right} of ${s.answered} solved` : ''}.`];
  if (s.mastered.length) l.push(`Mastered: ${s.mastered.map(graphName).join(', ')}.`);
  if (s.struggled.length) l.push(`Found hard: ${s.struggled.map(x => graphName(x.topic)).join(', ')}.`);
  if (s.talk) l.push('', `Ask this week: "${s.talk.ask}"`, `Listen for: ${s.talk.listen}`);
  return l.join('\n');
}

export function renderParents(v) {
  const now = Date.now() - back * 7 * 86400000, s = summaryFor(now), goal = weekGoal(), st = currentStreak();
  if (!yearReady(s.at.year, s.at.week)) ensureYear(s.at.year, s.at.week).then(ok => { if (ok && state.view === 'parents') draw(); });
  const names = classNames(s);
  const hard = s.struggled.map(x => { const p = allPacks().find(q => q.year === state.year && q.covers.includes(x.topic)); return `<li><strong>${esc(graphName(x.topic))}</strong>: ${x.answers ? `${Math.round(x.avg * 100)}% on ${plural(x.answers, 'question', 'questions')}` : 'one answer to look at again'}${x.sure ? `; sure of ${plural(x.sure, 'wrong answer', 'wrong answers')}` : ''}.${x.misconception ? ` <span class="small">A common slip: “${esc(x.misconception)}”</span>` : ''}${p ? ` <button type="button" class="pu-linkbtn small" data-jump="${p.week}:1">Taught in ${esc(weekRef(p.year, p.week))}</button>` : ''}</li>`; }).join('');
  v.innerHTML = `<div class="eyebrow">FOR PARENTS · ${esc(currentYear().name)}${manySubjects() ? '' : ' · ' + esc(SUBJECTS[0].name)}</div><h1>${esc(who())}'s week</h1><div class="row pu-weeknav"><button class="btn sm outline" data-pw="1" aria-label="The week before">←</button><strong>${back ? '' : 'This week: '}${day(s.from)} to ${day(s.to)}</strong><button class="btn sm outline" data-pw="-1" aria-label="The week after" ${back ? '' : 'disabled'}>→</button></div>
  <div class="pu-facts"><div class="card stat"><b>${hoursText(s.minutes.total)}</b><small>Studied, of a ${hoursText(goal)} goal</small></div><div class="card stat"><b>${s.studyDays}</b><small>${s.studyDays === 1 ? 'Day' : 'Days'} with study</small></div><div class="card stat"><b>${s.finished.length}</b><small>Classes finished</small></div><div class="card stat"><b>${s.answered ? `${s.right} of ${s.answered}` : '0'}</b><small>Problems solved</small></div></div>
  ${s.talk ? `<section class="card pad section pu-talk"><h2>Ask this week</h2><p class="pu-uq">“${esc(s.talk.ask)}”</p><p><strong>Listen for:</strong> ${esc(s.talk.listen)}</p><p class="small muted">From ${esc(weekRef(s.at.year, s.at.week))}${s.code && posOf(s.at.year, s.at.week) ? ' · ' + esc(s.code) : ''}: ${esc(s.title)}. Let ${esc(who() === 'Your child' ? 'them' : who())} do the explaining. If the answer is wrong, ask “how could we check?”</p></section>` : ''}
  <div class="grid2 section"><section class="card pad"><h2>Mastered</h2>${s.mastered.length ? `<ul>${s.mastered.map(t => `<li>${esc(graphName(t))}</li>`).join('')}</ul>` : `<p>${s.any ? 'No new topic this week.' : 'Nothing yet this week.'}</p>`}<p class="small muted">A topic counts as mastered at 80% or more, shown on at least two different days.</p></section>
  <section class="card pad"><h2>Found hard</h2>${hard ? `<ul>${hard}</ul>` : `<p>${s.answered ? 'Nothing stands out this week.' : 'No answers to judge from yet.'}</p>`}<p class="small muted">Getting stuck is part of learning. The review brings these back on later days.</p></section></div>
  <section class="card pad section"><h2>What was done</h2>${names.length ? `<ul>${names.map(n => `<li>${esc(n)}</li>`).join('')}</ul>` : '<p>No class was finished this week.</p>'}<p class="small">${plural(s.reviews, 'review question', 'review questions')} answered · ${st.days ? `${plural(st.days, 'study day', 'study days')} in a row now` : 'no streak at the moment'}</p>${s.minutes.total === 0 && s.any ? '<p class="small muted">Study time has been counted since this feature arrived in December 2026.</p>' : ''}</section>
  <div class="row section"><button class="btn" data-pw-share>${navigator.share ? 'Share this summary' : 'Copy this summary'}</button>${navigator.share ? '<button class="btn outline" data-pw-copy>Copy it</button>' : ''}</div>
  <p class="small muted">Minutes count while a lesson is open and in use. To see every child's week on your own phone, turn on Google Drive sync in <button type="button" class="pu-linkbtn small" data-nav="settings">Settings</button>.</p>`;
}
async function copy(text) {
  try { await navigator.clipboard.writeText(text); toast('Summary copied.'); }
  catch (e) { const t = document.createElement('textarea'); t.value = text; document.body.appendChild(t); t.select(); try { document.execCommand('copy'); toast('Summary copied.'); } catch (x) { toast('Copying is blocked in this browser.'); } t.remove(); }
}
document.addEventListener('click', async e => {
  const b = e.target.closest && e.target.closest('button'); if (!b || state.view !== 'parents') return;
  if (b.dataset.pw) { back = Math.max(0, back + Number(b.dataset.pw)); draw(); return; }
  if (b.hasAttribute('data-pw-share') || b.hasAttribute('data-pw-copy')) {
    const text = summaryText(summaryFor(Date.now() - back * 7 * 86400000));
    if (b.hasAttribute('data-pw-share') && navigator.share) { try { await navigator.share({ text }); return; } catch (x) { if (x && x.name === 'AbortError') return; } }
    copy(text);
  }
});
