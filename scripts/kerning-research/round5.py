import sys, os, re, string
sys.path.insert(0, os.path.dirname(__file__))
import numpy as np
import learn as L
from kern_lib import *
import geom_lib as G

TEST = ["AdobeHebrew-Regular.otf", "AdobeDevanagari-Regular.otf", "AdobeArabic-Regular.otf", "YuGothR.ttc", "ReemKufi.ttf", "segoesc.ttf",
        "MesquiteStd.otf", "PoplarStd.otf", "impact.ttf", "pala.ttf", "CooperBlackStd.otf", "HoboStd.otf", "times.ttf", "arial.ttf", "KozMinPro-Regular.otf"]
DEV = list(L.old) + L.NEW
for fn in TEST:
    L.FEAT[fn] = L.features(fn); L.Y[fn] = L.vec(L.read_pairs(fn))
OPEN = [f for f in DEV if f.startswith(("NotoSerif", "NotoSans", "Rubik", "MiriamLibre", "Caladea", "DejaVu", "LinLibertine", "LinBiolinum", "Amiri", "FrankRuhl"))]
S = sum(L.Y[f] for f in OPEN); C = sum((L.Y[f] != 0).astype(float) for f in OPEN)


def prior(fn):
    n = len(OPEN); s, c = S, C
    if fn in OPEN:
        n -= 1; s = S - L.Y[fn]; c = C - (L.Y[fn] != 0)
    m = s / n; M = m.reshape(52, 52)
    return np.stack([m, c / n, np.repeat(M.mean(1), 52), np.tile(M.mean(0), 52)], 1)


def feats(fn):
    return np.concatenate([L.FEAT[fn][0], prior(fn)], 1)


F = {fn: feats(fn) for fn in DEV + TEST}


