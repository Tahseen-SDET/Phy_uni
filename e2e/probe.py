import pathlib
import sys, json
from playwright.sync_api import sync_playwright
path=sys.argv[1]
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':1300,'height':900})
    errs=[]; pg.on('pageerror',lambda e:errs.append(str(e))); pg.on('console',lambda m: errs.append('console:'+m.text) if m.type=='error' else None)
    pg.goto(pathlib.Path(path).resolve().as_uri()); pg.wait_for_timeout(800)
    print('first-run modal:', pg.locator('.pu-modal').count())
    pg.click('[data-pl-pick]'); pg.wait_for_timeout(200)
    pg.evaluate("setYear('g9'); jump(2,1,'class')"); pg.wait_for_timeout(300)
    print('day1 text:', pg.inner_text('#view-class')[:300].replace('\n',' | '))
    pg.screenshot(path='/home/claude/shots/d1.png', full_page=False)
    errs and print('ERRORS', errs[:5])
    b.close()
