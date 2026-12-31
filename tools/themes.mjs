// Themes and colours. A THEME (STYLES) is a whole look: shapes, lettering, background, cards, the picture on the Today
// page (src/themes/<id>.css). A COLOUR SET (ROWS) is one row of colours, and any set can go on any theme. Everything
// else a page needs is worked out from the row, and contrastProblems() checks that every text can be read on what it
// stands on (tests/themes.test.js). A set belongs to a family, light or dark: the pictures and animations have one
// set of colours for each.
//   id, name, family, page, card, ink, muted ink, line, accent, ink on accent, tint, stage (the lit card), lamplight
const ROWS = [
  ['daylight', 'Daylight', 'light', '#F4F5FB', '#FFFFFF', '#1B1D33', '#585D78', '#DFE2F0', '#5443D6', '#FFFFFF', '#ECEAFD', '#1E1A45', '#FFC94A'],
  ['book', 'Old book', 'light', '#F1E7D3', '#FBF6EA', '#3A2C1C', '#6B573F', '#DFD0B3', '#8A4B14', '#FFFFFF', '#EFDFC1', '#3A2A1A', '#FFC766'],
  ['marigold', 'Marigold', 'light', '#FFF5DC', '#FFFFFF', '#3B2305', '#73572F', '#F1DEAF', '#A84A06', '#FFFFFF', '#FFE7AD', '#5A2607', '#FFD23F'],
  ['blossom', 'Blossom', 'light', '#FFF0F4', '#FFFFFF', '#3D1428', '#7A4C61', '#F4D5E0', '#B4256A', '#FFFFFF', '#FDE0EA', '#4A1233', '#FFC9A3'],
  ['mint', 'Mint lab', 'light', '#EBF7F2', '#FFFFFF', '#0F2F29', '#476860', '#CFE7DE', '#0A7463', '#FFFFFF', '#D6F1E8', '#0B3B35', '#F9E66B'],
  ['sky', 'Blue sky', 'light', '#EAF3FC', '#FFFFFF', '#0E2440', '#4C6280', '#CFE0F2', '#155FAE', '#FFFFFF', '#DCEBFB', '#0D2F57', '#FFD86B'],
  ['notebook', 'Notebook', 'light', '#FCFCF8', '#FFFFFF', '#1A2A6C', '#53608F', '#D5DCF0', '#BE2430', '#FFFFFF', '#FBE3E4', '#1A2A6C', '#FFDE59'],
  ['clearday', 'Clear day', 'light', '#FFFFFF', '#FFFFFF', '#000000', '#333333', '#000000', '#0033B8', '#FFFFFF', '#E3EAFF', '#000000', '#FFE600'],
  ['lamplight', 'Lamplight', 'dark', '#14121F', '#1F1B2E', '#F7F1E3', '#B7B0C6', '#393350', '#FFC24B', '#2A1B00', '#3A2F22', '#2A2150', '#FFC24B'],
  ['midnight', 'Midnight', 'dark', '#0E1120', '#181C2F', '#F0F2FC', '#A6B0C9', '#333955', '#AA9AFF', '#17112E', '#292650', '#241F5C', '#FFD36E'],
  ['deepsea', 'Deep sea', 'dark', '#061A21', '#0D2932', '#E6F7F8', '#97B8BF', '#21464F', '#4FD6D0', '#04201F', '#113F45', '#074154', '#A8F7E4'],
  ['forest', 'Forest night', 'dark', '#0E1912', '#17271D', '#EDF6EC', '#A4BBA8', '#2C4536', '#93D96F', '#10210A', '#213F26', '#1B4429', '#F6E86C'],
  ['ember', 'Ember', 'dark', '#1A100F', '#2A1A17', '#FBEDE6', '#C8AAA0', '#4C342D', '#FF9064', '#2B0F05', '#472419', '#50200F', '#FFB73F'],
  ['market', 'Night market', 'dark', '#160E20', '#251934', '#FAEFFB', '#BDA8C8', '#443056', '#FF85BE', '#33071F', '#43203F', '#4A1557', '#FFE066'],
  ['black', 'True black', 'dark', '#000000', '#111114', '#F2F2F2', '#ABABB3', '#303036', '#82BBFF', '#04182E', '#17273A', '#17171D', '#FFD36E'],
  ['clearnight', 'Clear night', 'dark', '#000000', '#000000', '#FFFFFF', '#E2E2E2', '#FFFFFF', '#FFE600', '#000000', '#2E2B00', '#000000', '#FFE600']
];
// The themes' own colours: a day and a night set each. The picker offers them as "its own colours".
const OWN = [
  ['door', 'First Look, day', 'light', '#EDF5F3', '#FFFFFF', '#17132F', '#54597A', '#D0E2DD', '#0B7A70', '#FFFFFF', '#D8EFEA', '#07534C', '#FFD35C'],
  ['doornight', 'First Look, night', 'dark', '#120C2B', '#1C153C', '#F7F1E3', '#B8B0D2', '#372D62', '#5CD6C6', '#04221E', '#1D3450', '#0A4B46', '#FFC83D'],
  ['ruled', 'Notebook, day', 'light', '#FBFAF4', '#FFFFFF', '#1B2A63', '#525E8A', '#C9D5EE', '#1F4FBF', '#FFFFFF', '#FFF3A8', '#1B2A63', '#FFE25A'],
  ['ruleddark', 'Notebook, night', 'dark', '#1A1D29', '#232738', '#EEF0FA', '#AEB5CF', '#3D4562', '#9DBBFF', '#0B1838', '#3B3A26', '#2C3350', '#FFE25A'],
  ['board', 'Blackboard', 'dark', '#1F3A30', '#244438', '#F4F6EE', '#BBCDC1', '#587568', '#FFE08A', '#2A2200', '#2F5546', '#18302A', '#FFD7A0'],
  ['slate', 'Slate', 'dark', '#1B1E22', '#23272C', '#F2F3F0', '#B3B9BD', '#4A5259', '#FFE08A', '#2A2200', '#33383D', '#14171A', '#FFD7A0'],
  ['handheld', 'Pixel Quest, day', 'light', '#DCE8B8', '#F2F7DE', '#1D2B12', '#4B5D33', '#90A866', '#2C6A1E', '#FFFFFF', '#CFE0A2', '#1D2B12', '#D7F171'],
  ['arcade', 'Pixel Quest, night', 'dark', '#120B26', '#1D1340', '#FFFFFF', '#BDB2E3', '#5A3FA8', '#37E0FF', '#00222B', '#2B1D5E', '#2A0F4F', '#FFE14D'],
  ['pow', 'Comic, day', 'light', '#FFF4BF', '#FFFFFF', '#111111', '#474747', '#111111', '#C8102E', '#FFFFFF', '#FFE45C', '#1B3FBF', '#FFE600'],
  ['pownight', 'Comic, night', 'dark', '#15151B', '#23232C', '#FFFFFF', '#C3C3CC', '#F2F2F2', '#FFD400', '#221A00', '#3B3520', '#5B1FB5', '#FFE600'],
  ['cabin', 'Mission Control, day', 'light', '#E7EEF2', '#F8FBFC', '#0E2230', '#48606F', '#A6BECB', '#00658A', '#FFFFFF', '#D3E8F0', '#0B2230', '#6FF0E0'],
  ['orbit', 'Mission Control, night', 'dark', '#050B12', '#0A1622', '#DDF6FF', '#90B5C6', '#1F4A5E', '#3FE0FF', '#00202A', '#0C2F3E', '#06202E', '#7CFFCB'],
  ['drafting', 'Blueprint, day', 'light', '#F1F6FC', '#FFFFFF', '#123E7C', '#46669A', '#A9C1E2', '#1B57B0', '#FFFFFF', '#E0EBF9', '#123E7C', '#FFE27A'],
  ['blueprint', 'Blueprint, night', 'dark', '#123E7C', '#164689', '#F2F7FF', '#C2D5F0', '#6F97CE', '#FFE27A', '#2A2000', '#1F5299', '#0E3164', '#FFE27A'],
  ['haze', 'Aurora, day', 'light', '#E9EFFF', '#FFFFFF', '#1A1F3D', '#535B80', '#D0D8F2', '#5B3FD6', '#FFFFFF', '#E7E4FD', '#231A5E', '#8EF0D0'],
  ['polar', 'Aurora, night', 'dark', '#0A1030', '#151C42', '#F0F4FF', '#AEB9DE', '#37437A', '#7EF0C8', '#04241A', '#1D3A57', '#1B1F63', '#B9FF9E'],
  ['candy', 'Clay, day', 'light', '#F3EAFB', '#FFFFFF', '#3A2350', '#6B5383', '#E2D2F1', '#8A3FC7', '#FFFFFF', '#F0E0FC', '#4B2673', '#FFD36B'],
  ['plum', 'Clay, night', 'dark', '#21152E', '#2F2041', '#FAF0FF', '#C8B4DB', '#4E3868', '#FFA3D1', '#3A0A22', '#4A2D55', '#4F2470', '#FFD36B'],
  ['library', 'Storybook, night', 'dark', '#1C140D', '#291E14', '#F8EBD6', '#CDB898', '#5B452E', '#F0B45E', '#2B1800', '#43301D', '#4A1F1A', '#F4CF7E'],
  ['sunrise', 'Paper Dawn, day', 'light', '#FFF0E0', '#FFFBF5', '#3A1636', '#744E69', '#F2D1BC', '#B5305F', '#FFFFFF', '#FFE0CF', '#4B1C75', '#FFC56B'],
  ['dusk', 'Paper Dawn, night', 'dark', '#1D0F42', '#2A1757', '#FFF3E4', '#CBB6E1', '#4B2F86', '#FF9A5C', '#2E1000', '#43245F', '#521F68', '#FFE28A'],
  ['toran', 'Festival, day', 'light', '#FFF3DA', '#FFFDF7', '#431407', '#7A4A2C', '#F2D7A5', '#B3261E', '#FFFFFF', '#FFE3B0', '#7A1238', '#FFD25E'],
  ['diya', 'Festival, night', 'dark', '#2A0A1E', '#3A1029', '#FFF1DC', '#E0B9BD', '#6A2A45', '#FFB52E', '#2E1700', '#571B33', '#6E1034', '#FFD25E'],
  ['newsprint', 'Newspaper, day', 'light', '#F1EEE4', '#F9F7F0', '#161514', '#545049', '#BDB7A8', '#8E1B16', '#FFFFFF', '#E8E2D2', '#161514', '#F4E1A6'],
  ['lateedition', 'Newspaper, night', 'dark', '#141312', '#1D1C1A', '#F1EDE3', '#B7B1A4', '#4A463F', '#F2917F', '#2C0A04', '#352821', '#2A2622', '#F4E1A6'],
  ['plain', 'Quiet, day', 'light', '#FFFFFF', '#FFFFFF', '#161616', '#5C5C5C', '#E3E3E3', '#161616', '#FFFFFF', '#F1F1F1', '#161616', '#FFFFFF'],
  ['plainnight', 'Quiet, night', 'dark', '#121212', '#121212', '#EDEDED', '#A6A6A6', '#303030', '#EDEDED', '#121212', '#242424', '#1F1F1F', '#FFFFFF']
];
// id, name, one line about it, its own day set, its own night set, what it calls the next class
export const STYLES = [
  ['firstlook', 'First Look', 'Your lesson, seen through the open door', 'door', 'doornight', 'Next through the door'],
  ['notebook', 'Notebook', 'Ruled paper, tape and handwriting', 'ruled', 'ruleddark', 'Next in your notebook'],
  ['blackboard', 'Blackboard', 'Chalk on green, in a wooden frame', 'board', 'slate', 'On the board next'],
  ['pixel', 'Pixel Quest', 'An old video game', 'handheld', 'arcade', 'Next level'],
  ['comic', 'Comic', 'Bold outlines, dots and speech bubbles', 'pow', 'pownight', 'In the next issue'],
  ['mission', 'Mission Control', 'The screens of a space station', 'cabin', 'orbit', 'Next mission'],
  ['blueprint', 'Blueprint', 'An engineer\'s drawing sheet', 'drafting', 'blueprint', 'Next on the drawing board'],
  ['aurora', 'Aurora', 'Frosted glass over northern lights', 'haze', 'polar', 'Next under the lights'],
  ['clay', 'Clay', 'Soft, puffy and rounded', 'candy', 'plum', 'Next to shape'],
  ['storybook', 'Storybook', 'An old illustrated book', 'book', 'library', 'The next chapter'],
  ['dawn', 'Paper Dawn', 'Layers of cut paper at sunrise', 'sunrise', 'dusk', 'Next over the hills'],
  ['festival', 'Festival of Lamps', 'Arches, garlands and little lamps', 'toran', 'diya', 'The next lamp to light'],
  ['newspaper', 'Newspaper', 'The Daily Why, printed for you', 'newsprint', 'lateedition', 'Lead story'],
  ['quiet', 'Quiet', 'Almost nothing but the lesson', 'plain', 'plainnight', 'Next']
];
const KEYS = ['id', 'name', 'family', 'bg', 'card', 'ink', 'muted', 'line', 'accent', 'on', 'tint', 'stage', 'glow'];

