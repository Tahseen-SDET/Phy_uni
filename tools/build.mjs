// Build LampLite into one self-contained HTML file (dist/LampLite.html)
// and a hostable folder with offline support (dist/site/).
// Usage: node tools/build.mjs
import { fileURLToPath } from 'node:url';
import fs from 'node:fs';
import crypto from 'node:crypto';
import path from 'node:path';
import { build, transform } from 'esbuild';
import zlib from 'node:zlib';
import { themesCss, lookData } from './themes.mjs';
import { fontsCss, scaleText, shape, scoped } from './fonts.mjs';

const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const r = p => fs.readFileSync(path.join(ROOT, p), 'utf8');
const exists = p => fs.existsSync(path.join(ROOT, p));
const pkg = JSON.parse(r('package.json'));

// ---------- 1. Legacy data tables (content/legacy/*.json) as script constants ----------
const order = JSON.parse(r('content/legacy/_order.json'));
const legacyTables = order.map(n => [n, r(`content/legacy/${n}.json`).trim()]);
// The open weeks' revision pictures stand in the outlines of the years. Start-up doesn't need them, so they go with the later file.
const openPages = {};
for (const t of legacyTables.filter(([n]) => n === 'SCHOOL_YEARS' || n === 'SUBJECT_YEARS')) {
  const years = JSON.parse(t[1]);
  for (const y of years) for (const s of y.slots || []) if (s.figure) { openPages[`${y.id}:${s.week}`] = s.figure; delete s.figure; }
  t[1] = JSON.stringify(years);
}
const dataJs = legacyTables.map(([n, j]) => `const ${n}=${j};`).join('\n');
// Hosted site (plan P1): tables that only the template pages use (other years' classes, the textbook for weeks
// without a pack, the Animation Lab and the Atlas) are a separate file, fetched after start-up. Until it
// arrives they are empty, and those pages wait for it (main.js). Week packs, the home page and the year
// view never read them.
const TEMPLATE_TABLES = ['TOPIC_FOCUS', 'VISUAL_TEXT', 'LESSONS', 'DEEP_LIBRARY', 'ATLAS', 'EXTRA_EXAMPLES', 'TOPIC_EXAMPLE_BANK',
  'SCIENCE_GUIDE', 'VISUAL_META', 'EARLY_EXAMPLES', 'EARLY_TERMS', 'WEEK_VISUAL', 'CLASS_ANIMATION_GUIDE',
  'RESEARCH_ANIMATION_GUIDE', 'RESEARCH_LENSES', 'SIM_STEPS'];
for (const t of TEMPLATE_TABLES) if (!order.includes(t)) throw new Error('Unknown template table ' + t);
const dataJsSite = legacyTables.map(([n, j]) => TEMPLATE_TABLES.includes(n) ? `var ${n}=${j.startsWith('[') ? '[]' : '{}'};` : `const ${n}=${j};`).join('\n');
const templatesJson = JSON.stringify(Object.fromEntries(legacyTables.filter(([n]) => TEMPLATE_TABLES.includes(n)).map(([n, j]) => [n, JSON.parse(j)])));

// ---------- 2. Legacy code parts, in order ----------
const legacyParts = fs.readdirSync(path.join(ROOT, 'src/legacy'))
  .filter(f => /^\d\d-.*\.js$/.test(f) && f !== '99-boot.js').sort();
// Minified as one plain script: esbuild keeps the names of top-level functions and constants, which the v4 code calls.
const minified = async code => (await transform(code, { minify: true, target: 'es2019', charset: 'utf8', legalComments: 'none' })).code.trim();
const legacyJs = await minified(legacyParts.map(f => r('src/legacy/' + f)).join('\n'));
// The storyboard's drawings: only template pages use them, so the hosted site fetches them with the template tables.
const sketchesJs = await minified(r('src/legacy/sketches.js') + '\n' + r('src/legacy/templates.js'));
const bootJs = r('src/legacy/99-boot.js');

