// Chemistry, batch 3 (A2, C6, C7, A3, C8): rays in a tube, building an atom, the shells of the first twenty elements,
// hydrogen's jumps, lamps through a spectroscope, and isotopes. The numbers are those of src/app/engine/chem3.js.
import { twoPanels, fmt } from './frame.js';
import { say, tone, shape2, C1, C2, C3, C4, C5, BLUE, ORANGE, TEAL, SLATE, GROUND, PURPLE } from './kit.js';
import { play } from './scenes9.js';
import { beamOf, raySpeed, byPlates, byCoils, spotAt, massNumber, netCharge, zValency, zOuter, levelE, jumpOf, jumpE, jumpNm, lampOf, blur, seenLines, pairOf, averageMass } from '../app/engine/chem3.js';
import { fillShells, valencyOf, outerOf, symbolOf, nameOf, superscript, shellWords, spots } from '../app/engine/shells.js';

const GLASS = '#5d7699', RAD = Math.PI / 180, frac = v => v - Math.floor(v), clamp = (v, a = 0, b = 1) => Math.max(a, Math.min(b, v));
const wash = (g, a, f) => { g.globalAlpha = a; f(); g.globalAlpha = 1; };
const words = (g, list, x, y, dy, c, align = 'left', size = 12.5, weight = '750') => list.forEach((s, i) => say(g, s, x, y + i * dy, c, align, size, weight));
const ring = (g, x, y, r, c, w = 2, dash = []) => { g.beginPath(); g.arc(x, y, r, 0, 7); g.setLineDash(dash); g.strokeStyle = c; g.lineWidth = w; g.stroke(); g.setLineDash([]); };
const PC = '#d1495b', NC = '#8c9bb3', EC = '#2f63d8';   // protons, neutrons, electrons
const small = n => String(n).replace(/\d/g, d => '₀₁₂₃₄₅₆₇₈₉'[d]), high = n => String(n).replace(/\d/g, d => '⁰¹²³⁴⁵⁶⁷⁸⁹'[d]);
const plural = (n, w) => `${n} ${w}${n === 1 ? '' : 's'}`;

