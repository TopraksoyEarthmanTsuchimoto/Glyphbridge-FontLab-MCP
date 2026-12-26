"""Pilot: hide a letter, rebuild it from the font's other letters, compare with the designer's. Offline, read only."""
import glob, hashlib, os, sys, statistics as st
from multiprocessing import Pool
import numpy as np
from fontTools.ttLib import TTFont, TTCollection
from fontTools.pens.recordingPen import DecomposingRecordingPen
from fontTools.pens.basePen import BasePen

LC = "abcdefghijklmnopqrstuvwxyz"
UC = LC.upper()
ROWS = 80


class Flat(BasePen):
    """Flatten to polygons."""
    def __init__(self, gs):
        super().__init__(gs); self.polys = []
    def _moveTo(self, p): self.cur = [p]
    def _lineTo(self, p): self.cur.append(p)
    def _curveToOne(self, a, b, c):
        p = self.cur[-1]
        for i in range(1, 13):
            t = i / 12; u = 1 - t
            self.cur.append(tuple(u**3*p[k] + 3*u*u*t*a[k] + 3*u*t*t*b[k] + t**3*c[k] for k in (0, 1)))
    def _closePath(self): self.polys.append(self.cur)
    def _endPath(self): self.polys.append(self.cur)


def row(polys, y):
    """Non-zero winding ink intervals on the line y."""
    xs = []
    for p in polys:
        for (x0, y0), (x1, y1) in zip(p, p[1:] + p[:1]):
            if (y0 <= y) != (y1 <= y):
                xs.append((x0 + (y - y0) * (x1 - x0) / (y1 - y0), 1 if y1 > y0 else -1))
    xs.sort(); out = []; w = 0
    for x, d in xs:
        if w == 0: a = x
        w += d
        if w == 0 and x > a: out.append((a, x))
    return out


def length(iv): return sum(b - a for a, b in iv)


def union(iv):
    out = []
    for a, b in sorted(iv):
        if out and a <= out[-1][1]: out[-1] = (out[-1][0], max(b, out[-1][1]))
        else: out.append((a, b))
    return out


def common(p, q):
    return sum(max(0, min(b, d) - max(a, c)) for a, b in p for c, d in q)


def diff(rows_a, rows_b):
    """Mismatched area as a share of b's ink."""
    s = sum(length(a) + length(b) - 2 * common(a, b) for a, b in zip(rows_a, rows_b))
    return s / sum(length(b) for b in rows_b)


def shift(iv, d): return [(a + d, b + d) for a, b in iv]
def turn(iv): return [(-b, -a) for a, b in reversed(iv)]


class G:
    def __init__(self, polys, adv, k):
        self.p = [[(x * k, y * k) for x, y in q] for q in polys]
        self.adv = adv * k
        X = [x for q in self.p for x, y in q]; Y = [y for q in self.p for x, y in q]
        self.x0, self.x1, self.y0, self.y1 = min(X), max(X), min(Y), max(Y)
    def r(self, y): return row(self.p, y)


def load(args):
    path, idx = args
    try:
        f = TTCollection(path).fonts[idx] if path.lower().endswith("ttc") else TTFont(path)
        cm = f.getBestCmap()
        if not all(ord(c) in cm for c in LC + UC): return None
        if abs(f["post"].italicAngle) > 0.5 or f["head"].macStyle & 2: return None
        if f["post"].isFixedPitch: return None
        fam = f["name"].getBestFamilyName() or path
        gs = f.getGlyphSet(); k = 1000 / f["head"].unitsPerEm; g = {}
        for c in LC + UC:
            pen = Flat(gs); gs[cm[ord(c)]].draw(pen)
            if not pen.polys: return None
            g[c] = G(pen.polys, gs[cm[ord(c)]].width, k)
        return analyse(fam, os.path.basename(path), g)
    except Exception as e:
        return ("ERR", os.path.basename(path), repr(e)[:90])


def stems(g, y):
    iv = g.r(y)
    return (iv[0][1] - iv[0][0], iv[-1][1] - iv[-1][0], iv[0][0], iv[-1][1]) if iv else None


