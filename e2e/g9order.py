# Grade 9's week order for the browser tests (content/years/g9-order.json): NEW[old week] is the week a pack
# first written as that week now sits in; PACKED lists every Grade 9 week with a pack (main path, then
# the lessons for higher classes above 100 and those written for ICSE and IGCSE above 200); UNWRITTEN lists the main-path weeks still being written or open.
import json, os
_O = json.load(open(os.path.join(os.path.dirname(__file__), '..', 'content', 'years', 'g9-order.json'), encoding='utf-8'))
NEW = {int(k): v for k, v in _O['map'].items()}
_X = json.load(open(os.path.join(os.path.dirname(__file__), '..', 'content', 'years', 'g9-paths.json'), encoding='utf-8'))['additional']
CODE = {s['code']: s['week'] for s in _O['slots'] + _X}   # lesson code -> week
# New slots get a pack of their own (id = the slot code, such as g9-c12); a week with a pack file counts as written.
_WEEKS = os.path.join(os.path.dirname(__file__), '..', 'content', 'weeks', 'g9')
NEWSLOT = sorted(s['week'] for s in _O['slots'] + _X if s['week'] not in NEW.values() and os.path.exists(os.path.join(_WEEKS, f"w{s['week']:02d}.json")))
RETIRED = [r['week'] for r in _O['retired']]   # deleted lessons: a newer one replaced each
PACKED = sorted([w for w in NEW.values() if w not in RETIRED] + NEWSLOT)
UNWRITTEN = [s['week'] for s in _O['slots'] if s['week'] not in PACKED]
ORDER = _O['steps'][-1]['order']   # the order saves are written in now
