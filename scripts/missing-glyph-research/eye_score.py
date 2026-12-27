"""Scores the eye test: locked estimates against the sealed letters, by the person's sorting."""
import pickle, hashlib
import numpy as np
AL="abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ"
for l in open("eye_frozen.txt"):
    h,f=l.split(" *"); f=f.strip()
    print("lock ok" if hashlib.sha256(open(f,"rb").read()).hexdigest()==h else "LOCK BROKEN",f)
key=pickle.load(open("sealed_eye/key.pkl","rb")); IX=pickle.load(open("ch_w.pkl","rb"))[0]; D0=pickle.load(open("la.pkl","rb")); D=[D0[i] for i in IX]; F=np.array([d["F"] for d in D])
S=open("eye_sorted.txt").read().split()
def rd(f):
    o={}
    for l in open(f):
        p=l.split()
        for c,v in zip(p[1::2],p[2::2]): o[int(p[0]),c]=np.array([float(x) for x in v.split("/")])
    return o
E0=rd("eye_est0.txt"); R=[rd(f"eye_rev{r}.txt") for r in (1,2,3)]; assert all(set(x)==set(E0) for x in R) and len(E0)==48
raw=[]
for r in (1,2,3):
    o={}
    for l in open(f"eye_round{r}.txt"):
        a=int(l.split()[1][:-1]); p=l.split(":",1)[1].split("|")[0].split()
        for c,v in zip(p[::2],p[1::2]): o[a,c]=np.array([float(x) for x in v.split("/")])
    raw.append(o)
T={(a,c):F[key[a-1]["i"],AL.index(c),:2] for a,c in E0}
for a,e in enumerate(key,1): print(a,D[e["i"]]["fam"],"|"," / ".join(f"{D[j]['fam']} {s} {x:.2f}" for j,s,x in zip(e["match"],S[a-1],e["score"])))
med=lambda v:float(np.median(v))
print("first estimates, all 48: advance %.1f, ink %.1f"%tuple(med([abs(E0[k]-T[k])[q] for k in E0]) for q in (0,1)))
def table(only=None,name=""):
    print("\n"+name)
    for g,nm in (("S","siblings"),("C","cousins")):
        res=[]
        for q in (0,1):
            b,af,rw,imp,wt=[],[],[],[],[]
            for a,c in E0:
                if only and a not in only: continue
                rs=[r for r in range(3) if S[a-1][r]==g]
                if not rs: continue
                t=T[a,c][q]; e0=abs(E0[a,c][q]-t); b.append(e0); af.append(np.mean([abs(R[r][a,c][q]-t) for r in rs])); rw.append(np.mean([abs(raw[r][a,c][q]-t) for r in rs]))
                for r in rs:
                    if R[r][a,c][q]!=E0[a,c][q]:
                        d=abs(R[r][a,c][q]-t)-e0; imp.append(1. if d<0 else .5 if d==0 else 0.); wt.append(1/len(rs))
            res.append((b,af,rw,imp,wt)); p=lambda b,af,imp,wt:f"median {med(b):.1f} -> {med(af):.1f} ({100*(med(af)/med(b)-1):+.0f} %), mean {np.mean(b):.1f} -> {np.mean(af):.1f}; improved {100*np.average(imp,weights=wt):.0f} % of {len(imp)} changes"
            print(f"  {nm:9s}{('advance','ink width')[q]:10s} n={len(b):2d} {p(b,af,imp,wt)}; look-alike's raw number {med(rw):.1f}")
        b,af,rw,imp,wt=[sum((r[z] for r in res),[]) for z in range(5)]; print(f"  {nm:9s}{'both':10s} n={len(b):2d} {p(b,af,imp,wt)}")
        fonts=sorted({a for a,c in E0 if (not only or a in only) and g in S[a-1]}); d=[]
        for a in fonts:
            k=[(a,c) for a2,c in E0 if a2==a]; rs=[r for r in range(3) if S[a-1][r]==g]; d.append(np.mean([[abs(R[r][x]-T[x]).mean() for r in rs] for x in k])-np.mean([abs(E0[x]-T[x]).mean() for x in k]))
        rng=np.random.default_rng(1); bs=[np.mean(rng.choice(d,len(d))) for _ in range(4000)]; print(f"  {nm}: fonts better {sum(x<0 for x in d)} of {len(d)}; mean change {np.mean(d):+.1f}, 90 % range {np.quantile(bs,.05):+.1f} to {np.quantile(bs,.95):+.1f}")
table(None,"ALL FONTS")
print("\nlargest misses of the first estimate (est/true advance, ink):")
for k in sorted(E0,key=lambda k:-abs(E0[k]-T[k]).max())[:12]: print(" ",k,E0[k],T[k].round(),"revised advance",[int(r[k][0]) for r in R],S[k[0]-1])
sc={g:sorted(round(x,2) for e,s in zip(key,S) for x,y in zip(e["score"],s) if y==g) for g in "SC"}; print("matcher scores S",sc["S"],"\nC",sc["C"],"sibling closer: %.2f"%np.mean([(x<y)+.5*(x==y) for x in sc["S"] for y in sc["C"]]))
