// The frame the later animations are drawn in. On a wide screen a scene is 960 × 480 units. On a narrow canvas that would
// shrink its numbers past reading, so a scene can have a taller phone layout instead, 480 units across.

import { inkFor } from './dark.js';

export const isNarrow = canvas => canvas.clientWidth > 0 && canvas.clientWidth < 560;
// Gives the canvas the shape its layout needs. Returns true for the phone layout, h units tall.
export function shape(canvas, h) {
  const narrow = isNarrow(canvas) && canvas.width === 960, want = narrow ? h * 2 : 480;
  if (canvas.width === 960 && canvas.height !== want) { canvas.height = want; canvas.style.aspectRatio = narrow ? `960 / ${want}` : ''; }
  return narrow;
}
export function wide(canvas, sim) {
  const g = ctxSetup(canvas); if (!g) return null;
  background(g, sim);
  return g;
}
export function phone(canvas, sim, h) {
  const g = canvas.getContext('2d'); if (!g) return null;
  inkFor(g); g.setTransform(1, 0, 0, 1, 0, 0); g.clearRect(0, 0, 960, h * 2); g.scale(2, 2); g.lineJoin = 'round'; g.lineCap = 'round';
  rect(g, 0, 0, 480, h, '#f7faff'); rect(g, 10, 10, 460, 36, '#fff', 12);
  text(g, simEmoji(sim) + '  ' + SIM_NAMES[sim], 22, 29, 16, ink, '850'); text(g, 'model not to scale', 458, 29, 11, muted, '650', 'right');
  return g;
}

// The line under a scene: the week's own caption, or the scene's message (keep: the message always shows).
export function caption(msg, keep) {
  let c = ''; if (!keep) try { c = window.PU && PU.simCaption ? PU.simCaption() : ''; } catch (e) { /* no caption */ }
  return c || msg;
}

// Slider values by name.
export const values = sim => Object.fromEntries((SIM_CONTROLS[sim] || []).map(r => [r[0], Number(param(sim, r[0]))]));

// A number for a label, with a real minus sign: fmt(-2.5) is "−2.5"; d fixes the decimal places.
// Three figures, or all four of a number in the thousands (1013 hPa, not 1010).
export const fmt = (n, d) => (d === undefined ? String(Number(Number(n).toPrecision(Math.abs(n) >= 1000 && Math.abs(n) < 10000 ? 4 : 3))) : Number(n).toFixed(d)).replace(/^-(0(\.0*)?)$/, '$1').replace('-', '−');

// Two panels, each drawn in its own 440 × 296 box: side by side on a wide screen, stacked on a phone.
//   a, b   (g, p, t) => draw a panel          p: slider values, t: seconds since the start
//   chips  (p, t) => [[long, short, colour]…]  the values along the top
//   msg    (p, t) => text, or [text, true] when the week's caption must not replace it
export const BOX = [440, 296];
// Devices draw words in their own fonts, some wider than others. In a panel, a line too long for the space between its
// starting point and the panel's edge is drawn a little narrower instead of being cut off.
function fitWords(g) {
  const own = Object.prototype.hasOwnProperty.call(g, 'fillText') ? g.fillText : null, draw = own || CanvasRenderingContext2D.prototype.fillText, B = g.getTransform();
  g.fillText = (s, x, y) => {
    const T = g.getTransform(), k = T.a / B.a; let max;
    if (Math.abs(T.b) < 1e-6 && k > 0) {
      const X = (T.a * x + T.e - B.e) / B.a, w = g.measureText(s).width * k, room = g.textAlign === 'center' ? 2 * Math.min(X - 4, BOX[0] - 4 - X) : g.textAlign === 'right' ? X - 4 : BOX[0] - 4 - X;
      if (w > room && room > w * 0.6) max = room / k;
    }
    if (max) draw.call(g, s, x, y, max); else draw.call(g, s, x, y);
  };
  return () => { if (own) g.fillText = own; else delete g.fillText; };
}
export function twoPanels(sim, S) {
  const panel = (g, x, y, draw, p, t) => {
    rect(g, x, y, BOX[0], BOX[1], '#ffffffb8', 12);
    g.save(); g.beginPath(); g.rect(x, y, BOX[0], BOX[1]); g.clip(); g.translate(x, y); const undo = fitWords(g); draw(g, p, t); undo(); g.restore();
  };
  return (canvas, t) => {
    const p = values(sim), chips = S.chips(p, t), rows = chips.length > 3 ? 2 : 1, h = 754 + (rows - 1) * 34;
    const narrow = shape(canvas, h), g = narrow ? phone(canvas, sim, h) : wide(canvas, sim);
    if (!g) return;
    let x = narrow ? 14 : 30, y = narrow ? 70 : 102;
    chips.forEach(([long, short, colour], i) => {
      if (narrow && rows === 2 && i === Math.ceil(chips.length / 2)) { x = 14; y += 34; }
      x += (narrow ? 8 : 12) + pill(g, narrow ? short : long, x, y, colour);
    });
    const [msg, keep] = [].concat(S.msg(p, t));
    if (!narrow) {
      panel(g, 30, 126, S.a, p, t); panel(g, 490, 126, S.b, p, t);
      bottom(g, msg, keep); return;
    }
    const top = 92 + (rows - 1) * 34;
    panel(g, 20, top, S.a, p, t); panel(g, 20, top + 306, S.b, p, t);
    rect(g, 10, top + 610, 460, 46, '#e7effc', 10);
    weekText(g, caption(msg, keep), 22, top + 628, 436, '700 13px system-ui, sans-serif', '#34598e', 18, 2);
  };
}

// Axes for a small graph in a panel. xs and ys are the tick values; returns the scales [X, Y].
export function axes(g, [x, y, w, h], xs, ys, xl, yl, named = fmt) {
  const x0 = xs[0], x1 = xs[xs.length - 1], y0 = ys[0], y1 = ys[ys.length - 1];
  const X = v => x + (v - x0) / (x1 - x0) * w, Y = v => y + h - (v - y0) / (y1 - y0) * h;
  for (const v of ys) { line(g, x, Y(v), x + w, Y(v), v === 0 ? '#8a9bb8' : '#dce8f8', v === 0 ? 2 : 1); text(g, named(v), x - 7, Y(v), 11, muted, '750', 'right'); }
  for (const v of xs) { line(g, X(v), y, X(v), y + h, v === x0 ? '#8a9bb8' : '#dce8f8', v === x0 ? 2 : 1); text(g, fmt(v), X(v), y + h + 13, 11, muted, '750', 'center'); }
  text(g, xl, x + w, y + h + 29, 12, ink, '800', 'right'); text(g, yl, x - 30, y - 15, 12, ink, '800', 'left');
  return [X, Y];
}
// Round ticks from 0 to at least `max`, in n steps.
export function ticks(max, n = 4) {
  const raw = Math.max(max, 1e-9) / n, mag = Math.pow(10, Math.floor(Math.log10(raw)));
  const step = [1, 1.5, 2, 2.5, 3, 4, 5, 7.5, 10].map(k => k * mag).find(s => s >= raw * 0.9999);
  return Array.from({ length: n + 1 }, (_, i) => Number((i * step).toPrecision(6)));
}
export const curve = (g, f, X, Y, a, b, colour, w = 3, dash = []) => path(g, Array.from({ length: 61 }, (_, i) => { const v = a + (b - a) * i / 60; return [X(v), Y(f(v))]; }), colour, w, dash);
