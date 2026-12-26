import json,pickle
import numpy as np
from collections import Counter,defaultdict
from multiprocessing import Pool
D={r["id"]:r for r in pickle.load(open("designs2.pkl","rb"))}; C=pickle.load(open("classes2.pkl","rb"))
def put(k,v,ids):
    for i in ids: C[i][k]=v
lcs=[i for i in D if not D[i]["sc"]]
put("a: storeys","one-storey",[166]); put("g: storeys","two-storey",[29,45,67,105,159]); put("y: form","u-form",[45,69,126,137,138,145,50,54,81,152,156,161,166,167,171])
put("t: foot","curved",lcs); put("t: foot","straight",[97,106,107,163,167,171]); put("1: foot","serif",[12,87,101,110,109]); put("1: foot","plain",[60,61,88,106,107]); put("figures","lining",[84,95,170])
put("3: top","flat",[45,162,156,171,161]); put("v: form","round",[54,166,171]); put("u: right stem","ends on the line",[34,87,101,110,106,107,64,114,139,167,171])
for o in C.values():
    for k in ("a: foot","l: foot","n: foot"):
        if o.get(k) in ("tail","serif") and k!="l: foot": o[k]="serif or tail"
    o.pop("_gleft",None)
STY=["serif","sans","slanted serif","slanted sans","hand/display"]
KEYS=["a: storeys","a: foot","g: storeys","y: form","k: joint","f: foot","t: foot","l: foot","n: foot","u: right stem","e: bar","v: form","w: middle","G: bar","I: bars","J: foot","J: top","K: joint","M: sides","M: middle","P: bowl","Q: tail","R: leg","W: middle","figures","0: inside","1: foot","3: top","4: top"]
def fam(i): return D[i]["base"].split()[0]
def guess(tr,key,i,use):
    """class shares among the training designs, after the clues in use; one extra vote spread evenly"""
    v=sorted({C[j][key] for j in tr}); S=[j for j in tr if all((D[j]["style"] if u=="style" else C[j].get(u))==(D[i]["style"] if u=="style" else C[i].get(u)) for u in use)]
    n=Counter(C[j][key] for j in S); t=sum(n.values())+1; return {x:(n[x]+1/len(v))/t for x in v},len(S)
def test(key):
    ids=[i for i in D if C[i].get(key) is not None]; out=[]
    for i in ids:
        tr=[j for j in ids if fam(j)!=fam(i)]; r={"id":i,"style":D[i]["style"]}
        # best single clue: the one that predicts best inside the training designs, looked for with the style known
        def gain(k):
            s=0
            g=defaultdict(Counter)
            for j in tr: g[(D[j]["style"],C[j].get(k))][C[j][key]]+=1
            for c in g.values():
                t=sum(c.values())
                for v,n in c.items(): s+=n*np.log(max((n-1+.5)/(t-1+1),1e-3))
            return s
        # another choice about the same letter is not a clue: the letter is missing
        ks=[k for k in KEYS if k[0]!=key[0] and C[i].get(k) is not None]; b=max(ks,key=gain); r["use"]=b if gain(b)>gain("none")+2 else None
        for m,use in (("overall",[]),("style",["style"]),("clue",["style"]+([r["use"]] if r["use"] else []))):
            p,n=guess(tr,key,i,use)
            if m=="clue" and n<4: p,n=guess(tr,key,i,["style"])
            top=max(p,key=p.get); r[m]=(top==C[i][key],p[top])
        out.append(r)
    return key,out
if __name__=="__main__":
    pickle.dump(C,open("classes3.pkl","wb")); cat={}
    print("designs per style",Counter(D[i]["style"] for i in D))
    print(f"{'choice':46s}"+"".join(f"{s:>15s}" for s in STY))
    for k in KEYS:
        tot=Counter(C[i][k] for i in D if C[i].get(k) is not None)
        for v,_ in tot.most_common():
            cells=[]
            for s in STY:
                z=[C[i][k] for i in D if D[i]["style"]==s and C[i].get(k) is not None]; cells.append(100*z.count(v)/len(z))
            cat[k+" = "+v]=dict(zip(STY,[round(c) for c in cells])); print(f"{k+' = '+v:46s}"+"".join(f"{c:14.0f}%" for c in cells))
    json.dump(cat,open("catalogue.json","w"),indent=1)
    with Pool(8) as p: T=dict(p.map(test,KEYS,chunksize=1))
    pickle.dump(T,open("cat_test.pkl","wb"))
    print(f"\n{'right guesses, %':16s}{'overall':>9s}{'style':>7s}{'+clue':>7s}   usual clue")
    for k in KEYS:
        o=T[k]; f=lambda m:100*np.mean([r[m][0] for r in o]); print(f"{k:16s}{f('overall'):9.0f}{f('style'):7.0f}{f('clue'):7.0f}   {Counter(r['use'] for r in o).most_common(2)}")
    A=[r for o in T.values() for r in o]; mean=lambda m,S=None:100*np.nanmean([np.mean([r[m][0] for r in o if S is None or r["style"]==S] or [np.nan]) for o in T.values()])
    print("average over choices: overall %.1f style %.1f +clue %.1f"%tuple(mean(m) for m in ("overall","style","clue")))
    for s in STY: print(f"  {s:15s} overall {mean('overall',s):.1f} style {mean('style',s):.1f} +clue {mean('clue',s):.1f}")
    for lo,hi in ((.9,1.01),(.75,.9),(0,.75)):
        z=[r["clue"][0] for r in A if lo<=r["clue"][1]<hi]; print(f"catalogue says {lo:.2f}-{min(hi,1):.2f} sure: {100*len(z)/len(A):.0f} % of the cases, right in {100*np.mean(z):.0f} %")
