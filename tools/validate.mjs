// Content validator: schema + meaning checks for week packs, the prerequisite graph, placement bank and lab data.
// Usage: node tools/validate.mjs   (exit code 1 on any error)
import { fileURLToPath } from 'node:url';
import fs from 'node:fs';
import path from 'node:path';
import Ajv from 'ajv';
import { tryEvaluate } from '../src/app/engine/expr.js';
import { parseUnit } from '../src/app/engine/units.js';
import { SHAPES } from '../src/app/engine/shapes.js';
import { OUTPUTS } from '../src/app/engine/predict.js';

const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const J = p => JSON.parse(fs.readFileSync(path.join(ROOT, p), 'utf8'));
const has = p => fs.existsSync(path.join(ROOT, p));
const errors = [], warnings = [];
const err = (where, msg) => errors.push(`${where}: ${msg}`);
const warn = (where, msg) => warnings.push(`${where}: ${msg}`);

const years = J('content/legacy/SCHOOL_YEARS.json');
const simControls = J('content/legacy/SIM_CONTROLS.json');
const weekSim = J('content/legacy/WEEK_SIM.json');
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

// ---------- problems (shared by packs and placement) ----------
function checkProblem(where, p, outcomes) {
  if (p.topic && graph && !nodeIds.has(p.topic)) err(where, `unknown topic "${p.topic}"`);
  if (outcomes && !outcomes.includes(p.outcome)) err(where, `unknown outcome "${p.outcome}"`);
  if (p.type === 'numeric') {
    const v = tryEvaluate(p.check);
    if (v === null) err(where, `check "${p.check}" does not evaluate`);
    else if (Math.abs(v - p.answer.value) > Math.max(Math.abs(p.answer.value) * 0.005, 1e-12)) err(where, `answer ${p.answer.value} disagrees with check ${p.check} = ${v}`);
    if (!parseUnit(p.answer.unit)) err(where, `unit "${p.answer.unit}" not understood`);
  }
  if (p.type === 'estimate' && !parseUnit(p.answer.unit)) err(where, `unit "${p.answer.unit}" not understood`);
  if (p.type === 'choice') { const c = p.options.filter(o => o.correct).length; if (c !== 1) err(where, `choice needs exactly one correct option (has ${c})`); }
  if (p.type === 'spot' && (p.wrong < 0 || p.wrong >= p.lines.length)) err(where, 'spot: "wrong" is out of range');
  if (p.type === 'sketch') { for (const s of p.shapes) if (!SHAPES[s]) err(where, `unknown shape ${s}`); if (!p.shapes.includes(p.answer)) err(where, 'sketch answer not among shapes'); }
  if (outcomes && p.hints && p.hints.length < 4 && ['numeric', 'estimate', 'explain'].includes(p.type)) warn(where, 'fewer than 4 hint rungs');
  if (/\$[^$]*$/.test(p.prompt.replace(/\$\$[\s\S]*?\$\$|\$[^$\n]+?\$/g, ''))) err(where, 'unbalanced $ in prompt');
}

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
      const expectId = `${pk.year}-w${String(pk.week).padStart(2, '0')}`;
      if (pk.id !== expectId) err(where, `id should be ${expectId}`);
      if (f !== `w${String(pk.week).padStart(2, '0')}.json` || yr !== pk.year) err(where, 'file name or folder does not match year/week');
      const y = years.find(x => x.id === pk.year);
      if (!y) { err(where, 'unknown year ' + pk.year); continue; }
      const u = y.units[Math.floor((pk.week - 1) / 4)], title = u.weeks[(pk.week - 1) % 4];
      if (pk.title !== title) err(where, `title "${pk.title}" differs from the syllabus "${title}"`);
      if (pk.unit !== u.title) err(where, `unit "${pk.unit}" differs from the syllabus "${u.title}"`);
      const sim = pk.sim || weekSim[`${pk.year}:${pk.week}`];
      if (!simControls[sim]) err(where, `no animation "${sim}"`);
      else if (!simControls[sim].some(r => r[0] === pk.prediction.control)) err(where, `prediction control "${pk.prediction.control}" is not a control of the ${sim} animation`);
      else {
        const pr = pk.prediction, row = simControls[sim].find(r => r[0] === pr.control);
        if (pr.output && !(OUTPUTS[sim] && OUTPUTS[sim][pr.output])) err(where, `prediction output "${pr.output}" is not a quantity of the ${sim} animation`);
        if ((pr.from === undefined) !== (pr.to === undefined)) err(where, 'prediction needs both "from" and "to", or neither');
        for (const k of ['from', 'to']) if (pr[k] !== undefined && (pr[k] < row[2] || pr[k] > row[3])) err(where, `prediction ${k} ${pr[k]} is outside the slider range ${row[2]}–${row[3]}`);
        if (pr.from !== undefined && pr.from === pr.to) err(where, 'prediction from and to are the same');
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
      for (const p of [...pk.problems, ...pk.exit, ...(pk.problemSet || [])]) {
        if (allIds.has(p.id)) err(where, 'duplicate problem id ' + p.id); allIds.add(p.id);
        if (!p.id.startsWith(pk.id + '-')) err(where, `problem id ${p.id} should start with ${pk.id}-`);
        checkProblem(`${where} ${p.id}`, p, outs);
      }
      if (!pk.exit.every(p => p.id.includes('-e'))) err(where, 'exit problem ids should use -eN');
      const types = new Set(pk.problems.map(p => p.type));
      if (types.size < 3) warn(where, 'practice problems use fewer than 3 types');
      for (const o of outs) if (![...pk.problems, ...pk.exit].some(p => p.outcome === o)) warn(where, `outcome ${o} has no problem`);
    }
  }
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

for (const w of warnings) console.log('warning ·', w);
for (const e of errors) console.log('ERROR   ·', e);
console.log(`Checked ${packCount} week packs, ${allIds.size} problems, ${nodeIds.size} graph nodes: ${errors.length} errors, ${warnings.length} warnings.`);
process.exit(errors.length ? 1 : 0);
