// Content validator: schema + meaning checks for week packs, the prerequisite graph, placement bank and lab data.
// Usage: node tools/validate.mjs   (exit code 1 on any error)
import { MOLS, checkDots, dotsAnswer, dotsPlaced, dotsTotal } from '../src/app/engine/lewis.js';
import { checkLabels, labelAnswer, wrongPins } from '../src/app/engine/labels.js';
import { checkShells, electronsOf, fillShells, shellAnswer, shellCount } from '../src/app/engine/shells.js';
import { checkRay, rayAnswer, rayImage, rayLines } from '../src/app/engine/raydiag.js';
import { balance, checkEquation, parseFormula } from '../src/app/engine/equation.js';
import { EQUATIONS } from '../src/late/eqdata.js';
import { ICONS } from '../src/app/engine/icons.js';
import { fileURLToPath } from 'node:url';
import fs from 'node:fs';
import path from 'node:path';
import { orderProblems } from '../src/app/engine/boardpath.js';
import { readPlace } from '../src/app/engine/syllabus.js';
import { subjectOf, gradeOf } from '../src/app/core/subjects.js';
import Ajv from 'ajv';
import { tryEvaluate } from '../src/app/engine/expr.js';
import { parseUnit } from '../src/app/engine/units.js';
import { SHAPES } from '../src/app/engine/shapes.js';
import { OUTPUTS } from '../src/app/engine/predict.js';
import { linearFit, proportionalFit } from '../src/app/engine/fit.js';

const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const J = p => JSON.parse(fs.readFileSync(path.join(ROOT, p), 'utf8'));
const has = p => fs.existsSync(path.join(ROOT, p));
const errors = [], warnings = [];
const err = (where, msg) => errors.push(`${where}: ${msg}`);
const warn = (where, msg) => warnings.push(`${where}: ${msg}`);

// The grades (with physics), and the other subjects' years, such as chem-g9.
const school = J('content/legacy/SCHOOL_YEARS.json'), years = [...school, ...J('content/legacy/SUBJECT_YEARS.json')];
const simControls = J('content/legacy/SIM_CONTROLS.json');
const weekSim = J('content/legacy/WEEK_SIM.json');
const toolkitSeen = [];
const toolkitSkills = has('content/toolkit.json') ? J('content/toolkit.json').skills.map(s => s.name) : [];
const orders = Object.fromEntries((has('content/years') ? fs.readdirSync(path.join(ROOT, 'content/years')) : []).filter(f => f.endsWith('-order.json')).map(f => { const o = J('content/years/' + f); return [o.year, o]; }));
const paths = Object.fromEntries((has('content/years') ? fs.readdirSync(path.join(ROOT, 'content/years')) : []).filter(f => f.endsWith('-paths.json')).map(f => { const o = J('content/years/' + f); return [o.year, o]; }));
// Where a week sits in a year's outline: units of any length, plus the lessons for higher classes (numbered above 100, and marked "extra").
// Has every lesson of this week's unit been written? (Only a trial has units that are not.)
function unitWritten(order, w) {
  const u = order.units.find(u => u.from <= w && w <= u.to), dir = `content/weeks/${order.year}/`;
  return order.slots.filter(s => s.week >= u.from && s.week <= u.to && s.track !== 'open').every(s => has(`${dir}w${String(s.week).padStart(2, '0')}.json`));
}
function weekAt(y, w) {
  const x = (y.extras || []).find(e => e.week === w);
  if (x) return { title: x.title, unit: x.unit, extra: true };
  // A lesson written for ICSE and IGCSE (content/years/<year>-paths.json): X1 is week 201.
  const a = ((paths[y.id] || {}).additional || []).find(e => e.week === w);
  if (a) return { title: a.title, unit: a.theme, extra: false, slot: { ...a, track: 'additional' } };
  let n = w;
  for (const u of y.units) { if (n <= u.weeks.length) return { title: u.weeks[n - 1], unit: u.title, extra: false, slot: (y.slots || []).find(s => s.week === w) || null }; n -= u.weeks.length; }
  return null;
}
function unitSetWeek(order, w) {
  const u = order.units.find(u => u.from <= w && w <= u.to);
  const ws = order.slots.filter(s => s.week >= u.from && s.week <= u.to && !['toolkit', 'open'].includes(s.track)).map(s => s.week);
  return ws.length ? Math.max(...ws) : null;
}
const graph = has('content/graph.json') ? J('content/graph.json') : null;
const nodeIds = new Set(graph ? graph.nodes.map(n => n.id) : []);

// ---------- graph ----------
if (graph) {
  const seen = new Set();
  for (const n of graph.nodes) { if (seen.has(n.id)) err('graph', 'duplicate node ' + n.id); seen.add(n.id); }
  for (const [a, b] of graph.edges) {
    if (!nodeIds.has(a)) err('graph', `edge from unknown node ${a}`);
    if (!nodeIds.has(b)) err('graph', `edge to unknown node ${b}`);
  }
  // cycle check (Kahn)
  const indeg = Object.fromEntries([...nodeIds].map(id => [id, 0])), out = {};
  for (const [a, b] of graph.edges) { indeg[b] = (indeg[b] || 0) + 1; (out[a] = out[a] || []).push(b); }
  const q = Object.keys(indeg).filter(k => indeg[k] === 0); let count = 0;
  while (q.length) { const k = q.shift(); count++; for (const m of out[k] || []) if (--indeg[m] === 0) q.push(m); }
  if (count !== nodeIds.size) err('graph', 'the prerequisite map contains a loop');
}

