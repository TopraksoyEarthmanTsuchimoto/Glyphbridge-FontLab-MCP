import pickle
import numpy as np
from collections import Counter,defaultdict
from multiprocessing import Pool
from cat_class import classify
from cat_fix import extra
from cat_table import KEYS
K8=["a: storeys","a: foot","g: storeys","J: foot","J: top","M: sides","M: middle","Q: tail"]
V={"2":"two-storey","1":"one-storey","t":"serif or tail","n":"no tail","l":"on the line","d":"descends","b":"bar or serif","p":"plain","s":"splayed","u":"upright","D":"down to the line","A":"stops above","o":"outside the bowl","e":"enters the bowl"}
ME="2n1lpsAo 2t2lbuDo 1n1lpuAo 2n1lpuAe 1t2dbsDo 2t2lbuAo 1n1lpuAe 1n1lpsAe 2n1lpuDe 2n1lpuAo 1t2lbuDe 2t2lbuAo 2n1lpuAe 2t1lpuDe 2t2lbuDe 2t2lbuDe 2t2lbuDo 2n1lpuAe 1t1dbsDe 2n2dpuDo".split()
STY="sans,serif,slanted sans,sans,slanted serif,serif,slanted sans,hand/display,sans,sans,slanted serif,serif,hand/display,slanted sans,serif,serif,serif,sans,hand/display,sans".split(",")
def norm(o):
    for k in ("a: foot","n: foot"):
        if o.get(k) in ("tail","serif"): o[k]="serif or tail"
    return o
def both(r): i,o=classify(r); o.update(extra(r)[1]); return i,norm(o)
def reveal():
    from look import patch,plt
    T=pickle.load(open("t20.pkl","rb")); f,ax=plt.subplots(5,4,figsize=(21,15))
    for i,b in enumerate(ax.flat):
        G=T[i]["G"]; k=700/T[i]["cap"]; x=0
        for c in "agJMQO":
            p,w=G[c]; b.add_patch(patch([[(u*k,v*k) for u,v in q] for q in p],x,fc="black")); x+=w*k+90
        b.axhline(0,color="#e08080",lw=.6); b.set_xlim(-100,max(x,3900)); b.set_ylim(-330,860); b.set_aspect("equal"); b.axis("off"); b.set_title(str(i+1),loc="left",fontsize=13,color="#c00000",pad=0)
    f.subplots_adjust(0,0,1,.98,.01,.08); f.savefig("reveal20.png",dpi=70)
if __name__=="__main__":
    T=pickle.load(open("t20.pkl","rb"))
    for i,r in enumerate(T): r["id"]=i; r["sc"]=False
    with Pool(8) as p: X=dict(p.map(both,T))
    D={r["id"]:r["style"] for r in pickle.load(open("designs2.pkl","rb"))}; C=pickle.load(open("classes3.pkl","rb")); H="agJMQ"
    vis=[k for k in KEYS if k[0] not in H]; adv={}
    for key in K8:
        tr=[j for j in C if C[j].get(key) is not None]; vals=sorted({C[j][key] for j in tr})
        def gain(k):
            g=defaultdict(Counter); s=0
            for j in tr: g[(D[j],C[j].get(k) if k else 0)][C[j][key]]+=1
            for c in g.values():
                t=sum(c.values())
                for v,n in c.items(): s+=n*np.log(max((n-.5)/t,1e-3))
            return s
        best=max(vis,key=gain); best=best if gain(best)>gain(None)+2 else None
        for i in range(20):
            S=[j for j in tr if D[j]==STY[i]]; Z=[j for j in S if best and C[j].get(best)==X[i].get(best)]
            use=Z if best and len(Z)>=4 else S; n=Counter(C[j][key] for j in use); p={v:(n[v]+1/len(vals))/(len(use)+1) for v in vals}; t=max(p,key=p.get); adv[i,key]=(t,round(p[t],2),best if use is Z else None)
        print(key,"clue:",best)
    me={(i,k):V[c] for i,s in enumerate(ME) for k,c in zip(K8,s)}
    truth={(i,k):X[i].get(k) for i in range(20) for k in K8}
    pickle.dump((adv,me,truth),open("t20_res.pkl","wb")); reveal()
    for i in range(20): print(i+1,[truth[i,k] for k in K8])
