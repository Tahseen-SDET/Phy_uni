// Data notebook: tables of measurements, a scatter plot with error bars, straight-line, proportional and power-law fits.
import { pythonLabUrl } from '../core/links.js';
import { esc, rich, toast, download } from '../core/dom.js';
import * as store from '../core/store.js';
import { linearFit, proportionalFit, powerFit, describeExponent, sig, toCsv, parseCsv } from '../engine/fit.js';

export const nb = { current: null };
const ds = () => store.get().notebook.datasets;

export function createDataset({ id, title, columns, rows = [], source = { kind: 'blank' }, fit = 'linear', note = '' }) {
  const nid = id || 'd' + Date.now().toString(36);
  store.update(d => { d.notebook.datasets[nid] = { id: nid, title, columns, rows, source, fit, note, created: Date.now() }; });
  return nid;
}
export function openDataset(id) { nb.current = id; window.PU.labsTab = 'notebook'; navigate('labs'); }

export function openDatasetFor(p) {
  const id = 'pack-' + p.id;
  if (!ds()[id]) {
    const fit = /square|power|depend/i.test(p.investigation.analysis) ? 'power' : 'linear';
    createDataset({ id, title: `${p.title}: ${p.investigation.question}`, columns: p.investigation.columns.map(c => ({ ...c })), rows: Array.from({ length: 5 }, () => p.investigation.columns.map(() => '')), source: { kind: 'pack', ref: p.id }, fit, note: p.investigation.analysis });
  }
  openDataset(id);
}

function numbers(d) {
  const xs = [], ys = [], es = [];
  for (const r of d.rows) {
    const x = parseFloat(r[0]), y = parseFloat(r[1]);
    if (Number.isFinite(x) && Number.isFinite(y)) { xs.push(x); ys.push(y); es.push(d.columns.length > 2 ? Math.abs(parseFloat(r[2])) || 0 : 0); }
  }
  return { xs, ys, es };
}

function niceTicks(lo, hi, n = 5) {
  if (lo === hi) { hi = lo + 1; }
  const span = hi - lo, step0 = span / n, mag = Math.pow(10, Math.floor(Math.log10(step0)));
  const step = [1, 2, 2.5, 5, 10].map(f => f * mag).find(s => span / s <= n) || 10 * mag;
  const start = Math.floor(lo / step) * step, out = [];
  for (let v = start; v <= hi + step * 0.001; v += step) out.push(Number(v.toPrecision(10)));
  return out;
}

