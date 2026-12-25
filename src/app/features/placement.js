// First-run welcome and the adaptive placement check.
import { esc, rich } from '../core/dom.js';
import { content, pack, ensureYear, yearReady, flatParts, coverage } from '../core/content.js';
import * as store from '../core/store.js';
import { createPlacement, nextItem, answerItem, placementResult, LEVELS } from '../engine/placement.js';
import { renderProblem, instance, grade, resetInstances } from '../engine/problems.js';
import { graphName } from './atlasMap.js';
import { createFinder, finderNext, finderAnswer, finderResult } from '../engine/path.js';
import { units, hasUnitPages, setWeek, setStart } from './course.js';
import { posOf, weekAtPos, isWaiting } from '../core/yearplan.js';
import { boardPickHtml } from './board.js';

let finder = null, found = null, finderYear = null;   // the starting-week check
let st = null, overlay = null, current = null, age = 14;
export const AVATARS = [['🦊', 'fox'], ['🐼', 'panda'], ['🦉', 'owl'], ['🐯', 'tiger'], ['🐬', 'dolphin'], ['🦁', 'lion'], ['🐧', 'penguin'], ['🐙', 'octopus'], ['🚀', 'rocket'], ['🔭', 'telescope'], ['⚛️', 'atom'], ['🌟', 'star']];
// The name and avatar fields, used by the first-run welcome and the home page card (U7).
export function whoFieldsHtml(idp) {
  const pr = currentProfile();
  const name = isDefaultLearnerName(pr.name) ? '' : pr.name;
  const cur = pr.avatar || '';
  return `<div class="pu-who"><label class="pu-field"><span class="small">Your first name</span><input id="${idp}Name" maxlength="30" autocomplete="given-name" placeholder="e.g. Aarav" value="${esc(name)}"></label><fieldset class="pu-avatars"><legend class="small">Pick an avatar</legend>${AVATARS.map(([a, n]) => `<label class="pu-av"><input type="radio" name="${idp}Avatar" value="${a}" ${a === cur ? 'checked' : ''}><span aria-hidden="true">${a}</span><span class="sr-only">${n}</span></label>`).join('')}</fieldset></div>`;
}
export function saveWhoFrom(root, idp) {
  if (!root) return;
  const n = root.querySelector('#' + idp + 'Name'), a = root.querySelector(`input[name="${idp}Avatar"]:checked`);
  const name = n ? n.value.trim() : '', avatar = a ? a.value : '';
  if (name || avatar) { setLearnerWho(name, avatar); document.querySelectorAll('.pu-who-card').forEach(c => c.remove()); }
}

function modal(html) {
  if (!overlay) {
    overlay = document.createElement('div');
    overlay.className = 'ob-overlay pu-modal'; overlay.setAttribute('role', 'dialog'); overlay.setAttribute('aria-modal', 'true'); overlay.setAttribute('aria-labelledby', 'puModalTitle');
    document.body.appendChild(overlay);
  }
  overlay.innerHTML = `<div class="ob-card pu-modal-card">${html}</div>`;
  const f = overlay.querySelector('button, select, input'); if (f) f.focus();
}
function close() { if (overlay) { overlay.remove(); overlay = null; } st = null; finder = null; }

function welcome() {
  modal(`<h2 id="puModalTitle">Welcome to LampLite! Who's learning, and where shall we start?</h2>${whoFieldsHtml('puWho')}<p class="muted">Light up every why, from Nursery to PhD. A short adaptive check (about 10 minutes, 12–18 questions) can suggest a starting year, or you can choose one yourself.</p><div class="pu-welcome-choices"><div class="note-box"><h3>Take the placement check</h3><label class="pu-field"><span class="small">Learner's age</span><select id="puAge">${Array.from({ length: 23 }, (_, i) => i + 3).map(a => `<option value="${a}" ${a === 14 ? 'selected' : ''}>${a}${a === 25 ? '+' : ''}</option>`).join('')}</select></label><p class="small muted">For children under 8, a parent should read the questions aloud.</p><button class="btn" data-pl-begin>Start the check</button></div><div class="note-box"><h3>Choose a year myself</h3><select id="puYearPick" aria-label="Starting year">${SCHOOL_YEARS.map(y => `<option value="${y.id}" ${y.id === state.year ? 'selected' : ''}>${esc(y.name)}</option>`).join('')}</select><div id="puBoardPickBox">${boardPickHtml(state.year)}</div><div id="puWeekPickBox">${weekPickHtml(state.year)}</div><button class="btn outline" data-pl-pick>Start learning</button></div></div><button class="btn sm outline" data-pl-close>Not now</button>`);
}

// Choosing a year by hand: where in it to begin. Years with their own units offer each unit's first week.
const weekPickHtml = year => hasUnitPages(year) ? `<select id="puWeekPick" aria-label="Starting week">${units(year).filter(u => u.total).map(u => `<option value="${startOf(year, u)}">${u.number === 1 ? 'From the beginning (week 1)' : `Unit ${u.number}, week ${posOf(year, startOf(year, u))}: ${esc(u.title)}`}</option>`).join('')}</select>` : '';
const startOf = (year, u) => (u.weeks.find(x => !isWaiting(year, x.week)) || u.weeks[0]).week;

