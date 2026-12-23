// The board switch (Phase 7): which board the learner follows, what that means for the year, and, for ICSE and IGCSE,
// the order of the weeks, which a parent can change to match the school's. Lessons and progress stay the same weeks.
import { esc, toast } from '../core/dom.js';
import { content, indexed } from '../core/content.js';
import * as store from '../core/store.js';
import { hasPaths, boardList, boardOf, boardInfo, pathOf, posOf, isOpenWeek, isWaiting, weekOfCode, additionalOf, knownCodes, savedOrder } from '../core/yearplan.js';
import { moveWeek, moveUnit, takeOut, putIn, orderProblems, isOpenCode, codesOf } from '../engine/boardpath.js';
import { classCount, updateCourse, nextFor } from './course.js';

let editing = false;
const list = l => l.length > 1 ? l.slice(0, -1).join(', ') + ' and ' + l[l.length - 1] : l[0] || '';

export function setBoard(id) {
  if (!store.isReady()) return;
  store.update(d => { d.settings.board = id; });
  editing = false; persist();
  document.dispatchEvent(new CustomEvent('pu:board'));
}
// The question in the welcome and after the placement check, for years that have board paths.
export const boardPickHtml = year => !hasPaths(year) ? '' : `<label class="pu-field"><span class="small">Your school's board</span><select data-pu-board>${boardList(year).map(b => `<option value="${b.id}" ${b.id === boardOf(year) ? 'selected' : ''}>${esc(b.title)}</option>`).join('')}</select></label>`;

// ---------- what a board's path holds ----------
function facts(year, b) {
  const y = SCHOOL_YEARS.find(x => x.id === year), codes = b.id === 'cbse' ? null : codesOf(b.units);
  if (!codes) return { taught: y.slots.filter(s => s.track !== 'open').length, open: y.slots.filter(s => s.track === 'open').length, waiting: 0, older: 0 };
  const open = codes.filter(isOpenCode).length, rest = codes.filter(c => !isOpenCode(c)), out = rest.filter(c => !indexed(year, weekOfCode(year, c))), older = out.filter(c => (b.standIn || {})[c] && indexed(year, b.standIn[c]));
  return { taught: rest.length, open, waiting: out.length - older.length, older: older.length };
}
function card(year, b) {
  const on = boardOf(year) === b.id, f = facts(year, b);
  return `<label class="card pad pu-boardcard ${on ? 'on' : ''}"><input type="radio" name="puBoard" value="${b.id}" ${on ? 'checked' : ''}><span><strong>${esc(b.title)}</strong><span class="small">${esc(b.about)}</span><span class="small">${f.taught} taught weeks and ${f.open} open.${f.waiting ? ` <b>${f.waiting} of the taught weeks are still being written</b>${f.older ? `, and ${f.older} use older lessons for now` : ''}.` : ' All written.'}</span><span class="small muted">${esc(b.later)}</span></span></label>`;
}

