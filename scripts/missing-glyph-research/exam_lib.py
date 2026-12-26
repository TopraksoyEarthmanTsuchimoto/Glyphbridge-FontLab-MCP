import json,os,pickle
import numpy as np
from collections import Counter,defaultdict
from ask20 import K8
from cat_table import KEYS
CODE=[{"2":"two-storey","1":"one-storey"},{"tail":"serif or tail","none":"no tail"},{"2":"two-storey","1":"one-storey"},{"line":"on the line","below":"descends"},{"bar":"bar or serif","plain":"plain"},{"upright":"upright","splayed":"splayed"},{"down":"down to the line","above":"stops above"},{"outside":"outside the bowl","enters":"enters the bowl"}]
NEW={3:"1 tail 2 line bar upright down enters",5:"2 tail 2 line bar upright down enters",6:"1 none 1 line plain upright above outside",7:"2 none 1 line plain upright down enters",11:"1 tail 2 line bar upright above enters",14:"2 tail 2 line bar upright down enters",15:"1 tail 2 line bar upright down enters",18:"1 - 2 line bar upright - enters",19:"2 none 1 line plain upright above enters",23:"2 none 1 line plain upright above enters",25:"2 none 1 line plain upright above enters",27:"1 tail 2 line bar upright down enters",28:"1 tail 1 below bar upright above enters",31:"1 tail 2 below bar splayed down outside",32:"2 tail - line bar upright down enters"}
def truth():
    T=pickle.load(open("exam.pkl","rb")); _,_,tr=pickle.load(open("t20_res.pkl","rb")); tr=dict(tr)
    fix={(6,"M: middle"):"stops above",(7,"Q: tail"):"enters the bowl",(8,"Q: tail"):"enters the bowl",(14,"Q: tail"):"enters the bowl",(8,"a: foot"):"no tail",(11,"a: foot"):"serif or tail",(19,"a: foot"):"serif or tail",(19,"g: storeys"):"one-storey",(19,"Q: tail"):None,(19,"J: top"):None}
    for (i,k),v in fix.items(): tr[i-1,k]=v
    out={}
    for i,r in enumerate(T,1):
        for k,m,c in zip(K8,CODE,NEW[i].split() if r["src"]=="new" else K8): out[i,k]=m.get(c) if r["src"]=="new" else tr[r["old"],k]
    return out,{i:r["src"] for i,r in enumerate(T,1)}
def answers(n):
    J=json.load(open(f"exam/{n}.json")); A,S={},{}
    for i in range(1,36):
        r=[str(x).strip() for x in J[str(i)]]; assert len(r)==9,(n,i,r); S[i]=r[0]; assert r[0] in ("serif","sans","slanted serif","slanted sans","hand/display"),(i,r[0])
        for k,m,c in zip(K8,CODE,r[1:]): assert c in m,(n,i,k,c); A[i,k]=m[c]
    return A,S
def catalogue(style):
    """the catalogue's word for each hidden choice, from the agent's own style and the visible letters"""
    D={r["id"]:r["style"] for r in pickle.load(open("designs2.pkl","rb"))}; C=pickle.load(open("classes3.pkl","rb")); X=pickle.load(open("exam_feat.pkl","rb")); vis=[k for k in KEYS if k[0] not in "agJMQ"]; adv={}
    for key in K8:
        tr=[j for j in C if C[j].get(key) is not None]; vals=sorted({C[j][key] for j in tr})
        def gain(k):
            g=defaultdict(Counter)
            for j in tr: g[(D[j],C[j].get(k) if k else 0)][C[j][key]]+=1
            return sum(n*np.log(max((n-.5)/sum(c.values()),1e-3)) for c in g.values() for n in c.values())
        b=max(vis,key=gain); b=b if gain(b)>gain(None)+2 else None
        for i in style:
            S=[j for j in tr if D[j]==style[i]]; Z=[j for j in S if b and C[j].get(b)==X[i-1].get(b)]; u=Z if b and len(Z)>=4 else S
            n=Counter(C[j][key] for j in u); p={v:(n[v]+1/len(vals))/(len(u)+1) for v in vals}; t=max(p,key=p.get); adv[i,key]=(t,p[t])
    return adv
