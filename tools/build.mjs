// Build Pocket Uni into one self-contained HTML file (dist/Pocket_Uni.html)
// and a hostable folder with offline support (dist/site/).
// Usage: node tools/build.mjs [--no-app]   (--no-app builds the legacy v3.6 app only, for parity checks)
import { fileURLToPath } from 'node:url';
import fs from 'node:fs';
import crypto from 'node:crypto';
import path from 'node:path';
import { build } from 'esbuild';

const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const r = p => fs.readFileSync(path.join(ROOT, p), 'utf8');
const exists = p => fs.existsSync(path.join(ROOT, p));
const noApp = process.argv.includes('--no-app');
const pkg = JSON.parse(r('package.json'));

// ---------- 1. Legacy data tables (content/legacy/*.json) as script constants ----------
const order = JSON.parse(r('content/legacy/_order.json'));
const dataJs = order.map(n => `const ${n}=${r(`content/legacy/${n}.json`)};`).join('\n');

// ---------- 2. Legacy code parts, in order ----------
const legacyParts = fs.readdirSync(path.join(ROOT, 'src/legacy'))
  .filter(f => /^\d\d-.*\.js$/.test(f) && f !== '99-boot.js').sort();
const legacyJs = legacyParts.map(f => `/* ---- ${f} ---- */\n` + r('src/legacy/' + f)).join('\n');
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
    formulaTex: one('content/formula_tex.json'),
    config: one('content/config.json')
  };
}
const safeJson = v => JSON.stringify(v).replace(/<\/(script)/gi, '<\\/$1').replace(/<!--/g, '<\\!--');

// ---------- 4. KaTeX stylesheet with fonts inlined (woff2 only) ----------
function katexCss() {
  const dir = path.join(ROOT, 'node_modules/katex/dist');
  let css = fs.readFileSync(path.join(dir, 'katex.min.css'), 'utf8');
  // Drop rarely used families (calligraphic, fraktur, sans, script, typewriter) to keep the single file small.
  css = css.replace(/@font-face\{font-display:block;font-family:KaTeX_(Caligraphic|Fraktur|SansSerif|Script|Typewriter);[^}]*\}/g, '');
  css = css.replace(/src:url\((fonts\/[^)]+\.woff2)\) format\("woff2"\)(,url\([^)]+\) format\("woff"\))?(,url\([^)]+\) format\("truetype"\))?/g,
    (_, f) => `src:url(data:font/woff2;base64,${fs.readFileSync(path.join(dir, f)).toString('base64')}) format("woff2")`);
  return css;
}

// ---------- 5. Bundle the v4 app modules ----------
async function appBundle() {
  if (noApp || !exists('src/app/main.js')) return '';
  const res = await build({
    entryPoints: [path.join(ROOT, 'src/app/main.js')], bundle: true, format: 'iife', write: false,
    target: ['es2019'], minify: false, legalComments: 'none', charset: 'utf8'
  });
  return res.outputFiles[0].text;
}

const head = r('src/legacy/head.html')
  .replace(/<title>[^<]*<\/title>/, `<title>Pocket Uni · Physics Universe Academy v${pkg.version}</title>`);
const body = r('src/legacy/body.html');
const css = r('src/legacy/legacy.css') + (noApp ? '' : '\n' + (exists('src/app/styles.css') ? r('src/app/styles.css') : '') + '\n' + katexCss());
const app = await appBundle();
const content = noApp ? null : collectContent();

function page(c) {
  return [
  head.trimEnd(),
  '<style>', css, '</style></head><body>' + body.trimEnd(),
  c ? `<script type="application/json" id="pu-content">${safeJson(c)}</script>` : '',
  '<script>', dataJs, legacyJs, '</script>',
  app ? `<script>${app}</script>` : '',
  '<script>', bootJs, '</script>',
  '</body></html>'
  ].filter(Boolean).join('\n');
}
const html = page(content);

// Hosted site (plan 0.3): embed only a small index of the week packs; each year's packs are a separate
// file, loaded when first needed and then kept offline by the service worker. Names carry a content hash.
function siteContent() {
  if (!content) return { html, files: {} };
  const byYear = {};
  for (const p of Object.values(content.weeks)) (byYear[p.year] = byYear[p.year] || []).push(p);
  const files = {}, weekFiles = {};
  for (const [year, packs] of Object.entries(byYear)) {
    packs.sort((a, b) => a.week - b.week);
    const json = JSON.stringify(packs);
    const name = `content/weeks-${year}.${crypto.createHash('sha256').update(json).digest('hex').slice(0, 10)}.json`;
    files[name] = json; weekFiles[year] = name;
  }
  const weekIndex = Object.values(content.weeks).map(p => ({ id: p.id, year: p.year, week: p.week, title: p.title, covers: p.covers || [], status: (p.review && p.review.status) || 'draft' }));
  return { html: page({ ...content, weeks: {}, weekIndex, weekFiles }), files };
}

fs.mkdirSync(path.join(ROOT, 'dist/site'), { recursive: true });
const outName = noApp ? 'dist/legacy-parity.html' : 'dist/Pocket_Uni.html';
fs.writeFileSync(path.join(ROOT, outName), html);
if (!noApp) {
  const site = siteContent();
  fs.rmSync(path.join(ROOT, 'dist/site/content'), { recursive: true, force: true });
  fs.mkdirSync(path.join(ROOT, 'dist/site/content'), { recursive: true });
  for (const [name, json] of Object.entries(site.files)) fs.writeFileSync(path.join(ROOT, 'dist/site', name), json);
  fs.writeFileSync(path.join(ROOT, 'dist/site/index.html'), site.html);
  console.log(`Site: index.html ${(Buffer.byteLength(site.html) / 1024).toFixed(0)} KB + ${Object.keys(site.files).length} year file(s)`);
  for (const f of fs.readdirSync(path.join(ROOT, 'public'))) {
    let data = fs.readFileSync(path.join(ROOT, 'public', f));
    if (f === 'sw.js') data = Buffer.from(String(data).replace('__VERSION__', pkg.version + '-' + Date.now().toString(36)));
    fs.writeFileSync(path.join(ROOT, 'dist/site', f), data);
  }
}
const kb = (Buffer.byteLength(html) / 1024).toFixed(0);
console.log(`Built ${outName} (${kb} KB)` + (content ? ` with ${Object.keys(content.weeks).length} week packs` : ''));
