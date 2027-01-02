// Biology, the optional lessons on digestion: a bite on its way (X6), an enzyme (X7), the wall of the gut (X8).
// The numbers are those of src/app/engine/bio8.js.
import { twoPanels, axes, curve, fmt } from './frame.js';
import { say, tone, C1, C2, C3, C4, C5, ORANGE } from './kit.js';
import { MEALS, STATIONS, STOMACH, LARGE, station, wayDone, ENZ, inShape, rateE, minutesE, WALLS, area, leftAt, takenUp } from '../app/engine/bio8.js';
import { blob, oval } from './bio.js';

const head = (g, s) => say(g, s, 20, 18, ink, 'left', 14, '900'), foot = (g, s, x = 220) => say(g, s, x, 284, ink, 'center', 13, '900'), frac = v => v - Math.floor(v);
const LEAF = '#0b6b52', RUST = '#b23a4c', INDIGO = '#2b5fc0';
const mark = (g, x, y, y0, c = RUST) => { line(g, x, y0, x, y, c, 1.5, [4, 4]); circ(g, x, y, 8, '#fff'); circ(g, x, y, 5.5, c); };
const pipe = (g, P, c, w, e) => { blob(g, P, null, e, w + 3.4, true); blob(g, P, null, c, w, true); };
const clock = h => h < 1 ? `${fmt(Math.round(h * 60))} min` : `${fmt(h)} h`;

// ---------- X6: a bite on its way ----------
const WAY = [[[186, 56], [176, 60], [166, 64]], [[164, 66], [162, 84], [162, 104], [164, 122]], [[166, 126], [182, 132], [186, 146], [172, 158], [154, 158]],
  [[150, 160], [138, 170], [150, 178], [176, 174], [190, 182], [176, 192], [150, 190], [140, 200], [152, 208], [178, 204], [190, 212], [172, 220], [150, 220]],
  [[132, 226], [126, 210], [126, 180], [130, 166], [164, 166], [200, 166], [206, 180], [206, 212], [200, 230], [182, 236], [168, 244]], [[168, 250], [168, 259]]];
