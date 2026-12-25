// Credits, transcript and electives.
import { esc, toast } from '../core/dom.js';
import { unitsOf, isOpenWeek } from '../core/yearplan.js';
import { content, pack, packProblems } from '../core/content.js';
import * as store from '../core/store.js';
import { allYears, yearName } from '../core/subjects.js';
import { exitResult } from '../engine/mastery.js';
import { unitProblemSetMark, hasProblemSets } from './problemSets.js';

const CREDIT_YEARS = ['ug1', 'ug2', 'ug3', 'msc1', 'msc2'];
const UNIT_CREDITS = [7, 7, 7, 7, 6, 6, 6, 7, 7]; // 60 per year
const ORIGINAL = {}; // year -> original units and WEEK_SIM entries, so electives can be undone

export function applyElectives() {
  const E = content().electives; if (!E) return;
  const chosen = store.isReady() ? store.get().electives : {};
  for (const [year, slots] of Object.entries(E.slots)) {
    const y = YEAR_BY_ID[year]; if (!y) continue;
    if (!ORIGINAL[year]) ORIGINAL[year] = { units: y.units.map(u => ({ ...u, weeks: [...u.weeks] })), sims: Object.fromEntries(Object.entries(WEEK_SIM).filter(([k]) => k.startsWith(year + ':'))) };
    slots.forEach((slot, i) => {
      const optId = (chosen[year] || [])[i];
      const opt = optId && E.options.find(o => o.id === optId);
      const orig = ORIGINAL[year].units[slot];
      y.units[slot] = opt ? { title: opt.title, weeks: [...opt.weeks], sim: opt.sim, elective: opt.id } : { ...orig, weeks: [...orig.weeks] };
      for (let w = slot * 4 + 1; w <= slot * 4 + 4; w++) { const k = `${year}:${w}`; if (opt) delete WEEK_SIM[k]; else if (ORIGINAL[year].sims[k]) WEEK_SIM[k] = ORIGINAL[year].sims[k]; }
    });
  }
}

function grade(pct) { if (pct === null) return '—'; if (pct >= 0.85) return 'A'; if (pct >= 0.7) return 'B'; if (pct >= 0.55) return 'C'; if (pct >= 0.4) return 'D'; return 'F'; }

function unitRows(year) {
  const y = YEAR_BY_ID[year], at = store.get().attempts, exams = Object.values(store.get().exams).filter(x => x.year === year);
  return unitsOf(year).map((o, i) => {   // the units of the learner's path; other years' may be electives
    const u = { title: o.title, elective: (y.units[i] || {}).title === o.title ? y.units[i].elective : undefined }, weeks = o.weeks.map(x => x.week), taught = weeks.filter(w => !isOpenWeek(year, w)).length;
    const packs = weeks.map(w => pack(year, w)).filter(Boolean);
    const exits = packs.map(p => exitResult(at, p.id, p.exit.map(e => e.id)));
    const daysDone = weeks.reduce((s, w) => s + [1, 2, 3, 4, 5].filter(d => state.done[`${year}:${w}:${d}`]).length, 0);
    const pids = new Set(packs.flatMap(p => packProblems(p).map(x => x.id)));
    let ec = 0, en = 0; for (const ex of exams) for (const a of ex.answers) if (pids.has(a.pid)) { en++; if (a.correct) ec++; }
    const exitPct = exits.length ? exits.reduce((s, x) => s + x.pct, 0) / exits.length : null;
    const examPct = en ? ec / en : null;
    // Unit grade: exams 50%, problem sets 30% (BSc and above), exit checks 20%; weights rescale over the parts that exist.
    const ps = unitProblemSetMark(year, weeks);
    const parts = [[0.5, examPct], [0.3, ps.mark], [0.2, exitPct]].filter(([, v]) => v !== null);
    const score = parts.length ? parts.reduce((s, [w, v]) => s + w * v, 0) / parts.reduce((s, [w]) => s + w, 0) : null;
    const assessed = packs.length > 0 && (exits.some(x => x.answered) || en > 0 || ps.submitted > 0);
    return { title: u.title, elective: u.elective, weeks, taught, packs: packs.length, exitsPassed: exits.filter(x => x.passed).length, daysDone, examPct, exitPct, ps, score: assessed ? score : null, credits: CREDIT_YEARS.includes(year) ? UNIT_CREDITS[i] : null, earned: CREDIT_YEARS.includes(year) && assessed && score !== null && score >= 0.4 && exits.every(x => x.passed) ? UNIT_CREDITS[i] : 0 };
  });
}