// ---------- A2: rays between two plates and two coils ----------
const RAY = ['#2f63d8', '#d1495b', '#d9773b', '#8c9bb3'], SCALE = 17;   // px for 1 cm on the screen
const off = p => Math.abs(spotAt(p)) > 6;
export const tube = twoPanels('tube', {
  chips: p => { const b = beamOf(p), y = spotAt(p); return [[b.name, b.short, C1], [`Plates ${fmt(p.plates)} V, coils ${fmt(p.field, 2)} mT`, `${fmt(p.plates)} V, ${fmt(p.field, 2)} mT`, C3], [off(p) ? 'Off the screen' : Math.abs(y) < 0.02 ? 'The spot is in the middle' : `The spot is ${fmt(Math.abs(y), 2)} cm ${y > 0 ? 'above' : 'below'} the middle`, off(p) ? 'Off the screen' : `${fmt(y, 2)} cm`, C4]]; },
  a(g, p, t) {
    const b = beamOf(p), k = Math.round(p.beam), c = RAY[k], y0 = 150, xm = 182, xs = 396, y = clamp(spotAt(p), -7, 7) * SCALE, on = p.plates > 0;
    say(g, 'THE TUBE FROM THE SIDE', 20, 18, ink, 'left', 14, '900');
    g.beginPath(); g.moveTo(30, 122); g.lineTo(250, 122); g.lineTo(xs + 8, 40); g.quadraticCurveTo(xs + 24, y0, xs + 8, 260); g.lineTo(250, 178); g.lineTo(30, 178); g.quadraticCurveTo(18, y0, 30, 122); g.closePath(); g.fillStyle = tone('#f2f8ff', '#16233a'); g.fill(); g.strokeStyle = GLASS; g.lineWidth = 3; g.stroke();
    // the coils: a shaded disc behind the plates
    if (p.field > 0) { wash(g, 0.15 + p.field * 0.7, () => circ(g, xm, y0, 46, '#b9a6ea')); ring(g, xm, y0, 46, PURPLE, 2, [5, 4]); }
    line(g, xm - 34, y0 - 18, xm + 34, y0 - 18, on ? PC : SLATE, 5); line(g, xm - 34, y0 + 18, xm + 34, y0 + 18, on ? EC : SLATE, 5);
    say(g, on ? 'plate +' : 'plate', xm, y0 - 62, on ? '#b23a4c' : ink, 'center', 13, '850'); say(g, on ? 'plate −' : 'plate', xm, y0 + 64, on ? '#2a55bd' : ink, 'center', 13, '850'); if (p.field > 0) say(g, 'coils', xm + 52, y0 + 48, '#6a4fc0', 'left', 12.5, '800');
    if (k === 3) { rect(g, 40, y0 - 14, 34, 28, '#6d7c95', 5); say(g, 'metal', 57, y0 + 34, ink, 'center', 12, '750'); }
    else { line(g, 48, y0 - 16, 48, y0 + 16, SLATE, 6); line(g, 92, y0 - 16, 92, y0 - 4, SLATE, 6); line(g, 92, y0 + 4, 92, y0 + 16, SLATE, 6); say(g, k ? '+' : '−', 48, y0 - 41, k ? '#b23a4c' : '#2a55bd', 'center', 17, '900'); say(g, k ? '−' : '+', 92, y0 - 41, k ? '#2a55bd' : '#b23a4c', 'center', 17, '900'); say(g, `${fmt(p.volts)} V`, 70, y0 + 42, ink, 'center', 12.5, '800'); }
    const x0 = k === 3 ? 74 : 50, at = x => x < xm - 34 ? 0 : x > xm + 34 ? (x - xm) / (xs - xm) * y : y / (xs - xm) * (x - xm + 34) ** 2 / 136;
    line(g, x0, y0, xs + 8, y0, '#c2cfe2', 1.5, [3, 5]);
    const pts = Array.from({ length: 60 }, (_, i) => { const x = x0 + (xs + 6 - x0) * i / 59; return [x, y0 - at(x)]; }); wash(g, 0.5, () => path(g, pts, c, 5));
    for (let i = 0; i < 7; i++) { const x = x0 + (xs - x0) * frac(t * 0.45 + i / 7); circ(g, x, y0 - at(x), 3.6, c, '#ffffff'); }
    if (!off(p)) { wash(g, 0.35, () => circ(g, xs + 8, y0 - y, 13, '#7fd36b')); circ(g, xs + 8, y0 - y, 6, '#49a637', '#ffffff'); }
    say(g, 'screen', xs + 6, 282, ink, 'center', 12.5, '750');
    say(g, k === 3 ? 'knocked out of a metal by alpha particles' : k ? 'positive ions, through a hole in the cathode' : 'electrons leave the cathode', 20, 282, muted, 'left', 12.5, '750');
  },
  b(g, p) {
    const b = beamOf(p), rows = [['The plates alone', byPlates(p)], ['The coils alone', byCoils(p)], ['Together', spotAt(p)]], x = v => 220 + clamp(v, -6, 6) * 28;
    say(g, 'WHERE THE SPOT GOES (cm)', 20, 18, ink, 'left', 14, '900');
    line(g, 220, 40, 220, 188, SLATE, 2); say(g, 'down', 52, 193, muted, 'left', 12, '750'); say(g, 'up', 388, 193, muted, 'right', 12, '750');
    rows.forEach(([name, v], i) => { const y = 64 + i * 50, w = x(v) - 220; say(g, name, 20, y - 14, ink, 'left', 13, '800'); rect(g, 52, y, 336, 16, '#e6edf8', 6); if (Math.abs(w) > 1) rect(g, Math.min(220, 220 + w), y, Math.abs(w), 16, i === 2 ? TEAL : i ? PURPLE : ORANGE, 4); say(g, fmt(v, 2), 420, y - 14, ink, 'right', 14, '900'); });
    line(g, 20, 206, 420, 206, '#dfe8f5', 1.5);
    say(g, b.q ? `Speed: ${fmt(raySpeed(p) / 1000)} km/s` : 'No charge', 20, 226, ink, 'left', 14, '850'); say(g, `Mass: ${b.m < 0.1 ? '1/1840 of a proton' : b.m > 5 ? '20 protons' : 'about one proton'}`, 420, 226, ink, 'right', 14, '850');
    const none = !b.q, even = Math.abs(spotAt(p)) < 0.05 && p.plates > 0 && p.field > 0;
    words(g, none ? ['Neither the plates nor the coils can push it.', 'That is why it was found last, in 1932.'] : even ? ['The two pushes cancel: the rays go straight on.', 'Then speed = E ÷ B, without knowing the charge.'] : p.beam > 0.5 && p.field > 0 ? ['The coils hardly move it: it is far too heavy', 'for its charge.'] : [b.q < 0 ? 'Pulled to the plate marked +: negative.' : 'Pulled to the plate marked −: positive.', 'A higher tube voltage means faster rays.'], 20, 254, 20, none || even ? '#0b6b52' : ink, 'left', 13, '800');
  },
  msg: p => { const b = beamOf(p), y = spotAt(p); return !b.q ? 'No field can turn a particle without charge.' : p.plates === 0 && p.field === 0 ? 'Without fields the rays go straight on.' : off(p) ? 'The rays miss the screen. Turn a field down.' : Math.abs(y) < 0.05 ? 'The electric and the magnetic push are equal and opposite.' : b.q > 0 ? 'Positive rays bend the other way.' : 'Electrons are so light that weak fields bend them.'; }
});

