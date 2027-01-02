// Biology, the optional lessons on the skin and on health: the skin in heat and cold (X9), an illness in a class (X10), antibodies that
// remember (X11), bacteria under a medicine (X12). The numbers are those of src/app/engine/bio9.js.
import { twoPanels, axes, curve, fmt } from './frame.js';
import { say, tone, C1, C2, C3, C4, C5, ORANGE } from './kit.js';
import { WORK, NARROW, WIDE, made, passes, through, sweatNeed, cooled, sweat, shiver, drift, CLASS, course, ill, sofar, passesOn, BEFORE, antibodies, germs, SICK, isSick, daysSick, colony, toughShare, alive } from '../app/engine/bio9.js';
import { blob, oval } from './bio.js';

const head = (g, s) => say(g, s, 20, 18, ink, 'left', 14, '900'), foot = (g, s, x = 220) => say(g, s, x, 284, ink, 'center', 13, '900'), frac = v => v - Math.floor(v);
const LEAF = '#0b6b52', RUST = '#b23a4c', INDIGO = '#2b5fc0', keep = c => tone(c, c);
const mark = (g, x, y, y0, c = RUST) => { line(g, x, y0, x, y, c, 1.5, [4, 4]); circ(g, x, y, 8, '#fff'); circ(g, x, y, 5.5, c); };
const big = n => n >= 1e6 ? 'a million' : n >= 1000 ? `${fmt(n / 1000, n < 1e4 ? 1 : 0)} thousand` : fmt(n, 0);

