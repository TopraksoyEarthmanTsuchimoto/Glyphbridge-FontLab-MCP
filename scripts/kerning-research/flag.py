import sys, os, json, statistics as st
sys.path.insert(0, os.path.dirname(__file__))
import geom_lib as G
real = json.load(open("pairs10.json")); real2 = json.load(open("pairs10b.json"))
fonts = {fn: d for fn, d in real.items()}; fonts.update({fn: d for fn, d in real2.items() if d})
pred = {}
for fn, lp in fonts.items():
    r, _ = G.run(fn, {}, clips=(250,))
    pr = r[250]
    pred[fn] = {k: pr[(k[0], k[1])] for k in pr if pr[k] is not None}
    pred[fn] = {a + b: v for (a, b), v in pr.items() if v is not None}
sxy = {fn: sum(pred[fn][k] * lp.get(k, 0) for k in pred[fn]) for fn, lp in fonts.items()}
sxx = {fn: sum(v * v for v in pred[fn].values()) for fn in fonts}
print("per-font all-pairs scale:", {fn[:8]: round(sxy[fn] / sxx[fn], 2) for fn in fonts})
tot = {}
for T in (20, 30, 45):
    P = []; R = []
    for fn, lp in fonts.items():
        if 'Trajan' in fn: continue
        sc = sum(sxy[o] for o in fonts if o != fn) / sum(sxx[o] for o in fonts if o != fn)
        flagged = [k for k, v in pred[fn].items() if sc * v <= -T]
        kerned = [k for k, v in lp.items() if v <= -20]
        strong = [k for k, v in lp.items() if v <= -40]
        prec = sum(1 for k in flagged if lp.get(k, 0) <= -20) / max(1, len(flagged))
        rec = sum(1 for k in strong if pred[fn].get(k) is not None and sc * pred[fn][k] <= -T) / max(1, len(strong))
        P.append(prec); R.append(rec)
        if T == 30:
            err = [abs(sc * pred[fn][k] - v) for k, v in lp.items() if v <= -20 and k in pred[fn]]
            print(f"{fn[:22]:22} sc={sc:.2f} flagged={len(flagged):4} kerned20={len(kerned):4} strong={len(strong):4} prec={prec:.2f} rec={rec:.2f} medAbsErr={st.median(err):.0f}")
    print(f"T={T}: mean precision {st.mean(P):.2f}  mean recall(strong) {st.mean(R):.2f}")