// ---------- C6: build an atom ----------
// Shares in nature, in per cent, of the isotopes that are not radioactive or hardly so.
const NATURAL = { 1: { 1: 99.99, 2: 0.01 }, 2: { 3: 0.0001, 4: 100 }, 3: { 6: 7.6, 7: 92.4 }, 4: { 9: 100 }, 5: { 10: 19.9, 11: 80.1 }, 6: { 12: 98.9, 13: 1.1 }, 7: { 14: 99.6, 15: 0.4 }, 8: { 16: 99.8, 17: 0.04, 18: 0.2 }, 9: { 19: 100 }, 10: { 20: 90.5, 21: 0.3, 22: 9.2 }, 11: { 23: 100 }, 12: { 24: 79, 25: 10, 26: 11 }, 13: { 27: 100 }, 14: { 28: 92.2, 29: 4.7, 30: 3.1 }, 15: { 31: 100 }, 16: { 32: 95, 33: 0.8, 34: 4.2, 36: 0.01 }, 17: { 35: 75.8, 37: 24.2 }, 18: { 36: 0.3, 38: 0.1, 40: 99.6 }, 19: { 39: 93.3, 40: 0.01, 41: 6.7 }, 20: { 40: 96.9, 42: 0.6, 43: 0.1, 44: 2.1 } };
const nucleus = (g, x, y, P, N, r) => {
  const n = P + N, balls = []; let p = P, m = N;
  for (let i = 0; i < n; i++) { const pick = p > 0 && (m === 0 || p / (p + m) > ((i * 0.618) % 1)); if (pick) p--; else m--; const d = Math.sqrt(i) * r * 0.98, a = i * 2.39996; balls.push([x + d * Math.cos(a), y + d * Math.sin(a), pick]); }
  balls.reverse().forEach(([a, b, pro]) => circ(g, a, b, r, pro ? PC : NC, '#ffffff'));
  return Math.sqrt(Math.max(1, n)) * r;
};
// Shells with their electrons. turn: degrees by which the whole ring has moved on.
const electrons = (g, x, y, list, r0, dr, turn = 0, c = EC, hot = -1) => list.forEach((n, i) => { const r = r0 + i * dr; ring(g, x, y, r, i === hot ? ORANGE : '#9fb0ca', i === hot ? 3 : 1.8); spots(n, i === 0).forEach(a => { const b = (a + turn * (i % 2 ? -1 : 1) / (i + 1)) * RAD; circ(g, x + r * Math.cos(b), y + r * Math.sin(b), 6, i === hot ? ORANGE : c, '#ffffff'); }); });
const whole = p => ({ P: Math.round(p.protons), N: Math.round(p.neutrons), E: Math.round(p.electrons) });
export const atom = twoPanels('atom', {
  chips: p => { const { P } = whole(p), q = netCharge(p); return [[`${nameOf(P)}, ${symbolOf(P)}`, nameOf(P), C1], [`Mass number ${massNumber(p)}`, `A = ${massNumber(p)}`, C5], [q ? `An ion: charge ${Math.abs(q)}${q > 0 ? '+' : '−'}` : 'An atom: no charge', q ? `charge ${Math.abs(q)}${q > 0 ? '+' : '−'}` : 'no charge', C4]]; },
  a(g, p, t) {
    const { P, N, E } = whole(p), f = fillShells(E), x = 220, y = 158;
    say(g, 'THE ATOM, NOT TO SCALE', 20, 18, ink, 'left', 14, '900');
    electrons(g, x, y, f.length ? f : [0], 52, 25, t * 22);
    nucleus(g, x, y, P, N, P + N > 24 ? 5.4 : P + N > 10 ? 6.4 : 8);
    [['protons', PC], ['neutrons', NC], ['electrons', EC]].forEach(([s, c], i) => { circ(g, 26, 236 + i * 20, 6, c, '#ffffff'); say(g, s, 38, 236 + i * 20, ink, 'left', 12.5, '750'); });
  },
  b(g, p) {
    const { P, N, E } = whole(p), A = P + N, q = P - E, share = (NATURAL[P] || {})[A];
    rect(g, 20, 14, 150, 128, tone('#fffbe9', '#2b2a1c'), 12); g.strokeStyle = '#d8c98e'; g.lineWidth = 2; g.strokeRect(20, 14, 150, 128);
    say(g, symbolOf(P), 100, 74, ink, 'center', 52, '900'); g.textAlign = 'right'; say(g, String(A), 66, 42, '#7a5a00', 'right', 20, '900'); say(g, String(P), 66, 104, '#b23a4c', 'right', 20, '900'); if (q) say(g, `${Math.abs(q) > 1 ? Math.abs(q) : ''}${q > 0 ? '+' : '−'}`, 134, 42, '#2a55bd', 'left', 20, '900'); say(g, nameOf(P), 95, 126, ink, 'center', 14, '800');
    [['Protons', P, 'the atomic number', PC], ['Neutrons', N, '', NC], ['Electrons', E, q ? '' : 'as many as protons', EC]].forEach(([s, v, note, c], i) => { const y = 32 + i * 36; circ(g, 194, y, 7, c, '#ffffff'); say(g, s, 208, y, ink, 'left', 14, '800'); say(g, String(v), 310, y, ink, 'right', 17, '900'); if (note) say(g, note, 318, y, muted, 'left', 12, '750'); });
    line(g, 184, 124, 420, 124, SLATE, 2); say(g, 'Mass number', 186, 142, ink, 'left', 14, '850'); say(g, `${P} + ${N} = ${A}`, 420, 142, '#7a5a00', 'right', 17, '900');
    say(g, 'Shells:', 20, 178, ink, 'left', 14, '800'); say(g, E ? shellWords(fillShells(E)) : 'no electrons', 80, 178, ink, 'left', 17, '900');
    say(g, 'Charge:', 230, 178, ink, 'left', 14, '800'); say(g, q ? `${q > 0 ? '+' : '−'}${Math.abs(q)}` : '0', 296, 178, q ? '#2a55bd' : '#0b6b52', 'left', 17, '900');
    line(g, 20, 200, 420, 200, '#dfe8f5', 1.5);
    say(g, 'In nature', 20, 220, ink, 'left', 14, '850');
    const known = Object.keys(NATURAL[P] || {}).length; words(g, share === undefined ? ['This nucleus is not found in nature,', 'or it is radioactive and very rare.'] : share >= 99.95 && known === 1 ? [`Every ${nameOf(P)} atom has this mass number.`] : [`${share < 0.001 ? 'About one in a million' : `${fmt(share)}%`} of all ${nameOf(P)} atoms ${share < 0.001 ? 'is' : 'are'} like this.`], 20, 244, 20, share === undefined ? '#b23a4c' : '#0b6b52', 'left', 13.5, '800');
  },
  msg: p => { const { P } = whole(p), q = netCharge(p); return q ? `${Math.abs(q)} ${q > 0 ? 'fewer' : 'more'} electron${Math.abs(q) === 1 ? '' : 's'} than protons: it is still ${nameOf(P)}, as an ion.` : 'The protons decide which element it is. The mass number counts protons and neutrons.'; }
});

