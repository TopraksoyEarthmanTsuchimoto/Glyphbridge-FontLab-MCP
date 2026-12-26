"""Hide each letter in turn. Settings chosen on half of the family groups, results from the other half."""
import hashlib,pickle
import numpy as np
from collections import defaultdict
from ch_match import blocks,BL
IX,SS,WW=pickle.load(open("ch_w.pkl","rb")); D=pickle.load(open("la.pkl","rb")); D=[D[i] for i in IX]; CX=[x for x in pickle.load(open("ch.pkl","rb"))[0] if x]
n=len(D); AL="abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ"
F=np.array([d["F"] for d in D]); P=np.array([d["P"] for d in D],np.float32); top=[d["base"].split()[0] for d in D]
# mismatch of every pair of fonts, letter by letter
M=np.zeros((52,n,n),np.float32)
for c in range(52):
    a=P[:,c]; s=a.sum(1); M[c]=(s[:,None]+s[None]-2*a@a.T)/((s[:,None]+s[None])/2+1e-6)
tot=M.sum(0); BB=blocks(CX,CX); zz=sum(WW.values()); base=sum(WW[k]*np.minimum(BB[k]/SS[k],4) for k in BL if k!="cls")/zz
ks=sorted({k for x in CX for k in x["cls"]}); KM=np.array([[[x["cls"].get(k)!=y["cls"].get(k) for y in CX] for x in CX] for k in ks],np.float32); ND=np.zeros((52,n,n))
for c in range(52): use=[z for z,k in enumerate(ks) if k[0]!=AL[c]]; ND[c]=base+WW["cls"]*np.minimum(KM[use].mean(0)/SS["cls"],4)/zz
adv=F[:,:,0]; mono=adv[:,:26].std(1)/adv[:,:26].mean(1)<.05; same=np.array([[(np.abs(adv[i]-adv[j])<1.5).sum() for j in range(n)] for i in range(n)]); same[np.ix_(mono,mono)]=0
rel=np.array([[top[i]==top[j] for j in range(n)] for i in range(n)])|(same>15)|(tot/52<.12)
half=np.array([hashlib.md5(t.encode()).digest()[0]%2 for t in top]); cnt={t:top.count(t) for t in top}; w=np.array([1/cnt[t] for t in top])
xr=np.array([d["xh"]/d["cap"] for d in D]); NM=["advance","ink width","left bearing","ink area","height of the middle","sideways balance"]
case=np.arange(52)<26
def fold(i): return int(hashlib.md5((top[i]+"f").encode()).digest()[0]%8)
folds=np.array([fold(i) for i in range(n)])
def ridge(q):
    """own letters, all fonts: prediction for every font and letter from fonts of other family groups"""
    out=np.zeros((n,52)); Y=F[:,:,q]
    for f in range(8):
        T=folds!=f; V=~T; ww=w[T]
        for c in range(52):
            o=[j for j in range(52) if j!=c]; mu,my=np.average(Y[T][:,o],axis=0,weights=ww),np.average(Y[T][:,c],weights=ww); X=Y[T][:,o]-mu
            b=np.linalg.solve(X.T@(ww[:,None]*X)+30*X.var()*ww.mean()*np.eye(51),X.T@(ww*(Y[T][:,c]-my))); out[V,c]=my+(Y[V][:,o]-mu)@b
    return out
def neigh(i,c,k):
    d=ND[c,i].copy(); d=np.where(rel[i],9,d); s=np.argsort(d); out=[]; used=set()
    for j in s:
        if d[j]>=9: break
        if top[j] in used: continue
        used.add(top[j]); out.append(j)
        if len(out)==k: break
    dd=d[out]; g=np.exp(-(dd-dd[0])/.15); return np.array(out),g/g.sum(),dd
def fam_med(E,I): 
    g=defaultdict(list)
    for i in I: g[top[i]].append(np.median(E[i]))
    return float(np.median([np.median(v) for v in g.values()]))
K=(3,5,8,12,20); NB={}
for i in range(n):
    for c in range(52): NB[i,c]=neigh(i,c,20)