def analyse(fam, file, g):
    xh = g["x"].y1; cap = g["H"].y1; asc = g["l"].y1; desc = g["p"].y0
    mid = xh * 0.45
    # script and all-caps fonts: n and H must show two uprights, l and p one, small letters must be small
    if len(g["n"].r(mid)) != 2 or len(g["H"].r(cap * .25)) != 2 or len(g["l"].r(mid)) != 1: return None
    if not (0.3 < xh / cap < 0.9) or desc > -60: return None
    l = g["l"]; lm = l.r(mid)[0]; lb = l.r(asc * .02)
    serif = bool(lb) and length(lb) > 1.6 * (lm[1] - lm[0])
    ys = lambda t: [t.y0 + (i + .5) * (t.y1 - t.y0) / ROWS for i in range(ROWS)]
    out = {}

    def job(name, build, ymid):
        """build(y) -> intervals. Compared after lining up the left upright's (or ink's) edge at ymid."""
        t = g[name]; Y = ys(t); T = [t.r(y) for y in Y]; D = [build(y) for y in Y]
        a, b = build(ymid), t.r(ymid)
        if not a or not b: return
        A = shift_all(D, -a[0][0]); B = shift_all(T, -b[0][0])
        out[name] = dict(D=A, T=B, wd=a[-1][1] - a[0][0], wt=b[-1][1] - b[0][0],
                         sl=a[0][1] - a[0][0], sr=a[-1][1] - a[-1][0], plain=diff(A, B))

    n, p, d = g["n"], g["p"], g["d"]
    nm = n.r(mid); off = nm[0][0] - lm[0]
    # h: n below, the stem of l above; the joint where n's own left upright ends
    job("h", lambda y: n.r(y) if y < xh * .8 else union(n.r(y) + shift(l.r(y), off)) if y < n.y1 else shift(l.r(y), off), mid)
    job("u", lambda y: turn(n.r(xh - y)), mid)
    job("d", lambda y: turn(p.r(xh - y)), mid)
    pm, dm = p.r(mid), d.r(mid)
    if pm and dm:
        # q: d's bowl and stem, p's descender under d's stem
        o2 = dm[-1][1] - pm[0][1]
        job("q", lambda y: d.r(y) if y >= 0 else shift(p.r(y), o2), mid)
    step = nm[1][0] - nm[0][0]
    job("m", lambda y: union(n.r(y) + shift(n.r(y), step)), mid)
    F, L = g["F"], g["L"]; Fm, Lm = F.r(cap * .25), L.r(cap * .5)
    if Fm and Lm:
        o3 = Fm[0][0] - Lm[0][0]
        job("E", lambda y: shift(L.r(y), o3) if y < cap * .3 else F.r(y), cap * .25)
        # width of E is judged on its lowest arm, not on the upright
        e = out.get("E")
        if e:
            wa = max((r[-1][1] for r in e["D"] if r), default=0); wt = max((r[-1][1] for r in e["T"] if r), default=0)
            e.update(wd=wa, wt=wt, sr=0)
    widths = [g[c].adv for c in LC + UC]
    return dict(fam=fam, file=file, serif=serif, jobs=out, adv=widths,
                lsb=[g[c].x0 for c in LC + UC], stem=lm[1] - lm[0])


def shift_all(rows, d): return [shift(r, d) for r in rows]


def warp(rows, wd, sl, sr, ratio):
    """Stretch between the two uprights only; the uprights keep their thickness."""
    a, b = sl, wd - sr; new = wd * ratio; k = (new - sr - a) / (b - a) if b - a > 5 else 1
    f = lambda x: x if x <= a else a + (x - a) * k if x <= b else x + new - wd
    return [[(f(p), f(q)) for p, q in r] for r in rows]


def half(fam): return hashlib.md5(fam.split()[0].lower().encode()).digest()[0] % 2


def bymed(pairs):
    """Each family once: the median within it, then the list over families."""
    d = {}
    for fam, v in pairs: d.setdefault(fam.split()[0].lower(), []).append(v)
    return {k: st.median(v) for k, v in d.items()}


def show(x): return f"{np.median(x):6.1f} (quartiles {np.percentile(x,25):.1f}-{np.percentile(x,75):.1f}, n={len(x)})"


