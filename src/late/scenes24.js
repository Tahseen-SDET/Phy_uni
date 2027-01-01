// Biology, the unit on cells: from a leaf down to a ribosome (C1), a microscope to use (T1), two lenses in a row (A1), a cell
// that divides (C4), and two dots that merge (A2). The numbers are those of src/app/engine/bio2.js.
import { twoPanels, axes, curve, fmt } from './frame.js';
import { say, tone, shape2, C1, C2, C3, C4, C5, BLUE, ORANGE, PURPLE, TEAL } from './kit.js';
import { long, widthOf, underOf, enlarged, across, cellCm, toolFor, TOOLS, objOf, sampleOf, total, field, inView, blurOf, lightOf, viewWords, mObj, mEye, power, midMm, seenMm, finest, gapSeen, fits, isMeiosis, perCell, newCells, combos, stage, gapOf, limit, dip, areTwo, like, shadeAt } from '../app/engine/bio2.js';
import { blob, oval, nucleus, mito, chloro, ACYT, ACYTE, CYT, CYTE, WALL, WALLF, VAC, VACE, NUC, NUCE } from './bio.js';

const frac = v => v - Math.floor(v), rnd = (i, k) => frac(Math.sin(i * 12.9898 + k * 78.233) * 43758.5453), head = (g, s) => say(g, s, 20, 18, ink, 'left', 14, '900');
const GREEN = '#0b6b52', RUST = '#b23a4c', INDIGO = '#2b5fc0', clamp = (v, a = 0, b = 1) => Math.max(a, Math.min(b, v)), ease = v => { const u = clamp(v); return u * u * (3 - 2 * u); }, mix = (a, b, u) => a + (b - a) * u;
const many = v => v >= 9.95 ? String(Math.round(v)).replace(/\B(?=(\d{3})+(?!\d))/g, ',') : fmt(v);
const ring = (g, x, y, r, inside, edge = '#33415c', w = 5) => { g.save(); g.beginPath(); g.arc(x, y, r, 0, 7); g.clip(); inside(); g.restore(); g.beginPath(); g.arc(x, y, r, 0, 7); g.strokeStyle = edge; g.lineWidth = w; g.stroke(); };
const plate = (g, s, x, y, c = ink, size = 13) => { g.font = `900 ${size}px system-ui, sans-serif`; const w = Math.min(420, g.measureText(s).width + 16); rect(g, x - w / 2, y - 10, w, 20, tone('#ffffffe6', '#0f1b33e6'), 6); say(g, s, x, y + 1, c, 'center', size, '900'); };

