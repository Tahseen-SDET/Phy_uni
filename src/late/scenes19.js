// Chemistry, batch 4 (C9, C10, A4, C11, C13, A5, T2): a reaction on a balance, fixed proportions, sharing electrons, the octet
// rule and its exceptions, salt on a battery, electrons that change hands, masses in a formula, a metal wire, and a
// dissolving tablet. The numbers are those of src/app/engine/chem4.js.
import { twoPanels, fmt } from './frame.js';
import { say, tone, shape2, thermo, C1, C2, C3, C4, C5, BLUE, ORANGE, TEAL, SLATE, PURPLE } from './kit.js';
import { FLASK, changeOf, onPan, balance, allBefore, joinOf, used, sharerOf, markOf, bondsAt, aroundAt, around, rightPairs, centreOf, fluorines, roundCentre, smallAtom, STUFFS, STATES, cellCurrent, swap, wireI, compound, fmassOf, carbonShare, PIECES, tryTime, tablets, meanTime } from '../app/engine/chem4.js';
import { MOLS, OUTER, atomsOf, loneSpots, sub } from '../app/engine/lewis.js';
import { fillShells, superscript } from '../app/engine/shells.js';

const GLASS = '#5d7699', frac = v => v - Math.floor(v), clamp = (v, a = 0, b = 1) => Math.max(a, Math.min(b, v)), GREEN = '#0b6b52', RUST = '#b23a4c', EC = '#2f63d8';
const wash = (g, a, f) => { g.globalAlpha = a; f(); g.globalAlpha = 1; };
const ring = (g, x, y, r, c, w = 2, dash = []) => { g.beginPath(); g.arc(x, y, r, 0, 7); g.setLineDash(dash); g.strokeStyle = c; g.lineWidth = w; g.stroke(); g.setLineDash([]); };
const rnd = (i, k) => frac(Math.sin(i * 12.9898 + k * 78.233) * 43758.5453);
const cap1 = s => s[0].toUpperCase() + s.slice(1), plural = (n, w) => `${n} ${w}${n === 1 ? '' : 's'}`;
const TINT = { H: '#7487a8', C: '#4a5a75', N: '#3f6deb', O: '#d1495b', F: '#4f9d3a', Cl: '#2f8f5b', P: '#d9773b', S: '#c79a12', Be: '#8a6fd1', B: '#c0719b', Xe: '#3a93a8' };
const head = (g, s) => say(g, s, 20, 18, ink, 'left', 14, '900');
const meter = (g, x, y, w, s, unit) => { rect(g, x, y, w, 34, '#16233a', 6); say(g, s, x + w - 34, y + 17, '#8ef0b4', 'right', 18, '900'); say(g, unit, x + w - 10, y + 18, '#8ef0b4', 'right', 12, '800'); };