// ---------- the order ----------
const unitsNow = year => pathOf(year).units.map(u => ({ key: u.key, weeks: u.weeks.map(x => x.code) }));
const boardUnits = year => boardInfo(year).units || [];
function save(year, units, say) {
  const b = boardOf(year);
  updateCourse(year, c => { c.orders = c.orders || {}; c.orders[b] = { units, at: Date.now() }; });
  persist(); draw(); if (say) toast(say);
}
const titleOf = (year, code) => { const w = weekOfCode(year, code), a = additionalOf(year).find(x => x.code === code); return a ? a.title : (getWeek(SCHOOL_YEARS.find(y => y.id === year), w) || {}).weekTitle || code; };
// Topics a week needs, from the topic map: what its own topics build on.
function needsOf(year) {
  const covers = c => (indexed(year, weekOfCode(year, c)) || {}).covers || [], edges = (content().graph || { edges: [] }).edges, by = {};
  for (const c of knownCodes(year)) for (const t of covers(c)) (by[t] = by[t] || []).push(c);
  return { covers, needs: c => [...new Set(covers(c).flatMap(t => edges.filter(e => e[1] === t).map(e => e[0])))], taughtBy: t => by[t] || [] };
}
function editor(year) {
  const p = pathOf(year), units = unitsNow(year), warn = Object.fromEntries(orderProblems(units, needsOf(year)).map(x => [x.code, x.needs])), all = codesOf(units), saved = savedOrder(year, p.board);
  const off = [...knownCodes(year)].filter(c => !all.includes(c)).sort((a, b) => weekOfCode(year, a) - weekOfCode(year, b)), room = all.some(isOpenCode);
  const btn = (act, arg, label, text, dis) => `<button type="button" class="btn sm outline" data-pb="${act}" data-arg="${esc(arg)}" aria-label="${esc(label)}" ${dis ? 'disabled' : ''}>${text}</button>`;
  const row = (u, x, i) => {
    const n = posOf(year, x.week), open = isOpenWeek(year, x.week), name = open ? 'Open week' : `${x.code}, ${titleOf(year, x.code)}`, bad = warn[x.code];
    return `<li class="pu-orow ${bad ? 'warn' : ''}" data-code="${x.code}"><span class="pu-unum" aria-hidden="true">${n}</span><span class="pu-uname"><strong>${open ? 'Open week' : `${esc(x.code)} · ${esc(titleOf(year, x.code))}`}</strong>${isWaiting(year, x.week) ? '<small>Being written</small>' : x.slot && x.slot.standIn ? '<small>Older lessons for now</small>' : ''}${bad ? `<small class="pu-orderwarn">⚠ Uses ideas from ${esc(list(bad))}, which ${bad.length > 1 ? 'come' : 'comes'} later.</small>` : ''}</span><span class="row pu-obtns">${btn('up', x.code, `Move ${name} earlier`, '↑', n === 1)}${btn('down', x.code, `Move ${name} later`, '↓', n === 36)}${open ? '' : btn('out', x.code, `Take out ${name}`, 'Take out')}</span></li>`;
  };
  return `<section class="card pad section pu-order"><div class="between"><h2>Change the order</h2><div class="row">${saved ? '<button type="button" class="btn sm outline" data-pb="reset">Back to the usual order</button>' : ''}<button type="button" class="btn sm" data-pb="done">Done</button></div></div><p class="small muted">Move weeks to match your school's plan. A week that moves past the edge of a unit joins the next one. Dates, exams and the next class follow at once, and finished classes stay finished.</p>
  ${p.units.map((u, i) => `<div class="pu-ounit"><div class="between"><h3>Unit ${u.number}: ${esc(u.title)}</h3><span class="row pu-obtns">${btn('unit-up', u.key, `Move unit ${u.number}, ${u.title}, earlier`, 'Unit ↑', i === 0)}${btn('unit-down', u.key, `Move unit ${u.number}, ${u.title}, later`, 'Unit ↓', i === p.units.length - 1)}</span></div><ol class="pu-olist">${u.weeks.map((x, k) => row(u, x, k)).join('')}</ol></div>`).join('')}
  <h3>Not on this path</h3><p class="small muted">${room ? 'Adding a week uses up an open week.' : 'There is no open week left. Take a week out to make room.'}</p><ul class="pu-plain pu-off">${off.map(c => `<li><span><strong>${esc(c)} · ${esc(titleOf(year, c))}</strong>${indexed(year, weekOfCode(year, c)) ? '' : '<br><span class="small muted">Being written</span>'}</span>${btn('in', c, `Add ${c}, ${titleOf(year, c)}, to the path`, 'Add', !room)}</li>`).join('')}</ul></section>`;
}

