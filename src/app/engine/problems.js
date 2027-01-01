// Problem cards: rendering, checking, the four-rung hint ladder, confidence, model answers after an attempt,
// the attempt log, review scheduling and bridge (gap-repair) offers.
import { iconSvg, iconSize } from './icons.js';
import { esc, rich, toast } from '../core/dom.js';
import * as store from '../core/store.js';
import { check, expectedValue, fmt, FBD_DIRS } from './checkers.js';
import { rayWords } from './raydiag.js';
import { eqWords } from './equation.js';
import { eqHtml, eqLabel, eqReady, eqResponse, eqShort, eqSolution, mountEquations } from './equationTool.js';
import { mountRays, rayHtml, rayReady, rayResponse, raySolution } from './rayTool.js';
import { mountShells, shellAnswerWords, shellHtml, shellReady, shellSolution, shellState } from './shellTool.js';
import { labelAnswerWords, labelHtml, labelReady, labelResponse, labelSolution, mountLabels } from './labelTool.js';
import { dotsAnswerWords, dotsHtml, dotsReady, dotsSolution, dotsState, mountDots } from './lewisTool.js';
import { attemptScore, scheduleReview, seededShuffle } from './mastery.js';
import { SHAPES, SHAPE_NAME } from './shapes.js';
import { figureHtml, figureSvg, frame, sig3 } from './figure.js';
import { linearFit, proportionalFit } from './fit.js';
import { speakable } from './speech.js';
import { showUnit, evenDecimals } from './units.js';

const INST = new Map();
// Answers worked out from the learner's own investigation data (Day 4): the week page supplies the rows.
let DATA_PROVIDER = () => null;
export function setDataProvider(fn) { DATA_PROVIDER = fn; }
export function dataValue(p, ctx = {}) {
  const fd = p.answer && p.answer.fromData;
  if (!fd) return null;
  const src = DATA_PROVIDER(ctx.packId || p.id.replace(/-[a-z]\d+[a-z]?$/, '')) || null;
  if (!src) return null;
  const xs = [], ys = [];
  for (const r of src.rows) { const x = parseFloat(r[fd.x ?? 0]), y = parseFloat(r[fd.y ?? 1]); if (Number.isFinite(x) && Number.isFinite(y)) { xs.push(x); ys.push(y); } }
  if (xs.length < 2) return null;
  let v = null;
  if (fd.fn === 'mean') v = ys.reduce((a, b) => a + b, 0) / ys.length;
  else if (fd.fn === 'ratio') v = ys.reduce((a, y, i) => a + y / xs[i], 0) / ys.length;
  else if (fd.fn === 'slope0') v = proportionalFit(xs, ys).k;
  else if (fd.fn === 'intercept') v = linearFit(xs, ys).c;
  else v = linearFit(xs, ys).m;
  return Number.isFinite(v) ? { value: v, sample: !!src.sample, n: xs.length } : null;
}
// The problem as it is checked: a from-data answer takes the value computed from the learner's rows.
function effective(p, ctx) {
  const d = dataValue(p, ctx);
  if (!d) return p;
  return { ...p, check: undefined, answer: { ...p.answer, value: d.value }, solution: String(p.solution || '').replace(/\{value\}/g, sig3(d.value)) };
}
// Other features (the AI tutor) add buttons to a problem card's actions: each hook returns HTML for an instance.
export const ACTION_HOOKS = [];
// The boards a question belongs to (core/boards.js sets this), as HTML for the card's heading.
let TAGS = () => '';
export function setTagger(fn) { TAGS = fn; }
const hookHtml = inst => inst.mode === 'exam' ? '' : ACTION_HOOKS.map(f => { try { return f(inst) || ''; } catch (e) { return ''; } }).join('');
const HINT_WAIT = 60000;
// Button text with maths: drawn for the eye, and said in words for screen readers, which can't always
// read drawn maths inside a button.
const btnText = t => /\$/.test(t || '') ? `<span aria-hidden="true">${rich(t)}</span><span class="sr-only">${esc(speakable(t))}</span>` : rich(t);
const TYPE_LABEL = { equation: 'Equation', ray: 'Ray diagram', shells: 'Shell diagram', dots: 'Dot structure', label: 'Label the picture', fbd: 'Free-body diagram', numeric: 'Calculate', estimate: 'Estimate', choice: 'Choose', order: 'Put in order', spot: 'Spot the error', sketch: 'Sketch the graph', explain: 'Explain', vector: 'Draw the arrow' };

// A data table in a problem: { columns: [[name, unit], ...], rows: [[...], ...] }.
export function tableHtml(t) {
  if (!t) return '';
  const head = t.columns.map(c => `<th scope="col">${rich(Array.isArray(c) ? c[0] : c)}${Array.isArray(c) && c[1] ? ` <span class="small muted">(${esc(showUnit(c[1]))})</span>` : ''}</th>`).join('');
  return `<div class="pu-tablewrap"><table class="pu-ptable">${t.caption ? `<caption class="small muted">${esc(t.caption)}</caption>` : ''}<thead><tr>${head}</tr></thead><tbody>${evenDecimals(t.rows).map(r => `<tr>${r.map(v => `<td>${rich(String(v))}</td>`).join('')}</tr>`).join('')}</tbody></table></div>`;
}
function dataNote(inst) {
  const p = inst.problem;
  if (!(p.answer && p.answer.fromData)) return '';
  const d = dataValue(p, inst.ctx);
  if (!d) return '<p class="pu-datanote muted">Enter at least two rows of measurements in this week\'s investigation table first (Day 4, “Open this investigation in the data notebook”).</p>';
  return `<p class="pu-datanote muted">${d.sample ? 'You have not entered your own measurements yet, so this uses the sample results (in the investigation, under “Sample results”).' : `This uses your own measurements (${d.n} rows).`}</p>`;
}

