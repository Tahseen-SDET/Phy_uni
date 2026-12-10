#!/usr/bin/env bash
# Builds the Python lab (JupyterLite with the Pyodide kernel) into dist/site/python for the hosted site.
# Needs Python with: pip install jupyterlite-core==0.8.8 jupyterlite-pyodide-kernel==0.8.8 jupyter-server
set -euo pipefail
cd "$(dirname "$0")/.."
rm -rf dist/site/python .jupyterlite.doit.db
jupyter lite build --lite-dir tools/jupyterlite --contents files --output-dir dist/site/python
find dist/site/python -name '*.map' -delete
# JupyterLite removes every service worker on the site the first time it runs (and after each update), which
# would switch off Pocket Uni's own offline support. Re-register Pocket Uni's worker once the lab has set up.
# Also fetch the lab's own files again once its worker is running, so they are kept for offline use
# (the first page load happens before that worker exists).
node -e '
const fs = require("fs");
for (const f of ["dist/site/python/lab/index.html", "dist/site/python/index.html"]) {
  if (!fs.existsSync(f)) continue;
  const tag = "<script>(function(){function r(){if(\"serviceWorker\" in navigator)navigator.serviceWorker.register(new URL(\"../sw.js\",new URL(\"./\",document.querySelector(\"script[data-pu-root]\").src)).href).catch(function(){})}function w(){if(!navigator.serviceWorker||!navigator.serviceWorker.controller)return;var u=[location.href].concat(performance.getEntriesByType(\"resource\").map(function(e){return e.name}));u.forEach(function(x){if(/^https?:/.test(x))fetch(x).catch(function(){})})}addEventListener(\"load\",function(){setTimeout(r,4000);setTimeout(r,15000);setTimeout(r,40000);setTimeout(w,12000);setTimeout(w,45000)})})();</script>";
  let html = fs.readFileSync(f, "utf8");
  if (!html.includes("data-pu-root")) html = html.replace("</body>", `<script data-pu-root src="${f.includes("/lab/") ? "../" : "./"}pu-root.js"></script>${tag}</body>`);
  fs.writeFileSync(f, html);
}
fs.writeFileSync("dist/site/python/pu-root.js", "/* marks the Python lab folder, so the page can find Pocket Uni next to it */\n");
'

rm -f dist/site/python/rspack.config*.js dist/site/python/package.json
rm -f .jupyterlite.doit.db
# JupyterLite's offline worker skips every /api/ request, but in JupyterLite the translation and file-list
# "API" answers are plain files it needs to start. Let the worker keep those (GET only) for offline use.
node -e '
const fs = require("fs");
const from = "t.pathname.includes(\"/api/\")}";
const to = "(t.pathname.includes(\"/api/\")&&!/\\/api\\/(translations|contents\\/all\\.json|settings|licenses)/.test(t.pathname))}";
let n = 0;
for (const f of ["dist/site/python/service-worker.js", "dist/site/python/build/service-worker.js"]) {
  if (!fs.existsSync(f)) continue;
  const js = fs.readFileSync(f, "utf8");
  if (js.includes(from)) { fs.writeFileSync(f, js.replace(from, to)); n++; }
}
if (!n) { console.error("Could not patch the JupyterLite service worker (did its version change?)"); process.exit(1); }
'
# JupyterLite also unregisters every service worker on the site each time it starts. Limit that to its own
# folder, so Pocket Uni's offline worker survives a visit to the lab (even an offline one).
node -e '
const fs = require("fs"), path = require("path");
// It also treats whatever worker controls the page as its own; only one in its folder counts.
const patches = [
  ["await Promise.all(e.map(e=>e.unregister()))", "await Promise.all(e.filter(e=>/\\/python\\/$/.test(new URL(e.scope).pathname)).map(e=>e.unregister()))"],
  ["if(t.controller){let e=t.controller.scriptURL;", "if(t.controller&&/\\/python\\/service-worker\\.js/.test(t.controller.scriptURL)){let e=t.controller.scriptURL;"],
  // It believes it was updated on every load; offline, re-registering cannot work, so keep the worker.
  ["if(s&&s!==b||!s){console.info(\"New version, unregistering", "if(navigator.onLine&&(s&&s!==b||!s)){console.info(\"New version, unregistering"]
];
const dir = "dist/site/python/build";
for (const [from, to] of patches) {
  const hits = fs.readdirSync(dir).filter(f => f.endsWith(".js")).filter(f => fs.readFileSync(path.join(dir, f), "utf8").includes(from));
  if (hits.length !== 1) { console.error("Expected one JupyterLite file to patch, found " + hits.length + " for: " + from); process.exit(1); }
  const f = path.join(dir, hits[0]);
  fs.writeFileSync(f, fs.readFileSync(f, "utf8").replace(from, to));
}
'
grep -q '"enableServiceWorkerCache": true' dist/site/python/jupyter-lite.json || { echo "Python lab offline cache is not switched on"; exit 1; }
echo "Python lab built: $(du -sh dist/site/python | cut -f1)"
