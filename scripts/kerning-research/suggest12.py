"""Self-pairs against common references under the shipped formula (B)."""
import sys, io, contextlib
sys.path.insert(0, ".")
src = open("suggest.py", encoding="utf-8").read()
with contextlib.redirect_stdout(io.StringIO()):
    exec(src.split("FT = {fn: features(fn)")[0])
    exec(open("suggest3.py", encoding="utf-8").read().split("failed = []")[0].split("import suggest as S")[1])
import numpy as np
exec(src[src.index("def measures("):src.index("def balanced(")])
IDX = lambda a, b: L52.index(a) * 52 + L52.index(b)
DIAG = np.array([i * 52 + i for i in range(52)])
pm = lambda d: ((d[:, None] + d[None, :]) / 2).ravel()


def with_refs(F, pairs_):
    g = np.mean([F["low"][IDX(a, b)] for a, b in pairs_]); k = np.mean([F["v"][IDX(a, b)] for a, b in pairs_])
    return np.round(np.nan_to_num(k + 0.25 * (g - F["low"])))


def by_case(F):
    out = np.zeros(2704)
    lo, up, mix = with_refs(F, [("n", "n"), ("o", "o")]), with_refs(F, [("H", "H"), ("O", "O")]), with_refs(F, [("H", "o")])
    for i, a in enumerate(L52):
        for j, b in enumerate(L52):
            p = i * 52 + j
            out[p] = lo[p] if a.islower() and b.islower() else up[p] if a.isupper() and b.isupper() else mix[p]
    return out


for label, group in (("11 test families", TEST), ("29 more fonts", MORE)):
    res = {}
    for fn in group:
        F = features(fn); valid = ~np.isnan(F["low"]); v = F["v"]
        rules = {"self-pairs": np.round(np.nan_to_num(pm(v[DIAG]) + 0.25 * (pm(F["low"][DIAG]) - F["low"]))),
                 "H:H and n:n": with_refs(F, [("H", "H"), ("n", "n")]), "by case": by_case(F)}
        for n, s in rules.items():
            res.setdefault(n, []).append(measures(s, v, valid)[:4])
    print(label, " | ".join(f"{n}: kerned {np.array(r)[:,0].mean():.1f}, all {np.array(r)[:,1].mean():.1f}" for n, r in res.items()))