// ---------- free-body diagrams: which forces act, which way, and how big ----------
// The learner turns each offered force on or off, picks its direction and steps its size (1–5); the diagram
// draws the arrows on the object as they go. Everything is a button, so it works from the keyboard.
const FBD_GLYPH = { up: '↑', down: '↓', left: '←', right: '→', 'up-left': '↖', 'up-right': '↗', 'down-left': '↙', 'down-right': '↘' };
const FBD_VEC = { up: [0, -1], down: [0, 1], left: [-1, 0], right: [1, 0], 'up-left': [-0.71, -0.71], 'up-right': [0.71, -0.71], 'down-left': [-0.71, 0.71], 'down-right': [0.71, 0.71] };
const fbdOffered = p => seededShuffle([...(p.forces || []), ...(p.distractors || [])], p.id + ':fbd');
const fbdDirs = p => p.dirs || ([...(p.forces || [])].some(f => f.dir.includes('-')) ? FBD_DIRS : FBD_DIRS.slice(0, 4));
const dirWord = d => d.replace('-', ' and ');
export const fbdWords = p => (p.forces || []).map(f => `${f.label.toLowerCase()} ${dirWord(f.dir)}`).join(', ') + ((p.sizes || []).length ? '; ' + p.sizes.map(([a, op, b]) => { const n = id => (p.forces.find(f => f.id === id) || {}).label.toLowerCase(); return `${n(a)} ${op === '=' ? 'equal to' : op === '>' ? 'bigger than' : 'smaller than'} ${n(b)}`; }).join(', ') : '');
// Wrap an arrow's label into short lines, so long names ("Friction of the road on the tyres") stay inside the drawing.
function fbdLines(s, max = 18) {
  const out = []; let line = '';
  for (const w of String(s).split(/\s+/)) { if (line && (line + ' ' + w).length > max) { out.push(line); line = w; } else line = line ? line + ' ' + w : w; }
  if (line) out.push(line);
  return out;
}
// The object is drawn as itself where there is a drawing of it (icons.js), inside a faint outline: the arrows start there.
const FBD_ICON = { book: 'book', car: 'car', lamp: 'lamp', sledge: 'sledge', girl: 'girl', skater: 'skater', rocket: 'rocket', box: 'box', skydiver: 'skydiver', crate: 'crate', bucket: 'bucket', ball: 'ball' };
function fbdSvg(p, state) {
  const label = p.object || 'object', icon = p.icon || FBD_ICON[label], size = icon ? iconSize(icon, 1) : null, tall = size && size[1] > 1.4, pulley = /pulley/i.test(label);
  const W = 340, H = 270, cx = 170, cy = 135, bw = pulley ? 104 : tall ? 58 : 76, bh = tall ? 92 : pulley ? 74 : 56, L = tall ? 10 : 11, LH = 13;
  const offered = [...(p.forces || []), ...(p.distractors || [])], used = {};
  const total = {}; for (const f of Object.values(state || {})) if (f && f.dir) total[f.dir] = (total[f.dir] || 0) + 1;
  const arrows = Object.entries(state || {}).filter(([, f]) => f && f.dir).map(([id, f], k) => {
    const name = (offered.find(o => o.id === id) || {}).label || id, [ux, uy] = FBD_VEC[f.dir], n = used[f.dir] = (used[f.dir] || 0) + 1;
    // Two forces the same way go side by side, a strand's force on its own strand ("the left strand"), with their names apart.
    const strand = pulley && uy < 0 && ux === 0 ? (/left/i.test(name) ? -1 : /right/i.test(name) ? 1 : 0) : 0, pair = strand || (total[f.dir] > 1 ? (n % 2 ? -1 : 1) * Math.ceil(n / 2) : 0);
    const side = pair * 14 * (uy === 0 ? (ux > 0 ? 1 : -1) : -uy);
    // Every arrow starts at the edge of the box and runs out by its size, so none crosses the object's name.
    const x1 = cx + ux * bw / 2 - uy * side, y1 = cy + uy * bh / 2 + ux * side, len = L * Math.max(1, Math.min(5, f.size || 3)) + 10;
    const x2 = x1 + ux * len, y2 = y1 + uy * len, lines = fbdLines(name, pair && ux === 0 ? 12 : 18);
    // Vertical arrows: the label sits beyond the tip, centred. Sideways arrows: above the shaft, from the box outwards.
    // Slanted arrows: beyond the tip, on the outer side.
    let lx, ly0, anchor, step;
    if (ux === 0 && pair) { lx = x2 + Math.sign(pair) * 9; anchor = pair < 0 ? 'end' : 'start'; step = 1; ly0 = Math.min(y1, y2) + 8; }
    else if (ux === 0) { lx = x2; anchor = 'middle'; step = uy < 0 ? -1 : 1; ly0 = uy < 0 ? y2 - 8 : y2 + 16; }
    else if (uy === 0) { lx = x1 + ux * 6; anchor = ux > 0 ? 'start' : 'end'; step = pair > 0 ? 1 : -1; ly0 = pair > 0 ? y1 + 17 : y1 - 8; }
    else { lx = x2 + ux * 6; anchor = ux > 0 ? 'start' : 'end'; step = uy < 0 ? -1 : 1; ly0 = uy < 0 ? y2 - 4 : y2 + 14; }
    const order = step < 0 ? [...lines].reverse() : lines;
    const tspans = order.map((s, i) => `<tspan x="${lx.toFixed(1)}" y="${(ly0 + step * i * LH).toFixed(1)}">${esc(s)}</tspan>`).join('');
    // The head is drawn as a triangle in the arrow's own colour (a shared marker would draw every head in one colour).
    const hx = x2 - ux * 9, hy = y2 - uy * 9, head = [[x2, y2], [hx - uy * 5, hy + ux * 5], [hx + uy * 5, hy - ux * 5]].map(q => q.map(v => v.toFixed(1)).join(',')).join(' ');
    return `<g class="pu-c${(k % 4) + 1}"><line x1="${x1.toFixed(1)}" y1="${y1.toFixed(1)}" x2="${hx.toFixed(1)}" y2="${hy.toFixed(1)}" stroke="currentColor" stroke-width="3"/><polygon points="${head}" fill="currentColor"/><text class="pu-fbd-lab" text-anchor="${anchor}" font-size="11" font-weight="700" fill="currentColor">${tspans}</text></g>`;
  }).join('');
  const up = Object.values(state || {}).filter(f => f && f.dir === 'up'), ropeEnd = up.length ? Math.max(12, cy - bh / 2 - (L * Math.max(...up.map(f => Math.min(5, f.size || 3))) + 10) - 40) : cy - bh / 2;
  const ropes = (pulley ? [cx - 14, cx + 14] : [cx]).map(x => `<line x1="${x}" y1="6" x2="${x}" y2="${ropeEnd}" stroke="currentColor" stroke-opacity=".45" stroke-width="2"/>`).join('');
  // On a floor the name goes above the drawing, so the object still stands on the floor; otherwise below it.
  const above = p.surface === 'floor', room = bh - 19, iw = icon ? Math.min(bw - 10, room / size[1]) : 0;
  const pic = pulley ? `<g class="pu-c1"><circle cx="${cx}" cy="${cy - bh / 2 + 17}" r="14" class="pu-stroke pu-c1 pu-fill-soft" stroke-width="2"/><circle cx="${cx}" cy="${cy - bh / 2 + 17}" r="3" class="pu-fill-solid pu-c1"/><line x1="${cx}" y1="${cy - bh / 2 + 20}" x2="${cx}" y2="${cy - 2}" class="pu-stroke pu-c1" stroke-width="2"/></g>${iconSvg('weight', cx, cy + bh / 2 - 17, 22)}` : icon ? iconSvg(icon, cx, above ? cy + bh / 2 - 1 : cy - bh / 2 + 3 + iw * size[1], iw) : '';
  const labelY = !pic ? cy + 4 : above ? cy - bh / 2 + 12 : cy + bh / 2 - 5;
  const floor = p.surface === 'floor' ? `<line x1="30" y1="${cy + bh / 2}" x2="${W - 30}" y2="${cy + bh / 2}" stroke="currentColor" stroke-opacity=".45" stroke-width="2"/>` : p.surface === 'rope' ? ropes : '';
  return `<svg class="pu-fbd-svg" viewBox="0 0 ${W} ${H}" width="${W}" height="${H}" role="img" aria-label="${esc(`Your free-body diagram of the ${label}: ${Object.entries(state || {}).filter(([, f]) => f && f.dir).map(([id, f]) => `${((offered.find(o => o.id === id) || {}).label || id).toLowerCase()} ${dirWord(f.dir)}, size ${f.size}`).join('; ') || 'no forces yet'}`)}">${floor}<rect x="${cx - bw / 2}" y="${cy - bh / 2}" width="${bw}" height="${bh}" rx="6" class="pu-fbd-obj${pic ? ' pic' : ''}"/>${pic}<text x="${cx}" y="${labelY}" text-anchor="middle" font-size="12" font-weight="700" class="pu-fbd-objlabel">${esc(label)}</text>${arrows}</svg>`;
}
function fbdHtml(inst) {
  const p = inst.problem, st = inst.fbd || {}, dirs = fbdDirs(p), dis = inst.solved ? ' disabled' : '';
  const rows = fbdOffered(p).map(f => {
    const s = st[f.id], on = !!s;
    const dirBtns = dirs.map(d => `<button type="button" class="pu-fbd-dir ${s && s.dir === d ? 'sel' : ''}" aria-pressed="${!!(s && s.dir === d)}" aria-label="${esc(f.label)} points ${esc(dirWord(d))}" data-pu-fbddir="${esc(f.id)}:${d}"${dis}>${FBD_GLYPH[d]}</button>`).join('');
    const size = `<span class="pu-fbd-size"><button type="button" aria-label="Make the ${esc(f.label.toLowerCase())} arrow shorter" data-pu-fbdsize="${esc(f.id)}:-1"${dis || (s && s.size <= 1 ? ' disabled' : '')}>−</button><span aria-live="polite">size ${s ? s.size : 3}</span><button type="button" aria-label="Make the ${esc(f.label.toLowerCase())} arrow longer" data-pu-fbdsize="${esc(f.id)}:1"${dis || (s && s.size >= 5 ? ' disabled' : '')}>+</button></span>`;
    return `<div class="pu-fbd-row ${on ? 'on' : ''}"><button type="button" class="pu-fbd-on" aria-pressed="${on}" data-pu-fbdon="${esc(f.id)}"${dis}>${on ? '✓' : '+'} ${esc(f.label)}</button>${on ? `<span class="pu-fbd-dirs" role="group" aria-label="Direction of the ${esc(f.label.toLowerCase())}">${dirBtns}</span>${size}` : ''}</div>`;
  }).join('');
  return `<div class="pu-fbd">${fbdSvg(p, st)}<div class="pu-fbd-list"><p class="small muted">Add each force that acts on the ${esc(p.object || 'object')}, then choose its direction and size. Leave out any that do not act.</p>${rows}</div></div>`;
}
function fbdAct(inst, t) {
  const st = inst.fbd || (inst.fbd = {});
  if (t.dataset.puFbdon !== undefined) { const id = t.dataset.puFbdon; if (st[id]) delete st[id]; else st[id] = { dir: null, size: 3 }; }
  else if (t.dataset.puFbddir !== undefined) { const [id, d] = t.dataset.puFbddir.split(':'); if (st[id]) st[id].dir = d; }
  else { const [id, k] = t.dataset.puFbdsize.split(':'); if (st[id]) st[id].size = Math.max(1, Math.min(5, st[id].size + Number(k))); }
  const sel = t.dataset.puFbdon !== undefined ? `[data-pu-fbdon="${t.dataset.puFbdon}"]` : t.dataset.puFbddir !== undefined ? `[data-pu-fbddir="${t.dataset.puFbddir}"]` : `[data-pu-fbdsize="${t.dataset.puFbdsize}"]`;
  refresh(inst);
  const again = document.querySelector(`[data-pu-prob="${CSS.escape(inst.iid)}"] ${sel}`); if (again) again.focus();
}

