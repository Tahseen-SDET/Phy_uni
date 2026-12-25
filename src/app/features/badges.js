// Badges and the streak (J5): worked out from the learner's records after each piece of work, kept once earned.
import { esc, toast } from '../core/dom.js';
import * as store from '../core/store.js';
import { packIndex, pack } from '../core/content.js';
import { BADGES, earned, latestBadge, nextBadge } from '../engine/badges.js';
import { activeDays, streak, isWeekend, weekMinutes, hoursText } from '../engine/study.js';
import { exitResult } from '../engine/mastery.js';
import { units, hasUnitPages } from './course.js';

export function currentStreak() { const d = store.get(), off = typeof skipSet === 'function' ? skipSet() : new Set(); return streak(activeDays(d.study, d.attempts), Date.now(), iso => isWeekend(iso) || off.has(iso)); }

export function checkBadges({ quiet = false } = {}) {
  if (!store.isReady()) return [];
  const d = store.get(), had = (d.study || {}).badges || {};
  if (BADGES.every(b => had[b.id])) return [];
  const weeksPassed = [];
  // Only weeks with exit answers: asking for any other pack would download its whole term.
  const tried = new Set(d.attempts.filter(a => a.mode === 'exit').map(a => String(a.pid).replace(/-e\d+[a-d]?$/, '')));
  if (!had.week) for (const e of packIndex().filter(x => tried.has(x.id))) { const p = pack(e.year, e.week); if (!p) continue; const ex = exitResult(d.attempts, p.id, p.exit.map(x => x.id)); if (ex.passed) weeksPassed.push(Math.max(...d.attempts.filter(a => a.mode === 'exit' && p.exit.some(x => x.id === a.pid)).map(a => a.at))); }
  const doneUnits = had.unit || !hasUnitPages(state.year) ? [] : units(state.year).filter(u => u.finished && (u.state === 'tested' || u.done)).map(() => Date.now());
  const got = earned({ attempts: d.attempts, finished: (d.study || {}).finished, datasets: (d.notebook || {}).datasets, predictions: d.predictions, exams: d.exams, capstones: d.capstone, units: doneUnits, weeksPassed, best: currentStreak().best, anyDone: Object.values(state.done).some(Boolean) });
  const fresh = Object.keys(got).filter(id => !had[id]);
  if (!fresh.length) return [];
  store.update(x => { x.study = x.study || { log: {}, finished: {} }; x.study.badges = { ...(x.study.badges || {}), ...Object.fromEntries(fresh.map(id => [id, got[id]])) }; });
  const names = fresh.map(id => BADGES.find(b => b.id === id)).filter(Boolean);
  if (!quiet && names.length) toast(names.length === 1 ? `${names[0].icon} New badge: ${names[0].name}` : `${names.map(b => b.icon).join(' ')} ${names.length} new badges`);
  return names;
}
export const badgeState = () => { const got = (store.get().study || {}).badges || {}; return { got, latest: latestBadge(got), next: nextBadge(got), count: Object.keys(got).length, total: BADGES.length }; };

export function renderBadges(v) {
  checkBadges({ quiet: true });
  const { got, count, total } = badgeState(), s = currentStreak(), w = weekMinutes(store.get().study || {}, Date.now());
  const card = b => `<li class="card pad pu-badge ${got[b.id] ? 'got' : ''}"><span class="pu-badge-icon" aria-hidden="true">${b.icon}</span><div><h3>${esc(b.name)}</h3><p class="small">${esc(b.how)}</p><p class="small muted">${got[b.id] ? 'Earned ' + new Date(got[b.id]).toLocaleDateString(undefined, { day: 'numeric', month: 'long', year: 'numeric' }) : 'Not yet'}</p></div></li>`;
  v.innerHTML = `<div class="eyebrow">PROGRESS · ${esc(currentProfile().name)}</div><h1>Badges</h1><p class="muted">Each one marks something that matters in learning: explaining, measuring, changing your mind. None can be clicked for.</p>
  <div class="pu-facts"><div class="card stat"><b>${count} of ${total}</b><small>Badges earned</small></div><div class="card stat"><b>${s.days}</b><small>Study days in a row</small></div><div class="card stat"><b>${s.best}</b><small>Longest streak</small></div><div class="card stat"><b>${hoursText(w.total)}</b><small>Studied this week</small></div></div>
  <ul class="pu-badges">${[...BADGES].sort((a, b) => !!got[b.id] - !!got[a.id]).map(card).join('')}</ul><p class="small muted section">Weekends and holidays never break a streak. Holidays come from the school calendar in Settings.</p>`;
}
