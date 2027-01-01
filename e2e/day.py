# Phase 2 "one clean day": a Grade 9 class day is built from the week pack only, in four steps
# (Hook, Learn, Practise, Reflect), with one prediction, one Save, and "Mark class complete" only when the work is done.
# Usage: python3 e2e/day.py dist/LampLite.html
import pathlib, sys, json
from g9order import NEW, PACKED, UNWRITTEN, CODE   # Grade 9's week order (stage 4b)
from playwright.sync_api import sync_playwright

APP = pathlib.Path(sys.argv[1]).resolve().as_uri()
failures = []
def check(ok, msg):
    print(('PASS ' if ok else 'FAIL ') + msg)
    if not ok: failures.append(msg)

TEMPLATE = ['Tell me your thinking', 'GUIDED TEACHER', 'CHAPTER STORYBOARD', 'Next idea', 'Next guiding question', 'Compare my reasoning']
SENTENCE = 'Vectors need a size and a direction, so opposite forces subtract.'

with sync_playwright() as pw:
    b = pw.chromium.launch()
    pg = b.new_page(viewport={'width': 1300, 'height': 950})
    errs = []; pg.on('pageerror', lambda e: errs.append(str(e)))
    pg.goto(APP); pg.wait_for_timeout(1200)
    if pg.locator('[data-pl-close]').count(): pg.click('[data-pl-close]')

    # ---- every day of every Grade 9 week: no template blocks, four steps, no early "complete" button ----
    bad = []
    for w in PACKED:
        for d in range(1, 6):
            pg.evaluate(f"setYear('g9'); jump({w},{d},'class')")
            r = pg.evaluate("""(()=>{const v=document.getElementById('view-class');return {text:v.innerText, steps:v.querySelectorAll('.pu-daybar .pu-step').length, stages:v.querySelectorAll('details.pu-stage').length, mark:v.querySelectorAll('[data-mark]').length, story:!!v.querySelector('.weekly-animation,#weeklyCanvas,#labSlider,.teaching-story,.sim-explanation,#classNote'), predict:v.querySelectorAll('.pu-predict').length, saves:[...v.querySelectorAll('button')].filter(x=>/^\\W*save\\b/i.test(x.innerText.trim())).length}})()""")
            probs = [t for t in TEMPLATE if t in r['text']]
            if probs or r['steps'] != 4 or r['stages'] != 4 or r['mark'] or r['story'] or r['saves'] != 1 or r['predict'] != (1 if d == 3 else 0):
                bad.append((w, d, probs, r['steps'], r['stages'], r['mark'], r['story'], r['saves'], r['predict']))
    check(not bad, f'all {5 * len(PACKED)} Grade 9 days with a pack: four steps, one Save, one prediction on Day 3, no template text or storyboard, no early complete button {bad[:3]}')
    # ---- weeks still being written, and open weeks: their own short page, never a template lesson ----
    slot_bad = []
    for w in UNWRITTEN:
        pg.evaluate(f"setYear('g9'); jump({w},1,'class')")
        r = pg.evaluate("(()=>{const v=document.getElementById('view-class');return {slot:!!v.querySelector('.pu-slot-page'), bar:!!v.querySelector('.pu-daybar'), banner:!!v.querySelector('.pu-preview-banner'), quick:!!v.querySelector('#quickCheck')}})()")
        if not r['slot'] or r['bar'] or r['banner'] or r['quick']: slot_bad.append((w, r))
    check(not slot_bad, f'the {len(UNWRITTEN)} weeks still being written or open have their own page and no template lesson {slot_bad[:2]}')

    # ---- Day 1, week 1: work through the four steps ----
    pg.evaluate("setYear('g9'); jump(3,1,'class')"); pg.wait_for_timeout(300)
    pg.fill('#puHookText', 'I think about seven kilometres away'); pg.click('[data-pu-hook]'); pg.wait_for_timeout(200)
    check('✓' in pg.inner_text('.pu-daybar .pu-step >> nth=0'), 'locking in the first idea ticks the Hook step')
    check(pg.evaluate("document.getElementById('puStage-hook').open"), 'a step just finished stays open, so its reveal can be read')
    vote = pg.locator('[data-pu-vote$=":disagree"] >> nth=0'); vote.scroll_into_view_if_needed()
    y0 = vote.bounding_box()['y']
    vote.click(); pg.wait_for_timeout(200)
    check(not pg.evaluate("document.getElementById('puStage-hook').open"), 'starting the next step folds the finished one')
    y1 = pg.locator('.pu-claim >> nth=0').bounding_box()['y']
    check(abs(y1 - y0) < 140, f'folding does not make the page jump away from what the learner is doing ({y0:.0f} → {y1:.0f})')
    for i in range(2): pg.click('[data-pu-vote$=":disagree"] >> nth=0'); pg.wait_for_timeout(120)
    check('✓' in pg.inner_text('.pu-daybar .pu-step >> nth=1'), 'voting on the three claims ticks the Learn step')
    pg.click('#puStage-hook > summary'); pg.wait_for_timeout(100)
    pg.click('[data-pu-prob] .pu-num >> nth=0') if pg.locator('#puStage-practise .pu-num').count() else pg.click('#puStage-practise [data-pu-opt="0"] >> nth=0')
    pg.wait_for_timeout(150)
    check(pg.evaluate("document.getElementById('puStage-hook').open") and not pg.evaluate("document.getElementById('puStage-learn').open"), 'a step the learner reopened stays open; the other finished step folds')
    # answer every practice problem of the day (right or wrong both count as attempts), without a page redraw
    pg.evaluate("document.getElementById('puStage-practise').dataset.marker='same'")
    pg.evaluate("""(()=>{for(const c of document.querySelectorAll('#puStage-practise [data-pu-prob]')){const iid=c.dataset.puProb,i=PU.problems.instance(iid),p=i.problem,o=p.origin||[0,0];
      if(p.type==='choice'){c.querySelector('[data-pu-opt="0"]').click();}
      else if(p.type==='numeric'||p.type==='estimate'){const n=c.querySelector('.pu-num');n.value='1 '+(p.answer.unit||'');n.dispatchEvent(new Event('input',{bubbles:true}));}
      else if(p.type==='vector'){i.vec=[o[0]+1,o[1]+1];}
      else if(p.type==='order'){i.order=p.items.map((_,j)=>j);}
      else if(p.type==='spot'){c.querySelector('[data-pu-line="0"]').click();}
      else if(p.type==='sketch'){c.querySelector('[data-pu-shape]').click();}
      else if(p.type==='equation'){if(p.ask==='balance')i.eq={n:[...p.answer],touched:true,count:false};else i.text=p.formula||p.left.map((f,k)=>p.answer[k]+f).join(' + ')+' -> '+p.right.map((f,k)=>p.answer[p.left.length+k]+f).join(' + ');}
      else if(p.type==='shells'){i.shells=[...PU.problems.shells(p)];}
      else if(p.type==='dots'){i.dots=PU.problems.dots(p);}
      else if(p.type==='label'){i.labels=PU.problems.labels(p);}
      else if(p.type==='ray'){i.ray={...PU.problems.ray(p),moved:[0,1,'img']};}
      const b=document.querySelector(`[data-pu-prob="${CSS.escape(iid)}"] [data-pu-check="unsure"]`); if(b) b.click();}})()""")
    pg.wait_for_timeout(300)
    check('✓' in pg.inner_text('.pu-daybar .pu-step >> nth=2') and pg.evaluate("document.getElementById('puStage-practise').dataset.marker") == 'same', 'trying every practice problem of the day ticks Practise without redrawing the page')
    check(pg.locator('#puFinish [data-mark]').count() == 0 and 'reflection' in pg.inner_text('#puFinish'), 'before the reflection, the finish box lists what is left instead of a complete button')
    # a stale complete button is refused until the work is done (J1)
    pg.evaluate("""(()=>{const x=document.createElement('button');x.dataset.mark=key();x.id='fakeMark';document.getElementById('view-class').appendChild(x)})()""")
    pg.click('#fakeMark'); pg.wait_for_timeout(150)
    check(pg.evaluate("!state.done[key()]"), 'marking complete is refused while the reflection is missing')
    pg.fill('#puReflect', 'too short'); pg.click('[data-pu-reflect]'); pg.wait_for_timeout(150)
    check(pg.evaluate("!state.notes[key()]"), 'a reflection under six words is not saved')
    pg.fill('#puReflect', SENTENCE); pg.click('[data-pu-reflect]'); pg.wait_for_timeout(200)
    check(pg.evaluate("state.notes[key()]") == SENTENCE, 'the reflection is the day\'s one Save and is stored as the day\'s note')
    check(pg.locator('#puFinish [data-mark]').count() == 1 and 'All four steps are done' in pg.inner_text('#puFinish'), '"Mark class complete" appears once all four steps are done')
    pg.click('#puFinish [data-mark]'); pg.wait_for_timeout(250)
    check(pg.evaluate("state.done[key()]") is True and 'Class complete' in pg.inner_text('#puFinish'), 'the class is marked complete')
    pg.evaluate("jump(3,2,'class')"); pg.wait_for_timeout(150); pg.evaluate("jump(3,1,'class')"); pg.wait_for_timeout(250)
    check(pg.evaluate("[...document.querySelectorAll('details.pu-stage')].every(d=>!d.open)"), 'coming back to a finished day, its steps are folded away')
    pg.click('.pu-daybar [data-pu-goto="learn"]'); pg.wait_for_timeout(300)
    check(pg.evaluate("document.getElementById('puStage-learn').open"), 'the step bar opens a folded step')

    # ---- Day 3, week 1: one prediction card, week-specific question and values ----
    pg.evaluate("jump(3,3,'class')"); pg.wait_for_timeout(500)
    q = pg.inner_text('.pu-predict .question')
    check('Starting velocity' in q and '3 m/s' in q and 'distance the cart travels' in q, f'C1 asks its own question: {q}')
    check(pg.evaluate("document.querySelector('#view-class [data-param=\"u\"]').value") == '3', 'the velocity slider starts at the value the question names')
    check(pg.evaluate("[...document.querySelectorAll('#view-class [data-param]')].map(i=>i.dataset.param).join()") == 'u' and pg.evaluate("param('graphs','a')") == 0, 'C1 shows only the slider it needs and starts the cart at a steady velocity')
    check(pg.evaluate("[...document.querySelectorAll('#view-class .sim-shell [data-param]')].every(i=>i.disabled)"), 'the sliders are locked until a prediction is made')
    check('What the physics says' not in pg.inner_text('#view-class'), 'the explanation is not shown before the test')
    check('make your prediction' in pg.evaluate("PU.simCaption()"), 'before the prediction is locked in, the caption does not give the answer away')
    pg.click('[data-pu-pchoice="same"]'); pg.click('[data-pu-plock]'); pg.wait_for_timeout(250)
    check('✓' in pg.inner_text('.pu-daybar .pu-step >> nth=0'), 'locking in the prediction ticks the Hook step')
    check(pg.locator('#puStage-learn .pu-predict').count() == 1 and 'You predicted the distance the cart travels in the 4 s would stay the same' in pg.inner_text('#puStage-hook'), 'once locked, the card moves beside the model and the Hook keeps a summary')
    check(pg.evaluate("PU.simCaption()") == pg.evaluate("PU.currentPack().prediction.caption"), 'the animation draws the week\'s own caption')
    pg.evaluate("""(()=>{const i=document.querySelector('#view-class [data-param="u"]');i.value=-3;i.dispatchEvent(new Event('input',{bubbles:true}))})()"""); pg.wait_for_timeout(250)
    check('Distance the cart travels in the 4 s: 12 m' in pg.inner_text('#simReadout'), f'the reading under the model shows the quantity in the question: {pg.inner_text("#simReadout")}')
    pg.click('[data-pu-pcheck]'); pg.wait_for_timeout(200)
    res = pg.inner_text('.pu-predict')
    pg.click('#view-class [data-animation="reset"]'); pg.wait_for_timeout(200)
    check(pg.evaluate("[param('graphs','u'),param('graphs','a')].join()") == '3,0', 'Reset values goes back to the week\'s own starting values')
    check('from 3 m/s to -3 m/s' in res.replace('−', '-') and 'went from 12 to 12' in res and 'stayed the same' in res and 'What the physics says' in res, 'the result compares the prediction with the model and then shows the explanation')
    check('✓' in pg.inner_text('.pu-daybar .pu-step >> nth=1'), 'testing the prediction ticks the Learn step')

    # A saved prediction is quoted only under the question it answered, not under a week's newer one.
    pg.evaluate("PU.store.update(d=>d.predictions.push({key:'g9:5:class',sim:'motion',control:'push',output:'vtgrad',from:5,to:9,choice:'up',actual:'up',correct:true,at:Date.now()}))")
    pg.evaluate("jump(5,3,'class')"); pg.wait_for_timeout(200)
    check('You tested this on' not in pg.text_content('.pu-predict'), 'an old answer to a different question is not quoted')
    pg.evaluate("PU.store.update(d=>d.predictions.push({key:'g9:4:class',sim:'graphs',control:'u',output:'far',from:4,to:8,choice:'up',actual:'up',correct:true,at:Date.now()}))")
    pg.evaluate("jump(4,3,'class')"); pg.wait_for_timeout(200)
    check('You tested this on' in pg.text_content('.pu-predict'), 'an earlier answer to the same question is')
    pg.evaluate("PU.store.update(d=>{d.predictions=d.predictions.filter(x=>x.key!=='g9:5:class'&&x.key!=='g9:4:class')})")

    # ---- every week's Day 3 prediction runs and gives the intended answer ----
    expected = {NEW[o]: v for o, v in {5: 'down', 6: 'down', 7: 'up', 8: 'up', 9: 'same', 10: 'down', 11: 'up', 12: 'down', 18: 'same', 22: 'down', 23: 'up', 33: 'down', 35: 'same', 1: 'same', 2: 'up', 3: 'down', 4: 'down', 13: 'down', 15: 'down', 24: 'down', 34: 'down', 36: 'up', 32: 'up', 25: 'up', 26: 'same', 27: 'up', 28: 'up'}.items() if NEW[o] in PACKED}
    expected.update({CODE['A1']: 'down', CODE['C12']: 'down', CODE['C13']: 'down', CODE['C16']: 'up',
                     CODE['A6']: 'down', CODE['A7']: 'down', CODE['A8']: 'down',
                     CODE['T1']: 'down', CODE['T2']: 'up', CODE['T3']: 'down', CODE['X1']: 'up', CODE['X2']: 'same', CODE['X3']: 'down', CODE['X4']: 'same', CODE['X5']: 'down', CODE['X6']: 'down',
                     CODE['X7']: 'up', CODE['X8']: 'same', CODE['X9']: 'up', CODE['X10']: 'down', CODE['X11']: 'down', CODE['X12']: 'up',
                     CODE['X13']: 'down', CODE['X14']: 'up', CODE['X15']: 'down', CODE['X16']: 'same', CODE['X17']: 'same', CODE['X18']: 'up', CODE['X19']: 'same', CODE['X20']: 'same', CODE['X21']: 'down', CODE['X22']: 'up', CODE['X23']: 'down', CODE['X24']: 'down'})   # new-slot weeks: time for 100 m at twice the speed, lever effort arm, pulley strands, the Sun's height; a stiffer spring's energy, the resultant moment, a driven gear's turns with twice the teeth; a shadow's height, ten swings of a longer pendulum, a shadow graph's gradient, the force of a longer stop, the speed after a collision with a heavier trolley; and a squeezed gas's pressure, the energy from a kettle of either liquid, water cooled below 4 °C, a cloth in the wind, a copper rod, and a thicker greenhouse; then fuel for a better lamp, storage on a grid, the length of faster waves, gamma rays from the Sun, stepping back from a mirror, an object nearer to F, the total charge after more rubbing, an ammeter behind the lamp, a thicker wire, more turns, an upright Earth, and a heavier star
    got = {3: 'same'}; broken = []; questions = {q}   # C1 (week 3) was tested above
    for w in [x for x in PACKED if x != 3]:
        pg.evaluate(f"jump({w},3,'class')"); pg.wait_for_timeout(120)
        info = pg.evaluate("""(()=>{const pk=PU.currentPack(),pr=pk.prediction;return {control:pr.control,to:pr.to,q:document.querySelector('.pu-predict .question').innerText}})()""")
        questions.add(info['q'])
        pg.click('[data-pu-pchoice="up"]'); pg.click('[data-pu-plock]')
        pg.evaluate(f"""(()=>{{const i=document.querySelector('#view-class [data-param="{info['control']}"]');i.value={info['to']};i.dispatchEvent(new Event('input',{{bubbles:true}}))}})()""")
        pg.click('[data-pu-pcheck]'); pg.wait_for_timeout(80)
        t = pg.inner_text('.pu-predict')
        if 'PREDICTION VS RESULT' not in t: broken.append(w); continue
        got[w] = 'same' if 'stayed the same' in t.split('What the physics')[0] else 'up' if 'it increased' in t else 'down'
    check(not broken, f'every week\'s Day 3 prediction can be tested {broken}')
    check(len(questions) == len(PACKED), f'all {len(PACKED)} weeks with a pack ask a different Day 3 question ({len(questions)} distinct)')
    wrong = {w: (got.get(w), e) for w, e in expected.items() if got.get(w) != e}
    check(not wrong, f'predictions give the answers the packs explain {wrong}')

    too_wide = pg.evaluate("""(()=>{const c=document.createElement('canvas').getContext('2d');c.font='700 14px system-ui, sans-serif';const out=[];for(const w of Object.values(PU.content().weeks).filter(p=>p.year==='g9').map(p=>p.week)){const t=PU.pack('g9',w).prediction.caption;if(!t||c.measureText(t).width>880)out.push(w)}return out})()""")
    check(not too_wide, f'every week has a caption that fits under its animation {too_wide}')

    # ---- Day 5 needs the exit check passed ----
    pg.evaluate("jump(3,5,'class')"); pg.wait_for_timeout(200)
    check('80%' not in pg.inner_text('#puFinish') and 'exit questions' in pg.inner_text('#puFinish'), 'Day 5 lists the exit check among the work to do')

    # ---- finishing an exit check must not wipe what is typed on the next page ----
    pg.evaluate("jump(7,5,'class')"); pg.wait_for_timeout(300)
    pg.evaluate("""(()=>{const p=PU.pack('g9',7);PU.store.update(d=>p.exit.forEach(e=>d.attempts.push({pid:e.id,mode:'exit',score:1,correct:true,at:Date.now()})));document.dispatchEvent(new CustomEvent('pu:resolved',{detail:{pid:p.exit[0].id,mode:'exit'}}))})()""")
    pg.evaluate("jump(8,1,'class')"); pg.wait_for_timeout(100)
    pg.fill('#puHookText', 'The planet falls towards the star but keeps missing it'); pg.wait_for_timeout(1300)
    check(pg.locator('#puHookText').count() == 1 and 'keeps missing it' in pg.input_value('#puHookText'), 'moving on straight after an exit check keeps the words typed on the next page')

    # ---- textbook tabs come from the pack (U2) ----
    pk = pg.evaluate("(()=>{const p=PU.pack('g9',3);return {core:p.coreIdea.slice(0,30),steps:(p.chapter||p.explanation).length,eqs:(p.keyEquations||[]).length,mis:p.misconceptions.length,vocab:p.vocabulary.length,worked:p.workedExamples.map(w=>w.title)}})()")
    pg.evaluate("jump(3,1,'book')"); pg.wait_for_timeout(150)
    def tab(t): pg.click(f'[data-booktab="{t}"]'); pg.wait_for_timeout(350); return pg.inner_text('#view-book')
    txt = tab('listen')
    parts = pg.locator('.pu-apart').count()
    check(parts == 1 + pk['steps'] + pk['eqs'] + pk['mis'] + 1 and 'Distance, displacement, speed and velocity' in txt, f'audio lesson reads the pack in {parts} parts')
    say = pg.evaluate("(()=>{let said=[];window.speakParts=a=>{said=a};document.querySelector('[data-pu-speak=\"all\"]').click();return said})()")
    check(len(say) == parts and '$' not in ''.join(say) and '\\\\' not in ''.join(say), 'the voice gets plain words, with no TeX left in them')
    txt = tab('animate')
    check(pg.locator('#view-book .pu-packsim #simCanvas').count() == 1 and 'A cart on a marked track' in txt and pg.locator('#view-book .weekly-animation').count() == 0, 'visual animation shows the model with the pack\'s own description')
    txt = tab('examples')
    check(all(t in txt for t in pk['worked']), 'worked examples are the pack\'s three examples')
    txt = tab('study')
    check(pg.locator('.pu-flip').count() == pk['vocab'] and 'Spot the mistake' in txt, 'study companion has the pack\'s vocabulary as flashcards and its misconceptions')
    pg.click('.pu-flip >> nth=0'); pg.wait_for_timeout(100)
    check(pg.evaluate("document.querySelector('.pu-flip').getAttribute('aria-expanded')") == 'true' and pg.locator('.pu-flip-def >> nth=0').is_visible(), 'a flashcard turns over to show its meaning')
    tab('present')
    n = pg.locator('.pu-slide').count()
    check(n >= 7 and pg.locator('.pu-slide:visible').count() == 1, f'presentation has {n} slides, one shown at a time')
    pg.click('[data-pu-slide="next"]'); pg.keyboard.press('ArrowRight'); pg.wait_for_timeout(100)
    check(pg.inner_text('#puSlideNo') == f'Slide 3 of {n}', 'Next and the arrow keys move through the slides')
    check(not any(t in pg.inner_text('#view-book') for t in TEMPLATE), 'no template text in the textbook tabs')

    check(not errs, f'no page errors {errs[:3]}')
    b.close()

print(f'\n{len(failures)} failures')
sys.exit(1 if failures else 0)