// ---------- drawing an arrow on a grid (vector problems) ----------
// grid: { min: [x, y], max: [x, y], step, unit, names: [right, left, up, down] }; origin: the arrow's tail;
// given: fixed arrows [{ from, to, label, c }]; answer: { x, y, tol } — the arrow's sideways and up-down parts.
const vecGrid = p => ({ min: [0, 0], max: [6, 4], step: 1, names: ['right', 'left', 'up', 'down'], ...(p.grid || {}) });
function vecSpec(p, tip) {
  const g = vecGrid(p), o = p.origin || [0, 0], items = [];
  for (let x = Math.ceil(g.min[0]); x <= g.max[0]; x += 1) items.push({ line: [[x, g.min[1]], [x, g.max[1]]], c: 1, w: 0.6, cls: 'grid' });
  for (let y = Math.ceil(g.min[1]); y <= g.max[1]; y += 1) items.push({ line: [[g.min[0], y], [g.max[0], y]], c: 1, w: 0.6, cls: 'grid' });
  for (const a of p.given || []) items.push({ arrow: [a.from, a.to], c: a.c || 2, label: a.label, at: a.at || 'mid', w: 2.6 });
  if (tip && (tip[0] !== o[0] || tip[1] !== o[1])) items.push({ arrow: [o, tip], c: 1, w: 3.4, label: p.arrowLabel || '', at: 'end' });
  items.push({ dot: o, c: 3, r: 4 });
  // 320 wide: on a phone the grid shows at about 0.9 of its size, so its labels stay readable.
  return { type: 'diagram', w: 320, h: Math.round(320 * (g.max[1] - g.min[1] + 0.8) / (g.max[0] - g.min[0] + 0.8)), view: [g.min[0] - 0.4, g.min[1] - 0.4, g.max[0] + 0.4, g.max[1] + 0.4], items, alt: p.alt || 'A grid for drawing an arrow' };
}
export function vecWords(p, v) {
  const g = vecGrid(p), o = p.origin || [0, 0], dx = Math.round((v[0] - o[0]) * 100) / 100, dy = Math.round((v[1] - o[1]) * 100) / 100, u = g.unit ? ' ' + g.unit : '';
  const part = (n, pos, neg) => n === 0 ? '' : `${Math.abs(n)}${u} ${n > 0 ? pos : neg}`;
  return [part(dx, g.names[0], g.names[1]), part(dy, g.names[2], g.names[3])].filter(Boolean).join(', ') || 'no arrow yet';
}
function vecHtml(inst) {
  const p = inst.problem, o = p.origin || [0, 0], tip = inst.vec || o;
  const spec = vecSpec(p, tip), svg = figureSvg(spec, {}, false);
  const F = frame(spec), hx = F.X(tip[0]), hy = F.Y(tip[1]);
  const handle = `<g class="pu-vec-handle" tabindex="${inst.solved ? -1 : 0}" role="button" aria-label="Arrow tip: ${esc(vecWords(p, tip))}. Drag it, or use the arrow keys to move it." data-pu-vechandle><circle class="pu-vec-ring pu-stroke pu-c1" cx="${hx.toFixed(1)}" cy="${hy.toFixed(1)}" r="11" stroke-width="2"/><circle class="pu-fill-solid pu-c1" cx="${hx.toFixed(1)}" cy="${hy.toFixed(1)}" r="6"/></g>`;
  return `<div class="pu-vec" data-pu-vec="${esc(inst.iid)}">${svg.replace('role="img"', 'role="group"').replace('</svg>', handle + '</svg>')}<p class="pu-vec-read" aria-live="polite">Your arrow: <strong>${esc(vecWords(p, tip))}</strong></p>${inst.solved ? '' : '<p class="small muted pu-vec-how">Drag the blue handle to draw your arrow from the green dot. With a keyboard: Tab to the handle, then use the arrow keys.</p>'}</div>`;
}

