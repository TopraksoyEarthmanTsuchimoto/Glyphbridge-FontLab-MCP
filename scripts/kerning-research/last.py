import sys, random, os, string
sys.path.insert(0, ".")
import numpy as np, statistics as st
import learn as L
from tool import measure
m = L.MODELS["learned geom+prior"]
mixed = [f for f in L.NEW if not L.FEAT[f][2]]
for how in ("top-ranked", "random-flagged"):
    for n in (20, 50, 100):
        A=[];B=[]
        for fn in mixed:
            p=m(fn); y=L.Y[fn]; v=np.where(L.FEAT[fn][1])[0]; a=[]; b=[]
            for rep in range(1 if how=="top-ranked" else 5):
                pick = list(v[np.argsort(p[v])][:n]) if how=="top-ranked" else random.Random(rep).sample(list(v[p[v]<=-10]), min(n,int((p[v]<=-10).sum())))
                ans=[y[i] for i in pick if y[i]!=0]; rat=[y[i]/p[i] for i in pick if y[i]!=0 and p[i]<-5]
                sc=float(np.clip(np.median(rat),0.3,3)) if len(rat)>=5 else 1.0
                ps=set(pick); rest=[i for i in v if y[i]!=0 and i not in ps]
                a.append(np.median(np.abs(sc*p[rest]-y[rest]))); b.append(np.median(np.abs((np.median(ans) if ans else -10)-y[rest])))
            A.append(np.mean(a)); B.append(np.mean(b))
        print(f"{how:15} n={n}: calibrated model {np.mean(A):.1f} | guess designer's median {np.mean(B):.1f} | model better in {sum(x<z for x,z in zip(A,B))}/{len(mixed)}")
const = np.median(np.concatenate([L.Y[f][L.Y[f]!=0] for f in L.old]))
lose=[]
for f in mixed:
    k=(L.Y[f]!=0)&L.FEAT[f][1]
    a=np.median(np.abs(L.Y[f]-m(f))[k]); c=np.median(np.abs(L.Y[f][k]-const))
    if a>=c: lose.append((f[:14], round(float(a),1), round(float(c),1)))
print("loses to constant:", lose)
# meiryo latin vs verdana
from kern_lib import load
a=load(os.path.join(L.D,"meiryo.ttc")); b=load(os.path.join(L.D,"verdana.ttf"))
for c in "HOnaTV":
    ga,gb=a.getBestCmap()[ord(c)], b.getBestCmap()[ord(c)]
    print(c, a["hmtx"][ga][0], b["hmtx"][gb][0], end="; ")
va=L.Y["meiryo.ttc"]; vb=L.Y["verdana.ttf"]; k=(va!=0)&(vb!=0)
print("\nshared kerned", int(k.sum()), "corr", round(float(np.corrcoef(va[k],vb[k])[0,1]),2) if k.sum()>5 else None)
# without meiryo
g=[x for x in mixed if x!="meiryo.ttc"]
got=[L.metrics(x,m(x)) for x in g]; print("without meiryo: topN", round(float(np.mean([q[1] for q in got if q[1] is not None])),3), "r", round(float(np.mean([q[0] for q in got])),3))
# tool fallback: each pair's target = its own glyphs against themselves
def fallback(fn):
    ref = measure(fn)  # target(H,n) - value
    t = {}
    for c in string.ascii_letters:
        if c+c in ref: t[c] = ref[c+c]
    return {k: ref[k] - (t[k[0]] + t[k[1]]) / 2 for k in ref if k[0] in t and k[1] in t}
rs=[];ps=[]
for f in mixed:
    pr=fallback(f); vec=np.full(2704, 1e9); 
    for k,v in pr.items(): vec[L.IDX[(k[0],k[1])]]=v
    y=L.Y[f]; kk=(y!=0)&(vec<1e8)
    rs.append(np.corrcoef(vec[kk],y[kk])[0,1]); N=int((y<=-40).sum())
    if N>=5: ps.append(np.mean(y[np.argsort(vec,kind="stable")[:N]]<=-20))
print("tool self-pair fallback, new mixed: r", round(float(np.mean(rs)),3), "topN", round(float(np.mean(ps)),3))