const rgb = h => [1, 3, 5].map(i => parseInt(h.slice(i, i + 2), 16));
const hex = c => '#' + c.map(x => Math.round(Math.max(0, Math.min(255, x))).toString(16).padStart(2, '0')).join('').toUpperCase();
export const mix = (a, b, t) => { const x = rgb(a), y = rgb(b); return hex(x.map((v, i) => v + (y[i] - v) * t)); };
const lum = h => { const [r, g, b] = rgb(h).map(v => { v /= 255; return v <= .04045 ? v / 12.92 : ((v + .055) / 1.055) ** 2.4; }); return .2126 * r + .7152 * g + .0722 * b; };
export const contrast = (a, b) => { const [x, y] = [lum(a), lum(b)].sort((p, q) => q - p); return (x + .05) / (y + .05); };
// The first shade on the way from `from` to `to` that can be read on every one of `on`.
const until = (from, to, on, need = 4.6) => { for (let t = 0; t <= 1; t += .02) { const c = mix(from, to, t); if (on.every(b => contrast(c, b) >= need)) return c; } return to; };

// What an answer or a mark says: right, take care, wrong, note. One set for each family, a stronger one for the two clear themes.
const SAY = {
  light: { good: ['#0C5F45', '#DEF7EC', '#A9DEC6', '#0B7A5E', '#FFFFFF'], warn: ['#734709', '#FFF1D9', '#EBCF96', '#D9A04C', '#2B1A00'], bad: ['#9C2B20', '#FDE7E4', '#EFB5AC', '#B8392B', '#FFFFFF'], info: ['#2A4BA3', '#E8F0FF', '#C3D3FA', '#2E59C4', '#FFFFFF'] },
  dark: { good: ['#8CECC8', '#173E34', '#346A56', '#6EE7B7', '#06251B'], warn: ['#F6D595', '#3D2E12', '#6B5320', '#F2BC55', '#2B1A00'], bad: ['#FFB9AA', '#47211C', '#7F4037', '#FF9A86', '#3A0B04'], info: ['#BCD0FF', '#1C2C52', '#364C85', '#9DB9FF', '#0A1734'] },
  clearday: { good: ['#00543A', '#FFFFFF', '#00543A', '#00543A', '#FFFFFF'], warn: ['#5C3B00', '#FFFFFF', '#5C3B00', '#5C3B00', '#FFFFFF'], bad: ['#9B0000', '#FFFFFF', '#9B0000', '#9B0000', '#FFFFFF'], info: ['#0033B8', '#FFFFFF', '#0033B8', '#0033B8', '#FFFFFF'] },
  clearnight: { good: ['#7CFFCB', '#000000', '#7CFFCB', '#7CFFCB', '#000000'], warn: ['#FFE08A', '#000000', '#FFE08A', '#FFE08A', '#000000'], bad: ['#FFA898', '#000000', '#FFA898', '#FFA898', '#000000'], info: ['#A8C8FF', '#000000', '#A8C8FF', '#A8C8FF', '#000000'] }
};
const say = t => SAY[t.id] || SAY[t.family];

