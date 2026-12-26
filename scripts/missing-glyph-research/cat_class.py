"""Sort each letter of each design into a construction. Writes classes.pkl and contact sheets sorted by class."""
import pickle, sys
from collections import Counter
from multiprocessing import Pool
import numpy as np
from scipy import ndimage
from pilot import row, length


class L:
    """One glyph; heights are given as shares of h (x-height or cap height)."""
    def __init__(s, g, h): s.p, s.h = g[0], h; X = [x for q in s.p for x, y in q]; Y = [y for q in s.p for x, y in q]; s.x0, s.x1, s.y0, s.y1 = min(X), max(X), min(Y) / h, max(Y) / h
    def r(s, f): return row(s.p, f * s.h + .013)
    def holes(s):
        n = 110; ys = np.linspace(s.y0 * s.h - 5, s.y1 * s.h + 5, n); st = ys[1] - ys[0]; w = int((s.x1 - s.x0) / st) + 5; xs = s.x0 + (np.arange(w) - 2) * st; M = np.zeros((n, w), bool)
        for i, y in enumerate(ys):
            for a, b in row(s.p, y + .013): M[i] |= (xs > a) & (xs < b)
        lab, k = ndimage.label(~M); out = []
        for i in range(1, k + 1):
            z = np.argwhere(lab == i)
            if z[:, 0].min() == 0 or z[:, 1].min() == 0 or z[:, 1].max() == w - 1 or z[:, 0].max() == n - 1 or len(z) < 5: continue
            Y, X = ys[z[:, 0]] / s.h, xs[z[:, 1]]; lo = []
            for c in np.unique(z[:, 1]): lo.append((xs[c], ys[z[z[:, 1] == c, 0].min()]))
            out.append(dict(area=len(z) * st * st, lo=Y.min(), hi=Y.max(), floor=np.array(lo)))
        return sorted(out, key=lambda o: -o["area"])


def ends(g, f0=.45, f=.025):
    """How far the foot reaches left and right of the stem, in stem widths; the lean is taken off by the caller."""
    a, b = g.r(f0), g.r(f)
    return a, b