// ---------- C9: a reaction on a balance ----------
const SHADE = ['#8fb4e8', '#f0c27a', '#d58a94', '#9fd3b4'];
export const vessel = twoPanels('vessel', {
  chips: p => { const c = changeOf(p); return [[cap1(c.name), c.short, C1], [p.lid ? 'The jar is closed' : 'The jar is open', p.lid ? 'closed' : 'open', C3], [`Balance: ${fmt(balance(p), 1)} g`, `${fmt(balance(p), 1)} g`, C4]]; },
  a(g, p, t) {
    const k = Math.round(p.react), d = p.done / 100, busy = d > 0 && d < 1, c = changeOf(p), x = 150, top = 70, bot = 206;
    head(g, 'THE JAR ON THE BALANCE');
    rect(g, x - 84, 212, 168, 12, '#93a4bf', 4); rect(g, x - 70, 224, 140, 48, '#c9d4e6', 8); meter(g, x - 62, 231, 124, fmt(balance(p), 1), 'g');
    rect(g, x - 56, top, 112, bot - top, '#f3f9ff', 8);
    if (k < 2) {
      const lvl = 150; rect(g, x - 54, lvl, 108, bot - lvl - 2, k ? (d > 0 ? `rgba(200,214,232,${0.45 + 0.5 * d})` : '#d9ebfa') : '#f2e6b8', 6);
      if (k === 0) { if (d < 1) { wash(g, 1 - d * 0.9, () => { shape2(g, [[x - 30, bot - 3], [x + 30, bot - 3], [x + 10, bot - 16], [x - 10, bot - 16]], '#ffffff', '#b9c4d6', 1.5); }); } if (busy) for (let i = 0; i < 16; i++) { const u = frac(t * 0.5 + i * 0.137); circ(g, x - 44 + rnd(i, 4) * 88, bot - 8 - u * 48, 2 + 2 * u, '#ffffff', '#c9b56a'); } }
      if (k === 1) { if (d > 0) for (let i = 0; i < Math.round(40 * d); i++) circ(g, x - 48 + (i * 41 % 97), bot - 6 - (i * 17 % (busy ? 46 : 14)), 2.4, '#ffffff', '#9fb0c8'); if (d === 0) { rect(g, x - 9, 112, 18, 72, '#cfe0f5', 5); ring(g, x, 184, 9, '#8fa6c6', 1.5); say(g, 'second solution', x + 64, 132, ink, 'left', 12, '750'); } }
    } else if (k === 2) {
      for (let i = 0; i < 14; i++) { const a = i * 1.7; g.beginPath(); g.ellipse(x + 14 * Math.cos(a), 176 + 6 * Math.sin(a * 2), 26, 11, a, 0, 7); g.strokeStyle = busy && i % 2 ? '#ff7a3c' : d >= 0.5 ? '#7d5a50' : '#8593a8'; g.lineWidth = 1.8; g.stroke(); }
      if (busy) wash(g, 0.25 + 0.1 * Math.sin(t * 9), () => circ(g, x, 176, 40, '#ff9a4d'));
    } else {
      const h = 54 - 22 * d; rect(g, x - 9, bot - 4 - h, 18, h, '#f3dcc0', 3); line(g, x, bot - 4 - h, x, bot - 12 - h, '#5a4632', 2); if (busy || d === 0) { const f = 12 + 1.5 * Math.sin(t * 8); shape2(g, [[x, bot - 14 - h - f * 1.7], [x + f * 0.55, bot - 14 - h - 4], [x, bot - 11 - h], [x - f * 0.55, bot - 14 - h - 4]], '#ffb14a', '#e8772e', 1.5); }
    }
    path(g, [[x - 30, top - 14], [x - 30, top - 2], [x - 56, top + 14], [x - 56, bot], [x + 56, bot], [x + 56, top + 14], [x + 30, top - 2], [x + 30, top - 14]], GLASS, 3);
    if (p.lid) { rect(g, x - 34, top - 26, 68, 14, '#8a6fd1', 4); say(g, 'lid', x + 46, top - 19, '#6a4fc0', 'left', 13, '850'); }
    // gas that leaves or oxygen that comes in
    const out = c.gas && busy, inn = c.air && busy;
    for (let i = 0; i < 9; i++) { const u = frac(t * 0.3 + i / 9), s = (i * 29 % 40) - 20; if (out) circ(g, x + s, p.lid ? 140 - (u * 60) % 56 : 128 - u * 86, 3.4, '#8896b0'); if (inn && !p.lid) circ(g, x + s + 40 * (1 - u), 34 + u * 110, 3.4, '#d1495b'); if (c.air && p.lid && i / 9 >= d) circ(g, x + s * 1.9, 92 + (i * 31 % 58), 3.4, '#d1495b'); }
    const w = c.gas && c.air ? ['grey: gases that form', 'red: oxygen from the air'] : c.gas ? ['grey: carbon dioxide'] : c.air ? ['red: oxygen from the air'] : ['no gas at all'];
    w.forEach((s, i) => say(g, s, 422, 40 + i * 18, i || !c.gas ? (c.air ? RUST : muted) : muted, 'right', 12.5, '800'));
    if (c.gas || c.air) say(g, p.lid ? 'nothing gets in or out' : c.gas ? 'the gas escapes' : 'oxygen comes in', 422, 92, ink, 'right', 13, '850');
  },
  b(g, p) {
    const c = changeOf(p), d = p.done / 100, tot = allBefore(p), H = 168, y0 = 238, light = tot < 20, parts = [...c.on, ...(c.air ? [['oxygen', c.air]] : [])];
    head(g, 'EVERYTHING THAT TAKES PART');
    const col = (x, list, title) => { let y = y0; list.forEach(([n, m], i) => { const h = Math.max(3, light ? H * m / tot : i || list.length === 1 ? 26 + m * 0.6 : H - 26 - list.slice(1).reduce((s, q) => s + Math.min(60, q[1]) * 0.6, 0)); const hh = light ? h : Math.min(h, H); rect(g, x, y - hh, 60, hh - 2, SHADE[(title === 'after' ? 2 : 0) + (i % 2)], 4); say(g, `${n}`, x + 68, y - hh / 2 - 8, ink, 'left', 12, '800'); say(g, `${fmt(m, 1)} g`, x + 68, y - hh / 2 + 8, muted, 'left', 12, '800'); y -= hh; }); say(g, title, x + 30, y0 + 14, ink, 'center', 13, '850'); };
    col(22, parts, 'before'); col(236, c.out, 'after');
    line(g, 16, y0, 424, y0, SLATE, 2);
    say(g, `${fmt(tot, 1)} g`, 52, 44, ink, 'center', 14, '900'); say(g, `${fmt(tot, 1)} g`, 266, 44, ink, 'center', 14, '900'); say(g, '=', 160, 44, GREEN, 'center', 20, '900');
    const lost = p.lid ? 0 : d * (c.gas - c.air);
    say(g, Math.abs(lost) < 0.05 ? (p.lid ? 'Closed: the balance shows no change.' : 'Nothing has left the jar or come in.') : lost > 0 ? `${fmt(lost, 1)} g more has left the jar than came in.` : `${fmt(-lost, 1)} g of oxygen has come in.`, 20, 278, Math.abs(lost) < 0.05 ? GREEN : RUST, 'left', 14, '850');
  },
  msg: p => { const c = changeOf(p); return p.lid ? 'In a closed jar the mass stays the same, whatever happens inside.' : c.gas > c.air ? 'In an open jar a gas can leave, and it takes its mass with it.' : c.air ? 'In an open jar the iron takes oxygen from the air, and gets heavier.' : 'No gas takes part, so it makes no difference whether the jar is open.'; }
});

