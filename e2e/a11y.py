# Accessibility check (plans P5 and P6): axe-core on the main views and every step of a Grade 9 class day,
# in the light and dark themes, so contrast, headings, labels and button names can't quietly get worse.
# Usage: python3 e2e/a11y.py dist/Pocket_Uni.html
import sys, pathlib, json
from playwright.sync_api import sync_playwright

APP = pathlib.Path(sys.argv[1]).resolve().as_uri()
AXE = pathlib.Path(__file__).resolve().parent.parent / 'node_modules/axe-core/axe.min.js'
# Every axe rule for WCAG 2.0/2.1 levels A and AA; these screens pass all of them today.
TAGS = ['wcag2a', 'wcag2aa', 'wcag21a', 'wcag21aa']
VIEWS = [
    ('home', "state.view='home'; draw()"), ('year', "state.view='year'; draw()"),
    ('day 1', "jump(9,1,'class')"), ('day 2', "jump(9,2,'class')"), ('day 3', "jump(9,3,'class')"),
    ('day 4', "jump(9,4,'class')"), ('day 5', "jump(9,5,'class')"),
    ('chapter', "jump(9,1,'book')"), ('audio', "state.bookTab='listen'; draw()"), ('animation', "state.bookTab='animate'; draw()"),
    ('examples', "state.bookTab='examples'; draw()"), ('study', "state.bookTab='study'; draw()"), ('slides', "state.bookTab='present'; draw()"),
    ('report card', "state.view='grades'; draw()"), ('settings', "state.view='settings'; draw()"),
]
RUN = """async (tags) => {
  const r = await axe.run(document, { runOnly: { type: 'tag', values: tags } });
  return r.violations.map(v => ({ id: v.id, n: v.nodes.length, ex: v.nodes.slice(0, 2).map(n => n.target.join(' ').slice(0, 80)) }));
}"""
fails = []
with sync_playwright() as pw:
    b = pw.chromium.launch(); pg = b.new_page(viewport={'width': 1280, 'height': 900})
    errs = []; pg.on('pageerror', lambda e: errs.append(str(e)))
    pg.goto(APP); pg.wait_for_timeout(1200)
    if pg.locator('[data-pl-close]').count(): pg.click('[data-pl-close]')
    pg.evaluate("setYear('g9')"); pg.add_script_tag(path=str(AXE))
    for theme in ('light', 'dark'):
        for name, js in VIEWS:
            pg.evaluate(js); pg.wait_for_timeout(500)
            pg.evaluate(f"document.documentElement.dataset.theme='{theme}'"); pg.mouse.move(2, 2); pg.wait_for_timeout(250)
            for v in pg.evaluate(RUN, TAGS):
                fails.append(f"  [{theme}] {name}: {v['id']} ×{v['n']} {v['ex']}")
    b.close()
for f in fails: print('FAIL' + f)
print(f"{len(VIEWS)} screens × 2 themes checked against WCAG 2.1 A and AA (axe): {len(fails)} violations; page errors: {errs[:2]}")
sys.exit(1 if fails or errs else 0)