export const THEMES = [...ROWS, ...OWN].map(r => {
  const t = Object.fromEntries(KEYS.map((k, i) => [k, r[i]])), dark = t.family === 'dark', clear = t.id.startsWith('clear');
  t.soft = clear ? t.card : dark ? mix(t.card, t.ink, .05) : mix(t.card, t.bg, .62);
  t.hover = clear ? t.tint : dark ? mix(t.tint, t.ink, .09) : mix(t.tint, t.accent, .07);
  t.inkSoft = clear ? t.ink : mix(t.ink, t.muted, .5);
  t.deep = until(t.accent, dark ? '#FFFFFF' : '#000000', [t.card, t.bg, t.soft, t.tint, t.hover]);   // the accent as text, wherever it stands
  t.stage2 = clear ? t.stage : mix(t.stage, dark ? t.accent : '#FFFFFF', dark ? .13 : .1);
  t.stageInk = '#FFFFFF'; t.stageSoft = mix(t.stage2, '#FFFFFF', clear ? 1 : .8); t.stageLine = mix(t.stage, '#FFFFFF', clear ? 1 : .3);
  t.onGlow = '#221600';
  t.focus = dark ? t.glow : t.deep;
  t.canvas = dark ? '#141B2E' : '#F7FAFF';
  return t;
});

