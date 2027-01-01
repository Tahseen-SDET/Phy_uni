// Figures drawn from a small JSON spec as SVG: graphs with axes and plotted data, vector and force arrows,
// labels, shapes and shaded areas. Subject-neutral, themed by CSS (light and dark), with alt text for screen
// readers. Pure string output, so it also runs in tests.
//
// spec = {
//   type: 'plot' | 'diagram',
//   w, h: drawing size in px (default 340 × 220; the SVG scales to fit its box),
//   x, y: plot axes { min, max, label, step, grid (default true), ticks: false to hide the numbers },
//   view: [xmin, ymin, xmax, ymax] for a diagram (world units, y up, same scale both ways),
//   items: [...], alt: what the figure shows (required), caption: optional visible caption
// }
// Items (coordinates in data or world units; c = colour 1–4, default 1):
//   { line: [[x, y], ...], c, dash, w, label, at }     { curve: 'expression in x', from, to, c, dash, label, at }
//   { points: [[x, y], ...], c, label }                 { area: [[x, y], ...], c, label, at }
//   { arrow: [[x1, y1], [x2, y2]], c, w, label, at }    { dot: [x, y], c, label }
//   { text: 'words', at: [x, y], anchor, c, size, bold } { box: [x, y, w, h], c, fill, label }
//   { circle: [x, y, r], c, fill, label }               { arc: [[cx, cy], fromDeg, toDeg, r], c, label }
//   { rise: [[x1, y1], [x2, y2]], run: 'label', riseLabel: 'label' }  (a gradient triangle)
//   { icon: 'car', at: [x, y], w, c, flip, rot, mid }   a drawing of a real thing (icons.js), w wide in the figure's units,
//     standing with its bottom centre at (x, y); mid: true puts its middle there; rot turns it, in degrees anticlockwise
//   { ellipse: [x, y, rx, ry], c, fill, dash }
//   { gear: [x, y, r, teeth, angle], c, fill }          { coil: [[x1, y1], [x2, y2]], n, r, c }   (a spring)
//   { swatch: [x, y, w, h], color: '#rrggbb' }          a plain coloured patch, for colours that mean something
//   A line may be `smooth: true` (a curve through its points); an arc may have `head: true` (an arrowhead at its end).
//   { lead: [[x, y], [x, y]] }                            the pointer of a name in the picture, readable on any colour, day and night
//   { pin: [x, y], to: [x, y], n: 3 }                    a numbered pin with its pointer (labelled diagrams, labels.js)
//   { blob: [[x, y], ...], color, edge, w }              a rounded shape through points, for drawings of living things; `open: true`
//     makes it a rounded line. Without `color` it takes the tint of `c`, without `edge` it has none.
// Labels: `at` is 'end' (default for lines and arrows), 'mid', 'start' or [x, y]; `dx`, `dy` nudge in px.
// Explorable figures: any number may be a string starting with "=", evaluated with the figure's parameters,
// and labels may hold {expression} placeholders, shown to 3 significant figures. An item with `show` is drawn only
// while that expression is above zero, such as a scale's marks that come into view (stage 4e's vernier and screw gauge).
import { tryEvaluate } from './expr.js';
import { iconSvg } from './icons.js';

const esc = x => String(x ?? '').replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
const r2 = n => Math.round(n * 100) / 100;

// Text in figures: a little TeX-lite, so labels can say v², Δx, θ or F₁ without a maths engine.
const SUP = { '0': '⁰', '1': '¹', '2': '²', '3': '³', '4': '⁴', '5': '⁵', '6': '⁶', '7': '⁷', '8': '⁸', '9': '⁹', '-': '⁻' };
const SUB = { '0': '₀', '1': '₁', '2': '₂', '3': '₃', '4': '₄', '5': '₅', '6': '₆', '7': '₇', '8': '₈', '9': '₉' };
const plain = s => String(s ?? '').replace(/\^\{?(-?\d+)\}?/g, (_, d) => [...d].map(ch => SUP[ch] || ch).join('')).replace(/_\{?(\d+)\}?/g, (_, d) => [...d].map(ch => SUB[ch] || ch).join(''));