// ---------- 3. v4 content (week packs, graph, placement, labs, history) ----------
function readJsonDir(dir) {
  const out = {};
  if (!exists(dir)) return out;
  for (const f of fs.readdirSync(path.join(ROOT, dir)).sort()) {
    if (f.endsWith('.json')) out[f.replace(/\.json$/, '')] = JSON.parse(r(`${dir}/${f}`));
  }
  return out;
}
const slim = o => { if (!o) return null; const { note, ...rest } = o; return rest; };   // notes are for whoever edits the file
function collectContent() {
  const weeks = {};
  if (exists('content/weeks')) {
    for (const year of fs.readdirSync(path.join(ROOT, 'content/weeks')).sort()) {
      const packs = readJsonDir(`content/weeks/${year}`);
      for (const pack of Object.values(packs)) weeks[`${pack.year}:${pack.week}`] = pack;
    }
  }
  const one = p => (exists(p) ? JSON.parse(r(p)) : null);
  return {
    version: pkg.version,
    weeks,
    graph: one('content/graph.json'),
    placement: one('content/placement.json'),
    labs: one('content/labs.json'),
    historic: readJsonDir('content/historic'),
    research: one('content/research.json'),
    electives: one('content/electives.json'),
    boards: slim(one('content/boards.json')),
    syllabus: (s => s && { themes: s.themes, lessons: s.lessons })(one('content/syllabus.json')),
    // The other subjects' maps, by year.
    syllabi: Object.fromEntries(Object.entries(readJsonDir('content/years')).filter(([f]) => f.endsWith('-syllabus')).map(([, s]) => [s.year, { themes: s.themes, lessons: s.lessons }])),
    capstone: slim(one('content/capstone.json')),
    paths: Object.fromEntries(Object.entries(readJsonDir('content/years')).filter(([f]) => f.endsWith('-paths')).map(([, o]) => [o.year, { additional: o.additional, boards: o.boards }])),
    outlines: Object.fromEntries(Object.entries(readJsonDir('content/years')).filter(([f]) => f.endsWith('-units')).map(([, o]) => [o.year, { units: o.units, open: o.open }])),
    formulaTex: one('content/formula_tex.json'),
    config: one('content/config.json')
  };
}
const safeJson = v => JSON.stringify(v).replace(/<\/(script)/gi, '<\\/$1').replace(/<!--/g, '<\\!--');

// ---------- 4. KaTeX stylesheet (woff2 only) ----------
// Single file: fonts inlined. Hosted site (plan P2): fonts are separate, content-hashed files; a browser only
// downloads a font when maths on the page uses it, and the service worker keeps it for offline use.
const hash = data => crypto.createHash('sha256').update(data).digest('hex').slice(0, 10);
const siteAssets = {};            // served path -> Buffer or string
function katexCss(mode) {
  const dir = path.join(ROOT, 'node_modules/katex/dist');
  let css = fs.readFileSync(path.join(dir, 'katex.min.css'), 'utf8');
  // Drop rarely used families (calligraphic, fraktur, sans, script, typewriter) to keep the single file small.
  css = css.replace(/@font-face\{font-display:block;font-family:KaTeX_(Caligraphic|Fraktur|SansSerif|Script|Typewriter);[^}]*\}/g, '');
  return css.replace(/src:url\((fonts\/[^)]+\.woff2)\) format\("woff2"\)(,url\([^)]+\) format\("woff"\))?(,url\([^)]+\) format\("truetype"\))?/g, (_, f) => {
    const data = fs.readFileSync(path.join(dir, f));
    if (mode === 'inline') return `src:url(data:font/woff2;base64,${data.toString('base64')}) format("woff2")`;
    const name = `assets/${path.basename(f, '.woff2')}.${hash(data)}.woff2`;
    siteAssets[name] = data;
    return `src:url(${name}) format("woff2")`;
  });
}

