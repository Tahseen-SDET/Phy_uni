// One-time extraction of Physics Universe Academy v3.6 (single HTML) into a source project.
// Usage: node tools/extract.mjs tools/v3.6-original.html
import fs from 'node:fs';
const src = fs.readFileSync(process.argv[2], 'utf8');
const L = src.split('\n');
const line = n => L[n - 1];
// 1) Head (line 1-2) and CSS (lines 4..503 between <style> and </style>)
fs.writeFileSync('src/legacy/head.html', L.slice(0, 2).join('\n') + '\n');
fs.writeFileSync('src/legacy/legacy.css', L.slice(3, 503).join('\n') + '\n');
// 2) Body markup: line 504 after </style></head><body> ... up to end of line
const b = line(504);
const body = b.slice(b.indexOf('<body>') + 6);
fs.writeFileSync('src/legacy/body.html', body + '\n');
// 3) Data tables (lines 505-529): const NAME=<json>;
const order = [];
for (let n = 505; n <= 529; n++) {
  let s = line(n).replace(/^<script>/, '');
  const m = s.match(/^const ([A-Z_]+)=([\s\S]*);$/);
  if (!m) throw new Error('Unexpected data line ' + n);
  const value = JSON.parse(m[2]);
  order.push(m[1]);
  fs.writeFileSync(`content/legacy/${m[1]}.json`, JSON.stringify(value));
}
// 3b) The two Object.assign(TOPIC_FOCUS,...) lines merged in the same order
const tf = JSON.parse(fs.readFileSync('content/legacy/TOPIC_FOCUS.json', 'utf8'));
for (const n of [806, 807]) {
  const m = line(n).match(/^Object\.assign\(TOPIC_FOCUS,([\s\S]*)\);$/);
  if (!m) throw new Error('Unexpected TOPIC_FOCUS line ' + n);
  Object.assign(tf, JSON.parse(m[1]));
}
fs.writeFileSync('content/legacy/TOPIC_FOCUS.json', JSON.stringify(tf));
fs.writeFileSync('content/legacy/_order.json', JSON.stringify(order, null, 1));
// 4) Legacy code split into ordered parts (TOPIC_FOCUS assign lines removed)
const parts = [
  ['01-store.js', 530, 543], ['02-enhance.js', 544, 603], ['03-storyboard.js', 604, 726],
  ['04-app.js', 727, 1091], ['05-diagrams.js', 1092, 1756], ['06-theme.js', 1757, 1807],
  ['07-help.js', 1808, 1914], ['08-wiring.js', 1915, 1951], ['09-offline.js', 1952, 1953]
];
for (const [name, a, z] of parts) {
  const chunk = [];
  for (let n = a; n <= z; n++) if (n !== 806 && n !== 807) chunk.push(line(n));
  fs.writeFileSync('src/legacy/' + name, chunk.join('\n') + '\n');
}
if (line(1954) !== '</script>') throw new Error('Script end moved');
console.log('Extracted', order.length, 'data tables and', parts.length, 'code parts');