function electivesHtml(year) {
  const E = content().electives; if (!E || !E.slots[year]) return '';
  const chosen = store.get().electives[year] || [];
  const opts = E.options.filter(o => o.years.includes(year));
  return `<div class="card pad section"><div class="eyebrow">ELECTIVES · ${esc(YEAR_BY_ID[year].name)}</div><h2>Choose ${E.slots[year].length} specialisation units</h2><p class="small muted">Each choice replaces one unit of the year's syllabus (units ${E.slots[year].map(s => s + 1).join(', ')}). Leave a slot empty to keep the standard unit. Recommended background is shown for each.</p>${E.slots[year].map((slot, i) => `<label class="pu-field"><strong>Slot ${i + 1} · replaces Unit ${slot + 1}: ${esc(ORIGINAL[year] ? ORIGINAL[year].units[slot].title : '')}</strong><select data-el-pick="${year}:${i}"><option value="">Keep the standard unit</option>${opts.map(o => `<option value="${esc(o.id)}" ${chosen[i] === o.id ? 'selected' : ''} ${chosen.includes(o.id) && chosen[i] !== o.id ? 'disabled' : ''}>${esc(o.title)} · needs ${esc(o.needs)}</option>`).join('')}</select></label>`).join('')}</div>`;
}

export function renderTranscript(v) {
  const yearsWithActivity = allYears().filter(y => y.id === state.year || Object.keys(state.done).some(k => k.startsWith(y.id + ':') && state.done[k]) || Object.values(store.get().exams).some(x => x.year === y.id));
  const blocks = yearsWithActivity.map(y => {
    const rows = unitRows(y.id), credits = CREDIT_YEARS.includes(y.id), psYear = hasProblemSets(y.id);
    const earned = rows.reduce((s, r) => s + r.earned, 0);
    return `<div class="card pad section pu-transcript-year"><div class="between"><h2>${esc(yearName(y.id))}</h2>${credits ? `<span class="pill ${earned >= 60 ? 'good' : ''}">${earned} / 60 credits</span>` : '<span class="pill">School year · no credits</span>'}</div><table class="pu-table pu-static"><thead><tr><th>Unit (course)</th><th>Week packs</th><th>Days done</th><th>Exit checks passed</th><th>Exams</th>${psYear ? '<th>Problem sets</th>' : ''}<th>Grade</th>${credits ? '<th>Credits</th>' : ''}</tr></thead><tbody>${rows.map(r => `<tr><td>${esc(r.title)}${r.elective ? ' <span class="pill">elective</span>' : ''}</td><td>${r.packs}/${r.taught}</td><td>${r.daysDone}/${r.weeks.length * 5}</td><td>${r.packs ? `${r.exitsPassed}/${r.packs}` : '—'}</td><td>${r.examPct === null ? '—' : Math.round(r.examPct * 100) + '%'}</td>${psYear ? `<td>${r.ps.mark === null ? '—' : Math.round(r.ps.mark * 100) + '%'}${r.ps.submitted ? ` <span class="small muted">(${r.ps.submitted} submitted${r.ps.late ? `, ${r.ps.late} late` : ''})</span>` : ''}</td>` : ''}<td><strong>${grade(r.score)}</strong></td>${credits ? `<td>${r.earned}/${r.credits}</td>` : ''}</tr>`).join('')}</tbody></table>${rows.every(r => !r.packs) ? '<p class="small muted">This year has no week packs yet, so its units cannot be assessed. Days completed still show your progress.</p>' : ''}</div>${electivesHtml(y.id)}`;
  }).join('');
  v.innerHTML = `<div class="eyebrow">TRANSCRIPT · ${esc(currentProfile().name)}</div><div class="between"><h1>Transcript and credits</h1><button class="btn" data-tr-print>🖨 Print or save as PDF</button></div><p class="muted">Each unit is a course. From BSc Year 1, a year is worth 60 credits. A unit's grade combines exam results (50%), weekly problem sets from BSc up (30%) and exit checks (20%), rescaled over whichever parts exist; credits need every exit check in the unit passed and a grade of D or better.</p><div class="alert"><strong>Structured, not accredited.</strong> This transcript records self-study in LampLite. It is not issued by a school or university and is not an academic qualification.</div>${blocks}<p class="small muted">Generated ${new Date().toLocaleDateString(undefined, { day: 'numeric', month: 'long', year: 'numeric' })}.</p>`;
}

document.addEventListener('click', e => { const b = e.target.closest && e.target.closest('[data-tr-print]'); if (b) window.print(); });
document.addEventListener('change', e => {
  const t = e.target; if (!t || !t.dataset || !t.dataset.elPick) return;
  const [year, i] = t.dataset.elPick.split(':');
  store.update(d => { d.electives[year] = d.electives[year] || []; d.electives[year][Number(i)] = t.value || null; });
  applyElectives(); toast(t.value ? 'Elective chosen. The year plan now shows it.' : 'Standard unit restored.'); draw();
});
