"""Tests the critic on designers' letters, on faults and on the agent's drafts. Needs crit.pkl (crit.py measure)."""
import hashlib,pickle,os
import numpy as np
from collections import defaultdict
AL="abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ"; MS=("weight","width","white"); FA=.02
base,style,M,X,Q=pickle.load(open("crit.pkl","rb")); M=np.array(M); n=len(M); top=np.array([b.split()[0] for b in base]); cnt={t:(top==t).sum() for t in top}; w=np.array([1/cnt[t] for t in top]); fold=np.array([hashlib.md5((t+"f").encode()).digest()[0]%8 for t in top])
def fit(Y,ww,c,vis):
    o=[j for j in vis if j!=c]; mu,my=np.average(Y[:,o],axis=0,weights=ww),np.average(Y[:,c],weights=ww); Z=Y[:,o]-mu
    b=np.linalg.solve(Z.T@(ww[:,None]*Z)+30*Z.var()*ww.mean()*np.eye(len(o)),Z.T@(ww*(Y[:,c]-my))); return lambda y:my+(y[...,o]-mu)@b
def wq(v,ww,q): s=np.argsort(v); c=np.cumsum(ww[s])/ww.sum(); return v[s][min(np.searchsorted(c,q),len(v)-1)]
def oof(m,c,vis,use):
    r=np.full(n,np.nan)
    for f in range(8):
        T=use&(fold!=f); V=use&(fold==f)
        if V.any(): r[V]=M[V,c,m]-fit(M[T][:,:,m],w[T],c,vis)(M[V][:,:,m])
    return r
al=np.ones(n,bool); full=list(range(52)); RES=np.array([[oof(m,c,full,al) for c in range(52)] for m in range(3)]).transpose(2,1,0)       # font, letter, measure
TH=np.zeros((8,52,3))
for f in range(8):
    T=fold!=f
    for c in range(52):
        for m in range(3): TH[f,c,m]=wq(np.abs(RES[T,c,m]),w[T],1-FA)
fam=lambda A:float(np.mean([np.mean(A[top==t]) for t in sorted(set(top))]))
print(n,"designs,",len(cnt),"family groups. Designers' letters flagged (each family once):")
Fl=np.abs(RES)>TH[fold]; print("  "+", ".join(f"{k} {100*fam(Fl[:,:,m].mean(1)):.1f} %" for m,k in enumerate(MS)),"| any of the three %.1f %%"%(100*fam(Fl.any(2).mean(1))))
for s in ("serif","sans","slanted serif","slanted sans","hand/display"): I=np.array([x==s for x in style]); print(f"    {s}: "+", ".join(f"{k} {100*Fl[I][:,:,m].mean():.1f}" for m,k in enumerate(MS)))
print("typical allowed range: "+", ".join(f"{k} {np.median(TH[:,:,m]):.3f}" for m,k in enumerate(MS)),"(weight as a log, others in x-heights)")
print("faults caught (right direction), each family once:")
for m,k in enumerate(MS):
    out=[]
    for z in (10,20,30):
        for s in (1,-1):
            H=np.full((n,52),np.nan)
            for i in range(n):
                for c in range(52):
                    if (c,(k,s*z)) in X[i]: r=RES[i,c,m]+X[i][c,(k,s*z)][m]-M[i,c,m]; H[i,c]=(abs(r)>TH[fold[i],c,m]) and (r>0)==(s>0)
            out.append((s*z,100*fam(np.nanmean(H,1))))
    print(f"  {k}: "+", ".join(f"{a:+d}: {b:.0f} %" for a,b in out)+f" | mean of +-20: {np.mean([b for a,b in out if abs(a)==20]):.0f} %")
print("\nthe agent's drafts (values: draft / critic expects / designer)"); tot=defaultdict(lambda:[0,0]); small=defaultdict(list)
for tag,f,K,D,xh in Q:
    vis=[i for i in range(52) if not np.isnan(K[i,0]) and AL[i] not in D]; nam=os.path.basename(f).lower(); same=(np.abs(M[:,vis]-K[vis]).max(2)<.004).sum(1)>10
    use=~same&~np.array([t.lower()[:6] in nam for t in top]); rel=sorted(set(top[~use]))
    for c,(d,o) in D.items():
        i=AL.index(c)
        for m,k in enumerate(MS):
            r=oof(m,i,vis,use); th=wq(np.abs(r[use]),w[use],1-FA); p=float(fit(M[use][:,:,m],w[use],i,vis)(K[None,:,m])[0]); e,q=d[m]-o[m],d[m]-p; fl=abs(q)>th; small[k].append((abs(e),abs(p-o[m]),fl,abs(q)/th))
            if fl: good=abs(p-o[m])<abs(e); tot[k][0]+=good; tot[k][1]+=1; print(f"  {tag} {c} {k}: {d[m]:.2f} / {p:.2f} / {o[m]:.2f}  {'RIGHT' if good else 'wrong'}{'' if (q>0)==(e>0) else ' (wrong direction)'}")
for k in MS:
    a=np.array(small[k]); print(f"{k}: flags {tot[k][1]}, right {tot[k][0]} | all {len(a)} drafts: typical error of the draft {np.median(a[:,0]):.3f}, of the critic's expectation {np.median(a[:,1]):.3f} | critic nearer than the draft in {int((a[:,1]<a[:,0]).sum())} | order by suspicion against real error: {np.corrcoef(a[:,3].argsort().argsort(),a[:,0].argsort().argsort())[0,1]:.2f}")
