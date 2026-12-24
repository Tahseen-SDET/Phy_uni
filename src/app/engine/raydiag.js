// Ray diagrams for mirrors (X17, X18): the learner turns two reflected rays, then puts the image where they meet.
// problem: { mirror: 'plane' | 'concave' | 'convex', f, object: { d, h }, rays: [...], view: { left, right, up, down, step } }.
// Lengths are in cm: d in front of the mirror, h the object's height, f > 0. The mirror's pole is at x = 0 and the object
// stands at x = −d. A ray leaves the object's tip and is one of 'parallel' (to the axis), 'focus', 'centre' or 'pole';
// for a plane mirror it is the height at which it meets the glass. As in every school diagram the mirror is drawn as a line,
// so the rays meet exactly where the mirror formula puts the image.
export const RAY_TOL = 3.5;   // degrees on the drawing
const DRAWN = [320, 200];

export function rayImage(p) {
  const { d, h } = p.object;
  if (p.mirror === 'plane') return { x: d, h, real: false };
  const f = p.mirror === 'concave' ? p.f : -p.f, m = -f / (d - f);   // distances in front of the mirror count as positive here
  return { x: d * m, h: h * m, real: m < 0 };                        // x > 0 is behind the mirror
}
export function rayHit(p, ray) {
  const { d, h } = p.object;
  if (typeof ray === 'number') return ray;
  const f = p.mirror === 'concave' ? p.f : -p.f, through = c => -h * c / (d - c);
  return ray === 'parallel' ? h : ray === 'pole' ? 0 : ray === 'centre' ? through(2 * f) : through(f);
}
// Each ray: where it meets the mirror, and the slope it should have after it (height gained for each cm away from the mirror).
export function rayLines(p) {
  const im = rayImage(p);
  return (p.rays || []).map(ray => { const y = rayHit(p, ray); return { ray, y, slope: -(im.h - y) / im.x }; });
}
export const RAY_IN = { parallel: 'comes in parallel to the axis', pole: 'meets the mirror at its pole, P', centre: 'is on a line through C', focus: 'is on a line through F' };
const rule = (p, ray) => typeof ray === 'number' ? 'It leaves the glass at the same angle to the normal as it came in, on the other side of the normal.'
  : ray === 'parallel' ? (p.mirror === 'concave' ? 'A ray parallel to the axis is reflected through F.' : 'A ray parallel to the axis is reflected as if it came from F, behind the mirror.')
    : ray === 'focus' ? 'A ray on a line through F is reflected parallel to the axis.'
      : ray === 'centre' ? 'A ray on a line through C meets the mirror head-on, so it goes straight back the way it came.'
        : 'At the pole the axis is the normal, so the ray leaves at the same angle on the other side of the axis.';
export const rayRule = rule;
export const rayWords = p => {
  const im = rayImage(p), far = Math.round(Math.abs(im.x) * 10) / 10, tall = Math.round(Math.abs(im.h) * 10) / 10;
  return `The image is ${far} cm ${im.real ? 'in front of' : 'behind'} the mirror and ${tall} cm tall. It is ${im.real ? 'real and upside down' : 'virtual and upright'}.`;
};

