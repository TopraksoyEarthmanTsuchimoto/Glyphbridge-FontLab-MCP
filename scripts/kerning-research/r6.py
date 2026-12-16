import sys, os, random, collections, unicodedata
sys.path.insert(0, ".")
import numpy as np, round5 as R, learn as L
from kern_lib import load, pairs
TEN = ["timesbd.ttf","timesi.ttf","arialbd.ttf","ariali.ttf","palab.ttf","palai.ttf","segoescb.ttf","BrushScriptStd.otf","KozGoPro-Regular.otf","SansSerifCollection.ttf"]
TEN = [f for f in TEN if os.path.exists(os.path.join(L.D, f))]
for f in TEN:
    L.FEAT[f] = L.features(f); L.Y[f] = L.vec(L.read_pairs(f)); R.F[f] = R.feats(f)
trees = R.gbm(R.OPEN, depth=3, rounds=200)
const = R.const_of(R.OPEN)
def rank01(x):
    return np.argsort(np.argsort(x, kind="stable"), kind="stable") / len(x)
def preds(f):
    lst = R.F[f][:, 9]; t = trees(f)
    return {"list": lst, "trees": t, "combined": rank01(lst) + rank01(t) + 1e-6 * t}
def topn(f, p):
    g = L.metrics(f, p); return None if g is None else g[1]
OTHER = [f for f in R.DEV if f not in R.OPEN and not L.FEAT[f][2]]
for label, group in (("existing non-open", OTHER), ("new ten", TEN)):
    res = collections.defaultdict(list)
    for f in group:
        for n, p in preds(f).items():
            v = topn(f, p)
            if v is not None: res[n].append(v)
    print(f"RANK {label}: " + "  ".join(f"{n} {np.mean(v):.3f} ({len(v)})" for n, v in res.items()))
print("ten kerned:", {f[:9]: int((L.Y[f] != 0).sum()) for f in TEN})
for label, group in (("existing non-open", OTHER), ("new ten", TEN)):
    print("VALUES", label, "trees", R.score(group, {f: trees(f) for f in group}, const))
    for n in (20, 50):
        base, cal = [], []
        for f in group:
            p = trees(f); y = L.Y[f]; v = np.where(L.FEAT[f][1])[0]
            flag = v[p[v] <= -10]; a, b = [], []
            for rep in range(5):
                pick = random.Random(rep).sample(list(flag), min(n, len(flag)))
                rat = [y[i] / p[i] for i in pick if y[i] != 0]
                sc = float(np.clip(np.median(rat), 0.3, 3)) if len(rat) >= 5 else 1.0
                ps = set(pick); rest = [i for i in v if y[i] != 0 and i not in ps]
                if len(rest) < 5: continue
                a.append(np.median(np.abs(p[rest] - y[rest]))); b.append(np.median(np.abs(sc * p[rest] - y[rest])))
            if a: base.append(np.mean(a)); cal.append(np.mean(b))
        print(f"  calibrate n={n}: {np.mean(base):.1f} -> {np.mean(cal):.1f}  better in {sum(c < b for b, c in zip(base, cal))}/{len(base)}")
# accents
def base_of(ch):
    d = unicodedata.normalize("NFD", ch)
    return d[0] if len(d) > 1 and d[0].isascii() and d[0].isalpha() else None
tot = collections.Counter(); bybase = collections.Counter(); badbase = collections.Counter(); per = []
for f in R.DEV + R.TEST + TEN:
    fo = load(os.path.join(L.D, f)); upm = fo["head"].unitsPerEm; s = 1000 / upm
    cmap = fo.getBestCmap(); flat, _, _ = pairs(fo)
    acc = collections.defaultdict(list)
    for cp, g in cmap.items():
        if 0xC0 <= cp <= 0x17F and base_of(chr(cp)): acc[base_of(chr(cp))].append((chr(cp), g))
    c = collections.Counter()
    for (a, b), v in L.__dict__["exp"].__dict__.get("none", {}).items(): pass
    ascii_g = {ch: cmap[ord(ch)] for ch in L.L52 if ord(ch) in cmap}
    for a, ga in ascii_g.items():
        for b, gb in ascii_g.items():
            v = flat.get((ga, gb), 0) * s
            if abs(v) < 20: continue
            for side, ch in ((0, a), (1, b)):
                for ac, g in acc.get(ch, []):
                    w = flat.get((g, gb) if side == 0 else (ga, g), 0) * s
                    k = "same" if abs(w - v) <= 10 else ("missing" if w == 0 else "different")
                    c[k] += 1
                    key = (side, ac); bybase[ch] += 1
                    if k == "different": badbase[ch] += 1
    n = sum(c.values())
    if n >= 50: per.append((c["same"] / n, c["missing"] / n, c["different"] / n, f))
p = np.array([q[:3] for q in per])
print(f"ACCENTS fonts={len(per)} mean same={p[:,0].mean():.2f} missing={p[:,1].mean():.2f} different={p[:,2].mean():.2f}; median same={np.median(p[:,0]):.2f} different={np.median(p[:,2]):.2f}")
print("  fonts that carry (missing<10%):", sum(q[1] < .1 for q in per), " among them same", round(float(np.mean([q[0] for q in per if q[1] < .1])), 3))
print("  share 'different' by base letter:", [(k, round(badbase[k] / bybase[k], 2)) for k in sorted(bybase, key=lambda k: -badbase[k] / bybase[k])[:8]])