// ---------- C9: two elements join in one ratio ----------
export const ratio = twoPanels('ratio', {
  chips: p => { const j = joinOf(p), u = used(p); return [[`${cap1(j.a)} ${fmt(p.a)} g, ${j.b} ${fmt(p.b)} g`, `${fmt(p.a)} g + ${fmt(p.b)} g`, C1], [`${cap1(j.name)}: ${j.ra} : ${j.rb} by mass`, `${j.ra} : ${j.rb}`, C3], [`${fmt(u.made)} g of ${j.name}`, `${fmt(u.made)} g made`, C4]]; },
  a(g, p) {
    const j = joinOf(p), u = used(p), S = 7, y0 = 226; head(g, 'WHAT YOU MIX');
    line(g, 20, y0, 420, y0, SLATE, 2);
    [[j.a, p.a, u.a, 96, '#5d86d8'], [j.b, p.b, u.b, 286, '#d1495b']].forEach(([n, m, q, x, c]) => {
      rect(g, x - 42, y0 - m * S, 84, m * S, '#e4eaf4', 4); rect(g, x - 42, y0 - q * S, 84, q * S, c, 4);
      say(g, `${fmt(m)} g`, x, y0 - m * S - 14, ink, 'center', 15, '900'); say(g, n, x, y0 + 16, ink, 'center', 14, '850');
      if (m - q > 0.05) say(g, `${fmt(m - q)} g left over`, x + 48, y0 - m * S + Math.max(10, (m - q) * S / 2), RUST, 'left', 12.5, '850');
    });
    say(g, 'coloured: used     pale: left over', 20, 266, muted, 'left', 13, '800');
  },
  b(g, p) {
    const j = joinOf(p), u = used(p), S = 3.6, y0 = 226; head(g, 'WHAT YOU GET');
    line(g, 20, y0, 420, y0, SLATE, 2); rect(g, 60, y0 - u.a * S, 100, u.a * S, '#5d86d8', 3); rect(g, 60, y0 - (u.a + u.b) * S, 100, u.b * S, '#d1495b', 3);
    say(g, `${fmt(u.made)} g`, 110, y0 - u.made * S - 14, ink, 'center', 16, '900'); say(g, `${j.name}, ${j.f}`, 110, y0 + 16, ink, 'center', 14, '850');
    say(g, 'In this compound', 220, 60, ink, 'left', 13, '800'); say(g, `${j.a} : ${j.b}`, 220, 84, ink, 'left', 16, '900'); say(g, `= ${j.ra} : ${j.rb}`, 220, 108, GREEN, 'left', 20, '900');
    say(g, u.made ? `${fmt(u.a)} g : ${fmt(u.b)} g` : 'nothing yet', 220, 140, muted, 'left', 14, '800');
    const la = p.a - u.a, lb = p.b - u.b; say(g, la < 0.05 && lb < 0.05 ? 'Nothing is left over.' : la > lb ? `Too much ${j.a}.` : `Too much ${j.b}.`, 220, 176, la < 0.05 && lb < 0.05 ? GREEN : RUST, 'left', 15, '900');
    say(g, `${fmt(p.a)} + ${fmt(p.b)} = ${fmt(u.made)} + ${fmt(la + lb)}`, 20, 266, ink, 'left', 15, '850'); say(g, 'grams before = grams after', 420, 266, muted, 'right', 12.5, '800');
  },
  msg: p => { const u = used(p); return p.a - u.a < 0.05 && p.b - u.b < 0.05 ? 'The two amounts fit the ratio exactly.' : 'Mix as you like: they join only in their own ratio. The rest stays as it was.'; }
});

// ---------- C10: shared pairs ----------
// Electrons round each atom of a molecule when every bond has `n` shared pairs: dots of its own colour, lone ones outside.
function drawShared(g, m, n, x0, y0, D, R) {
  const [, atoms, links] = MOLS[m], X = atoms.map(a => x0 + a[1] * D), Y = atoms.map(a => y0 + a[2] * D), dotAt = (x, y, s) => circ(g, x, y, 4.6, TINT[s], '#ffffff');
  atoms.forEach(([s], i) => { wash(g, 0.14, () => circ(g, X[i], Y[i], s === 'H' ? R * 0.72 : R, TINT[s])); ring(g, X[i], Y[i], s === 'H' ? R * 0.72 : R, TINT[s], 1.6); });
  links.forEach(([i, j]) => { const a = Math.atan2(Y[j] - Y[i], X[j] - X[i]), ri = atoms[i][0] === 'H' ? R * 0.72 : R, rj = atoms[j][0] === 'H' ? R * 0.72 : R, L = Math.hypot(X[j] - X[i], Y[j] - Y[i]), q = (ri + L - rj) / 2, mx = X[i] + Math.cos(a) * q, my = Y[i] + Math.sin(a) * q; for (let k = 0; k < n; k++) { const d = (k - (n - 1) / 2) * 13, px = mx - Math.sin(a) * d, py = my + Math.cos(a) * d; dotAt(px - Math.cos(a) * 5.4, py - Math.sin(a) * 5.4, atoms[i][0]); dotAt(px + Math.cos(a) * 5.4, py + Math.sin(a) * 5.4, atoms[j][0]); } });
  atoms.forEach(([s], i) => {
    say(g, s, X[i], Y[i], TINT[s], 'center', 19, '900'); const left = OUTER[s] - bondsAt(m, i) * n, r = s === 'H' ? R * 0.72 : R; if (left <= 0) return;
    const pairs = Math.floor(left / 2), spots = loneSpots(m, i, pairs + left % 2);
    spots.forEach((d, k) => { const a = d * Math.PI / 180, px = X[i] + Math.cos(a) * (r - 3), py = Y[i] + Math.sin(a) * (r - 3); if (k < pairs) { dotAt(px - Math.sin(a) * 6, py + Math.cos(a) * 6, s); dotAt(px + Math.sin(a) * 6, py - Math.cos(a) * 6, s); } else dotAt(px, py, s); });
  });
  return [X, Y];
}
const cells = (g, y, own, got, need, c, c2) => { for (let i = 0; i < Math.max(need, own + got); i++) { const x = 20 + i * 30; rect(g, x, y, 26, 26, '#eef2f9', 6); if (i < own + got) circ(g, x + 13, y + 13, 8, i < own ? c : c2, '#ffffff'); if (i >= need) { g.strokeStyle = '#d1495b'; g.lineWidth = 2; g.strokeRect(x, y, 26, 26); } } };
export const share = twoPanels('share', {
  chips: p => { const m = sharerOf(p), n = Math.round(p.pairs), s = atomsOf(m)[markOf(m)]; return [[`${cap1(MOLS[m][0])}, ${sub(m)}`, sub(m), C1], [`${plural(n, 'shared pair')} in each bond`, plural(n, 'pair'), C3], [`${around(p)} electrons round ${s}`, `${around(p)} round ${s}`, C4]]; },
  a(g, p) {
    const m = sharerOf(p), n = Math.round(p.pairs), at = MOLS[m][1], big = at.length > 3, D = big ? 66 : at.length === 2 ? (at[0][0] === 'H' ? 92 : 112) : m === 'CO2' ? 92 : 86, R = big ? 42 : at.length === 2 ? 72 : 54, xs = at.map(a => a[1]), ys = at.map(a => a[2]), x0 = 220 - D * (Math.min(...xs) + Math.max(...xs)) / 2, y0 = 158 - D * (Math.min(...ys) + Math.max(...ys)) / 2;
    head(g, 'THE OUTER SHELLS'); drawShared(g, m, n, x0, y0, D, R);
    say(g, n ? 'each dot has the colour of the atom that brought it' : 'nothing is shared: the atoms stay apart', 20, 282, muted, 'left', 12.5, '750');
  },
  b(g, p) {
    const m = sharerOf(p), n = Math.round(p.pairs), at = atomsOf(m), k = markOf(m), kinds = at.map((s, i) => [s, i]).filter(([s], i) => at.indexOf(s) === i).sort((a, b) => (b[1] === k) - (a[1] === k)), good = n === rightPairs(m);
    head(g, 'ELECTRONS ROUND EACH ATOM');
    kinds.forEach(([s, i], r) => { const y = 66 + r * 84, need = s === 'H' ? 2 : 8, all = aroundAt(m, i, n), got = all - OUTER[s], other = MOLS[m][2].filter(l => l[0] === i || l[1] === i).map(l => at[l[0] === i ? l[1] : l[0]])[0]; say(g, `${s}: ${OUTER[s]} of its own + ${got} from the neighbour${bondsAt(m, i) > 1 ? 's' : ''} = ${all}`, 20, y - 16, ink, 'left', 14, '850'); cells(g, y, OUTER[s], got, need, TINT[s], TINT[other] === TINT[s] ? '#8fb0f0' : TINT[other]); say(g, all === need ? 'full' : all > need ? 'too many' : `${need - all} missing`, 28 + Math.max(need, all) * 30, y + 14, all === need ? GREEN : RUST, 'left', 14, '900'); });
    say(g, good ? `Every shell is full: this is the molecule ${sub(m)}.` : n < rightPairs(m) ? 'Not full yet: share more.' : 'Too much: a shell can’t hold that many.', 20, 262, good ? GREEN : RUST, 'left', 15, '900');
  },
  msg: p => { const m = sharerOf(p), n = Math.round(p.pairs); return n === rightPairs(m) ? (n === 1 ? 'One shared pair in a bond: a single bond.' : n === 2 ? 'Two shared pairs: a double bond.' : 'Three shared pairs: a triple bond.') : 'A shared pair counts for both atoms.'; }
});