export const shapeSvg = id => `<svg viewBox="0 0 80 60" width="80" height="60" aria-hidden="true"><path d="M8 4 V52 H76" fill="none" stroke="currentColor" stroke-opacity=".35"/><path d="${SHAPES[id] || ''}" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round"/></svg>`;

// Labels for the deeper standard's extras: a Core week's Advanced tier, Day 3 problems that use the model,
// and Day 4 problems that practise the week's Toolkit skill.
const flagPills = q => `${q.tier === 'advanced' ? '<span class="pill pu-tier" title="CBSE Science Advanced level">Advanced tier</span>' : ''}${q.usesModel ? '<span class="pill" title="Answer it with the animation above">🔬 Uses the model</span>' : ''}${q.toolkit ? '<span class="pill" title="Practises this week\'s Toolkit skill">🧰 Toolkit</span>' : ''}`;

export function renderProblem(problem, opts = {}) {
  const mode = opts.mode || 'practice';
  const iid = (opts.iidPrefix || mode) + ':' + problem.id;
  const prev = INST.get(iid);
  const inst = prev && prev.problem === problem ? prev : {
    iid, problem, mode, ctx: opts.ctx || {}, attempts: 0, hints: 0, sinceHint: 0, lastHintAt: Date.now(), startedAt: Date.now(),
    solved: false, solutionViewed: false, eventId: null, selected: null, order: null, wrong: 0, ticked: [], explainOpen: false, text: '', history: []
  };
  if (problem.type === 'fbd' && !inst.fbd) inst.fbd = {};
  if (problem.type === 'order' && !inst.order) {
    const idx = problem.items.map((_, i) => i);
    let sh = seededShuffle(idx, problem.id);
    if (sh.every((v, i) => v === i)) sh = idx.slice().reverse();
    inst.order = sh;
  }
  INST.set(iid, inst);
  const exam = mode === 'exam';
  const head = `<div class="pu-prob-head"><span class="pill">${opts.number ? 'Q' + opts.number + ' · ' : ''}${esc(problem.type === 'equation' ? eqLabel(problem) : TYPE_LABEL[problem.type] || 'Problem')}</span>${problem.challenge ? '<span class="pill warn">Challenge · optional</span>' : ''}${flagPills(problem)}${problem.difficulty ? `<span class="pu-diff" title="Difficulty ${problem.difficulty} of 3">${'●'.repeat(problem.difficulty)}${'○'.repeat(3 - problem.difficulty)}</span>` : ''}${inst.solved ? '<span class="pill good">Solved</span>' : prevPill(problem, mode, inst.startedAt)}${TAGS(inst)}</div>`;
  const stem = `<div class="pu-prompt">${rich(problem.prompt)}</div>${problem.figure && problem.type !== 'label' ? figureHtml(problem.figure) : ''}${problem.table ? tableHtml(problem.table) : ''}${dataNote(inst)}`;
  return `<div class="pu-prob ${inst.solved ? 'is-solved' : ''}" data-pu-prob="${esc(iid)}" data-type="${esc(problem.type)}" data-number="${esc(opts.number || '')}">${head}${stem}${inputHtml(inst)}${exam ? '' : actionsHtml(inst)}<div class="pu-feedback" aria-live="polite"></div>${exam ? '' : `<ol class="pu-hints">${(problem.hints || []).slice(0, inst.hints).map(h => `<li>${rich(h)}</li>`).join('')}</ol><div class="pu-solution" ${inst.solved || inst.solutionViewed ? '' : 'hidden'}>${solutionHtml(effective(problem, inst.ctx))}</div><div class="pu-bridge"></div>`}</div>`;
}

function prevPill(problem, mode, before) {
  if (mode === 'exam' || mode === 'placement') return '';
  const ev = previously(problem, mode, before);
  if (!ev) return '';
  const d = new Date(ev.resolvedAt || ev.at);
  return `<span class="pill" title="Your earlier result counts towards mastery; trying again adds a new result.">Done ${d.toLocaleDateString(undefined, { day: 'numeric', month: 'short' })} · ${ev.score >= 1 ? 'first try' : ev.score >= 0.6 ? 'solved' : ev.score > 0 ? 'with solution' : 'not solved'}</span>`;
}

