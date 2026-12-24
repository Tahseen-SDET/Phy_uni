// The light animations (Phase 7, X17 and X18): a person in front of a wall mirror, an object between two mirrors, and an
// optics bench with curved and plane mirrors, a lens and a glass block. Two panels each; the physics is in phys7.js.
import { twoPanels, axes, ticks, fmt } from './frame.js';
import { BLUE, ORANGE, TEAL, GROUND, SLATE, RED, PURPLE, C1, C2, C3, C4, C5, say, dot, shape2, person, tone } from './kit.js';
import { play } from './scenes9.js';
import { seen, imagesOf, benchImage, TALL, BLOCK, GLASS } from '../app/engine/phys7.js';

const INK = '#263c5f', SOFT = '#657d9c', RUST = '#b5562a', GLASSY = '#7fa3c9';
const clamp = (v, a = 0, b = 1) => Math.max(a, Math.min(b, v));
const ghost = (g, f, a = 0.38) => { g.save(); g.globalAlpha = a; f(); g.restore(); };
// The silvered back of a mirror, as short strokes.
const silver = (g, x, y0, y1, s = 1) => { for (let y = y0 + 4; y < y1; y += 10) line(g, x, y, x + 7 * s, y - 7, '#8fa2bd', 1.6); };

// ---------- X17: a person and a wall mirror ----------
export const eyeOf = p => 0.94 * p.tall;
export const mirror = twoPanels('mirror', {
  chips: p => [[`You see ${fmt(100 * seen(p) / p.tall, 0)}% of yourself`, `See ${fmt(100 * seen(p) / p.tall, 0)}%`, C4], [`Distance ${fmt(p.dist)} m`, `${fmt(p.dist)} m away`, C1], [`Mirror ${fmt(p.glass)} m tall`, `Glass ${fmt(p.glass)} m`, C5]],
  a(g, p, t) {
    const k = 98, floor = 252, mx = 224, px = mx - p.dist * 48, ix = mx + p.dist * 48, Y = m => floor - m * k, eye = eyeOf(p), top = (eye + p.tall) / 2, low = top - p.glass, foot = Math.max(0, 2 * low - eye), s = p.tall * k / 74;
    line(g, 10, floor, 430, floor, GROUND, 4); rect(g, mx, 30, 9, floor - 30, tone('#dfe5ee', '#2a3850')); rect(g, mx - 5, Y(top), 5, Y(low) - Y(top), GLASSY); 
    person(g, px, floor, s); ghost(g, () => person(g, ix, floor, s));
    if (foot > 0.01) { rect(g, px - 20, Y(foot), 40, floor - Y(foot), tone('rgba(247,250,255,0.8)', 'rgba(13,21,37,0.8)')); say(g, 'not seen', px < 90 ? px + 24 : px - 26, (Y(foot) + floor) / 2, SOFT, px < 90 ? 'left' : 'right', 12, '750'); }
    // light from the top of the head and from the lowest point seen, off the glass, into the eye
    const u = (t * 0.35) % 1, rays = [[p.tall, top, ORANGE], [foot, low, TEAL]];
    for (const [from, at, c] of rays) { path(g, [[px, Y(from)], [mx - 5, Y(at)], [px, Y(eye)]], c, 2.5); path(g, [[mx + 4, Y(at)], [ix, Y(from)]], c, 1.6, [5, 5]); const q = u * 2, [x, y] = q < 1 ? [px + (mx - 5 - px) * q, Y(from) + (Y(at) - Y(from)) * q] : [mx - 5 + (px - mx + 5) * (q - 1), Y(at) + (Y(eye) - Y(at)) * (q - 1)]; circ(g, x, y, 4.5, c, '#ffffff'); }
    circ(g, px, Y(eye), 3.5, INK); say(g, 'you', px - 6, 276, INK, p.dist < 1 ? 'right' : 'center', 13, '850'); say(g, 'your image', p.dist < 1.5 ? ix - 12 : Math.min(ix, 396), 276, SOFT, p.dist < 1.5 ? 'left' : 'center', 13, '850'); say(g, 'mirror', mx, 18, INK, 'center', 12.5, '850');
    for (const [x, c] of [[px, INK], [ix, SOFT]]) { line(g, x, 46, mx, 46, c, 2); line(g, x, 41, x, 51, c, 2); line(g, mx, 41, mx, 51, c, 2); } { const near = p.dist < 1.5; say(g, `${fmt(p.dist)} m`, near ? mx - 8 : (px + mx) / 2, 62, INK, near ? 'right' : 'center', 12.5, '850'); say(g, `${fmt(p.dist)} m`, near ? mx + 16 : (ix + mx) / 2, 62, SOFT, near ? 'left' : 'center', 12.5, '850'); }
  },
  b(g, p) {
    const [X, Y] = axes(g, [50, 44, 366, 196], [0, 1, 2, 3, 4], [0, 0.4, 0.8, 1.2, 1.6, 2], 'your distance from the mirror (m)', 'how much of you is seen (m)'), v = seen(p);
    line(g, X(0), Y(p.tall), X(4), Y(p.tall), '#b9a48c', 2); say(g, `your height, ${fmt(p.tall)} m`, 412, Y(p.tall) - 11, RUST, 'right', 12.5, '800');
    path(g, [[X(0.3), Y(v)], [X(4), Y(v)]], BLUE, 4); dot(g, X(p.dist), Y(v), ORANGE); say(g, `${fmt(v)} m of you`, clamp(X(p.dist), 100, 370), Y(v) + (v > 0.5 ? 22 : -20), BLUE, 'center', 14, '900');
  },
  msg: () => 'Light from your feet reaches your eye from half-way up. The same half does it at any distance.'
});

