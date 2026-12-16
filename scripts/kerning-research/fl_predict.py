import sys, json, unicodedata
sys.path.insert(0, ".")
import numpy as np, round5 as R, learn as L
from kern_lib import load, pairs
fn = "MyriadPro-Regular.otf"
f = load(L.D + "\\" + fn); cmap = f.getBestCmap(); flat, _, _ = pairs(f); upm = f["head"].unitsPerEm
g = {ch: cmap[ord(ch)] for ch in L.L52}
prior = R.prior(fn)[:, 0]
order = np.argsort(prior, kind="stable")[:50]
top = [(L.L52[i // 52], L.L52[i % 52]) for i in order]
A = [[g[a], g[b], flat.get((g[a], g[b]), 0)] for a, b in top]
trees = R.gbm(R.OPEN, depth=3, rounds=200); pred = trees(fn)
model = [float(pred[i]) * upm / 1000 for i in order]
# accented variants of the 18 strongest kerned pairs among the top 50
acc = {}
for cp, name in cmap.items():
    if 0xC0 <= cp <= 0x17F:
        d = unicodedata.normalize("NFD", chr(cp))
        if len(d) == 2 and d[0] in L.L52 and d[1] in "́̀̂̈": acc.setdefault(d[0], []).append(name)
base = sorted([(a, b) for a, b in top if abs(flat.get((g[a], g[b]), 0)) >= 20], key=lambda p: flat[(g[p[0]], g[p[1]])])
B = []
for a, b in base:
    v = flat[(g[a], g[b])]
    var = [(x, g[b]) for x in acc.get(a, [])[:3]] + [(g[a], x) for x in acc.get(b, [])[:3]]
    for x, y in var:
        if len(B) < 140: B.append([x, y, flat.get((x, y), 0), v])
# i and j accents, the predicted exceptions
for a in ("T", "V", "W", "Y", "F", "P"):
    for x in ("iacute", "icircumflex", "idieresis", "igrave"):
        if flat.get((g[a], g["i"]), 0) or flat.get((g[a], x), 0): B.append([g[a], x, flat.get((g[a], x), 0), flat.get((g[a], g["i"]), 0)])
json.dump({"A": A, "B": B, "model": model}, open("fl_myriad.json", "w"))
kA = sum(1 for *_, v in A if v <= -20)
print("upm", upm, "A: 50 pairs, kerned <=-20:", kA, "zero:", sum(1 for *_, v in A if v == 0))
print(" ".join(f"{a}:{b}={v}" for a, b, v in A))
same = sum(abs(w - v) <= 10 for _, _, w, v in B)
print("B pairs", len(B), "same within 10:", same, "missing:", sum(w == 0 and abs(v) > 10 for *_, w, v in B))
print("exceptions:", " ".join(f"{a}:{b}={w}(base {v})" for a, b, w, v in B if abs(w - v) > 10))
k = [(m, v) for m, (_, _, v) in zip(model, A) if v]
print("model median abs err on kerned top50:", round(float(np.median([abs(m - v) for m, v in k])), 1))
