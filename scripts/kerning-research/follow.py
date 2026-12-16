import sys, random
sys.path.insert(0, ".")
import numpy as np
import learn as L
mixedN = [f for f in L.NEW if not L.FEAT[f][2]]
mixedO = [f for f in L.old if not L.FEAT[f][2]]
m = L.MODELS["learned geom+prior"]
print("calibration: scale = median(designer/model) over kerned picks")
for label, group in (("old29 mixed", mixedO), ("new mixed", mixedN)):
    for how in ("top-ranked", "random-from-model-flagged"):
        out = []
        for n in (20, 50, 100):
            errs = []
            for fn in group:
                p = m(fn); y = L.Y[fn]; v = np.where(L.FEAT[fn][1])[0]; es = []
                for rep in range(1 if how == "top-ranked" else 5):
                    order = v[np.argsort(p[v])]
                    pick = list(order[:n]) if how == "top-ranked" else random.Random(rep).sample(list(v[p[v] <= -10]), min(n, int((p[v] <= -10).sum())))
                    rat = [y[i] / p[i] for i in pick if y[i] != 0 and p[i] < -5]
                    sc = float(np.clip(np.median(rat), 0.3, 3)) if len(rat) >= 5 else 1.0
                    ps = set(pick); rest = [i for i in v if y[i] != 0 and i not in ps]
                    es.append(np.median(np.abs(sc * p[rest] - y[rest])))
                errs.append(np.mean(es))
            out.append(f"n={n}: {np.mean(errs):.1f}")
        raw = np.mean([np.median(np.abs(L.Y[f] - m(f))[(L.Y[f] != 0) & L.FEAT[f][1]]) for f in group])
        print(f"  {label:12} {how:26} uncalibrated {raw:.1f} | " + "  ".join(out))
# open-licensed prior only
OPEN = [f for f in L.old if f.startswith(("NotoSerif", "NotoSans", "Rubik", "MiriamLibre", "Caladea", "DejaVu", "LinLibertine", "LinBiolinum"))]
print("open fonts:", len(OPEN))
S = sum(L.Y[f] for f in OPEN); C = sum((L.Y[f] != 0).astype(float) for f in OPEN)
def prior_open(fn):
    if fn in OPEN:
        return np.stack([(S - L.Y[fn]) / (len(OPEN) - 1), (C - (L.Y[fn] != 0)) / (len(OPEN) - 1)], 1)
    return np.stack([S / len(OPEN), C / len(OPEN)], 1)
L.prior = prior_open
for name, geo in (("prior only (open)", False), ("learned geom+prior (open)", True)):
    w = L.fit(geo, True)
    f = lambda fn: L.design(fn, geo, True) @ w
    for label, group in (("new mixed", mixedN), ("new caps", [x for x in L.NEW if L.FEAT[x][2]])):
        got = [g for g in (L.metrics(x, f(x)) for x in group) if g]
        e = np.mean([np.median(np.abs(L.Y[x] - f(x))[(L.Y[x] != 0) & L.FEAT[x][1]]) for x in group])
        print(f"  {name:26} {label}: r={np.mean([g[0] for g in got]):.3f} topN={np.mean([g[1] for g in got if g[1] is not None]):.3f} err={e:.1f}")