function inputHtml(inst) {
  const p = inst.problem, iid = esc(inst.iid);
  switch (p.type) {
    case 'numeric': case 'estimate':
      return `<div class="pu-input-row"><input class="pu-num" data-pu-input="${iid}" inputmode="decimal" autocomplete="off" placeholder="${p.type === 'estimate' ? p.answer && p.answer.unit === '' ? 'A rough number, e.g. 2000' : 'Rough value and unit, e.g. 2000 kg' : p.answer && p.answer.unit === '' ? 'A number, e.g. 0.95' : p.answer && p.answer.unit === '%' ? 'A percentage, e.g. 12%' : 'Number and unit, e.g. 36 m'}" aria-label="Your answer" value="${esc(inst.text)}">${p.answer && p.answer.unit ? `<span class="small muted">${p.answer.unit === '%' ? 'Give your answer as a percentage, with its % sign' : `Give your answer in ${esc(showUnit(p.answer.unit))} or another unit for the same quantity`}${p.type !== 'numeric' ? '' : p.answer.exact ? ', with every digit that the scale shows' : ', rounded to 2 or 3 significant figures'}.</span>` : ''}</div>`;
    case 'choice': {
      // Options appear in a fixed shuffled order per problem, so the right answer is not always first.
      const figs = p.options.some(o => o.figure), idx = p.options.map((_, i) => i);
      const order = p.keepOrder ? idx : seededShuffle(idx, p.id);
      return `<div class="pu-opts${figs ? ' pu-figopts' : ''}" role="group" aria-label="Options">${order.map(i => { const o = p.options[i]; return `<button type="button" class="pu-opt ${inst.selected === i ? 'sel' : ''}" aria-pressed="${inst.selected === i}" data-pu-opt="${i}">${o.figure ? figureHtml(o.figure) : ''}${btnText(o.text)}</button>`; }).join('')}</div>`;
    }
    case 'vector':
      return vecHtml(inst);
    case 'fbd':
      return fbdHtml(inst);
    case 'ray':
      return rayHtml(inst);
    case 'equation':
      return eqHtml(inst);
    case 'shells':
      return shellHtml(inst);
    case 'dots':
      return dotsHtml(inst);
    case 'label':
      return labelHtml(inst);
    case 'order':
      return `<ol class="pu-order">${inst.order.map((ix, pos) => `<li><span>${rich(p.items[ix])}</span><span class="pu-order-btns"><button type="button" class="pf-btn" data-pu-move="${pos}:-1" aria-label="Move up" ${pos === 0 ? 'disabled' : ''}>↑</button><button type="button" class="pf-btn" data-pu-move="${pos}:1" aria-label="Move down" ${pos === inst.order.length - 1 ? 'disabled' : ''}>↓</button></span></li>`).join('')}</ol>`;
    case 'spot':
      return `<div class="pu-lines">${p.lines.map((l, i) => `<button type="button" class="pu-line ${inst.selected === i ? 'sel' : ''}" aria-pressed="${inst.selected === i}" data-pu-line="${i}"><span class="pu-line-no">${i + 1}</span><span>${btnText(l)}</span></button>`).join('')}</div>`;
    case 'sketch':
      return `<div class="pu-shapes">${p.shapes.map(s => `<button type="button" class="pu-shape ${inst.selected === s ? 'sel' : ''}" aria-pressed="${inst.selected === s}" data-pu-shape="${esc(s)}">${shapeSvg(s)}<span>${esc(SHAPE_NAME[s] || s)}</span></button>`).join('')}</div>${p.axes ? `<p class="small muted">Axes: ${esc(p.axes)}</p>` : ''}`;
    case 'explain':
      return `<textarea class="pu-text" data-pu-text="${iid}" placeholder="Write your explanation in full sentences before comparing." aria-label="Your explanation">${esc(inst.text)}</textarea>${inst.explainOpen ? rubricHtml(inst) : ''}`;
    default: return '';
  }
}

function rubricHtml(inst) {
  const p = inst.problem;
  return `<div class="pu-rubric"><div class="callout green"><strong>Model answer</strong>${rich(p.model)}</div><p><strong>Tick each point your answer made clearly:</strong></p>${p.rubric.map((r, i) => `<label class="pu-tick"><input type="checkbox" data-pu-tick="${i}" ${inst.ticked.includes(i) ? 'checked' : ''} ${inst.solved ? 'disabled' : ''}> ${rich(r)}</label>`).join('')}${inst.solved ? '' : '<button type="button" class="btn sm" data-pu-selfmark>Score my answer</button>'}</div>`;
}

// The confidence control appears once there is an answer to check (U4).
function answered(inst) {
  const p = inst.problem;
  if (p.type === 'numeric' || p.type === 'estimate') return !!String(inst.text || '').trim();
  if (p.type === 'choice' || p.type === 'spot' || p.type === 'sketch') return inst.selected !== undefined && inst.selected !== null;
  if (p.type === 'vector') { const o = p.origin || [0, 0]; return !!inst.vec && (inst.vec[0] !== o[0] || inst.vec[1] !== o[1]); }
  if (p.type === 'fbd') return Object.values(inst.fbd || {}).some(f => f && f.dir);
  if (p.type === 'ray') return rayReady(inst);
  if (p.type === 'shells') return shellReady(inst);
  if (p.type === 'dots') return dotsReady(inst);
  if (p.type === 'label') return labelReady(inst);
  if (p.type === 'equation') return eqReady(inst);
  return true;
}

function actionsHtml(inst) {
  const p = inst.problem;
  if (inst.solved) return `<div class="pu-actions"><span class="small muted">${inst.mode === 'review' ? 'Review done.' : 'Solved. Try the next one.'}</span>${hookHtml(inst)}</div>`;
  if (p.type === 'explain') {
    return `<div class="pu-actions">${inst.explainOpen ? '' : `<button type="button" class="btn sm" data-pu-compare>Compare with the model answer</button><span class="small muted">The model answer opens only after you have written at least two sentences.</span>`}${hintBtn(inst)}${hookHtml(inst)}</div>`;
  }
  const ready = answered(inst);
  return `<div class="pu-actions"><div class="pu-confseg${ready ? '' : ' pu-wait'}" role="group" aria-label="Check your answer and say how sure you are"><span class="pu-sure"><span class="pu-sure-long">Check · how sure?</span><span class="pu-sure-short">How sure?</span></span><button type="button" class="pu-seg" data-pu-check="sure">Sure</button><button type="button" class="pu-seg" data-pu-check="unsure">Unsure</button><button type="button" class="pu-seg" data-pu-check="guess">Guessing</button></div>${ready ? '' : `<span class="small muted pu-typefirst">${p.type === 'ray' ? 'Turn both rays and place the image, then check it.' : p.type === 'label' ? p.ask === 'wrong' ? 'Mark the wrong labels, then check.' : 'Give every number a name, then check.' : p.type === 'equation' && p.ask === 'balance' ? 'Set the number in front of each formula, then check it.' : 'Type or choose an answer, then check it.'}</span>`}${hintBtn(inst)}${inst.wrong >= 2 && !inst.solutionViewed ? '<button type="button" class="btn sm outline" data-pu-stuck>I\'m stuck: show the solution</button>' : ''}${hookHtml(inst)}</div>`;
}

function hintState(inst) {
  const total = (inst.problem.hints || []).length;
  if (!total || inst.hints >= total) return { show: false };
  const waitLeft = Math.max(0, HINT_WAIT - (Date.now() - inst.lastHintAt));
  const unlocked = inst.sinceHint >= 1 || waitLeft === 0;
  return { show: true, n: inst.hints + 1, total, unlocked, wait: Math.ceil(waitLeft / 1000) };
}
function hintBtn(inst) {
  const h = hintState(inst);
  if (!h.show || inst.mode === 'exam') return '';
  const last = h.n === h.total;
  return `<button type="button" class="btn sm outline pu-hint-btn" data-pu-hint ${h.unlocked ? '' : 'disabled'}>💡 ${last ? 'Full solution' : 'Hint'} ${h.n} of ${h.total}${h.unlocked ? '' : ` <span class="small">(try once more or wait ${h.wait}s)</span>`}</button>`;
}