res={}; tune=[i for i in range(n) if half[i]==0]; test=[i for i in range(n) if half[i]==1]
print(n,"designs; tuning on",len({top[i] for i in tune}),"family groups, testing on",len({top[i] for i in test}))
print(f"{'typical error':22s}{'nearest letters':>16s}{'all fonts':>11s}{'look-alikes':>13s}{'both':>8s}   settings")
for q,nm in enumerate(NM):
    Y=F[:,:,q]; A=ridge(q); RS=Y-A; near=np.zeros((n,52))
    for c in range(52):
        o=[j for j in range(52) if j!=c and case[j]==case[c]]
        for f in range(8):
            T=folds!=f; g=np.average(np.abs(Y[T][:,o]-Y[T][:,[c]]),axis=0,weights=w[T]); b=[o[z] for z in np.argsort(g)[:3]]; near[folds==f,c]=Y[folds==f][:,b].mean(1)
    best=None
    for k in K:
        L=np.zeros((n,52)); Bt=np.zeros((n,52))
        for i in range(n):
            for c in range(52):
                j,g,_=NB[i,c]; j,g=j[:k],g[:k]/g[:k].sum(); o=(case==case[c])&(np.arange(52)!=c)
                if q in (0,1,3): r=Y[i,o].sum()/Y[j][:,o].sum(1); L[i,c]=(g*r*Y[j,c]).sum()
                else: L[i,c]=(g*(Y[j,c]+Y[i,o].mean()-Y[j][:,o].mean(1))).sum()
                Bt[i,c]=(g*RS[j,c]).sum()
        for sh in (.3,.5,.7,1): 
            C=A+sh*Bt; e=(fam_med(np.abs(L-Y),tune),fam_med(np.abs(C-Y),tune))
            if best is None or e[0]<best[0][0]: best=((e[0],k,L),best[1] if best else (e[1],k,sh,C))
            if e[1]<best[1][0]: best=(best[0],(e[1],k,sh,C))
    L,C=best[0][2],best[1][3]; E={"near":np.abs(near-Y),"all":np.abs(A-Y),"look":np.abs(L-Y),"both":np.abs(C-Y)}; res[nm]=E
    print(f"{nm:22s}"+"".join(f"{fam_med(E[m],test):{z}.1f}" for m,z in (("near",16),("all",11),("look",13),("both",8)))+f"   {best[0][1]} look-alikes; with all fonts: {best[1][1]}, share {best[1][2]}")
E=res["ink width"]; print("\nink width by style, test half: all fonts / look-alikes / both")
for s in ("serif","sans","slanted serif","slanted sans","hand/display"):
    I=[i for i in test if D[i]["style"]==s]; print(f"  {s:14s} n={len(I):3d} "+" / ".join(f"{fam_med(E[m],I):.1f}" for m in ("all","look","both")))
print("by closeness of the best look-alike:"); dm=np.array([NB[i,0][2][0] for i in range(n)]); qs=np.quantile(dm[test],[0,1/3,2/3,1])
for a,b in zip(qs,qs[1:]): I=[i for i in test if a<=dm[i]<=b]; print(f"  distance {a:.2f}-{b:.2f}: "+" / ".join(f"{fam_med(E[m],I):.1f}" for m in ("all","look","both")))
def per(m,c): return np.median([np.median([E[m][i,c] for i in test if top[i]==t]) for t in {top[i] for i in test}])
pr=sorted(((per("all",c),AL[c],per("look",c),per("both",c)) for c in range(52)),reverse=True); print("hardest letters, all/look/both:"," ".join(f"{c} {a:.0f}/{l:.0f}/{b:.0f}" for a,c,l,b in pr[:12]),"| s,a,g,S,J:"," ".join(f"{c} {a:.0f}/{l:.0f}/{b:.0f}" for a,c,l,b in pr if c in "sagSJ"))
T=sorted({top[i] for i in test}); d=np.array([np.median([np.median(E["both"][i]) for i in test if top[i]==t])-np.median([np.median(E["all"][i]) for i in test if top[i]==t]) for t in T]); print("both better than all fonts in",(d<0).sum(),"of",len(T),"family groups")
pickle.dump((NB,dm,test),open("la_nb2.pkl","wb"))
