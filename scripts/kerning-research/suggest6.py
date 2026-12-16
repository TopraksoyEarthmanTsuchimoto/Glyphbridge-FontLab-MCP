"""How the references' own kerning should enter the new rule, and where targets are zero or less."""
import sys, io, contextlib
sys.path.insert(0, ".")
with contextlib.redirect_stdout(io.StringIO()):
    exec(open("suggest.py", encoding="utf-8").read().split("FT = {fn: features(fn)")[0])
    exec(open("suggest3.py", encoding="utf-8").read().split("failed = []")[0].split("import suggest as S")[1])
import numpy as np

IDX = lambda a, b: L52.index(a) * 52 + L52.index(b)
DIAG = np.array([i * 52 + i for i in range(52)])


def pairmean(d):
    return ((d[:, None] + d[None, :]) / 2).ravel()


def variants(F):
    low, v = F["low"], F["v"]; g, k = low[DIAG], v[DIAG]
    return {"A: quarter of (gap difference + reference kerning)": np.round(np.nan_to_num(0.25 * (pairmean(g + k) - low))),
            "B: reference kerning in full + quarter of gap difference": np.round(np.nan_to_num(pairmean(k) + 0.25 * (pairmean(g) - low))),
            "C: reference kerning ignored": np.round(np.nan_to_num(0.25 * (pairmean(g) - low)))}


def measures(s, v, mask):
    k = mask & (v != 0); u = mask & (v == 0); big = mask & (np.abs(v) >= 20)
    return (np.median(np.abs(s[k] - v[k])), np.mean(np.abs(s[mask] - v[mask])), np.mean(np.abs(s[u]) >= 20),
            np.mean((np.sign(s[big]) == np.sign(v[big])) & (np.abs(s[big]) >= 10)) if big.any() else np.nan,
            np.mean(np.abs(s[k] - v[k])), np.mean(np.abs(s[u])))


neg = {}
for label, group in (("11 test families", TEST), ("29 more fonts", MORE)):
    res = {}
    for fn in group:
        F = features(fn); valid = ~np.isnan(F["low"]); v = F["v"]
        for n, s in variants(F).items():
            m = measures(s, v, valid); res.setdefault(n, []).append(m[:4])
        t = pairmean(F["low"][DIAG] + v[DIAG]); share = np.mean(t[valid] <= 0)
        if share > 0:
            neg[fn] = (round(float(share) * 100, 1), "".join(c for i, c in enumerate(L52) if F["low"][DIAG[i]] + v[DIAG[i]] <= 0))
    print(f"\n{label}\n{'variant':58} {'kerned med':>10} {'all mean':>9} {'unk 20+':>8} {'found':>6}")
    for n, rows in res.items():
        a = np.array(rows)
        print(f"{n:58} {a[:,0].mean():10.1f} {a[:,1].mean():9.1f} {a[:,2].mean()*100:7.0f}% {np.nanmean(a[:,3])*100:5.0f}%")
print("\nfonts with self-pair targets of 0 or less (share of letter pairs %, letters whose own pair touches):")
for fn, x in sorted(neg.items(), key=lambda q: -q[1][0]):
    print(f"  {fn[:28]:28} {x[0]:5}  {x[1]}")