class GBM:
    def __init__(self, X, y, rounds=250, lr=0.06, depth=4, nbin=48, huber=25.0, seed=0):
        rng = np.random.default_rng(seed)
        self.edges = [np.unique(np.quantile(X[:, j], np.linspace(0, 1, nbin + 1)[1:-1])) for j in range(X.shape[1])]
        B = self.bin(X); n = len(y); self.base = 0.0; pred = np.zeros(n); self.trees = []; self.lr = lr
        for _ in range(rounds):
            g = np.clip(y - pred, -huber, huber)
            idx = rng.choice(n, n // 2, replace=False)
            tree = self.grow(B, g, idx, depth)
            self.trees.append(tree); pred += lr * self.apply(tree, B)

    def bin(self, X):
        return np.stack([np.searchsorted(e, X[:, j], side="right") for j, e in enumerate(self.edges)], 1).astype(np.int16)

    def grow(self, B, g, idx, depth):
        if depth == 0 or len(idx) < 100:
            return float(g[idx].mean()) if len(idx) else 0.0
        best = None; gi = g[idx]; tot = gi.sum(); n = len(idx)
        for j, e in enumerate(self.edges):
            if not len(e): continue
            b = B[idx, j]
            h = np.bincount(b, gi, minlength=len(e) + 1).cumsum()[:-1]; c = np.bincount(b, minlength=len(e) + 1).cumsum()[:-1]
            ok = (c >= 40) & (n - c >= 40)
            if not ok.any(): continue
            gain = np.where(ok, h ** 2 / np.maximum(c, 1) + (tot - h) ** 2 / np.maximum(n - c, 1), -1)
            k = int(gain.argmax())
            if best is None or gain[k] > best[0]: best = (gain[k], j, k)
        if best is None:
            return float(gi.mean())
        _, j, k = best; left = B[idx, j] <= k
        return (j, k, self.grow(B, g, idx[left], depth - 1), self.grow(B, g, idx[~left], depth - 1))

    def apply(self, t, B):
        out = np.empty(len(B))
        def rec(t, rows):
            if not isinstance(t, tuple): out[rows] = t; return
            j, k, a, b = t; m = B[rows, j] <= k; rec(a, rows[m]); rec(b, rows[~m])
        rec(t, np.arange(len(B))); return out

    def predict(self, X):
        B = self.bin(X); return sum(self.lr * self.apply(t, B) for t in self.trees)


def ridge(train):
    def D(fn):
        X = F[fn]; cols = [np.ones(len(X))] + [X[:, k] / 100 for k in range(9)]
        for k in (0, 1, 2): cols += [np.maximum(0, X[:, k] - t) / 100 for t in L.KN[k]]
        cols += [X[:, 0] * X[:, 6] / 1e4, X[:, 0] * X[:, 7] / 1e4, X[:, 3] * X[:, 4] / 1e4, X[:, 9] / 100, X[:, 10], np.maximum(0, -X[:, 9]) / 100, X[:, 10] * X[:, 0] / 100, X[:, 11] / 100, X[:, 12] / 100]
        return np.stack(cols, 1)
    A = np.concatenate([D(f)[L.FEAT[f][1]] for f in train]); y = np.concatenate([L.Y[f][L.FEAT[f][1]] for f in train])
    I = np.eye(A.shape[1]); I[0, 0] = 0; w = np.linalg.solve(A.T @ A + 10 * I, A.T @ y)
    return lambda fn: D(fn) @ w


def gbm(train, **kw):
    X = np.concatenate([F[f][L.FEAT[f][1]] for f in train]); y = np.concatenate([L.Y[f][L.FEAT[f][1]] for f in train])
    m = GBM(X, y, **kw)
    return lambda fn: m.predict(F[fn])


def family(fn):
    return re.split(r"[-._]", fn)[0]


fams = sorted({family(f) for f in DEV}); FOLD = {f: i % 5 for i, f in enumerate(fams)}


def const_of(train):
    return float(np.median(np.concatenate([L.Y[f][L.Y[f] != 0] for f in train])))


def score(fns, preds, const):
    R, P, E, CE, beat = [], [], [], [], 0
    for fn in fns:
        p = preds[fn]; g = L.metrics(fn, p); k = (L.Y[fn] != 0) & L.FEAT[fn][1]
        if g is None: continue
        R.append(g[0])
        if g[1] is not None: P.append(g[1])
        e = np.median(np.abs(L.Y[fn][k] - p[k])); c = np.median(np.abs(L.Y[fn][k] - const))
        E.append(e); CE.append(c); beat += e < c
    return dict(r=round(float(np.mean(R)), 3), topN=round(float(np.mean(P)), 3), err=round(float(np.mean(E)), 1), const=round(float(np.mean(CE)), 1), beats=f"{beat}/{len(E)}")


# ---------- classes from side shapes ----------
def sides(fn):
    f = load(os.path.join(L.D, fn)); upm = f["head"].unitsPerEm; s = 1000.0 / upm
    gs = f.getGlyphSet(); cmap = f.getBestCmap(); ys = list(range(int(-0.3 * upm), int(1.0 * upm), max(1, int(upm / 100))))
    out = {}
    for c in string.ascii_letters:
        if ord(c) not in cmap: continue
        l, r = G.profile(gs, cmap[ord(c)], ys)
        xs = [v for v in l if v is not None]
        if not xs: continue
        mx = max(v for v in r if v is not None); mn = min(xs)
        out[c] = (np.array([250.0 if v is None else min((mx - v) * s, 250) for v in r]), np.array([250.0 if v is None else min((v - mn) * s, 250) for v in l]))
    return out


def cluster(vecs, T):
    """complete-linkage grouping: join while the largest member distance stays under T (mean abs, per 1000)."""
    groups = [[c] for c in vecs]
    d = {(a, b): float(np.mean(np.abs(vecs[a] - vecs[b]))) for a in vecs for b in vecs}
    while len(groups) > 1:
        best = min(((max(d[a, b] for a in g for b in h), i, j) for i, g in enumerate(groups) for j, h in enumerate(groups) if i < j))
        if best[0] > T: break
        _, i, j = best; groups[i] += groups[j]; del groups[j]
    return groups


def classes(fn, T):
    s = sides(fn); lab = [np.arange(52), np.arange(52)]
    for side in (0, 1):
        for case in (string.ascii_lowercase, string.ascii_uppercase):
            for gr in cluster({c: s[c][side] for c in case if c in s}, T):
                i0 = L52.index(gr[0])
                for c in gr: lab[side][L52.index(c)] = i0
    return lab


L52 = string.ascii_letters


def pool_classes(values, lab, valid):
    key = lab[0].repeat(52) * 52 + np.tile(lab[1], 52)
    out = values.copy()
    for k in np.unique(key[valid]):
        m = (key == k) & valid
        out[m] = np.median(values[m])
    return out, key


if __name__ == "__main__":
    # 1. model choice on DEV only, grouped 5-fold by family
    for name, mk in (("ridge", ridge), ("trees d3", lambda t: gbm(t, depth=3, rounds=200)), ("trees d5", lambda t: gbm(t, depth=5, rounds=250))):
        preds = {}; cons = []
        for fold in range(5):
            tr = [f for f in DEV if FOLD[family(f)] != fold]; m = mk(tr); cons.append(const_of(tr))
            for f in DEV:
                if FOLD[family(f)] == fold: preds[f] = m(f)
        print("DEV", name, score([f for f in DEV if not L.FEAT[f][2]], preds, float(np.mean(cons))), flush=True)
    # 2. untouched test fonts
    dep = {}
    for f in TEST:
        best = (0, "")
        for o in DEV:
            k = (L.Y[f] != 0) & (L.Y[o] != 0)
            if k.sum() >= 20:
                c = float(np.corrcoef(L.Y[f][k], L.Y[o][k])[0, 1])
                if c > best[0]: best = (c, o)
        dep[f] = best
    print("dependence:", {f[:10]: (round(c, 2), o[:10]) for f, (c, o) in dep.items() if c > 0.9})
    caps = [f for f in TEST if L.FEAT[f][2]]; indep = [f for f in TEST if not L.FEAT[f][2] and dep[f][0] <= 0.95]; depm = [f for f in TEST if not L.FEAT[f][2] and dep[f][0] > 0.95]
    print("caps", [c[:8] for c in caps], "independent mixed", len(indep), "dependent", [c[:12] for c in depm])
    print("kerned:", {f[:8]: int((L.Y[f] != 0).sum()) for f in TEST})
    models = {"ridge": ridge(DEV), "trees d3": gbm(DEV, depth=3, rounds=200), "trees d5": gbm(DEV, depth=5, rounds=250),
              "closest gap": (lambda fn: -F[fn][:, 0]), "open list": (lambda fn: F[fn][:, 9])}
    PR = {n: {f: m(f) for f in TEST} for n, m in models.items()}
    for label, group in (("independent mixed", indep), ("caps", caps)):
        print("TEST", label)
        for n in models:
            print("  ", n, score(group, PR[n], const_of(DEV)))
    print("per font (independent) ridge topN / err / const:")
    for f in indep:
        print("  ", f[:14], score([f], PR["ridge"], const_of(DEV)))
    # 3. classes
    CL = {(f, T): classes(f, T) for f in DEV + TEST for T in (8, 16, 32)}
    base = ridge(DEV)
    for label, group in (("DEV-mixed", [f for f in DEV if not L.FEAT[f][2]]), ("TEST-indep", indep)):
        for T in (8, 16, 32):
            pooled = {}; oerr = []; ratio = []; moved = []
            for f in group:
                p = base(f); v = L.FEAT[f][1]; q, key = pool_classes(p, CL[f, T], v); pooled[f] = q
                y = L.Y[f]; k = (y != 0) & v
                z, _ = pool_classes(y, CL[f, T], v)
                oerr.append(np.median(np.abs(z[k] - y[k]))); moved.append(np.mean(np.abs(z[v] - y[v]) <= 10))
                flag = v & (p <= -20)
                if flag.sum(): ratio.append(flag.sum() / len(np.unique(key[flag])))
            print(f"classes {label} T={T}: {score(group, pooled, const_of(DEV))} pairs-per-entry={np.mean(ratio):.1f} designer-values-in-classes err={np.mean(oerr):.1f} within10={np.mean(moved):.2f}")
        print(f"classes {label} none: {score(group, {f: base(f) for f in group}, const_of(DEV))}")
