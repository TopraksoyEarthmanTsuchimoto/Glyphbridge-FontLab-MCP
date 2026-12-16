import sys, os, json, string, random
sys.path.insert(0, os.path.dirname(__file__))
import numpy as np
from kern_lib import *
import geom_lib as G
import exp  # train (19) and held (10) pair data

D = r"C:\Windows\Fonts"
NEW = ["RosewoodStd-Regular.otf", "javatext.ttf", "SitkaVF.ttf", "CharlemagneStd-Bold.otf", "segoepr.ttf", "BlackoakStd.otf", "meiryo.ttc",
       "yumin.ttf", "NachlieliCLM-Bold.otf", "BirchStd.otf", "GiddyupStd.otf", "ariblk.ttf", "Amiri-Regular.ttf", "FrankRuhlHofshi-Regular.otf", "StencilStd.otf"]
L52 = string.ascii_letters
IDX = {(a, b): i * 52 + j for i, a in enumerate(L52) for j, b in enumerate(L52)}

old = dict(exp.train); old.update(exp.held)
assert len(old) == 29, len(old)


def vec(lp):
    y = np.zeros(2704)
    for k, v in lp.items():
        y[IDX[(k[0], k[1])]] = v
    return y


def read_pairs(fn):
    f = load(os.path.join(D, fn)); upm = f["head"].unitsPerEm
    flat, _, _ = pairs(f)
    return {a + b: v * 1000.0 / upm for (a, b), v in letter_pairs(f, flat).items()}


def features(fn):
    """(2704 x nf) geometry features, a validity mask, and the all-caps flag."""
    f = load(os.path.join(D, fn)); upm = f["head"].unitsPerEm; s = 1000.0 / upm
    gs = f.getGlyphSet(); cmap = f.getBestCmap()
    step = max(1, int(upm / 100)); ys = list(range(int(-0.4 * upm), int(1.2 * upm), step)); H = len(ys)
    Lm = np.full((52, H), np.nan); Rm = np.full((52, H), np.nan); adv = np.full(52, np.nan)
    for i, c in enumerate(L52):
        if ord(c) not in cmap: continue
        l, r = G.profile(gs, cmap[ord(c)], ys)
        Lm[i] = [np.nan if v is None else v * s for v in l]; Rm[i] = [np.nan if v is None else v * s for v in r]
        adv[i] = f["hmtx"][cmap[ord(c)]][0] * s
    ink = ~np.isnan(Lm)
    has = ink.any(1)
    lo = np.array([np.argmax(ink[i]) if has[i] else 0 for i in range(52)]); hi = np.array([H - 1 - np.argmax(ink[i][::-1]) if has[i] else -1 for i in range(52)])
    xmin = np.array([np.nanmin(Lm[i]) if has[i] else np.nan for i in range(52)]); xmax = np.array([np.nanmax(Rm[i]) if has[i] else np.nan for i in range(52)])
    X = np.full((2704, 9), np.nan)
    for a in range(52):
        for b in range(52):
            if not (has[a] and has[b]): continue
            p, q = max(lo[a], lo[b]), min(hi[a], hi[b])
            if p > q: continue
            g = (adv[a] - Rm[a, p:q + 1]) + Lm[b, p:q + 1]
            both = ~np.isnan(g)
            if not both.any(): continue
            mn = g[both].min()
            soft = np.where(both, g, 320.0); soft = np.clip(soft, 10, 320); soft = np.mean(soft ** -2.0) ** -0.5
            mean = np.mean(np.minimum(np.where(both, g, 250.0), 250.0))
            oa = np.mean(np.minimum(np.where(np.isnan(Rm[a, p:q + 1]), 250.0, xmax[a] - Rm[a, p:q + 1]), 250.0))
            ob = np.mean(np.minimum(np.where(np.isnan(Lm[b, p:q + 1]), 250.0, Lm[b, p:q + 1] - xmin[b]), 250.0))
            X[IDX[(L52[a], L52[b])]] = [mn, soft, mean, oa, ob, (q - p) * step * s, float(L52[a].isupper()), float(L52[b].isupper()), mn - ((adv[a] - xmax[a]) + xmin[b])]
    valid = ~np.isnan(X[:, 0])
    refs = [IDX[(c, c)] for c in "Hn" if valid[IDX[(c, c)]]]
    for k in (0, 1, 2):
        X[:, k] -= np.mean(X[refs, k])
    top = lambda c: hi[L52.index(c)] * step + ys[0]
    caps = (top("x") > 0.9 * top("H")) if has[L52.index("x")] and has[L52.index("H")] else True
    X[~valid] = 0
    return X, valid, bool(caps)


FEAT = {fn: features(fn) for fn in list(old) + NEW}
Y = {fn: vec(lp) for fn, lp in old.items()}
for fn in NEW:
    Y[fn] = vec(read_pairs(fn))
YOLD = np.stack([Y[fn] for fn in old])
SUM = YOLD.sum(0); CNT = (YOLD != 0).sum(0)


def prior(fn):
    if fn in old:  # leave this font out
        n = len(old) - 1
        return np.stack([(SUM - Y[fn]) / n, (CNT - (Y[fn] != 0)) / n], 1)
    return np.stack([SUM / len(old), CNT / len(old)], 1)


pool = np.concatenate([FEAT[fn][0][FEAT[fn][1]] for fn in old])
KN = {k: np.quantile(pool[:, k], [0.1, 0.25, 0.5, 0.75, 0.9]) for k in (0, 1, 2)}