const along = (P, f) => { const D = P.slice(1).map((q, i) => Math.hypot(q[0] - P[i][0], q[1] - P[i][1])), S = D.reduce((a, b) => a + b, 0); let s = Math.max(0, Math.min(1, f)) * S; for (let i = 0; i < D.length; i++) { if (s <= D[i] || i === D.length - 1) { const k = Math.min(1, s / D[i]); return [P[i][0] + (P[i + 1][0] - P[i][0]) * k, P[i][1] + (P[i + 1][1] - P[i][1]) * k]; } s -= D[i]; } };
const DOES = ['teeth grind, saliva begins on starch', 'muscles squeeze it down in 10 seconds', 'acid and pepsin work on protein', 'enzymes finish, and the wall takes it in', 'water is taken back, bacteria eat fibre', 'what could not be digested leaves'];
export const bite = twoPanels('bite', {
  chips: p => { const [i] = station(p); return [[`After ${fmt(p.hours)} hour${p.hours === 1 ? '' : 's'}`, `${fmt(p.hours)} h`, C1], [`It is in the ${STATIONS[i] === 'out' ? 'toilet: out' : STATIONS[i]}`, STATIONS[i], i === 3 ? C4 : C5], [`${fmt(wayDone(p), 1)} m of 8 m done`, `${fmt(wayDone(p), 1)} m`, C3]]; },
  a(g, p, t) {
    const [i, f] = station(p), skin = tone('#fbe6d8', '#4a3430'); head(g, 'THE WAY THROUGH THE BODY');
    blob(g, [[166, 32], [146, 38], [140, 56], [146, 74], [152, 84], [150, 94], [116, 104], [98, 126], [96, 190], [103, 261], [237, 261], [240, 190], [236, 126], [214, 104], [182, 94], [182, 84], [194, 76], [196, 64], [204, 58], [194, 48], [186, 36]], skin, '#c98a6a', 2.4);
    pipe(g, WAY[4], i === 4 ? '#e0a860' : '#d9b8a0', 11, '#9a6a4a'); pipe(g, WAY[3], i === 3 ? '#f0907a' : '#f3c0b0', 7, '#a5533f'); pipe(g, WAY[1], i === 1 ? '#f0907a' : '#f3c8b8', 6, '#a5533f'); blob(g, [[160, 122], [178, 122], [194, 138], [190, 158], [166, 166], [148, 164], [150, 154], [166, 150], [168, 136]], i === 2 ? '#f0907a' : '#f6c9ba', '#a5533f', 2.2); blob(g, [[108, 124], [134, 118], [156, 130], [148, 146], [124, 150], [110, 144]], '#b5654a', '#7a3a24', 2); pipe(g, WAY[5], '#d9b8a0', 8, '#9a6a4a');
    const q = i === 5 ? [168, 257] : along(WAY[i], f), w = i === 2 ? [4 * Math.sin(t * 1.5), 3 * Math.cos(t * 1.9)] : [0, 1.5 * Math.sin(t * 3)]; for (const [a, b, c] of [[-4, 0, '#8a5a1a'], [4, 2, '#c98a2a'], [0, -4, '#e0b04a']]) circ(g, q[0] + w[0] + a, q[1] + w[1] + b, 4.4, c, '#5a3a10');
    [['mouth', 0], ['food pipe, 25 cm', 1], ['stomach', 2], ['small intestine, 6 m', 3], ['large intestine, 1.5 m', 4]].forEach(([s, k], n) => { const y = 54 + n * 40; say(g, s, 264, y, k === i ? RUST : ink, 'left', 12.5, k === i ? '900' : '750'); const to = [[196, 56], [168, 96], [194, 144], [194, 184], [210, 214]][n]; line(g, 258, y, to[0], to[1], k === i ? RUST : '#a9b5c9', 1.3); }); say(g, 'liver', 64, 134, ink, 'center', 12.5, '750'); line(g, 82, 134, 110, 136, '#a9b5c9', 1.3);
    foot(g, DOES[i]);
  },
  b(g, p) {
    head(g, 'HOW FAR HAS IT COME?'); const [X, Y] = axes(g, [56, 50, 356, 172], [0, 8, 16, 24, 32, 40, 48], [0, 2, 4, 6, 8], 'hours', 'metres'), S = STOMACH[Math.round(p.meal)];
    g.globalAlpha = 0.16; rect(g, X(S), Y(8), X(S + 4) - X(S), Y(0) - Y(8), '#e0604a', 0); g.globalAlpha = 1; const P = []; for (let h = 0; h <= 48; h += 0.25) P.push([X(h), Y(wayDone(p, h))]); path(g, P, INDIGO, 3.8); mark(g, X(p.hours), Y(wayDone(p)), Y(0));
    say(g, 'small intestine', X(S + 4) + 6, Y(1.2), RUST, 'left', 12, '900'); foot(g, S + 4 < p.hours ? 'Slow again: most of the time it is waiting here.' : S < p.hours ? '6 metres in 4 hours: fast!' : 'It hardly moves, but it is being worked on.');
  },
  msg: p => { const [i] = station(p); return i === 2 ? `The stomach lets ${MEALS[Math.round(p.meal)]} go only little by little. Fat stays longest.` : i === 3 ? 'The small intestine is where nearly all the food is taken into the blood. It is the longest part, and the narrowest.' : i === 4 ? (Math.round(p.fibre) ? 'Fibre holds water and keeps the rest soft, so it moves on faster.' : 'With little fibre the rest gets dry and hard, and it stays for two days.') : 'A bite spends one minute in the mouth, and more than a day on the rest of its way.'; }
});