// ---------- X17: two mirrors ----------
export const twomirrors = twoPanels('twomirrors', {
  chips: p => [[`${imagesOf(p).length} image${imagesOf(p).length === 1 ? '' : 's'}${p.parallel ? ' within 3 m, and more beyond' : ''}`, `${imagesOf(p).length} image${imagesOf(p).length === 1 ? '' : 's'}`, C4], p.parallel ? ['Mirrors parallel, 60 cm apart', 'Parallel', C1] : [`Angle ${p.angle}°`, `${p.angle}° apart`, C1]],
  a(g, p, t) {
    const show = (x, y, s, c, a) => ghost(g, () => { shape2(g, [[x - 7 * s, y + 9], [x + 8 * s, y + 9], [x + 8 * s, y - 2], [x + 1 * s, y - 11], [x - 7 * s, y - 2]], c, INK, 1.5); circ(g, x + 3 * s, y + 2, 2.4, '#ffffff'); }, a), list = imagesOf(p), n = Math.floor(play(t, 0.6 * Math.max(4, list.length), 3).q * list.length + 1e-6);
    if (p.parallel) {
      const c = 220, k = 0.62, X = v => c + (v - 30) * k, y = 148; for (const x of [0, 60]) { line(g, X(x), 60, X(x), 236, GLASSY, 6); silver(g, X(x) + (x ? 3 : -3), 60, 236, x ? 1 : -1); }
      list.slice().sort((a, b) => Math.abs(a.x - p.place) - Math.abs(b.x - p.place)).forEach((m, i) => { if (i < n || !t) show(X(m.x), y, m.n % 2 ? -1 : 1, '#9db4f0', clamp(0.9 - 0.09 * i, 0.25)); }); show(X(p.place), y, 1, '#f2a35e', 1);
      say(g, 'object', X(p.place), 178, RUST, 'center', 12.5, '850'); say(g, 'images of images, on and on in both directions', 220, 268, SOFT, 'center', 13, '800'); say(g, 'seen from above', 14, 22, SOFT, 'left', 12.5, '750'); return;
    }
    const cx = 220, cy = 150, k = 2.35, R = 122, h = p.angle / 2 * Math.PI / 180;
    g.strokeStyle = '#c8d4e6'; g.lineWidth = 1.5; g.setLineDash([4, 5]); g.beginPath(); g.arc(cx, cy, p.place * k, 0, 7); g.stroke(); g.setLineDash([]);
    shape2(g, [[cx, cy], ...Array.from({ length: 21 }, (_, i) => { const a = -h + 2 * h * i / 20; return [cx + R * Math.cos(a), cy - R * Math.sin(a)]; })], tone('rgba(214,232,250,0.55)', 'rgba(70,110,160,0.25)'));
    for (const s of [1, -1]) { line(g, cx, cy, cx + R * Math.cos(h), cy - s * R * Math.sin(h), GLASSY, 6); if (p.angle < 180) path(g, [[cx, cy], [cx - R * Math.cos(h), cy + s * R * Math.sin(h)]], '#c8d4e6', 1.5, [3, 5]); }
    list.slice().sort((a, b) => a.n - b.n).forEach((m, i) => { if (i < n || !t) show(cx + m.x * k, cy - m.y * k, m.n % 2 ? -1 : 1, '#9db4f0', 0.85); }); show(cx + p.place * k, cy, 1, '#f2a35e', 1);
    say(g, 'object', cx + p.place * k + 2, cy + 24, RUST, 'center', 12.5, '850'); say(g, 'seen from above', 14, 22, SOFT, 'left', 12.5, '750'); say(g, `${p.angle}°`, cx + (p.angle < 60 ? 44 : p.angle < 90 ? 28 : 12), cy + (p.angle < 90 ? 0 : -14), INK, 'left', 13, '900');
  },
  b(g, p) {
    const rows = [30, 60, 90, 120, 150, 180].map(a => [a, imagesOf({ ...p, parallel: 0, angle: a }).length]), [X, Y] = axes(g, [50, 44, 366, 196], [0, 30, 60, 90, 120, 150, 180], [0, 3, 6, 9, 12], 'angle between the mirrors (degrees)', 'number of images');
    path(g, Array.from({ length: 60 }, (_, i) => { const a = 27.7 + i * (180 - 27.7) / 59; return [X(a), Y(Math.min(12, 360 / a - 1))]; }), '#c5d2ee', 3, [6, 5]); rows.forEach(([a, n]) => circ(g, X(a), Y(n), 6, BLUE, '#ffffff'));
    if (!p.parallel) { const n = imagesOf(p).length; circ(g, X(p.angle), Y(n), 9, ORANGE, '#ffffff'); say(g, `${n} image${n === 1 ? '' : 's'}`, clamp(X(p.angle), 90, 372), Y(n) - (p.angle > 120 ? 42 : 20), RUST, 'center', 14, '900'); }
    say(g, p.parallel ? 'Parallel mirrors: no end to the images.' : 'dashed: 360 ÷ angle − 1', 412, 62, SOFT, 'right', 13, '800');
  },
  msg: p => p.parallel ? 'Each image is an object for the other mirror, so the images go on and on, fainter each time.' : 'The closer the mirrors, the more often light bounces before it reaches you, and the more images you see.'
});