export function niceStep(span, target = 5) {
  if (!(span > 0)) return 1;
  const raw = span / target, mag = Math.pow(10, Math.floor(Math.log10(raw))), f = raw / mag;
  return (f <= 1 ? 1 : f <= 2 ? 2 : f <= 2.5 ? 2.5 : f <= 5 ? 5 : 10) * mag;
}
export function sig3(v) {
  if (!Number.isFinite(v)) return '–';
  if (Math.abs(v) < 1e-9) return '0';
  const s = Number(v.toPrecision(3));
  return Math.abs(s) >= 1e5 || Math.abs(s) < 1e-3 ? s.toExponential(2) : String(s);
}

// Numbers that may be expressions of the parameters ("=4*cos(a)").
function num(v, P) {
  if (typeof v === 'number') return v;
  if (typeof v === 'string' && v.startsWith('=')) { const r = tryEvaluate(v.slice(1), P); return r === null ? NaN : r; }
  return Number(v);
}
const pt = (p, P) => [num(p[0], P), num(p[1], P)];
export function fill(text, P) {
  return String(text ?? '').replace(/\{([^{}]+)\}/g, (m, ex) => { const v = tryEvaluate(ex, P); return v === null ? m : sig3(v); });
}

// A thin line with a dot at its end, and a halo in the colour of the page, so that it shows on dark and on pale shapes.
function pointer(x, y, X, Y) { const l = `x1="${r2(x)}" y1="${r2(y)}" x2="${r2(X)}" y2="${r2(Y)}"`; return `<line class="pu-pin-halo" ${l}/><line class="pu-pin-line" ${l}/><circle class="pu-pin-tip" cx="${r2(X)}" cy="${r2(Y)}" r="3"/>`; }
// Coordinate mapping for the two figure types.
export function frame(spec) {
  const w = spec.w || 340, h = spec.h || 220;
  if (spec.type === 'plot') {
    const ml = spec.y && spec.y.label ? 50 : 38, mb = spec.x && spec.x.label ? 40 : 26, mt = 12, mr = 16;
    const x = spec.x, y = spec.y;
    const X = v => ml + (v - x.min) / (x.max - x.min) * (w - ml - mr);
    const Y = v => h - mb - (v - y.min) / (y.max - y.min) * (h - mt - mb);
    return { w, h, X, Y, box: { l: ml, r: w - mr, t: mt, b: h - mb }, scale: 1 };
  }
  const [x0, y0, x1, y1] = spec.view || [0, 0, 10, 6];
  if (spec.stretch) {
    // A strip diagram (a road, a track, a row of bars): not to scale up the page, so across and up each fill
    // the box. Positions along the strip are in metres; up the page, rows of about 18 px for each unit.
    const p = 10, sx = (w - 2 * p) / (x1 - x0), sy = (h - 2 * p) / (y1 - y0);
    return { w, h, X: v => p + (v - x0) * sx, Y: v => h - p - (v - y0) * sy, box: { l: p, r: w - p, t: p, b: h - p }, scale: Math.min(sx, sy) };
  }
  const pad = 10, s = Math.min((w - 2 * pad) / (x1 - x0), (h - 2 * pad) / (y1 - y0));
  const ox = (w - s * (x1 - x0)) / 2, oy = (h - s * (y1 - y0)) / 2;
  return { w, h, X: v => ox + (v - x0) * s, Y: v => h - oy - (v - y0) * s, box: { l: ox, r: w - ox, t: oy, b: h - oy }, scale: s };
}