def design(fn, geo=True, pri=True):
    X = FEAT[fn][0]; cols = [np.ones(2704)]
    if geo:
        cols += [X[:, k] / 100 for k in range(9)]
        for k in (0, 1, 2):
            cols += [np.maximum(0, X[:, k] - t) / 100 for t in KN[k]]
        cols += [X[:, 0] * X[:, 6] / 1e4, X[:, 0] * X[:, 7] / 1e4, X[:, 3] * X[:, 4] / 1e4]
    if pri:
        P = prior(fn); cols += [P[:, 0] / 100, P[:, 1], np.maximum(0, -P[:, 0]) / 100]
        if geo:
            cols += [P[:, 1] * X[:, 0] / 100]
    return np.stack(cols, 1)


def fit(geo, pri, lam=10.0):
    A = np.concatenate([design(fn, geo, pri)[FEAT[fn][1]] for fn in old]); y = np.concatenate([Y[fn][FEAT[fn][1]] for fn in old])
    I = np.eye(A.shape[1]); I[0, 0] = 0
    return np.linalg.solve(A.T @ A + lam * I, A.T @ y)


MODELS = {"closest gap": lambda fn: -FEAT[fn][0][:, 0]}
for name, geo, pri in (("prior only", False, True), ("learned geometry", True, False), ("learned geom+prior", True, True)):
    w = fit(geo, pri)
    MODELS[name] = (lambda w, geo, pri: lambda fn: design(fn, geo, pri) @ w)(w, geo, pri)


def metrics(fn, pred):
    y = Y[fn]; v = FEAT[fn][1]; k = v & (y != 0)
    if k.sum() < 10: return None
    r = np.corrcoef(pred[k], y[k])[0, 1]
    strong = v & (y <= -40); N = int(strong.sum())
    prec = None
    if N >= 5:
        order = np.argsort(np.where(v, pred, 1e9), kind="stable")[:N]
        prec = float(np.mean(y[order] <= -20))
    return r, prec, N


if __name__ == "__main__":
    caps = [fn for fn in NEW if FEAT[fn][2]]
    print("all-caps by rule:", [c[:12] for c in caps])
    print("kerned pairs:", {fn[:8]: int((Y[fn] != 0).sum()) for fn in NEW})
    mixed = [fn for fn in NEW if fn not in caps]
    for label, group in (("new mixed-case", mixed), ("new all-caps", caps)):
        print(f"\n{label} ({len(group)} fonts)")
        for name, m in MODELS.items():
            got = [metrics(fn, m(fn)) for fn in group]; got = [g for g in got if g]
            pr = [g[1] for g in got if g[1] is not None]
            print(f"  {name:20} r={np.mean([g[0] for g in got]):.3f} topN={np.mean(pr):.3f} (fonts r:{len(got)} top:{len(pr)})")
    # fresh-font value error, per 1000 em
    const = np.median(np.concatenate([Y[fn][Y[fn] != 0] for fn in old]))
    print("\nfresh-font value error on kerned pairs (median abs), new mixed-case; constant guess =", round(float(const), 1))
    base = [np.median(np.abs(Y[fn][(Y[fn] != 0) & FEAT[fn][1]] - const)) for fn in mixed]
    zero = [np.median(np.abs(Y[fn][(Y[fn] != 0) & FEAT[fn][1]])) for fn in mixed]
    print("  zero", round(float(np.mean(zero)), 1), " constant", round(float(np.mean(base)), 1))
    for name in ("prior only", "learned geometry", "learned geom+prior"):
        e = [np.median(np.abs(Y[fn] - MODELS[name](fn))[(Y[fn] != 0) & FEAT[fn][1]]) for fn in mixed]
        print(f"  {name:20} {np.mean(e):.1f}  beats constant in {sum(a < b for a, b in zip(e, base))}/{len(mixed)}")
    # calibration from n designer decisions (a value or a deliberate 0), scale and offset
    print("\ncalibration with geom+prior model, new mixed-case (median abs on other kerned pairs, mean of fonts)")
    m = MODELS["learned geom+prior"]
    for how in ("top-ranked", "random"):
        for n in (20, 50, 100, 300, 10000):
            errs = []
            for fn in mixed:
                p = m(fn); y = Y[fn]; v = np.where(FEAT[fn][1])[0]
                reps = 5 if how == "random" else 1
                es = []
                for rep in range(reps):
                    rng = random.Random(rep)
                    if n >= len(v):  # everything: 5-fold on kerned pairs
                        ks = [i for i in v if y[i] != 0]; rng.shuffle(ks); parts = []
                        for f5 in range(5):
                            te = ks[f5::5]; tr = [i for i in ks if i not in set(te)]
                            b, a = np.polyfit(p[tr], y[tr], 1); parts += list(np.abs(a + b * p[te] - y[te]))
                        es.append(np.median(parts)); continue
                    pick = list(v[np.argsort(p[v])][:n]) if how == "top-ranked" else rng.sample(list(v), n)
                    ps = set(pick); rest = [i for i in v if y[i] != 0 and i not in ps]
                    A = np.stack([p[pick], np.ones(len(pick))], 1)
                    w = np.linalg.solve(A.T @ A + np.diag([200.0, 0.01]), A.T @ y[pick] + np.array([200.0, 0.0]))  # pulled toward scale 1
                    es.append(np.median(np.abs(w[0] * p[rest] + w[1] - y[rest])))
                errs.append(np.mean(es))
            print(f"  {how:10} n={'all' if n >= 10000 else n}: {np.mean(errs):.1f}")