export function plotSvg(d, fitResult) {
  const { xs, ys, es } = numbers(d);
  const W = 640, H = 340, L = 64, R = 18, T = 18, B = 52;
  if (xs.length === 0) return `<div class="pu-plot-empty">Enter at least two rows of numbers to see the graph.</div>`;
  const xmin = Math.min(0, ...xs), xmax = Math.max(...xs) * 1.08 || 1;
  const ymin = Math.min(0, ...ys.map((y, i) => y - es[i])), ymax = Math.max(...ys.map((y, i) => y + es[i])) * 1.1 || 1;
  const xt = niceTicks(xmin, xmax), yt = niceTicks(ymin, ymax);
  const x0 = xt[0], x1 = xt[xt.length - 1], y0 = yt[0], y1 = yt[yt.length - 1];
  const X = v => L + (v - x0) / (x1 - x0) * (W - L - R), Y = v => H - B - (v - y0) / (y1 - y0) * (H - T - B);
  let curve = '';
  if (fitResult) {
    const pts = []; for (let i = 0; i <= 80; i++) { const xv = x0 + (x1 - x0) * i / 80; const yv = fitResult.predict(xv); if (Number.isFinite(yv) && yv >= y0 - (y1 - y0) && yv <= y1 + (y1 - y0)) pts.push(`${X(xv).toFixed(1)},${Y(Math.max(y0, Math.min(y1, yv))).toFixed(1)}`); }
    curve = `<polyline points="${pts.join(' ')}" fill="none" stroke="var(--accent, #3c67ed)" stroke-width="2.2"/>`;
  }
  const lab = c => esc(c.unit ? `${c.name} (${c.unit})` : c.name);
  return `<svg class="pu-plot" viewBox="0 0 ${W} ${H}" role="img" aria-label="Graph of ${lab(d.columns[1])} against ${lab(d.columns[0])}">
  ${xt.map(v => `<line x1="${X(v)}" x2="${X(v)}" y1="${T}" y2="${H - B}" class="pu-grid"/><text x="${X(v)}" y="${H - B + 18}" text-anchor="middle" class="pu-tick">${sig(v)}</text>`).join('')}
  ${yt.map(v => `<line x1="${L}" x2="${W - R}" y1="${Y(v)}" y2="${Y(v)}" class="pu-grid"/><text x="${L - 8}" y="${Y(v) + 4}" text-anchor="end" class="pu-tick">${sig(v)}</text>`).join('')}
  <line x1="${L}" x2="${W - R}" y1="${H - B}" y2="${H - B}" class="pu-axis"/><line x1="${L}" x2="${L}" y1="${T}" y2="${H - B}" class="pu-axis"/>
  <text x="${(L + W - R) / 2}" y="${H - 10}" text-anchor="middle" class="pu-axlabel">${lab(d.columns[0])}</text>
  <text transform="translate(16 ${(T + H - B) / 2}) rotate(-90)" text-anchor="middle" class="pu-axlabel">${lab(d.columns[1])}</text>
  ${curve}
  ${xs.map((x, i) => `${es[i] ? `<line x1="${X(x)}" x2="${X(x)}" y1="${Y(ys[i] - es[i])}" y2="${Y(ys[i] + es[i])}" class="pu-err"/>` : ''}<circle cx="${X(x)}" cy="${Y(ys[i])}" r="4.5" class="pu-pt"/>`).join('')}
  </svg>`;
}

export function fitFor(d) {
  const { xs, ys } = numbers(d);
  if (xs.length < 2) return null;
  if (d.fit === 'power') return powerFit(xs, ys);
  if (d.fit === 'proportional') return proportionalFit(xs, ys);
  return linearFit(xs, ys);
}

export function fitText(d, f) {
  if (!f) return '<p class="small muted">A fit appears once there are at least two complete rows.</p>';
  const yn = esc(d.columns[1].name), xn = esc(d.columns[0].name);
  const yu = d.columns[1].unit, xu = d.columns[0].unit;
  if (f.kind === 'linear') return `<p><strong>Straight line:</strong> ${yn} = (${sig(f.m)} ± ${sig(f.sm, 2)}) × ${xn} + (${sig(f.c)} ± ${sig(f.sc, 2)})</p><p class="small">Gradient: ${sig(f.m)} ± ${sig(f.sm, 2)} ${esc(yu && xu ? `${yu}/${xu}` : '')} · R² = ${f.r2.toFixed(3)} · ${f.n} points</p>`;
  if (f.kind === 'proportional') return `<p><strong>Through the origin:</strong> ${yn} = (${sig(f.k)} ± ${sig(f.sk, 2)}) × ${xn}</p><p class="small">R² = ${f.r2.toFixed(3)}. If the points scatter evenly around the line, ${yn} is proportional to ${xn}.</p>`;
  const dsc = describeExponent(f.n, f.sn);
  return `<p><strong>Power law:</strong> ${yn} = ${sig(f.A)} × ${xn}<sup>${sig(f.n)} ± ${sig(f.sn, 2)}</sup></p><p class="small">R² (on log–log axes) = ${f.r2.toFixed(3)}.</p><div class="callout green"><strong>In words:</strong> ${yn} ${dsc.words} ${xn}${dsc.exponent !== null ? ` (exponent ${sig(f.n)}, close to ${dsc.exponent})` : ''}.</div>`;
}

