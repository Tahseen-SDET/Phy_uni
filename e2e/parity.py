import pathlib
# Compare the rebuilt legacy app with the original v3.6 file: every view, four years, no console errors.
import sys, hashlib
from playwright.sync_api import sync_playwright
A, B = sys.argv[1], sys.argv[2]
VIEWS = ['home','year','class','book','lab','atlas','grades','catalog','resources','settings']
YEARS = ['nursery','g9','ug1','phd1']
def run(path, page):
    out = {}; errs = []
    page.on('pageerror', lambda e: errs.append(str(e)))
    page.goto(pathlib.Path(path).resolve().as_uri()); page.evaluate("localStorage.clear()")
    page.evaluate("localStorage.setItem('pu-academy-v2', JSON.stringify({year:'g9',week:3,day:2,start:'2026-12-07'}))")
    page.goto(pathlib.Path(path).resolve().as_uri()); page.wait_for_timeout(400)
    for y in YEARS:
        page.evaluate(f"setYear('{y}')")
        for v in VIEWS:
            page.evaluate(f"navigate('{v}')"); page.wait_for_timeout(60)
            txt = page.inner_text(f'#view-{v}')
            out[(y, v)] = hashlib.md5(txt.encode()).hexdigest()
    return out, errs
with sync_playwright() as p:
    b = p.chromium.launch()
    ra, ea = run(A, b.new_page()); rb, eb = run(B, b.new_page())
    diff = [k for k in ra if ra[k] != rb[k]]
    print('views compared:', len(ra), '| text differences:', diff or 'none')
    print('errors original:', ea[:3], '| errors rebuilt:', eb[:3])
    b.close()
    sys.exit(1 if diff or eb else 0)
