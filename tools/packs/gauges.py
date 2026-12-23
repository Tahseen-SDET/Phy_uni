"""Readable instrument scales for the Toolkit weeks (stage 4e): a vernier scale and a screw gauge, each as a still figure
at a chosen reading and as an explorable figure with a slider. Subject-neutral: any subject's packs can use them.
The vernier has 10 divisions in 9 mm (least count 0.1 mm = 0.01 cm). The screw gauge has a pitch of 0.5 mm and 50
divisions on its thimble (least count 0.01 mm). Both are drawn enlarged, so that a 0.1 mm step can be seen."""
import math
from lib import DIAG, EXPLORE

def _line(pts, c=4, w=1.6, show=None):
    d = dict(line=pts, c=c, w=w)
    if show is not None: d["show"] = show
    return d

def _text(t, at, c=4, size=None, anchor=None, show=None):
    d = dict(text=t, at=at, c=c)
    if size: d["size"] = size
    if anchor: d["anchor"] = anchor
    if show is not None: d["show"] = show
    return d

# ---------- the vernier scale ----------
def vernier(cm, caption=None, alt=None, mark=False):
    """A vernier set at `cm` centimetres (which may be slightly below zero for a negative zero error)."""
    m = round(cm * 100) / 10          # millimetres
    a = math.floor(m + 1e-9); frac = round((m - a) * 10)
    items = [dict(box=[0, 0, 13, 3.0], c=4), dict(box=[round(m - a + 1 - 0.6, 3), -2.9, 10.2, 2.9], c=1, fill=True)]
    for k in range(14):
        n = a - 1 + k
        if n < 0: continue
        items.append(_line([[k, 0], [k, 1.7 if n % 10 == 0 else 1.2 if n % 5 == 0 else 0.8]]))
        if n % 10 == 0 and 0.3 < k < 12.8: items.append(_text(str(n // 10), [k, 2.0]))
    v0 = m - a + 1
    for j in range(11):
        items.append(_line([[round(v0 + 0.9 * j, 3), 0], [round(v0 + 0.9 * j, 3), -1.3 if j % 5 == 0 else -0.8]], c=1))
        if j % 5 == 0: items.append(_text(str(j), [round(v0 + 0.9 * j, 3), -2.4], c=1))
    if mark: items.append(dict(arrow=[[round(v0 + 0.9 * frac, 3), -4.3], [round(v0 + 0.9 * frac, 3), -3.0]], c=2))
    return DIAG([-0.3, -4.4 if mark else -3.1, 13.3, 3.1], items,
                alt or ("An enlarged vernier. " + (f"The vernier's 0 is {'level with' if frac == 0 else 'just past'} the {a / 10:.1f} cm mark of the main scale" if a >= 0 else "The vernier's 0 is just to the left of the main scale's 0")
                        + f", and vernier mark {frac} lines up with a main-scale mark."),
                caption=caption, w=340, h=140 if mark else 125, stretch=True)

def vernier_explore(title, text, start=2.36):
    A = "floor(10*x+0.000001)"
    F = f"(10*x-{A})"
    items = [dict(box=[0, 0, 13, 3.0], c=4), dict(box=[f"={F}+0.4", -2.9, 10.2, 2.9], c=1, fill=True)]
    for k in range(14):
        n = f"({A}-1+{k})"
        items += [_line([[k, 0], [k, 0.8]]), _line([[k, 0], [k, 1.2]], show=f"=0.5-({n}-5*floor({n}/5))"), _line([[k, 0], [k, 1.7]], show=f"=0.5-({n}-10*floor({n}/10))")]
        if 1 <= k <= 12: items.append(_text("{%s/10}" % n, [k, 2.0], show=f"=0.5-({n}-10*floor({n}/10))"))
    for j in range(11):
        at = f"={F}+1+{round(0.9 * j, 2)}"
        items.append(_line([[at, 0], [at, -1.3 if j % 5 == 0 else -0.8]], c=1))
        if j % 5 == 0: items.append(_text(str(j), [at, -2.4], c=1))
    J = f"round(10*{F})"
    items.append(dict(arrow=[[f"={F}+1+0.9*{J}", -4.3], [f"={F}+1+0.9*{J}", -3.0]], c=2))
    return EXPLORE([("x", "Jaws open by", 1.0, 3.9, 0.01, start, "cm")],
                   DIAG([-0.3, -4.4, 13.3, 3.1], items, "An enlarged vernier. The main scale is above and the vernier scale below; an arrow points to the vernier mark that lines up with a main-scale mark.",
                        w=340, h=145, stretch=True),
                   readout=[("Main scale, just before the vernier's 0", f"{A}/10", "cm"), ("Vernier mark that lines up", J, ""), ("Reading", f"{A}/10+{J}*0.01", "cm")], title=title, text=text)

# ---------- the screw gauge ----------
def screw(mm, caption=None, alt=None):
    """A screw gauge set at `mm` millimetres (below zero for a negative zero error)."""
    h = math.floor(mm / 0.5 + 1e-6); D = round((mm - 0.5 * h) * 100); R = max(mm, 0)
    items = [dict(box=[-0.9, -4.4, round(R + 0.9, 3), 8.8], c=4), _line([[-0.9, 0], [round(R, 3), 0]], w=2)]
    for n in range(0, 11):
        if n <= R + 1e-6:
            items.append(_line([[n, 0], [n, 1.9]]))
            if n % 5 == 0 and R - n > 0.35: items.append(_text(str(n), [n, 2.5]))
        if n + 0.5 <= R + 1e-6: items.append(_line([[n + 0.5, 0], [n + 0.5, -1.9]]))
    items.append(dict(box=[round(R, 3), -7, 4.2, 14], c=1, fill=True))
    for i in range(-6, 7):
        n = (D + i) % 50
        items.append(_line([[round(R, 3), i], [round(R + (1.4 if n % 5 == 0 else 0.8), 3), i]], c=1))
        if n % 5 == 0: items.append(_text(str(n), [round(R + 2.3, 3), i - 0.4], c=1))
    return DIAG([-1.1, -7.2, 14.6, 7.2], items,
                alt or (("An enlarged screw gauge with its gap closed. " if abs(mm) < 0.1 else f"An enlarged screw gauge. The last millimetre mark showing on the sleeve is {h // 2}, "
                         + ("and one half-millimetre mark shows after it. " if h % 2 else "and no half-millimetre mark shows after it. ")) + f"Thimble division {D} is on the sleeve's line."),
                caption=caption, w=330, h=190, stretch=True)

def screw_explore(title, text, start=5.78):
    H = "floor(r/0.5+0.000001)"; D = f"round(100*(r-0.5*{H}))"
    items = [dict(box=[-0.9, -4.4, "=r+0.9", 8.8], c=4), _line([[-0.9, 0], ["=r", 0]], w=2)]
    for n in range(0, 10):
        items += [_line([[n, 0], [n, 1.9]], show=f"=r-{n}+0.0001"), _line([[n + 0.5, 0], [n + 0.5, -1.9]], show=f"=r-{n + 0.5}+0.0001")]
        if n % 5 == 0: items.append(_text(str(n), [n, 2.5], show=f"=r-{n}-0.35"))
    items.append(dict(box=["=r", -7, 4.2, 14], c=1, fill=True))
    for i in range(-6, 7):
        n = f"({D}+{i}-50*floor(({D}+{i})/50))"; five = f"=0.5-({n}-5*floor({n}/5))"
        items += [_line([["=r", i], ["=r+0.8", i]], c=1), _line([["=r", i], ["=r+1.4", i]], c=1, show=five), _text("{%s}" % n, ["=r+2.3", i - 0.4], c=1, show=five)]
    return EXPLORE([("r", "Gap", 0, 9.99, 0.01, start, "mm")],
                   DIAG([-1.1, -7.2, 14.6, 7.2], items, "An enlarged screw gauge. As the gap opens, the thimble moves along the sleeve and turns, so its scale runs past the sleeve's line.", w=330, h=190, stretch=True),
                   readout=[("Sleeve", f"0.5*{H}", "mm"), ("Thimble division on the line", D, ""), ("Reading", f"0.5*{H}+0.01*{D}", "mm")], title=title, text=text)

# ---------- the whole instrument ----------
def callipers(caption=None):
    return DIAG([-0.4, -0.6, 15.4, 8.6], [
        dict(box=[0.6, 4.6, 12.6, 1.1], c=4), dict(line=[[0.6, 4.6], [0.6, 0.6], [1.5, 0.6], [2.0, 2.0], [2.0, 4.6]], c=4, w=2.5), dict(line=[[0.9, 5.7], [1.9, 7.6], [2.0, 5.7]], c=4, w=2.5),
        dict(box=[4.4, 3.7, 4.4, 0.9], c=1, fill=True), dict(line=[[4.4, 3.7], [4.4, 2.0], [4.9, 0.6], [5.8, 0.6], [5.8, 3.7]], c=1, w=2.5), dict(line=[[4.4, 5.7], [4.5, 7.6], [5.5, 5.7]], c=1, w=2.5),
        dict(circle=[3.2, 2.9, 1.2], c=3, fill=True), dict(line=[[13.2, 5.0], [14.8, 5.0]], c=2, w=3),
        _text("object", [3.2, 2.7], c=3, size=11), _text("outer jaws", [3.2, -0.2], c=4), _text("inner jaws", [3.2, 8.0], c=4), _text("main scale", [10.6, 6.3], c=4),
        _text("vernier scale", [6.2, 2.9], c=1, anchor="start"), _text("depth rod", [15.0, 4.0], c=2, anchor="end")],
        "Vernier callipers holding a round object between the outer jaws. Smaller inner jaws point up, the main scale runs along the bar, the vernier scale slides under it, and a thin depth rod sticks out at the far end.",
        caption=caption, w=340, h=200)

def whole_screw(caption=None):
    """The whole screw gauge, with its parts named."""
    P = lambda *a: [list(p) for p in a]
    return DIAG([0, 0, 340, 190], [
        dict(area=P([40, 128], [40, 60], [62, 22], [122, 10], [168, 30], [178, 72], [178, 108], [158, 108], [156, 76], [146, 46], [116, 34], [80, 42], [66, 68], [66, 128]), c=4),
        dict(line=P([40, 128], [40, 60], [62, 22], [122, 10], [168, 30], [178, 72], [178, 108], [158, 108], [156, 76], [146, 46], [116, 34], [80, 42], [66, 68], [66, 128], [40, 128]), c=4, w=2),
        dict(box=[66, 100, 12, 16], c=4, fill=True), dict(box=[98, 101, 60, 14], c=1, fill=True), dict(box=[78, 98, 20, 20], c=3, fill=True), dict(box=[158, 94, 64, 28], c=4, fill=True),
        _line([[166, 108], [222, 108]]), *[_line([[170 + 10 * k, 108], [170 + 10 * k, 117 if k % 5 == 0 else 114]]) for k in range(5)], *[_line([[175 + 10 * k, 108], [175 + 10 * k, 102]]) for k in range(5)],
        dict(box=[222, 84, 66, 48], c=1, fill=True), *[_line([[222, 90 + 9 * k], [234 if k == 2 else 230, 90 + 9 * k]], c=1) for k in range(5)], dict(box=[288, 96, 26, 24], c=2, fill=True), *[_line([[293 + 5 * k, 97], [293 + 5 * k, 119]], c=2, w=1.2) for k in range(4)],
        _text("object", [88, 74], c=3), _line([[88, 86], [88, 96]], c=3, w=1.4), _text("anvil", [44, 146], c=4), _line([[52, 142], [70, 118]], c=4, w=1.4), _text("spindle", [124, 146], c=1), _line([[126, 142], [126, 117]], c=1, w=1.4),
        _text("sleeve", [190, 146], c=4), _line([[190, 142], [190, 124]], c=4, w=1.4), _text("thimble", [255, 146], c=1), _text("ratchet", [302, 64], c=2), _line([[302, 78], [302, 93]], c=2, w=1.4), _text("frame", [112, 20], c=4)],
        "A whole screw gauge. A U-shaped frame holds the anvil at one end. The spindle comes in from the other end and grips a small object against the anvil. The sleeve carries the millimetre scale, the thimble turns round it, and a small ratchet is at the far end.",
        caption=caption, w=360, h=190)