def classify(d):
    G, xh, cap, lean = d["G"], d["xh"], d["cap"], d["lean"]; o = {}
    lo = lambda c: L(G[c], xh); up = lambda c: L(G[c], cap)
    def foot(g, h, right=True):
        """none, serif (on the line) or tail (lifts off), at the right end; lean taken off"""
        q = g.r(.32)
        if not q: return None
        a, b = q[-1]; w = b - a; sh = lambda f: lean * h * (.32 - f)
        E = [(f, g.r(f)) for f in (.012, .03, .06, .1, .14, .18)]; e = [(z[-1][1] + sh(f) - b) / w for f, z in E if z]
        if not e: return None
        m = max(e)
        return "no tail" if m < .3 else "serif" if e[0] > m - .2 else "tail"
    if not d["sc"]:
        g = lo("a"); H = g.holes()
        o["a: storeys"] = None if not H else "one-storey" if H[0]["hi"] > .76 else "two-storey"
        o["a: foot"] = foot(g, xh)
        g = lo("g"); H = [h for h in g.holes() if h["area"] > .004 * xh * xh]; q = g.r(-.08)
        o["g: storeys"] = "two-storey" if len(H) > 1 and min(h["hi"] for h in H) < .25 else "one-storey"
        g = lo("y"); gap = lambda f: (lambda q: q[1][0] - q[0][1] if len(q) == 2 else 0)(g.r(f)); o["y: form"] = "u-form" if gap(.8) and gap(.3) / gap(.8) > .72 else "v-form"
        g = lo("k"); o["k: joint"] = "loop" if any(h["lo"] > .2 and h["hi"] < 1.1 and h["area"] > .004 * xh * xh for h in g.holes()) else joint(g)
        o["f: foot"] = "descends" if lo("f").y0 < -.12 else "on the line"
        o["t: foot"] = "straight" if foot(lo("t"), xh) == "no tail" else "curved"
        g = lo("l"); q, z = g.r(.5), g.r(.025)
        if len(q) == 1 and z:
            w = q[0][1] - q[0][0]; s = lean * xh * .475; l, r = (q[0][0] - s - z[0][0]) / w, (z[-1][1] + s - q[0][1]) / w; k = foot(g, xh)
            o["l: foot"] = "serif both sides" if l > .25 and r > .25 else "tail" if k in ("tail", "serif") else "plain"
        g = lo("e"); H = g.holes()
        if H:
            f = H[0]["floor"]; n = len(f); f = f[n // 5:n - n // 5] if n > 6 else f; k = np.polyfit(f[:, 0], f[:, 1], 1)[0] if len(f) > 2 else 0; o["e: bar"] = "slanted" if k > .12 else "level"
        g = lo("u"); q, z = g.r(.5), g.r(.02); o["u: right stem"] = None if len(q) != 2 or not z else "ends on the line" if z[-1][1] + lean * xh * .48 > q[-1][1] - .35 * (q[-1][1] - q[-1][0]) else "none, only the curve"
        for c in "vw":
            g = lo(c); gp = lambda f: (lambda q: q[1][0] - q[0][1] if len(q) >= 2 else 0)(g.r(f)); o[c + ": form"] = "round" if gp(.85) and gp(.25) / gp(.85) > .6 else "pointed"
        o["w: middle"] = middle(lo("w"))
    g, O = up("Q"), up("O"); HO, HQ = O.holes(), g.holes()
    if HO: o["Q: tail"] = "enters the bowl" if not HQ or HQ[0]["area"] < .955 * HO[0]["area"] else "outside the bowl"
    g = up("R"); c = [(lambda q: (q[-1][0] + q[-1][1]) / 2 + lean * cap * (.34 - f) if len(q) > 1 else None)(g.r(f)) for f in (.12, .23, .34)]
    if None not in c:
        dx, bend = (c[0] - c[2]) / cap, (c[1] - (c[0] + c[2]) / 2) / cap; o["R: leg"] = "upright" if dx < .055 else "curved" if abs(bend) > .012 else "straight, slanting"
    g = up("J"); o["J: foot"] = "descends" if g.y0 < -.08 else "on the line"
    q, z = g.r(.6), g.r(.965); o["J: top"] = None if not q or not z else "bar or serif" if length(z) > 1.45 * (q[-1][1] - q[-1][0]) else "plain"
    g = up("G"); q = [g.r(f) for f in np.arange(.2, .5, .02)]; w = [z[-1][1] - z[-1][0] for z in q if len(z) > 1]; s = [z for z in (g.r(.012), g.r(.03)) if len(z) > 1]
    o["G: bar"] = None if not w else "bar" if max(w) > 1.7 * np.median(w[:4]) or max(w) > .22 * cap else "no bar"
    o["G: spur"] = "spur" if s else "none"
    o["K: joint"] = joint(up("K"))
    g = up("M"); e = [(f, g.r(f)) for f in (.2, .8)]; sp = (e[1][1][0][0] - e[0][1][0][0] - lean * cap * .6) / cap if e[0][1] and e[1][1] else 0; o["M: sides"] = "splayed" if sp > .035 else "upright"
    X = (g.x0 + g.x1) / 2; m = lambda f: any(a < X + lean * cap * (f - .5) + .16 * (g.x1 - g.x0) and b > X + lean * cap * (f - .5) - .16 * (g.x1 - g.x0) for a, b in g.r(f)); o["M: middle"] = "down to the line" if m(.05) else "stops above"
    o["W: middle"] = middle(up("W"))
    g = up("1"); q, z = g.r(.45), g.r(.02); o["1: foot"] = None if not q or not z else "serif" if length(z) > 1.6 * length(q) else "plain"
    o["figures"] = "old-style" if up("0").y1 < .86 or up("4").y0 < -.09 else "lining"
    o["4: top"] = "closed" if up("4").holes() else "open"
    g = up("3"); q = [z for z in (g.r(g.y1 - .035),) if z]; o["3: top"] = None if not q else "flat" if length(q[0]) > .62 * (g.x1 - g.x0) else "round"
    H = up("0").holes(); o["0: inside"] = "slash or dot" if len(H) > 1 or any(len(up("0").r(f)) > 2 for f in (.5,)) else "empty"
    return d["id"], o


def joint(g):
    """Where the leg starts: at the stem, or further out on the arm."""
    q = g.r(.12)
    if len(q) < 2: return None
    last = None
    for f in np.arange(.1, .75, .01):
        z = g.r(f)
        if len(z) >= 2: last = (f, z)
        else: break
    if last is None: return None
    # highest part of the space between stem and leg: how far from the stem's edge
    f, z = last; e = None
    a = [(f2, g.r(f2)) for f2 in np.arange(.1, f + .001, .01)]; st = np.polyfit([v for v, z in a if len(z) > 1], [z[0][1] for v, z in a if len(z) > 1], 1) if len(a) > 3 else (0, z[0][1])
    e0 = np.median([z[0][1] for v, z in a[:max(3, len(a) // 2)]])
    mid = (z[0][1] + z[1][0]) / 2; base = np.polyval(np.polyfit([v for v, z in a[2:max(6, len(a) // 2)]], [z[0][1] for v, z in a[2:max(6, len(a) // 2)]], 1), f) if len(a) > 8 else e0
    return "leg from the arm" if (mid - base) / g.h > .055 else "both at the stem"


def middle(g):
    H = g.holes(); X = (g.x0 + g.x1) / 2; W = g.x1 - g.x0
    if any(.25 < h["hi"] for h in H if h["area"] > .002 * g.h * g.h): return "crossed"
    t = max((y / g.h for q in g.p for x, y in q if abs(x - X) < .17 * W and any(a <= x + 1 and b >= x - 1 for a, b in row(g.p, y - .02 * g.h))), default=0)
    return "full height" if t > .93 else "shorter"


def draw(a):
    n, part = a
    from look import patch, plt
    D = {r["id"]: r for r in pickle.load(open("designs2.pkl", "rb"))}; C = pickle.load(open("classes.pkl", "rb")); K = 36
    rows = []
    for key in part:
        c = key[0] if key != "figures" else "4"; val = {}
        for i, o in C.items():
            if key in o: val.setdefault(str(o[key]), []).append(i)
        for v, ids in sorted(val.items(), key=lambda z: -len(z[1])): rows += [(key, v, c, ids[j:j + K], j == 0, len(ids)) for j in range(0, len(ids), K)]
    f, ax = plt.subplots(len(rows), K, figsize=(21, .62 * len(rows)));
    for x in ax.flat: x.axis("off")
    for line, (key, v, c, ids, first, m) in zip(ax, rows):
        if first: line[0].text(0, 1.02, f"{key} = {v} ({m})", transform=line[0].transAxes, fontsize=9, color="#b00000")
        for x, i in zip(line, ids):
            r = D[i]; p = r["G"][c][0]; k = 700 / r["cap"]; X = [u * k for q in p for u, w in q]; m2 = (min(X) + max(X)) / 2; x.add_patch(patch([[(u * k, w * k) for u, w in q] for q in p], 0, fc="black"))
            lo, hi = (-260, 760) if c in "agykftleuvwQJ4" else (-60, 740); hw = max((hi - lo) / 2 * .8, (max(X) - min(X)) / 2 + 10); x.set_xlim(m2 - hw, m2 + hw); x.set_ylim(lo, hi); x.set_aspect("equal"); x.text(.0, .0, str(i), transform=x.transAxes, fontsize=5, color="#0060c0")
    f.subplots_adjust(.002, .002, .998, .985, .02, .32); f.savefig(f"cls_{n}.png", dpi=72)


if __name__ == "__main__":
    D = pickle.load(open("designs2.pkl", "rb"))
    with Pool(8) as p:
        C = dict(p.map(classify, D, chunksize=2)); pickle.dump(C, open("classes.pkl", "wb"))
        ks = list(dict.fromkeys(k for o in C.values() for k in o)); parts = [ks[i:i + 4] for i in range(0, len(ks), 4)]
        for k in ks: print(k, dict(Counter(str(o.get(k)) for o in C.values() if k in o)))
        p.map(draw, list(enumerate(parts)), chunksize=1)
    print([(i, q) for i, q in enumerate(parts)])