// Every pair of colours that carries text, with the least contrast it needs (WCAG AA: 4.5; 3 for large signs and edges).
export function pairs(t) {
  const s = say(t), out = [];
  const on = (name, fg, bgs, need = 4.5) => bgs.forEach(b => out.push([`${name} on ${b}`, t[fg] || fg, t[b] || b, need]));
  on('ink', 'ink', ['bg', 'card', 'soft', 'tint', 'hover']); on('inkSoft', 'inkSoft', ['bg', 'card', 'soft', 'tint']); on('muted', 'muted', ['bg', 'card', 'soft']);
  on('accent', 'accent', ['card', 'bg']); on('deep', 'deep', ['bg', 'card', 'soft', 'tint', 'hover']); on('on', 'on', ['accent']);
  on('stageInk', 'stageInk', ['stage', 'stage2']); on('stageSoft', 'stageSoft', ['stage', 'stage2']); on('glow', 'glow', ['stage', 'stage2']); on('onGlow', 'onGlow', ['glow']);
  on('focus', 'focus', ['bg', 'card'], 3);
  for (const [k, [ink, bg, , solid, onSolid]] of Object.entries(s)) { on(k, ink, ['card', 'bg', bg]); on(k + ' solid', onSolid, [solid]); }
  return out;
}
export const contrastProblems = () => THEMES.flatMap(t => pairs(t).filter(([, a, b, need]) => contrast(a, b) < need).map(([n, a, b]) => `${t.name}: ${n} is ${contrast(a, b).toFixed(2)}`));

