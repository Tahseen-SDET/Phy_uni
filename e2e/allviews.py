import pathlib
# Every view in every one of the 22 years renders without a page error.
import sys, os
from playwright.sync_api import sync_playwright
path = os.path.abspath(sys.argv[1])
VIEWS = ['home','year','class','book','lab','atlas','grades','catalog','resources','settings','exams','labs','studio','transcript']
with sync_playwright() as pw:
    b = pw.chromium.launch(); pg = b.new_page(viewport={'width': 1280, 'height': 900})
    errs = []; pg.on('pageerror', lambda e: errs.append(str(e)))
    pg.goto(pathlib.Path(path).resolve().as_uri()); pg.wait_for_timeout(600)
    if pg.locator('[data-pl-close]').count(): pg.click('[data-pl-close]')
    years = pg.evaluate("SCHOOL_YEARS.map(y=>y.id)"); empty = []
    for y in years:
        pg.evaluate(f"setYear('{y}')")
        for w in (1, 20, 36):
            for v in VIEWS:
                pg.evaluate(f"state.week={w}; state.day={1 + w % 5}; navigate('{v}')")
                if len(pg.inner_text(f'#view-{v}').strip()) < 40: empty.append((y, w, v))
    for bt in ['read','listen','animate','examples','study','present']:
        pg.evaluate(f"setYear('g9'); state.week=7; state.bookTab='{bt}'; navigate('book')")
    print(f'{len(years)} years × 3 weeks × {len(VIEWS)} views rendered; empty views: {empty[:5]}; page errors: {errs[:3]}')
    b.close(); sys.exit(1 if errs or empty else 0)
