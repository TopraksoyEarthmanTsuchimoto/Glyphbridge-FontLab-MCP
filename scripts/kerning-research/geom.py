import sys, os, json, string, statistics as st
sys.path.insert(0, os.path.dirname(__file__))
from kern_lib import *
from fontTools.pens.basePen import BasePen

D = r"C:\Windows\Fonts"
FONTS = ["MinionPro-Regular.otf", "AGaramondPro-Regular.otf", "ACaslonPro-Regular.otf", "ChaparralPro-Regular.otf", "NotoSerif-Regular.ttf",
         "MyriadPro-Regular.otf", "calibri.ttf", "NotoSans-Regular.ttf", "Rubik-Regular.ttf", "verdana.ttf"]
real = json.load(open("pairs10.json"))


class Flat(BasePen):
    def __init__(self, gs):
        super().__init__(gs)
        self.segs = []
        self.cur = None
        self.start = None

    def _moveTo(self, p):
        self.cur = self.start = p

    def _lineTo(self, p):
        self.segs.append((self.cur, p)); self.cur = p

    def _curveToOne(self, a, b, c):
        p0 = self.cur
        prev = p0
        for i in range(1, 11):
            t = i / 10; u = 1 - t
            q = (u**3 * p0[0] + 3 * u * u * t * a[0] + 3 * u * t * t * b[0] + t**3 * c[0],
                 u**3 * p0[1] + 3 * u * u * t * a[1] + 3 * u * t * t * b[1] + t**3 * c[1])
            self.segs.append((prev, q)); prev = q
        self.cur = c

    def _qCurveToOne(self, a, c):
        p0 = self.cur; prev = p0
        for i in range(1, 9):
            t = i / 8; u = 1 - t
            q = (u * u * p0[0] + 2 * u * t * a[0] + t * t * c[0], u * u * p0[1] + 2 * u * t * a[1] + t * t * c[1])
            self.segs.append((prev, q)); prev = q
        self.cur = c

    def _closePath(self):
        if self.cur != self.start:
            self.segs.append((self.cur, self.start))

    _endPath = _closePath


def profile(gs, name, ys):
    pen = Flat(gs)
    gs[name].draw(pen)
    L, R = [], []
    for y in ys:
        xs = []
        for (x0, y0), (x1, y1) in pen.segs:
            if (y0 <= y < y1) or (y1 <= y < y0):
                xs.append(x0 + (y - y0) * (x1 - x0) / (y1 - y0))
        if xs:
            L.append(min(xs)); R.append(max(xs))
        else:
            L.append(None); R.append(None)
    return L, R


def run(fn, clips=(120, 200, 320)):
    f = load(os.path.join(D, fn))
    upm = f["head"].unitsPerEm
    s = 1000.0 / upm
    gs = f.getGlyphSet()
    cmap = f.getBestCmap()
    os2 = f["OS/2"]
    xh = (getattr(os2, "sxHeight", 0) or 500 * upm / 1000)
    ch = (getattr(os2, "sCapHeight", 0) or 700 * upm / 1000)
    step = max(1, int(upm / 100))
    ys = list(range(0, int(ch) + 1, step))
    prof = {}
    adv = {}
    for c in string.ascii_letters:
        g = cmap[ord(c)]
        prof[c] = profile(gs, g, ys)
        adv[c] = f["hmtx"][g][0]
    top = {c: max((i for i, v in enumerate(prof[c][0]) if v is not None), default=-1) for c in prof}
    ref = {}
    res = {}
    for clip in clips:
        def gap(a, b):
            top_i = min(top[a], top[b])
            if top_i < 0:
                return None
            tot = 0; n = 0
            for i in range(top_i + 1):
                ra, lb = prof[a][1][i], prof[b][0][i]
                if ra is None or lb is None:
                    g = clip * upm / 1000
                else:
                    g = (adv[a] - ra) + lb
                tot += min(g, clip * upm / 1000); n += 1
            return tot / n * s
        base = st.median([gap(a, b) for a in "HEIL" for b in "HEIL"] + [gap(a, b) for a in "nmhr" for b in "nmhu"])
        res[clip] = {(a, b): base - gap(a, b) if gap(a, b) is not None else None for a in string.ascii_letters for b in string.ascii_letters}
    return res, real[fn]


def corr(x, y):
    mx, my = st.mean(x), st.mean(y)
    num = sum((a - mx) * (b - my) for a, b in zip(x, y)); den = (sum((a - mx) ** 2 for a in x) * sum((b - my) ** 2 for b in y)) ** .5
    return num / den if den else 0


for fn in FONTS:
    res, rl = run(fn)
    out = []
    for clip, pr in res.items():
        ks = [(k, v) for k, v in rl.items() if v and pr.get((k[0], k[1])) is not None]
        pv = [pr[(k[0], k[1])] for k, v in ks]
        av = [v for k, v in ks]
        r = corr(pv, av)
        # best linear scale
        sc = sum(p * a for p, a in zip(pv, av)) / sum(p * p for p in pv)
        strong = [(p, a) for p, a in zip(pv, av) if a <= -20]
        sign = sum(1 for p, a in strong if p < 0) / max(1, len(strong))
        pred_strong = [(k, pr[k]) for k in pr if pr[k] is not None and pr[k] * sc <= -40]
        prec = sum(1 for k, v in pred_strong if rl.get(k[0] + k[1])) / max(1, len(pred_strong))
        act_strong = [k for k, v in rl.items() if v <= -40]
        rec = sum(1 for k in act_strong if pr.get((k[0], k[1])) is not None and pr[(k[0], k[1])] * sc <= -20) / max(1, len(act_strong))
        out.append(f"clip{clip}: r={r:.2f} scale={sc:.2f} sign={sign:.2f} prec={prec:.2f} rec={rec:.2f} n={len(ks)}")
    print(fn[:16], " | ".join(out))
