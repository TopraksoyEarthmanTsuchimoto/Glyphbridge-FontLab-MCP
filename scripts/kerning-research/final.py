import sys
sys.path.insert(0, ".")
from exp2 import *
CFG = {"V0 mean@250": (250, 1), "V4 p-10@450": (450, -10)}
def full(fonts, clip, p):
    out = {}
    for fn, lp in fonts.items():
        pr = pred_p(fn, clip, p)
        ks = [(k, v) for k, v in lp.items() if v and k in pr]
        if len(ks) < 10: continue
        pv = [pr[k] for k, v in ks]; av = [v for k, v in ks]
        strong = {k for k, v in lp.items() if v <= -40}; k20 = {k for k, v in lp.items() if v <= -20}; N = len(strong)
        rank = sorted(pr, key=lambda k: pr[k])
        prec = sum(1 for k in rank[:N] if k in k20) / N if N >= 5 else None
        rec = sum(1 for k in strong if k in set(rank[:2 * N])) / N if N >= 5 else None
        sxy = sum(a * b for a, b in zip(pv, av)); sxx = sum(a * a for a in pv)
        out[fn] = dict(r=G.corr(pv, av), prec=prec, rec=rec, sxy=sxy, sxx=sxx, slope=sxy / sxx, pr=pr, ks=ks)
    for fn, o in out.items():
        sc = sum(q["sxy"] for f, q in out.items() if f != fn) / sum(q["sxx"] for f, q in out.items() if f != fn)
        o["mae"] = st.median(abs(sc * pr_v - v) for (k, v), pr_v in zip(o["ks"], [o["pr"][k] for k, v in o["ks"]]))
        o["sc"] = sc
    return out
for name, fonts in (("TRAIN19", train), ("HELD10", held)):
    for lab, (clip, p) in CFG.items():
        o = full(fonts, clip, p)
        sl = [q["slope"] for q in o.values()]
        pm = [q["prec"] for q in o.values() if q["prec"] is not None]; rc = [q["rec"] for q in o.values() if q["rec"] is not None]
        print(f"{name} {lab}: r={st.mean(q['r'] for q in o.values()):.3f} prec={st.mean(pm):.3f} rec2N={st.mean(rc):.3f} slopeCV={st.pstdev(sl)/st.mean(sl):.2f} medSlope={st.median(sl):.2f} MAE={st.mean(q['mae'] for q in o.values()):.1f}")
print("\nheld-out per font (V0 -> V4): r, top-N prec, MAE")
a = full(held, 250, 1); b = full(held, 450, -10)
for fn in a:
    print(f"{fn[:20]:20} r {a[fn]['r']:.2f}->{b[fn]['r']:.2f}  prec {a[fn]['prec']:.2f}->{b[fn]['prec']:.2f}  MAE {a[fn]['mae']:.0f}->{b[fn]['mae']:.0f}  slope {a[fn]['slope']:.2f}->{b[fn]['slope']:.2f}")
