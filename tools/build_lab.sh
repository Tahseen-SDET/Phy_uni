#!/usr/bin/env bash
# Builds the Python lab (JupyterLite with the Pyodide kernel) into dist/site/python for the hosted site.
# Needs Python with: pip install jupyterlite-core==0.8.8 jupyterlite-pyodide-kernel==0.8.8 jupyter-server
set -euo pipefail
cd "$(dirname "$0")/.."
rm -rf dist/site/python
jupyter lite build --lite-dir tools/jupyterlite --contents files --output-dir dist/site/python
find dist/site/python -name '*.map' -delete
# JupyterLite removes every service worker on the site the first time it runs (and after each update), which
# would switch off Pocket Uni's own offline support. Re-register Pocket Uni's worker once the lab has set up.
node -e '
const fs = require("fs");
for (const f of ["dist/site/python/lab/index.html", "dist/site/python/index.html"]) {
  if (!fs.existsSync(f)) continue;
  const tag = "<script>(function(){function r(){if(\"serviceWorker\" in navigator)navigator.serviceWorker.register(new URL(\"../sw.js\",new URL(\"./\",document.querySelector(\"script[data-pu-root]\").src)).href).catch(function(){})}addEventListener(\"load\",function(){setTimeout(r,4000);setTimeout(r,15000);setTimeout(r,40000)})})();</script>";
  let html = fs.readFileSync(f, "utf8");
  if (!html.includes("data-pu-root")) html = html.replace("</body>", `<script data-pu-root src="${f.includes("/lab/") ? "../" : "./"}pu-root.js"></script>${tag}</body>`);
  fs.writeFileSync(f, html);
}
fs.writeFileSync("dist/site/python/pu-root.js", "/* marks the Python lab folder, so the page can find Pocket Uni next to it */\n");
'

rm -f dist/site/python/rspack.config*.js dist/site/python/package.json
echo "Python lab built: $(du -sh dist/site/python | cut -f1)"