// ---------- A4: eight, fewer or more ----------
export const octet = twoPanels('octet', {
  chips: p => { const c = centreOf(p), n = fluorines(p); return [[`${cap1(c.name)} with ${plural(n, 'fluorine atom')}`, `${c.s}F${n > 1 ? sub(String(n)) : ''}`, C1], [`${plural(Math.floor((OUTER[c.s] - n) / 2), 'lone pair')} on ${c.s}`, plural(Math.floor((OUTER[c.s] - n) / 2), 'lone pair'), C3], [`${roundCentre(p)} electrons round ${c.s}`, `${roundCentre(p)} round ${c.s}`, C4]]; },
  a(g, p) {
    const c = centreOf(p), n = fluorines(p), left = OUTER[c.s] - n, lone = Math.floor(left / 2), odd = left % 2, slots = n + lone + odd, x = 220, y = 152, R = 84;
    head(g, 'THE MIDDLE ATOM AND ITS NEIGHBOURS');
    // bonds and lone pairs take turns round the middle atom
    const kinds = Array(slots).fill('b'); for (let i = 0; i < lone + odd; i++) kinds[Math.floor((i + 0.5) * slots / (lone + odd))] = i < lone ? 'l' : 'o';
    let b = 0; kinds.forEach((k, i) => {
      const a = -Math.PI / 2 + i * 2 * Math.PI / slots, cx = Math.cos(a), sy = Math.sin(a), pt = (r, w) => [x + cx * r - sy * w, y + sy * r + cx * w];
      if (k === 'b') { b++; line(g, ...pt(20, 0), ...pt(R - 18, 0), '#d3dcea', 2); circ(g, ...pt(R / 2 - 5, 0), 5, TINT[c.s], '#ffffff'); circ(g, ...pt(R / 2 + 7, 0), 5, TINT.F, '#ffffff'); const [fx, fy] = pt(R, 0); circ(g, fx, fy, 15, tone('#eef8ea', '#1d3324'), TINT.F); say(g, 'F', fx, fy + 1, TINT.F, 'center', 16, '900'); }
      else if (k === 'l') { circ(g, ...pt(31, -7), 5, TINT[c.s], '#ffffff'); circ(g, ...pt(31, 7), 5, TINT[c.s], '#ffffff'); } else circ(g, ...pt(31, 0), 5, RUST, '#ffffff');
    });
    circ(g, x, y, 19, '#ffffff', TINT[c.s]); say(g, c.s, x, y + 1, TINT[c.s], 'center', 18, '900');
    say(g, 'each F also has three lone pairs, not drawn', 20, 282, muted, 'left', 12.5, '750');
  },
  b(g, p) {
    const c = centreOf(p), n = fluorines(p), all = roundCentre(p), left = OUTER[c.s] - n, known = c.known.includes(n), full = smallAtom(c.s) && all > 8;
    head(g, 'ELECTRONS ROUND THE MIDDLE ATOM');
    for (let i = 0; i < 14; i++) { const x = 20 + i * 28; rect(g, x, 60, 24, 24, i < 8 ? '#e4ecfb' : '#f7efe6', 5); if (i < all) circ(g, x + 12, 72, 7.5, i < OUTER[c.s] ? TINT[c.s] : TINT.F, '#ffffff'); }
    line(g, 242, 48, 242, 96, RUST, 2.5); say(g, '8', 242, 40, RUST, 'center', 14, '900');
    say(g, `${OUTER[c.s]} of its own + ${n} from fluorine = ${all}`, 20, 116, ink, 'left', 15, '900');
    say(g, left % 2 ? 'One electron is left without a partner.' : left ? `${plural(left / 2, 'lone pair')} on the middle atom.` : 'All its outer electrons are shared.', 20, 142, muted, 'left', 13.5, '800');
    say(g, all === 8 ? 'Eight: the octet rule holds.' : all < 8 ? 'Fewer than eight.' : 'More than eight.', 20, 180, all === 8 ? GREEN : '#a8501c', 'left', 18, '900');
    say(g, known ? `${c.s}F${n > 1 ? sub(String(n)) : ''} is a real substance.` : full ? `The second shell has room for 8. No ${c.s}F${n > 1 ? sub(String(n)) : ''}.` : `Nobody keeps ${c.s}F${n > 1 ? sub(String(n)) : ''} in a bottle.`, 20, 210, known ? GREEN : RUST, 'left', 15, '850');
    say(g, `Known: ${c.known.map(k => c.s + 'F' + (k > 1 ? sub(String(k)) : '')).join(', ')}`, 20, 246, ink, 'left', 14, '850');
  },
  msg: p => { const c = centreOf(p), all = roundCentre(p); return all === 8 ? 'Most molecules of the second row follow the rule.' : all < 8 && ['Be', 'B'].includes(c.s) ? 'Beryllium and boron bring so few electrons that they stay below eight.' : all > 8 && !smallAtom(c.s) ? 'From the third row on, there is room for more than eight.' : 'The rule is a good guide, and not a law.'; }
});