function axes(spec, F) {
  const out = [], { x, y } = spec, { l, r, t, b } = F.box;
  const xs = x.step || niceStep(x.max - x.min), ys = y.step || niceStep(y.max - y.min);
  const grid = x.grid !== false && y.grid !== false;
  const first = (min, st) => Math.ceil(min / st - 1e-9) * st;
  for (let v = first(x.min, xs); v <= x.max + 1e-9; v += xs) {
    const px = r2(F.X(v));
    if (grid) out.push(`<line class="pu-fig-grid" x1="${px}" y1="${t}" x2="${px}" y2="${b}"/>`);
    if (x.ticks !== false) out.push(`<text class="pu-fig-tick" x="${px}" y="${b + 14}" text-anchor="middle">${esc(sig3(v))}</text>`);
  }
  for (let v = first(y.min, ys); v <= y.max + 1e-9; v += ys) {
    const py = r2(F.Y(v));
    if (grid) out.push(`<line class="pu-fig-grid" x1="${l}" y1="${py}" x2="${r}" y2="${py}"/>`);
    if (y.ticks !== false) out.push(`<text class="pu-fig-tick" x="${l - 5}" y="${py + 4}" text-anchor="end">${esc(sig3(v))}</text>`);
  }
  // Axis lines through zero when zero is inside the range, otherwise along the edges.
  const ax = x.min <= 0 && x.max >= 0 ? r2(F.X(0)) : l, ay = y.min <= 0 && y.max >= 0 ? r2(F.Y(0)) : b;
  out.push(`<line class="pu-fig-axis" x1="${l}" y1="${ay}" x2="${r}" y2="${ay}"/><line class="pu-fig-axis" x1="${ax}" y1="${t}" x2="${ax}" y2="${b}"/>`);
  if (x.label) out.push(`<text class="pu-fig-label" x="${r2((l + r) / 2)}" y="${F.h - 6}" text-anchor="middle">${esc(plain(x.label))}</text>`);
  if (y.label) out.push(`<text class="pu-fig-label" transform="translate(13 ${r2((t + b) / 2)}) rotate(-90)" text-anchor="middle">${esc(plain(y.label))}</text>`);
  return out.join('');
}

