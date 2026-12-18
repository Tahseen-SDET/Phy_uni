"""Build week-pack JSON files from the compact unit files in this folder.
Usage: python3 tools/packs/build_packs.py  (Windows: python tools/packs/build_packs.py)   (writes content/weeks/<year>/wNN.json)
"""
import importlib.util, json, os, sys, glob

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
YEARS = {y['id']: y for y in json.load(open(os.path.join(ROOT, 'content/legacy/SCHOOL_YEARS.json'), encoding='utf-8'))}
NOTE = "AI-drafted; needs a physics teacher's review before publishing."

def finish(p):
    y = YEARS[p['year']]
    u = y['units'][(p['week'] - 1) // 4]
    pid = f"{p['year']}-w{p['week']:02d}"
    out = dict(id=pid, year=p['year'], week=p['week'], title=u['weeks'][(p['week'] - 1) % 4], unit=u['title'])
    if p.get('sim'): out['sim'] = p['sim']
    out['review'] = dict(status='draft', reviewer=None, date=None, note=NOTE)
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
    if p.get('unitSet'):
        u = dict(p['unitSet'])
        u['problems'] = [one(pr, f"{pid}-u{i + 1}") for i, pr in enumerate(u['problems'])]
        out['unitSet'] = u
    return out

def main():
    files = sorted(glob.glob(os.path.join(HERE, '*_u*.py')))
    n = 0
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