// ---------- C11: salt and sugar on a battery ----------
export const saltcell = twoPanels('saltcell', {
  chips: p => { const s = STUFFS[Math.round(p.stuff)], w = STATES[Math.round(p.state)], i = cellCurrent(p); return [[`${cap1(s)}, ${w}`, `${s}, ${['solid', 'in water', 'melted'][Math.round(p.state)]}`, C1], [`${fmt(p.volts)} V`, `${fmt(p.volts)} V`, C5], [`Current ${fmt(i)} mA`, `${fmt(i)} mA`, C4]]; },
  a(g, p, t) {
    const salt = Math.round(p.stuff) === 0, st = Math.round(p.state), on = p.volts > 0, x0 = 60, x1 = 380, y0 = 84, y1 = 246, go = salt && st > 0 && on ? p.volts * (st === 2 ? 9 : 5) : 0;
    head(g, 'BETWEEN TWO RODS');
    rect(g, x0 - 8, y0, x1 - x0 + 16, y1 - y0, st === 1 ? '#d8ecfb' : st === 2 ? '#ffe9cf' : '#f4f7fc', 8); path(g, [[x0 - 8, y0 - 12], [x0 - 8, y1], [x1 + 8, y1], [x1 + 8, y0 - 12]], GLASS, 3);
    rect(g, x0 + 4, 50, 12, 168, '#4a5a75', 3); rect(g, x1 - 16, 50, 12, 168, '#4a5a75', 3); say(g, on ? '−' : '', x0 + 10, 40, EC, 'center', 20, '900'); say(g, on ? '+' : '', x1 - 10, 40, RUST, 'center', 20, '900');
    const ball = (x, y, r, c, s) => { circ(g, x, y, r, c, '#ffffff'); say(g, s, x, y + 1, '#ffffff', 'center', r > 11 ? 11.5 : 10.5, '900'); };
    if (st === 0) { const cols = 7, rows = 4; for (let i = 0; i < cols; i++) for (let j = 0; j < rows; j++) { const x = 118 + i * 34, y = 112 + j * 34, w = Math.sin(t * 7 + i * 2 + j * 3) * 0.8; if (salt) (i + j) % 2 ? ball(x + w, y, 15, '#2f8f5b', 'Cl⁻') : ball(x + w, y, 12, '#d9773b', 'Na⁺'); else if (i % 2 === 0) { rect(g, x - 14 + w, y - 11, 40, 22, '#c7a27c', 9); say(g, 'sugar', x + 6 + w, y + 1, '#ffffff', 'center', 10.5, '850'); } } }
    else { const n = salt ? 8 : 5, W = x1 - x0 - 60; for (let i = 0; i < n; i++) { const pos = i % 2 === 0, seed = frac(i * 0.618 + 0.1), y = salt ? 101 + i * 18.5 : 104 + i * 29, u = salt ? frac(seed + (pos ? -1 : 1) * go * t / W + 40) : frac(seed + 0.008 * Math.sin(t + i)), x = x0 + 30 + u * W; if (salt) pos ? ball(x, y, 11, '#d9773b', 'Na⁺') : ball(x, y, 13.5, '#2f8f5b', 'Cl⁻'); else { rect(g, x - 20, y - 11, 40, 22, '#c7a27c', 9); say(g, 'sugar', x, y + 1, '#ffffff', 'center', 10.5, '850'); } } }
    say(g, salt ? (st === 0 ? 'The ions are locked in their places.' : on ? 'Na⁺ drifts to −, and Cl⁻ to +.' : 'The ions are free to move.') : 'Sugar molecules have no charge.', 20, 276, salt && st ? GREEN : ink, 'left', 14, '850');
  },
  b(g, p, t) {
    const i = cellCurrent(p), B = clamp(i / 200); head(g, 'IN THE CIRCUIT');
    path(g, [[70, 210], [70, 80], [370, 80], [370, 210], [250, 210]], SLATE, 3); path(g, [[70, 210], [190, 210]], SLATE, 3); 
    for (let k = 0; k < 10 && i > 0; k++) { const u = frac(t * (0.05 + B * 0.25) + k / 10), L = [[190, 210], [70, 210], [70, 80], [370, 80], [370, 210], [250, 210]], seg = [120, 130, 300, 130, 120]; let d = u * 800, s = 0; while (s < 4 && d > seg[s]) d -= seg[s++]; const f = d / seg[s], [a, b] = [L[s], L[s + 1]]; circ(g, a[0] + (b[0] - a[0]) * f, a[1] + (b[1] - a[1]) * f, 4, EC, '#ffffff'); }
    rect(g, 176, 194, 88, 32, '#dfe8f5', 6); say(g, 'the beaker', 220, 210, ink, 'center', 13, '800');
    if (B > 0) wash(g, 0.2 + 0.5 * B, () => circ(g, 220, 80, 22 + 26 * B, '#ffd65c')); circ(g, 220, 80, 19, B > 0 ? '#fff2b8' : '#eef2f9', SLATE); path(g, [[211, 88], [215, 74], [220, 86], [225, 74], [229, 88]], B > 0 ? '#e07a1f' : '#8a9bb8', 2.5);
    rect(g, 56, 116, 28, 52, '#ffe2a0', 6); g.strokeStyle = SLATE; g.lineWidth = 2; g.strokeRect(56, 116, 28, 52); say(g, '+', 70, 130, RUST, 'center', 17, '900'); say(g, '−', 70, 154, EC, 'center', 17, '900'); say(g, `${fmt(p.volts)} V`, 96, 142, ink, 'left', 15, '900');
    circ(g, 370, 144, 24, '#ffffff', SLATE); say(g, 'mA', 370, 145, ink, 'center', 13, '900'); say(g, fmt(i), 336, 144, i ? GREEN : ink, 'right', 24, '900');
    say(g, i ? 'The lamp glows: charges move all the way round.' : p.volts ? 'No current: nothing carries charge across.' : 'Turn up the voltage.', 20, 262, i ? GREEN : RUST, 'left', 14.5, '850');
  },
  msg: p => { const salt = Math.round(p.stuff) === 0, st = Math.round(p.state); return !salt ? 'Sugar is made of molecules. It has nothing to carry a current, wet or melted.' : st ? 'The ions are free, so they carry charge from rod to rod.' : 'A dry salt crystal is full of ions, but none of them can move away.'; }
});

