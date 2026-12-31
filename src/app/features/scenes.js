// The picture on the Today page: every theme has its own setting for the lesson's picture (560 by 400, in the
// theme's colours). `back` stands behind the picture and `front` before it; src/themes/<id>.css says where the
// picture goes (--wx, --wy, --ww, --wh). The picker shows the same settings, small.
const G = 'var(--glow)', INK = 'var(--stage-ink)', CARD = 'var(--card)', LINE = 'var(--stage-line)', CREAM = '#FFF4DC', NIGHT = '#150D35';
const rect = (x, y, w, h, fill, more = '') => `<rect x="${x}" y="${y}" width="${w}" height="${h}" fill="${fill}" ${more}/>`;
const path = (d, fill, more = '') => `<path d="${d}" fill="${fill}" ${more}/>`;
const line = (d, stroke, w = 3, more = '') => `<path d="${d}" fill="none" stroke="${stroke}" stroke-width="${w}" stroke-linecap="round" stroke-linejoin="round" ${more}/>`;
const text = (x, y, s, size, fill, more = '') => `<text x="${x}" y="${y}" font-size="${size}" fill="${fill}" ${more}>${s}</text>`;
const range = n => Array.from({ length: n }, (_, i) => i);
// Blocks of an old video game, drawn from rows of letters.
const pixels = (rows, x, y, s, key) => rows.map((r, j) => [...r].map((ch, i) => key[ch] ? rect(x + i * s, y + j * s, s + .4, s + .4, key[ch]) : '').join('')).join('');
const HEART = ['.##.##.', '#######', '#######', '.#####.', '..###..', '...#...'];
const star = (x, y, r, fill) => path(`M${x} ${y - r}Q${x} ${y} ${x + r} ${y}Q${x} ${y} ${x} ${y + r}Q${x} ${y} ${x - r} ${y}Q${x} ${y} ${x} ${y - r}Z`, fill);
const burst = (x, y, R, r, n, fill, more) => path('M' + range(n * 2).map(i => { const a = i * Math.PI / n - Math.PI / 2, q = i % 2 ? r : R; return `${(x + q * Math.cos(a)).toFixed(1)} ${(y + q * Math.sin(a)).toFixed(1)}`; }).join('L') + 'Z', fill, more);
const flame = (x, y, s = 1) => `<g transform="translate(${x} ${y}) scale(${s})"><ellipse cx="0" cy="-20" rx="34" ry="36" fill="${G}" opacity=".22"/><path class="ll-flame" d="M0 -46C12 -30 14 -20 14 -14A14 14 0 0 1 -14 -14C-14 -20 -12 -30 0 -46Z" fill="${G}"/><path d="M0 -26C5 -18 6 -14 6 -11A6 6 0 0 1 -6 -11C-6 -14 -5 -18 0 -26Z" fill="#FFF7DE"/><path d="M-34 -4H34C32 16 16 24 0 24S-32 16 -34 -4Z" fill="#B4532A"/><path d="M-34 -4H34L32 5H-32Z" fill="#E08A4A"/></g>`;