// ---------- C1: from a leaf down to a ribosome ----------
// Everything is drawn at its true size around one point of the sample: S pixels for a metre.
function bricks(g, S, R, w, h, line0, colour) {          // cells side by side, like a wall
  const W = w * S, H = h * S; if (W < 3) return; g.beginPath();
  const j0 = Math.floor(-R / H) - 1, j1 = Math.ceil(R / H) + 1, i0 = Math.floor(-R / W) - 2, i1 = Math.ceil(R / W) + 2;
  for (let j = j0; j <= j1; j++) { const y = (j - 0.35) * H; g.moveTo(-R, y); g.lineTo(R, y); for (let i = i0; i <= i1; i++) { const x = (i + (j & 1 ? 0.5 : 0) - 0.3) * W; g.moveTo(x, y); g.lineTo(x, y + H); } }
  g.strokeStyle = colour; g.lineWidth = Math.max(0.6, line0 * S); g.stroke();
}
function net(g, d, R) {                                   // the finest veins, an uneven mesh
  const n = Math.min(24, Math.ceil(R / d) + 2), V = (i, j) => [(i + 0.62 * rnd(i * 31 + j * 57, 1)) * d, (j + 0.62 * rnd(i * 31 + j * 57, 2)) * d]; g.beginPath();
  for (let i = -n; i <= n; i++) for (let j = -n; j <= n; j++) { const a = V(i, j); if (rnd(i * 13 + j * 7, 3) < 0.86) { g.moveTo(...a); g.lineTo(...V(i + 1, j)); } if (rnd(i * 17 + j * 5, 4) < 0.8) { g.moveTo(...a); g.lineTo(...V(i, j + 1)); } }
  g.strokeStyle = '#7db765'; g.lineWidth = Math.max(0.8, d * 0.05); g.stroke();
}
function ribosomes(g, S, R, gap = 9e-8, inside = () => true) {
  const d = gap * S; if (d < 7) return; const n = Math.ceil(R / d) + 1, r = 1.25e-8 * S;
  for (let i = -n; i <= n; i++) for (let j = -n; j <= n; j++) { const k = i * 31 + j * 57, x = (i + 0.7 * rnd(k, 1) - 0.1) * d, y = (j + 0.7 * rnd(k, 2) - 0.1) * d; if (rnd(k, 3) > 0.62 || !inside(x, y)) continue; circ(g, x, y + r * 0.35, r, '#5b6f96', r > 7 ? '#33415c' : null); if (r > 5) circ(g, x, y - r * 0.75, r * 0.72, '#8ea3cc', '#33415c'); }
}
// Two sheets of rough ER with their ribosomes, for views of a few micrometres and less.
function sheets(g, S, R) {
  const um = S / 1e6; if (um < 24) return; for (const [y0, k] of [[-0.3, 1], [0.34, -1]]) { const pts = []; for (let i = -4; i <= 4; i++) { const x = i * Math.min(0.5 * um, R / 3.4); pts.push([x, (y0 + 0.045 * Math.sin(x / um * 7 + k)) * um]); } blob(g, pts, null, '#6d95d6', Math.max(2, 0.03 * um), true); const n = Math.min(40, Math.ceil(R / (0.055 * um))); for (let i = -n; i <= n; i++) { const x = i * 0.055 * um; circ(g, x, (y0 + 0.045 * Math.sin(x / um * 7 + k)) * um - 0.026 * um, 0.0125 * um, '#5b6f96', um > 500 ? '#33415c' : null); } }
}
function sampleLeaf(g, S, R) {
  const mm = S / 1e3, um = S / 1e6;
  if (S * 0.08 < 2600) { rect(g, -R, -R, 2 * R, 2 * R, '#f3efe2'); blob(g, [[-38, 2], [-26, -15], [-4, -21], [20, -15], [38, 0], [20, 16], [-4, 21], [-26, 15]].map(([x, y]) => [(x + 5) * mm, (y - 3) * mm]), '#86c26a', '#3f7f32', 2.5); } else rect(g, -R, -R, 2 * R, 2 * R, um * 30 > 90 ? CYT : '#a6d68c');
  if (mm < 120) { g.globalAlpha = clamp(1.6 - mm / 90); const L = (a, b, c, d, w) => line(g, a * mm, b * mm, c * mm, d * mm, '#5d9c48', Math.max(1, w * mm)); L(-33, -3, 42, -3, 1); for (let i = -4; i <= 5; i++) { L(i * 7, -3, i * 7 + 8, 10 - Math.abs(i), 0.4); L(i * 7, -3, i * 7 + 8, -16 + Math.abs(i), 0.4); } g.globalAlpha = 1; }
  if (mm > 18 && mm < 420) { g.globalAlpha = clamp((mm - 18) / 30) * 0.8; net(g, mm * 0.9, R); g.globalAlpha = 1; }
  if (um * 50 >= 3) { g.globalAlpha = clamp((um * 50 - 3) / 8); bricks(g, S, R, 50e-6, 34e-6, 1.6e-6, um * 50 > 60 ? WALL : '#6aa653'); g.globalAlpha = 1; }
  if (um * 50 > 22 && um * 50 <= 40) {                   // many small cells: a few green grains in each are enough
    const W = 50 * um, H = 34 * um, n = Math.ceil(R / W) + 1, m = Math.ceil(R / H) + 1;
    for (let j = -m; j <= m; j++) for (let i = -n - 1; i <= n; i++) for (const [a, b] of [[0.16, 0.2], [0.45, 0.12], [0.3, 0.86], [0.66, 0.84], [0.86, 0.42]]) circ(g, (i + (j & 1 ? 0.5 : 0) - 0.3 + a) * W, (j - 0.35 + b) * H, 0.07 * W, '#4f9a3a');
  }
  if (um * 50 > 40) {                                    // what is inside the nearest cells
    const W = 50 * um, H = 34 * um, n = Math.min(4, Math.ceil(R / W) + 1);
    for (let j = -Math.min(5, Math.ceil(R / H) + 1); j <= Math.min(5, Math.ceil(R / H) + 1); j++) for (let i = -n - 1; i <= n; i++) {
      const x0 = (i + (j & 1 ? 0.5 : 0) - 0.3) * W, y0 = (j - 0.35) * H, me = i === 0 && j === 0;
      blob(g, oval(x0 + 0.62 * W, y0 + 0.52 * H, 0.25 * W, 0.27 * H, 0, 10, 0.05, i * 3 + j), VAC, VACE, Math.max(1, 0.4 * um));
      if (um < 12) nucleus(g, x0 + 0.86 * W, y0 + 0.24 * H, 4 * um);
      for (let q = 0; q < 7; q++) { const a = [[0.14, 0.14], [0.36, 0.1], [0.6, 0.11], [0.3, 0.9], [0.55, 0.9], [0.8, 0.88], [0.93, 0.6]][q]; if (!me || q) chloro(g, x0 + a[0] * W, y0 + a[1] * H, q > 5 ? 80 : 4 * q, 2.6 * um / 18); }
    }
  }
  if (um * 5 > 30) { const k = 2.6 * um / 18, c = [-2.6 * um, -1.4 * um]; if (um < 60) chloro(g, c[0], c[1], -12, k); else { blob(g, oval(c[0], c[1], 2.6 * um, 1.45 * um, -12, 14), '#7cc35e', '#3f7f32', 3); for (let q = -2; q <= 2; q++) for (let s = -3; s <= 3; s++) { const x = c[0] + q * 0.9 * um, y = c[1] + (s * 0.07 - q * 0.18) * um; rect(g, x - 0.28 * um, y - 0.025 * um, 0.56 * um, 0.05 * um, '#3f7f32', 2); } } mito(g, 1.9 * um, 1.1 * um, 20, 1.1 * um / 17); }
  sheets(g, S, R); if (um > 40) ribosomes(g, S, R, 1.3e-7);
}
function sampleCheek(g, S, R) {
  const um = S / 1e6; rect(g, -R, -R, 2 * R, 2 * R, um * 60 > 200 ? ACYT : '#f2a9a4');
  if (um < 0.012) { for (let i = 0; i < 26; i++) { const x = (rnd(i, 1) - 0.5) * 2 * R, y = (rnd(i, 2) - 0.5) * 2 * R; blob(g, [[x - 16, y], [x, y - 3], [x + 16, y + 1]], null, '#f9cfcb', 3, true); } return; }
  const W = 56 * um, n = Math.min(26, Math.ceil(R / W) + 1);
  if (W >= 4) { g.globalAlpha = clamp((W - 3) / 8); for (let j = -n; j <= n; j++) for (let i = -n; i <= n; i++) { const k = i * 13 + j * 37, x = (i + (j & 1 ? 0.5 : 0) + 0.16 * (rnd(k, 1) - 0.5)) * W - 0.22 * W, y = (j * 0.86 + 0.12 * (rnd(k, 2) - 0.5)) * W + 0.2 * W; if (Math.hypot(x, y) > R + W) continue; if (W > 16) blob(g, oval(x, y, 0.55 * W, 0.47 * W, 30 * rnd(k, 3), 9, 0.07, k), '#fbdccf', '#cc7f6d', Math.max(1, 0.5 * um)); circ(g, x + 0.05 * W, y, Math.max(1, 0.08 * W), '#8a68c4'); } g.globalAlpha = 1; }
  if (um * 60 > 200) { nucleus(g, 15 * um, -11 * um, 4.5 * um); for (let i = 0; i < 9; i++) { const a = i * 0.72, d = (5 + 11 * rnd(i, 1)) * um; if (um < 30) mito(g, d * Math.cos(a) - 2 * um, d * Math.sin(a), 50 * i, 1 * um / 17); } }
  if (um * 2 > 16) { mito(g, -2.6 * um, 1.2 * um, 25, 1.2 * um / 17); for (let i = 0; i < 3; i++) blob(g, oval((2.6 + 1.7 * i) * um, (-3.2 + 1.3 * i) * um, 0.95 * um, 0.38 * um, 40 * i, 10), '#8fc9a8', '#3f8f6a', Math.max(1.2, 0.07 * um)); }
  sheets(g, S, R); if (um > 40) ribosomes(g, S, R, 1.3e-7);
}
function sampleCurd(g, S, R) {
  const um = S / 1e6; rect(g, -R, -R, 2 * R, 2 * R, um > 300 ? '#dff1e6' : '#fbf8ee');
  if (um < 0.03) { for (let i = 0; i < 18; i++) { const x = (rnd(i, 1) - 0.5) * 2 * R, y = (rnd(i, 2) - 0.5) * 2 * R; blob(g, oval(x, y, 30 + 30 * rnd(i, 3), 16 + 14 * rnd(i, 4), 40 * rnd(i, 5), 9, 0.1, i), '#ffffff', '#e6e0cc', 2); } return; }
  if (um < 60) { const d = 9 * um, n = Math.min(40, Math.ceil(R / d) + 1); g.globalAlpha = clamp((d - 1.2) / 4); for (let j = -n; j <= n; j++) for (let i = -n; i <= n; i++) { const k = i * 17 + j * 41, x = (i + rnd(k, 1)) * d + 3 * um, y = (j + rnd(k, 2)) * d + 3 * um; if (rnd(k, 3) < 0.4) circ(g, x, y, (0.8 + 1.4 * rnd(k, 4)) * um, '#f7e7ae', d > 12 ? '#dcc26a' : null); } g.globalAlpha = 1; }
  const rod = (x, y, a, w, h) => { blob(g, oval(x, y, w * um, h * um, a, 12), '#bfe3cd', '#3f8f6a', Math.max(1, 0.06 * um)); if (um > 24) blob(g, [[-0.5, 0], [-0.25, -0.35], [0, 0.3], [0.3, -0.3], [0.5, 0.1]].map(([u, v]) => { const t = a * Math.PI / 180, q = u * w * um, z = v * h * um; return [x + q * Math.cos(t) - z * Math.sin(t), y + q * Math.sin(t) + z * Math.cos(t)]; }), null, '#8a68c4', Math.max(1.5, 0.09 * um), true); };
  if (um * 2 > 3 && um < 400) { const c = 5.5 * um, n = Math.min(20, Math.ceil(R / c) + 1); for (let j = -n; j <= n; j++) for (let i = -n; i <= n; i++) { const k = i * 19 + j * 23; if (!i && !j || Math.hypot(i, j) * c > R + 2 * c) continue; const x = (i + 0.5 * rnd(k, 1)) * c, y = (j + 0.5 * rnd(k, 2)) * c; if (rnd(k, 3) < 0.45) rod(x, y, 180 * rnd(k, 4), 1, 0.35); else for (let q = 0; q < 4; q++) circ(g, x + q * 0.8 * um * Math.cos(k), y + q * 0.8 * um * Math.sin(k), 0.42 * um, '#bfe3cd', um > 6 ? '#3f8f6a' : null); } }
  rod(0.25 * um, 0.05 * um, 15, 1, 0.38); if (um > 60) ribosomes(g, S, R, 7e-8, (x, y) => Math.pow((x / um - 0.25) / 0.88, 2) + Math.pow((y / um - 0.05 - 0.26 * (x / um - 0.25)) / 0.3, 2) < 1);
}
const LADDER = [[0.08, 'leaf'], [3e-3, 'ant'], [5e-5, 'leaf cell'], [8e-6, 'red blood cell'], [2e-6, 'bacterium'], [1e-7, 'virus'], [2.5e-8, 'ribosome']];
export const zoom = twoPanels('zoom', {
  chips: p => [[`${long(widthOf(p))} from side to side`, long(widthOf(p)), C1], [`Enlarged ${many(enlarged(p))} times`, `× ${many(enlarged(p))}`, C5], [`Needs ${TOOLS[toolFor(p)]}`, ['your eye', 'light microscope', 'electron microscope'][toolFor(p)], [C4, C3, C2][toolFor(p)]]],
  a(g, p) {
    head(g, `ONE VIEW OF ${underOf(p).name.toUpperCase()}`); const R = 116, S = 2 * R / widthOf(p);
    ring(g, 220, 152, R, () => { g.translate(220, 152); [sampleLeaf, sampleCheek, sampleCurd][Math.round(p.what)](g, S, R); });
    line(g, 104, 280, 336, 280, ink, 2); line(g, 104, 274, 104, 286, ink, 2); line(g, 336, 274, 336, 286, ink, 2); plate(g, long(widthOf(p)), 220, 280);
  },
  b(g, p) {
    head(g, 'HOW SMALL IS SMALL?'); const Y = m => 44 + 218 * (-1 - Math.log10(m)) / 7, x = 84, w = widthOf(p);
    line(g, x, 40, x, 266, '#8a9bb8', 2); for (let i = 0; i <= 7; i++) { const m = Math.pow(10, -1 - i); line(g, x - 6, Y(m), x + 6, Y(m), '#8a9bb8', 2); say(g, long(m), x - 11, Y(m) + 1, muted, 'right', 12, '800'); }
    for (const [m, n] of LADDER) { circ(g, x, Y(m), 4.5, TEAL); say(g, n, x + 13, Y(m) + 1, ink, 'left', 12.5, '800'); }
    [['eye', 1e-4, GREEN], ['light', 2e-7, PURPLE], ['electrons', 1e-8, ORANGE]].forEach(([n, m, c], i) => { const bx = 206 + i * 56, on = i >= toolFor(p); rect(g, bx, 62, 26, Y(m) - 62, on ? c : tone('#d5dceb', '#33415c'), 6); say(g, n, bx + 13, 27, on ? c : muted, 'center', 12.5, '900'); });
    circ(g, x, Y(w), 8, tone('#ffffff', '#14233f'), RUST); circ(g, x, Y(w), 3.5, RUST); line(g, 192, Y(w), 354, Y(w), RUST, 2, [6, 4]); say(g, 'your view', 358, Math.max(47, Y(w) + 1), RUST, 'left', 13, '900');
    const c = cellCm(p), n = underOf(p).cell; say(g, c >= 200 ? `One view shows only a small part of ${n}` : `${n[0].toUpperCase() + n.slice(1)} is ${c >= 1 ? `${fmt(c)} cm` : `${fmt(c * 10)} mm`} long in this picture`, 220, 284, ink, 'center', 13.5, '900');
  },
  msg: p => ['You can see this with your own eyes. Single cells are still too small.', 'A light microscope shows cells, and the largest parts inside them.', 'Light is too coarse for this. An electron microscope shows it.'][toolFor(p)]
});