// ---------- C7: the first twenty elements ----------
// After reacting: metals give their outer electrons, non-metals with 5 to 7 (and hydrogen, as a rule, shares one) fill up to 8.
const METALS = [3, 4, 11, 12, 13, 19, 20];
const fate = z => { const v = outerOf(z), w = valencyOf(z); return !w ? ['keeps', z] : METALS.includes(z) ? ['gives', z - v] : v >= 5 && z > 1 ? ['takes', z + w] : ['shares', z]; };
const fateText = z => { const [verb, n] = fate(z), w = valencyOf(z); return verb === 'keeps' ? 'full outer shell: it does not react' : verb === 'shares' ? `shares ${plural(w, 'electron')}` : `${verb} ${plural(w, 'electron')}: ${symbolOf(z)}${superscript(z - n)}`; };
export const shells = twoPanels('shells', {
  chips: p => { const z = Math.round(p.z); return [[`Number ${z}: ${nameOf(z)}, ${symbolOf(z)}`, `${z}: ${nameOf(z)}`, C1], [`Shells ${shellWords(fillShells(p.ion ? fate(z)[1] : z))}`, shellWords(fillShells(p.ion ? fate(z)[1] : z)), C3], [`Valency ${zValency(p)}`, `Valency ${zValency(p)}`, C4]]; },
  a(g, p, t) {
    const z = Math.round(p.z), n = p.ion ? fate(z)[1] : z, f = fillShells(n), x = 220, y = 152, q = z - n;
    say(g, p.ion ? 'AFTER IT HAS REACTED' : 'THE ATOM', 20, 18, ink, 'left', 14, '900');
    electrons(g, x, y, f.length ? f : [0], 42, 27, t * 14, EC, f.length - 1);
    circ(g, x, y, 25, '#fbe3e6', PC); say(g, `${z}+`, x, y - 1, '#9c2f40', 'center', 17, '900');
    say(g, symbolOf(z) + superscript(q), 410, 26, ink, 'right', 26, '900');
    say(g, f.length && n ? (outerOf(n) === (f.length === 1 ? 2 : 8) ? 'outer shell full' : `${plural(outerOf(n), 'outer electron')}`) : 'no electrons left', 20, 282, '#a84f1c', 'left', 13.5, '850');
  },
  b(g, p) {
    const z = Math.round(p.z), x0 = 40, w = 19, y0 = 196, h = 17, X = i => x0 + (i - 1) * w;
    say(g, 'OUTER ELECTRONS AND VALENCY', 20, 18, ink, 'left', 14, '900');
    for (let v = 0; v <= 8; v += 2) { line(g, x0 - 4, y0 - v * h, x0 + 20 * w, y0 - v * h, v ? '#dce8f8' : '#8a9bb8', v ? 1 : 2); say(g, String(v), x0 - 10, y0 - v * h, muted, 'right', 12, '750'); }
    for (let i = 1; i <= 20; i++) { const on = i === z, o = outerOf(i), v = valencyOf(i); rect(g, X(i) + 2, y0 - o * h, w - 4, o * h, on ? ORANGE : '#f3cfb4', 3); if (v) rect(g, X(i) + 6, y0 - v * h, w - 12, v * h, on ? '#0b5d5f' : '#7fb9ba', 2); if (on || i % 5 === 0 || i === 1) say(g, String(i), X(i) + w / 2, y0 + 13, on ? ink : muted, 'center', on ? 13 : 11.5, on ? '900' : '750'); }
    say(g, 'number of the element', x0 + 20 * w, y0 + 31, ink, 'right', 12, '750');
    rect(g, 40, y0 + 25, 12, 12, '#f3cfb4', 3); say(g, 'outer electrons', 58, y0 + 31, ink, 'left', 12, '750'); rect(g, 160, y0 + 25, 12, 12, '#7fb9ba', 3); say(g, 'valency', 178, y0 + 31, ink, 'left', 12, '750');
    say(g, `${nameOf(z)[0].toUpperCase()}${nameOf(z).slice(1)}: ${fateText(z)}`, 20, 262, '#0b6b52', 'left', 15, '900');
  },
  msg: p => { const z = Math.round(p.z), v = zOuter(p); return !valencyOf(z) ? 'A full outer shell: valency 0. These gases hardly ever react.' : v <= 4 ? 'Up to four outer electrons: the valency is their number.' : 'Five or more outer electrons: the valency is what is missing to 8.'; }
});

