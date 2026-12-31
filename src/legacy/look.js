/* How LampLite looks: theme, colours, day and night, lettering, text size and movement. Runs in the head, before
   anything is drawn. LOOKS (built from tools/themes.mjs) has the themes, the colour sets to offer and the dark ones. */
const LOOK_KEY = 'physicsUniverseAcademyAppearanceV1';
const LOOK = (() => {
  const STYLE = LOOKS.styles.map(s => s[0]), SET = LOOKS.sets.map(s => s[0]);
  const OPTIONS = { mode: ['phone', 'evening', 'day', 'night'], letters: ['own', 'plain', 'easy'], size: ['small', 'normal', 'large'], move: ['full', 'calm', 'none'] };
  const p = { v: 2, style: 'firstlook', mode: 'phone', day: 'own', night: 'own', letters: 'own', size: 'normal', move: 'full', focus: false };
  let s = {}; try { s = JSON.parse(localStorage.getItem(LOOK_KEY) || '{}') || {}; } catch (e) {}
  if (s.v === 2) {
    if (STYLE.includes(s.style)) p.style = s.style;
    for (const k of ['day', 'night']) if (s[k] === 'own' || SET.includes(s[k])) p[k] = s[k];
    for (const k in OPTIONS) if (OPTIONS[k].includes(s[k])) p[k] = s[k];
  } else if (s.theme || s.accent) {   // saved before there were themes: light, dark or system, and one of four accents
    p.mode = { light: 'day', dark: 'night' }[s.theme] || 'phone';
    p.day = { teal: 'mint', sunset: 'marigold', ocean: 'sky' }[s.accent] || 'own'; p.night = { teal: 'deepsea', sunset: 'ember', ocean: 'midnight' }[s.accent] || 'own';
  }
  p.focus = !!s.focus;
  const dark = matchMedia('(prefers-color-scheme: dark)'), less = matchMedia('(prefers-reduced-motion: reduce)'), html = document.documentElement;
  const isNight = () => { const h = new Date().getHours(); return p.mode === 'night' || (p.mode === 'phone' && dark.matches) || (p.mode === 'evening' && (h >= 18 || h < 6)); };
  // The colour set a theme shows now: the one chosen for this half of the day, or its own.
  const setFor = (style, night, own) => { const c = own ? 'own' : p[night ? 'night' : 'day'], st = LOOKS.styles[STYLE.indexOf(style)]; return c === 'own' ? st[night ? 4 : 3] : c; };
  function apply() {
    const night = isNight(), set = setFor(p.style, night);
    Object.assign(html.dataset, { style: p.style, look: set, theme: LOOKS.dark.includes(set) ? 'dark' : 'light', letters: p.letters, size: p.size, move: p.move });
    const meta = document.querySelector('meta[name="theme-color"]'); if (meta) meta.content = getComputedStyle(html).getPropertyValue('--bg').trim() || '#0B7A70';
  }
  apply();
  // The opening: once a day, the door opens on the world. A tap or a key ends it; the app gets ready behind it meanwhile.
  const today = new Date().toDateString(), closeOpening = () => { delete html.dataset.open; };
  let seen = today; try { seen = localStorage.getItem('ll-opened'); } catch (e) {}
  if (seen !== today && p.move === 'full' && !less.matches && !navigator.webdriver) {
    try { localStorage.setItem('ll-opened', today); } catch (e) {}
    html.dataset.open = ''; setTimeout(closeOpening, 3000); addEventListener('pointerdown', closeOpening, { once: true, capture: true }); addEventListener('keydown', closeOpening, { once: true, capture: true });
  }
  let entering; const enter = () => { html.dataset.enter = ''; clearTimeout(entering); entering = setTimeout(() => { delete html.dataset.enter; }, 1500); };
  dark.addEventListener && dark.addEventListener('change', apply);
  setInterval(() => { if (p.mode === 'evening' && !document.hidden) apply(); }, 60000);
  return { p, apply, isNight, setFor, about: () => ({ next: LOOKS.styles[STYLE.indexOf(p.style)][5] }), family: id => (LOOKS.dark.includes(id) ? 'night' : 'day'), still: () => p.move === 'none' || less.matches, glide: () => (p.move === 'full' && !less.matches ? 'smooth' : 'auto'), enter, 
    save() { try { localStorage.setItem(LOOK_KEY, JSON.stringify(p)); } catch (e) {} apply(); } };
})();