// What the page's own script needs to know (src/legacy/look.js): the names to offer, and every set's family.
export const lookData = () => ({ styles: STYLES, sets: ROWS.map(r => r.slice(0, 3)), dark: THEMES.filter(t => t.family === 'dark').map(t => t.id) });

const FAMILY = {
  light: `color-scheme:light;--shadow:0 1px 2px #1b1d330a,0 8px 26px #1b1d330d;--shadow-float:0 20px 50px #1b1d3330;--scrim:#0b0a2273;--glass:#fffffff0;
 --pu-f1:#3a5bd9;--pu-f2:#c2410c;--pu-f3:#0f7f4f;--pu-f4:#a2269f;--pu-fig-grid:#e3e6f0;--pu-fig-axis:#5c6a7d;
 --ic-line:#46536e;--ic-hair:#4d3b36;--ic-hair-line:#46536e;--ic-white:#ffffff;--ic-dark:#39465f;--ic-metal:#c3cddd;--ic-metal2:#a4b1c6;--ic-wood:#d6ab78;--ic-green:#7cc495;--ic-yellow:#ffd15c;--ic-red:#ec8a6d;--ic-skin:#f0be98;--ic-water:#a9d6f4;--ic-mix:#ffffff`,
  dark: `color-scheme:dark;--shadow:0 1px 2px #0000003d;--shadow-float:0 24px 60px #000000a6;--scrim:#000000a6;--glass:#0b0f1ef0;
 --pu-f1:#8fa8ff;--pu-f2:#ffa36b;--pu-f3:#5fd39b;--pu-f4:#e58be2;--pu-fig-grid:#2a3048;--pu-fig-axis:#a2adc6;
 --ic-line:#c3cde2;--ic-hair:#6e4939;--ic-hair-line:#8a6150;--ic-white:#3a4461;--ic-dark:#9fadc9;--ic-metal:#66738f;--ic-metal2:#505d79;--ic-wood:#95714a;--ic-green:#3f8a5c;--ic-yellow:#c99a2c;--ic-red:#b9573c;--ic-skin:#c08e68;--ic-water:#35688f;--ic-mix:#1c2338`
};
const sayCss = s => Object.entries(s).map(([k, [ink, bg, line, solid, on]]) => `--${k}:${ink};--${k}-bg:${bg};--${k}-line:${line};--${k}-solid:${solid};--on-${k}:${on}`).join(';');
const vars = t => `--bg:${t.bg};--card:${t.card};--ink:${t.ink};--ink-soft:${t.inkSoft};--muted:${t.muted};--stroke:${t.line};--accent:${t.accent};--accent-rgb:${rgb(t.accent).join(',')};--accent-deep:${t.deep};--on-accent:${t.on};--surface-soft:${t.soft};--surface-tint:${t.tint};--surface-hover:${t.hover};--stage:${t.stage};--stage2:${t.stage2};--stage-ink:${t.stageInk};--stage-soft:${t.stageSoft};--stage-line:${t.stageLine};--glow:${t.glow};--on-glow:${t.onGlow};--pu-focus:${t.focus};--canvas:${t.canvas}` + (SAY[t.id] ? ';' + sayCss(SAY[t.id]) : '');
// A look can be put on any element (data-look), not only on the page: the theme picker shows each theme in its own colours.
export function themesCss() {
  const fam = f => THEMES.filter(t => t.family === f).map(t => `[data-look="${t.id}"]`).join(',');
  return `/* The themes: built from tools/themes.mjs */\n${fam('light')}{${FAMILY.light};${sayCss(SAY.light)}}\n${fam('dark')}{${FAMILY.dark};${sayCss(SAY.dark)}}\n` + THEMES.map(t => `[data-look="${t.id}"]{${vars(t)}}`).join('\n') + '\n';
}
if (process.argv[1] && process.argv[1].endsWith('themes.mjs')) { const bad = contrastProblems(); console.log(bad.length ? bad.join('\n') : `All ${THEMES.length} colour sets: every pair can be read. Lowest: ` + Math.min(...THEMES.flatMap(t => pairs(t).filter(p => p[3] > 3).map(p => contrast(p[1], p[2])))).toFixed(2)); console.log((themesCss().length / 1024).toFixed(1) + ' KB of CSS'); }