// ---------- A3: hydrogen's jumps ----------
export const rgbOf = nm => { const l = clamp(nm, 380, 750), r = l < 440 ? (440 - l) / 60 * 0.75 : l < 490 ? 0 : l < 510 ? 0 : l < 580 ? (l - 510) / 70 : 1, gr = l < 440 ? 0 : l < 490 ? (l - 440) / 50 : l < 580 ? 1 : l < 645 ? (645 - l) / 65 : 0, b = l < 490 ? 1 : l < 510 ? (510 - l) / 20 : 0, k = l < 420 ? 0.55 + 0.45 * (l - 380) / 40 : l > 700 ? 0.55 + 0.45 * (750 - l) / 50 : 1; return `rgb(${[r, gr, b].map(v => Math.round(255 * v * k)).join(',')})`; };
export const hueOf = nm => nm < 380 ? 'ultraviolet' : nm < 450 ? 'violet' : nm < 485 ? 'blue' : nm < 500 ? 'blue-green' : nm < 570 ? 'green' : nm < 590 ? 'yellow' : nm < 620 ? 'orange' : nm < 750 ? 'red' : 'infrared';
const seen = nm => nm >= 380 && nm <= 750, tint = nm => nm < 380 ? '#8a7fc7' : nm > 750 ? '#a0646c' : rgbOf(nm);
const LV = [0, 0, 96, 142, 173, 195, 213, 228];   // heights of the levels on the ladder (px), pulled apart at the top
const wiggle = (g, x, y, len, c, w = 4) => path(g, Array.from({ length: 41 }, (_, i) => [x + len * i / 40, y + 8 * Math.sin(i / 40 * Math.PI * 8)]), c, w);
export const jumpAt = t => play(t, 3, 1.6);
export const jumps = twoPanels('jumps', {
  chips: p => { const j = jumpOf(p), nm = jumpNm(p); return [[p.take ? `Up from level ${j.low} to level ${j.high}` : `Down from level ${j.high} to level ${j.low}`, p.take ? `${j.low} → ${j.high}` : `${j.high} → ${j.low}`, C1], [`${fmt(jumpE(p))} eV`, `${fmt(jumpE(p))} eV`, C5], [`${fmt(nm)} nm: ${hueOf(nm)}`, `${fmt(nm)} nm`, C4]]; },
  a(g, p, t) {
    const j = jumpOf(p), nm = jumpNm(p), c = tint(nm), y0 = 276, Y = n => y0 - LV[n], { q } = jumpAt(t), u = clamp((q - 0.3) / 0.35), from = p.take ? j.low : j.high, to = p.take ? j.high : j.low, x = 200, e = Y(from) + (Y(to) - Y(from)) * u;
    say(g, 'ENERGY LEVELS OF HYDROGEN', 20, 18, ink, 'left', 14, '900');
    for (let n = 1; n <= 7; n++) { const on = n === j.high || n === j.low; line(g, 90, Y(n), 300, Y(n), on ? ink : '#9fb0ca', on ? 3 : 1.6); say(g, `level ${n}`, 82, Y(n), on ? ink : muted, 'right', 12, on ? '850' : '700'); say(g, `${fmt(levelE(n), n === 1 ? 1 : 2)} eV`, 308, Y(n), on ? ink : muted, 'left', 12, on ? '850' : '700'); }
    line(g, x, Y(from), x, e, c, 5);
    const mid = (Y(j.low) + Y(j.high)) / 2; if (!p.take && u > 0) wash(g, 0.95, () => wiggle(g, 214 + 90 * clamp((q - 0.5) / 0.5), mid, 74, c)); if (p.take && u < 1) wiggle(g, 110 + 14 * clamp(q / 0.3), mid, 74, c);
    if (u >= 1 || u <= 0) circ(g, x, u >= 1 ? Y(to) : Y(from), 9, EC, '#ffffff'); else circ(g, x, e, 9, EC, '#ffffff');
  },
  b(g, p) {
    const j = jumpOf(p), nm = jumpNm(p), L = v => 24 + 392 * Math.log(v / 90) / Math.log(13000 / 90), V = v => 24 + 392 * (v - 380) / 370;
    say(g, 'EVERY LINE OF THESE JUMPS', 20, 18, ink, 'left', 14, '900');
    rect(g, 20, 40, 400, 50, tone('#1b2438', '#0b1120'), 6); for (let v = 380; v < 750; v += 5) wash(g, 0.28, () => rect(g, L(v), 40, L(v + 5) - L(v) + 0.6, 50, rgbOf(v)));
    for (let lo = 1; lo <= 6; lo++) for (let hi = lo + 1; hi <= 7; hi++) { const v = jumpNm({ high: hi, low: lo }), on = hi === j.high && lo === j.low; line(g, L(v), on ? 36 : 48, L(v), on ? 94 : 82, on ? '#ffffff' : '#7d8caa', on ? 4 : 1.5); }
    say(g, 'ultraviolet', 24, 106, muted, 'left', 12, '750'); say(g, 'seen', L(520), 106, muted, 'center', 12, '750'); say(g, 'infrared', 416, 106, muted, 'right', 12, '750');
    say(g, 'WHAT YOUR EYE CAN SEE', 20, 140, ink, 'left', 14, '900'); rect(g, 20, 156, 400, 46, tone('#1b2438', '#0b1120'), 6);
    for (let hi = 3; hi <= 7; hi++) { const v = jumpNm({ high: hi, low: 2 }), on = j.low === 2 && j.high === hi; if (on) wash(g, 0.35, () => rect(g, V(v) - 6, 156, 12, 46, rgbOf(v))); line(g, V(v), 158, V(v), 200, rgbOf(v), on ? 5 : 2.4); }
    for (let v = 400; v <= 700; v += 100) say(g, `${v}`, V(v), 216, muted, 'center', 12, '750'); say(g, 'nm', V(750), 216, muted, 'right', 12, '750');
    circ(g, 34, 252, 12, seen(nm) ? rgbOf(nm) : tone('#e6edf8', '#22304a'), SLATE); say(g, seen(nm) ? `${fmt(nm)} nm, ${hueOf(nm)}` : `${fmt(nm)} nm: ${hueOf(nm)}, no eye can see it`, 56, 252, seen(nm) ? '#0b6b52' : '#b23a4c', 'left', 15, '900');
    say(g, p.take ? 'Light of exactly this wavelength is swallowed.' : 'The energy of the jump leaves as one packet of light.', 20, 280, ink, 'left', 12.5, '750');
  },
  msg: p => { const j = jumpOf(p); return p.take ? 'An atom takes in only light whose energy fits one of its jumps.' : j.low === 2 ? 'Jumps down to level 2 give the lines you can see.' : j.low === 1 ? 'Jumps down to level 1 are large: ultraviolet light.' : 'Jumps that end higher up are small: infrared.'; }
});