// ---------- figures ----------
const ITEM_KINDS = ['line', 'curve', 'points', 'area', 'arrow', 'dot', 'text', 'box', 'circle', 'arc', 'rise', 'icon', 'gear', 'coil', 'swatch', 'ellipse', 'blob', 'pin', 'lead'];
// Text in and around figures is drawn as it stands, so TeX between dollar signs would show up raw.
const rawTex = (where, ...texts) => { for (const t of texts) if (/\$/.test(String(t ?? ''))) err(where, `TeX does not work in a figure or its sliders: "${String(t).slice(0, 60)}"`); };
function checkFigure(where, f, params = {}) {
  if (!f) return;
  rawTex(where, f.caption, f.alt, ...(f.items || []).flatMap(it => [it.text, it.label, it.run, it.riseLabel]));
  if (f.type === 'plot' && !(f.x && f.y && f.x.max > f.x.min && f.y.max > f.y.min)) err(where, 'a plot needs x and y axes with max above min');
  if (f.type === 'diagram' && !(Array.isArray(f.view) && f.view[2] > f.view[0] && f.view[3] > f.view[1])) err(where, 'a diagram needs a view [xmin, ymin, xmax, ymax]');
  for (const it of f.items || []) {
    if (!ITEM_KINDS.some(k => k in it)) err(where, 'figure item of unknown kind: ' + JSON.stringify(it).slice(0, 60));
    (function walk(x) { if (typeof x === 'string' && x.startsWith('=')) { if (tryEvaluate(x.slice(1), params) === null) err(where, `figure expression "${x}" does not evaluate`); } else if (Array.isArray(x)) x.forEach(walk); })(Object.values(it));
    if (it.icon && !ICONS[it.icon]) err(where, `there is no drawing called "${it.icon}" (src/app/engine/icons.js)`);
    if (it.curve && tryEvaluate(it.curve, { ...params, x: (f.x ? (f.x.min + f.x.max) / 2 : 1) }) === null) err(where, `curve "${it.curve}" does not evaluate`);
  }
}
const sampleValue = (fd, rows) => {
  const xs = [], ys = [];
  for (const r of rows) { const x = parseFloat(r[fd.x ?? 0]), y = parseFloat(r[fd.y ?? 1]); if (Number.isFinite(x) && Number.isFinite(y)) { xs.push(x); ys.push(y); } }
  if (xs.length < 2) return null;
  if (fd.fn === 'mean') return ys.reduce((a, b) => a + b, 0) / ys.length;
  if (fd.fn === 'ratio') return ys.reduce((a, y, i) => a + y / xs[i], 0) / ys.length;
  if (fd.fn === 'slope0') return proportionalFit(xs, ys).k;
  if (fd.fn === 'intercept') return linearFit(xs, ys).c;
  return linearFit(xs, ys).m;
};

// ---------- problems (shared by packs and placement) ----------
function checkProblem(where, p, outcomes, pk) {
  if (p.type === 'multi') {
    p.parts.forEach((q, i) => { if (q.id !== p.id + 'abcd'[i]) err(where, `part ${i + 1} should have id ${p.id + 'abcd'[i]}`); checkProblem(`${where} ${q.id}`, q, outcomes, pk); });
    checkFigure(where, p.figure);
    return;
  }
  checkFigure(where, p.figure);
  for (const o of p.options || []) checkFigure(where, o.figure);
  if (p.topic && graph && !nodeIds.has(p.topic)) err(where, `unknown topic "${p.topic}"`);
  if (outcomes && !outcomes.includes(p.outcome)) err(where, `unknown outcome "${p.outcome}"`);
  if (p.type === 'numeric' && p.answer.fromData) {
    const fd = p.answer.fromData, rows = pk && pk.investigation && pk.investigation.sample;
    if (!['mean', 'ratio', 'slope', 'slope0', 'intercept'].includes(fd.fn)) err(where, `fromData fn "${fd.fn}" is not one of mean, ratio, slope, slope0, intercept`);
    if (!rows) err(where, 'a fromData answer needs investigation.sample rows');
    else { const v = sampleValue(fd, rows); if (v === null || Math.abs(v - p.answer.value) > Math.max(Math.abs(v) * 0.01, 1e-9)) err(where, `answer ${p.answer.value} should be the sample data's value ${v}`); }
  }
  if (p.type === 'vector') {
    const g = p.grid, o = p.origin || [0, 0], tx = o[0] + p.answer.x, ty = o[1] + p.answer.y;
    if (tx < g.min[0] || tx > g.max[0] || ty < g.min[1] || ty > g.max[1]) err(where, 'the correct arrow tip lies outside the grid');
  }
  if (p.type === 'numeric' && !(p.answer.fromData && !p.check)) {
    const v = tryEvaluate(p.check);
    if (v === null) err(where, `check "${p.check}" does not evaluate`);
    else if (Math.abs(v - p.answer.value) > Math.max(Math.abs(p.answer.value) * 0.005, 1e-12)) err(where, `answer ${p.answer.value} disagrees with check ${p.check} = ${v}`);
  }
  if ((p.type === 'numeric' || p.type === 'estimate') && !parseUnit(p.answer.unit)) err(where, `unit "${p.answer.unit}" not understood`);
  if (p.type === 'choice') { const c = p.options.filter(o => o.correct).length; if (c !== 1) err(where, `choice needs exactly one correct option (has ${c})`); }
  if (p.type === 'choice' && pk && pk.version === 2) {
    // A right option that is clearly the longest gives the answer away.
    const len = o => String(o.text || '').replace(/\$[^$]*\$/g, 'xxxx').length;
    const right = p.options.find(o => o.correct), others = p.options.filter(o => !o.correct).map(len);
    if (right && others.length && len(right) > 20 && len(right) >= 1.3 * Math.max(...others)) warn(where, 'the right option is much the longest, which gives the answer away');
  }
  if (p.type === 'spot' && (p.wrong < 0 || p.wrong >= p.lines.length)) err(where, 'spot: "wrong" is out of range');
  if (p.type === 'ray') {
    // Ray diagrams: everything the learner has to reach is inside the drawing, and a right answer passes.
    const im = rayImage(p), v = p.view, a = rayAnswer(p);
    if (!['plane', 'concave', 'convex'].includes(p.mirror) || (p.mirror !== 'plane' && !(p.f > 0)) || p.rays.length !== 2) err(where, 'ray: needs a mirror, two rays and, for a curved mirror, f');
    if (p.object.d > v.left * 0.95 || im.x < -v.left * 0.95 || im.x > v.right * 0.95 || im.h > v.up * 0.95 || im.h < -v.down * 0.95 || p.object.h > v.up * 0.95) err(where, 'ray: the object or its image lies outside the drawing');
    for (const l of rayLines(p)) if (Math.abs(l.y) > Math.min(v.up, v.down) * 0.9) err(where, `ray: ray "${l.ray}" misses the mirror (it arrives ${l.y.toFixed(1)} cm from the axis)`);
    if (!checkRay(p, a).correct) err(where, 'ray: the reference answer is not accepted');
  }
  if (p.type === 'shells') {
    // Shell diagrams: an element that the tool knows, an ion with a sensible charge, and a right answer that passes.
    const e = electronsOf(p);
    if (!(p.z >= 1 && p.z <= 20) || e < 1 || e > 20) err(where, 'shells: the element has to be one of the first twenty, with 1 to 20 electrons');
    else if (shellCount(p) < fillShells(e).length || shellCount(p) > 4) err(where, 'shells: too few shells are drawn, or more than four');
    else if (!checkShells(p, shellAnswer(p)).correct) err(where, 'shells: the reference answer is not accepted');
  }
  if (p.type === 'dots') {
    // Dot structures: a molecule that the tool knows, whose right answer passes and uses all its outer electrons.
    if (!MOLS[p.mol]) err(where, `dots: unknown molecule ${p.mol}`);
    else if (!checkDots(p, dotsAnswer(p.mol)).correct || dotsPlaced(dotsAnswer(p.mol)) !== dotsTotal(p.mol)) err(where, 'dots: the reference answer is not accepted');
  }
  if (p.type === 'label') {
    // Labelled diagrams: every pin inside the picture, apart from the others, with a name of its own, a place in words and a hint.
    const names = [...p.pins.map(q => q.name), ...(p.extra || [])], v = p.figure.view || [], W = p.ask === 'wrong' ? wrongPins(p).filter(Boolean).length : 0;
    if (new Set(names.map(n => n.toLowerCase())).size !== names.length) err(where, 'label: two parts (or an extra name) have the same name');
    for (const q of p.pins) { for (const [x, y] of [q.at, q.to]) if (x < v[0] || x > v[2] || y < v[1] || y > v[3]) err(where, `label: "${q.name}" points outside the picture`); if (q.hint.toLowerCase().includes(q.name.toLowerCase())) err(where, `label: the hint for "${q.name}" gives its name away`); if (q.where.toLowerCase().includes(q.name.toLowerCase())) err(where, `label: the place of "${q.name}" gives its name away`); }
    p.pins.forEach((q, i) => p.pins.slice(i + 1).forEach(o => { if (Math.hypot(q.at[0] - o.at[0], q.at[1] - o.at[1]) < 26) err(where, `label: the numbers of "${q.name}" and "${o.name}" are too close`); }));
    if (p.ask === 'choose' && !(p.extra || []).length) warn(where, 'label: offer at least one name that is not needed');
    if (p.ask === 'wrong' && !(W >= 1 && W <= 3)) err(where, `label: ${W} labels are wrong (1 to 3)`);
    if (!checkLabels(p, labelAnswer(p)).correct) err(where, 'label: the reference answer is not accepted');
  }
  if (p.type === 'equation') {
    // Equations: every formula reads, the numbers given are the smallest that balance, and a right answer passes.
    if (p.ask === 'formula') { if (parseFormula(p.formula || '').error) err(where, `equation: "${p.formula}" is not a formula`); else if (!checkEquation(p, p.formula).correct) err(where, 'equation: the right formula is not accepted'); }
    else {
      const all = [...(p.left || []), ...(p.right || [])], bad = all.find(f => parseFormula(f).error), best = bad ? null : balance(p.left, p.right);
      if (bad) err(where, `equation: "${bad}" is not a formula`);
      else if (!best) err(where, 'equation: it has no single set of smallest numbers');
      else if (best.join() !== (p.answer || []).join()) err(where, `equation: the smallest numbers are ${best.join(', ')}, not ${(p.answer || []).join(', ')}`);
      else if (p.ask === 'balance' && best.every(n => n === 1)) err(where, 'equation: it is balanced before the learner starts');
      else if (Math.max(...best) > 20) err(where, 'equation: a number is over 20, which the buttons do not reach');
      else if (!checkEquation(p, p.ask === 'write' ? `${p.left.map((f, i) => best[i] + f).join(' + ')} -> ${p.right.map((f, i) => best[p.left.length + i] + f).join(' + ')}` : best).correct) err(where, 'equation: the right answer is not accepted');
    }
  }
  if (p.type === 'fbd') {
    // Free-body diagrams: unique forces, distractors that explain themselves, and reference sizes that satisfy the comparisons.
    const ids = [...p.forces, ...(p.distractors || [])].map(f => f.id);
    if (new Set(ids).size !== ids.length) err(where, 'fbd: force ids must be unique');
    if (!(p.distractors || []).length) warn(where, 'fbd: offer at least one force that does not act (such as a "force of motion")');
    for (const [a, op, b2] of p.sizes || []) {
      const A = p.forces.find(f => f.id === a), B = p.forces.find(f => f.id === b2);
      if (!A || !B || !['=', '>', '<'].includes(op)) { err(where, `fbd: size comparison ${a} ${op} ${b2} names an unknown force`); continue; }
      const x = A.size || 3, y = B.size || 3;
      if (!(op === '=' ? x === y : op === '>' ? x > y : x < y)) err(where, `fbd: the reference sizes do not satisfy ${a} ${op} ${b2}`);
    }
  }
  if (p.type === 'sketch') { for (const s of p.shapes) if (!SHAPES[s]) err(where, `unknown shape ${s}`); if (!p.shapes.includes(p.answer)) err(where, 'sketch answer not among shapes'); }
  if (pk && pk.version === 2) { if (!p.hints || p.hints.length !== 4) err(where, 'needs exactly 4 hints (the fourth is the full solution)'); }
  else if (outcomes && p.hints && p.hints.length < 4 && ['numeric', 'estimate', 'explain'].includes(p.type)) warn(where, 'fewer than 4 hint rungs');
  if (/\$[^$]*$/.test(p.prompt.replace(/\$\$[\s\S]*?\$\$|\$[^$\n]+?\$/g, ''))) err(where, 'unbalanced $ in prompt');
}

