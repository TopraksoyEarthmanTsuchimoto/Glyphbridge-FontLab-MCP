import sys, random, contextlib, io
sys.path.insert(0, ".")
import numpy as np
with contextlib.redirect_stdout(io.StringIO()):
    import suggest as S

FIT = {m: S.fit_scale("low", m) for m in ("self", "Hn")}
FL = 0.58   # designers' 5th percentile of their smallest gap, as a share of the H:H / n:n gap


def refgap(fn):
    F = S.FT[fn]
    return np.mean([F["low"][S.IDX("H", "H")] + F["v"][S.IDX("H", "H")], F["low"][S.IDX("n", "n")] + F["v"][S.IDX("n", "n")]])


def floored(fn, s):
    low = S.FT[fn]["low"]; lim = np.round(FL * refgap(fn) - low)     # most negative value that keeps the floor
    t = np.where((s < 0) & (low + s < FL * refgap(fn)), np.minimum(0, np.nan_to_num(lim)), s)
    return t


def rules(fn):
    out = {"current rule [self]": S.fixed(fn)["current rule [self]"], "soft-min gap x scale [self]": S.fixed(fn)["soft-min gap x scale [self]"]}
    for m in ("self", "Hn"):
        k, t = FIT[m]; out[f"smallest gap x scale [{m}]"] = S.finish(k * S.deficit(fn, "low", m), t)
    out["soft-min x scale + gap floor [self]"] = floored(fn, out["soft-min gap x scale [self]"])
    out["smallest x scale + gap floor [self]"] = floored(fn, out["smallest gap x scale [self]"])
    return out


print("fitted (scale, dead band):", {m: (round(float(k), 3), t) for m, (k, t) in FIT.items()})
res = {}
for fn in S.TEST:
    F = S.FT[fn]; valid = ~np.isnan(F["low"]); R = rules(fn)
    for seed in range(3):
        rng = random.Random(seed); half = np.array([rng.random() < 0.5 for _ in range(2704)])
        for n, s in R.items():
            res.setdefault(n, {}).setdefault(fn, []).append(S.measures(s, F["v"], valid & ~half))
cur = {fn: np.mean([r[0] for r in res["current rule [self]"][fn]]) for fn in S.TEST}
print(f"{'rule':38} {'kerned med':>10} {'all mean':>9} {'unk 20+':>8} {'found':>6} {'beats':>6} {'collide':>8} {'under floor':>11}")
for n, per in res.items():
    a = np.array([np.nanmean(np.array(per[fn]), axis=0) for fn in S.TEST])
    hit, below = [], []
    for fn in S.TEST:
        F = S.FT[fn]; s = rules(fn)[n]; m = (s <= -20) & ~np.isnan(F["low"])
        if m.sum():
            hit.append(np.mean(F["low"][m] + s[m] <= 0)); below.append(np.mean(F["low"][m] + s[m] < FL * refgap(fn) - 1))
    print(f"{n:38} {a[:,0].mean():10.1f} {a[:,1].mean():9.1f} {a[:,2].mean()*100:7.0f}% {np.nanmean(a[:,3])*100:5.0f}% "
          f"{sum(a[i,0] < cur[fn] for i, fn in enumerate(S.TEST)):4d}/11 {np.mean(hit)*100:7.1f}% {np.mean(below)*100:10.1f}%")