// ---------- A3: lamps through a spectroscope ----------
export const lamps = twoPanels('lamps', {
  chips: p => { const l = lampOf(p), n = seenLines(p); return [[l.lines.length ? `A lamp filled with ${l.name}` : 'A lamp with a hot wire', l.name, C1], [`Slit ${fmt(p.slit, 1)} mm`, `Slit ${fmt(p.slit, 1)} mm`, C3], [l.lines.length ? `${plural(n, 'separate line')}` : 'All colours, without a gap', l.lines.length ? plural(n, 'line') : 'no gaps', C4]]; },
  a(g, p) {
    const l = lampOf(p), gap = 3 + p.slit * 7;
    say(g, 'THE SPECTROSCOPE', 20, 18, ink, 'left', 14, '900');
    wash(g, 0.38, () => circ(g, 62, 150, 46, l.look)); rect(g, 44, 86, 36, 128, tone('#fbfdff', '#dfe9f7'), 17); wash(g, 0.9, () => rect(g, 52, 96, 20, 108, l.look, 10)); if (!l.lines.length) path(g, Array.from({ length: 25 }, (_, i) => [62 + 6 * Math.sin(i * 1.6), 104 + i * 3.8]), '#e0692a', 3); g.strokeStyle = GLASS; g.lineWidth = 2.5; g.strokeRect(44, 86, 36, 128);
    say(g, 'lamp', 62, 232, ink, 'center', 13, '800');
    line(g, 130, 92, 130, 150 - gap / 2, SLATE, 7); line(g, 130, 150 + gap / 2, 130, 208, SLATE, 7); say(g, 'slit', 130, 226, ink, 'center', 13, '800');
    wash(g, 0.5, () => shape2(g, [[82, 150 - gap / 2], [214, 150 - gap / 2], [214, 150 + gap / 2], [82, 150 + gap / 2]], l.look));
    const list = l.lines.length ? l.lines : Array.from({ length: 38 }, (_, i) => [385 + i * 9.4, 0.8]);
    list.forEach(([nm, b]) => { const u = (750 - nm) / 370, y = 78 + 190 * u; wash(g, 0.25 + 0.6 * b, () => line(g, 246, 150 + 14 * u, 404, y, rgbOf(nm), l.lines.length ? 1.5 + p.slit * 2 : 6)); });
    shape2(g, [[196, 188], [262, 188], [229, 116]], tone('#e4f1ff', '#2a3f61'), GLASS, 3); say(g, 'prism', 229, 208, ink, 'center', 13, '800');
    line(g, 408, 66, 408, 280, GROUND, 6); say(g, 'screen', 398, 50, ink, 'right', 13, '800');
  },
  b(g, p) {
    const l = lampOf(p), V = v => 24 + 392 * (v - 380) / 370, w = Math.max(2, blur(p) / 370 * 392);
    say(g, 'WHAT IS ON THE SCREEN', 20, 18, ink, 'left', 14, '900'); rect(g, 20, 36, 400, 92, tone('#10182a', '#080d18'), 6);
    if (!l.lines.length) for (let v = 382; v < 748; v += 3) wash(g, clamp(0.25 + (v - 380) / 260), () => rect(g, V(v), 38, 3.8, 88, rgbOf(v)));
    l.lines.forEach(([v, b]) => { g.save(); g.shadowColor = rgbOf(v); g.shadowBlur = 8 * b; wash(g, (0.45 + 0.55 * b) * (1 - 0.18 * p.slit), () => rect(g, V(v) - w / 2, 40, w, 84, rgbOf(v))); g.restore(); });
    for (let v = 400; v <= 700; v += 100) say(g, String(v), V(v), 142, muted, 'center', 12, '750'); say(g, 'nm', V(748), 142, muted, 'right', 12, '750');
    if (!l.lines.length) words(g, ['A continuous spectrum.', 'A glowing solid sends out every colour,', 'and no colour is missing.'], 20, 176, 24, ink, 'left', 14.5, '850');
    else {
      const groups = l.lines.reduce((a, q, i) => { if (i && q[0] - l.lines[i - 1][0] < blur(p)) a[a.length - 1].push(q[0]); else a.push([q[0]]); return a; }, []);
      say(g, `A line spectrum: ${plural(groups.length, 'line')}`, 20, 174, ink, 'left', 14.5, '900');
      groups.forEach((q, i) => { const col = i % 3, y = 202 + Math.floor(i / 3) * 24, v = q.reduce((a, b) => a + b, 0) / q.length; circ(g, 30 + col * 134, y, 6, rgbOf(v), SLATE); say(g, q.length > 1 && v < 588 ? `${fmt(q[0], 0)}–${fmt(q[q.length - 1], 0)}` : `${fmt(v, q.length === 1 && l.name === 'sodium' ? 1 : 0)} nm`, 42 + col * 134, y, ink, 'left', 13, '800'); });
      if (l.lines.length > groups.length) say(g, 'Some lines run together. Try a narrower slit.', 20, 288 - 6, '#b23a4c', 'left', 12.5, '800');
    }
  },
  msg: p => { const l = lampOf(p); return !l.lines.length ? 'A hot solid gives a rainbow without gaps, whatever it is made of.' : 'Every element has its own set of lines, like a fingerprint.'; }
});