export function renderBoard(v) {
  const y = currentYear();
  if (!hasPaths(y.id)) { v.innerHTML = `<div class="eyebrow">YOUR PATH · ${esc(y.name)}</div><h1>One path for this year</h1><p class="muted">${esc(y.name)} follows one order. The choice of board is for Grade 9.</p><button class="btn" data-nav="year">Open the course map</button>`; return; }
  const b = boardInfo(y.id), bid = boardOf(y.id), count = classCount(y.id), nx = nextFor(y.id);
  v.innerHTML = `<div class="eyebrow">YOUR PATH · ${esc(y.name)}</div><h1>Which board do you follow?</h1><p class="muted">The physics is the same. Boards teach it in a different order, and leave different topics for the next year. Choose yours, and the weeks, dates, exams and tags follow it. You can change it at any time: everything you have done stays done.</p>
  <fieldset class="pu-boards-pick"><legend class="sr-only">Your board</legend>${boardList(y.id).map(x => card(y.id, x)).join('')}</fieldset>
  <section class="card pad section pu-pathcard"><div class="between"><div><h2>Your path: ${esc(b.title)}</h2><p class="small muted">${pathOf(y.id).units.length} units. ${count.done} of ${count.total} classes done.${nx ? ` Next class: week ${nx.n}, day ${nx.day}.` : ''}</p></div><div class="row"><button class="btn" data-nav="year">Open the course map</button>${b.rearrange && !editing ? '<button type="button" class="btn outline" data-pb="edit">Change the order</button>' : ''}</div></div>${bid === 'cbse' ? '' : `<p class="small">The ${esc(b.name)} order here is a starting point, and no teacher has checked it yet. Compare it with your school's plan.</p>`}</section>
  ${b.rearrange && editing ? editor(y.id) : ''}`;
}

document.addEventListener('change', e => {
  const t = e.target; if (!t || !t.matches) return;
  if (t.matches('select[data-pu-board]')) { setBoard(t.value); if (!t.closest('.pu-modal')) draw(); return; }
  if (t.name === 'puBoard') {
    setBoard(t.value); const nx = nextFor(state.year); draw();
    const r = document.querySelector(`input[name="puBoard"][value="${t.value}"]`); if (r) r.focus();
    toast(`Your path is now ${boardInfo(state.year).title}.${nx ? ` Next class: week ${nx.n}.` : ''}`);
  }
});
document.addEventListener('click', e => {
  const b = e.target.closest && e.target.closest('[data-pb]'); if (!b || state.view !== 'board') return;
  const y = state.year, act = b.dataset.pb, arg = b.dataset.arg, u = unitsNow(y), base = boardUnits(y);
  if (act === 'edit' || act === 'done') { editing = act === 'edit'; draw(); if (editing) { const h = document.querySelector('.pu-order h2'); if (h) h.scrollIntoView({ block: 'start' }); } return; }
  if (act === 'reset') { updateCourse(y, c => { if (c.orders) c.orders[boardOf(y)] = { at: Date.now() }; }); persist(); draw(); toast('Back to the usual order.'); return; }
  const next = { up: () => moveWeek(u, arg, -1), down: () => moveWeek(u, arg, 1), out: () => takeOut(u, arg, base), in: () => putIn(u, arg, (additionalOf(y).find(a => a.code === arg) || {}).after), 'unit-up': () => moveUnit(u, base.find(x => String(x.key) === arg).key, -1), 'unit-down': () => moveUnit(u, base.find(x => String(x.key) === arg).key, 1) }[act];
  if (!next) return;
  save(y, next(), act === 'out' ? `${arg} is off the path. An open week took its place.` : act === 'in' ? `${arg} is on the path.` : '');
  // Keep the keyboard where it was: on the same button of the week that moved.
  const again = document.querySelector(`[data-pb="${act}"][data-arg="${CSS.escape(arg)}"]`), other = document.querySelector(`[data-code="${CSS.escape(arg)}"] button:not(:disabled)`);
  const f = again && !again.disabled ? again : other; if (f) f.focus();
});