// Plain-text answer facts for teacher-only use (the AI tutor's private notes).
export function answerFacts(p) {
  if (p.type === 'numeric' || p.type === 'estimate') return `${fmt(expectedValue(p))} ${showUnit(p.answer && p.answer.unit)}`.trim();
  if (p.type === 'choice') return 'Correct option: ' + ((p.options.find(o => o.correct) || {}).text || '');
  if (p.type === 'order') return 'Correct order: ' + p.items.join(' → ');
  if (p.type === 'spot') return `Faulty line: ${p.wrong + 1} (${p.lines[p.wrong]})`;
  if (p.type === 'sketch') return 'Correct shape: ' + (SHAPE_NAME[p.answer] || p.answer);
  if (p.type === 'explain') return 'Model answer: ' + p.model;
  if (p.type === 'vector') { const o = p.origin || [0, 0]; return 'Correct arrow: ' + vecWords(p, [o[0] + p.answer.x, o[1] + p.answer.y]); }
  if (p.type === 'fbd') return 'Forces: ' + fbdWords(p);
  if (p.type === 'ray') return 'Ray diagram: ' + rayWords(p);
  if (p.type === 'shells') return 'Electrons in the shells: ' + shellAnswerWords(p);
  if (p.type === 'dots') return 'Dot structure: ' + dotsAnswerWords(p);
  if (p.type === 'label') return 'Labels: ' + labelAnswerWords(p);
  if (p.type === 'equation') return 'Correct answer: ' + eqWords(p);
  return '';
}

// Precision policy (C6): show the answer to 3 significant figures, with the rounding step when it matters.
function sfShow(v, k) {
  if (!Number.isFinite(v)) return String(v);
  const r = Number(v.toPrecision(k)), a = Math.abs(r);
  if (a !== 0 && (a >= 1e5 || a < 1e-3)) { const [m, e] = r.toExponential().split('e'); return `${m} × 10^${Number(e)}`; }
  return String(r);
}
function numericAnswerHtml(p) {
  const v = expectedValue(p), unit = esc(showUnit(p.answer && p.answer.unit));
  const digits = Number.isFinite(v) ? String(Number(Math.abs(v).toPrecision(12))).replace(/e.*$/, '').replace('.', '').replace(/^0+/, '').replace(/0+$/, '').length : 0;
  const more = Number.isFinite(v) && Number(v.toPrecision(6)) !== v ? '…' : '';
  const note = digits > 3 ? ` <span class="small muted">(${esc(sfShow(v, 6))}${more} rounded to 3 significant figures; answers to 2 or 3 significant figures are marked right)</span>` : '';
  return `<p><strong>Answer:</strong> ${esc(sfShow(v, 3))} ${unit}${note}</p>`;
}

function solutionHtml(p) {
  let ans = '';
  if (p.type === 'numeric') ans = numericAnswerHtml(p);
  if (p.type === 'estimate') ans = `<p><strong>Answer:</strong> ${esc(fmt(expectedValue(p)))} ${esc(showUnit(p.answer && p.answer.unit))}</p>`;
  if (p.type === 'choice') ans = `<p><strong>Answer:</strong> ${rich((p.options.find(o => o.correct) || {}).text)}</p>`;
  if (p.type === 'order') ans = `<p><strong>Correct order:</strong></p><ol>${p.items.map(i => `<li>${rich(i)}</li>`).join('')}</ol>`;
  if (p.type === 'spot') ans = `<p><strong>Faulty line:</strong> ${p.wrong + 1}. ${rich(p.feedback || '')}</p>`;
  if (p.type === 'sketch') ans = `<p><strong>Shape:</strong> ${esc(SHAPE_NAME[p.answer] || p.answer)}</p>`;
  if (p.type === 'vector') { const o = p.origin || [0, 0]; ans = `<p><strong>Answer:</strong> an arrow ${esc(vecWords(p, [o[0] + p.answer.x, o[1] + p.answer.y]))}</p>`; }
  if (p.type === 'fbd') ans = `<div class="pu-fbd-answer">${fbdSvg(p, Object.fromEntries(p.forces.map(f => [f.id, { dir: f.dir, size: f.size || 3 }])))}</div><p><strong>Forces:</strong> ${esc(fbdWords(p))}</p>`;
  if (p.type === 'equation') ans = `<p><strong>Answer:</strong> ${esc(eqWords(p))}</p>${eqSolution(p)}`;
  if (p.type === 'dots') ans = `${dotsSolution(p)}<p><strong>Answer:</strong> ${esc(dotsAnswerWords(p))}</p>`;
  if (p.type === 'label') ans = `${labelSolution(p)}<p><strong>Answer:</strong> ${esc(labelAnswerWords(p))}</p>`;
  if (p.type === 'shells') ans = `${shellSolution(p)}<p><strong>Answer:</strong> ${esc(shellAnswerWords(p))}</p>`;
  if (p.type === 'ray') ans = `${raySolution(p)}<p><strong>Answer:</strong> ${esc(rayWords(p))}</p>`;
  if (p.type === 'explain') return `<div class="callout green"><strong>Model answer</strong>${rich(p.model)}</div>`;
  return `<div class="callout green"><strong>Worked solution</strong>${ans}${p.solution ? `<div>${rich(p.solution)}</div>` : ''}</div>`;
}

// ---------- recording ----------
function logEvent(inst, fields) {
  const p = inst.problem;
  const ev = { id: 'a' + Date.now().toString(36) + Math.random().toString(36).slice(2, 6), pid: p.id, topic: p.topic || null, mode: inst.mode, at: Date.now(), packId: inst.ctx.packId || null, outcome: p.outcome || null, ...fields };
  store.update(d => d.attempts.push(ev));
  setTimeout(() => document.dispatchEvent(new CustomEvent('pu:attempt', { detail: { pid: ev.pid, mode: ev.mode } })), 0);
  return ev;
}
function findEvent(id) { return store.get().attempts.find(a => a.id === id); }

function resolve(inst, { correct, solutionViewed, selfScore }) {
  const score = attemptScore({ correct, attemptNo: inst.attempts, hints: inst.hints, solutionViewed, selfScore });
  const ev = inst.eventId && findEvent(inst.eventId);
  if (ev) { ev.score = score; ev.resolvedAt = Date.now(); ev.hints = inst.hints; ev.solutionViewed = !!solutionViewed; store.save(); }
  else inst.eventId = logEvent(inst, { correct, score, attemptNo: inst.attempts, hints: inst.hints, solutionViewed: !!solutionViewed }).id;
  if (inst.mode === 'review') store.update(d => { d.reviewQueue = scheduleReview(d.reviewQueue, inst.problem.id, { correct: score >= 0.6, review: true }); });
  else if (['practice', 'exit', 'bridge'].includes(inst.mode) && score === 1) store.update(d => { d.reviewQueue = scheduleReview(d.reviewQueue, inst.problem.id, { correct: true, firstTime: true }); });
  document.dispatchEvent(new CustomEvent('pu:resolved', { detail: { iid: inst.iid, problem: inst.problem, score, mode: inst.mode } }));
}

