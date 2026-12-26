import glob,hashlib,os,pickle
import numpy as np
from collections import defaultdict
from multiprocessing import Pool
BL=["sk","w","wide","contrast","serif","square","sharp","term","mono","lean","prop","cls","weight"]
def blocks(Q,X,only=None):
    """distance of every query to every pool design, measure by measure; only = letters used"""
    L=np.arange(52) if only is None else only; B={}
    sq=np.array([q["sk"][L] for q in Q]).reshape(len(Q),-1); sx=np.array([x["sk"][L] for x in X]).reshape(len(X),-1); B["sk"]=1-sq@sx.T/len(L)
    wq=np.array([q["w"][L] for q in Q]); wx=np.array([x["w"][L] for x in X]); a,b=wq-wq.mean(1,keepdims=True),wx-wx.mean(1,keepdims=True); B["w"]=np.sqrt(((a[:,None]-b[None])**2).mean(2)); B["wide"]=np.abs(wq.mean(1)[:,None]-wx.mean(1)[None])
    for k in ("contrast","serif","square","sharp","mono","lean","prop","weight"):
        a,b=np.array([q[k] for q in Q]),np.array([x[k] for x in X]); B[k]=np.abs(a[:,None]-b[None]).mean(2)
    a,b=np.array([q["term"] for q in Q]),np.array([x["term"] for x in X]); ok=(a[:,None]>=0)&(b[None]>=0); B["term"]=(np.abs(a[:,None]-b[None])*ok).sum(2)/np.maximum(ok.sum(2),1)
    ks=sorted({k for x in X for k in x["cls"]}); B["cls"]=np.array([[np.mean([q["cls"].get(k)!=x["cls"].get(k) for k in ks]) for x in X] for q in Q]); return B
def total(B,S,W): return sum(W[k]*np.minimum(B[k]/S[k],4) for k in BL)/sum(W.values())
def ranks(d,T): return np.array([1+min((d[i]<d[i,t]).sum() for t in T[i]) for i in range(len(d))])
def oldP(a):
    from cat_load import load,sig
    from la_pool import feat
    f,i=a
    try: r=feat(sig(load((f,0)))); return i,(r["P"],r["xh"]/r["cap"])
    except Exception: return i,None
if __name__=="__main__":
    X,Y=pickle.load(open("ch.pkl","rb")); OLD=pickle.load(open("la.pkl","rb")); I=[i for i,x in enumerate(X) if x]; X=[X[i] for i in I]; OLD=[OLD[i] for i in I]; assert all(x["base"]==o["base"] for x,o in zip(X,OLD))
    sl=lambda r:abs(r["lean"][0])>.06; Q,T=[],[]
    for y in Y:
        t=[j for j,x in enumerate(X) if x["base"]==y["base"] and sl(x)==sl(y) and abs(x["wide" if 0 else "weight"][0]-y["weight"][0])>.2]
        if t: Q.append(y); T.append(t)
    key=lambda q:q["base"].split()[0]; half=np.array([hashlib.md5((key(q)+"k").encode()).digest()[0]%2 for q in Q]); g=defaultdict(int)
    for q in Q: g[key(q)]+=1
    wt=np.array([1/g[key(q)] for q in Q]); print(len(Q),"tests from",len(g),"families; stems differ by at least 22 %; tuning on",len({key(q) for q,h in zip(Q,half) if h==0}),"families, testing on",len({key(q) for q,h in zip(Q,half) if h}))
    B=blocks(Q,X); BX=blocks(X,X); S={k:np.median(BX[k][~np.eye(len(X),dtype=bool)])+1e-9 for k in BL}
    sc=lambda d,m:np.average(1/ranks(d,T)[m],weights=wt[m]); tu,te=half==0,half==1; rng=np.random.default_rng(4); W={k:1. for k in BL}
    def fix(W): W=dict(W); r=sum(v for k,v in W.items() if k!="weight"); W["weight"]=r/9; return W
    W=fix(W); best=sc(total(B,S,W),tu); print("even balance, tuning half: %.3f"%best)
    for it in range(500):
        V=dict(W); 
        for k in rng.choice([b for b in BL if b!="weight"],2,replace=False): V[k]=float(np.clip(V[k]*np.exp(rng.normal(0,.7)),.05,8))
        V=fix(V); s=sc(total(B,S,V),tu)
        if s>best: best,W=s,V
    z=sum(W.values()); print("balance:",", ".join(f"{k} {100*W[k]/z:.0f}" for k in sorted(BL,key=lambda k:-W[k])))
    # the matcher of the last round, on the same tests
    from fresh import ROOTS,walk
    dirs=[r"C:\Windows\Fonts",os.path.expandvars(r"%LOCALAPPDATA%\Microsoft\Windows\Fonts")]; pth={}
    for f in [f for d in dirs for f in glob.glob(d+r"\*")]+[f for r in ROOTS for f in walk(r)]: pth.setdefault(os.path.basename(f),f)
    with Pool(8) as p: P=dict(p.map(oldP,[(pth[q["file"]],i) for i,q in enumerate(Q)],chunksize=4))
    PX=np.array([o["P"] for o in OLD],np.float32); sx=PX.sum(2); xr=np.array([o["xh"]/o["cap"] for o in OLD]); do=np.zeros((len(Q),len(X)))
    for i in range(len(Q)):
        if P[i] is None: do[i]=9; print("unreadable",i); continue
        a=P[i][0].astype(np.float32); s=a.sum(1); do[i]=((s[None]+sx-2*np.einsum("cp,ncp->nc",a,PX))/((s[None]+sx)/2+1e-6)).mean(1)+.5*np.abs(xr-P[i][1])
    for nm,d in (("old matcher",do),("new, even balance",total(B,S,fix({k:1. for k in BL}))),("new, tuned",total(B,S,W))):
        r=ranks(d,T); print(f"{nm:18s} test half: right family first {100*np.average(r[te]==1,weights=wt[te]):.0f} %, among the first five {100*np.average(r[te]<=5,weights=wt[te]):.0f} %, typical place {np.median(r[te]):.0f} | all: first {100*np.average(r==1,weights=wt):.0f} %")
    pickle.dump((I,S,W),open("ch_w.pkl","wb"))