// ---------- X9: the skin in heat and in cold ----------
export const skin = twoPanels('skin', {
  chips: p => { const k = drift(p); return [[`Air ${fmt(p.air)} °C, ${WORK[Math.round(p.work)].name}`, `${fmt(p.air)} °C`, C1], [`Sweat: ${fmt(sweat(p), 0)} g an hour`, `sweat ${fmt(sweat(p), 0)} g/h`, sweat(p) ? C5 : C4], [k > 0.05 ? `Body gets warmer: ${fmt(k, 1)} °C an hour` : 'Body stays at 37 °C', k > 0.05 ? `+${fmt(k, 1)} °C/h` : '37 °C', k > 0.05 ? C2 : C4]]; },
  a(g, p, t) {
    const w = (passes(p) - NARROW) / (WIDE - NARROW), cold = shiver(p) > 0, S = sweat(p), dx = cold ? 1.5 * Math.sin(t * 34) : 0; head(g, 'THE SKIN, CUT FROM THE SIDE');
    g.save(); g.translate(dx, 0);
    rect(g, 30, 92, 380, 26, keep(w > 0.6 ? '#f2b49c' : cold ? '#e9cdbb' : '#f0c3aa'), 4); rect(g, 30, 116, 380, 84, keep('#f7d9cb'), 0); rect(g, 30, 198, 380, 62, keep('#f6e29a'), 4);
    for (let i = 0; i < 12; i++) if (i !== 8 && i !== 9) blob(g, oval(61 + (i % 6) * 63.5, 214 + Math.floor(i / 6) * 28, 29, 12, 0, 10), keep('#f9ecb8'), '#d9bd5a', 1.3);
    const V = [[60, 196], [62, 162], [80, 132], [120, 126], [160, 128], [184, 150], [186, 196]], r = 2.4 + 6 * w; blob(g, V, null, '#a8323c', r + 2.6, true); blob(g, V, null, '#d9545e', r, true);
    for (let i = 0; i < 5; i++) { const u = frac(i / 5 + t * (0.05 + 0.16 * w)) * (V.length - 1), k = Math.min(V.length - 2, Math.floor(u)), f = u - k; circ(g, V[k][0] + (V[k + 1][0] - V[k][0]) * f, V[k][1] + (V[k + 1][1] - V[k][1]) * f, 1.6 + w, '#ffd9d9'); }
    blob(g, [[262, 196], [252, 182], [268, 176], [280, 186], [270, 196], [256, 190], [274, 172], [268, 150], [272, 120], [268, 93]], null, '#3f7fb5', 4.2, true); blob(g, [[262, 196], [252, 182], [268, 176], [280, 186], [270, 196], [256, 190], [274, 172], [268, 150], [272, 120], [268, 93]], null, '#9fd0ee', 2, true);
    const up = cold ? 1 : 0, tip = [[346, 186], [352, 130], [358, 96], [up ? 352 : 392, up ? 40 : 62]]; blob(g, tip, null, '#5f3a22', 4, true); blob(g, oval(346, 188, 8, 10, 0, 9), keep('#c98a6a'), '#7c4a30', 1.6); blob(g, [[350, 180], [376, 158], [394, 122]], null, up ? '#b23a4c' : '#d99a90', up ? 6 : 3.4, true);
    for (let i = 0, n = Math.min(9, Math.ceil(S / 110)); i < n; i++) { const u = frac(t * 0.25 + i / n), x = 268 + (i - (n - 1) / 2) * 15; circ(g, x, 88 - (i % 2) * 3, 3.6, '#5fa8d8', '#ffffff'); if (cooled(p) > 20) { g.globalAlpha = 1 - u; circ(g, x + 4 * Math.sin(u * 6 + i), 82 - u * 46, 2, '#8fc4ea'); g.globalAlpha = 1; } }
    g.restore();
    [['outer skin', 22, 78, 'left'], ['blood', 123, 156, 'center'], ['vessel', 123, 172, 'center'], ['sweat', 224, 146, 'center'], ['gland', 224, 162, 'center'], ['hair', 412, 82, 'right']].forEach(([s, x, y, a]) => say(g, s, x, y, a === 'center' ? keep('#33425c') : ink, a, 12, '900')); say(g, 'fat keeps warm', 220, 243, keep('#6b5208'), 'center', 12, '900');
    foot(g, cold ? `Hairs up, vessels narrow, and ${fmt(shiver(p), 0)} W from shivering.` : S ? (sweatNeed(p) > cooled(p) + 1 ? 'The air is too damp: much of the sweat only runs off.' : 'Vessels wide, and sweat that dries takes heat away.') : w > 0.3 ? 'Vessels open: more warm blood gets to the skin.' : 'Just right: hardly anything to do.');
  },
  b(g, p) {
    head(g, 'HOW MUCH SWEAT IN AN HOUR?'); const [X, Y] = axes(g, [60, 50, 352, 172], [0, 10, 20, 30, 40, 45], [0, 300, 600, 900, 1200], 'temperature of the air, °C', 'grams'), q = a => sweat({ ...p, air: a });
    for (let w = 0; w < 3; w++) if (w !== Math.round(p.work)) curve(g, a => sweat({ ...p, work: w, air: a }), X, Y, 0, 45, '#a9b5c9', 1.8); curve(g, q, X, Y, 0, 45, INDIGO, 3.8); mark(g, X(p.air), Y(q(p.air)), Y(0));
    foot(g, `Heat made ${fmt(made(p) + shiver(p), 0)} W; through the skin ${fmt(through(p), 0)} W, by sweat ${fmt(cooled(p), 0)} W.`);
  },
  msg: p => shiver(p) ? 'In the cold the skin turns pale: its vessels get narrow, so that the warm blood stays inside.' : drift(p) > 0.05 ? 'Sweat cools only if it dries. In damp heat it can’t, and the body gets hotter: this is how a heat stroke begins.' : sweat(p) ? 'Each gram of sweat that dries takes 2400 joules with it. So drink what you lose, and a little salt with it.' : 'At rest in mild air the blood vessels alone keep the balance.'
});