function refresh(inst, feedback, kind) {
  const el = document.querySelector(`[data-pu-prob="${CSS.escape(inst.iid)}"]`);
  if (!el) return;
  const wrap = document.createElement('div');
  wrap.innerHTML = renderProblem(inst.problem, { mode: inst.mode, ctx: inst.ctx, iidPrefix: inst.iid.split(':')[0], number: el.dataset.number });
  const neu = wrap.firstElementChild;
  el.replaceWith(neu);
  if (feedback) { const f = neu.querySelector('.pu-feedback'); f.innerHTML = feedback; f.className = 'pu-feedback ' + (kind || ''); if (kind === 'good' || kind === 'bad') neu.classList.add('ll-' + kind); }
}

export function responseOf(inst) {
  const p = inst.problem;
  if (p.type === 'numeric' || p.type === 'estimate') return inst.text;
  if (p.type === 'order') return inst.order;
  if (p.type === 'explain') return inst.ticked;
  if (p.type === 'vector') { const o = p.origin || [0, 0], v = inst.vec || o; return [v[0] - o[0], v[1] - o[1]]; }
  if (p.type === 'fbd') return JSON.parse(JSON.stringify(inst.fbd || {}));
  if (p.type === 'ray') return rayResponse(inst);
  if (p.type === 'shells') return [...shellState(inst)];
  if (p.type === 'dots') return JSON.parse(JSON.stringify(dotsState(inst)));
  if (p.type === 'label') return labelResponse(inst);
  if (p.type === 'equation') return eqResponse(inst);
  return inst.selected;
}
export const instance = iid => INST.get(iid);
export function resetInstances(prefix) { for (const k of [...INST.keys()]) if (k.startsWith(prefix)) INST.delete(k); }
function previously(problem, mode, before) {
  const ev = store.get().attempts.filter(a => a.pid === problem.id && a.at < before && typeof a.score === 'number' && (mode === 'review' || a.mode === mode)).sort((a, b) => b.at - a.at)[0];
  return ev ? ev : null;
}

function doCheck(inst, confidence) {
  const p = inst.problem;
  const resp = responseOf(inst);
  if (p.answer && p.answer.fromData && !dataValue(p, inst.ctx)) { refresh(inst, 'Enter your measurements in the investigation table first, then check.', 'warn'); return; }
  const res = check(effective(p, inst.ctx), resp);
  if (res.status === 'format') { refresh(inst, esc(res.feedback), 'warn'); return; }
  inst.attempts++; inst.sinceHint++; if (res.marks) inst.marks = res.marks;
  (inst.history || (inst.history = [])).push({ response: shortResp(p, resp), status: res.status, correct: !!res.correct, feedback: String(res.feedback || ''), confidence });
  const flagged = confidence === 'sure' && !res.correct && !['nounit', 'unit'].includes(res.status);
  if (!inst.eventId) {
    const ev = logEvent(inst, { correct: res.correct, attemptNo: 1, confidence, status: res.status, response: shortResp(p, resp), misconception: res.misconception || null, sureWrong: flagged, score: res.correct ? undefined : 0 });
    inst.eventId = ev.id;
  } else {
    const ev = findEvent(inst.eventId);
    if (ev) { ev.tries = inst.attempts; ev.lastStatus = res.status; if (res.misconception) ev.misconception = res.misconception; store.save(); }
  }
  if (res.correct) { inst.solved = true; resolve(inst, { correct: true }); refresh(inst, `✅ ${rich(res.feedback)}`, 'good'); return; }
  inst.wrong++;
  let fb = esc(res.feedback);
  if (flagged) fb += ' <span class="pill warn">You were sure: worth a closer look</span>';
  refresh(inst, '❌ ' + fb, 'bad');
  if (inst.wrong >= 2) document.dispatchEvent(new CustomEvent('pu:struggling', { detail: { iid: inst.iid, problem: p } }));
}
function shortResp(p, r) { if (p.type === 'equation') return eqShort(p, r); if (p.type === 'choice') return 'option ' + r; if (p.type === 'ray') return r && r.img ? `image ${r.img.map(v => Math.round(v * 10) / 10).join(', ')}` : ''; if (p.type === 'fbd') return Object.entries(r || {}).filter(([, f]) => f && f.dir).map(([id, f]) => `${id} ${f.dir} ${f.size}`).join(', '); if (Array.isArray(r)) return r.join(','); return String(r ?? '').slice(0, 60); }

