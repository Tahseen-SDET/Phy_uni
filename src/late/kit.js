// Small drawing helpers shared by the two-panel animations (scenes5.js, scenes6.js, scenes7.js).
export { tone } from './dark.js';
export const G = 9.8, RAD = Math.PI / 180, PI = Math.PI;
export const BLUE = '#3f6deb', ORANGE = '#d9773b', TEAL = '#0b7d7f', PURPLE = '#7a5fc0', GROUND = '#8a9bb8', SLATE = '#536b88', RED = '#c0455a';
export const C1 = '#e7f0ff', C2 = '#fff0e6', C3 = '#f1ecfb', C4 = '#e0faf2', C5 = '#fff4d6';
// Turn the drawing by an angle about a point, for a block on a slope or an arrow label.
export const at = (g, x, y, angle, f) => { g.save(); g.translate(x, y); g.rotate(angle); f(); g.restore(); };
export const dot = (g, x, y, c) => { circ(g, x, y, 7, '#fff'); circ(g, x, y, 5, c); };
// A filled shape through points.
export const shape2 = (g, pts, fill, stroke, w = 2) => { g.beginPath(); pts.forEach(([x, y], i) => i ? g.lineTo(x, y) : g.moveTo(x, y)); g.closePath(); if (fill) { g.fillStyle = fill; g.fill(); } if (stroke) { g.strokeStyle = stroke; g.lineWidth = w; g.stroke(); } };
export const say = (g, s, x, y, c = ink, align = 'left', size = 13, weight = '800') => text(g, s, x, y, size, c, weight, align);
// A key: [[words, colour]…], one under another, or in a row when dx is given.
export const key = (g, rows, x, y, dy = 19, dx = 0) => rows.forEach(([s, c], i) => { circ(g, x + i * dx, y + (dx ? 0 : i * dy), 5, c); say(g, s, x + i * dx + 10, y + (dx ? 0 : i * dy), ink, 'left', 12.5, '750'); });
// A measured length: a line with a bar at each end, and its words beside the middle.
export const span = (g, x1, y1, x2, y2, s, c = ink, gap = -12, align = 'center') => {
  const up = x1 === x2; line(g, x1, y1, x2, y2, c, 2);
  if (up) { line(g, x1 - 5, y1, x1 + 5, y1, c, 2); line(g, x1 - 5, y2, x1 + 5, y2, c, 2); say(g, s, x1 + gap, (y1 + y2) / 2, c, align); }
  else { line(g, x1, y1 - 5, x1, y1 + 5, c, 2); line(g, x2, y1 - 5, x2, y1 + 5, c, 2); say(g, s, (x1 + x2) / 2, y1 + gap, c, 'center'); }
};
// Level bars with a name above each and its value at the end: [[name, value, shown value, colour]…], all on one scale.
export const bars = (g, rows, max, x = 20, y = 34, w = 320, dy = 62, h = 20) => rows.forEach(([name, v, shown, c], i) => {
  const yy = y + i * dy, len = Math.max(0, Math.min(1, v / max)) * w;
  say(g, name, x, yy - 12, ink, 'left', 13); rect(g, x, yy, w, h, '#e6edf8', 6); if (len > 1) rect(g, x, yy, Math.max(len, 5), h, c, 6);
  say(g, shown, x + w + 10, yy + h / 2 + 1, ink, 'left', 13.5, '850');
});
export const person = (g, x, y, k = 1, shirt = '#6c83eb') => {   // feet at (x, y), 74 k tall
  line(g, x, y - 28 * k, x - 7 * k, y, '#2b496c', 5 * k); line(g, x, y - 28 * k, x + 7 * k, y, '#2b496c', 5 * k);
  line(g, x, y - 52 * k, x, y - 30 * k, shirt, 12 * k); line(g, x, y - 50 * k, x + 13 * k, y - 36 * k, '#f0b98f', 4 * k); circ(g, x, y - 65 * k, 9 * k, '#ffd9b8', '#c47a45');
};
export const thermo = (g, x, y, h, T, lo, hi, c = '#e05a4f') => {   // bulb at (x, y), tube h tall, reading T
  const f = Math.max(0, Math.min(1, (T - lo) / (hi - lo)));
  rect(g, x - 6, y - h, 12, h, '#ffffff', 6); g.strokeStyle = GROUND; g.lineWidth = 2; g.strokeRect(x - 6, y - h, 12, h);
  rect(g, x - 3, y - f * (h - 6), 6, f * (h - 6) + 4, c, 3); circ(g, x, y + 6, 10, c, GROUND);
  for (let i = 1; i < 5; i++) line(g, x + 6, y - h * i / 5, x + 11, y - h * i / 5, GROUND, 1.5);
};
export const ball = (g, x, y, r, c = '#ffb66b', s = '#cb7d4a') => circ(g, x, y, r, c, s);