// ---------- the starting-week check (J2) ----------
// Two or three questions a unit, taken from the weeks' exit checks, until the first unit that needs teaching.
function finderUnits(year) {
  const seed = Math.floor(Date.now() / 86400000);
  return units(year).filter(u => u.weeks.some(x => pack(year, x.week))).map(u => {
    const ws = u.weeks.map(x => pack(year, x.week)).filter(Boolean), at = ws.length < 3 ? [0, ws.length - 1, 0] : [0, Math.floor(ws.length / 2), ws.length - 1], used = new Set();
    const items = at.map((i, n) => {
      const p = ws[i]; if (!p) return null;
      const pool = flatParts(p.exit).filter(q => ['numeric', 'choice'].includes(q.type) && !q.usesModel && !(q.answer && q.answer.fromData) && (q.difficulty || 1) < 3 && !used.has(q.id));
      const q = pool[(seed + n) % (pool.length || 1)]; if (!q) return null;
      used.add(q.id); return { week: p.week, problem: q };
    }).filter(Boolean).sort((a, b) => posOf(year, a.week) - posOf(year, b.week));
    return { number: u.number, title: u.title, first: startOf(year, u), items };
  });
}
export async function startFinder(year) {
  finderYear = year; found = null;
  modal('<h2 id="puModalTitle">Finding your starting week</h2><p class="muted">Getting the questions ready…</p><button class="btn sm outline" data-pl-close>Cancel</button>');
  if (!yearReady(year)) await ensureYear(year);
  if (!overlay) return;
  resetInstances('finder'); finder = createFinder(finderUnits(year)); showFinder();
}
function showFinder() {
  const it = finderNext(finder);
  if (!it) return showFound();
  modal(`<div class="between"><span class="pill">Question ${finder.log.length + 1}</span><span class="small muted">Unit ${it.unit.number}: ${esc(it.unit.title)}</span></div><h2 id="puModalTitle" class="sr-only">Finding your starting week</h2><div class="pu-pl-item">${renderProblem(it.problem, { mode: 'exam', iidPrefix: 'finder' })}</div><div class="row"><button class="btn" data-pl-next>Next</button><button class="btn outline" data-pl-skip>I don't know</button><button class="btn sm outline" data-pl-close>Stop the check</button></div><p class="small muted">Two or three questions on each unit. It stops at the first unit you should be taught.</p>`);
}
function showFound() {
  const all = units(finderYear), taught = finder.units, after = all.find(u => u.number > taught[taught.length - 1].number);
  found = finderResult(finder, after ? startOf(finderYear, after) : weekAtPos(finderYear, 1));
  const w = getWeek(YEAR_BY_ID[finderYear], found.week), n = found.passed.length, at = posOf(finderYear, found.week), one = weekAtPos(finderYear, 1);
  modal(`<h2 id="puModalTitle">Suggested start: week ${at}</h2><p><strong>${esc(w.weekTitle)}</strong></p><p>${n ? `You showed that you know ${n === 1 ? `Unit ${found.passed[0]}` : `Units ${found.passed[0]} to ${found.passed[n - 1]}`}, so your year can begin here.${found.all ? ' You passed every unit: use the year for the investigations, or look at the next year.' : ''}` : 'Starting near the beginning will give everything after it a firm base.'}</p><p class="small muted">A few questions can only suggest. Every earlier week stays open, and you can change your start on any unit's page.</p><div class="row"><button class="btn" data-pl-week="${found.week}">Start at week ${at}</button>${at > 1 ? `<button class="btn outline" data-pl-week="${one}">Start from week 1</button>` : ''}</div>`);
}
function beginAt(year, week, known) {
  setYear(year); setStart(year, week, known); state.week = week; state.day = 1;
  store.update(d => { if (d.placement) d.placement.week = week; });
  persist(); close(); navigate('home');
}

function showItem() {
  current = nextItem(st);
  if (!current) return showResult();
  const n = st.log.length + 1;
  modal(`<div class="between"><span class="pill">Question ${n}</span><span class="small muted">Level: ${esc(YEAR_BY_ID[current.level] ? YEAR_BY_ID[current.level].name : current.level)}</span></div><div class="pu-pl-item">${renderProblem(current, { mode: 'exam', iidPrefix: 'placement' })}</div><div class="row"><button class="btn" data-pl-next>Next</button><button class="btn outline" data-pl-skip>I don't know</button><button class="btn sm outline" data-pl-close>Stop the check</button></div><p class="small muted">No hints here: the check is finding your level, not teaching. "I don't know" is a perfectly good answer.</p>`);
}

