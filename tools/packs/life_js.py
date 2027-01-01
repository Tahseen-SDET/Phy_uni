"""Writes src/late/life.js: some drawings of life.py for the animations, so that both look the same. Run it after changing one of them."""
import json, os
from life import *
SHAPES = dict(slipper=slipper(0, 0), flatworm=flatworm(0, 0), hydra=hydra(0, 0), earthworm=earthworm(0, 0), sparrow=sparrow(0, 0), lizard=lizard(0, 0), moss=moss(0, 0), fern=fern(0, 0), pine=pine(0, 0), mustard=mustard(0, 0), spirogyra=spirogyra(0, 0))
r = lambda v: int(round(v)) if abs(v - round(v)) < .05 else round(v, 1)
rows = {n: [[[c for p in i['blob'] for c in (r(p[0]), r(-p[1]))], i.get('color', 0), i.get('edge', 0), r(i.get('w', 1)), 1 if i.get('open') else 0] for i in items] for n, items in SHAPES.items()}
out = os.path.join(os.path.dirname(__file__), '../../src/late/life.js')
open(out, 'w').write("// Written by tools/packs/life_js.py from the drawings in tools/packs/life.py: [points, fill, edge, width, open].\nimport { blob } from './bio.js';\nconst S = " + json.dumps(rows, separators=(',', ':')).replace('"', "'") + ";\n"
  "// Draws one of them at (x, y), k times as large, turned by rot degrees, looking left if flip.\n"
  "export function life(g, name, x, y, k = 1, rot = 0, flip = false) {\n  const a = rot * Math.PI / 180, c = Math.cos(a) * k, s = Math.sin(a) * k, f = flip ? -1 : 1;\n"
  "  for (const [P, fill, edge, w, open] of S[name]) { const q = []; for (let i = 0; i < P.length; i += 2) q.push([x + f * (P[i] * c - P[i + 1] * s), y + P[i] * s + P[i + 1] * c]); blob(g, q, fill || null, edge || null, Math.max(0.8, w * k), !!open); }\n}\n")
print({n: len(v) for n, v in rows.items()}, os.path.getsize(out))