// ---------- X7: an enzyme ----------
export const enzyme = twoPanels('enzyme', {
  chips: p => { const r = rateE(p); return [[ENZ[Math.round(p.kind)].name.replace(/^./, c => c.toUpperCase()), ENZ[Math.round(p.kind)].name.split(' ')[0], C3], [`${fmt(p.temp)} °C, pH ${fmt(p.ph)}`, `${fmt(p.temp)} °C, pH ${fmt(p.ph)}`, C1], [`Speed: ${fmt(r, 0)}% of the best`, `speed ${fmt(r, 0)}%`, r > 50 ? C4 : r > 5 ? C5 : C2]]; },
  a(g, p, t) {
    const E = ENZ[Math.round(p.kind)], ok = inShape(p), r = rateE(p) / 100, starch = E.food === 'starch', col = starch ? '#e0913a' : '#7a5fc0'; head(g, `CUTTING ${E.food.toUpperCase()}`);
    rect(g, 20, 40, 400, 200, tone('#f2f7fc', '#16283c'), 10); const n = 5, phase = frac(t * (0.06 + 0.55 * r));
    for (let k = 0; k < n; k++) {
      const x = [92, 220, 348, 152, 290][k], y = [96, 88, 96, 184, 184][k], whole = (k + 0.5) / n < ok, tilt = Math.sin(t * 0.5 + k) * 0.12, pt = (u, v) => [x + u * Math.cos(tilt) - v * Math.sin(tilt), y + u * Math.sin(tilt) + v * Math.cos(tilt)], f = frac(phase + k * 0.23);
      if (whole) { blob(g, [[-34, -4], [-30, 20], [-10, 32], [14, 31], [32, 18], [34, -4], [24, -12], [17, -4], [12, 7], [0, 9], [-12, 7], [-17, -4], [-24, -12]].map(q => pt(...q)), '#8fc3a8', '#2f7d5a', 2.6); }
      else { blob(g, [[-36, 6], [-24, 22], [-6, 14], [8, 30], [26, 20], [38, 2], [22, -6], [8, 4], [-6, -8], [-20, -2]].map(q => pt(...q)), '#c9cdd4', '#7b8492', 2.6); }
      const bead = (u, v) => { const [a, b] = pt(u, v); circ(g, a, b, 6, col, '#ffffff'); };
      if (whole && r > 0.005) { if (f < 0.35) { const d = 30 * (1 - f / 0.35); for (const u of [-18, -6, 6, 18]) bead(u, -4 - d + (Math.abs(u) < 10 ? 3 : 0)); } else if (f < 0.6) for (const u of [-18, -6, 6, 18]) bead(u + Math.sign(u) * 3 * (f - 0.35) / 0.25, -4 + (Math.abs(u) < 10 ? 3 : 0)); else { const d = (f - 0.6) / 0.4; for (const u of [-18, -6]) bead(u - 4 - 22 * d, -4 - 26 * d); for (const u of [6, 18]) bead(u + 4 + 22 * d, -4 - 26 * d); } }
      else for (const u of [-18, -6, 6, 18]) bead(u + 3 * Math.sin(t + k), -26);
    }
    foot(g, Math.round(p.boiled) ? 'Boiled before: it has lost its shape for good.' : ok < 0.3 ? 'They lose their shape: nothing fits any more.' : r > 0.5 ? 'It fits, is cut, and the enzyme is free again.' : 'They fit, but it goes slowly.');
    say(g, minutesE(p) && minutesE(p) < 600 ? `a tube of ${E.food} is done in ${clock(minutesE(p) / 60)}` : `the ${E.food} stays as it is`, 220, 258, minutesE(p) ? LEAF : RUST, 'center', 12.5, '900');
  },
  b(g, p) {
    head(g, 'HOW FAST DOES IT WORK?'); const [X, Y] = axes(g, [56, 50, 356, 172], [0, 10, 20, 30, 40, 50, 60, 70, 80], [0, 25, 50, 75, 100], 'temperature, °C', '% of the best');
    curve(g, T => rateE({ ...p, ph: ENZ[Math.round(p.kind)].best, boiled: 0 }, T), X, Y, 0, 80, '#a9b5c9', 1.8); curve(g, T => rateE(p, T), X, Y, 0, 80, '#2f7d5a', 3.8); mark(g, X(p.temp), Y(rateE(p)), Y(0)); say(g, `thin: at its best pH, ${fmt(ENZ[Math.round(p.kind)].best)}`, 408, 62, muted, 'right', 11.5, '850'); foot(g, p.temp > 47 ? 'Too hot: it falls to nothing.' : p.temp < 20 ? 'Cold: slow, but not broken.' : 'Each 10 °C more: about twice as fast, up to 38 °C.');
  },
  msg: p => Math.round(p.boiled) ? 'Cooling doesn’t bring it back, just as a boiled egg never gets liquid again.' : inShape(p) < 0.3 ? 'Heat or the wrong acid bends the enzyme out of shape. Then its food doesn’t fit into the gap any more.' : 'An enzyme isn’t used up. The same one cuts thousands of pieces in a second.'
});

