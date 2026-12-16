"""Refit the scale for formula B (no threshold), score once, and look at a minimum-gap floor and at the one italic."""
import sys, io, math, contextlib
sys.path.insert(0, ".")
src = open("suggest.py", encoding="utf-8").read()
with contextlib.redirect_stdout(io.StringIO()):
    exec(src.split("FT = {fn: features(fn)")[0])
    exec(open("suggest3.py", encoding="utf-8").read().split("failed = []")[0].split("import suggest as S")[1])
import numpy as np
exec(src[src.index("def measures("):src.index("def balanced(")])
DIAG = np.array([i * 52 + i for i in range(52)])
IDX = lambda a, b: L52.index(a) * 52 + L52.index(b)
pm = lambda d: ((d[:, None] + d[None, :]) / 2).ravel()
FT = {fn: features(fn) for fn in OPEN + TEST + MORE}


def B(F, scale):
    low, v = F["low"], F["v"]
    return np.round(np.nan_to_num(pm(v[DIAG]) + scale * (pm(low[DIAG]) - low)))


def balanced(F, s):
    r = measures(s, F["v"], ~np.isnan(F["low"]))
    return (r[4] + r[5]) / 2


grid = [round(0.025 * i, 3) for i in range(0, 25)]
cost = {k: np.mean([balanced(FT[f], B(FT[f], k)) for f in OPEN]) for k in grid}
best = min(cost, key=cost.get)
print(f"refit on the 10 licence-checked fonts: best scale {best} (cost {cost[best]:.2f}; at 0.2 {cost[0.2]:.2f}, 0.25 {cost[0.25]:.2f}, 0.3 {cost[0.3]:.2f})")


def refgap(F):
    return np.mean([F["low"][IDX(c, c)] + F["v"][IDX(c, c)] for c in "Hn"])


for label, group in (("11 test families", TEST), ("29 more fonts", MORE), ("Minion Pro Italic alone", ["MinionPro-It.otf"])):
    for name, sc in (("current rule", None), (f"new rule B at 0.25", 0.25)) + (((f"new rule B at {best}", best),) if best != 0.25 else ()):
        rows, col, colt, tight = [], [], [], []
        for fn in group:
            F = FT[fn]; valid = ~np.isnan(F["low"]); v = F["v"]; low = F["low"]
            if sc is None:
                d = F["mean"][DIAG] + v[DIAG]; s = np.round(np.nan_to_num(pm(d) - F["mean"]))
            else:
                s = B(F, sc)
            rows.append(measures(s, v, valid)[:4])
            col.append(np.mean(low[valid] + s[valid] <= 0))
            m = valid & (s <= -20)
            if m.sum():
                colt.append(np.mean(low[m] + s[m] <= 0))
        a = np.array(rows)
        print(f"{label:24} {name:20} kerned med {a[:,0].mean():5.1f} | all mean {a[:,1].mean():5.1f} | unk 20+ {a[:,2].mean()*100:3.0f}% | found "
              f"{np.nanmean(a[:,3])*100:3.0f}% | all pairs colliding {np.mean(col)*100:4.1f}% | of -20 or tighter {np.mean(colt)*100:4.1f}%")

# a floor at 0.58 of the H:H / n:n gap, on Myriad's pairs that still collide
F = features("MyriadPro-Regular.otf"); low, v = F["low"], F["v"]
f = load(D + "MyriadPro-Regular.otf"); gs = f.getGlyphSet(); flat, _, _ = pairs(f)
g = {n: glyph(f, gs, n) for n in ("T", "V", "Y", "H", "n", "idieresis")}
low_of = lambda a, b: ns["_mp_pair"](g[a], g[b], 125.0)["smallest"][0]
ref = (low_of("H", "H") + flat.get(("H", "H"), 0) + low_of("n", "n") + flat.get(("n", "n"), 0)) / 2
floor = 0.58 * ref
print(f"\nMyriad: H:H {low_of('H','H'):.0f}, n:n {low_of('n','n'):.0f}, floor gap {floor:.0f}")
for a in "TVY":
    C = low_of(a, "idieresis"); des = flat.get((a, "idieresis"), 0)
    print(f"  {a}:idieresis  designer {des} (gap {C + des:.0f}) | floor would set {math.ceil(floor - C)} | just clearing: {math.floor(-C) + 1}")
