"""Formulas A and B on the pairs where a reference self-pair is kerned."""
import sys, io, contextlib
sys.path.insert(0, ".")
src = open("suggest.py", encoding="utf-8").read()
with contextlib.redirect_stdout(io.StringIO()):
    exec(src.split("FT = {fn: features(fn)")[0])
    exec(open("suggest3.py", encoding="utf-8").read().split("failed = []")[0].split("import suggest as S")[1])
import numpy as np
DIAG = np.array([i * 52 + i for i in range(52)])
pairmean = lambda d: ((d[:, None] + d[None, :]) / 2).ravel()

res = {}
for fn in TEST + MORE:
    F = features(fn); low, v = F["low"], F["v"]; g, k = low[DIAG], v[DIAG]
    A = np.round(np.nan_to_num(0.25 * (pairmean(g + k) - low)))
    B = np.round(np.nan_to_num(pairmean(k) + 0.25 * (pairmean(g) - low)))
    self_kerned = np.abs(k) >= 10
    touch = (self_kerned[:, None] | self_kerned[None, :]).ravel()
    off_diag = np.ones(2704, bool); off_diag[DIAG] = False
    mask = touch & off_diag & ~np.isnan(low) & (v != 0)
    if mask.sum() < 3:
        continue
    for name, s in (("A: quarter of everything", A), ("B: reference kerning in full", B)):
        res.setdefault(name, []).append((np.median(np.abs(s[mask] - v[mask])), np.mean(s[mask] - v[mask]), mask.sum()))
for n, rows in res.items():
    a = np.array(rows)
    print(f"{n:30} kerned median err {a[:,0].mean():5.1f} | suggestion minus designer, mean {a[:,1].mean():+5.1f} | "
          f"{len(rows)} fonts, {int(a[:,2].sum())} pairs")