// ---------- 5. Bundle the v4 app modules (minified) ----------
// Hosted site: KaTeX is left out of the bundle (src/app/core/katex-lazy.js stands in) and served as its own file.
const lazyKatex = { name: 'lazy-katex', setup(b) { b.onResolve({ filter: /^katex$/ }, () => ({ path: path.join(ROOT, 'src/app/core/katex-lazy.js') })); } };
async function appBundle(site) {
  const res = await build({
    entryPoints: [path.join(ROOT, 'src/app/main.js')], bundle: true, format: 'iife', write: false,
    target: ['es2019'], minify: true, legalComments: 'none', charset: 'utf8', plugins: site ? [lazyKatex] : []
  });
  return res.outputFiles[0].text;
}

// The later animations and the experiment tools: their own file on the hosted site, so they don't count towards start-up.
async function lateBundle() {
  const res = await build({ entryPoints: [path.join(ROOT, 'src/late/index.js')], bundle: true, format: 'iife', write: false, target: ['es2019'], minify: true, legalComments: 'none', charset: 'utf8' });
  return res.outputFiles[0].text;
}
const late = `window.PU_PAGES=${JSON.stringify(openPages).replace(/</g, '\\u003c')};` + await lateBundle();

// How the page looks (theme, colours, lettering) is set before anything is drawn, so the page never flashes in another look.
const lookJs = await minified(`const LOOKS=${JSON.stringify(lookData())};\n` + r('src/legacy/look.js'));
const head = r('src/legacy/head.html')
  .replace(/<title>[^<]*<\/title>/, `<title>LampLite: light up every why</title>`);