// ---------- T1: a microscope to use ----------
function stand(g, p) {
  const o = Math.round(p.obj), dy = (50 - p.focus) * 0.34, METAL = '#8fa0bd', DARK = '#33415c', lit = clamp(p.light / 100);
  blob(g, [[70, 262], [74, 246], [150, 240], [226, 246], [230, 262], [150, 264]], '#4b5d80', DARK, 2);                     // base
  blob(g, [[182, 246], [206, 232], [222, 180], [216, 120], [188, 84], [176, 92], [194, 128], [196, 176], [180, 222], [160, 244]], '#6b7fa6', DARK, 2);   // arm
  g.globalAlpha = 0.15 + 0.7 * lit; shape2(g, [[134, 230], [146, 230], [155, 178], [125, 178]], '#ffe27a'); g.globalAlpha = 1; rect(g, 122, 226, 36, 16, '#2b3a59', 5); circ(g, 140, 228, 7, lit > 0.05 ? '#ffd84d' : '#8a93a8', DARK);
  rect(g, 84, 172, 112, 9, '#3b4a6b', 3); rect(g, 112, 168, 56, 3.5, '#bfe0f2'); rect(g, 92, 165, 20, 4, METAL, 2); rect(g, 168, 165, 20, 4, METAL, 2); rect(g, 126, 182, 28, 7, METAL, 2);   // stage, slide, clips, condenser
  g.save(); g.translate(0, dy); rect(g, 128, 60, 24, 62, '#4b5d80', 4); rect(g, 131, 40, 18, 24, '#2b3a59', 4); rect(g, 127, 35, 26, 8, '#1d2942', 3); blob(g, [[118, 122], [140, 116], [162, 122], [158, 134], [140, 138], [122, 134]], METAL, DARK, 2);
  const L = [14, 18, 26]; rect(g, 133, 134, 14, L[o], '#c9d3e6', 3); rect(g, 133, 138, 14, 4, ['#d94a4a', '#e6c229', '#3f8fdc'][o]); [0, 1, 2].filter(i => i !== o).forEach((i, k) => { g.save(); g.translate(k ? 158 : 122, 128); g.rotate(k ? -0.9 : 0.9); rect(g, -5, 2, 10, L[i] * 0.7, '#c9d3e6', 3); rect(g, -5, 5, 10, 3, ['#d94a4a', '#e6c229', '#3f8fdc'][i]); g.restore(); }); g.restore();
  circ(g, 205, 196, 13, METAL, DARK); circ(g, 205, 196, 7, '#c9d3e6', DARK);
  const tag = (s, x, y, a, b) => { line(g, x - 3, y, a, b, muted, 1.4); say(g, s, x, y + 1, ink, 'left', 12.5, '800'); };
  tag('eyepiece, 10×', 246, 46, 155, 40 + dy); tag(`objective, ${objOf(p)}×`, 246, 92, 150, 146 + dy); tag('slide', 246, 138, 168, 170); tag('focus knob', 246, 184, 219, 194); tag('lamp', 246, 226, 158, 232);
}
function field2(g, p, R) {
  const S = 2 * R / field(p), onion = Math.round(p.sample) === 0, c = sampleOf(p).size * S;   // px per mm
  if (onion) { const H = c * 0.3, n = Math.ceil(R / c) + 2, m = Math.ceil(R / H) + 1; for (let j = -m; j <= m; j++) for (let i = -n; i <= n; i++) { const k = i * 7 + j * 29, x = (i + (j & 1 ? 0.45 : 0) - 0.5 + 0.06 * rnd(k, 1)) * c, y = (j - 0.5) * H; g.strokeStyle = '#a0507c'; g.lineWidth = Math.max(0.8, c * 0.012); g.strokeRect(x, y, c, H); if (c > 14) circ(g, x + c * (0.25 + 0.5 * rnd(k, 2)), y + H * (0.3 + 0.4 * rnd(k, 3)), Math.max(1.3, c * 0.034), '#b03a78'); } }
  else { const n = Math.round(Math.min(150, 2.2 * (R / c) * (R / c) + 3)); for (let i = 0; i < n; i++) { const a = i * 2.4, d = R * 1.05 * Math.sqrt((i + 0.4) / n), x = d * Math.cos(a), y = d * Math.sin(a); blob(g, oval(x, y, c * 0.5, c * 0.41, 90 * rnd(i, 1), 9, 0.1, i), '#b9d3f2', '#5b86bf', Math.max(0.7, c * 0.02)); circ(g, x + c * 0.05, y, Math.max(1.1, c * 0.085), '#2b4f92'); } }
}
export const scope = twoPanels('scope', {
  chips: p => [[`Enlarged ${total(p)} times`, `× ${total(p)}`, C5], [`View ${fmt(field(p))} mm wide`, `${fmt(field(p))} mm wide`, C1], [`The picture is ${viewWords(p)}`, viewWords(p), viewWords(p) === 'sharp and clear' ? C4 : C2]],
  a(g, p) { head(g, 'THE MICROSCOPE'); stand(g, p); },
  b(g, p) {
    head(g, 'WHAT YOU SEE'); const R = 116, b = Math.min(14, blurOf(p) * [0.35, 0.5, 0.9][Math.round(p.obj)]), q = lightOf(p), paper = Math.round(p.sample) ? '#eef4fb' : '#fbeef4';
    ring(g, 146, 156, R, () => {
      rect(g, 30, 40, 232, 232, paper); g.translate(146, 156); if (b < 0.4) field2(g, p, R); else for (let i = 0; i < 9; i++) { const a = i / 9 * 6.283, d = i % 3 ? b : b * 0.5; g.save(); g.globalAlpha = 0.16; g.translate(d * Math.cos(a), d * Math.sin(a)); field2(g, p, R); g.restore(); }
      g.globalAlpha = 1; if (q < -8) rect(g, -R, -R, 2 * R, 2 * R, `rgba(10,14,26,${clamp(-(q + 8) / 70, 0, 0.93)})`); if (q > 14) rect(g, -R, -R, 2 * R, 2 * R, `rgba(255,255,255,${clamp((q - 14) / 62, 0, 0.94)})`);
    }, '#1d2942', 8);
    const n = inView(p); say(g, 'from side to side', 352, 62, muted, 'center', 12.5, '800'); say(g, `${fmt(field(p))} mm`, 352, 84, INDIGO, 'center', 19, '900'); say(g, Math.round(p.sample) ? 'one cheek cell' : 'one onion cell', 352, 124, muted, 'center', 12.5, '800'); say(g, `${fmt(sampleOf(p).size)} mm`, 352, 146, INDIGO, 'center', 19, '900');
    say(g, 'cells side by side', 352, 186, muted, 'center', 12.5, '800'); say(g, n >= 10 ? String(Math.round(n)) : fmt(n, n % 1 > 0.05 ? 1 : 0), 352, 210, RUST, 'center', 22, '900'); const ok = viewWords(p) === 'sharp and clear'; say(g, ok ? 'sharp: now you can count' : blurOf(p) ? 'turn the focus knob' : q < 0 ? 'give it more light' : 'take some light away', 352, 250, ok ? GREEN : RUST, 'center', 12.5, '900');
  },
  msg: p => `Ten times the lens, a tenth of the view. ${objOf(p) === 40 ? 'At 40× the focus is very fine, and more light is needed.' : 'Begin with the weakest lens, then turn to a stronger one.'}`
});

