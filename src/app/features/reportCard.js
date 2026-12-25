// Report card additions: per-outcome results for each week pack, "sure but wrong" flags, misconceptions,
// mastery by topic, predictions over time, exams and a one-line summary per week for parents.
import { weekLabel } from '../core/yearplan.js';
import { esc, rich, pct } from '../core/dom.js';
import { allPacks, pack, packProblems } from '../core/content.js';
import * as store from '../core/store.js';
import { subjectOf } from '../core/subjects.js';
import { allMastery, exitResult } from '../engine/mastery.js';
import { graphName } from './atlasMap.js';
import { predictionStats } from './predictLab.js';

function outcomeStats(p, attempts) {
  const ids = new Set(packProblems(p).map(x => x.id));
  const ev = attempts.filter(a => ids.has(a.pid));
  return p.outcomes.map(o => {
    const probs = packProblems(p).filter(x => x.outcome === o.id).map(x => x.id);
    const mine = ev.filter(a => probs.includes(a.pid));
    const scored = mine.filter(a => typeof a.score === 'number');
    const firstTry = scored.filter(a => a.score >= 1).length;
    return { o, tried: new Set(mine.map(a => a.pid)).size, of: probs.length, firstTry, scored: scored.length, avg: scored.length ? scored.reduce((s, a) => s + a.score, 0) / scored.length : null, hints: mine.reduce((s, a) => s + (a.hints || 0), 0), sureWrong: mine.filter(a => a.sureWrong).length };
  });
}

function summaryLine(p, stats, attempts) {
  const strong = stats.filter(s => s.avg !== null && s.avg >= 0.8).map(s => s.o.text.replace(/^I can |\.$/g, ''));
  const weak = stats.filter(s => s.avg !== null && s.avg < 0.6).map(s => s.o.text.replace(/^I can |\.$/g, ''));
  const ids = new Set(packProblems(p).map(x => x.id));
  const mis = attempts.filter(a => ids.has(a.pid) && a.misconception).map(a => a.misconception);
  const parts = [];
  if (strong.length) parts.push('Strong on: ' + strong.slice(0, 2).join('; ') + '.');
  if (weak.length) parts.push('Needs practice: ' + weak.slice(0, 2).join('; ') + '.');
  if (mis.length) parts.push(`Watch for: “${mis[0]}”`);
  return parts.join(' ') || 'Started, but not enough answers yet to judge.';
}

export function enhanceGrades(v) {
  if (v.querySelector('.pu-report')) return;
  // One subject at a time: the answers to its own questions, whatever the grade.
  const own = subjectOf(state.year), at = store.get().attempts.filter(a => subjectOf(a.pid) === own);
  const packs = allPacks().filter(p => p.year === state.year && pack(p.year, p.week));
  const touched = packs.filter(p => at.some(a => a.packId === p.id || packProblems(p).some(x => x.id === a.pid)));
  const mastery = allMastery(at);
  const flagged = at.filter(a => a.sureWrong).slice(-8).reverse();
  const ps = predictionStats();
  const exams = Object.values(store.get().exams).filter(x => x.year === state.year).sort((a, b) => a.at - b.at);
  const sec = document.createElement('div');
  sec.className = 'pu-report';
  sec.innerHTML = `<div class="card pad section"><div class="eyebrow">PROBLEM SETS · WEEK BY WEEK</div><h2>What the answers show</h2>${touched.length ? touched.map(p => {
    const st = outcomeStats(p, at), ex = exitResult(at, p.id, p.exit.map(e => e.id));
    return `<details class="pu-week-report" ${p.week === state.week ? 'open' : ''}><summary><strong>${esc(weekLabel(p))} · ${esc(p.title)}</strong> ${ex.passed ? '<span class="pill good">exit passed</span>' : ex.answered ? `<span class="pill warn">exit ${ex.correct}/${ex.total}</span>` : ''}</summary><p class="pu-parent"><strong>For parents:</strong> ${esc(summaryLine(p, st, at))}</p><table class="pu-table pu-static"><thead><tr><th>Outcome</th><th>Problems tried</th><th>Right first time</th><th>Average score</th><th>Hints used</th><th>Sure but wrong</th></tr></thead><tbody>${st.map(s => `<tr><td>${rich(s.o.text)}</td><td>${s.tried}/${s.of}</td><td>${s.firstTry}</td><td>${pct(s.avg)}</td><td>${s.hints}</td><td>${s.sureWrong ? `<span class="pill warn">${s.sureWrong}</span>` : '0'}</td></tr>`).join('')}</tbody></table></details>`;
  }).join('') : '<p class="muted">No problem-set answers yet for this year. Results appear here as soon as you check an answer in a week pack.</p>'}</div>
  <div class="grid2 section"><div class="card pad"><h3>Sure, but wrong</h3><p class="small muted">The clearest sign of a misconception: answers given with confidence that turned out wrong.</p>${flagged.length ? `<ul class="small">${flagged.map(a => `<li>${new Date(a.at).toLocaleDateString()} · ${esc(a.pid)}${a.misconception ? ` · “${esc(a.misconception)}”` : ''}</li>`).join('')}</ul>` : '<p class="small">None so far.</p>'}</div>
  <div class="card pad"><h3>Mastery by topic</h3>${Object.keys(mastery).length ? Object.entries(mastery).sort((a, b) => (a[1].value ?? 0) - (b[1].value ?? 0)).slice(0, 12).map(([t, m]) => `<div class="pu-mrow"><span>${esc(graphName(t))}</span><div class="bar"><i style="width:${Math.round((m.value || 0) * 100)}%"></i></div><span class="small">${pct(m.value)}${m.mastered ? ' ✓' : ''}</span></div>`).join('') : '<p class="small muted">Mastery appears after your first answers.</p>'}<p class="small muted">Mastered = 80% or more, shown on at least two different days.</p></div></div>
  <div class="grid2 section"><div class="card pad"><h3>Predictions</h3><p>${ps.total ? `<strong>${ps.correct} of ${ps.total}</strong> predictions matched the model.` : 'No predictions yet. Try one in the Lab.'}</p>${Object.keys(ps.byMonth).length ? `<ul class="small">${Object.entries(ps.byMonth).map(([m, r]) => `<li>${m}: ${r.filter(Boolean).length}/${r.length} right</li>`).join('')}</ul>` : ''}</div>
  <div class="card pad"><h3>Exams</h3>${exams.length ? `<ul class="small">${exams.map(x => `<li>${x.term === 5 ? 'Final' : 'Term ' + x.term} · ${new Date(x.at).toLocaleDateString()} · ${x.correct}/${x.total} (${Math.round(x.pct * 100)}%)</li>`).join('')}</ul>` : '<p class="small muted">No exams sat this year.</p>'}<button class="btn sm outline" data-nav="exams">Practice and exams →</button></div></div>`;
  const h1 = v.querySelector('h1');
  (h1 && h1.nextElementSibling ? h1.nextElementSibling : v.firstElementChild || v).insertAdjacentElement('afterend', sec);
}
