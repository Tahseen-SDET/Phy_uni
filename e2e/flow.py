import pathlib
# End-to-end flow through a Grade 9 week pack and every v4 view.
import sys
from playwright.sync_api import sync_playwright
path=sys.argv[1]; shots=sys.argv[2] if len(sys.argv)>2 else None
def shot(pg,name):
    if shots: pg.screenshot(path=f'{shots}/{name}.png', full_page=False)
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':1300,'height':950})
    errs=[]; pg.on('pageerror',lambda e:errs.append(str(e))); pg.on('console',lambda m: errs.append('console:'+m.text) if m.type=='error' else None)
    pg.goto(pathlib.Path(path).resolve().as_uri()); pg.wait_for_timeout(700)
    pg.click('[data-pl-pick]')
    pg.evaluate("setYear('g9'); jump(4,1,'class')"); pg.wait_for_timeout(300)
    # Day 1: hook
    pg.fill('#puHookText','I think twice as far because it goes twice as fast'); pg.click('[data-pu-hook]'); pg.wait_for_timeout(200)
    assert pg.locator('text=What physics says').count()==1, 'hook reveal missing'
    pg.click('[data-pu-vote$=":agree"] >> nth=0'); pg.wait_for_timeout(100)
    # problem p1 choice: pick option 0 (correct), check sure
    card=pg.locator('[data-pu-prob="practice:g9-w02-p1"]')
    card.locator('[data-pu-opt="1"]').click(); pg.locator('[data-pu-prob="practice:g9-w02-p1"] [data-pu-check="sure"]').click(); pg.wait_for_timeout(100)
    print('p1 wrong feedback:', pg.locator('[data-pu-prob="practice:g9-w02-p1"] .pu-feedback').inner_text()[:120])
    pg.locator('[data-pu-prob="practice:g9-w02-p1"] [data-pu-opt="0"]').click(); pg.locator('[data-pu-prob="practice:g9-w02-p1"] [data-pu-check="unsure"]').click(); pg.wait_for_timeout(100)
    print('p1 right feedback:', pg.locator('[data-pu-prob="practice:g9-w02-p1"] .pu-feedback').inner_text()[:80])
    shot(pg,'d1')
    # Day 1 also has numeric p2
    sel='[data-pu-prob="practice:g9-w02-p2"]'
    pg.fill(sel+' .pu-num','14'); pg.click(sel+' [data-pu-check="sure"]'); pg.wait_for_timeout(80)
    print('p2 no unit:', pg.locator(sel+' .pu-feedback').inner_text())
    print('hint button:', pg.locator(sel+' [data-pu-hint]').inner_text())
    pg.click(sel+' [data-pu-hint]'); pg.wait_for_timeout(80)
    print('hints shown:', pg.locator(sel+' .pu-hints li').count())
    pg.fill(sel+' .pu-num','50.4 km/h'); pg.click(sel+' [data-pu-check="sure"]'); pg.wait_for_timeout(80)
    print('p2 km/h:', pg.locator(sel+' .pu-feedback').inner_text())
    assert pg.locator(sel+'.is-solved').count()==1, 'an answer in km/h is accepted for m/s'
    pg.evaluate("jump(4,2,'class')"); pg.wait_for_timeout(200)
    sel3='[data-pu-prob="practice:g9-w02-p8"]'
    pg.fill(sel3+' .pu-num','200 m/s'); pg.click(sel3+' [data-pu-check="guess"]'); pg.wait_for_timeout(80)
    print('p3 x10:', pg.locator(sel3+' .pu-feedback').inner_text())
    pg.click('[data-pu-step="g9-w02:0"]'); pg.wait_for_timeout(100)
    shot(pg,'d2')
    # Day 3: prediction lock
    pg.evaluate("jump(4,3,'class')"); pg.wait_for_timeout(500)
    print('sliders disabled before predict:', pg.evaluate("[...document.querySelectorAll('#view-class .sim-shell [data-param]')].map(i=>i.disabled)"))
    pg.click('[data-pu-pchoice="up"]'); pg.click('[data-pu-plock]'); pg.wait_for_timeout(100)
    print('sliders after lock:', pg.evaluate("[...document.querySelectorAll('#view-class .sim-shell [data-param]')].map(i=>i.disabled)"))
    pg.evaluate("""(()=>{const i=document.querySelector('#view-class [data-param="push"]');i.value=10;i.dispatchEvent(new Event('input',{bubbles:true}))})()""")
    pg.click('[data-pu-pcheck]'); pg.wait_for_timeout(100)
    print('prediction result:', pg.locator('.pu-predict').inner_text()[:220].replace('\n',' '))
    shot(pg,'d3')
    # Day 4: notebook
    pg.evaluate("jump(4,4,'class')"); pg.wait_for_timeout(200)
    pg.click('[data-pu-judge="g9-w02:a"]'); pg.wait_for_timeout(100)
    pg.click('[data-pu-notebook]'); pg.wait_for_timeout(200)
    vals=[(0.5,0.12),(1.0,0.5),(1.5,1.1),(2.0,2.0),(2.5,3.1)]
    for i,(t,s) in enumerate(vals):
        pg.fill(f'[data-nb-cell="{i}:0"]',str(t)); pg.fill(f'[data-nb-cell="{i}:1"]',str(s))
    pg.wait_for_timeout(150)
    print('fit:', pg.locator('#nbFit').inner_text()[:200].replace('\n',' '))
    shot(pg,'notebook')
    # Day 5: exit check all correct
    pg.evaluate("jump(4,5,'class')"); pg.wait_for_timeout(200)
    pg.click('[data-pu-prob="exit:g9-w02-e1"] [data-pu-opt="0"]'); pg.click('[data-pu-prob="exit:g9-w02-e1"] [data-pu-check="sure"]')
    pg.fill('[data-pu-prob="exit:g9-w02-e2"] .pu-num','48 m'); pg.click('[data-pu-prob="exit:g9-w02-e2"] [data-pu-check="sure"]')
    pg.fill('[data-pu-prob="exit:g9-w02-e3"] .pu-num','20.6 m/s'); pg.click('[data-pu-prob="exit:g9-w02-e3"] [data-pu-check="sure"]')
    pg.fill('[data-pu-prob="exit:g9-w02-e4"] .pu-num','30 m'); pg.click('[data-pu-prob="exit:g9-w02-e4"] [data-pu-check="sure"]')
    pg.click('[data-pu-prob="exit:g9-w02-e5"] [data-pu-opt="0"]'); pg.click('[data-pu-prob="exit:g9-w02-e5"] [data-pu-check="sure"]')
    pg.wait_for_timeout(1300)
    print('exit status:', pg.locator('.pu-status').inner_text().replace('\n',' '))
    # J1: the class completes only when its work is done: recall, exit check, puzzle and reflection
    pg.fill('#puRecallText', 'Velocity changes steadily when acceleration is constant'); pg.click('[data-pu-recall]'); pg.wait_for_timeout(200)
    pg.fill('#puPuzzleText', 'I would draw a velocity-time graph and find the area under it.'); pg.click('[data-pu-puzzle]'); pg.wait_for_timeout(200)
    pg.fill('#puReflect', 'I am least sure about choosing the right equation of motion.'); pg.click('[data-pu-reflect]'); pg.wait_for_timeout(200)
    pg.click('#puFinish [data-mark]'); pg.wait_for_timeout(200)
    print('day5 done:', pg.evaluate("state.done[key()]"))
    assert pg.evaluate("state.done[key()]") is True, 'four of five exit questions right passes the exit check and the day completes'
    shot(pg,'d5')
    for v in ['grades','exams','labs','studio','transcript','atlas','settings','home','catalog','lab','book']:
        pg.evaluate(f"navigate('{v}')"); pg.wait_for_timeout(250); shot(pg,'v-'+v)
        print(v, '→', pg.inner_text(f'#view-{v}')[:110].replace('\n',' | '))
    pg.wait_for_timeout(400)
    print('stored attempts:', pg.evaluate("PU.store.get().attempts.length"), 'reviewQ:', pg.evaluate("Object.keys(PU.store.get().reviewQueue).length"))
    print('ERRORS:', errs[:8])
    assert not errs, errs[:8]
    b.close()
