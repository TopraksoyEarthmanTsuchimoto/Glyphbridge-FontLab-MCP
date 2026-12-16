import sys
sys.path.insert(0, ".")
import statistics as st, random
from exp2 import pred_p
from exp import train, held, G
allf = dict(train); allf.update(held)
def lsq(x, y):
    mx, my = st.mean(x), st.mean(y)
    b = sum((a-mx)*(c-my) for a, c in zip(x, y)) / (sum((a-mx)**2 for a in x) or 1)
    return b, my - b*mx
res = {}; within = 0; clipbest = {}
for fn, lp in allf.items():
    out = {}
    for lab, (clip, p) in {"V0": (250, 1), "V4": (450, -10)}.items():
        pr = pred_p(fn, clip, p)
        ks = [(pr[k], v) for k, v in lp.items() if v and k in pr]
        random.seed(1); random.shuffle(ks)
        errs = []; base = []
        for i in range(5):
            te = ks[i::5]; tr = [q for j, q in enumerate(ks) if j % 5 != i]
            b, a = lsq([q[0] for q in tr], [q[1] for q in tr]); med = st.median(q[1] for q in tr)
            errs += [abs(a + b*x - v) for x, v in te]; base += [abs(med - v) for x, v in te]
        out[lab] = (st.median(errs), st.mean(errs), st.median(base), st.mean(base))
    res[fn] = out
    rs = {}
    for c in (250, 320, 450, 700):
        pr = pred_p(fn, c, -10); ks = [(pr[k], v) for k, v in lp.items() if v and k in pr]
        rs[c] = G.corr([q[0] for q in ks], [q[1] for q in ks])
    clipbest[fn] = (max(rs.values()) - rs[450], max(rs, key=rs.get))
for lab in ("V0", "V4"):
    for nm, i, j in (("median-abs", 0, 2), ("mean-abs", 1, 3)):
        e = st.mean(o[lab][i] for o in res.values()); b = st.mean(o[lab][j] for o in res.values())
        better = sum(1 for o in res.values() if o[lab][i] < o[lab][j])
        print(f"{lab} within-font {nm}: calibrated {e:.1f} vs own-constant {b:.1f} ({100*(1-e/b):.0f}% better); fonts better {better}/{len(res)}")
print("clip 450 within 0.01 r of best:", sum(1 for d, _ in clipbest.values() if d <= 0.01), "of", len(clipbest))
print("worst:", sorted(((round(d,3), f[:14], c) for f, (d, c) in clipbest.items()), reverse=True)[:4])
new = ["NuevaStd-Cond.otf","bahnschrift.ttf","LinLibertine_R_G.ttf","LinBiolinum_R_G.ttf","TektonPro-Bold.otf","LithosPro-Regular.otf","Gabriola.ttf"]
for lab, (clip, p) in {"V0": (250, 1), "V4": (450, -10)}.items():
    rs = []
    for fn in new:
        pr = pred_p(fn, clip, p); ks = [(pr[k], v) for k, v in held[fn].items() if v and k in pr]
        rs.append(G.corr([q[0] for q in ks], [q[1] for q in ks]))
    print(lab, "7 new families mean r", round(st.mean(rs), 3))