// ---------- events ----------
document.addEventListener('click', e => {
  const card = e.target.closest && e.target.closest('[data-pu-prob]');
  if (!card) return;
  const inst = INST.get(card.dataset.puProb);
  if (!inst) return;
  const t = e.target.closest('button,input');
  if (!t) return;
  if (t.dataset.puOpt !== undefined) { if (inst.solved) return; inst.selected = Number(t.dataset.puOpt); refresh(inst); return; }
  if (t.dataset.puLine !== undefined) { if (inst.solved) return; inst.selected = Number(t.dataset.puLine); refresh(inst); return; }
  if (t.dataset.puShape !== undefined) { if (inst.solved) return; inst.selected = t.dataset.puShape; refresh(inst); return; }
  if (t.dataset.puFbdon !== undefined || t.dataset.puFbddir !== undefined || t.dataset.puFbdsize !== undefined) { if (inst.solved) return; fbdAct(inst, t); return; }
  if (t.dataset.puMove) { const [pos, dir] = t.dataset.puMove.split(':').map(Number); const o = inst.order, q = pos + dir; if (q < 0 || q >= o.length) return; [o[pos], o[q]] = [o[q], o[pos]]; refresh(inst); return; }
  if (t.dataset.puCheck) { doCheck(inst, t.dataset.puCheck); return; }
  if (t.hasAttribute('data-pu-hint')) {
    const h = hintState(inst); if (!h.show || !h.unlocked) return;
    inst.hints++; inst.sinceHint = 0; inst.lastHintAt = Date.now();
    if (inst.hints === (inst.problem.hints || []).length) { inst.solutionViewed = true; if (!inst.solved) { inst.solved = true; resolve(inst, { correct: false, solutionViewed: true }); } }
    refresh(inst); return;
  }
  if (t.hasAttribute('data-pu-stuck')) { inst.solutionViewed = true; inst.solved = true; resolve(inst, { correct: false, solutionViewed: true }); refresh(inst, 'Here is the full solution. Read it, then try a similar problem without looking.', 'warn'); return; }
  if (t.hasAttribute('data-pu-compare')) {
    const words = inst.text.trim().split(/\s+/).filter(Boolean).length;
    if (words < 12 || !/[.!?]/.test(inst.text)) { refresh(inst, 'Write at least two full sentences (about 12 words or more) before comparing.', 'warn'); return; }
    inst.explainOpen = true; inst.attempts = 1; refresh(inst); return;
  }
  if (t.dataset.puTick !== undefined) { const i = Number(t.dataset.puTick); inst.ticked = t.checked ? [...new Set([...inst.ticked, i])] : inst.ticked.filter(x => x !== i); return; }
  if (t.hasAttribute('data-pu-selfmark')) {
    const res = check(inst.problem, inst.ticked);
    inst.solved = true;
    logEvent(inst, { correct: res.correct, attemptNo: 1, selfMarked: true, response: inst.text.slice(0, 400) });
    const ev = store.get().attempts[store.get().attempts.length - 1]; inst.eventId = ev.id;
    resolve(inst, { correct: res.correct, selfScore: res.score });
    refresh(inst, esc(res.feedback) + (res.score < 1 ? ' Rewrite the missing points in your notebook in your own words.' : ' Excellent.'), res.correct ? 'good' : 'warn');
  }
});
document.addEventListener('input', e => {
  const t = e.target;
  if (!t || !t.dataset) return;
  const iid = t.dataset.puInput || t.dataset.puText;
  if (!iid) return;
  const inst = INST.get(iid);
  if (inst) {
    inst.text = t.value;
    const card = t.closest('[data-pu-prob]');
    const seg = card && card.querySelector('.pu-confseg');
    if (seg) { const ready = answered(inst); seg.classList.toggle('pu-wait', !ready); const tip = card.querySelector('.pu-typefirst'); if (tip) tip.hidden = ready; }
  }
});
document.addEventListener('keydown', e => {
  if (e.key !== 'Enter' || !e.target.dataset || !e.target.dataset.puInput) return;
  const inst = INST.get(e.target.dataset.puInput); if (inst && !inst.solved) { e.preventDefault(); doCheck(inst, 'unsure'); }
});
mountRays(INST, inst => refresh(inst));
mountShells(INST, inst => refresh(inst));
mountDots(INST, inst => refresh(inst));
mountLabels(INST, inst => refresh(inst));
mountEquations(INST, inst => refresh(inst));
// ---------- vector problems: drag the arrow tip, or move it with the arrow keys ----------
function vecSet(inst, tip) {
  const g = vecGrid(inst.problem), st = g.step || 1, snap = v => Math.round(v / st) * st;
  const x = Math.min(g.max[0], Math.max(g.min[0], snap(tip[0]))), y = Math.min(g.max[1], Math.max(g.min[1], snap(tip[1])));
  const prev = inst.vec || [];
  if (prev[0] === x && prev[1] === y) return false;
  inst.vec = [Math.round(x * 1000) / 1000, Math.round(y * 1000) / 1000];
  return true;
}
function vecFromPointer(inst, box, ev) {
  const svg = box.querySelector('svg'); if (!svg) return;
  const spec = vecSpec(inst.problem, inst.vec), F = frame(spec), r = svg.getBoundingClientRect(), vb = svg.viewBox.baseVal;
  const px = vb.x + (ev.clientX - r.left) * vb.width / r.width, py = vb.y + (ev.clientY - r.top) * vb.height / r.height;
  const sx = F.X(1) - F.X(0), sy = F.Y(1) - F.Y(0);
  if (vecSet(inst, [(px - F.X(0)) / sx, (py - F.Y(0)) / sy])) box.innerHTML = vecHtml(inst).replace(/^<div[^>]*>|<\/div>$/g, '');
}
let vecDrag = null;
document.addEventListener('pointerdown', e => {
  const box = e.target.closest && e.target.closest('[data-pu-vec]'); if (!box) return;
  const inst = INST.get(box.dataset.puVec); if (!inst || inst.solved) return;
  vecDrag = { box, inst }; try { box.setPointerCapture(e.pointerId); } catch (x) { /* not supported */ }
  e.preventDefault(); vecFromPointer(inst, box, e);
});
document.addEventListener('pointermove', e => { if (vecDrag) vecFromPointer(vecDrag.inst, vecDrag.box, e); });
const vecEnd = () => { if (!vecDrag) return; const { inst } = vecDrag; vecDrag = null; refresh(inst); };
document.addEventListener('pointerup', vecEnd); document.addEventListener('pointercancel', vecEnd);
document.addEventListener('keydown', e => {
  const h = e.target.closest && e.target.closest('[data-pu-vechandle]'); if (!h) return;
  const box = h.closest('[data-pu-vec]'), inst = box && INST.get(box.dataset.puVec); if (!inst || inst.solved) return;
  const d = { ArrowLeft: [-1, 0], ArrowRight: [1, 0], ArrowUp: [0, 1], ArrowDown: [0, -1] }[e.key]; if (!d) return;
  e.preventDefault();
  const st = vecGrid(inst.problem).step || 1, cur = inst.vec || inst.problem.origin || [0, 0];
  if (vecSet(inst, [cur[0] + d[0] * st, cur[1] + d[1] * st])) {
    refresh(inst);
    const again = document.querySelector(`[data-pu-vec="${CSS.escape(inst.iid)}"] [data-pu-vechandle]`); if (again) again.focus();
  }
});

// Update hint countdowns once a second.
setInterval(() => {
  document.querySelectorAll('.pu-hint-btn[disabled]').forEach(b => {
    const card = b.closest('[data-pu-prob]'); const inst = card && INST.get(card.dataset.puProb); if (!inst) return;
    const tmp = document.createElement('div'); tmp.innerHTML = hintBtn(inst); const nb = tmp.firstElementChild;
    if (nb) b.replaceWith(nb);
  });
}, 1000);

// A multi-part problem: one context (words, figure or table), then its parts as ordinary problem cards.
function multiHtml(p, opts, n) {
  return `<div class="pu-multi" data-pu-multi="${esc(p.id)}"><div class="pu-prob-head"><span class="pill">Q${n} · ${p.parts.length} parts</span>${p.challenge ? '<span class="pill warn">Challenge · optional</span>' : ''}${flagPills(p)}</div><div class="pu-prompt">${rich(p.prompt)}</div>${p.figure ? figureHtml(p.figure) : ''}${p.table ? tableHtml(p.table) : ''}${p.parts.map((q, i) => renderProblem(q, { ...opts, number: n + 'abcdef'[i] })).join('')}</div>`;
}
// Every answerable problem in a list (the parts of a multi-part problem count one by one).
export function problemList(problems, opts = {}) {
  let n = opts.start || 0;
  return `<div class="pu-problems">${problems.map(p => p.type === 'multi' ? multiHtml(p, opts, ++n) : renderProblem(p, { ...opts, number: ++n })).join('')}</div>`;
}
export function grade(inst) { return check(inst.problem, responseOf(inst)); }
export function logExamAnswer(inst, res, examId) {
  return logEvent(inst, { correct: res.correct, attemptNo: 1, hints: 0, score: res.correct ? 1 : 0, examId, response: shortResp(inst.problem, responseOf(inst)) });
}
export function toastSolved(msg) { toast(msg); }
