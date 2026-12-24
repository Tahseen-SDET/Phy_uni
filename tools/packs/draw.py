"""Small figure helpers shared by the packs. The first two work in a figure's own units; the rest draw in pixels
(P: a drawing W wide and H high, y up), which is easiest when a picture is made of drawings of real things (ic)."""
from lib import DIAG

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

# ---------- drawing in pixels ----------
def P(H, items, alt, cap=None, W=340):
    out = []
    for i in items: out.extend(i) if isinstance(i, list) else out.append(i)
    return DIAG([0, 0, W, H], out, alt, caption=cap, w=W + 20, h=H + 20)
def ic(name, x, y, w, c=1, **k): return dict(icon=name, at=[x, y], w=w, c=c, **k)
def gl(x0=0, x1=340, y=8, c=4, w=3): return dict(line=[[x0, y], [x1, y]], c=c, w=w)
def ln(pts, c=4, w=2, **k): return dict(line=[list(p) for p in pts], c=c, w=w, **k)
def tx(t, x, y, c=None, a=None, s=None): return dict(text=t, at=[x, y], **({'c': c} if c else {}), **({'anchor': a} if a else {}), **({'size': s} if s else {}))
def ar(x1, y1, x2, y2, c=2, w=3, **k): return dict(arrow=[[x1, y1], [x2, y2]], c=c, w=w, **k)
def dim(x1, y1, x2, y2, t, tx_=0, ty=-14, c=3, a=None):
    """A measured length: a two-headed arrow with its label beside it."""
    mx, my = (x1 + x2) / 2, (y1 + y2) / 2
    return [ar(mx, my, x1, y1, c, 2), ar(mx, my, x2, y2, c, 2), tx(t, mx + tx_, my + ty, c, a)]
def box(x, y, w, h, c=4, fill=True, **k): return dict(box=[x, y, w, h], c=c, fill=fill, **k)
def dot(x, y, c=1, r=4.5, **k): return dict(dot=[x, y], c=c, r=r, **k)
def circ(x, y, r, c=1, fill=True, **k): return dict(circle=[x, y, r], c=c, fill=fill, **k)
def stairs(x, y, n, dx, dy, c=4):
    pts = [[x, y]]
    for i in range(n): pts += [[x + i * dx, y + (i + 1) * dy], [x + (i + 1) * dx, y + (i + 1) * dy]]
    return ln(pts + [[x + n * dx, y]], c, 2.5)
def stand(x, y, h, reach=46, c=4): return [ln([[x - 18, y], [x + 26, y]], c, 5), ln([[x, y], [x, y + h]], c, 4), ln([[x, y + h - 6], [x + reach, y + h - 6]], c, 4)]
def pend(x, y, l, dx=0, c=2, r=8): return [ln([[x, y], [x + dx, y - l]], 4, 2), dict(circle=[x + dx, y - l - r, r], c=c, fill=True)]
def water(x, y, w, h): return box(x, y, w, h, 1)
def bench(x0, x1, y, c=4): return ln([[x0, y], [x1, y]], c, 5)
def ruler_up(x, y, h): return ic('ruler', x, y + h / 2, h, rot=90, mid=True)
def tick(x, y, t, c=4, h=7): return [ln([[x, y - h], [x, y + h]], c, 2), tx(t, x, y - h - 13, c)]
def sw(x, y, w, h, color): return dict(swatch=[x, y, w, h], color=color)
def wheel(x, y, r=14, c=4): return [circ(x, y, r, c), dot(x, y, c, 3)]

# ---------- fluids (X1 to X4) ----------
def cyl(x, y, w, h, lo, hi, step, level, c=1, unit='cm³', num=True, minor=0):
    """A measuring cylinder standing at (x, y): a scale from lo to hi, liquid up to `level`. minor: small marks between."""
    Y = lambda v: y + 8 + (v - lo) / (hi - lo) * h
    out = [box(x, y + 8, w, Y(level) - y - 8, c), ln([[x, y + h + 22], [x, y + 8], [x + w, y + 8], [x + w, y + h + 22]], 4, 2.5), ln([[x - 2, y + 4], [x + w + 2, y + 4]], 4, 5)]
    n = round((hi - lo) / step)
    for i in range(n + 1):
        v = lo + i * step; out.append(ln([[x, Y(v)], [x + 11, Y(v)]], 4, 1.8))
        if num: out.append(tx(f'{v:g}', x - 6, Y(v) - 5, 4, 'end'))
        for k in range(1, minor):
            if i < n: out.append(ln([[x, Y(v + step * k / minor)], [x + 6, Y(v + step * k / minor)]], 4, 1))
    if num and unit: out.append(tx(unit, x - 6, y + h + 20, 4, 'end'))
    return out
def tank(x, y, w, h, level, c=1):
    """An open tank with liquid up to `level` above its floor."""
    return [box(x, y, w, level, c), ln([[x, y + h], [x, y], [x + w, y], [x + w, y + h]], 4, 3)]