// ---------- X10: an illness goes through a class ----------
export const outbreak = twoPanels('outbreak', {
  chips: p => [[`Day ${fmt(p.day)}`, `day ${fmt(p.day)}`, C1], [`Ill today: ${fmt(ill(p), 0)}`, `ill ${fmt(ill(p), 0)}`, C2], [`Ill so far: ${fmt(sofar(p), 0)} of ${CLASS}`, `${fmt(sofar(p), 0)} of ${CLASS}`, C5]],
  a(g, p, t) {
    head(g, 'A CLASS OF 40'); const S = Math.round(sofar(p)), I = Math.min(S, Math.round(ill(p))), home = Math.round(p.home), order = [...Array(CLASS).keys()].sort((a, b) => frac(a * 0.618) - frac(b * 0.618));
    order.forEach((n, k) => { const x = 46 + (n % 8) * 50, y = 62 + Math.floor(n / 8) * 40, on = k < S && k >= S - I, was = k < S - I, c = on ? '#d9545e' : was ? '#4fae8f' : tone('#c9d6e6', '#5b6f8a'), b = on ? 1.4 * Math.sin(t * 5 + n) : 0;
      if (on && home && k < S - Math.ceil(I * 0.4)) { g.strokeStyle = '#d9545e'; g.setLineDash([3, 3]); g.lineWidth = 1.6; g.beginPath(); g.arc(x, y + 3, 11, 0, 7); g.stroke(); g.setLineDash([]); return; }
      blob(g, [[x - 13, y + 17], [x - 11, y + 7], [x, y + 3], [x + 11, y + 7], [x + 13, y + 17]], c, null); circ(g, x + b, y - 4, 7.5, c); if (on) for (let i = 0; i < 2; i++) { const u = frac(t * 0.5 + i / 2 + n * 0.13); g.globalAlpha = 1 - u; circ(g, x + 9 + u * 16, y - 6 - u * 8, 2, '#d9545e'); g.globalAlpha = 1; } });
    [['healthy', tone('#8fa3bd', '#8ea4c2'), 60], ['ill', '#d9545e', 160], ['safe now', '#4fae8f', 236], ...(home ? [['at home', null, 346]] : [])].forEach(([s, c, x]) => { if (c) circ(g, x, 258, 6, c); else { g.strokeStyle = '#d9545e'; g.setLineDash([3, 3]); g.beginPath(); g.arc(x, 258, 6, 0, 7); g.stroke(); g.setLineDash([]); } say(g, s, x + 11, 258, ink, 'left', 12.5, '850'); });
    const R = passesOn(p); foot(g, `At first one ill child infects ${fmt(R, 1)} others.`);
  },
  b(g, p) {
    head(g, 'HOW MANY ARE ILL ON EACH DAY?'); const [X, Y] = axes(g, [56, 50, 356, 172], [0, 10, 20, 30, 40], [0, 10, 20, 30, 40], 'days', 'children'), line_ = (q, c, w, f) => curve(g, d => f(q, d), X, Y, 0, 40, c, w);
    line_({ meet: 10, hands: 0, home: 0 }, '#a9b5c9', 1.8, ill); line_({ meet: 10, hands: 0, home: 0 }, '#a9b5c9', 1.8, sofar); line_(p, '#e08a35', 3, sofar); line_(p, '#d9545e', 3.8, ill); mark(g, X(p.day), Y(ill(p)), Y(0)); say(g, 'ill so far', X(39), Y(Math.min(38.4, sofar(p, 39) + 4)), ORANGE, 'right', 12.5, '900'); say(g, 'thin: 10 meetings, no care', 64, 60, muted, 'left', 11.5, '850');
    foot(g, passesOn(p) < 1 ? 'Fewer than 1 each: it dies out.' : 'More than 1 each: it grows, until few are left to catch it.');
  },
  msg: p => passesOn(p) < 1 ? 'If each ill child infects fewer than one other, the illness dies out by itself. Nobody has to be perfect.' : Math.round(p.hands) + Math.round(p.home) ? 'Clean hands and staying at home don’t protect everybody, but they break many chains.' : 'Each ill child infects several others, and these do the same. So it starts slowly and then comes fast.'
});

