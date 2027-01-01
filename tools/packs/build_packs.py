"""Build week-pack JSON files from the compact unit files in this folder.
Usage: python3 tools/packs/build_packs.py  (Windows: python tools/packs/build_packs.py)   (writes content/weeks/<year>/wNN.json)
"""
import importlib.util, json, os, sys, glob

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
YEARS_FILE = os.path.join(ROOT, 'content/legacy/SCHOOL_YEARS.json')
SUBJECT_FILE = os.path.join(ROOT, 'content/legacy/SUBJECT_YEARS.json')   # the other subjects' years (chem-g9), written below
SUBJECT_NAMES = dict(chemistry='Chemistry', biology='Biology', maths='Maths', science='Science')
YEARS = {y['id']: y for y in json.load(open(YEARS_FILE, encoding='utf-8'))}
def note(year): return f"AI-drafted; needs a {ORDERS.get(year, {}).get('subject', 'physics')} teacher's review before publishing."

# A year with its own order file (content/years/<year>-order.json) has a main path of variable-length units
# and lessons for higher classes ('extras'). Its unit files keep the week numbers the packs were first written with; the
# order's map moves each one to its slot. A pack's id never changes, so learners' answers stay with it.
ORDERS = {}
for f in glob.glob(os.path.join(ROOT, 'content/years/*-order.json')):
    o = json.load(open(f, encoding='utf-8')); ORDERS[o['year']] = o
# The lessons written for ICSE and IGCSE (content/years/<year>-paths.json): X1 is week 201, X2 week 202 and so on.
PATHS = {}
for f in glob.glob(os.path.join(ROOT, 'content/years/*-paths.json')):
    o = json.load(open(f, encoding='utf-8')); PATHS[o['year']] = o
additional = lambda year: (PATHS.get(year) or {}).get('additional', [])
UNIT_SIMS = {'g9': ['motion', 'motion', 'motion', 'motion', 'orbit', 'energy', 'energy', 'sound', 'energy']}

def year_outline(o):
    """The year's entry in SCHOOL_YEARS.json, written from its order file."""
    units = [dict(title=u['title'], weeks=[s['title'] for s in o['slots'] if u['from'] <= s['week'] <= u['to']], sim=u.get('sim') or UNIT_SIMS[o['year']][i])
             for i, u in enumerate(o['units'])]
    slots = [dict(week=s['week'], code=s['code'], track=s['track'], **({'source': s['source']} if s.get('source') else {}), **({'covers': s['covers']} if s.get('covers') else {})) for s in o['slots']]
    return units, slots, [dict(week=e['week'], title=e['title'], unit=e['unit']) for e in o['extras']]

def with_outline(y):
    """A year's entry with everything that its order and path files say."""
    o = ORDERS[y['id']]
    y['units'], y['slots'], y['extras'] = year_outline(o)
    y['slots'] = add_open_weeks(y['id'], y['slots'])
    y['retired'] = [{k: e[k] for k in ('week', 'title', 'unit', 'to', 'counts') if k in e} for e in o.get('retired', [])]
    y['more'] = [dict(week=a['week'], code=a['code'], title=a['title'], unit=a['theme']) for a in additional(y['id'])]
    return y

def subject_year(o):
    """The entry of another subject's year, in the same form as the grade's own (physics) entry."""
    g = YEARS[o['grade']]
    return with_outline(dict(id=o['year'], subject=o['subject'], grade=o['grade'], name=f"{g['name']} {SUBJECT_NAMES[o['subject']]}", age=g['age'],
                             description=o.get('description', ''), minutes=o.get('minutes', g['minutes']), advanced=g['advanced'], **({'trial': True} if o.get('trial') else {})))