function editorHtml(d) {
  const f = fitFor(d);
  return `<div class="card pad"><div class="between"><input class="pu-title-input" data-nb-title value="${esc(d.title)}" aria-label="Dataset title"><div class="row">${(d.source || {}).kind === 'capstone' ? '<button class="btn sm" data-pu-capstone="data">← Back to my capstone</button>' : ''}<button class="btn sm outline" data-nb-csv>⬇ CSV</button><a class="btn sm outline" href="${pythonLabUrl()}" target="_blank" rel="noopener" title="Fit and plot in Python">🐍 Python lab</a><button class="btn sm outline" data-nb-delete>Delete</button></div></div>${d.note ? `<div class="callout">${rich(d.note)}</div>` : ''}
  <div class="pu-nb-grid"><div><table class="pu-table"><thead><tr>${d.columns.map((c, i) => `<th><input data-nb-col="${i}:name" value="${esc(c.name)}" aria-label="Column ${i + 1} name"><input data-nb-col="${i}:unit" value="${esc(c.unit)}" placeholder="unit" aria-label="Column ${i + 1} unit" class="pu-unit"></th>`).join('')}<th></th></tr></thead><tbody>${d.rows.map((r, ri) => `<tr>${d.columns.map((_, ci) => `<td><input inputmode="decimal" data-nb-cell="${ri}:${ci}" value="${esc(r[ci] ?? '')}" aria-label="Row ${ri + 1}, ${esc(d.columns[ci].name)}"></td>`).join('')}<td><button class="pf-btn" data-nb-delrow="${ri}" aria-label="Delete row ${ri + 1}">✕</button></td></tr>`).join('')}</tbody></table>
  <div class="row"><button class="btn sm secondary" data-nb-addrow>+ Row</button>${d.columns.length < 3 ? '<button class="btn sm outline" data-nb-addunc>+ Uncertainty column (±)</button>' : ''}</div></div>
  <div><div class="row pu-fitpick">${[['linear', 'Straight line'], ['proportional', 'Through origin'], ['power', 'Power law']].map(([k, l]) => `<button class="btn sm ${d.fit === k ? '' : 'outline'}" data-nb-fit="${k}">${l}</button>`).join('')}</div><div id="nbPlot">${plotSvg(d, f)}</div><div id="nbFit">${fitText(d, f)}</div></div></div></div>`;
}

export function notebookHtml() {
  const all = Object.values(ds()).sort((a, b) => b.created - a.created);
  if (!nb.current || !ds()[nb.current]) nb.current = all[0] ? all[0].id : null;
  const cur = nb.current && ds()[nb.current];
  return `<div class="pu-nb"><aside class="card pad"><h3>Datasets</h3>${all.length ? all.map(d => `<button class="pu-dsbtn ${d.id === nb.current ? 'active' : ''}" data-nb-open="${esc(d.id)}">${esc(d.title.slice(0, 60))}<span class="small muted">${d.rows.filter(r => r.every(v => v !== '' && v !== undefined)).length} rows · ${esc(d.source.kind)}</span></button>`).join('') : '<p class="small muted">No datasets yet.</p>'}<div class="row"><button class="btn sm" data-nb-new>+ New dataset</button><label class="btn sm outline" for="nbImport">⬆ CSV</label><input type="file" id="nbImport" accept=".csv,text/csv" hidden></div></aside><div>${cur ? editorHtml(cur) : '<div class="card pad"><h3>Start a dataset</h3><p>Create a blank table, import a CSV file, open an investigation from a week\'s Day 4, or record readings with a phone-sensor tool.</p></div>'}</div></div>`;
}

function refreshPlot() {
  const d = ds()[nb.current]; if (!d) return;
  const f = fitFor(d);
  const p = document.getElementById('nbPlot'), t = document.getElementById('nbFit');
  if (p) p.innerHTML = plotSvg(d, f); if (t) t.innerHTML = fitText(d, f);
}
const rerender = () => { const y = window.scrollY; draw(); window.scrollTo(0, y); };