// ---------- X11: antibodies that remember ----------
const ygrec = (g, x, y, a, k, c) => { g.save(); g.translate(x, y); g.rotate(a); g.strokeStyle = c; g.lineWidth = 2.6 * k; g.beginPath(); g.moveTo(0, 9 * k); g.lineTo(0, 0); g.lineTo(-6 * k, -8 * k); g.moveTo(0, 0); g.lineTo(6 * k, -8 * k); g.stroke(); g.restore(); };
const germ = (g, x, y, r, c) => { for (let i = 0; i < 8; i++) { const a = i * Math.PI / 4; line(g, x, y, x + (r + 4) * Math.cos(a), y + (r + 4) * Math.sin(a), '#8a2a38', 1.6); } circ(g, x, y, r, c, '#8a2a38'); };
export const antibody = twoPanels('antibody', {
  chips: p => [[`Day ${fmt(p.day)}`, `day ${fmt(p.day)}`, C1], [`Antibodies: ${fmt(antibodies(p), 0)} units`, `${fmt(antibodies(p), 0)} units`, C4], [p.day < p.gap ? `The germ comes on day ${fmt(p.gap)}` : isSick(p) ? 'Ill today' : daysSick(p) > 0.2 ? `Ill for ${fmt(daysSick(p), 0)} days in all` : 'Never felt ill', p.day < p.gap ? `germ: day ${fmt(p.gap)}` : isSick(p) ? 'ill' : daysSick(p) > 0.2 ? `ill ${fmt(daysSick(p), 0)} days` : 'not ill', isSick(p) ? C2 : C3]],
  a(g, p, t) {
    const A = antibodies(p), G = germs(p), b = Math.round(p.before), nA = A < 1 ? 0 : Math.round(3 + 9 * Math.log10(A)), nG = G ? Math.max(1, Math.round(3.2 * Math.log10(1 + G))) : 0; head(g, 'IN A DROP OF BLOOD');
    blob(g, oval(220, 148, 196, 104, 0, 16, 0.02, 2), tone('#fbe3de', '#43252b'), '#c9605c', 3);
    for (let i = 0; i < 9; i++) blob(g, oval(70 + frac(i * 0.618) * 300, 84 + frac(i * 0.381) * 128, 17, 11, i * 40, 10), tone('#f0a9a4', '#7a3a40'), null);
    for (let i = 0; i < nG; i++) germ(g, 60 + frac(i * 0.7549 + 0.2) * 320 + 6 * Math.sin(t + i), 78 + frac(i * 0.5698 + 0.1) * 140 + 5 * Math.cos(t * 1.3 + i), 8, '#d9545e');
    for (let i = 0; i < nA; i++) { const k = i % Math.max(1, nG), at = nG && i < nG * 2, u = at ? [60 + frac(k * 0.7549 + 0.2) * 320 + 6 * Math.sin(t + k) + (i < nG ? -17 : 17), 78 + frac(k * 0.5698 + 0.1) * 140 + 5 * Math.cos(t * 1.3 + k)] : [50 + frac(i * 0.618 + t * 0.006) * 340, 70 + frac(i * 0.4142) * 156]; ygrec(g, u[0], u[1], at ? (i < nG ? 1.57 : -1.57) : i + t * 0.2, 1, '#2b5fc0'); }
    const memory = (b === 1 && p.day >= 10) || p.day >= p.gap + 10; if (memory) for (let i = 0; i < 3; i++) { const x = 150 + i * 70, y = 226; circ(g, x, y, 12, '#b9a0e8', '#6a4fb0'); circ(g, x, y, 5, '#6a4fb0'); } say(g, memory ? 'violet: memory cells' : 'no memory of this germ yet', 220, 262, memory ? '#5a3fa8' : muted, 'center', 12.5, '900');
    foot(g, p.day < p.gap ? (b === 1 ? 'The vaccine has shown the body what the germ looks like.' : b === 2 ? 'Ready antibodies from another body. They get fewer each day.' : 'Nothing has happened yet.') : !G ? 'The germ is gone.' : A > 27 ? 'Antibodies stick to the germs, and these are eaten up.' : 'The germ multiplies, and antibodies are still few.');
  },
  b(g, p) {
    head(g, 'ANTIBODIES AND GERMS'); const L = v => Math.log10(Math.max(1, v)), [X, Y] = axes(g, [60, 50, 352, 172], [0, 20, 40, 60, 80], [0, 1, 2, 3, 4], 'days', '', v => ['1', '10', '100', '1000', '10 000'][v]);
    g.globalAlpha = 0.14; rect(g, X(0), Y(4), X(80) - X(0), Y(L(SICK)) - Y(4), '#d9545e', 0); g.globalAlpha = 1; line(g, X(0), Y(L(SICK)), X(80), Y(L(SICK)), '#d9545e', 1.3, [5, 4]); say(g, 'above this line you feel ill', X(79), Y(3.8), RUST, 'right', 11.5, '850'); line(g, X(p.gap), Y(0), X(p.gap), Y(4), '#8795ab', 1.4, [3, 4]); say(g, 'germ comes', Math.max(X(0) + 34, X(p.gap)), 41, muted, 'center', 11.5, '850');
    curve(g, d => Math.min(4, L(germs(p, d))), X, Y, p.gap, 80, '#d9545e', 3.2); curve(g, d => L(antibodies(p, d)), X, Y, 0, 80, INDIGO, 3.8); mark(g, X(p.day), Y(L(antibodies(p))), Y(0)); foot(g, 'blue: antibodies, red: germs; each line is ten times more');
  },
  msg: p => [`The first time the body needs more than a week to make enough antibodies. Until then the germ has a free hand.`, p.gap < 10 ? 'A vaccine needs about ten days until there is a memory. Given on the day the germ comes, it is too late.' : 'The second time the memory cells answer within two days, and ten times as strongly. You don’t even notice it.', p.gap > 25 ? 'Ready antibodies are used up after some weeks. The body has made none itself, and remembers nothing.' : 'Ready antibodies help at once, for instance after a snake bite. But the body learns nothing from them.'][Math.round(p.before)]
});

