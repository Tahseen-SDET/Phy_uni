# Grade 9's week order for the browser tests (content/years/g9-order.json): NEW[old week] is the week a pack
# first written as that week now sits in; PACKED lists every Grade 9 week with a pack (main path, then the
# Extra weeks above 100); UNWRITTEN lists the main-path weeks still being written or open.
import json, os
_O = json.load(open(os.path.join(os.path.dirname(__file__), '..', 'content', 'years', 'g9-order.json'), encoding='utf-8'))
NEW = {int(k): v for k, v in _O['map'].items()}
PACKED = sorted(NEW.values())
UNWRITTEN = [s['week'] for s in _O['slots'] if s['week'] not in NEW.values()]
ORDER = _O['steps'][-1]['order']   # the order saves are written in now
