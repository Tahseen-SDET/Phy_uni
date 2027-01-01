// Living things on the canvas, in the shapes and colours of tools/packs/bio.py: cells and their parts, flowers, a bee.
import { tone } from './dark.js';
export const WALL = '#6f9f45', WALLF = '#cfe3ae', CYT = '#edf7dc', CYTE = '#3f8f5f', ACYT = '#fdeadd', ACYTE = '#d4835a', VAC = '#cde5f8', VACE = '#7fb2dd', NUC = '#d6c4ef', NUCE = '#8a68c4', CHL = '#7cc35e', CHLE = '#3f7f32', MIT = '#f6b48d', MITE = '#c4653a', ERC = '#6d95d6', GOL = '#d99425', VES = '#f8d27c', VESE = '#c98a1e', RIB = '#4a5a78';
// A rounded shape through points (closed unless open).
export function blob(g, P, fill, edge, w = 2, open = false) {
  const n = P.length, q = i => open ? P[Math.max(0, Math.min(n - 1, i))] : P[(i + n) % n]; g.beginPath(); g.moveTo(P[0][0], P[0][1]);
  for (let i = 0; i < (open ? n - 1 : n); i++) { const a = q(i - 1), b = q(i), c = q(i + 1), e = q(i + 2); const l = Math.hypot(c[0] - b[0], c[1] - b[1]) * 2.4, k = (u, v) => Math.min(1, l / (Math.hypot(v[0] - u[0], v[1] - u[1]) || 1)) / 6, h = k(a, c), m = k(b, e);   // no handle longer than its stretch, or a corner gets ears
    g.bezierCurveTo(b[0] + (c[0] - a[0]) * h, b[1] + (c[1] - a[1]) * h, c[0] - (e[0] - b[0]) * m, c[1] - (e[1] - b[1]) * m, c[0], c[1]); }
  if (!open) g.closePath(); if (fill) { g.fillStyle = fill; g.fill(); } if (edge) { g.strokeStyle = edge; g.lineWidth = w; g.stroke(); }
}
export const oval = (x, y, rx, ry, rot = 0, n = 10, wob = 0, seed = 1) => { const a = rot * Math.PI / 180; return Array.from({ length: n }, (_, i) => { const t = 2 * Math.PI * i / n, k = 1 + wob * Math.sin(seed * 12.9 + i * 2.4), u = rx * k * Math.cos(t), v = ry * k * Math.sin(t); return [x + u * Math.cos(a) - v * Math.sin(a), y + u * Math.sin(a) + v * Math.cos(a)]; }); };
const turn = (pts, x, y, rot, k) => { const a = rot * Math.PI / 180; return pts.map(([u, v]) => [x + k * (u * Math.cos(a) - v * Math.sin(a)), y + k * (u * Math.sin(a) + v * Math.cos(a))]); };
export const nucleus = (g, x, y, r, off) => { g.globalAlpha = off ? 0.3 : 1; blob(g, oval(x, y, r, r, 0, 10, 0.02), NUC, NUCE, 3); blob(g, oval(x + r * 0.22, y - r * 0.12, r * 0.32, r * 0.32, 0, 8), NUCE); blob(g, [[x - r * 0.55, y - r * 0.3], [x - r * 0.25, y - r * 0.5], [x - r * 0.3, y - r * 0.05], [x - r * 0.6, y + r * 0.15]], null, NUCE, 1.6, true); g.globalAlpha = 1; };
export const mito = (g, x, y, rot, k, on = 1) => { g.globalAlpha = 0.3 + 0.7 * on; blob(g, oval(x, y, 17 * k, 8.5 * k, rot), MIT, MITE, 2); blob(g, turn([[-13, 3], [-9, -5], [-6, 4], [-2, -5], [1, 5], [5, -5], [8, 4], [12, -3]], x, y, rot, k), null, MITE, 1.6, true); g.globalAlpha = 1; };
export const chloro = (g, x, y, rot, k) => { blob(g, oval(x, y, 18 * k, 10 * k, rot), CHL, CHLE, 2); for (const u of [-9, 0, 9]) for (const v of [-3, 0, 3]) blob(g, turn([[u - 3, v], [u + 3, v]], x, y, rot, k), null, CHLE, 2, true); };
export const golgi = (g, x, y, rot, k, off) => { g.globalAlpha = off ? 0.25 : 1; for (let i = 0; i < 4; i++) blob(g, turn([[-17 + i * 1.6, 6 - i * 5], [-9, 9 - i * 5], [0, 10 - i * 5], [9, 9 - i * 5], [17 - i * 1.6, 6 - i * 5]], x, y, rot, k), null, GOL, 3.6 * Math.max(1, k * 0.8), true); g.globalAlpha = 1; };
export const er = (g, x, y, rot, k, n = 4, ribo = true) => { for (let i = 0; i < n; i++) { const v = -i * 6.5; blob(g, turn([[-16 + (i % 2) * 2, v], [-6, v - 2.5], [4, v], [15 - (i % 2) * 3, v - 1.5]], x, y, rot, k), null, ERC, 3.2 * Math.max(1, k * 0.7), true); if (ribo) for (const u of [-12, -3, 6, 13]) { const [a, b] = turn([[u, v - 4.4]], x, y, rot, k)[0]; circ(g, a, b, 1.5 * Math.max(1, k * 0.8), RIB); } } };
// A flower seen from the side, its base at (x, y). Hanging anthers and a feathery stigma for the wind; petals for a bee.
export function flower(g, x, y, k, kind, petal = '#e86a8a') {
  const P = (u, v) => [x + u * k, y - v * k], L = (a, b, c, w) => blob(g, [P(...a), P(...b)], null, c, w * k, true);
  blob(g, [P(0, 0), P(-2, -22), P(1, -46)], null, '#5c9a4a', 4 * k, true);
  if (kind === 'bee') {
    for (const s of [-1, 1]) { blob(g, [P(0, 2), P(s * 20, 10), P(s * 38, 32), P(s * 34, 52), P(s * 16, 42), P(s * 5, 22)], petal, '#a93c5f', 2); blob(g, [P(0, 0), P(s * 12, 2), P(s * 20, 12), P(s * 8, 10)], '#8cc870', '#4f8f3a', 1.6); }
    for (const s of [-15, 15]) { L([s * 0.3, 8], [s, 34], '#b9cf7e', 2); blob(g, oval(...P(s, 37), 5 * k, 3.4 * k, 0, 8), '#f4c542', '#b98b12', 1.6); }
  } else {
    for (const s of [-1, 1]) { blob(g, [P(0, 0), P(s * 8, 8), P(s * 7, 24), P(s * 2, 12)], '#a9cf84', '#5c8f3f', 1.6); blob(g, [P(s * 3, 6), P(s * 17, 14), P(s * 22, 0), P(s * 23, -12)], null, '#b9cf7e', 1.8 * k, true); blob(g, oval(...P(s * 23.5, -18), 3.4 * k, 7.5 * k, 0, 8), '#f4c542', '#b98b12', 1.6); }
  }
  blob(g, oval(...P(0, 7), 7 * k, 8 * k, 0, 9), '#9fd08a', '#4f8f3a', 1.8); L([0, 14], [0, kind === 'bee' ? 40 : 28], '#8cb86a', 2.6);
  if (kind === 'bee') blob(g, oval(...P(0, 43), 6 * k, 3.4 * k, 0, 8), '#d9e68a', '#7f9a2f', 1.6);
  else for (let i = -3; i <= 3; i++) blob(g, [P(0, 27 + Math.abs(i)), P(i * 3, 40), P(i * 5.5, 48 - Math.abs(i) * 2)], null, '#7f9a2f', 1.7, true);
}
export const bee = (g, x, y, k, t, face = 1) => { const f = (u, v) => [x + u * k * face, y + v * k], w = 4 * Math.sin(t * 40); blob(g, [f(-3, -5), f(-10, -18 + w * 0.5), f(-1, -20 + w * 0.5), f(4, -6)], tone('#ffffffcc', '#dbe8ffaa'), '#8aa0c0', 1.4); blob(g, oval(x, y, 13 * k, 7.5 * k), '#f2b632', '#7a5410', 1.8); for (const u of [-6, 0]) blob(g, [f(u, -6.5), f(u - 1, 0), f(u, 6.5)], null, '#4b3a1c', 3 * k, true); circ(g, ...f(12, -1), 5.4 * k, '#4b3a1c'); blob(g, oval(...f(-1, 9), 4.5 * k, 3 * k, 0, 7), '#f4d042', '#b98b12', 1.3); };