// While a figure is drawn, the space its labels need (estimated at about 0.6 em a character), so the view
// can widen and no label near the edge is cut off.
let EXTENT = null;
function reserve(x, y, text, anchor, size) {
  if (!EXTENT) return;
  const fs = size || 12.5, w = String(text).length * fs * 0.6 + 3;
  const x0 = anchor === 'end' ? x - w : anchor === 'middle' ? x - w / 2 : x;
  EXTENT.l = Math.min(EXTENT.l, x0 - 2); EXTENT.r = Math.max(EXTENT.r, x0 + w + 2);
  EXTENT.t = Math.min(EXTENT.t, y - fs * 0.85 - 2); EXTENT.b = Math.max(EXTENT.b, y + fs * 0.3 + 2);
}
function label(text, x, y, it, anchor = 'start') {
  if (text === undefined || text === null || text === '') return '';
  const dx = it.dx || 0, dy = it.dy || 0, a = it.anchor || anchor, t = plain(text);
  const cls = `pu-fig-text${it.c ? ' pu-t' + it.c : ''}${it.bold ? ' pu-fig-bold' : ''}`;
  reserve(x + dx, y + dy, t, a, it.big || it.size);
  return `<text class="${cls}" x="${r2(x + dx)}" y="${r2(y + dy)}" text-anchor="${a}"${it.size ? ` font-size="${it.size}"` : ''}${it.big || it.slant ? ` style="${it.big ? `font-size:${it.big}px;` : ''}${it.slant ? 'font-style:italic' : ''}"` : ''}>${esc(t)}</text>`;   // `big`: larger than the other labels, such as a formula; `slant`: a scientific name
}
// Labels sit beside a line or arrow, on its left (or `side: 'right'`), never on top of it.
function labelAt(it, pts, F, P, def = 'end') {
  if (!it.label) return '';
  const text = fill(it.label, P);
  const at = it.at || def;
  if (Array.isArray(at)) { const [x, y] = pt(at, P); return label(text, F.X(x), F.Y(y), it, it.anchor || 'middle'); }
  const S = pts.map(q => [F.X(q[0]), F.Y(q[1])]);
  if (S.length < 2) return label(text, S[0][0] + 7, S[0][1] - 7, it);
  let a, b, p;
  if (at === 'start') { a = S[0]; b = S[1]; p = a; }
  else if (at === 'mid') { const i = Math.max(0, Math.floor((S.length - 1) / 2)); a = S[i]; b = S[i + 1]; p = S.length === 2 ? [(a[0] + b[0]) / 2, (a[1] + b[1]) / 2] : (S.length % 2 ? S[i] : [(a[0] + b[0]) / 2, (a[1] + b[1]) / 2]); }
  else { a = S[S.length - 2]; b = S[S.length - 1]; p = b; }
  const len = Math.hypot(b[0] - a[0], b[1] - a[1]) || 1, d = [(b[0] - a[0]) / len, (b[1] - a[1]) / len];
  let n = [d[1], -d[0]];
  if (it.side === 'right') n = [-n[0], -n[1]];
  let x, y, anchor;
  if (at === 'end') { x = p[0] + d[0] * 9; y = p[1] + d[1] * 9; const o = Math.abs(d[0]) > 0.6 ? d : n; anchor = Math.abs(o[0]) > 0.6 ? (o[0] > 0 ? 'start' : 'end') : 'middle'; y += Math.abs(d[0]) > 0.6 ? 4 : (d[1] > 0 ? 12 : -2); }
  else {
    // Beside a sloping line, the corner of the text nearest the line needs more room than on a level or
    // upright one, whatever the font: up to 16 px out at 45°, 10 px for level and upright lines.
    const off = 10 + 12 * Math.abs(n[0] * n[1]);
    x = p[0] + n[0] * off; y = p[1] + n[1] * off; anchor = Math.abs(n[0]) > 0.6 ? (n[0] > 0 ? 'start' : 'end') : 'middle'; y += Math.abs(n[0]) > 0.6 ? 4 : (n[1] > 0 ? 11 : -1);
  }
  return label(text, x, y, it, it.anchor || anchor);
}
const pathOf = (pts, F) => pts.map((p, i) => `${i ? 'L' : 'M'}${r2(F.X(p[0]))} ${r2(F.Y(p[1]))}`).join(' ');
// A smooth curve through the points that never overshoots them (monotone in x), so a graph that only rises looks it.
function smoothPath(pts, F) {
  const P = pts.map(p => [F.X(p[0]), F.Y(p[1])]), n = P.length; if (n < 3) return pathOf(pts, F);
  const d = [], m = []; for (let i = 0; i < n - 1; i++) d.push((P[i + 1][1] - P[i][1]) / (P[i + 1][0] - P[i][0]));
  m[0] = d[0]; m[n - 1] = d[n - 2]; for (let i = 1; i < n - 1; i++) m[i] = d[i - 1] * d[i] <= 0 ? 0 : 2 * d[i - 1] * d[i] / (d[i - 1] + d[i]);
  return `M${r2(P[0][0])} ${r2(P[0][1])}` + P.slice(1).map((q, i) => { const p = P[i], h = (q[0] - p[0]) / 3; return ` C${r2(p[0] + h)} ${r2(p[1] + m[i] * h)} ${r2(q[0] - h)} ${r2(q[1] - m[i + 1] * h)} ${r2(q[0])} ${r2(q[1])}`; }).join('');
}
const HEX = /^#[0-9a-f]{6}$/i;
// A rounded curve through points in any order (Catmull-Rom), closed unless `open`.
function roundPath(pts, F, open) {
  const P = pts.map(p => [F.X(p[0]), F.Y(p[1])]), n = P.length, q = i => open ? P[Math.max(0, Math.min(n - 1, i))] : P[(i + n) % n];
  let d = `M${r2(P[0][0])} ${r2(P[0][1])}`;
  for (let i = 0; i < (open ? n - 1 : n); i++) { const [a, b, c, e] = [q(i - 1), q(i), q(i + 1), q(i + 2)]; d += `C${r2(b[0] + (c[0] - a[0]) / 6)} ${r2(b[1] + (c[1] - a[1]) / 6)} ${r2(c[0] - (e[0] - b[0]) / 6)} ${r2(c[1] - (e[1] - b[1]) / 6)} ${r2(c[0])} ${r2(c[1])}`; }
  return open ? d : d + 'Z';
}
const col = it => it.c || 1;

function arrowHead(x1, y1, x2, y2, size, c) {
  const a = Math.atan2(y2 - y1, x2 - x1), s = size;
  const p1 = [x2 - s * Math.cos(a - 0.42), y2 - s * Math.sin(a - 0.42)], p2 = [x2 - s * Math.cos(a + 0.42), y2 - s * Math.sin(a + 0.42)];
  return `<path class="pu-fill-solid pu-c${c}" d="M${r2(x2)} ${r2(y2)} L${r2(p1[0])} ${r2(p1[1])} L${r2(p2[0])} ${r2(p2[1])} Z"/>`;
}