const SCENES = {
  // The door of the icon. The lesson is beyond it, and the light falls across the floor.
  firstlook: () => ({
    back: '<linearGradient id="llFl1" x1="0" y1="292" x2="0" y2="400" gradientUnits="userSpaceOnUse"><stop offset="0" stop-color="#A6D2FF"/><stop offset=".55" stop-color="#8CC4FF"/><stop offset="1" stop-color="#8CC4FF" stop-opacity=".12"/></linearGradient>' + path('M92 292H468L560 400H0Z', 'url(#llFl1)') + path('M252 356H308L318 400H242Z', NIGHT, 'opacity=".28"'),
    front: line('M84 290V26H272', CREAM, 30) + line('M288 26H476V290', '#FFC83D', 30) + `<g class="ll-kid" opacity=".7" transform="translate(280 356) scale(.74)"><use href="#llChild"/></g>`
  }),
  // A page torn from an exercise book, the picture taped to it.
  notebook: () => ({
    back: `<g transform="rotate(2.5 280 210)">${rect(26, 34, 508, 356, '#00000030', 'rx="6" transform="translate(6 8)"')}${rect(26, 34, 508, 356, '#FFFEF8', 'rx="6"')}${range(11).map(i => line(`M26 ${66 + i * 29}H534`, '#BCD0F2', 1.6)).join('')}${line('M70 34V390', '#F09AA6', 2)}${range(6).map(i => `<circle cx="47" cy="${70 + i * 58}" r="8" fill="var(--stage)" opacity=".85"/>`).join('')}</g>`,
    front: `<g opacity=".88">${rect(0, 0, 108, 32, '#FFD95E', 'transform="translate(62 40) rotate(-24)"')}${rect(0, 0, 108, 32, '#8FD3C1', 'transform="translate(424 6) rotate(20)"')}</g>` + line('M96 356c24-14 40 12 62-2s36 12 60-3 40 12 62-2', '#D8384F', 5) + star(500, 330, 26, '#F0A22E') + line('M452 372q22-8 26-34m-13 10 13-12 9 15', '#2A56C6', 4.5)
  }),
  // The board on the wall, with its tray of chalk.
  blackboard: () => ({
    back: rect(16, 14, 528, 330, '#7A4E2B', 'rx="8"') + rect(16, 14, 528, 330, 'none', 'rx="8" stroke="#55341A" stroke-width="3"') + rect(34, 32, 492, 294, CARD, 'rx="3"') + line('M60 300q60-16 120-3t150-6', '#FFFFFF', 12, 'opacity=".06"') + line('M46 170q3-60 8-112', '#FFFFFF', 9, 'opacity=".05"'),
    front: rect(4, 340, 552, 20, '#94633A', 'rx="4"') + rect(4, 356, 552, 9, '#55341A', 'rx="4"') + rect(76, 329, 60, 12, '#FFFFFF', 'rx="6"') + rect(150, 331, 40, 10, '#FFD9A0', 'rx="5"') + rect(204, 331, 32, 10, '#9FD6F2', 'rx="5"') + rect(396, 318, 88, 22, '#D8C7AE', 'rx="4"') + rect(396, 310, 88, 11, '#6B4426', 'rx="4"')
      + line('M494 62l14-14M500 84h20M476 54V36', '#FFE08A', 5) + '<circle cx="478" cy="80" r="15" fill="none" stroke="#FFE08A" stroke-width="5"/>'
  }),
  // A hand-held game. The lesson is the level on its screen.
  pixel: () => ({
    back: path('M52 8H508V20H520V32H532V376H520V388H508V400H52V388H40V376H28V32H40V20H52Z', 'var(--cta)') + path('M52 388H508V400H52ZM40 376H520V388H40Z', '#00000040') + rect(56, 34, 448, 260, NIGHT),
    front: rect(80, 326, 48, 16, NIGHT) + rect(96, 310, 16, 48, NIGHT) + rect(420, 330, 28, 28, '#E8336D') + rect(462, 312, 28, 28, '#E8336D') + rect(420, 352, 28, 6, '#00000050') + rect(462, 334, 28, 6, '#00000050') + rect(222, 346, 46, 10, NIGHT) + rect(286, 346, 46, 10, NIGHT)
      + `<g class="ll-hearts">${range(3).map(i => pixels(HEART, 66 + i * 30, 44, 3.4, { '#': '#FF4D79' })).join('')}</g>` + pixels(['.##.', '#..#', '#..#', '.##.'], 470, 44, 5, { '#': '#FFD93D' })
  }),
  // One panel of a comic, with a question loud enough to leave it.
  comic: () => ({
    back: burst(280, 206, 300, 176, 20, G, 'opacity=".9"') + path('M44 60L520 40L508 372L58 384Z', '#111') + path('M54 69L511 50L499 363L67 374Z', CARD),
    front: path('M378 6C444 -8 540 10 548 62C556 112 486 134 430 130L396 168L398 126C352 118 326 96 330 64C332 36 350 14 378 6Z', '#FFFFFF', 'stroke="#111" stroke-width="7" stroke-linejoin="round"') + text(440, 90, 'WHY?', 64, '#111', 'text-anchor="middle" style="font-family:Bangers,Impact,sans-serif"')
      + burst(78, 348, 66, 40, 11, '#FFE600', 'stroke="#111" stroke-width="6" stroke-linejoin="round"') + text(78, 366, 'POW', 36, '#C8102E', 'text-anchor="middle" transform="rotate(-10 78 348)" style="font-family:Bangers,Impact,sans-serif"')
  }),
  // The main screen of the control room.
  mission: () => ({
    back: `<g opacity=".9">${range(13).map(i => line(`M${20 + i * 43.3} 24V344`, LINE, 1)).join('')}${range(9).map(i => line(`M20 ${24 + i * 40}H540`, LINE, 1)).join('')}</g>`,
    front: `<g>${line('M20 76V24H72M488 24H540V76M540 292V344H488M72 344H20V292', G, 5)}${line('M280 24v12M280 332v12M20 184h12M528 184h12', G, 3)}</g>`
      + `<g fill="${INK}" style="font-family:'JetBrains Mono',monospace">${text(42, 376, 'LESSON LINK', 15, G)}${text(162, 376, 'STEADY', 15, INK)}${text(520, 376, 'T-00:00', 15, INK, 'text-anchor="end"')}</g>` + line('M250 372h34l8-14 12 26 10-20 7 8h70', G, 3) + `<circle class="ll-blink" cx="30" cy="371" r="5" fill="#FF6B5E"/>`
  }),
  // A working drawing, measured and stamped.
  blueprint: () => ({
    back: `<g opacity=".5"><circle cx="280" cy="180" r="172" fill="none" stroke="${INK}" stroke-width="1.5" stroke-dasharray="8 7"/>${line('M280 0V384M20 180H556', INK, 1.5, 'stroke-dasharray="18 6 3 6"')}</g>` + rect(66, 26, 456, 300, 'none', `stroke="${INK}" stroke-width="3"`),
    front: `<g stroke="${INK}" stroke-width="2" fill="none"><path d="M66 336v28M522 336v28M66 352H522M56 26H28M56 326H28M42 26V326"/></g>` + path('M66 352l16-6v12zM522 352l-16-6v12zM42 26l-6 16h12zM42 326l-6-16h12z', INK)
      + rect(240, 338, 106, 28, 'var(--stage)') + rect(29, 148, 26, 58, 'var(--stage)') + `<g style="font-family:'JetBrains Mono',monospace">${text(293, 358, '456 mm', 19, INK, 'text-anchor="middle"')}${text(0, 0, '300', 19, INK, 'text-anchor="middle" transform="translate(49 177) rotate(-90)"')}${rect(396, 290, 126, 36, 'var(--cta)')}${text(459, 314, 'SHEET 1', 20, 'var(--on-cta)', 'text-anchor="middle"')}</g>`
  }),
  // A sheet of glass with the northern lights behind it.
  aurora: () => ({
    back: `<defs><linearGradient id="llAu1" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#7EF0C8" stop-opacity="0"/><stop offset=".45" stop-color="#7EF0C8"/><stop offset="1" stop-color="#A98BFF" stop-opacity=".1"/></linearGradient><linearGradient id="llAu2" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#A98BFF" stop-opacity=".1"/><stop offset=".6" stop-color="#FF8BD2"/><stop offset="1" stop-color="#7EF0C8" stop-opacity="0"/></linearGradient></defs><g class="ll-drift">${line('M-40 130C80 30 190 170 310 80S500 20 620 110', 'url(#llAu1)', 78, 'opacity=".5"')}${line('M-40 230C110 150 210 270 340 180S520 140 620 210', 'url(#llAu2)', 52, 'opacity=".45"')}</g>` + star(40, 40, 11, '#fff') + star(522, 34, 8, '#fff') + star(300, 14, 6, '#fff')
      + path('M-20 400L90 300 168 356 268 268 372 362 452 306 580 400Z', '#0A0F2C', 'opacity=".75"') + rect(52, 44, 456, 304, '#FFFFFF', 'rx="30" opacity=".2"'),
    front: rect(52, 44, 456, 304, 'none', 'rx="30" stroke="#FFFFFF" stroke-width="2.5" opacity=".75"') + path('M82 44H216L112 348H82A30 30 0 0 1 52 318V74A30 30 0 0 1 82 44Z', '#FFFFFF', 'opacity=".1"')
  }),
  // Everything is made of soft clay.
  clay: () => {
    const ball = (x, y, r, a, b, id) => `<radialGradient id="${id}" cx=".35" cy=".3" r=".8"><stop offset="0" stop-color="${a}"/><stop offset="1" stop-color="${b}"/></radialGradient><ellipse cx="${x + 5}" cy="${y + r * .96}" rx="${r * .85}" ry="${r * .22}" fill="#000" opacity=".2"/><circle cx="${x}" cy="${y}" r="${r}" fill="url(#${id})"/><ellipse cx="${x - r * .36}" cy="${y - r * .44}" rx="${r * .24}" ry="${r * .15}" fill="#fff" opacity=".65" transform="rotate(-30 ${x - r * .36} ${y - r * .44})"/>`;
    return {
      back: rect(38, 40, 484, 330, '#000000', 'rx="62" opacity=".2" transform="translate(4 14)"') + rect(38, 34, 484, 330, '#FFC9E4', 'rx="62"') + rect(44, 38, 472, 160, '#FFFFFF', 'rx="58" opacity=".28"') + rect(66, 62, 428, 274, '#E58BBE', 'rx="42"'),
      front: ball(66, 330, 50, '#FFE9A8', '#F2A71B', 'llCl1') + ball(504, 70, 38, '#BFF3E3', '#2FB596', 'llCl2') + ball(472, 344, 28, '#C9D4FF', '#5B74E8', 'llCl3') + `<g transform="translate(130 372)"><ellipse cx="0" cy="6" rx="34" ry="6" fill="#000" opacity=".18"/><path d="M-26 4a14 14 0 0 1 2-28 19 19 0 0 1 36-4A15 15 0 0 1 22 4Z" fill="#fff"/></g>`
    };
  },
  // A plate in an old book, held by its two pages.
  storybook: () => ({
    back: path('M280 372C200 344 90 344 14 366V34C90 14 200 14 280 42C360 14 470 14 546 34V366C470 344 360 344 280 372Z', '#5B2A1E') + path('M280 360C204 332 98 332 26 352V26C98 8 204 8 280 34C356 8 462 8 534 26V352C462 332 356 332 280 360Z', '#FFF6E0') + `<g opacity=".35">${line('M280 34V360', '#8A5A33', 5)}</g>` + rect(74, 40, 412, 272, 'none', 'stroke="#8A5A33" stroke-width="3"') + rect(82, 48, 396, 256, 'none', 'stroke="#8A5A33" stroke-width="1.5"'),
    front: range(4).map(i => `<g transform="translate(${i % 2 ? 486 : 74} ${i > 1 ? 312 : 40}) scale(${i % 2 ? -1 : 1} ${i > 1 ? -1 : 1})">${path('M-12 -12H44C36 2 22 4 14 14C4 22 2 36 -12 44Z', '#A3251C')}${line('M-4 28C4 24 4 10 12 12S14 0 28 -4', '#F4CF7E', 3)}</g>`).join('') + path('M426 306H456V398L441 384L426 398Z', '#A3251C') + line('M212 330H268M292 330H348', '#8A5A33', 2.5) + `<circle cx="280" cy="330" r="5" fill="#A3251C"/>`
  }),
  // Hills of cut paper, one behind the other, and the sun coming up.
  dawn: () => {
    const hill = (d, f) => path(d, '#1B0B33', 'opacity=".22" transform="translate(0 -6)"') + path(d, f);
    return {
      back: '<circle class="ll-rise" cx="280" cy="196" r="190" fill="#FFB35C" opacity=".35"/><circle class="ll-rise" cx="280" cy="196" r="150" fill="#FFC56B" opacity=".55"/>' + hill('M-90 560C-30 330 40 210 130 236S330 150 430 206 560 210 720 180V560Z', '#E8607A') + rect(74, 34, 412, 280, '#1B0B33', 'rx="22" opacity=".25" transform="translate(4 9)"') + rect(74, 34, 412, 280, '#FFF4E4', 'rx="22"'),
      front: hill('M-170 560C-60 360 60 316 190 326S380 352 470 306 600 330 720 296V560Z', '#B5305F') + hill('M-300 560C-120 400 60 380 230 364S430 388 520 350 640 362 720 344V560Z', 'var(--stage)') + line('M20 96q10-12 20 0q10-12 20 0M506 60q9-11 18 0q9-11 18 0M486 92q7-8 14 0q7-8 14 0', '#FFF4E4', 4)
    };
  },
  // An arch hung with marigolds, and a row of lamps in front of it.
  festival: () => {
    const flower = (x, y, r, a, b) => `<circle cx="${x}" cy="${y}" r="${r}" fill="${a}"/><circle cx="${x}" cy="${y}" r="${r * .55}" fill="${b}"/>`;
    return {
      back: path('M60 372V150C60 128 78 118 94 116C96 94 118 78 142 82C152 58 184 46 208 58C224 38 256 24 280 12C304 24 336 38 352 58C376 46 408 58 418 82C442 78 464 94 466 116C482 118 500 128 500 150V372Z', '#FFD25E') + path('M74 372V154C76 138 92 130 106 128C108 106 128 92 150 97C160 72 188 62 212 74C230 54 258 40 280 30C302 40 330 54 348 74C372 62 400 72 410 97C432 92 452 106 454 128C468 130 484 138 486 154V372Z', '#B3261E'),
      front: range(15).map(i => { const x = 30 + i * 35.7, y = 28 + 26 * Math.sin((i % 5) / 4 * Math.PI) + (i % 5 === 0 ? -4 : 0); return flower(x, y, 15, i % 2 ? '#FF9A1F' : '#FFC93D', i % 2 ? '#E86F00' : '#F29A00'); }).join('') + range(4).map(i => { const x = 30 + i * 166.6; return flower(x, 46, 12, '#FF9A1F', '#E86F00') + flower(x, 68, 11, '#FFC93D', '#F29A00') + path(`M${x} 78c14 12 10 34 0 46c-10-12-14-34 0-46Z`, '#3E8E4A'); }).join('') + range(5).map(i => flame(72 + i * 104, 370, .82)).join('')
    };
  },
  // The picture on the front page.
  newspaper: () => ({
    back: rect(0, 14, 560, 346, '#F9F7F0') + rect(8, 22, 544, 330, 'none', 'stroke="#161514" stroke-width="2"'),
    front: rect(16, 30, 528, 278, 'none', 'stroke="#161514" stroke-width="3"') + `<g style="font-family:Lora,Georgia,serif">${text(20, 336, 'Seen today: the picture that asks the question.', 18, '#161514', 'font-style="italic"')}</g>` + text(540, 336, 'Fig. 1', 16, '#161514', 'text-anchor="end" font-weight="700"')
  }),
  quiet: () => ({ back: '', front: '' })
};
// Ids inside a picture must be one of a kind on the page: the picker shows fourteen of them.
let made = 0;
const own = s => { const n = ++made; return s.replace(/(id="|url\(#)(ll(?:Au|Cl|Fl)\d)/g, `$1$2x${n}`); };
const svg = s => s ? `<svg viewBox="0 0 560 400" aria-hidden="true" focusable="false">${own(s)}</svg>` : '';
export const VIEW = '<div class="pu-nextpic view"><svg viewBox="0 0 220 300" preserveAspectRatio="xMidYMin slice"><use href="#llView" width="220" height="300"/></svg></div>';
// The setting of a theme round a picture. Without one, what is beyond the door in the icon.
export const sceneHtml = (style, picture) => { const s = (SCENES[style] || SCENES.quiet)(); return `<div class="ll-scene s-${style}" aria-hidden="true">${svg(s.back)}${picture ? `<div class="pu-nextpic">${picture}</div>` : VIEW}${svg(s.front)}</div>`; };