def place(p):
    """(week, title, unit title, slot) for a pack in its year's current order."""
    o = ORDERS.get(p['year'])
    if not o:
        y = YEARS[p['year']]
        u = y['units'][(p['week'] - 1) // 4]
        return p['week'], u['weeks'][(p['week'] - 1) % 4], u['title'], None
    # Off the main path.
    if isinstance(p['week'], str) and p['week'].startswith('X'):
        a = next(a for a in additional(p['year']) if a['code'] == p['week'])
        return a['week'], a['title'], a['theme'], a
    # A pack written for a new slot names the slot by its code ("C12"); every other pack its first week number.
    w = next(s['week'] for s in o['slots'] if s['code'] == p['week']) if isinstance(p['week'], str) else o['map'][str(p['week'])]
    if w > 100:
        e = next(e for e in o['extras'] if e['week'] == w)
        return w, e['title'], e['unit'], None
    s = next(s for s in o['slots'] if s['week'] == w)
    u = next(u for u in o['units'] if u['from'] <= w <= u['to'])
    return w, s['title'], u['title'], s

def finish(p):
    pid = f"{p['year']}-{p['week'].lower()}" if isinstance(p['week'], str) else f"{p['year']}-w{p['week']:02d}"
    week, title, unit, slot = place(p)
    out = dict(id=pid, year=p['year'], week=week, title=title, unit=unit)
    if slot: out['code'] = slot['code']
    elif week > 100: out['extra'] = True
    if p.get('sim'): out['sim'] = p['sim']
    out['review'] = dict(status='draft', reviewer=None, date=None, note=note(p['year']))
    v2 = p.get('version') == 2
    if v2: out['version'] = 2
    for k in ['covers', 'prerequisites', 'outcomes', 'hook', 'coreIdea', 'explanation', 'keyEquations', 'misconceptions']:
        out[k] = p[k]
    if v2: out['chapter'] = p['chapter']
    out['workedExamples'] = []          # keeps the key order; filled below
    if not out['keyEquations']: del out['keyEquations']
    if not out['hook'].get('reveal'): del out['hook']['reveal']

    def one(pr, id_):
        pr = dict(pr)
        topic = pr.pop('_topic', None) or p['covers'][0]
        if pr['type'] == 'multi':
            d = dict(id=id_, type='multi', prompt=pr['prompt'])
            for k2, v in pr.items():
                if k2 not in d and k2 != 'parts': d[k2] = v
            d['parts'] = [one(q, id_ + 'abcd'[j]) for j, q in enumerate(pr['parts'])]
            return d
        if not v2:   # version 1 packs keep their old hint padding
            if pr['type'] in ('choice', 'sketch', 'order', 'spot') and len(pr['hints']) < 2:
                pr['hints'] = pr['hints'] + ['Rule out the options you are sure are wrong, then test the ones left against the definition.']
            if pr['type'] in ('numeric', 'estimate', 'explain') and len(pr['hints']) < 4 and pr.get('solution'):
                pr['hints'] = pr['hints'] + [pr['solution']]
        d = dict(id=id_, type=pr['type'], difficulty=pr['difficulty'], topic=topic, outcome=pr['outcome'], prompt=pr['prompt'])
        for k2, v in pr.items():
            if k2 not in d and k2 != 'outcome': d[k2] = v
        return d

    for key, prefix in (('problems', 'p'), ('exit', 'e')):
        out[key] = [one(pr, f"{pid}-{prefix}{i + 1}") for i, pr in enumerate(p[key])]
    worked, turns = [], 0
    for w in p['workedExamples']:
        w = dict(w)
        turn = w.pop('_turn', None)
        if turn:
            turns += 1
            w['yourTurn'] = dict(after=turn[0], problem=one(turn[1], f"{pid}-y{turns}"))
        worked.append(w)
    out['workedExamples'] = worked
    for k in ['prediction', 'investigation', 'vocabulary', 'judge', 'puzzle']:
        out[k] = p[k]
    if p.get('focus'): out['focus'] = p['focus']
    add_pictures(out)
    add_talk(out)
    if p.get('unitSet'):
        u = dict(p['unitSet'])
        u['problems'] = [one(pr, f"{pid}-u{i + 1}") for i, pr in enumerate(u['problems'])]
        out['unitSet'] = u
    if p.get('toolkit'): out['toolkit'] = p['toolkit']
    if p.get('additional'):
        k = 0
        out['additional'] = []
        for sec in p['additional']:
            sec = dict(sec)
            if sec.get('problems'):
                probs = []
                for pr in sec['problems']: k += 1; probs.append(one(pr, f"{pid}-a{k}"))
                sec['problems'] = probs
            out['additional'].append(sec)
    return out

def add_pictures(out):
    """The pictures kept in pictures.py: openings, equipment, exit questions, puzzles, worked examples."""
    if HERE not in sys.path: sys.path.insert(0, HERE)
    import pictures_chem, pictures_bio   # add the other subjects' pictures to the same list
    from pictures import PICS
    k = PICS.get(out['id'])
    if not k: return
    if k.get('scene'): out['hook'] = dict(out['hook'], scene=k['scene'])
    if k.get('setup'): out['investigation'] = dict(out['investigation'], figure=k['setup'])
    if k.get('puzzle'): out['puzzle'] = dict(out['puzzle'], figure=k['puzzle'])
    if k.get('idea'): out['picture'] = k['idea']
    for i, f in (k.get('worked') or {}).items(): out['workedExamples'][i] = dict(out['workedExamples'][i], figure=f)
    for e, f in (k.get('exit') or {}).items():
        q = next(x for x in out['exit'] if x['id'] == f"{out['id']}-{e}"); q['figure'] = f

def add_talk(out):
    """The week's conversation prompt for parents (parents.py)."""
    if HERE not in sys.path: sys.path.insert(0, HERE)
    from parents import TALK
    if out['id'] in TALK: out['talk'] = dict(ask=TALK[out['id']][0], listen=TALK[out['id']][1])

def add_open_weeks(year, slots):
    """The open weeks have no pack, so their revision pictures (pictures.py, OPEN) go with the year's outline."""
    if HERE not in sys.path: sys.path.insert(0, HERE)
    from pictures import OPEN
    import pictures_chem, pictures_bio   # add the open weeks of chemistry and biology to OPEN
    key = lambda s: s['week'] if year == 'g9' else (year, s['week'])
    if ORDERS[year].get('trial'): return slots   # a trial's open weeks wait with its unwritten lessons
    return [dict(s, figure=OPEN[key(s)]) if s['track'] == 'open' else s for s in slots]

def main():
    files = sorted(glob.glob(os.path.join(HERE, '*_u*.py')))
    n = 0
    # The outline of each ordered year, then a clean folder (pack files are named by their current week).
    years = json.load(open(YEARS_FILE, encoding='utf-8'))
    for y in years:
        if y['id'] in ORDERS: with_outline(y)
    YEARS.update({y['id']: y for y in years})
    with open(YEARS_FILE, 'w', encoding='utf-8', newline='\n') as fh: json.dump(years, fh, ensure_ascii=False, separators=(',', ':'))
    subjects = [subject_year(o) for _, o in sorted(ORDERS.items()) if o.get('subject')]
    with open(SUBJECT_FILE, 'w', encoding='utf-8', newline='\n') as fh: json.dump(subjects, fh, ensure_ascii=False, separators=(',', ':'))
    for year in ORDERS:
        for old in glob.glob(os.path.join(ROOT, 'content/weeks', year, 'w*.json')): os.remove(old)
    for f in files:
        spec = importlib.util.spec_from_file_location(os.path.basename(f)[:-3], f)
        mod = importlib.util.module_from_spec(spec); sys.path.insert(0, HERE); spec.loader.exec_module(mod)
        for p in mod.PACKS:
            out = finish(p)
            d = os.path.join(ROOT, 'content/weeks', out['year']); os.makedirs(d, exist_ok=True)
            json.dump(out, open(os.path.join(d, f"w{out['week']:02d}.json"), 'w', encoding='utf-8', newline='\n'), indent=2, ensure_ascii=False)
            n += 1
    print(f'Wrote {n} week packs from {len(files)} unit files')

if __name__ == '__main__':
    main()