// ---------- C11: electrons that change hands ----------
export const transfer = twoPanels('transfer', {
  chips: p => { const s = swap(p), k = n => n > 1 ? sub(String(n)) : ''; return [[`${cap1(s.m[2])} and ${s.n[2]}`, `${s.m[0]} + ${s.n[0]}`, C1], [`${plural(s.moved, 'electron')} change${s.moved === 1 ? 's' : ''} hands`, plural(s.moved, 'electron'), C3], [`${cap1(s.m[2])} ${s.n[3]}, ${s.m[0]}${k(s.metals)}${s.n[0]}${k(s.takers)}`, `${s.m[0]}${k(s.metals)}${s.n[0]}${k(s.takers)}`, C4]]; },
  a(g, p, t) {
    const s = swap(p), u = clamp(frac(t / 5) * 2.2 - 0.3), yAt = (n, i) => 158 + (i - (n - 1) / 2) * (n > 2 ? 78 : 96), R = Math.max(s.metals, s.takers) > 2 ? 26 : 32;
    head(g, 'WHO GIVES, AND WHO TAKES');
    const atom = (x, y, sym, own, c, q) => { ring(g, x, y, R, c, 2.2); circ(g, x, y, 15, c); say(g, sym, x, y + 1, '#ffffff', 'center', 14, '900'); for (let i = 0; i < own; i++) { const a = -Math.PI / 2 + (i + 0.5) * 2 * Math.PI / 8; circ(g, x + R * Math.cos(a), y + R * Math.sin(a), 4, c === ORANGE ? ORANGE : TEAL, '#ffffff'); } if (q && u >= 1) say(g, q, x + (c === ORANGE ? -R - 16 : R + 18), y, ink, 'center', 16, '900'); };
    for (let i = 0; i < s.metals; i++) atom(110, yAt(s.metals, i), s.m[0], 0, ORANGE, superscript(s.m[1])); for (let j = 0; j < s.takers; j++) atom(320, yAt(s.takers, j), s.n[0], 8 - s.n[1], TEAL, superscript(-s.n[1]));
    for (let e = 0; e < s.moved; e++) { const i = Math.floor(e / s.m[1]), j = Math.floor(e / s.n[1]), a = -Math.PI / 2 + (8 - s.n[1] + e % s.n[1] + 0.5) * Math.PI / 4, ya = yAt(s.metals, i) + (e % s.m[1] - (s.m[1] - 1) / 2) * 15, xb = 320 + R * Math.cos(a), yb = yAt(s.takers, j) + R * Math.sin(a), xa = 110 + Math.sqrt(R * R - (ya - yAt(s.metals, i)) ** 2); circ(g, xa + (xb - xa) * u, ya + (yb - ya) * u, 4.6, ORANGE, '#ffffff'); }
    say(g, 'the metal gives', 110, 40, '#a8501c', 'center', 13, '850'); say(g, 'the non-metal takes', 320, 40, '#0b6b6d', 'center', 13, '850');
  },
  b(g, p) {
    const s = swap(p), k = n => n > 1 ? sub(String(n)) : '', y1 = 84, y2 = 150, w = 300 / Math.max(3, s.moved); head(g, 'THE CHARGES MUST CANCEL');
    say(g, `${plural(s.metals, 'ion')} ${s.m[0]}${superscript(s.m[1])}`, 20, y1 - 26, ink, 'left', 14, '850'); say(g, `${plural(s.takers, 'ion')} ${s.n[0]}${superscript(-s.n[1])}`, 20, y2 - 26, ink, 'left', 14, '850');
    for (let i = 0; i < s.metals; i++) { rect(g, 20 + i * w * s.m[1], y1 - 12, w * s.m[1] - 4, 24, '#f7d9c4', 6); for (let e = 0; e < s.m[1]; e++) say(g, '+', 20 + (i * s.m[1] + e + 0.5) * w - 2, y1, '#a8501c', 'center', 17, '900'); }
    for (let i = 0; i < s.takers; i++) { rect(g, 20 + i * w * s.n[1], y2 - 12, w * s.n[1] - 4, 24, '#cdeeed', 6); for (let e = 0; e < s.n[1]; e++) say(g, '−', 20 + (i * s.n[1] + e + 0.5) * w - 2, y2, '#0b6b6d', 'center', 17, '900'); }
    say(g, `${s.moved} plus and ${s.moved} minus: together 0`, 20, 196, GREEN, 'left', 15, '900');
    say(g, `${s.m[0]}${k(s.metals)}${s.n[0]}${k(s.takers)}`, 20, 238, ink, 'left', 30, '900'); say(g, `${s.m[2]} ${s.n[3]}`, 160, 240, muted, 'left', 15, '800');
  },
  msg: p => { const s = swap(p); return s.metals === 1 && s.takers === 1 ? 'What one atom gives, one atom takes: one of each.' : 'It takes more than one atom, so that nobody has electrons left over or missing.'; }
});