// ---------- X8: the wall of the gut ----------
export const villi = twoPanels('villi', {
  chips: p => [[WALLS[Math.round(p.wall)].replace(/^./, c => c.toUpperCase()), ['smooth', 'folds', '+ villi', '+ microvilli'][Math.round(p.wall)], C3], [`Surface: ${fmt(area(p))} m²`, `${fmt(area(p))} m²`, C1], [`${fmt(takenUp(p), takenUp(p) < 20 ? 1 : 0)}% of the sugar taken in`, `${fmt(takenUp(p), takenUp(p) < 20 ? 1 : 0)}% taken in`, takenUp(p) > 90 ? C4 : C2]],
  a(g, p, t) {
    const w = Math.round(p.wall), blood = Math.round(p.blood); head(g, 'THE WALL, CUT OPEN'); rect(g, 20, 40, 400, 128, tone('#fdf6e6', '#3d3320'), 8);
    const N = w === 0 ? 0 : w === 1 ? 2 : 7, top = x => w === 0 ? 168 : w === 1 ? 168 - 34 * Math.max(0, Math.sin((x - 20) / 400 * Math.PI * 4 - Math.PI / 2) * 0.5 + 0.5) : 168; const P = [[20, 240]]; for (let x = 20; x <= 420; x += 8) P.push([x, top(x)]); P.push([420, 240]);
    g.beginPath(); P.forEach(([x, y], i) => i ? g.lineTo(x, y) : g.moveTo(x, y)); g.closePath(); g.fillStyle = tone('#f3b6a8', '#8a4a40'); g.fill(); g.strokeStyle = '#a5433f'; g.lineWidth = 2.4; g.stroke(); rect(g, 20, 222, 400, 22, '#c46a5a', 2); say(g, 'muscle', 220, 234, '#ffffff', 'center', 12.5, '900');
    if (w >= 2) for (let i = 0; i < N; i++) { const x = 52 + i * 56, sw = 2 * Math.sin(t * 1.3 + i), h = 92; blob(g, [[x - 15, 172], [x - 14 + sw * 0.5, 120], [x - 9 + sw, 84], [x + sw, 76], [x + 9 + sw, 84], [x + 14 + sw * 0.5, 120], [x + 15, 172]], tone('#f6c9bc', '#a86054'), '#a5433f', 2.2); blob(g, [[x - 7, 186], [x - 7 + sw * 0.5, 120], [x + sw, 92], [x + 7 + sw * 0.5, 120], [x + 7, 186]], null, blood ? '#c0455a' : '#c0455a66', 3, true); line(g, x, 184, x + sw * 0.6, 112, '#e0c060', 3);
      if (w === 3) for (let k = 0; k < 17; k++) { const a = Math.PI * (k / 16), q = k < 5 ? [x - 15 + k * 0.4, 168 - k * 18] : k > 11 ? [x + 15 - (16 - k) * 0.4, 168 - (16 - k) * 18] : [x + sw - 12 * Math.cos((k - 5) / 6 * Math.PI), 90 - 14 * Math.sin((k - 5) / 6 * Math.PI)], d = k < 5 ? [-6, 0] : k > 11 ? [6, 0] : [-6 * Math.cos((k - 5) / 6 * Math.PI), -6 * Math.sin((k - 5) / 6 * Math.PI)]; line(g, q[0], q[1], q[0] + d[0], q[1] + d[1], '#a5433f', 1.6); } }
    const left = leftAt(p) / 100; for (let i = 0; i < 46; i++) { const u = frac(i * 0.7549 + t * 0.035), x = 26 + u * 388, y = (w >= 2 ? 64 : 66) + frac(i * 0.5698) * (w >= 2 ? 22 : 40); if (frac(i * 0.381) > Math.max(left, 1 - u * (1 - left))) continue; circ(g, x, y, 3.6, '#e0913a', '#8a4a1a'); }
    if (takenUp(p) > 3) for (let i = 0; i < Math.round(takenUp(p) / 9); i++) { const x = w >= 2 ? 52 + (i % 7) * 56 : 50 + frac(i * 0.618) * 340, u = frac(t * 0.3 + i * 0.37); circ(g, x + (w >= 2 ? 4 : 0), (w >= 2 ? 118 : 172) + u * (w >= 2 ? 84 : 36), 3.2, '#e0913a', '#8a4a1a'); }
    say(g, 'food juice flows by', 32, 52, ink, 'left', 12.5, '900'); foot(g, blood ? 'The blood carries the sugar off at once.' : 'The blood stands still: soon nothing more gets in.');
    if (!blood || w >= 2) say(g, blood ? 'red: blood, yellow: a vessel for fat' : 'blood stopped', 220, 258, RUST, 'center', 12.5, '900');
  },
  b(g, p) {
    head(g, 'SUGAR STILL IN THE GUT'); const [X, Y] = axes(g, [56, 50, 356, 172], [0, 1, 2, 3, 4, 5, 6], [0, 25, 50, 75, 100], 'metres of small intestine', '%');
    for (let w = 0; w < 4; w++) if (w !== Math.round(p.wall)) curve(g, x => leftAt({ ...p, wall: w, blood: 1 }, x), X, Y, 0, 6, '#a9b5c9', 1.8); curve(g, x => leftAt(p, x), X, Y, 0, p.long, '#c9602a', 3.8); mark(g, X(p.long), Y(leftAt(p)), Y(0)); foot(g, leftAt(p) < 1 ? `After ${fmt(p.long)} m hardly anything is left.` : `After ${fmt(p.long)} m ${fmt(leftAt(p), 0)}% are left, and are lost.`);
  },
  msg: p => Math.round(p.wall) === 3 ? 'Folds, villi and microvilli make the wall 135 times as large as a smooth tube: as much as a small classroom.' : Math.round(p.wall) === 2 ? 'In some people wheat flattens the villi. They eat enough and still grow thin. Without wheat the villi grow again.' : 'A smooth tube would have to be longer than a street to do the same work.'
});