// ---------- A1: two lenses in a row ----------
const lensAt = (g, x, h, c, y = 132) => { blob(g, [[x, y - h], [x + 7, y - h * 0.5], [x + 9, y], [x + 7, y + h * 0.5], [x, y + h], [x - 7, y + h * 0.5], [x - 9, y], [x - 7, y - h * 0.5]], tone('#cfe6fbcc', '#3a5f8acc'), c, 2); };
const upArrow = (g, x, y0, y1, c, w = 4) => { const d = Math.sign(y1 - y0); line(g, x, y0, x, y1 - d * 5, c, w); shape2(g, [[x - 6, y1 - d * 9], [x + 6, y1 - d * 9], [x, y1]], c); };
export const lenses = twoPanels('lenses', {
  chips: p => [[`Objective ${mObj(p)}×, eyepiece ${mEye(p)}×`, `${mObj(p)}× and ${mEye(p)}×`, C1], [`Together ${many(power(p))} times`, `× ${many(power(p))}`, C5], [fits(p) < 0 ? 'The eye misses details' : fits(p) ? 'Larger, but no sharper' : 'A good pair', fits(p) < 0 ? 'eye misses details' : fits(p) ? 'no sharper' : 'a good pair', fits(p) ? C2 : C4]],
  a(g, p, t) {
    head(g, 'THE WAY OF THE LIGHT'); const ax = 132, i = Math.round(p.obj), j = Math.round(p.eye), xo = 122, f = 38, m = [1.35, 1.75, 2.3, 2.7][i], u = f * (1 + 1 / m), v = f * (1 + m), h = 9, xi = xo + v, fe = [92, 78, 68, 60][j], xv = 20; let s = fe * 0.8; for (let q = 0; q < 30; q++) s = 1 / (1 / fe + 1 / (xi + s - xv));
    const X = xi + s, L = X - xv, M2 = L / s, yo = ax - h, yi = ax + h * m, yv = ax + h * m * M2;
    line(g, 8, ax, 432, ax, '#8a9bb8', 1.5, [7, 5]); const ray = (pts, c, dash) => { for (let k = 1; k < pts.length; k++) line(g, ...pts[k - 1], ...pts[k], c, dash ? 1.5 : 2.2, dash ? [5, 5] : []); };
    const r1 = [[xo - u, yo], [xo, yo], [xi, yi]], r2 = [[xo - u, yo], [xi, yi]];                       // parallel, then through the focus; through the middle of the lens
    const slope = (a, b) => (b[1] - a[1]) / (b[0] - a[0]), go = q => { const k = slope(q[q.length - 2], q[q.length - 1]), y = yi + k * (X - xi), out = (y - yv) / (X - xv), x2 = Math.min(430, X + 90); return [...q, [X, y], [x2, y + out * (x2 - X)]]; };
    const a1 = go(r1), a2 = go(r2); g.globalAlpha = 0.55; ray([a1[3], [xv, yv]], ORANGE, true); ray([a2[2], [xv, yv]], ORANGE, true); g.globalAlpha = 1; ray(a1, '#e0a91b'); ray(a2, '#e0a91b');
    for (const q of [a1, a2]) { const len = q.slice(1).map((c, k) => Math.hypot(c[0] - q[k][0], c[1] - q[k][1])), all = len.reduce((a, b) => a + b, 0); for (let n = 0; n < 4; n++) { let d = frac(t * 0.16 + n / 4) * all, k = 0; while (k < len.length - 1 && d > len[k]) d -= len[k++]; const w = d / len[k]; circ(g, mix(q[k][0], q[k + 1][0], w), mix(q[k][1], q[k + 1][1], w), 3.4, '#ffcf3f', '#b98b12'); } }
    lensAt(g, xo, 40, BLUE); lensAt(g, X, 84, BLUE); upArrow(g, xo - u, ax, yo, RUST, 3.5); upArrow(g, xi, ax, yi, GREEN); upArrow(g, xv, ax, yv, ORANGE, 5);
    say(g, 'object', xo - u - 6, ax - 24, RUST, 'center', 12.5, '900'); say(g, 'objective', xo, 78, INDIGO, 'center', 12.5, '900'); say(g, 'eyepiece', X, 38, INDIGO, 'center', 12.5, '900'); plate(g, 'image in the tube', xi - 14, ax - 16, GREEN, 12); plate(g, 'what you see', xv + 60, Math.min(284, yv + 12), '#a8501f', 12.5);
    const ex = Math.min(426, X + 86); blob(g, oval(ex - 2, a1[4][1] * 0.5 + a2[3][1] * 0.5, 9, 13, 0, 10), '#ffffff', '#33415c', 2); circ(g, ex - 6, a1[4][1] * 0.5 + a2[3][1] * 0.5, 4, '#33415c');
  },
  b(g, p) {
    head(g, 'HOW LARGE?'); const um = v => long(v * 1e-6), X = v => 30 + 380 * (Math.log10(v) + 7) / 8, rows = [['object', p.size * 1e-6, RUST], ['image in the tube: real, upside down', midMm(p) * 1e-3, GREEN], ['what you see: virtual', seenMm(p) * 1e-3, ORANGE]];
    line(g, 30, 176, 410, 176, '#8a9bb8', 2); for (const m of [1e-7, 1e-6, 1e-5, 1e-4, 1e-3, 1e-2, 1e-1, 1]) { line(g, X(m), 171, X(m), 181, '#8a9bb8', 2); say(g, long(m), X(m), 192, muted, 'center', 10.5, '800'); }
    rows.forEach(([n, m, c], i) => { const y = 54 + i * 42; say(g, `${n}: ${long(m)}`, 30, y - 12, ink, 'left', 12.5, '850'); rect(g, 30, y, Math.max(6, X(m) - 30), 13, c, 5); });
    say(g, `This objective parts points that are ${um(finest(p))} apart.`, 220, 222, ink, 'center', 13, '850'); say(g, `You see them ${fmt(gapSeen(p), 2)} mm apart.`, 220, 243, ink, 'center', 13, '850');
    const q = fits(p); say(g, q < 0 ? 'Less than 0.1 mm: take a stronger eyepiece' : q ? 'Far more than the 0.1 mm you need: nothing new to see' : 'Just more than the 0.1 mm your eye needs', 220, 272, q ? RUST : GREEN, 'center', 13.5, '900');
  },
  msg: () => 'The objective makes a large image inside the tube. The eyepiece is a magnifying glass for that image.'
});