// The open weeks have no pack; each shows the weeks before it on one page.
for (const y of years) for (const sl of y.slots || []) if (sl.track === 'open' && !y.trial) { if (!sl.figure) err(`${y.id} week ${sl.week}`, 'an open week needs its picture (OPEN in tools/packs/pictures.py)'); checkFigure(`${y.id} week ${sl.week}`, sl.figure); }

// The equation practice of the Lab.
{ const seen = new Set(); for (const s of EQUATIONS) for (const q of s.items) { const at = `equations ${q.id}`; checkProblem(at, q, null, { version: 2 }); if (seen.has(q.id)) err(at, 'duplicate id'); seen.add(q.id); if (!q.solution) err(at, 'needs a solution'); } }

// ---------- packs ----------
const ajv = new Ajv({ allErrors: true, strict: false });
const validatePack = ajv.compile(J('schema/week.schema.json'));
const allIds = new Set();
const predictionSeen = {};
let packCount = 0;
if (has('content/weeks')) {
  for (const yr of fs.readdirSync(path.join(ROOT, 'content/weeks'))) {
    for (const f of fs.readdirSync(path.join(ROOT, 'content/weeks', yr)).filter(f => f.endsWith('.json')).sort()) {
      const where = `weeks/${yr}/${f}`;
      let pk; try { pk = J(`content/weeks/${yr}/${f}`); } catch (e) { err(where, 'invalid JSON: ' + e.message); continue; }
      packCount++;
      if (!validatePack(pk)) { for (const e of validatePack.errors.slice(0, 8)) err(where, `${e.instancePath || '(root)'} ${e.message}`); continue; }
      // A pack keeps the id it was first written with; in a year with its own order, its week is that order's slot.
      // A pack written for a new slot takes the slot's code as its id instead (g9-c12).
      const order = orders[pk.year], firstWeek = Number((/-w(\d+)$/.exec(pk.id) || [])[1]);
      const codeId = /-([tacx]\d{1,2})$/.exec(pk.id), slotOfCode = codeId && order ? [...order.slots, ...((paths[pk.year] || {}).additional || [])].find(s => s.code.toLowerCase() === codeId[1]) : null;
      const expectWeek = codeId ? (slotOfCode ? slotOfCode.week : null) : order ? order.map[String(firstWeek)] : firstWeek;
      if (!/^(?:(?:chem|bio|math|sci)-)?[a-z0-9]+-(w\d{2}|[tacx]\d{1,2})$/.test(pk.id) || !pk.id.startsWith(pk.year + '-')) err(where, `id should be ${pk.year}-wNN, or a new slot's code such as ${pk.year}-c12`);
      else if (codeId && !slotOfCode) err(where, `no slot has the code ${codeId[1].toUpperCase()}`);
      else if (codeId && slotOfCode.reuses) err(where, `slot ${slotOfCode.code} reuses week ${slotOfCode.reuses}'s pack, so it can't have a new one`);
      else if (pk.week !== expectWeek) err(where, `week ${pk.week} should be ${expectWeek} (the ${codeId ? 'slot with its code' : order ? "year's order map" : 'week in its id'})`);
      if (f !== `w${String(pk.week).padStart(2, '0')}.json` || yr !== pk.year) err(where, 'file name or folder does not match year/week');
      const y = years.find(x => x.id === pk.year);
      if (!y) { err(where, 'unknown year ' + pk.year); continue; }
      const at = weekAt(y, pk.week);
      if (!at) { err(where, `week ${pk.week} is not in the ${y.name} outline`); continue; }
      if (pk.title !== at.title) err(where, `title "${pk.title}" differs from the syllabus "${at.title}"`);
      if (pk.unit !== at.unit) err(where, `unit "${pk.unit}" differs from the syllabus "${at.unit}"`);
      if (at.slot && pk.code !== at.slot.code) err(where, `code "${pk.code}" should be "${at.slot.code}"`);
      if (at.extra !== !!pk.extra) err(where, at.extra ? 'a lesson for higher classes needs "extra": true' : 'only lessons for higher classes are marked "extra"');
      if (order && at.slot && at.slot.track === 'open') err(where, 'an open week has no pack');
      // Each unit ends in a mixed set, in its last week that is neither Toolkit nor open (CONTENT_GUIDE.md).
      if (order && pk.version === 2 && !at.extra && at.slot.track === 'additional') { if (pk.unitSet) err(where, 'a lesson off the main path has no mixed set: it ends no unit'); }
      else if (order && pk.version === 2 && !at.extra && (!order.trial || unitWritten(order, pk.week))) {   // in a trial, only a unit that is all written has its set
        const setWeek = unitSetWeek(order, pk.week);
        if (setWeek === pk.week && !pk.unitSet) err(where, 'this week ends its unit, so it needs the unit\'s mixed set (unitSet)');
        if (setWeek !== pk.week && pk.unitSet) err(where, `only week ${setWeek} carries this unit's mixed set`);
      }
      const sim = pk.sim || weekSim[`${pk.year}:${pk.week}`];
      if (!simControls[sim]) err(where, `no animation "${sim}"`);
      else if (!simControls[sim].some(r => r[0] === pk.prediction.control)) err(where, `prediction control "${pk.prediction.control}" is not a control of the ${sim} animation`);
      else {
        const pr = pk.prediction, row = simControls[sim].find(r => r[0] === pr.control);
        if (pr.output && !(OUTPUTS[sim] && OUTPUTS[sim][pr.output])) err(where, `prediction output "${pr.output}" is not a quantity of the ${sim} animation`);
        if ((pr.from === undefined) !== (pr.to === undefined)) err(where, 'prediction needs both "from" and "to", or neither');
        for (const k of ['from', 'to']) if (pr[k] !== undefined && (pr[k] < row[2] || pr[k] > row[3])) err(where, `prediction ${k} ${pr[k]} is outside the slider range ${row[2]}–${row[3]}`);
        if (pr.from !== undefined && pr.from === pr.to) err(where, 'prediction from and to are the same');
        for (const [k, v] of Object.entries(pr.set || {})) {
          const r = simControls[sim].find(r => r[0] === k);
          if (!r || k === pr.control) err(where, `prediction sets "${k}", which is not another slider of the ${sim} animation`);
          else if (v < r[2] || v > r[3]) err(where, `prediction sets ${k} to ${v}, outside its slider range ${r[2]}–${r[3]}`);
        }
        if (pr.show) {
          for (const k of pr.show) if (!simControls[sim].some(r => r[0] === k)) err(where, `prediction shows "${k}", which is not a slider of the ${sim} animation`);
          if (!pr.show.includes(pr.control)) err(where, `prediction hides its own slider "${pr.control}"`);
        }
        for (const m of pr.more || []) if (!simControls[m.sim] || m.sim === sim) err(where, `prediction links to "${m.sim}", which is not another animation`);
        if (!pr.look) warn(where, 'prediction has no "look" text describing the animation');
        if (!pr.caption) warn(where, 'prediction has no "caption" line for the animation');
        else if (/[$\\]/.test(pr.caption)) err(where, 'the animation caption cannot show TeX: write it as plain text');
        const sig = `${pk.year}|${sim}|${pr.control}|${pr.output || ''}`;
        if (predictionSeen[sig]) warn(where, `Day 3 prediction repeats week ${predictionSeen[sig]} (same animation, control and quantity)`);
        else predictionSeen[sig] = pk.week;
      }
      if (pk.review.status === 'published' && (!pk.review.reviewer || !pk.review.date)) err(where, 'published packs need a reviewer and a date');
      // A raw Python string turns a paragraph break into the visible characters "\n\n".
      const strays = []; (function walk(x, at) { if (typeof x === 'string') { if (x.includes('\\n\\n')) strays.push(at); } else if (x && typeof x === 'object') for (const [k, v] of Object.entries(x)) walk(v, at ? at + '.' + k : k); })(pk, '');
      if (strays.length) err(where, 'literal "\\n\\n" in ' + strays.slice(0, 3).join(', ') + ' (use a real line break)');
      const quotes = []; (function walk(x, at) { if (typeof x === 'string') { if (/\\["']/.test(x)) quotes.push(at); } else if (x && typeof x === 'object') for (const [k, v] of Object.entries(x)) walk(v, at ? at + '.' + k : k); })(pk, '');
      if (quotes.length) err(where, 'a backslash before a quote mark in ' + quotes.slice(0, 3).join(', ') + ' (it shows on screen; use “ ” instead)');
      for (const id of [...pk.covers, ...pk.prerequisites]) if (graph && !nodeIds.has(id)) err(where, `unknown graph node "${id}"`);
      const outs = pk.outcomes.map(o => o.id);
      const turns = pk.workedExamples.map(w => w.yourTurn && w.yourTurn.problem).filter(Boolean);
      const unitIds = new Set(((pk.unitSet || {}).problems || []).map(p => p.id));
      const additionalProblems = (pk.additional || []).flatMap(a => a.problems || []);
      for (const p of [...pk.problems, ...pk.exit, ...(pk.problemSet || []), ...((pk.unitSet || {}).problems || []), ...turns, ...additionalProblems]) {
        for (const id of p.type === 'multi' ? [p.id, ...p.parts.map(q => q.id)] : [p.id]) { if (allIds.has(id)) err(where, 'duplicate problem id ' + id); allIds.add(id); }
        if (!p.id.startsWith(pk.id + '-')) err(where, `problem id ${p.id} should start with ${pk.id}-`);
        // A unit set connects the whole unit, so its problems may test outcomes of earlier weeks ("unit").
        checkProblem(`${where} ${p.id}`, p, unitIds.has(p.id) ? [...outs, 'unit'] : outs, pk);
      }
      checkFigure(where + ' hook', pk.hook.figure); checkFigure(where + ' hook', pk.hook.scene); checkFigure(where + ' idea', pk.picture);
      checkFigure(where + ' investigation', pk.investigation.figure); checkFigure(where + ' puzzle', pk.puzzle.figure);
      if (order) {
        // Every class day has something to look at (review of 23 December 2026). Day 3 always has its animation.
        const wx = pk.workedExamples.some(w => w.figure || w.steps.some(s => s.figure)), drawn = q => q.figure || q.type === 'fbd' || q.type === 'ray' || q.type === 'shells' || q.type === 'dots' || q.type === 'label' || q.type === 'vector' || q.type === 'sketch' || (q.parts || []).some(drawn) || (q.options || []).some(o => o.figure);
        for (const [day, ok] of [["Day 1's opening question", pk.hook.scene], ['Day 1', (pk.chapter || []).some(c => c.figure || c.explore) || pk.picture], ['Day 2', wx], ['Day 4', pk.investigation.figure], ['Day 5', pk.puzzle.figure || pk.exit.some(drawn)]]) if (!ok) err(where, `${day} has no picture (tools/packs/pictures.py)`);
      }
      for (const [i, w] of pk.workedExamples.entries()) { checkFigure(`${where} worked ${i + 1}`, w.figure); for (const st of w.steps) if (typeof st !== 'string') checkFigure(`${where} worked ${i + 1}`, st.figure); }
      if (pk.version === 2) checkV2(where, pk);
      // The deeper standard's extras (stage 4b): on the main path of an ordered year, every deeper week has a Day 4
      // Toolkit skill and two Day 3 problems that use the model; Core weeks also have an Advanced tier.
      if (order && pk.version === 2 && at.slot) checkExtras(where, pk, at.slot);
      else for (const q of pk.problems) if (q.tier || q.usesModel || q.toolkit) err(`${where} ${q.id}`, 'Advanced tier, model and Toolkit marks belong to deeper main-path weeks');
      if (!pk.exit.every(p => p.id.includes('-e'))) err(where, 'exit problem ids should use -eN');
      const types = new Set(pk.problems.map(p => p.type));
      if (types.size < 3) warn(where, 'practice problems use fewer than 3 types');
      for (const o of outs) if (![...pk.problems, ...pk.exit].some(p => p.outcome === o)) warn(where, `outcome ${o} has no problem`);
    }
  }
}

// ---------- the deeper standard's extras (CONTENT_GUIDE.md, "Advanced tier, Toolkit skill, model problems") ----------
function checkExtras(where, pk, slot) {
  const flat = pk.problems.flatMap(q => q.type === 'multi' ? [q, ...q.parts] : [q]);
  if (!pk.toolkit) err(where, 'a deeper main-path week needs a Day 4 Toolkit skill (toolkit)');
  else {
    if (!toolkitSkills.includes(pk.toolkit.skill)) err(where, `toolkit skill "${pk.toolkit.skill}" is not one of the skills in content/toolkit.json`);
    toolkitSeen.push([pk.week, pk.toolkit.skill, where, pk.year]);
  }
  const tools = pk.problems.filter(q => q.toolkit);
  if (pk.toolkit && !tools.length) err(where, 'mark at least one Day 4 problem as practising the Toolkit skill (toolkit: true)');
  if (tools.some(q => q.day !== 4)) err(where, 'Toolkit problems belong on Day 4');
  const models = pk.problems.filter(q => q.usesModel);
  if (models.filter(q => !q.challenge).length < 2) err(where, `Day 3 needs two problems that use the model (usesModel), not challenges; it has ${models.filter(q => !q.challenge).length}`);
  if (models.some(q => q.day !== 3)) err(where, 'problems that use the model belong on Day 3');
  const adv = pk.problems.filter(q => q.tier === 'advanced');
  if (slot.track === 'core' && adv.length < 3) err(where, `a Core week needs an Advanced tier of at least 3 problems; it has ${adv.length}`);
  if (slot.track !== 'core' && adv.length) err(where, 'only Core weeks have an Advanced tier (Advanced and Toolkit weeks are already at that level)');
  if (adv.some(q => q.difficulty < 2 && q.type !== 'multi')) warn(where, 'an Advanced-tier problem has difficulty 1');
  if (flat.some(q => q !== undefined && (q.tier || q.usesModel || q.toolkit) && !pk.problems.includes(q))) err(where, 'mark the whole multi-part problem, not one part');
  for (const a of pk.additional || []) for (const q of a.problems || []) if (q.day || q.challenge) err(`${where} ${q.id}`, 'Additional-section problems are optional: no day or challenge');
}

// ---------- the deeper week standard (version 2; CONTENT_GUIDE.md) ----------
function checkV2(where, pk) {
  const wordsIn = t => String(t || '').replace(/\$[^$]*\$/g, ' x ').split(/\s+/).filter(Boolean).length;
  const ch = pk.chapter || [];
  if (!ch.length) { err(where, 'version 2 needs a chapter'); return; }
  const wc = ch.reduce((n, c) => n + wordsIn(c.text) + wordsIn(c.after), 0), figs = ch.filter(c => c.figure).length + ch.filter(c => c.explore).length;
  if (wc < 400 || wc > 700) err(where, `the chapter has ${wc} words (400–700)`);
  if (figs < 3 || figs > 5) err(where, `the chapter has ${figs} figures (3–5)`);
  for (const [i, c] of ch.entries()) { checkFigure(`${where} chapter ${i + 1}`, c.figure); if (c.explore) { checkFigure(`${where} chapter ${i + 1}`, c.explore.figure, Object.fromEntries(c.explore.params.map(q => [q.id, q.value]))); rawTex(`${where} chapter ${i + 1}`, c.explore.title, c.explore.text, ...(c.explore.readout || []).map(r => r.label), ...c.explore.params.map(q => q.label)); } }
  const we = pk.workedExamples;
  if (we.filter(w => !w.yourTurn).length < 3) err(where, 'needs three worked examples, plus one that ends with "your turn"');
  if (we.filter(w => w.yourTurn).length !== 1) err(where, 'exactly one worked example should end with "your turn"');
  for (const [i, w] of we.entries()) {
    if (w.steps.some(st => typeof st === 'string')) err(where, `worked example ${i + 1}: steps need a kind (plan, draw, choose, solve, check)`);
    else { const kinds = new Set(w.steps.map(st => st.kind)); if (!kinds.has('plan') || !kinds.has('check')) warn(where, `worked example ${i + 1} should start with a plan and end with a check`); }
    if (w.yourTurn && (w.yourTurn.after >= w.steps.length)) err(where, `worked example ${i + 1}: "your turn" must leave steps to show afterwards`);
  }
  const main = pk.problems.filter(p => !p.challenge);
  if (main.length < 18 || main.length > 24) err(where, `${main.length} practice problems (about 20: 18–24, challenges not counted)`);
  for (const d of [1, 2, 3, 4]) {
    const n = main.filter(p => p.day === d).length, c = pk.problems.filter(p => p.day === d && p.challenge).length;
    if (n < 4 || n > 6) err(where, `Day ${d} has ${n} practice problems (5–6)`);
    if (c !== 1) warn(where, `Day ${d} has ${c} challenge problems (one)`);
  }
  if (pk.problems.some(p => !p.day)) err(where, 'every practice problem needs a day (1–4)');
  // The mix (C4): reported against the targets, warned when far off.
  const flat = l => l.flatMap(p => p.type === 'multi' ? p.parts.map(q => ({ ...q, figure: q.figure || p.figure, table: q.table || p.table })) : [p]);
  const all = flat(main), n = all.length;
  const cat = p => p.type === 'ray' || p.type === 'shells' || p.type === 'dots' || p.type === 'label' || (p.figure && p.figure.type === 'plot') || p.table || (p.answer && p.answer.fromData) ? 'graphs and data' : p.type === 'numeric' ? (p.difficulty >= 2 ? 'multi-step' : 'one-step') : p.type === 'explain' ? 'explanations' : ['estimate', 'spot', 'order'].includes(p.type) ? 'estimates, spot, order' : 'concept';
  const target = { 'one-step': 30, 'multi-step': 20, 'graphs and data': 15, concept: 15, explanations: 10, 'estimates, spot, order': 10 };
  const got = {}; for (const p of all) got[cat(p)] = (got[cat(p)] || 0) + 1;
  if (!pk.focus) for (const [k, t] of Object.entries(target)) { const pc = Math.round(100 * (got[k] || 0) / n); if (Math.abs(pc - t) > 12) warn(where, `mix: ${k} is ${pc}% (target about ${t}%)`); }
  const lv = [1, 2, 3].map(d => Math.round(100 * all.filter(p => p.difficulty === d).length / n));
  if (lv[2] < 12 || lv[0] > 55) warn(where, `difficulty ${lv.join('/')}% (target about 40/40/20)`);
  // Every outcome tested in the exit check.
  for (const o of pk.outcomes) if (!flat(pk.exit).some(p => p.outcome === o.id)) err(where, `outcome ${o.id} has no exit question`);
  if (pk.unitSet) { const u = pk.unitSet.problems; if (u.length < 6 || u.length > 8) warn(where, `the unit set has ${u.length} problems (6–8)`); if (!u.every(p => /-u\d+$/.test(p.id))) err(where, 'unit set ids should end -uN'); }
  // No trigonometry in Grade 9 and below: NCERT's maths teaches it in Class 10.
  const yi = school.findIndex(x => x.id === gradeOf(pk.year)), g9 = school.findIndex(x => x.id === 'g9');
  if (yi >= 0 && yi <= g9) {
    const hits = []; (function walk(x, at) { if (typeof x === 'string') { if (!x.startsWith('=') && /\\(sin|cos|tan)\b|\b(sin|cos|tan)\s*[(θ]|\b(sine|cosine)\b/i.test(x)) hits.push(at); } else if (x && typeof x === 'object') for (const [k, v] of Object.entries(x)) if (k !== 'figure' && k !== 'explore') walk(v, at ? at + '.' + k : k); })(pk, '');
    if (hits.length) err(where, 'trigonometry before Class 10 in ' + hits.slice(0, 3).join(', '));
  }
}

// ---------- the syllabus map of one subject's year: which class teaches each lesson, on each board ----------
function checkSyllabus(S, where, keys, boards = { cbse: {}, icse: {}, igcse: {} }) {
  for (const k of keys) if (!S.lessons[k]) err(where, `${k} has no entry`);
  for (const [k, l] of Object.entries(S.lessons)) {
    if (!keys.includes(k)) err(where, `${k} is not a lesson`);
    if (!S.themes[l.theme]) err(where, `${k} has no theme`);
    for (const id of Object.keys(boards)) {
      if (!Array.isArray(l[id])) { err(where, `${k} says nothing about ${id}; an empty list means not covered`); continue; }
      const ps = l[id].map(t => readPlace(t, id)); let last = -1;
      ps.forEach((p, i) => {
        if (!p) { err(where, `${k} ${id}: can't read "${l[id][i]}"`); return; }
        if ((id === 'igcse') === /^\d/.test(p.at)) err(where, `${k} ${id}: "${p.at}" is not one of its classes`);
        const n = id === 'igcse' ? ['S1', 'S2', 'S3', 'S4', 'S5', 'S6', 'S7', 'S8', 'S9', 'Y1', 'Y2', 'AS', 'AL'].indexOf(p.at) : Number(p.at);
        if (n <= last) err(where, `${k} ${id}: classes go up`); last = n;
      });
      // A lesson on a board's Grade 9 path is one that the board teaches in that year.
      const b = boards[id], own = id === 'igcse' ? 'Y1' : '9';
      if (b.units && b.units.some(u => u.weeks.includes(k)) && !ps.some(p => p && p.at === own && !p.basics)) err(where, `${k} is on the ${b.name} path, but the map does not place it in that year`);
    }
  }
}

// ---------- unit openings, open weeks, board tags and the capstone (Phase 6) ----------
const packsOf = yr => fs.readdirSync(path.join(ROOT, 'content/weeks', yr)).filter(f => f.endsWith('.json')).map(f => J(`content/weeks/${yr}/${f}`));
for (const order of Object.values(orders)) {
  const file = `content/years/${order.year}-units.json`, where = `years/${order.year}-units`;
  if (!has(file)) { err(where, 'a year with its own order needs its unit openings'); continue; }
  const o = J(file), packs = packsOf(order.year);
  if (o.units.length !== order.units.length) err(where, `has ${o.units.length} units; the order has ${order.units.length}`);
  o.units.forEach((u, i) => {
    for (const k of ['question', 'intro', 'can', 'needs', 'leads']) if (!u[k]) err(`${where} unit ${i + 1}`, 'missing ' + k);
    if (u.can.length < 3 || u.can.length > 4) warn(`${where} unit ${i + 1}`, 'aim for 3 or 4 goals');
    for (const t of u.needs) {
      if (!nodeIds.has(t)) err(`${where} unit ${i + 1}`, 'unknown topic ' + t);
      const w = Math.min(...packs.filter(p => p.week <= 36 && p.covers.includes(t)).map(p => p.week));
      if (!(w < order.units[i].from)) err(`${where} unit ${i + 1}`, `needs ${t}, which no earlier week teaches`);
    }
  });
  const openWeeks = order.slots.filter(s => s.track === 'open').map(s => String(s.week));
  if (!order.trial) for (const w of openWeeks) if (!o.open[w]) err(where, `open week ${w} has no plan`);   // a trial's open weeks wait
  for (const [w, p] of Object.entries(o.open)) {
    const at = `${where} week ${w}`;
    if (!openWeeks.includes(w)) err(at, 'is not an open week');
    if (p.days.length !== 5) err(at, 'needs five days');
    if (!p.purpose || !p.talk || !p.talk.ask || !p.talk.listen) err(at, 'needs a purpose and a prompt for parents (talk)');
    for (const d of p.days) {
      if (!['catchup', 'weak', 'sets', 'extras', 'exam', 'equations', 'capstone', 'look'].includes(d.kind)) err(at, 'unknown day kind ' + d.kind);
      if (d.kind === 'equations' && (order.subject !== 'chemistry' || !d.tip)) err(at, 'a day of equations belongs to chemistry and needs its tip');
      if (d.kind === 'extras') for (const x of d.weeks || []) if (!(x > 200 && packs.some(p => p.week === x))) err(at, `week ${x} is not a written optional lesson`);
      if (d.kind === 'sets') for (const n of d.units || []) if (!unitSetWeek(order, (order.units[n - 1] || {}).from)) err(at, `unit ${n} has no mixed set`);
      if (d.kind === 'exam' && ![1, 2, 3, 4, 5].includes(d.term)) err(at, 'an exam day names its term (5 for the final)');
      if (d.kind === 'look' && !d.ask) err(at, 'a look-back day needs its question');
      if (d.kind === 'capstone' && !['plan', 'data', 'report', 'mark', 'viva'].includes(d.step)) err(at, 'unknown capstone step ' + d.step);
    }
  }
  // Every topic a question or a week uses has its board tags, and every week a prompt for parents.
  const tags = has('content/boards.json') ? J('content/boards.json').topics : {};
  for (const p of packs) {
    if (!p.talk) err(`weeks/${order.year} ${p.id}`, 'needs a conversation prompt for parents (tools/packs/parents.py)');
    const list = [...p.problems, ...p.exit, ...((p.unitSet || {}).problems || []), ...(p.additional || []).flatMap(a => a.problems || [])].flatMap(q => q.type === 'multi' ? q.parts.map(r => r.topic || q.topic) : [q.topic]);
    for (const t of new Set([...p.covers, ...list])) if (!tags[t]) err('boards', `${t} (used by ${p.id}) has no entry in content/boards.json`);
    for (const a of p.additional || []) if (!/^(ICSE|IGCSE|CBSE)/.test(a.from || '')) err(`weeks/${order.year} ${p.id}`, 'an Additional section needs the boards it comes from');
  }
  for (const t of Object.keys(tags)) if (!nodeIds.has(t)) err('boards', 'unknown topic ' + t);
  // Another subject's year names the grade it belongs to, and its files agree with its name.
  if (order.subject) {
    const at = `years/${order.year}-order`;
    if (subjectOf(order.year) !== order.subject) err(at, `the name of a ${order.subject} year starts with that subject's prefix (src/app/core/subjects.js)`);
    if (gradeOf(order.year) !== order.grade || !school.some(y => y.id === order.grade)) err(at, `its grade should be ${gradeOf(order.year)}`);
    if (!has(`content/years/${order.year}-syllabus.json`)) err(at, 'needs its syllabus map (<year>-syllabus.json)');
    else checkSyllabus(J(`content/years/${order.year}-syllabus.json`), `years/${order.year}-syllabus`, [...order.slots.filter(s => s.code).map(s => s.code), ...((paths[order.year] || {}).additional || []).map(a => a.code), ...order.extras.map(e => String(e.week))], (paths[order.year] || {}).boards);
    for (const p of packs) for (const t of p.covers) { const n = graph.nodes.find(x => x.id === t); if (n && (n.subject || 'physics') !== order.subject) err(`weeks/${order.year} ${p.id}`, `covers ${t}, a topic of another subject`); }
  }
}
// ---------- board paths and the lessons written for ICSE and IGCSE (Phase 7) ----------
for (const d of Object.values(paths)) {
  const where = `years/${d.year}-paths`, order = orders[d.year], packs = packsOf(d.year), slots = [...order.slots.filter(s => s.code), ...d.additional], byCode = Object.fromEntries(slots.map(s => [s.code, s]));
  d.additional.forEach((a, i) => {
    const at = `${where} ${a.code}`;
    if (a.code !== 'X' + (i + 1) || a.week !== 201 + i) err(at, 'codes run X1, X2, … and weeks 201, 202, …');
    for (const k of ['title', 'theme', 'covers', 'source', 'after']) if (!a[k]) err(at, 'missing ' + k);
    if (!byCode[a.after]) err(at, `attaches after "${a.after}", which is not a week`);
    if (!/^(ICSE|IGCSE)/.test(a.source)) err(at, 'its source starts with the board that teaches it');
  });
  if (!d.boards.cbse) err(where, 'needs the CBSE board, whose path is the main path');
  const packOf = c => packs.find(p => p.week === (byCode[c] || {}).week);
  for (const [id, b] of Object.entries(d.boards)) {
    for (const k of ['name', 'title', 'about', 'later']) if (!b[k]) err(`${where} ${id}`, 'missing ' + k);
    if (id === 'cbse') continue;
    const at = `${where} ${id}`, codes = b.units.flatMap(u => u.weeks), taught = new Set();
    // Physics fills the school year. A subject beside it may have a shorter path, but never one shorter than its main path.
    if (new Set(codes).size !== codes.length) err(at, 'a week stands on the path twice');
    if (order.subject ? codes.length < order.slots.length || codes.length > 36 : codes.length !== 36) err(at, `the path has ${codes.length} weeks; it needs ${order.subject ? `${order.slots.length} to 36` : 36}`);
    if (codes.filter(c => /^O/.test(c)).length < 1) err(at, 'the path has no open week');
    if (b.terms && !(b.terms.length === 4 && b.terms[3] === codes.length && b.terms.every((t, i) => Number.isInteger(t) && t > (b.terms[i - 1] || 0)))) err(at, 'terms needs the last week of each of the four terms, in order, and the last is the last week of the path');
    for (const c of codes) if (!/^O\d+$/.test(c) && !byCode[c]) err(at, `no week has the code ${c}`); else if (/^O/.test(c) && Number(c.slice(1)) < 300 && !order.slots.some(s => s.track === 'open' && s.week === Number(c.slice(1)))) err(at, `${c} is not an open week`);
    if (new Set(b.units.map(u => u.key)).size !== b.units.length) err(at, 'unit keys repeat');
    const at1 = Object.fromEntries(codes.map((c, i) => [c, i]));
    // Nothing comes before a week that teaches what it needs. A topic that no week of the path teaches is allowed.
    for (const p of orderProblems(b.units, { covers: c => (packOf(c) || {}).covers, needs: c => (packOf(c) || {}).prerequisites, taughtBy: t => slots.filter(s => ((packOf(s.code) || {}).covers || []).includes(t)).map(s => s.code) })) err(at, `${p.code} needs ${p.needs.join(', ')}, which come later`);
    // The order editor goes by the topic map, so a path must have no warning there either.
    const coversOf = c => (packOf(c) || {}).covers || [];
    for (const p of orderProblems(b.units, { covers: coversOf, needs: c => graph.edges.filter(e => coversOf(c).includes(e[1])).map(e => e[0]), taughtBy: t => slots.filter(x => coversOf(x.code).includes(t)).map(x => x.code) })) warn(at, `the order editor says that ${p.code} uses ideas from ${p.needs.join(', ')}, which come later`);
    for (const c of codes) { const a = byCode[c]; if (a && a.after && a.after in at1 && at1[a.after] > at1[c] && !packOf(c)) warn(at, `${c} comes before ${a.after}, which it attaches after`); }
    b.units.forEach((u, i) => {
      const page = u.page ? J(`content/years/${d.year}-units.json`).units[u.page - 1] : {}, full = { ...page, ...u };
      for (const k of ['question', 'intro', 'can', 'needs', 'leads']) if (!full[k]) err(`${at} unit ${i + 1}`, 'missing ' + k);
      if (full.can && (full.can.length < 3 || full.can.length > 4)) warn(`${at} unit ${i + 1}`, 'aim for 3 or 4 goals');
      for (const t of full.needs || []) if (!nodeIds.has(t)) err(`${at} unit ${i + 1}`, 'unknown topic ' + t); else if (!taught.has(t)) err(`${at} unit ${i + 1}`, `needs ${t}, which no earlier week teaches`);
      for (const c of u.weeks) for (const t of (packOf(c) || {}).covers || []) taught.add(t);
    });
  }
  // Deleted lessons keep their number, so that old links and finished work find the newer ones.
  for (const r of order.retired || []) {
    const at = `years/${d.year}-order retired ${r.week}`;
    if (order.extras.some(e => e.week === r.week) || packs.some(p => p.week === r.week)) err(at, 'is still there');
    if (order.map[String(r.old)] !== r.week) err(at, `the map no longer takes week ${r.old} to it, so saved work on it would be lost`);
    if (!r.title || !r.unit || !Array.isArray(r.to) || !r.to.length) err(at, 'needs its title, its unit and the newer lessons (to)');
    for (const c of r.to || []) if (!packOf(c)) err(at, `leads to ${c}, which has no lesson`);
    if (r.counts && !r.to.includes(r.counts)) err(at, 'counts for a lesson that did not replace it');
  }
  // ---------- the syllabus map: which class teaches each lesson, on each board ----------
  if (order.subject) continue;   // another subject's map is checked with its order, above
  const S = J('content/syllabus.json'), keys = [...slots.map(s => s.code), ...order.extras.map(e => String(e.week))];
  checkSyllabus(S, 'syllabus', keys, d.boards);
  for (let c = 1; c <= 12; c++) for (const id of Object.keys(d.boards)) if (!((S.classes[c] || {})[id])) err('syllabus', `class ${c} says nothing about ${id}`);
}
if (has('content/capstone.json')) {
  const c = J('content/capstone.json');
  for (const y of c.years) if (!years.some(x => x.id === y)) err('capstone', 'unknown year ' + y);
  for (const r of c.rubric) if (r.levels.length !== 4) err('capstone', `rubric line ${r.id} needs four levels`);
  for (const x of c.ideas) if (!x.q || !x.kit || x.change.length !== 2 || x.measure.length !== 2) err('capstone', 'an idea needs a question, a kit, what to change and what to measure, with units');
}

// ---------- placement ----------
if (has('content/placement.json')) {
  const pl = J('content/placement.json');
  for (const it of pl.items) { if (allIds.has(it.id)) err('placement', 'duplicate id ' + it.id); allIds.add(it.id); checkProblem('placement ' + it.id, it, null); }
}
// ---------- historic datasets ----------
if (has('content/historic')) {
  for (const f of fs.readdirSync(path.join(ROOT, 'content/historic'))) {
    const h = J('content/historic/' + f);
    for (const k of ['id', 'title', 'year', 'story', 'columns', 'rows', 'provenance', 'task', 'conclusion']) if (!(k in h)) err('historic/' + f, 'missing ' + k);
    if (h.rows) for (const r of h.rows) if (r.length !== h.columns.length || r.some(v => typeof v !== 'number')) err('historic/' + f, 'rows must be numbers matching the columns');
  }
}

// The Toolkit skill rotates: the next deeper week practises a different one, in each subject.
toolkitSeen.sort((a, b) => a[3].localeCompare(b[3]) || a[0] - b[0]).forEach((x, i, all) => { if (i && all[i - 1][3] === x[3] && all[i - 1][1] === x[1] && all[i - 1][0] === x[0] - 1) warn(x[2], `practises the same Toolkit skill as week ${all[i - 1][0]}`); });
for (const w of warnings) console.log('warning ·', w);
for (const e of errors) console.log('ERROR   ·', e);
console.log(`Checked ${packCount} week packs, ${allIds.size} problems, ${nodeIds.size} graph nodes: ${errors.length} errors, ${warnings.length} warnings.`);
process.exit(errors.length ? 1 : 0);