// ---------- C13: masses in a formula ----------
export const fmass = twoPanels('fmass', {
  chips: p => { const m = fmassOf(p), k = (s, n) => n ? s + (n > 1 ? sub(String(n)) : '') : '', c = Math.round(p.c), h = Math.round(p.h), o = Math.round(p.o); return [[`${k('C', c)}${k('H', h)}${k('O', o)}` || 'no atoms yet', `${k('C', c)}${k('H', h)}${k('O', o)}` || 'no atoms', C1], [`${m} u`, `${m} u`, C4], [`Carbon: ${fmt(carbonShare(p))}% of the mass`, `C ${fmt(carbonShare(p))}%`, C3]]; },
  a(g, p) {
    const list = [...Array(Math.round(p.c)).fill('C'), ...Array(Math.round(p.o)).fill('O'), ...Array(Math.round(p.h)).fill('H')], n = list.length, per = n > 28 ? 11 : n > 15 ? 9 : 7, dx = 390 / per, r = { C: Math.min(16, dx * 0.42), O: Math.min(17, dx * 0.44), H: Math.min(10, dx * 0.28) };
    head(g, 'THE ATOMS'); list.forEach((s, i) => { const x = 25 + dx * (i % per + 0.5), y = 62 + Math.floor(i / per) * Math.min(44, dx) ; circ(g, x, y, r[s], TINT[s], '#ffffff'); say(g, s, x, y + 1, '#ffffff', 'center', s === 'H' ? 11 : 13.5, '900'); });
    say(g, compound(p) ? cap1(compound(p)) : n ? 'No name in this little list' : 'Add some atoms.', 20, 274, compound(p) ? GREEN : muted, 'left', 15, '900');
  },
  b(g, p) {
    const m = fmassOf(p), rows = [['C', Math.round(p.c), 12], ['H', Math.round(p.h), 1], ['O', Math.round(p.o), 16]]; head(g, 'THEIR MASSES');
    rows.forEach(([s, n, a], i) => { const y = 52 + i * 30; circ(g, 32, y, 11, TINT[s]); say(g, s, 32, y + 1, '#ffffff', 'center', 13, '900'); say(g, `${n} × ${a} u`, 56, y, ink, 'left', 15, '850'); say(g, `= ${n * a} u`, 210, y, ink, 'right', 15, '900'); say(g, m ? `${fmt(100 * n * a / m)}%` : '–', 300, y, TINT[s], 'right', 15, '900'); });
    line(g, 56, 134, 212, 134, SLATE, 2); say(g, 'together', 56, 154, ink, 'left', 14, '850'); say(g, `${m} u`, 210, 154, GREEN, 'right', 18, '900');
    let x = 20; rect(g, 20, 188, 400, 34, '#e6edf8', 5); if (m) rows.forEach(([s, n, a]) => { const w = 400 * n * a / m; if (w > 0) { rect(g, x, 188, Math.max(1.5, w - 1.5), 34, TINT[s], 4); if (w > 34) say(g, s, x + w / 2, 206, '#ffffff', 'center', 15, '900'); x += w; } });
    say(g, '0%', 20, 238, muted, 'left', 12, '800'); say(g, 'shares of the mass', 220, 238, ink, 'center', 13, '800'); say(g, '100%', 420, 238, muted, 'right', 12, '800');
  },
  msg: p => p.o > 0 && p.h > 0 ? 'Hydrogen has the most atoms in many formulas, and still the smallest share of the mass.' : 'Multiply each atomic mass by the number of its atoms, and add up.'
});

// ---------- A5: inside a metal wire ----------
export const metal = twoPanels('metal', {
  chips: p => [[`Copper at ${fmt(p.temp)} °C`, `${fmt(p.temp)} °C`, C2], [`${fmt(p.volts, 1)} V`, `${fmt(p.volts, 1)} V`, C5], [`Current ${fmt(wireI(p), 2)} A`, `${fmt(wireI(p), 2)} A`, C4]],
  a(g, p, t) {
    const push = Math.round(p.push), s = 52, jig = 0.6 + Math.sqrt(Math.max(0, p.temp + 273)) * 0.14, v = wireI(p) * 26; head(g, 'IONS IN A SEA OF ELECTRONS');
    rect(g, 14, 40, 412, 208, '#eaf1fd', 10); g.save(); g.beginPath(); g.rect(14, 40, 412, 208); g.clip();
    for (let i = 0; i < 46; i++) { const sx = rnd(i, 1), sy = rnd(i, 2), w = 9 * Math.sin(t * (2.6 + sx * 2) + i * 5), h = 8 * Math.cos(t * (3.1 + sy) + i * 3); circ(g, 14 + ((sx * 412 - v * t + w) % 412 + 412) % 412, 46 + sy * 196 + h, 3.4, EC); }
    for (let j = 0; j < 4; j++) for (let i = -2; i < 9; i++) { const dx = j < 2 ? push * s : 0, x = 14 + s * (i + 0.5) + (j % 2 ? 0 : s / 2) + dx, y = 66 + j * 52, q = i * 3.1 + j * 1.7; if (x < -10 || x > 450) continue; circ(g, x + jig * Math.sin(t * 11 + q), y + jig * Math.cos(t * 9 + q * 2), 17, i === 3 ? '#b8652b' : '#d9884e', '#ffffff'); say(g, '+', x + jig * Math.sin(t * 11 + q), y + jig * Math.cos(t * 9 + q * 2) + 1, '#ffffff', 'center', 16, '900'); }
    g.restore(); if (push) { arrow(g, 40, 148, 40 + push * 34, 148, RUST, 3); }
    say(g, push ? `The upper rows slipped by ${plural(push, 'place')}. The wire still holds.` : 'Blue: electrons that belong to no single ion.', 20, 272, push ? RUST : muted, 'left', 13.5, '800');
  },
  b(g, p, t) {
    const I = wireI(p), push = Math.round(p.push); head(g, 'WHAT IT MEANS FOR THE WIRE');
    say(g, 'Current', 20, 46, ink, 'left', 13.5, '850'); say(g, `${fmt(I, 2)} A`, 420, 46, GREEN, 'right', 17, '900'); rect(g, 20, 60, 400, 18, '#e6edf8', 6); rect(g, 20, 60, Math.min(400, I * 400 / 6.2), 18, TEAL, 6);
    say(g, 'at 20 °C it would be', 20, 94, muted, 'left', 12.5, '750'); say(g, `${fmt(p.volts / 2, 2)} A`, 420, 94, muted, 'right', 13, '850');
    say(g, 'The same push on a salt crystal', 20, 128, ink, 'left', 13.5, '850');
    const sh = push % 2 ? 1 : 0, gap = push && sh ? 14 + 4 * Math.sin(t * 2) : 0; for (let j = 0; j < 4; j++) for (let i = 0; i < 8; i++) { const pos = (i + j + (j < 2 ? push : 0)) % 2 === 0, x = 40 + i * 30 + (j < 2 ? push * 5 : 0), y = 152 + j * 26 + (j < 2 ? -gap * 0.5 : gap * 0.5) + 6; circ(g, x, y, pos ? 9.5 : 12, pos ? '#d9773b' : '#2f8f5b', '#ffffff'); say(g, pos ? '+' : '−', x, y + 1, '#ffffff', 'center', 13, '900'); }
    say(g, !push ? 'plus beside minus' : sh ? 'plus meets plus:' : 'plus beside minus', 300, 176, sh ? RUST : GREEN, 'left', 13.5, '850'); say(g, !push ? 'everywhere' : sh ? 'it cracks' : 'again', 300, 196, sh ? RUST : GREEN, 'left', 13.5, '850');
    say(g, push ? 'Metal bends. Salt breaks.' : 'Push the layers, and compare.', 20, 278, ink, 'left', 14.5, '900');
  },
  msg: p => p.temp > 60 ? 'In a hot wire the ions shake more and get in the electrons’ way.' : p.temp < -20 ? 'In a cold wire the ions are quiet, and the electrons get through easily.' : 'The electrons are free, so a small voltage sets them all moving.'
});

