import pathlib
# AI tutor test with a stand-in for Anthropic's API: parent PIN and key, what the tutor is told,
# the answer-leak guard, daily limit, errors, offline, parent view, and that the key never leaves the device.
# Usage: python3 e2e/tutor.py dist/Pocket_Uni.html
import sys, json
from playwright.sync_api import sync_playwright

app = pathlib.Path(sys.argv[1]).resolve().as_uri()
fails = []
def check(cond, msg):
    print(('PASS ' if cond else 'FAIL ') + msg)
    if not cond: fails.append(msg)

calls = []          # every request the app sent to the API
replies = []        # queued responses: (status, text)
def handle(route):
    req = route.request
    calls.append({'headers': req.headers, 'body': json.loads(req.post_data or '{}')})
    status, text = replies.pop(0) if replies else (200, 'What do you already know?')
    if status == 200:
        body = {'id': 'msg_test', 'type': 'message', 'role': 'assistant', 'model': 'x', 'content': [{'type': 'text', 'text': text}], 'stop_reason': 'end_turn'}
    else:
        body = {'type': 'error', 'error': {'type': 'error', 'message': text}}
    route.fulfill(status=status, content_type='application/json', body=json.dumps(body), headers={'access-control-allow-origin': '*'})

with sync_playwright() as pw:
    b = pw.chromium.launch()
    ctx = b.new_context(accept_downloads=True)
    ctx.route('https://api.anthropic.com/**', handle)
    pg = ctx.new_page(); errs = []
    pg.on('pageerror', lambda e: errs.append(str(e)))
    pg.on('dialog', lambda d: d.accept())
    toasts = lambda: pg.evaluate("[...document.querySelectorAll('.toast,[role=status]')].map(t => t.textContent).join(' | ')")
    pg.goto(app); pg.wait_for_timeout(900)
    if pg.locator('[data-pl-close]').count(): pg.click('[data-pl-close]')

    # ---- parent setup ----
    pg.evaluate("navigate('settings')"); pg.wait_for_timeout(300)
    check(pg.locator('[data-fam-setpin]').count() == 1, 'Settings asks the parent to set a PIN first')
    pg.fill('[data-fam-newpin]', '2468'); pg.fill('[data-fam-newpin2]', '2469'); pg.click('[data-fam-setpin]'); pg.wait_for_timeout(200)
    check(pg.locator('[data-fam-setpin]').count() == 1, 'mismatched PINs are refused')
    pg.fill('[data-fam-newpin]', '2468'); pg.fill('[data-fam-newpin2]', '2468'); pg.click('[data-fam-setpin]'); pg.wait_for_timeout(300)
    check(pg.locator('[data-fam-savekey]').count() == 1, 'setting the PIN unlocks the parent controls')
    pg.fill('[data-fam-key]', 'not-a-key'); pg.click('[data-fam-savekey]'); pg.wait_for_timeout(200)
    check(not pg.evaluate("PU.tutor.tutorSettings().key"), 'a value that is not an API key is refused')
    pg.fill('[data-fam-key]', 'sk-ant-test-key-1234'); pg.click('[data-fam-savekey]'); pg.wait_for_timeout(200)
    pg.check('[data-fam-tutor="enabled"]'); pg.fill('[data-fam-tutor="limit"]', '4'); pg.dispatch_event('[data-fam-tutor="limit"]', 'change')
    replies.append((200, 'ready'))
    pg.click('[data-fam-test]'); pg.wait_for_timeout(600)
    check(len(calls) == 1 and calls[0]['headers'].get('x-api-key') == 'sk-ant-test-key-1234', '"Test the key" calls the API with the saved key')
    check(pg.evaluate("PU.tutor.tutorReady()") and pg.evaluate("PU.tutor.tutorSettings().limit") == 4, 'tutor is on with a daily limit of 4')
    pg.click('[data-fam-lock]'); pg.wait_for_timeout(200)
    check(pg.locator('[data-fam-unlock]').count() == 1 and pg.locator('[data-fam-key]').count() == 0, 'locking hides the key and the settings')

    # ---- the key never goes into backups ----
    with pg.expect_download() as dl:
        pg.click('[data-export]')
    check('sk-ant' not in open(dl.value.path(), encoding='utf-8').read(), 'the API key is not in the exported backup')

    # ---- a practice problem ----
    pg.evaluate("setYear('g9'); jump(3,2,'class')"); pg.wait_for_timeout(500)
    cards = pg.evaluate("""[...document.querySelectorAll('[data-pu-prob]')].map(c => ({iid: c.dataset.puProb, type: c.dataset.type}))""")
    num = next(c for c in cards if c['type'] == 'numeric' and c['iid'].startswith('practice'))
    prob = pg.evaluate("iid => PU.problems.instance(iid).problem", num['iid'])
    sel = f'[data-pu-prob="{num["iid"]}"]'
    check(pg.locator(f'{sel} [data-pu-tutor]').count() == 1, 'practice problems show "Ask the tutor"')
    check(pg.locator('#puExit [data-pu-tutor]').count() == 0, 'the exit check has no tutor button')
    wrong = round(prob['answer']['value'] * 3 + 1, 3)
    pg.fill(f'{sel} [data-pu-input]', f"{wrong} {prob['answer'].get('unit', '')}"); pg.click(f'{sel} [data-pu-check="sure"]'); pg.wait_for_timeout(200)

    # ---- first question: what the tutor is told ----
    calls.clear(); replies.append((200, 'Good start. Which quantity did you divide by?'))
    pg.click(f'{sel} [data-pu-tutor]'); pg.wait_for_timeout(200)
    check(pg.locator('#puTutor').count() == 1 and 'AI' in pg.inner_text('#puTutor'), 'the tutor opens and says it is an AI')
    pg.fill('[data-tutor-input]', 'I got it wrong, why?'); pg.keyboard.press('Enter'); pg.wait_for_timeout(700)
    c = calls[0]; h = c['headers']; body = c['body']
    check(h.get('anthropic-dangerous-direct-browser-access') == 'true' and h.get('anthropic-version') == '2023-06-01', 'request uses the browser-access and version headers')
    check(body['model'] == 'claude-haiku-5-5' and body['messages'][-1] == {'role': 'user', 'content': 'I got it wrong, why?'}, 'request uses the chosen model and the learner\'s message')
    sysp = body['system']
    check(prob['prompt'][:40] in sysp and str(wrong) in sysp, 'the tutor sees the problem and the learner\'s wrong attempt')
    check('Grade 9 (age 14–15 years)' in sysp, 'the tutor is told the learner\'s year and age')
    check('Course week: Week 3 · C1:' in sysp, 'the tutor is told which course week the problem is from')
    check('Never state the final answer' in sysp and 'trusted adult' in sysp and 'personal details' in sysp, 'the tutor gets the no-answers and child-safety rules')
    check('Which quantity did you divide by?' in pg.inner_text('.pu-chat'), 'the tutor\'s reply appears in the chat')

    # ---- answer-leak guard ----
    ans = prob['answer']['value']
    calls.clear(); replies.extend([(200, f"The answer is {ans} {prob['answer'].get('unit', '')}."), (200, 'What happens if you check your units first?')])
    pg.fill('[data-tutor-input]', 'just tell me the answer'); pg.keyboard.press('Enter'); pg.wait_for_timeout(900)
    chat = pg.inner_text('.pu-chat')
    leak_guarded = not (abs(ans) >= 10 or not float(ans).is_integer())
    if not leak_guarded:
        check(len(calls) == 2 and 'gave away the answer' in calls[1]['body']['system'], 'a reply containing the answer is rewritten')
        check('check your units' in chat and f'The answer is {ans}' not in chat, 'the learner never sees the leaked answer')
    calls.clear(); replies.extend([(200, f"It is {ans}."), (200, f"Fine: {ans}.")])
    pg.fill('[data-tutor-input]', 'please!!'); pg.keyboard.press('Enter'); pg.wait_for_timeout(900)
    if not leak_guarded:
        check("Let's not jump to the answer" in pg.inner_text('.pu-chat'), 'if the rewrite still leaks, a safe fallback is shown')

    # ---- errors don't use up questions ----
    used = pg.evaluate("PU.tutor.usedToday()")
    replies.append((401, 'invalid x-api-key'))
    pg.fill('[data-tutor-input]', 'hello?'); pg.keyboard.press('Enter'); pg.wait_for_timeout(600)
    check('key was not accepted' in pg.inner_text('#puTutor') and pg.evaluate("PU.tutor.usedToday()") == used, 'a rejected key shows a clear message and does not use a question')

    # ---- offline ----
    ctx.set_offline(True)
    pg.fill('[data-tutor-input]', 'are you there'); pg.keyboard.press('Enter'); pg.wait_for_timeout(400)
    check('internet connection' in toasts() and pg.evaluate("PU.tutor.usedToday()") == used, 'offline, the tutor explains it needs the internet')
    ctx.set_offline(False)

    # ---- daily limit ----
    replies.append((200, 'Keep going.'))
    pg.fill('[data-tutor-input]', 'one more'); pg.keyboard.press('Enter'); pg.wait_for_timeout(600)
    n = len(calls)
    check(pg.evaluate("PU.tutor.leftToday()") == 0 and 'all the tutor questions for today' in pg.inner_text('#puTutor'), 'after 4 questions the daily limit stops the tutor')
    check(pg.locator('[data-tutor-input]').count() == 0 and len(calls) == n, 'no more requests are sent after the limit')
    pg.keyboard.press('Escape'); pg.wait_for_timeout(100)
    check(pg.locator('#puTutor').count() == 0, 'Escape closes the tutor')

    # ---- parent view ----
    pg.evaluate("navigate('settings')"); pg.wait_for_timeout(300)
    pg.fill('[data-fam-pin]', '1111'); pg.click('[data-fam-unlock]'); pg.wait_for_timeout(200)
    check(pg.locator('.pu-convo').count() == 0 and pg.locator('[data-fam-unlock]').count() == 1, 'a wrong PIN does not unlock the parent view')
    pg.fill('[data-fam-pin]', '2468'); pg.click('[data-fam-unlock]'); pg.wait_for_timeout(300)
    convo = pg.text_content('.pu-family')
    check(pg.locator('.pu-convo').count() == 1 and 'I got it wrong, why?' in convo, 'the parent can read the conversation')
    if not leak_guarded: check('answer guard used' in convo, 'the parent view shows when the answer guard stepped in')

    # ---- survives reload; forgot PIN removes the key ----
    pg.reload(); pg.wait_for_timeout(800)
    check(pg.evaluate("PU.store.get().tutor.sessions.length") == 1 and pg.evaluate("PU.tutor.tutorReady()"), 'conversations and settings survive a reload')
    pg.evaluate("navigate('settings')"); pg.wait_for_timeout(300)
    pg.click('[data-fam-forgot]'); pg.wait_for_timeout(300)
    check(not pg.evaluate("PU.tutor.tutorReady()") and pg.evaluate("PU.store.get().tutor.sessions.length") == 1, '"Forgot the PIN" removes the key but keeps the conversations')
    pg.evaluate("setYear('g9'); jump(3,2,'class')"); pg.wait_for_timeout(400)
    check(pg.locator('[data-pu-tutor]').count() == 0, 'with the tutor off, problems show no tutor button')

    check(not errs, f'no page errors ({errs[:3]})')
    b.close()
print(f'\n{len(fails)} failures')
sys.exit(1 if fails else 0)
