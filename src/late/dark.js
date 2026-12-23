// Dark mode for the animations (review of 23 December 2026). The drawings are written once, in their light colours. In dark
// mode a canvas's pen is wrapped, so that every colour is turned as it is drawn: white panels go dark, pale tints become
// deep ones, dark ink becomes light, and the strong colours that mean something (orange arrows, blue lines) stay as they
// are. White words stay white, because they sit on those strong colours. A colour written as "!#rrggbb" is left alone.
export const isDark = () => document.documentElement.dataset.theme === 'dark';
// One colour for each mode, for the few things a rule can't settle (a shadow must stay darker than the light round it).
export const tone = (light, dark) => isDark() ? '!' + dark : light;

const KEEP = { '#ffd9b8': '#dcae88', '#f0b98f': '#c8966c', '#c47a45': '#e8c4a4' };   // skin
const known = new Map();
function hsl(r, g, b) {
  r /= 255; g /= 255; b /= 255; const hi = Math.max(r, g, b), lo = Math.min(r, g, b), l = (hi + lo) / 2, d = hi - lo;
  if (!d) return [0, 0, l];
  return [60 * (hi === r ? ((g - b) / d + 6) % 6 : hi === g ? (b - r) / d + 2 : (r - g) / d + 4), d / (1 - Math.abs(2 * l - 1)), l];
}
// kind: 'area' (a filled shape), 'line' or 'text'
export function turn(colour, kind) {
  if (typeof colour !== 'string') return colour;   // a gradient
  if (colour[0] === '!') return colour.slice(1);
  const key = kind + colour; if (known.has(key)) return known.get(key);
  let r, g, b, a = 1; const c = colour.trim().toLowerCase(), hex = /^#([0-9a-f]{3,8})$/.exec(c), rgb = /^rgba?\(([^)]+)\)$/.exec(c);
  if (KEEP[c]) { known.set(key, KEEP[c]); return KEEP[c]; }
  if (hex) { const h = hex[1].length < 6 ? [...hex[1]].map(x => x + x).join('') : hex[1]; [r, g, b] = [0, 2, 4].map(i => parseInt(h.slice(i, i + 2), 16)); if (h.length === 8) a = parseInt(h.slice(6), 16) / 255; }
  else if (rgb) { const v = rgb[1].split(/[ ,/]+/).map(Number); [r, g, b] = v; if (v.length > 3) a = v[3]; }
  else if (c === 'white') { r = g = b = 255; } else if (c === 'black') { r = g = b = 0; } else return colour;
  let [h, s, l] = hsl(r, g, b);
  if (kind === 'text') { if (l < 0.9) { l = Math.max(0.74, 1 - l * 0.55); s = Math.min(s, 0.85); } }
  else if (l > 0.76) { if (s < 0.06) { h = 222; s = 0.5; } l = 0.125 + (1 - l) * (kind === 'line' ? 1.15 : 0.85); s = Math.min(0.42, s * 0.55); if (a > 0.5 && a < 1) a = 1; }
  else if (s > 0.42 && l > 0.38) l = Math.min(0.7, Math.max(l, 0.52));
  else if (l < 0.38) { l = kind === 'line' ? 0.68 : 0.6; s = Math.min(s, 0.5); }
  else l = 0.4 + (l - 0.38) * 0.45;
  const out = `hsla(${h.toFixed(0)},${(s * 100).toFixed(0)}%,${(l * 100).toFixed(1)}%,${a})`;
  known.set(key, out); return out;
}
const proto = typeof CanvasRenderingContext2D === 'undefined' ? {} : CanvasRenderingContext2D.prototype, FILL = Object.getOwnPropertyDescriptor(proto, 'fillStyle'), STROKE = Object.getOwnPropertyDescriptor(proto, 'strokeStyle');
const WRAPPED = { fill: 'area', fillRect: 'area', fillText: 'text', stroke: 'line', strokeRect: 'line', strokeText: 'text' };
// Called for every frame: puts the wrapping on in dark mode and takes it off in light mode.
export function inkFor(g) {
  if (isDark() === !!g.puDark) return;
  if (g.puDark) { g.puDark = false; for (const k of ['fillStyle', 'strokeStyle', 'save', 'restore', ...Object.keys(WRAPPED)]) delete g[k]; return; }
  g.puDark = true; let f = '#000000', s = '#000000'; const kept = [];
  Object.defineProperty(g, 'fillStyle', { configurable: true, get: () => f, set: v => { f = v; } });
  Object.defineProperty(g, 'strokeStyle', { configurable: true, get: () => s, set: v => { s = v; } });
  g.save = () => { kept.push([f, s]); proto.save.call(g); }; g.restore = () => { if (kept.length) [f, s] = kept.pop(); proto.restore.call(g); };
  for (const [name, kind] of Object.entries(WRAPPED)) g[name] = (...a) => { const line = name.startsWith('stroke'); (line ? STROKE : FILL).set.call(g, turn(line ? s : f, kind)); return proto[name].apply(g, a); };
}
if (typeof window !== 'undefined') window.PU_INK = inkFor;