// ---------- C8: two isotopes of one element ----------
export const isotopes = twoPanels('isotopes', {
  chips: p => { const e = pairOf(p); return [[`${e.name}: ${e.sym}-${e.light} and ${e.sym}-${e.heavy}`, e.name, C1], [`${fmt(p.share)}% ${e.sym}-${e.heavy}`, `${fmt(p.share)}% heavy`, C2], [`Average mass ${fmt(averageMass(p), 2)} u`, `${fmt(averageMass(p), 2)} u`, C4]]; },
  a(g, p, t) {
    const e = pairOf(p), cx = 150, cy = 262, arcs = [150, 176], s = p.share / 100;   // the magnet bends the heavy ions less
    say(g, 'SORTED BY A MAGNET', 20, 18, ink, 'left', 14, '900');
    wash(g, 0.55, () => { g.beginPath(); g.moveTo(cx, cy); g.arc(cx, cy, 206, -Math.PI / 2, 0); g.closePath(); g.fillStyle = tone('#e9e2fb', '#2a2349'); g.fill(); }); say(g, 'magnet', cx + 18, cy - 70, '#6a4fc0', 'left', 13, '850');
    rect(g, 14, 78, 52, 44, tone('#fff0e6', '#3a2a20'), 8); g.strokeStyle = SLATE; g.lineWidth = 2; g.strokeRect(14, 78, 52, 44); say(g, 'ions', 40, 100, ink, 'center', 13, '850');
    const rOf = i => arcs[i], entry = 100;
    [0, 1].forEach(i => { const r = rOf(i), pts = [[66, entry], [cx, entry]]; for (let k = 0; k <= 24; k++) { const a = -Math.PI / 2 + Math.PI / 2 * k / 24; pts.push([cx + r * Math.cos(a), entry + r + r * Math.sin(a)]); } wash(g, 0.35, () => path(g, pts, i ? '#b23a4c' : BLUE, 3)); });
    for (let i = 0; i < 14; i++) { const u = frac(t * 0.22 + i / 14), kind = frac(i * 0.6180 + 0.21) < s ? 1 : 0, r = rOf(kind), len = 84 + r * Math.PI / 2, d = u * len; let x, y; if (d < 84) { x = 66 + d; y = entry; } else { const a = -Math.PI / 2 + (d - 84) / r; x = cx + r * Math.cos(a); y = entry + r + r * Math.sin(a); } if (y < 268) circ(g, x, y, kind ? 7 : 5.5, kind ? '#d1495b' : BLUE, '#ffffff'); }
    [[0, e.light, BLUE], [1, e.heavy, '#b23a4c']].forEach(([i, A, c]) => { const x = cx + rOf(i); rect(g, x - 11, 252, 22, 26, c, 4); say(g, `${e.sym}-${A}`, i ? x + 18 : x - 18, 266, c, i ? 'left' : 'right', 13, '900'); });
  },
  b(g, p) {
    const e = pairOf(p), lo = e.light - 1, hi = e.heavy + 1, X = v => 50 + 340 * (v - lo) / (hi - lo), y0 = 188, avg = averageMass(p);
    say(g, 'WHAT WAS CAUGHT, OUT OF 100', 20, 18, ink, 'left', 14, '900');
    [[e.light, 100 - p.share, BLUE], [e.heavy, p.share, '#d1495b']].forEach(([A, n, c]) => { rect(g, X(A) - 20, y0 - 130, 40, 130, '#e6edf8', 5); if (n > 0) rect(g, X(A) - 20, y0 - 1.3 * n, 40, 1.3 * n, c, 5); say(g, fmt(n), X(A), y0 - 144, ink, 'center', 14, '900'); });
    line(g, 40, y0, 400, y0, SLATE, 2.5); for (let v = lo; v <= hi; v++) { line(g, X(v), y0, X(v), y0 + 7, SLATE, 2); say(g, String(v), X(v), y0 + 18, ink, 'center', 12.5, '750'); }
    shape2(g, [[X(avg), y0 + 30], [X(avg) - 10, y0 + 48], [X(avg) + 10, y0 + 48]], TEAL); say(g, `average ${fmt(avg, 2)}`, clamp(X(avg), 70, 370), y0 + 62, '#0b6b52', 'center', 15, '900');
    say(g, Math.abs(p.share - e.nature) < 0.5 ? `This is the mixture found in nature.` : `In nature: ${e.nature} out of 100 are ${e.sym}-${e.heavy}.`, 20, 282, Math.abs(p.share - e.nature) < 0.5 ? '#0b6b52' : muted, 'left', 13, '800');
  },
  msg: p => { const e = pairOf(p); return `Both have ${e.z} protons, so both are ${e.name}. No single atom has the average mass.`; }
});