// ---------- C4: a cell that divides ----------
const MUM = '#d9487d', DAD = '#3f6deb', LEN = [30, 23, 17, 12];
function chromo(g, x, y, ang, len, c, twin, squig = 0, t = 0, k = 1) {                                     // one thread, or two copies held together in the middle
  g.save(); g.translate(x, y); g.rotate(ang); g.strokeStyle = c; g.lineCap = 'round'; g.lineWidth = 3 + 3.5 * k;
  const arm = (dx, bend) => { g.beginPath(); for (let i = 0; i <= 10; i++) { const v = i / 10 - 0.5, px = dx * (Math.abs(v) * 2) * bend + squig * 7 * Math.sin(v * 15 + t * 1.5), py = v * 2 * len * (1 + 0.35 * squig); i ? g.lineTo(px, py) : g.moveTo(px, py); } g.stroke(); };
  if (twin) { arm(-7, 1); arm(7, 1); circ(g, 0, 0, 4, '#33415c'); } else { if (squig) g.lineWidth = 3.2; arm(4, squig ? 0 : 1); if (!squig) circ(g, 0, 0, 3.2, '#33415c'); } g.restore();
}
// A cell that is pinched in two: k = 0 whole, 1 parted. Along x, or along y when up is set.
function pinched(g, x, y, rx, ry, d, k, up) {
  const P = []; if (k <= 0.02) { blob(g, oval(x, y, rx, ry, 0, 14), ACYT, ACYTE, 3.5); return; } if (k >= 1) { for (const s of [-1, 1]) blob(g, oval(up ? x : x + s * d, up ? y + s * d : y, rx, ry, 0, 14), ACYT, ACYTE, 3.5); return; }
  const w = 1 - k, e = (a, b) => up ? [x + b, y + a] : [x + a, y + b], A = up ? ry : rx, B = up ? rx : ry, D = d * (0.35 + 0.65 * k) * (k > 0 ? 1 : 0);
  const L = a => Math.min(-9, -D + a * A), M = a => Math.max(9, D + a * A);
  for (const [a, b] of [[-1, 0], [-0.72, -0.7], [-0.25, -0.98], [0.28, -0.9]]) P.push(e(L(a), b * B)); P.push(e(0, -B * (0.12 + 0.88 * w)));
  for (const [a, b] of [[-0.28, -0.9], [0.25, -0.98], [0.72, -0.7], [1, 0], [0.72, 0.7], [0.25, 0.98], [-0.28, 0.9]]) P.push(e(M(a), b * B)); P.push(e(0, B * (0.12 + 0.88 * w)));
  for (const [a, b] of [[0.28, 0.9], [-0.25, 0.98], [-0.72, 0.7]]) P.push(e(L(a), b * B));
  blob(g, P, ACYT, ACYTE, 3.5);
}
const nest = (i, n) => { const a = i / n * 2 * Math.PI + 0.5, r = n > 4 ? 40 : 30; return [r * Math.cos(a), r * 0.86 * Math.sin(a)]; };   // where chromosome i of n rests in the nucleus
export const divide = twoPanels('divide', {
  chips: p => [[isMeiosis(p) ? 'Meiosis: for egg and sperm cells' : 'Mitosis: for growth and repair', isMeiosis(p) ? 'meiosis' : 'mitosis', C1], [`The cell has ${2 * p.pairs} chromosomes`, `${2 * p.pairs} chromosomes`, C3], [`Each new cell gets ${perCell(p)}`, `new cells: ${perCell(p)}`, C4]],
  a(g, p, t) {
    const s = p.t / 100, n = Math.round(p.pairs), N = 2 * n, X = 220, Y = 152, me = isMeiosis(p), C = i => i % 2 ? DAD : MUM; head(g, stage(p).toUpperCase());
    // On the middle line they stand one above another, end to end, so their size follows from their number.
    const row = me ? LEN.slice(0, n) : LEN.slice(0, n).flatMap(v => [v, v]), all = 2 * row.reduce((a, b) => a + b, 0), K = Math.min(0.95, (176 - 5 * row.length) / all), K2 = Math.min(K, 112 / all);
    const spot = (q, k, gap) => { let v = -(all * k + gap * (row.length - 1)) / 2; for (let i = 0; i < q; i++) v += 2 * row[i] * k + gap; return v + row[q] * k; };   // the middle of number q in the row
    const wob = i => [1.6 * Math.sin(t * 1.7 + i * 2), 1.6 * Math.cos(t * 1.3 + i * 3)], put = (i, x, y, a, twin, sq, k = K) => { const [u, v] = wob(i); chromo(g, x + u * k, y + v * k, a, LEN[i >> 1] * k, C(i), twin, sq, t, k); };
    if (!me) {
      const k = ease((s - 0.72) / 0.24); pinched(g, X, Y, mix(124, 74, k), mix(104, 84, k), 92, k >= 0.999 ? 1 : k, false);
      const rest = s < 0.2, gone = ease((s - 0.24) / 0.08); if (gone < 1) { g.globalAlpha = 1 - gone; blob(g, oval(X, Y, 78, 70, 0, 12, 0.02), '#e6daf6', NUCE, 3); g.globalAlpha = 1; } const back = ease((s - 0.86) / 0.1); if (back > 0) { g.globalAlpha = back; for (const q of [-1, 1]) blob(g, oval(X + q * 92, Y, 54, 50, 0, 12, 0.02), '#e6daf6', NUCE, 3); g.globalAlpha = 1; }
      for (let i = 0; i < N; i++) {
        const [nx, ny] = nest(i, N), my = Y + spot(i, K, 5), line1 = ease((s - 0.3) / 0.12), part = ease((s - 0.53) / 0.2), sq = clamp(1 - (s - 0.08) / 0.1), a0 = i * 1.1;
        if (s < 0.53) put(i, mix(X + nx, X, line1), mix(Y + ny, my, line1), mix(a0, 0, line1), s > 0.16, rest ? sq : 0);
        else for (const q of [-1, 1]) { const loose = ease((s - 0.9) / 0.1), ex = X + q * mix(5, 92, part) + nx * 0.72 * ease((s - 0.7) / 0.2), ey = mix(my, Y + ny * 0.72, ease((s - 0.6) / 0.25)); g.globalAlpha = 1; put(i, ex, ey, q * 0.35 * part * (1 - part) * 4, false, loose * 0.8); }
      }
    } else {
      const k1 = ease((s - 0.48) / 0.12), k2 = ease((s - 0.84) / 0.14), up = k2 > 0;
      if (!up) pinched(g, X, Y, mix(124, 76, k1), mix(104, 88, k1), 92, k1 >= 0.999 ? 1 : k1, false); else for (const q of [-1, 1]) pinched(g, X + q * 92, Y, mix(76, 62, k2), mix(88, 54, k2), 58, k2 >= 0.999 ? 1 : k2, true);
      const gone = ease((s - 0.2) / 0.06); if (gone < 1) { g.globalAlpha = 1 - gone; blob(g, oval(X, Y, 78, 70, 0, 12, 0.02), '#e6daf6', NUCE, 3); g.globalAlpha = 1; }
      for (let i = 0; i < N; i++) {
        const pr = i >> 1, [nx, ny] = nest(i, N), my = Y + spot(pr, K, 5), side = (i % 2 ? 1 : -1) * (pr % 2 ? -1 : 1), meet = ease((s - 0.22) / 0.1), part = ease((s - 0.37) / 0.16), sq = clamp(1 - (s - 0.03) / 0.08), cx = X + side * 92;
        if (s < 0.62) put(i, mix(mix(X + nx, X + side * 13, meet), cx, part), mix(Y + ny, my, meet), mix(i * 1.1, 0, meet), s > 0.1, s < 0.11 ? sq : 0);
        else { const turnU = ease((s - 0.62) / 0.08), px = cx + spot(pr, K2, 3), split = ease((s - 0.73) / 0.14);
          if (s < 0.73) put(i, mix(cx, px, turnU), mix(my, Y, turnU), mix(0, Math.PI / 2, turnU), true, 0, mix(K, K2, turnU));
          else for (const q of [-1, 1]) put(i, mix(px, cx + (pr - (n - 1) / 2) * 22, split), Y + q * mix(5, 58, split), Math.PI / 2 * (1 - split), false, 0, mix(K2, Math.min(K, 0.85), split)); }
      }
    }
    say(g, 'pink: from the mother   blue: from the father', 220, 284, muted, 'center', 12.5, '800');
  },
  b(g, p) {
    const n = Math.round(p.pairs), me = isMeiosis(p); head(g, me ? 'HALF THE NUMBER' : 'THE SAME NUMBER'); const B = [54, 52, 362, 88], [X, Y] = axes(g, B, [0, 25, 50, 75, 100], [0, 2, 4, 6, 8], 'how far the cell has got (%)', 'chromosomes in a cell'), drop = me ? 54 : 100, c = PURPLE;
    line(g, X(0), Y(2 * n), X(drop), Y(2 * n), c, 4); if (me) { line(g, X(drop), Y(2 * n), X(drop), Y(n), c, 4, [4, 5]); line(g, X(drop), Y(n), X(100), Y(n), c, 4); } const now = me && p.t >= 54 ? n : 2 * n; circ(g, X(p.t), Y(now), 8, '#fff'); circ(g, X(p.t), Y(now), 5.5, RUST);
    if (me) {
      const K = combos(p); say(g, `${n === 1 ? 'One pair: 2' : `${n} pairs: ${K}`} different kinds of egg or sperm cells`, 220, 196, ink, 'center', 13, '900'); const cols = Math.min(8, K), gap = Math.min(52, 408 / cols);
      for (let i = 0; i < K; i++) { const x = 220 + (i % cols - (cols - 1) / 2) * gap, y = K > 8 ? 226 + 42 * Math.floor(i / 8) : 244, r = K > 8 ? 18 : 22; circ(g, x, y, r, ACYT, ACYTE); for (let q = 0; q < n; q++) line(g, x + (q - (n - 1) / 2) * 7.5, y - LEN[q] * 0.4, x + (q - (n - 1) / 2) * 7.5, y + LEN[q] * 0.4, i >> q & 1 ? DAD : MUM, 4.5); }
    } else {
      say(g, 'Both new cells get a copy of every chromosome', 220, 196, ink, 'center', 13, '900'); for (const q of [-1, 1]) { const x = 220 + q * 74; blob(g, oval(x, 244, 50, 34, 0, 12), ACYT, ACYTE, 3); for (let i = 0; i < 2 * n; i++) line(g, x + (i - (2 * n - 1) / 2) * 10, 244 - LEN[i >> 1] * 0.6, x + (i - (2 * n - 1) / 2) * 10, 244 + LEN[i >> 1] * 0.6, i % 2 ? DAD : MUM, 5); } say(g, '=', 220, 245, ink, 'center', 24, '900');
    }
  },
  msg: p => isMeiosis(p) ? 'One copying, two divisions: four cells with half the number. An egg and a sperm cell together have it all again.' : 'One copying, one division: two cells with the same chromosomes as before. You grow in this way, and cuts heal.'
});