function showResult() {
  const r = placementResult(st, age);
  const y = YEAR_BY_ID[r.year];
  store.update(d => { d.placement = { ...r, at: Date.now(), age }; });
  const gaps = r.gaps.map(t => `<li>${esc(graphName(t))}</li>`).join('');
  modal(`<h2 id="puModalTitle">Suggested start: ${esc(y ? y.name : r.year)}</h2><p>${r.masteredLevel ? `You showed secure understanding up to <strong>${esc(YEAR_BY_ID[r.masteredLevel].name)}</strong> level, so the next year is a good place to start.` : 'Starting at the beginning of the pathway will build a solid foundation.'} (${r.asked} questions.)</p>${gaps ? `<div class="callout gold"><strong>Topics to patch first</strong><ul>${gaps}</ul><p class="small">Find them in the topic map (Course, Topics); it links to the weeks that teach them.</p></div>` : ''}<p class="small muted">This is a suggestion from a short check, not a verdict. If the year feels too easy or too hard after two weeks, move.</p>${y && hasUnitPages(r.year) && coverage(r.year).written ? `<div class="callout"><strong>One more step, if you like</strong><p class="small">A few questions on each unit can find the week to start at, so you skip what you know. It takes 3 to 15 minutes.</p><button class="btn" data-pl-findweek="${esc(r.year)}">Find my starting week</button></div>` : ''}${boardPickHtml(r.year)}<div class="row"><button class="btn ${y && hasUnitPages(r.year) ? 'outline' : ''}" data-pl-start="${esc(r.year)}">Start ${esc(y ? y.name : r.year)}${y && hasUnitPages(r.year) ? ' from week 1' : ''}</button><button class="btn outline" data-pl-again>Choose another year</button></div>`);
}

export function startPlacement() {
  const bank = (content().placement && content().placement.items) || [];
  if (!bank.length) { welcome(); return; }
  welcome();
}
export function maybeFirstRun() { if (typeof IS_FIRST_RUN !== 'undefined' && IS_FIRST_RUN && !store.get().placement) welcome(); }

document.addEventListener('click', e => {
  const b = e.target.closest && e.target.closest('button'); if (!b) return;
  if (b.hasAttribute('data-pu-placement')) { welcome(); return; }
  if (b.hasAttribute('data-pu-findweek')) { startFinder(state.year); return; }
  if (!overlay || !overlay.contains(b)) return;
  if (b.hasAttribute('data-pl-close')) { saveWhoFrom(overlay, 'puWho'); persist(); close(); return; }
  if (b.hasAttribute('data-pl-pick')) { saveWhoFrom(overlay, 'puWho'); const y = overlay.querySelector('#puYearPick').value, w = overlay.querySelector('#puWeekPick'); if (w && posOf(y, Number(w.value)) > 1) { beginAt(y, Number(w.value), []); return; } setYear(y); state.week = weekAtPos(y, 1); persist(); close(); navigate('home'); return; }
  if (b.dataset.plFindweek) { startFinder(b.dataset.plFindweek); return; }
  if (b.dataset.plWeek) { const w = Number(b.dataset.plWeek); beginAt(finderYear, w, w === found.week ? found.passed : []); return; }
  if (b.hasAttribute('data-pl-begin')) { saveWhoFrom(overlay, 'puWho'); age = Number(overlay.querySelector('#puAge').value); resetInstances('placement'); st = createPlacement((content().placement && content().placement.items) || [], age); showItem(); return; }
  if (b.hasAttribute('data-pl-next') || b.hasAttribute('data-pl-skip')) {
    let ok = false;
    if (b.hasAttribute('data-pl-next')) {
      const inst = instance(finder ? 'finder:' + finderNext(finder).problem.id : 'placement:' + current.id);
      const res = inst ? grade(inst) : { status: 'format' };
      if (res.status === 'format' || res.status === 'nounit') { const fb = overlay.querySelector('.pu-feedback'); if (fb) fb.textContent = res.status === 'nounit' ? 'Add a unit to your answer.' : 'Answer the question, or choose "I don\'t know".'; return; }
      ok = !!res.correct;
    }
    if (finder) { finderAnswer(finder, ok); showFinder(); return; }
    answerItem(st, current, ok); showItem(); return;
  }
  if (b.dataset.plStart) { setYear(b.dataset.plStart); state.week = weekAtPos(b.dataset.plStart, 1); persist(); close(); navigate('home'); return; }
  if (b.hasAttribute('data-pl-again')) { welcome(); }
});
document.addEventListener('change', e => { if (e.target && e.target.id === 'puYearPick') { const box = document.getElementById('puWeekPickBox'); if (box) box.innerHTML = weekPickHtml(e.target.value); const bb = document.getElementById('puBoardPickBox'); if (bb) bb.innerHTML = boardPickHtml(e.target.value); } });
// Another board chosen in the welcome: its units are the places to start from.
document.addEventListener('pu:board', () => { const box = document.getElementById('puWeekPickBox'), y = document.getElementById('puYearPick'); if (box && y) box.innerHTML = weekPickHtml(y.value); });
export { LEVELS };