if __name__ == "__main__":
    dirs = [r"C:\Windows\Fonts", os.path.expandvars(r"%LOCALAPPDATA%\Microsoft\Windows\Fonts")]
    files = sorted(f for d in dirs for f in glob.glob(d + r"\*") if f.lower().endswith((".ttf", ".otf", ".ttc")))
    tasks = []
    for f in files:
        if f.lower().endswith("ttc"):
            try: tasks += [(f, i) for i in range(len(TTCollection(f).fonts))]
            except Exception: pass
        else: tasks.append((f, 0))
    with Pool(8) as pool: res = pool.map(load, tasks, chunksize=4)
    err = [r for r in res if isinstance(r, tuple)]; R = [r for r in res if isinstance(r, dict)]
    print(len(tasks), "fonts;", len(R), "usable;", len(err), "errors", err[:3])
    train = [r for r in R if half(r["fam"])]; test = [r for r in R if not half(r["fam"])]
    fams = lambda S: len({r["fam"].split()[0].lower() for r in S})
    print("families: tuning", fams(train), "testing", fams(test))
    print("\nSHAPE: mismatched area, % of the letter's ink; test families")
    errs = {}
    for t in "hudqmE":
        for kind in (False, True):
            tr = bymed((r["fam"], r["jobs"][t]["wt"] / r["jobs"][t]["wd"]) for r in train if r["serif"] == kind and t in r["jobs"])
            if not tr: continue
            ratio = st.median(tr.values())
            P, C, O = [], [], []
            for r in test:
                if r["serif"] != kind or t not in r["jobs"]: continue
                j = r["jobs"][t]
                P.append((r["fam"], 100 * j["plain"]))
                C.append((r["fam"], 100 * diff(warp(j["D"], j["wd"], j["sl"], j["sr"], ratio), j["T"])))
                O.append((r["fam"], 100 * diff(warp(j["D"], j["wd"], j["sl"], j["sr"], j["wt"] / j["wd"]), j["T"])))
            p, c, o = (list(bymed(z).values()) for z in (P, C, O))
            if not p: continue
            pd, cd = bymed(P), bymed(C)
            better = sum(cd[k] < pd[k] - .1 for k in pd); worse = sum(cd[k] > pd[k] + .1 for k in pd)
            print(f"{t} {'serif' if kind else 'sans '} ratio {ratio:.3f}  plain {show(p)}  corrected {show(c)}  true width known {show(o)}  better/worse {better}/{worse}")
            errs.setdefault(t, {}).update({r["file"]: r["jobs"][t]["plain"] for r in test if t in r["jobs"]})
    print("\nCan a font test itself? rank correlation of plain error between letters, test fonts")
    from scipy.stats import spearmanr
    ks = list(errs)
    for i, a in enumerate(ks):
        print(a, "  ".join(f"{b}:{spearmanr(*zip(*[(errs[a][f], errs[b][f]) for f in errs[a] if f in errs[b]]))[0]:.2f}" for b in ks if b != a))
    print("\nNUMBERS: error in thousandths of the em; test families")
    for what in ("adv", "lsb"):
        A = np.array([r[what] for r in train]); B = np.array([r[what] for r in test])
        w = np.array([1 / sum(q["fam"].split()[0].lower() == r["fam"].split()[0].lower() for q in train) for r in train])
        E0, E1, E2 = [], [], []
        for i in range(52):
            same = [k for k in (range(26) if i < 26 else range(26, 52)) if k != i]
            # the average font's proportions, scaled to this font's other letters of the case
            sa, sb = A[:, same].mean(1), B[:, same].mean(1)
            if what == "adv":
                E0.append(np.abs(B[:, i] - np.average(A[:, i] / sa, weights=w) * sb))
            else:
                E0.append(np.abs(B[:, i] - np.average(A[:, i] - sa, weights=w) - sb))
            oth = [k for k in range(52) if k != i]
            for lam, E in ((30.0, E1), (300.0, E2)):
                mu, my = np.average(A[:, oth], axis=0, weights=w), np.average(A[:, i], weights=w)
                X = (A[:, oth] - mu); W = w[:, None]
                scale = X.var() + 1e-9
                beta = np.linalg.solve(X.T @ (W * X) + lam * scale * np.eye(len(oth)) * w.mean(), X.T @ (w * (A[:, i] - my)))
                E.append(np.abs(B[:, i] - (my + (B[:, oth] - mu) @ beta)))
        for nm, E in (("average proportions", E0), ("all other letters, light", E1), ("all other letters, strong", E2)):
            E = np.array(E)
            fam = bymed((r["fam"], float(np.median(E[:, j]))) for j, r in enumerate(test))
            per = sorted(((float(np.median(list(bymed((r["fam"], float(E[i, j])) for j, r in enumerate(test)).values()))), (LC + UC)[i]) for i in range(52)), reverse=True)
            print(what, nm, show(list(fam.values())), "worst:", " ".join(f"{c}{v:.0f}" for v, c in per[:6]))
