import pickle,string
import numpy as np
from collections import Counter
from multiprocessing import Pool
from cat_load import pic
from pilot import row,length
AL=string.ascii_lowercase+string.ascii_uppercase
def feat(r):
    try:
        G=r["G"]; k={}; P=[]; F=[]
        for c in AL:
            p,adv=G[c]; h=r["xh"] if c.islower() else r["cap"]; X=[x for q in p for x,y in q]; Y=[y for q in p for x,y in q]
            ys=np.linspace(min(Y),max(Y),62)[1:-1]+.01; R=[row(p,y) for y in ys]; L=np.array([length(z) for z in R]); mx=np.array([sum((b*b-a*a)/2 for a,b in z) for z in R]); A=L.sum(); dy=ys[1]-ys[0]; w=max(X)-min(X)
            F.append((adv,w,min(X),A*dy/1000,(L*ys).sum()/A,(mx.sum()/A-min(X))/w*1000)); P.append(np.pad(pic(p,-.45*h,1.55*h,30,30).astype(np.uint8),0).ravel())
        F=np.array(F); return dict(base=r["base"],fam=r["fam"],style=r.get("style"),F=F,P=np.array(P),xh=r["xh"],cap=r["cap"],lean=r["lean"]) if np.isfinite(F).all() else None
    except Exception: return None
if __name__=="__main__":
    A=[r for r in pickle.load(open("designs2.pkl","rb")) if not r["sc"]]; B=[r for r in pickle.load(open("fresh.pkl","rb")) if r["xh"]/r["cap"]<.9]; C=[r for r in pickle.load(open("exam.pkl","rb")) if r["src"]=="new"]
    for r in B+C:
        s="serif" if (r["serif"]==2 and r["nserif"]) or (r["slant"] and r["serif"]==2) else "sans"; r["style"]="hand/display" if r["pan"][0]==3 else ("slanted " if r["slant"] else "")+s
    R=A+B+C
    with Pool(8) as p: Q=p.map(feat,R,chunksize=4)
    K=[i for i,q in enumerate(Q) if q]; pickle.dump([Q[i] for i in K],open("la.pkl","wb")); pickle.dump([{c:R[i]["G"][c] for c in AL} for i in K],open("la_G.pkl","wb"))
    print(len(A),len(B),len(C),"->",len(K),"designs",len({Q[i]["base"].split()[0] for i in K}),"family groups",Counter(Q[i]["style"] for i in K))