function item(it, spec, F, P) {
  if (it.show !== undefined && !(num(it.show, P) > 0)) return '';
  const c = col(it);
  if (it.line) {
    const pts = it.line.map(p => pt(p, P));
    if (it.cls === 'grid') return `<path class="pu-fig-grid" d="${pathOf(pts, F)}"/>`;
    return `<path class="pu-stroke pu-c${c}${it.dash ? ' pu-dash' : ''}" stroke-width="${it.w || 2.5}" d="${it.smooth ? smoothPath(pts, F) : pathOf(pts, F)}"/>${labelAt(it, pts, F, P)}`;
  }
  if (it.curve) {
    const a = num(it.from ?? (spec.x ? spec.x.min : 0), P), b = num(it.to ?? (spec.x ? spec.x.max : 1), P), n = 60, pts = [];
    for (let i = 0; i <= n; i++) { const xv = a + (b - a) * i / n, yv = tryEvaluate(it.curve, { ...P, x: xv }); if (yv !== null) pts.push([xv, yv]); }
    return `<path class="pu-stroke pu-c${c}${it.dash ? ' pu-dash' : ''}" stroke-width="${it.w || 2.5}" d="${pathOf(pts, F)}"/>${labelAt(it, pts, F, P)}`;
  }
  if (it.points) {
    const pts = it.points.map(p => pt(p, P));
    return pts.map(p => `<circle class="pu-fill-solid pu-c${c}" cx="${r2(F.X(p[0]))}" cy="${r2(F.Y(p[1]))}" r="3.6"/>`).join('') + labelAt(it, pts, F, P);
  }
  if (it.area) {
    const pts = it.area.map(p => pt(p, P));
    if (/^#[0-9a-f]{6}$/i.test(it.color || '')) return `<path style="fill:${it.color}" d="${pathOf(pts, F)} Z"/>`;   // a colour that means something, such as the Moon's lit side
    return `<path class="pu-fill-soft pu-c${c}" d="${pathOf(pts, F)} Z"/>${labelAt(it, pts, F, P, 'mid')}`;
  }
  if (it.blob) {
    const pts = it.blob.map(p => pt(p, P)), d = roundPath(pts, F, it.open), e = HEX.test(it.edge || '') ? `stroke:${it.edge};stroke-width:${it.w || 2}` : '';
    if (it.open) return `<path class="pu-stroke pu-nofill pu-c${c}" style="${e || `stroke-width:${it.w || 2}`}" d="${d}"/>`;
    return `<path class="${HEX.test(it.color || '') ? '' : e ? 'pu-nofill' : `pu-fill-soft pu-c${c}`}" style="${HEX.test(it.color || '') ? `fill:${it.color};` : ''}${e}" d="${d}"/>`;
  }
  if (it.lead) { const [a, b] = it.lead.map(p => pt(p, P)); return `<g class="pu-pin">${pointer(F.X(a[0]), F.Y(a[1]), F.X(b[0]), F.Y(b[1]))}</g>`; }
  if (it.pin) {
    const a = pt(it.pin, P), b = it.to && pt(it.to, P), x = F.X(a[0]), y = F.Y(a[1]), R = 11.5; let to = '';
    if (EXTENT) { EXTENT.l = Math.min(EXTENT.l, x - R - 2); EXTENT.r = Math.max(EXTENT.r, x + R + 2); EXTENT.t = Math.min(EXTENT.t, y - R - 2); EXTENT.b = Math.max(EXTENT.b, y + R + 2); }
    if (b) { const X = F.X(b[0]), Y = F.Y(b[1]), L = Math.hypot(X - x, Y - y) || 1; to = pointer(x + (X - x) * R / L, y + (Y - y) * R / L, X, Y); }
    return `<g class="pu-pin ${esc(it.state || '')}"${it.live ? ` data-pu-pin="${it.n - 1}"` : ''}>${to}${it.live ? `<circle class="pu-pin-hit" cx="${r2(x)}" cy="${r2(y)}" r="${r2(it.hit || 21)}"/>` : ''}<circle class="pu-pin-no" cx="${r2(x)}" cy="${r2(y)}" r="${R}"/><text x="${r2(x)}" y="${r2(y + 4.5)}" text-anchor="middle">${it.n}</text></g>`;
  }
  if (it.arrow) {
    const [a, b] = it.arrow.map(p => pt(p, P));
    const x1 = F.X(a[0]), y1 = F.Y(a[1]), x2 = F.X(b[0]), y2 = F.Y(b[1]);
    if (Math.hypot(x2 - x1, y2 - y1) < 1) return '';
    const w = it.w || 3, head = 7 + w * 1.6, len = Math.hypot(x2 - x1, y2 - y1), k = Math.max(0, (len - head * 0.8) / len);
    return `<line class="pu-stroke pu-c${c}${it.dash ? ' pu-dash' : ''}" stroke-width="${w}" x1="${r2(x1)}" y1="${r2(y1)}" x2="${r2(x1 + (x2 - x1) * k)}" y2="${r2(y1 + (y2 - y1) * k)}"/>${arrowHead(x1, y1, x2, y2, head, c)}${labelAt(it, [a, b], F, P, it.at || 'mid')}`;
  }
  if (it.dot) {
    const p = pt(it.dot, P);
    return `<circle class="pu-fill-solid pu-c${c}" cx="${r2(F.X(p[0]))}" cy="${r2(F.Y(p[1]))}" r="${it.r || 4.5}"/>${labelAt(it, [p], F, P)}`;
  }
  if (it.text !== undefined) {
    const p = pt(it.at || [0, 0], P);
    return label(fill(it.text, P), F.X(p[0]), F.Y(p[1]), it, it.anchor || 'middle');
  }
  if (it.box) {
    const [x, y, w, h] = it.box.map(v => num(v, P));
    const X1 = F.X(x), Y1 = F.Y(y + h), W = F.X(x + w) - X1, H = F.Y(y) - Y1;
    return `<rect class="pu-stroke pu-c${c} ${it.fill ? 'pu-fill-soft' : 'pu-nofill'}${it.dash ? ' pu-dash' : ''}" stroke-width="${it.w || 2}" x="${r2(X1)}" y="${r2(Y1)}" width="${r2(W)}" height="${r2(H)}" rx="3"/>${it.label ? label(fill(it.label, P), X1 + W / 2, Y1 + H / 2 + 4, it, 'middle') : ''}`;
  }
  if (it.circle) {
    const [x, y, rr] = it.circle.map(v => num(v, P));
    return `<circle class="pu-stroke pu-c${c} ${it.fill ? 'pu-fill-soft' : 'pu-nofill'}${it.dash ? ' pu-dash' : ''}" stroke-width="${it.w || 2}" cx="${r2(F.X(x))}" cy="${r2(F.Y(y))}" r="${r2(rr * (F.scale || 1))}"/>${it.label ? label(fill(it.label, P), F.X(x), F.Y(y) + 4, it, 'middle') : ''}`;
  }
  if (it.ellipse) {
    const [x, y, rx, ry] = it.ellipse.map(v => num(v, P)), k = F.scale || 1;
    return `<ellipse class="pu-stroke pu-c${c} ${it.fill ? 'pu-fill-soft' : 'pu-nofill'}${it.dash ? ' pu-dash' : ''}" stroke-width="${it.w || 2}" cx="${r2(F.X(x))}" cy="${r2(F.Y(y))}" rx="${r2(rx * k)}" ry="${r2(ry * k)}"/>`;
  }
  if (it.arc) {
    const [cc, a1, a2, rr] = it.arc; const [cx, cy] = pt(cc, P), A1 = num(a1, P) * Math.PI / 180, A2 = num(a2, P) * Math.PI / 180, R = num(rr, P) * (F.scale || 1);
    const sx = F.X(cx) + R * Math.cos(A1), sy = F.Y(cy) - R * Math.sin(A1), ex = F.X(cx) + R * Math.cos(A2), ey = F.Y(cy) - R * Math.sin(A2);
    const large = Math.abs(A2 - A1) > Math.PI ? 1 : 0, sweep = A2 > A1 ? 0 : 1, mid = (A1 + A2) / 2;
    const tip = it.head ? arrowHead(ex + (A2 > A1 ? 1 : -1) * 6 * Math.sin(A2), ey + (A2 > A1 ? 1 : -1) * 6 * Math.cos(A2), ex, ey, 11, c) : '';
    return `${tip}<path class="pu-stroke pu-c${c}" stroke-width="${it.w || 1.6}" d="M${r2(sx)} ${r2(sy)} A${r2(R)} ${r2(R)} 0 ${large} ${sweep} ${r2(ex)} ${r2(ey)}"/>${it.label ? label(fill(it.label, P), F.X(cx) + (R + 10) * Math.cos(mid), F.Y(cy) - (R + 10) * Math.sin(mid) + 4, it, 'middle') : ''}`;
  }
  if (it.icon) {
    const p = pt(it.at || [0, 0], P), w = num(it.w || 40, P) * (F.scale || 1);
    return iconSvg(it.icon, F.X(p[0]), F.Y(p[1]), w, { flip: it.flip, rot: it.rot === undefined ? 0 : -num(it.rot, P), mid: it.mid, c });
  }
  if (it.gear) {
    // Teeth are spaced evenly round the rim; their size depends only on r ÷ teeth, so gears that mesh match.
    const [x, y, rr, nt, ang] = it.gear.map(v => num(v === undefined ? 0 : v, P)), N = Math.max(4, Math.round(nt)), R = rr * (F.scale || 1), cx = F.X(x), cy = F.Y(y), t = Math.min(R * 0.4, R * 2.6 / N), a0 = -(ang || 0) * Math.PI / 180, st = 2 * Math.PI / N, pts = [];
    for (let i = 0; i < N; i++) for (const [f, q] of [[-0.29, -1], [-0.16, 1], [0.16, 1], [0.29, -1]]) { const a = a0 + (i + f) * st, d = R + q * t * 0.8; pts.push([r2(cx + d * Math.cos(a)), r2(cy + d * Math.sin(a))]); }
    const spoke = [cx + (R - t * 1.6) * Math.cos(a0), cy + (R - t * 1.6) * Math.sin(a0)];
    return `<path class="pu-c${c} pu-stroke pu-fill-soft" stroke-width="1.8" d="M${pts.map(p => p.join(' ')).join('L')}Z"/><line class="pu-stroke pu-c${c}" stroke-width="3" x1="${r2(cx)}" y1="${r2(cy)}" x2="${r2(spoke[0])}" y2="${r2(spoke[1])}"/><circle class="pu-fill-solid pu-c${c}" cx="${r2(cx)}" cy="${r2(cy)}" r="4.5"/>`;
  }
  if (it.coil) {
    const [a, b] = it.coil.map(p => pt(p, P)), x1 = F.X(a[0]), y1 = F.Y(a[1]), x2 = F.X(b[0]), y2 = F.Y(b[1]), len = Math.hypot(x2 - x1, y2 - y1) || 1, u = [(x2 - x1) / len, (y2 - y1) / len], n = (it.n || 8) * 2, rr = it.r || 9, e = Math.min(6, len * 0.08), q = [[x1, y1], [x1 + u[0] * e, y1 + u[1] * e]];
    for (let i = 0; i < n; i++) { const s = e + (len - 2 * e) * (i + 0.5) / n, o = i % 2 ? -rr : rr; q.push([x1 + u[0] * s - u[1] * o, y1 + u[1] * s + u[0] * o]); }
    q.push([x2 - u[0] * e, y2 - u[1] * e], [x2, y2]);
    return `<path class="pu-stroke pu-c${c}" stroke-width="${it.w || 2}" d="M${q.map(p => r2(p[0]) + ' ' + r2(p[1])).join('L')}"/>`;
  }
  if (it.swatch) {
    const [x, y, w, h] = it.swatch.map(v => num(v, P)), X1 = F.X(x), Y1 = F.Y(y + h);
    return `<rect x="${r2(X1)}" y="${r2(Y1)}" width="${r2(F.X(x + w) - X1)}" height="${r2(F.Y(y) - Y1)}" style="fill:${/^#[0-9a-f]{6}$/i.test(it.color || '') ? it.color : '#888888'}"/>`;
  }
  if (it.rise) {
    const [a, b] = it.rise.map(p => pt(p, P));
    const X1 = F.X(a[0]), Y1 = F.Y(a[1]), X2 = F.X(b[0]), Y2 = F.Y(b[1]);
    // The run's label goes on the far side from the rise, unless that is the time axis and its numbers.
    const onAxis = spec.type === 'plot' && Math.abs(Y1 - F.box.b) < 3;
    const runY = Y1 + (Y2 < Y1 && !onAxis ? 15 : -7);
    return `<path class="pu-stroke pu-c${c} pu-dash" stroke-width="1.8" d="M${r2(X1)} ${r2(Y1)} L${r2(X2)} ${r2(Y1)} L${r2(X2)} ${r2(Y2)}"/>${it.run ? label(fill(it.run, P), (X1 + X2) / 2, runY, { ...it, dx: 0, dy: 0 }, 'middle') : ''}${it.riseLabel ? label(fill(it.riseLabel, P), X2 + 6, (Y1 + Y2) / 2 + 4, { ...it, dx: 0, dy: 0 }, 'start') : ''}`;
  }
  return '';
}

let uid = 0;
// fit: widen the view to take in labels near the edge. Drawings that redraw as the learner works (sliders,
// a dragged arrow) keep a fixed view instead, so they don't change size under the learner's hand.
export function figureSvg(spec, P = {}, fit = true) {
  const F = frame(spec);
  const id = 'pufig' + (++uid);
  const alt = fill(spec.alt || '', P);
  EXTENT = { l: 0, t: 0, r: F.w, b: F.h };
  const body = (spec.type === 'plot' ? axes(spec, F) : '') + (spec.items || []).map(it => item(it, spec, F, P)).join('');
  const e = EXTENT; EXTENT = null;
  const l = fit ? Math.floor(e.l) : 0, t = fit ? Math.floor(e.t) : 0, r = fit ? Math.ceil(e.r) : F.w, b = fit ? Math.ceil(e.b) : F.h;
  return `<svg class="pu-fig-svg" viewBox="${l} ${t} ${r - l} ${b - t}" role="img" aria-labelledby="${id}"><title id="${id}">${esc(alt)}</title>${body}</svg>`;
}

// A figure in the page: the drawing plus its caption.
export function figureHtml(spec, P = {}, fit = true) {
  if (!spec) return '';
  const cap = spec.caption ? `<figcaption>${esc(plain(fill(spec.caption, P)))}</figcaption>` : '';
  // Small diagrams stay small: at most 1.2 times their drawing size.
  return `<figure class="pu-fig${spec.wide ? ' wide' : ''}" style="max-width:${Math.round((spec.w || 340) * 1.2)}px">${figureSvg(spec, P, fit)}${cap}</figure>`;
}

// ---------- explorable figures: sliders that redraw the figure (no maths shown to the learner) ----------
// A slider's value in words: its number and unit, or a name when the choices are named (names: ['platform', 'train']).
export const paramText = (p, v) => p.names ? p.names[Math.round((v - p.min) / (p.step || 1))] : sig3(v) + (p.unit ? ' ' + p.unit : '');
export const exploreDefaults = ex => Object.fromEntries((ex.params || []).map(p => [p.id, p.value]));
export function readouts(ex, P) {
  return (ex.readout || []).map(r => `<span class="pu-xread"><b>${esc(plain(r.label))}</b> ${esc(sig3(tryEvaluate(r.expr, P) ?? NaN))}${r.unit ? ' ' + esc(r.unit) : ''}</span>`).join('');
}
export function exploreHtml(ex, key) {
  const P = exploreDefaults(ex);
  const sliders = (ex.params || []).map(p => `<label class="pu-xslider"><span>${esc(plain(p.label))}: <output data-pu-xout="${esc(p.id)}">${esc(paramText(p, p.value))}</output></span><input type="range" min="${p.min}" max="${p.max}" step="${p.step || 1}" value="${p.value}" data-pu-xparam="${esc(p.id)}" aria-label="${esc(plain(p.label))}"${p.names ? ` aria-valuetext="${esc(paramText(p, p.value))}"` : ''}></label>`).join('');
  return `<div class="pu-explore" data-pu-explore="${esc(key)}"><div class="eyebrow">TRY IT</div>${ex.title ? `<h3>${esc(ex.title)}</h3>` : ''}${ex.text ? `<p class="small">${esc(ex.text)}</p>` : ''}<div class="pu-xfig">${figureHtml(ex.figure, P, false)}</div><div class="pu-xcontrols">${sliders}</div><div class="pu-xreadouts" aria-live="polite">${readouts(ex, P)}</div></div>`;
}