// ---------- T2: how fast does a tablet dissolve? ----------
export const tablet = twoPanels('tablet', {
  chips: p => [[`Water at ${fmt(p.temp)} °C`, `${fmt(p.temp)} °C`, C2], [`The tablet ${PIECES[Math.round(p.pieces)]}`, PIECES[Math.round(p.pieces)], C1], [`Average of five: ${fmt(meanTime(p))} s`, `${fmt(meanTime(p))} s`, C4]],
  a(g, p, t) {
    const T = tryTime(p, Math.round(p.trial)), u = clamp(frac(t / 9) * 1.25), left = 1 - u, n = [1, 2, 4, 14][Math.round(p.pieces)], x = 180, y0 = 246; head(g, `TRY ${Math.round(p.trial)} OF 5`);
    rect(g, x - 62, 92, 124, y0 - 92, tone('#d8ecfb', '#1c3550'), 6); path(g, [[x - 64, 66], [x - 60, y0 + 2], [x + 60, y0 + 2], [x + 64, 66]], GLASS, 3);
    if (left > 0) for (let i = 0; i < n; i++) { const w = (n === 1 ? 56 : n === 2 ? 32 : n === 4 ? 22 : 7) * Math.sqrt(left), px = x + (n === 1 ? 0 : ((i + 0.5) / n - 0.5) * 104), py = y0 - 4 - (n > 4 ? (i % 3) * 6 : 0); rect(g, px - w / 2, py - Math.max(3, 14 * left) * (n > 4 ? 0.5 : 1), w, Math.max(3, 14 * left) * (n > 4 ? 0.5 : 1), '#ffffff', 3); g.strokeStyle = '#c4cede'; g.lineWidth = 1.2; g.strokeRect(px - w / 2, py - Math.max(3, 14 * left) * (n > 4 ? 0.5 : 1), w, Math.max(3, 14 * left) * (n > 4 ? 0.5 : 1)); }
    if (left > 0) for (let i = 0; i < 18; i++) { const v = frac(t * (0.5 + (i % 5) * 0.09) + i * 0.171); circ(g, x - 50 + rnd(i, 3) * 100, y0 - 18 - v * 128, 1.8 + 2 * v, '#ffffff', '#9fc3e4'); }
    thermo(g, 292, 232, 128, p.temp, 0, 100); say(g, `${fmt(p.temp)} °C`, 312, 232, ink, 'left', 14, '850');
    rect(g, 306, 60, 112, 44, '#16233a', 8); say(g, `${fmt(u * T)} s`, 362, 83, '#8ef0b4', 'center', 20, '900');
    say(g, left > 0 ? 'still fizzing' : `gone after ${fmt(T)} s`, 20, 276, left > 0 ? muted : GREEN, 'left', 14, '850');
  },
  b(g, p) {
    const L = tablets(p), m = meanTime(p), top = Math.max(20, Math.ceil(m * 1.35 / 20) * 20), X = v => 40 + 370 * v / top; head(g, 'FIVE TRIES, THE SAME WAY EACH TIME');
    line(g, 40, 206, 412, 206, SLATE, 2); for (let i = 0; i <= 4; i++) { const v = top * i / 4; line(g, X(v), 206, X(v), 213, SLATE, 1.6); say(g, fmt(v), X(v), 224, ink, 'center', 12.5, '750'); } say(g, 'time in seconds', 226, 244, ink, 'center', 13, '800');
    L.forEach((v, i) => { const y = 58 + i * 26, on = i + 1 === Math.round(p.trial); line(g, 40, y, X(v), y, '#dbe4f2', 2); circ(g, X(v), y, on ? 9 : 7, on ? ORANGE : BLUE, '#ffffff'); say(g, String(i + 1), 26, y, on ? '#a8501c' : muted, 'center', 13, on ? '900' : '750'); });
    line(g, X(m), 44, X(m), 206, GREEN, 2.5, [6, 4]); say(g, `average ${fmt(m)} s, from ${fmt(Math.min(...L))} to ${fmt(Math.max(...L))} s`, 20, 276, GREEN, 'left', 14.5, '900');
  },
  msg: () => 'No two tries are quite the same. That is why one try is never enough.'
});