const body = r('src/legacy/body.html');
const themeFiles = fs.readdirSync(path.join(ROOT, 'src/themes')).filter(f => f.endsWith('.css')).sort();
const styles = scaleText(shape([r('src/legacy/legacy.css'), r('src/app/styles.css'), r('src/app/look.css')].join('\n')) + '\n' + scoped(themeFiles.map(f => r('src/themes/' + f).replace(/\/\*[^]*?\*\//g, '')).join('\n')));
const squeeze = async c => (await transform(c, { loader: 'css', minify: true, charset: 'utf8', legalComments: 'none', target: ['chrome100', 'safari15.4', 'firefox110'] })).code.trim();
const fontFile = mode => name => {
  const data = fs.readFileSync(path.join(ROOT, 'src/fonts', name + '.woff2'));
  if (mode === 'inline') return `data:font/woff2;base64,${data.toString('base64')}`;
  const to = `assets/${name}.${hash(data)}.woff2`;
  siteAssets[to] = data;
  return to;
};
const baseCss = mode => squeeze(fontsCss(fontFile(mode)) + themesCss() + styles);
const css = await baseCss('inline') + '\n' + katexCss('inline');
const app = await appBundle(false);
const content = collectContent();

// opts (hosted site): its own CSS, legacy data, app bundle, and the KaTeX file to load alongside the page.
function page(c, opts = {}) {
  return [
  head.trimEnd(),
  '<style>', opts.css || css, '</style>' + (opts.katex ? `<meta name="pu-katex" content="${opts.katex}">` : '') + (opts.late ? `<meta name="pu-late" content="${opts.late}">` : '') + `<script>${lookJs}</script>` + '</head><body>' + (opts.early || '') + body.trimEnd(),
  c ? `<script type="application/json" id="pu-content">${safeJson(c)}</script>` : '',
  '<script>', opts.dataJs || dataJs, legacyJs, opts.sketches ? '' : sketchesJs, '</script>',
  (opts.app || app) ? `<script>${opts.app || app}</script>` : '',
  late && !opts.late ? `<script>${late}</script>` : '',
  '<script>', bootJs, '</script>',
  '</body></html>'
  ].filter(Boolean).join('\n');
}
const html = page(content);

// Hosted site (plan 0.3): embed only a small index of the week packs; each year's packs are a separate
// file, loaded when first needed and then kept offline by the service worker. Names carry a content hash.
// Years with their own week order (content/years/<year>-order.json): their terms decide the week files.
const yearOrders = Object.fromEntries((fs.existsSync(path.join(ROOT, 'content/years')) ? fs.readdirSync(path.join(ROOT, 'content/years')) : [])
  .filter(f => f.endsWith('-order.json')).map(f => { const o = JSON.parse(r('content/years/' + f)); return [o.year, o]; }));
const partSizes = [];
async function siteContent() {
  if (!content) return { html, files: {} };
  const byYear = {};
  for (const p of Object.values(content.weeks)) (byYear[p.year] = byYear[p.year] || []).push(p);
  const files = {}, weekFiles = {};
  for (const [year, packs] of Object.entries(byYear)) {
    packs.sort((a, b) => a.week - b.week);
    const order = yearOrders[year];
    if (!order) {
      const json = JSON.stringify(packs);
      const name = `content/weeks-${year}.${hash(json)}.json`;
      files[name] = json; weekFiles[year] = name;
      continue;
    }
    // A year with its own order loads a term at a time (plan, stage 4b), plus files for the lessons off the main path (eight to a file).
    weekFiles[year] = [];
    const parts = [...order.terms.map((r, i) => ['t' + (i + 1), r[0], r[1]]), ['extra', 101, 199], ['more1', 201, 208], ['more2', 209, 216], ['more3', 217, 299]].filter(([, from, to]) => packs.some(p => p.week >= from && p.week <= to));
    // Biology's drawings make its lessons larger: a file over 150 KB is cut in two in the middle, by weeks.
    for (let i = 0; i < parts.length; i++) {
      const [label, from, to] = parts[i], own = packs.filter(p => p.week >= from && p.week <= to), json = JSON.stringify(own);
      if (own.length > 1 && zlib.gzipSync(json, { level: 6 }).length > 150 * 1024) {
        const last = own[Math.ceil(own.length / 2) - 1].week;
        parts.splice(i--, 1, [label + 'a', from, last], [label + 'b', last + 1, to]); continue;
      }
      const name = `content/weeks-${year}-${label}.${hash(json)}.json`;
      files[name] = json; weekFiles[year].push({ file: name, from, to });
      partSizes.push([name, zlib.gzipSync(json, { level: 6 }).length]);
    }
  }
  const weekIndex = Object.values(content.weeks).map(p => ({ id: p.id, year: p.year, week: p.week, title: p.title, ...(p.code ? { code: p.code } : {}), covers: p.covers || [], status: (p.review && p.review.status) || 'draft' }));
  const templatesFile = `content/templates.${hash(templatesJson)}.json`;
  files[templatesFile] = templatesJson;
  const katexJs = fs.readFileSync(path.join(ROOT, 'node_modules/katex/dist/katex.min.js'), 'utf8');
  const katexFile = `assets/katex.${hash(katexJs)}.js`;
  siteAssets[katexFile] = katexJs;
  const lateFile = `assets/late.${hash(late)}.js`;
  siteAssets[lateFile] = late;
  // Start downloading the learner's own year as soon as the page begins to arrive, not after the app has started.
  const sketchesFile = `assets/sketches.${hash(sketchesJs)}.js`;
  siteAssets[sketchesFile] = sketchesJs;
  const early = `<script>(function(){try{var F=${JSON.stringify(weekFiles)},P=JSON.parse(localStorage.getItem('pu-profiles-v1')||'null'),a=(P&&P.active)||'main',`
    + `s=JSON.parse(localStorage.getItem(a==='main'?'pu-academy-v2':'pu-academy-v2:'+a)||'{}'),f=s&&F[s.year];`
    + `if(f&&typeof f!=='string'){var w=+s.week||1,q=null;for(var i=0;i<f.length;i++)if(w>=f[i].from&&w<=f[i].to)q=f[i];f=q&&q.file}`
    + `if(f){window.__puEarly={year:s.year,file:f,res:fetch(f,{priority:'low'})};window.__puEarly.res.catch(function(){})}}catch(e){}})()</script>`;
  const opts = { css: await baseCss('files') + '\n' + katexCss('files'), dataJs: dataJsSite, app: await appBundle(true), katex: katexFile, late: lateFile, sketches: sketchesFile, early };
  return { html: page({ ...content, weeks: {}, weekIndex, weekFiles, templatesFile, sketchesFile }, opts), files };
}

fs.mkdirSync(path.join(ROOT, 'dist/site'), { recursive: true });
const outName = 'dist/LampLite.html';
fs.writeFileSync(path.join(ROOT, outName), html);
{
  const site = await siteContent();
  for (const d of ['content', 'assets']) {
    fs.rmSync(path.join(ROOT, 'dist/site', d), { recursive: true, force: true });
    fs.mkdirSync(path.join(ROOT, 'dist/site', d), { recursive: true });
  }
  for (const [name, json] of Object.entries(site.files)) fs.writeFileSync(path.join(ROOT, 'dist/site', name), json);
  for (const [name, data] of Object.entries(siteAssets)) fs.writeFileSync(path.join(ROOT, 'dist/site', name), data);
  fs.writeFileSync(path.join(ROOT, 'dist/site/index.html'), site.html);
  // Speed budgets (plans P1 and P6): what a phone must download and run before the app can start.
  const startJs = [...site.html.matchAll(/<script>([\s\S]*?)<\/script>/g)].reduce((n, m) => n + Buffer.byteLength(m[1]), 0);
  const pageGz = zlib.gzipSync(site.html, { level: 6 }).length;
  // 700 KB leaves room for new features (574 KB after the Phase 4 pilot); the time budgets in e2e/perf.py still guard real speed.
  const BUDGET = { startJs: 700 * 1024, pageGz: 400 * 1024 };
  console.log(`Site: index.html ${(Buffer.byteLength(site.html) / 1024).toFixed(0)} KB (${(pageGz / 1024).toFixed(0)} KB compressed; start-up JavaScript ${(startJs / 1024).toFixed(0)} KB) + ${Object.keys(site.files).length} content file(s) + ${Object.keys(siteAssets).length} asset(s)`);
  const over = [];
  if (startJs > BUDGET.startJs) over.push(`start-up JavaScript ${(startJs / 1024).toFixed(0)} KB is over the ${BUDGET.startJs / 1024} KB budget`);
  if (pageGz > BUDGET.pageGz) over.push(`the compressed page ${(pageGz / 1024).toFixed(0)} KB is over the ${BUDGET.pageGz / 1024} KB budget`);
  // Each term's week file: 150 KB compressed (plan, stage 4b), so the first download stays small as weeks deepen.
  for (const [name, gz] of partSizes) if (gz > 150 * 1024) over.push(`${name} is ${(gz / 1024).toFixed(0)} KB compressed, over the 150 KB a term's file may have`);
  console.log(`Later animations and tools (loaded after start-up): ${(Buffer.byteLength(late) / 1024).toFixed(0)} KB (${(zlib.gzipSync(late, { level: 6 }).length / 1024).toFixed(0)} KB compressed)`);
  if (partSizes.length) console.log('Term files (compressed): ' + partSizes.map(([n, gz]) => `${n.replace(/^content\/weeks-|\.[0-9a-f]+\.json$/g, '')} ${(gz / 1024).toFixed(0)} KB`).join(', '));
  if (over.length) { console.error('Speed budget: ' + over.join('; ')); process.exitCode = 1; }
  for (const f of fs.readdirSync(path.join(ROOT, 'public'))) {
    let data = fs.readFileSync(path.join(ROOT, 'public', f));
    if (f === 'sw.js') data = Buffer.from(String(data).replace('__VERSION__', pkg.version + '-' + Date.now().toString(36)));
    fs.writeFileSync(path.join(ROOT, 'dist/site', f), data);
  }
}
const kb = (Buffer.byteLength(html) / 1024).toFixed(0);
console.log(`Built ${outName} (${kb} KB)` + (content ? ` with ${Object.keys(content.weeks).length} week packs` : ''));