// ---------- A2: two dots or one? ----------
export const twodots = twoPanels('twodots', {
  chips: p => [[`Dots ${long(gapOf(p))} apart`, `${long(gapOf(p))} apart`, C1], [['With the naked eye', `Light of ${fmt(p.wave)} nm`, 'With electrons'][Math.round(p.tool)], ['eye', `${fmt(p.wave)} nm light`, 'electrons'][Math.round(p.tool)], C3], [areTwo(p) ? 'You see two dots' : 'You see one blot', areTwo(p) ? 'two dots' : 'one blot', areTwo(p) ? C4 : C2]],
  a(g, p, t) {
    head(g, 'WHAT YOU SEE'); const q = gapOf(p) / limit(p), d = 122 * Math.min(1, q / 1.6), s = clamp(44 * Math.min(1, 1.6 / q), 7, 44), R = 112, dark = tone('#1d2942', '#dbe8ff');
    ring(g, 220, 152, R, () => { rect(g, 108, 40, 224, 224, Math.round(p.tool) === 1 ? '#fdf8e6' : '#ffffff'); for (const k of [-1, 1]) { const x = 220 + k * d / 2, G = g.createRadialGradient(x, 152, 0, x, 152, s * 2.3); for (let i = 0; i <= 8; i++) { const u = i / 8; G.addColorStop(u, `rgba(25,38,70,${0.92 * Math.exp(-2.6 * u * u * 2)})`); } g.fillStyle = G; g.beginPath(); g.arc(x, 152, s * 2.3, 0, 7); g.fill(); } }, dark, 5);
    if (q > 0.35) { const y = 246; line(g, 220 - d / 2, y, 220 + d / 2, y, RUST, 2); line(g, 220 - d / 2, y - 5, 220 - d / 2, y + 5, RUST, 2); line(g, 220 + d / 2, y - 5, 220 + d / 2, y + 5, RUST, 2); }
    say(g, `The gap: ${like(p)}`, 220, 283, ink, 'center', 13.5, '900');
  },
  b(g, p) {
    head(g, 'HOW DARK, FROM LEFT TO RIGHT'); const gap = gapOf(p), lim = limit(p), span = 2.4 * Math.max(gap, lim * 1.1), x0 = 40, w = 360, y0 = 148, top = shadeAt(gap / 2, gap, lim); line(g, x0, y0, x0 + w, y0, '#8a9bb8', 2); g.beginPath(); for (let i = 0; i <= 120; i++) { const u = i / 120, v = Math.max(shadeAt((u - 0.5) * span, gap, lim), 0) / Math.max(top, shadeAt(0, gap, lim)); i ? g.lineTo(x0 + w * u, y0 - 92 * v) : g.moveTo(x0, y0 - 92 * v); } g.strokeStyle = areTwo(p) ? GREEN : RUST; g.lineWidth = 4; g.stroke();
    say(g, areTwo(p) ? `a dip of ${fmt(dip(p), 0)}%: two dots` : 'no dip that you could see: one blot', 220, 166, areTwo(p) ? GREEN : RUST, 'center', 13.5, '900'); say(g, `limit: ${long(lim)}`, 40, 186, muted, 'left', 12.5, '900');
    const X = m => 40 + 370 * (Math.log10(m) + 10) / 7.3; [['eye', 1e-4, GREEN, 0], ['light', p.wave * 1e-9 / 2.7, PURPLE, 1], ['electrons', 2e-10, ORANGE, 2]].forEach(([n, m, c, i]) => { const y = 196 + i * 20, on = Math.round(p.tool) === i; rect(g, X(m), y, 410 - X(m), 13, on ? c : tone('#ccd5e6', '#3b4a6b'), 5); say(g, n, 405, y + 7.5, on ? '#ffffff' : ink, 'right', 11.5, '900'); });
    line(g, 40, 262, 410, 262, '#8a9bb8', 2); for (const m of [1e-9, 1e-8, 1e-7, 1e-6, 1e-5, 1e-4, 1e-3]) { line(g, X(m), 258, X(m), 266, '#8a9bb8', 2); say(g, long(m), X(m), 279, muted, 'center', 10.5, '800'); } line(g, X(gap), 193, X(gap), 264, RUST, 2, [5, 4]); circ(g, X(gap), 262, 5, RUST);
  },
  msg: p => areTwo(p) ? 'The gap is wider than the limit, so the two blurred spots still leave a dip between them.' : `The spots are wider than the gap and run together. ${Math.round(p.tool) === 1 ? 'A stronger lens makes the blot larger, not sharper.' : 'You need a finer tool, not a larger picture.'}`
});