// ---------- X18: the optics bench ----------
const NAMES = ['', 'concave mirror', 'convex mirror', 'plane mirror', 'convex lens', 'glass block'];
export const benchName = p => NAMES[p.thing];
export const benchWords = p => { const m = benchImage(p); return m.none ? 'no image: the rays leave parallel' : `${m.real ? 'real, upside down' : 'virtual, upright'}, ${m.size > TALL * 1.005 ? 'larger' : m.size < TALL * 0.995 ? 'smaller' : 'the same size'}`; };
export const bench = twoPanels('bench', {
  chips: p => { const m = benchImage(p); return [[`${NAMES[p.thing]}`, NAMES[p.thing], C1], [m.none ? 'No image' : `Image ${fmt(m.size)} cm tall`, m.none ? 'No image' : `Image ${fmt(m.size)} cm`, C2], [m.none ? 'Rays leave parallel' : m.real ? 'Real, upside down' : 'Virtual, upright', m.none ? 'Parallel rays' : m.real ? 'Real, inverted' : 'Virtual, upright', C4]]; },
  a(g, p, t) {
    const m = benchImage(p), ax = 150, V = 9.5, lens = p.thing === 4, block = p.thing === 5, d = p.object, f = p.focal, x0 = lens ? 214 : block ? 236 : 282, near = Math.max(d, m.real && !m.none ? Math.min(m.at, 62) : 0, p.thing < 3 || lens ? Math.min(2 * f, 40) : 0), k = Math.min(lens ? 6 : 7, (x0 - 26) / near, p.thing === 3 ? 148 / d : p.thing === 2 ? 148 / (2 * f) : p.thing === 1 && !m.real && !m.none ? 148 / Math.min(-m.at, 24) : 9), X = v => x0 - v * k, Y = v => ax - v * V, H = 92;   // v: cm to the left of the mirror
    const u = (t * 0.3) % 1, head = (pts, c) => { let L = 0; const seg = pts.slice(1).map((q, i) => { const l = Math.hypot(q[0] - pts[i][0], q[1] - pts[i][1]); L += l; return l; }); let s = u * L; for (let i = 0; i < seg.length; i++) { if (s <= seg[i]) { const r = s / seg[i]; circ(g, pts[i][0] + (pts[i + 1][0] - pts[i][0]) * r, pts[i][1] + (pts[i + 1][1] - pts[i][1]) * r, 4, c, '#ffffff'); return; } s -= seg[i]; } };
    g.save(); g.beginPath(); g.rect(0, 0, 440, 258); g.clip();
    line(g, 6, ax, 434, ax, '#b9c6da', 1.5);
    const tip = [X(d), Y(TALL)], arrowUp = (x, h, c, w = 4) => arrow(g, x, ax, x, ax - h, c, w);
    // to: where a ray goes after (x0, y): through the point (im), or its direction seems to come from there
    const draw = (y, c, to) => { const e = to, back = m.real || m.none ? null : [X(m.at), Y(m.m === 1 || p.thing === 3 ? TALL : m.size)]; path(g, [tip, [x0, y], e], c, 2.5); if (back) path(g, [[x0, y], back], c, 1.5, [5, 5]); head([tip, [x0, y], e], c); };
    const out = (y, ix, iy, dir) => { const s = (iy - y) / (ix - x0), x = dir < 0 ? 0 : 440; return [x, y + s * (x - x0)]; };
    if (p.thing <= 3) {
      const cc = p.thing === 1 ? -1 : p.thing === 2 ? 1 : 0; g.strokeStyle = GLASSY; g.lineWidth = 6; g.beginPath(); g.moveTo(x0 + cc * 15, ax - H); g.quadraticCurveTo(x0 - cc * 15, ax, x0 + cc * 15, ax + H); g.stroke(); silver(g, x0 + 5, ax - H, ax + H);
      const ix = p.thing === 3 ? x0 + d * k : m.none ? 0 : X(m.at), iy = p.thing === 3 ? Y(TALL) : m.none ? 0 : Y(-m.m * TALL), F = p.thing === 1 ? f : -f;
      if (p.thing < 3) for (const [n, q] of [['F', F], ['C', 2 * F]]) { circ(g, X(q), ax, 4, PURPLE); say(g, n, X(q), ax + 17, PURPLE, 'center', 14, '900'); }
      const y1 = Y(TALL), y2 = ax, slope = (Y(0) - y1) / (X(F) - x0);
      const e1 = p.thing === 3 ? [0, y1] : [0, y1 + slope * (0 - x0)], e2 = [0, ax + (ax - tip[1]) / (x0 - tip[0]) * x0];
      path(g, [tip, [x0, y1], e1], ORANGE, 2.5); path(g, [tip, [x0, y2], e2], TEAL, 2.5); head([tip, [x0, y1], e1], ORANGE); head([tip, [x0, y2], e2], TEAL);
      if (!m.real && !m.none) { path(g, [[x0, y1], [ix, iy]], ORANGE, 1.5, [5, 5]); path(g, [[x0, y2], [ix, iy]], TEAL, 1.5, [5, 5]); }
      if (!m.none) (m.real ? (z => z()) : (z => ghost(g, z, 0.6)))(() => arrowUp(ix, ax - iy, PURPLE));
    } else if (lens) {
      g.fillStyle = tone('rgba(170,205,240,0.75)', 'rgba(90,135,190,0.6)'); g.beginPath(); g.ellipse(x0, ax, 11, H, 0, 0, 7); g.fill(); g.strokeStyle = GLASSY; g.lineWidth = 2.5; g.stroke();
      for (const s of [1, -1]) { circ(g, x0 + s * f * k, ax, 4, PURPLE); say(g, 'F', x0 + s * f * k, ax + 17, PURPLE, 'center', 14, '900'); }
      const ix = m.none ? 0 : x0 + m.at * k, iy = m.none ? 0 : Y(-m.m * TALL), y1 = Y(TALL), s1 = (ax - y1) / (f * k), e1 = [440, y1 + s1 * (440 - x0)], s2 = (ax - tip[1]) / (x0 - tip[0]), e2 = [440, ax + s2 * (440 - x0)];
      path(g, [tip, [x0, y1], e1], ORANGE, 2.5); path(g, [tip, e2], TEAL, 2.5); head([tip, [x0, y1], e1], ORANGE); head([tip, e2], TEAL);
      if (!m.real && !m.none) { path(g, [[x0, y1], [ix, iy]], ORANGE, 1.5, [5, 5]); path(g, [tip, [ix, iy]], TEAL, 1.5, [5, 5]); }
      if (!m.none) (m.real ? (z => z()) : (z => ghost(g, z, 0.6)))(() => arrowUp(ix, ax - iy, PURPLE));
    } else {
      const w = BLOCK * 14, xb = x0 + w; rect(g, x0, ax - H, w, 2 * H, tone('rgba(170,205,240,0.7)', 'rgba(80,125,180,0.5)')); g.strokeStyle = GLASSY; g.lineWidth = 2.5; g.strokeRect(x0, ax - H, w, 2 * H);
      const shift = BLOCK * (1 - 1 / GLASS) * 14, ix = tip[0] + shift, eye = 428;
      for (const [y, c] of [[-6, ORANGE], [-44, TEAL]]) { const A = [x0, tip[1] + y + 10], s = (A[1] - tip[1]) / (x0 - tip[0]), B = [xb, A[1] + s / GLASS * w], E = [eye, B[1] + s * (eye - xb)]; path(g, [tip, A, B, E], c, 2.5); path(g, [B, [ix, B[1] - s * (xb - ix)]], c, 1.5, [5, 5]); head([tip, A, B, E], c); }
      ghost(g, () => arrowUp(ix, TALL * V, PURPLE), 0.6); say(g, 'glass, 6 cm', x0 + w / 2, ax + H - 14, INK, 'center', 12.5, '850'); 
    }
    arrowUp(X(d), TALL * V, BLUE, 5); g.restore();
    say(g, 'object', clamp(X(d), 30, 400), ax - TALL * V - 13, BLUE, 'center', 12.5, '850'); say(g, m.none ? 'The rays leave parallel: no image' : `image: ${benchWords(p)}`, 220, 274, PURPLE, 'center', 13.5, '850');
  },
  b(g, p) {
    const m = benchImage(p), size = d => benchImage({ ...p, object: d }).size, top = p.thing === 1 || p.thing === 4 ? 16 : 6, [X, Y] = axes(g, [50, 44, 366, 190], [0, 10, 20, 30, 40, 50, 60], top === 16 ? [0, 4, 8, 12, 16] : [0, 2, 4, 6], p.thing === 5 ? 'object’s distance from the glass (cm)' : `object’s distance from the ${p.thing === 4 ? 'lens' : 'mirror'} (cm)`, 'size of the image (cm)');
    line(g, X(0), Y(TALL), X(60), Y(TALL), '#b9a48c', 1.5); say(g, 'object, 4 cm', 412, Y(TALL) + (top === 16 ? -11 : 14), RUST, 'right', 12, '800');
    let run = []; const flush = () => { if (run.length > 1) path(g, run, BLUE, 4); run = []; }; for (let d = 0.5; d <= 60; d += 0.25) { const v = size(d); if (v <= top) run.push([X(d), Y(v)]); else flush(); } flush();
    if (p.thing === 1 || p.thing === 4) { path(g, [[X(p.focal), 44], [X(p.focal), Y(0)]], PURPLE, 1.5, [4, 5]); say(g, 'F', X(p.focal) + 10, 54, PURPLE, 'center', 13, '900'); }
    if (!m.none && m.size <= top) { dot(g, X(p.object), Y(m.size), ORANGE); { const inside = (p.thing === 1 || p.thing === 4) && p.object < p.focal; say(g, `${fmt(m.size)} cm`, inside ? X(p.focal) + 40 : clamp(X(p.object) + 14, 60, 350), inside ? 72 : Y(m.size) - 14, RUST, 'left', 14, '900'); } } else say(g, m.none ? 'no image here' : `${fmt(m.size)} cm: off the graph`, 412, 62, RUST, 'right', 13.5, '900');
  },
  msg: p => benchImage(p).none ? ['With the object at F the rays leave parallel and never meet.', true] : 'A real image is where rays meet. A virtual one is where they only seem to come from.'
});