document.addEventListener('input', e => {
  const t = e.target; if (!t || !t.dataset) return;
  const d = ds()[nb.current]; if (!d) return;
  if (t.dataset.nbCell) { const [r, c] = t.dataset.nbCell.split(':').map(Number); d.rows[r][c] = t.value.trim(); store.save(); refreshPlot(); }
  else if (t.dataset.nbCol) { const [i, k] = t.dataset.nbCol.split(':'); d.columns[i][k] = t.value; store.save(); refreshPlot(); }
  else if (t.dataset.nbTitle !== undefined) { d.title = t.value; store.save(); }
});
document.addEventListener('change', async e => {
  const t = e.target; if (!t || t.id !== 'nbImport' || !t.files[0]) return;
  const parsed = parseCsv(await t.files[0].text());
  if (!parsed || parsed.columns.length < 2) { toast('That file does not look like a CSV with at least two columns.'); return; }
  nb.current = createDataset({ title: t.files[0].name.replace(/\.csv$/i, ''), columns: parsed.columns.slice(0, 3), rows: parsed.rows.map(r => r.slice(0, 3)), source: { kind: 'import' } });
  rerender();
});
document.addEventListener('click', e => {
  const b = e.target.closest && e.target.closest('[data-nb-open],[data-nb-new],[data-nb-addrow],[data-nb-delrow],[data-nb-fit],[data-nb-csv],[data-nb-delete],[data-nb-addunc]');
  if (!b) return;
  const d = ds()[nb.current];
  if (b.dataset.nbOpen) { nb.current = b.dataset.nbOpen; rerender(); return; }
  if (b.hasAttribute('data-nb-new')) { nb.current = createDataset({ title: 'New dataset', columns: [{ name: 'x', unit: '' }, { name: 'y', unit: '' }], rows: [['', ''], ['', ''], ['', '']] }); rerender(); return; }
  if (!d) return;
  if (b.hasAttribute('data-nb-addrow')) { d.rows.push(d.columns.map(() => '')); store.save(); rerender(); return; }
  if (b.dataset.nbDelrow) { d.rows.splice(Number(b.dataset.nbDelrow), 1); store.save(); rerender(); return; }
  if (b.hasAttribute('data-nb-addunc')) { d.columns.push({ name: `± ${d.columns[1].name}`, unit: d.columns[1].unit }); d.rows.forEach(r => r.push('')); store.save(); rerender(); return; }
  if (b.dataset.nbFit) { d.fit = b.dataset.nbFit; store.save(); rerender(); return; }
  if (b.hasAttribute('data-nb-csv')) { download((d.title || 'data').replace(/[^\w\- ]+/g, '').slice(0, 50) + '.csv', toCsv(d.columns, d.rows), 'text/csv'); return; }
  if (b.hasAttribute('data-nb-delete')) { if (!confirm('Delete this dataset?')) return; store.update(x => { delete x.notebook.datasets[d.id]; }); nb.current = null; rerender(); }
});

// Used by sensor tools: append a reading row to a lab dataset (created on first use).
export function addReading(labId, labTitle, columns, row) {
  const id = 'lab-' + labId;
  if (!ds()[id]) createDataset({ id, title: labTitle, columns, rows: [], source: { kind: 'lab', ref: labId } });
  store.update(d => { const t = d.notebook.datasets[id]; const empty = t.rows.findIndex(r => r.every(v => v === '' || v === undefined)); if (empty >= 0) t.rows[empty] = row.map(String); else t.rows.push(row.map(String)); });
  return id;
}

// Used by the tools under an animation: one reading into the table for this experiment, or a new table for a new one.
export function modelReading({ id, title, columns, row, source, note }) {
  if (!id || !ds()[id]) id = createDataset({ id: `sim-${source.sim}-${Date.now().toString(36)}`, title, columns, rows: [], source, note });
  store.update(d => { const t = d.notebook.datasets[id]; t.rows.push(row.map(String)); t.rows.sort((a, b) => Number(a[0]) - Number(b[0])); });
  return id;
}
