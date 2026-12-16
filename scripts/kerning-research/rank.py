import sys, os, json, statistics as st
sys.path.insert(0, os.path.dirname(__file__))
import geom_lib as G
real = json.load(open("pairs10.json")); real2 = json.load(open("pairs10b.json"))
fonts = {fn: d for fn, d in real.items()}; fonts.update({fn: d for fn, d in real2.items() if d})
P=[];R=[];C=[]
for fn, lp in fonts.items():
    r, _ = G.run(fn, {}, clips=(250,))
    pr = {a + b: v for (a, b), v in r[250].items() if v is not None}
    strong = {k for k, v in lp.items() if v <= -40}
    k20 = {k for k, v in lp.items() if v <= -20}
    N = len(strong)
    if N < 5: print(fn[:22], "too few strong", N); continue
    rank = sorted(pr, key=lambda k: pr[k])          # most negative = tightest wanted
    top = rank[:N]; top2 = set(rank[:2 * N])
    prec = sum(1 for k in top if k in k20) / N
    prec_s = sum(1 for k in top if k in strong) / N
    rec2 = sum(1 for k in strong if k in top2) / N
    chance = len(k20) / len(pr)
    P.append(prec); R.append(rec2); C.append(chance)
    print(f"{fn[:22]:22} N={N:4} top-N kerned20={prec:.2f} (strong {prec_s:.2f}) chance={chance:.2f}  recall strong in top2N={rec2:.2f}")
print("mean", round(st.mean(P),2), round(st.mean(R),2), "chance", round(st.mean(C),2))