// response: { r: [[x, y], …] (a point each reflected ray passes, x < 0), img: [x, y] (the image's tip) }
export function checkRay(p, r) {
  const L = rayLines(p), v = p.view, sx = DRAWN[0] / (v.left + v.right), sy = DRAWN[1] / (v.up + v.down), wrong = (feedback, extra) => ({ correct: false, status: 'wrong', feedback, ...extra });
  if (!r || !Array.isArray(r.r) || L.some((_, i) => !r.r[i]) || !r.img) return { correct: false, status: 'format', feedback: 'Turn both reflected rays first, then move the tip of the image.' };
  const deg = s => Math.atan(s * sy / sx) * 180 / Math.PI;
  for (let i = 0; i < L.length; i++) {
    const [x, y] = r.r[i], got = deg((y - L[i].y) / -x), want = deg(L[i].slope);
    if (Math.abs(got - want) > RAY_TOL) return wrong(`Look at ray ${i + 1} again. ${rule(p, L[i].ray)}`, { ray: i });
  }
  const im = rayImage(p), near = (a, b, s) => Math.abs(a - b) * s <= 9, [x, y] = r.img;   // 9 of the drawing's 320 × 200 units
  if (near(x, im.x, sx) && near(y, im.h, sy)) return { correct: true, status: 'right', feedback: p.feedbackRight || `Right. ${rayWords(p)}` };
  if (p.mirror === 'plane' && near(x, 0, sx)) return wrong('Both rays are right. The image isn’t on the glass: carry the rays back behind the mirror until the dashed lines cross.', { misconception: p.misconception });
  if (near(x, -im.x, sx) && Math.abs(im.x) * sx > 18) return wrong(`Both rays are right, but the image is on the wrong side. ${im.real ? 'The rays themselves meet in front of the mirror.' : 'In front of the mirror the rays spread out. Only their dashed lines meet, behind it.'}`);
  return wrong(`Both rays are right. The tip of the image is where ${im.real ? 'they cross' : 'their dashed lines cross behind the mirror'}.`);
}
// A right answer, for solutions and tests: a point on each reflected ray, half-way along the view, and the image's tip.
export function rayAnswer(p) {
  const im = rayImage(p), x = -p.view.left / 2;
  return { r: rayLines(p).map(l => { let X = x, y = l.y - l.slope * x; const top = p.view.up * 0.94, low = -p.view.down * 0.94; if (y > top || y < low) { y = y > top ? top : low; X = -(y - l.y) / l.slope; } return [X, y]; }), img: [im.x, im.h] };
}
// The drawing, as a figure (figure.js): the mirror, the axis with F and C, the object, both rays and what the learner has set.
export function raySpec(p, s = {}) {
  const v = p.view, L = v.left, R = v.right, { d, h } = p.object, step = v.step || 5, items = [], marks = [], plane = p.mirror === 'plane', k = p.mirror === 'concave' ? -1 : 1, tall = Math.min(v.up, v.down) * 0.92, H = plane ? v.up * 0.96 : tall, low = plane ? -v.down * 0.96 : -tall;
  for (let x = -Math.floor(L / step) * step; x <= R; x += step) items.push({ line: [[x, -v.down], [x, v.up]], c: 1, w: 0.6, cls: 'grid' });
  const vs = v.vstep || step; for (let y = -Math.floor(v.down / vs) * vs; y <= v.up; y += vs) items.push({ line: [[-L, y], [R, y]], c: 1, w: 0.6, cls: 'grid' });
  items.push({ line: [[-L, 0], [R, 0]], c: 1, w: 1.2 });
  const bend = (L + R) * 0.022; items.push({ line: plane ? [[0, low], [0, H]] : [[k * bend, -H], [k * bend * 0.4, -H * 0.86], [0, -H * 0.6], [0, H * 0.6], [k * bend * 0.4, H * 0.86], [k * bend, H]], c: 4, w: 4 });
  for (let i = 0; i < 9; i++) { const y = low + (H - low) * (i + 0.5) / 9; items.push({ line: [[0.004 * (L + R), y], [0.028 * (L + R), y + (H - low) * 0.05]], c: 4, w: 1.2 }); }
  if (!plane) for (const [n, m] of [['F', 1], ['C', 2]]) { const x = k * p.f * m; if (x > -L && x < R) { items.push({ dot: [x, 0], c: 4, r: 3.5 }); marks.push({ text: n, at: [x, -(v.up + v.down) * 0.065], c: 4 }); } }
  items.push({ arrow: [[-d, 0], [-d, h]], c: 1, w: 3.6 });
  const end = (y, slope) => { let x = -L; const t = y + slope * L; if (t > v.up) x = -(v.up - y) / slope; else if (t < -v.down) x = -(-v.down - y) / slope; return [x, y - slope * x]; };
  const back = (y, slope) => { let x = R; const t = y - slope * R; if (t > v.up) x = -(v.up - y) / slope; else if (t < -v.down) x = -(-v.down - y) / slope; return [x, y - slope * x]; };
  rayLines(p).forEach((l, i) => {
    const c = i + 2, mid = 0.55; items.push({ line: [[-d, h], [0, l.y]], c, w: 2.4 }, { arrow: [[-d, h], [-d * (1 - mid), h + (l.y - h) * mid]], c, w: 2.4 });
    if (typeof l.ray === 'string' && ['focus', 'centre'].includes(l.ray) && p.mirror === 'convex') items.push({ line: [[0, l.y], [l.ray === 'focus' ? p.f : 2 * p.f, 0]], c, w: 1.2, dash: true });
    if (plane) items.push({ line: [[-L * 0.22, l.y], [0, l.y]], c: 4, w: 1, dash: true });   // the normal
    const q = s.r && s.r[i]; if (!q) return;
    const slope = (q[1] - l.y) / -q[0], e = end(l.y, slope); items.push({ line: [[0, l.y], e], c, w: 2.4 }, { arrow: [[0, l.y], [q[0], q[1]]], c, w: 2.4 }, { line: [[0, l.y], back(l.y, slope)], c, w: 1.4, dash: true });
  });
  if (s.img) items.push({ arrow: [[s.img[0], 0], s.img], c: 4, w: 3.6 });
  return { type: 'diagram', w: 340, h: 212, view: [-L, -v.down, R, v.up], stretch: true, items: [...items, ...marks], alt: p.alt || `A ${p.mirror} mirror with an object ${d} cm in front of it, ${h} cm tall, and two rays from its tip.` };
}