// ---------- X12: bacteria under a medicine ----------
export const resist = twoPanels('resist', {
  chips: p => [[`Day ${fmt(p.day)}, ${p.day < p.course ? 'taking it' : p.course ? 'stopped' : 'no medicine'}`, `day ${fmt(p.day)}`, C1], [`Bacteria: ${big(alive(p))}`, big(alive(p)), alive(p) ? C2 : C4], [alive(p) ? `Tough ones: ${fmt(toughShare(p), toughShare(p) < 10 ? 1 : 0)}%` : 'All gone', alive(p) ? `tough ${fmt(toughShare(p), toughShare(p) < 10 ? 1 : 0)}%` : 'gone', C3]],
  a(g, p, t) {
    const [a, b] = colony(p), N = a + b ? Math.round(6 + 11 * Math.log10(a + b)) : 0, on = p.day < p.course; let nb = a + b ? Math.round(N * b / (a + b)) : 0; if (b && !nb) nb = 1; head(g, 'BACTERIA IN THE THROAT');
    blob(g, oval(220, 150, 190, 104, 0, 18), tone('#fdf3ea', '#3a2c2a'), '#c98a6a', 3); if (on) for (let i = 0; i < 26; i++) { const x = 46 + frac(i * 0.618 + t * 0.02) * 348, y = 62 + frac(i * 0.3819 + t * 0.013) * 176; if (((x - 220) / 184) ** 2 + ((y - 150) / 98) ** 2 < 1) blob(g, oval(x, y, 5, 2.6, i * 50, 8), '#8fb4e6', null); }
    for (let i = 0; i < N; i++) { const r = Math.sqrt((i + 0.5) / 74) * 0.94, q = i * 2.39996, x = 220 + 176 * r * Math.cos(q) + 1.5 * Math.sin(t * 2 + i), y = 150 + 92 * r * Math.sin(q) + 1.5 * Math.cos(t * 1.7 + i), tough = frac(i * 0.618) * N < nb || (nb === 1 && i === N - 1 && b < a * 0.02);
      blob(g, oval(x, y, 10, 5.4, i * 67, 10), tough ? '#c9404a' : '#7fb86a', tough ? '#6a1a22' : '#3f7a34', tough ? 2.8 : 1.6); }
    if (!N) say(g, 'nothing left', 220, 150, LEAF, 'center', 16, '900'); say(g, 'green: ordinary', 120, 264, LEAF, 'center', 12.5, '900'); say(g, 'red: tough', 320, 264, RUST, 'center', 12.5, '900');
    foot(g, !N ? 'Taken long enough: even the last tough ones are gone.' : on ? 'The medicine kills ordinary ones fast, tough ones slowly.' : p.course ? 'Stopped. What is left multiplies again.' : 'Without medicine the body has to do it alone.');
  },
  b(g, p) {
    head(g, 'HOW MANY ARE THERE?'); const L = v => Math.log10(Math.max(1, v)), [X, Y] = axes(g, [70, 50, 342, 172], [0, 4, 8, 12, 16, 20], [0, 2, 4, 6], 'days', '', v => ['1', '100', '10 000', 'a million'][v / 2]);
    if (p.course) { g.globalAlpha = 0.16; rect(g, X(0), Y(6), X(p.course) - X(0), Y(0) - Y(6), '#5f8fe0', 0); g.globalAlpha = 1; say(g, 'medicine', X(p.course / 2), Y(6) - 9, INDIGO, 'center', 11.5, '900'); }
    curve(g, d => L(colony(p, d)[0]), X, Y, 0, 20, '#4f9a3f', 3.4); curve(g, d => L(colony(p, d)[1]), X, Y, 0, 20, '#c9404a', 3.8); mark(g, X(p.day), Y(L(alive(p))), Y(0)); foot(g, 'green: ordinary ones, red: tough ones');
  },
  msg: p => { const [a, b] = colony(p, 20); return !p.course ? 'Most throats get well without medicine, and a virus can’t be helped with an antibiotic at all.' : a + b === 0 ? 'Taken as long as the doctor said, it leaves none behind, and so nothing tough can spread.' : b > a ? 'Stopped too early, the tough ones are left and have the whole place to themselves. The next time this medicine hardly helps.' : 'Too short: most of them come back.'; }
});
