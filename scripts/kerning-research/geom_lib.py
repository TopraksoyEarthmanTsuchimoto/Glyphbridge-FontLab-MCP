import sys, os, json, string, statistics as st
sys.path.insert(0, os.path.dirname(__file__))
from kern_lib import *
from fontTools.pens.basePen import BasePen

D = r"C:\Windows\Fonts"
FONTS = ["MinionPro-Regular.otf", "AGaramondPro-Regular.otf", "ACaslonPro-Regular.otf", "ChaparralPro-Regular.otf", "NotoSerif-Regular.ttf",
         "MyriadPro-Regular.otf", "calibri.ttf", "NotoSans-Regular.ttf", "Rubik-Regular.ttf", "verdana.ttf"]


BASES = {}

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


def run(fn, real, clips=(120,200,320)):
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
    prof = {}; adv = {}
    letters = [c for c in string.ascii_letters if ord(c) in cmap]
    for c in letters:
        g = cmap[ord(c)]
        prof[c] = profile(gs, g, ys); adv[c] = f["hmtx"][g][0]
    top = {c: max((i for i, v in enumerate(prof[c][0]) if v is not None), default=-1) for c in prof}
    res = {}
    def mk(clip):
        def gap(a, b):
            top_i = min(top[a], top[b])
            if top_i < 0: return None
            tot = 0
            for i in range(top_i + 1):
                ra, lb = prof[a][1][i], prof[b][0][i]
                g = clip * upm / 1000 if (ra is None or lb is None) else (adv[a] - ra) + lb
                tot += min(g, clip * upm / 1000)
            return tot / (top_i + 1) * s
        return gap
    for clip in clips:
        gap = mk(clip)
        refs = [gap(a, b) for a in "HEIL" for b in "HEIL" if a in prof and b in prof] + [gap(a, b) for a in "nmhr" for b in "nmhu" if a in prof and b in prof]
        refs = [r for r in refs if r is not None]
        base = st.median(refs) if refs else 0
        BASES[clip] = base
        res[clip] = {(a, b): (base - gap(a, b) if gap(a, b) is not None else None) for a in letters for b in letters}
    return res, None

def corr(x, y):
    mx, my = st.mean(x), st.mean(y)
    num = sum((a - mx) * (b - my) for a, b in zip(x, y)); den = (sum((a - mx) ** 2 for a in x) * sum((b - my) ** 2 for b in y)) ** .5
    return num / den if den else 0
