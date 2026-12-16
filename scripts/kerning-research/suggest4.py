import sys, contextlib, io
sys.path.insert(0, ".")
import numpy as np
with contextlib.redirect_stdout(io.StringIO()):
    import suggest3 as T
S = T.S


def case_target(fn, key):
    F = S.FT[fn]; m, v = F[key], F["v"]; val = lambda a, b: m[S.IDX(a, b)] + v[S.IDX(a, b)]
    lo = (val("n", "n") + val("o", "o")) / 2; up = (val("H", "H") + val("O", "O")) / 2; mix = val("H", "o")
    t = np.empty(2704)
    for i, a in enumerate(S.L52):
        for j, b in enumerate(S.L52):
            t[i * 52 + j] = lo if a.islower() and b.islower() else up if a.isupper() and b.isupper() else mix
    return t


for label, group in (("11 test families", S.TEST), ("29 more fonts", T.MORE)):
    res = {}
    for fn in group:
        F = S.FT[fn]; valid = ~np.isnan(F["low"]); v = F["v"]
        rules = {"new rule, self-pairs": S.finish(0.25 * S.deficit(fn, "low", "self"), 0),
                 "new rule, H:H and n:n": S.finish(0.25 * S.deficit(fn, "low", "Hn"), 0),
                 "new rule, references by case": S.finish(0.25 * (case_target(fn, "low") - F["low"]), 0),
                 "current rule, references by case": S.finish(case_target(fn, "mean") - F["mean"], 0)}
        for n, s in rules.items():
            m = S.measures(s, v, valid); res.setdefault(n, []).append(m[:4])
    print(f"\n{label}\n{'rule':34} {'kerned med':>10} {'all mean':>9} {'unk 20+':>8} {'found':>6}")
    for n, rows in res.items():
        a = np.array(rows)
        print(f"{n:34} {a[:,0].mean():10.1f} {a[:,1].mean():9.1f} {a[:,2].mean()*100:7.0f}% {np.nanmean(a[:,3])*100:5.0f}%")
