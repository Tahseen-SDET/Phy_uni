"""Small figure helpers shared by the Toolkit weeks' packs (stage 4e)."""
def arrow(a, b, label=None, c=1, at=None, dx=None, dy=None, dash=False, side=None, w=None):
    d = dict(arrow=[a, b], c=c)
    if label: d["label"] = label
    if at: d["at"] = at
    if dx is not None: d["dx"] = dx
    if dy is not None: d["dy"] = dy
    if dash: d["dash"] = True
    if side: d["side"] = side
    if w: d["w"] = w
    return d

def text(t, at, c=None, anchor=None, size=None):
    d = dict(text=t, at=at)
    if c: d["c"] = c
    if anchor: d["anchor"] = anchor
    if size: d["size"] = size
    return d

def set_topics(pack, by_outcome):
    """Mastery: count each problem's outcome towards a concept; outcomes not named use the pack's first concept."""
    def one(pr):
        if pr.get("type") == "multi":
            for q in pr["parts"]: one(q)
        elif pr.get("outcome") in by_outcome: pr["_topic"] = by_outcome[pr["outcome"]]
    for pr in pack["problems"] + pack["exit"] + [w["_turn"][1] for w in pack["workedExamples"] if w.get("_turn")] + [q for a in pack.get("additional", []) for q in a.get("problems", [])]: one(pr)
