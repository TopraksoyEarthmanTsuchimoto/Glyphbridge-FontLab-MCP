"""Share of the designers' value on big kerns, final formula (B)."""
import sys, io, contextlib
sys.path.insert(0, ".")
src = open("suggest.py", encoding="utf-8").read()
with contextlib.redirect_stdout(io.StringIO()):
    exec(src.split("FT = {fn: features(fn)")[0])
    exec(open("suggest3.py", encoding="utf-8").read().split("failed = []")[0].split("import suggest as S")[1])
import numpy as np
DIAG = np.array([i * 52 + i for i in range(52)])
pm = lambda d: ((d[:, None] + d[None, :]) / 2).ravel()
for label, group in (("11 test families", TEST), ("29 more fonts", MORE)):
    rows = {}
    for fn in group:
        F = features(fn); low, v = F["low"], F["v"]
        new = np.round(np.nan_to_num(pm(v[DIAG]) + 0.25 * (pm(low[DIAG]) - low)))
        cur = np.round(np.nan_to_num(pm(F["mean"][DIAG] + v[DIAG]) - F["mean"]))
        big = (v <= -60) & ~np.isnan(low)
        if big.sum() < 3:
            continue
        for n, s in (("new", new), ("today", cur)):
            rows.setdefault(n, []).append(np.median(s[big] / v[big]))
    print(label, {n: round(float(np.mean(a)), 2) for n, a in rows.items()}, "fonts", len(rows["new"]))
EOF_MARK = None
