// The looks: every colour set can be read, every theme is whole, and the build's three changes to the styles hold.
import { describe, it, expect } from 'vitest';
import fs from 'node:fs';
import { THEMES, STYLES, contrastProblems, lookData, themesCss } from '../tools/themes.mjs';
import { FONTS, scaleText, shape, scoped } from '../tools/fonts.mjs';
import { sceneHtml } from '../src/app/features/scenes.js';

const css = id => fs.readFileSync(`src/themes/${id}.css`, 'utf8');
describe('colour sets', () => {
  it('can all be read: every text has 4.5 to 1 or more on what it stands on', () => { expect(contrastProblems()).toEqual([]); });
  it('have names and ids of their own, and rules in the page', () => {
    expect(new Set(THEMES.map(t => t.id)).size).toBe(THEMES.length);
    const out = themesCss(); for (const t of THEMES) expect(out).toContain(`[data-look="${t.id}"]`);
  });
  it('offer sixteen to choose from, eight by day and eight by night', () => {
    const { sets } = lookData(); expect(sets.length).toBe(16);
    expect(sets.filter(s => s[2] === 'light').length).toBe(8);
  });
});
describe('themes', () => {
  it('are fourteen, each with its own styles, picture, colours for day and night, and words for the next class', () => {
    expect(STYLES.length).toBe(14);
    const ids = THEMES.map(t => t.id), pictures = new Set();
    for (const [id, name, about, day, night, next] of STYLES) {
      expect(css(id)).toContain(`[data-style="${id}"] {`); expect(ids).toContain(day); expect(ids).toContain(night); expect(THEMES.find(t => t.id === night).family).toBe('dark');
      expect(name && about && next).toBeTruthy(); expect(about).not.toContain('Next'); pictures.add(sceneHtml('x' + id, '').length + sceneHtml(id, '').replace(/x\d+/g, ''));
    }
    expect(pictures.size).toBe(14);
    expect(fs.readdirSync('src/themes').length).toBe(14);
  });
  it('differ in shape, lettering or paper, not only in colour', () => {
    const own = STYLES.map(([id]) => ['--head', '--r', '--btn-r', '--page', '--card-sh', '--stage-bg', '--lamp'].map(k => (css(id).match(new RegExp(`${k}: ([^;]+);`)) || [])[1]).join('|'));
    expect(new Set(own).size).toBe(14);
  });
  it('use only lettering that the app carries', () => {
    const have = FONTS.map(f => f[0]);
    for (const f of FONTS) expect(fs.existsSync(`src/fonts/${f[1]}.woff2`)).toBe(true);
    for (const [id] of STYLES) for (const [, v] of css(id).matchAll(/--(?:head|label|font): ([^;]+);/g)) { const first = v.split(',')[0].replace(/"/g, '').trim(); if (!first.startsWith('var(')) expect(have).toContain(first); }
    const licence = fs.readFileSync('public/fonts-licence.txt', 'utf8'); for (const f of have) expect(licence).toContain(f + ':');
  });
});
describe('the build', () => {
  it('multiplies text sizes, but not the letters inside drawings', () => {
    expect(scaleText('.a{font-size:14px;color:red}')).toBe('.a{font-size:calc(14px*var(--ts));color:red}');
    expect(scaleText('.b{font-size:clamp(20px,3vw,30px)}')).toContain('*var(--ts)');
    expect(scaleText('.pu-dot-sym{font-size:22px}')).toBe('.pu-dot-sym{font-size:22px}');
    expect(scaleText('.c{fill:red;font-size:12px}')).toBe('.c{fill:red;font-size:12px}');
  });
  it("gives the theme every corner and outline", () => {
    expect(shape('.a{border:1px solid red;border-radius:4px 0 2px 1px}')).toBe('.a{border:var(--bw) solid red;border-radius:calc(4px*var(--r)) 0 calc(2px*var(--r)) calc(1px*var(--r))}');
    expect(shape('.a{border-radius:50%}')).toBe('.a{border-radius:50%}');
  });
  it("keeps a theme's rules off the small pictures of the other themes", () => {
    expect(scoped('[data-style="comic"] .btn{x:y}')).toBe('html[data-style="comic"] .btn{x:y}');
    expect(scoped('[data-style="comic"] .tp-card{x:y}')).toBe('.tp-page[data-style="comic"] .tp-card{x:y}');
    expect(scoped('[data-style="comic"] {x:y}')).toBe('[data-style="comic"] {x:y}');
  });
});
