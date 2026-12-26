import pickle, sys
import numpy as np
from multiprocessing import Pool
from collections import Counter
from cat_class import L, row, length
def extra(d):
    G,xh,cap,lean=d["G"],d["xh"],d["cap"],d["lean"]; o={}
    g=L(G["R"],cap); F=(.13,.18,.23,.28,.33); c=[(lambda q:(q[-1][0]+q[-1][1])/2+lean*cap*(.33-f) if len(q)>1 else None)(g.r(f)) for f in F]
    if None not in c:
        p=np.polyfit(F,np.array(c)/cap,2); dx=(c[0]-c[-1])/cap; o["R: leg"]="upright" if dx<.05 else "curved" if abs(p[0])>.9 else "straight, slanting"
    g=L(G["3"],cap); q=g.r(g.y1-.008); o["3: top"]="flat" if q and length(q)>.5*(g.x1-g.x0) else "round"
    o["P: bowl"]="closed" if L(G["P"],cap).holes() else "open"
    g=L(G["I"],cap); m=g.r(.5); e=[g.r(.02),g.r(.97)]; o["I: bars"]="bars or serifs" if m and all(z and length(z)>1.4*length(m) for z in e) else "plain"
    if not d["sc"]:
        g=L(G["n"],xh); q=g.r(.32)
        if q:
            a,b=q[-1]; w=b-a; E=[(z[-1][1]+lean*xh*(.32-f)-b)/w for f in (.012,.03,.06,.1,.14,.18) for z in [g.r(f)] if z]; m=max(E); o["n: foot"]="plain" if m<.3 else "serif" if E[0]>m-.2 else "tail"
        g=L(G["g"],xh); 
        # a two-storey g has no straight stem just under the bowl: ink at the left there
        z=g.r(-.06); o["_gleft"]=bool(z) and z[0][0]<g.x0+.45*(g.x1-g.x0)
    return d["id"],o
def sheet(a):
    n,items=a
    from look import patch,plt
    D=pickle.load(open("designs2.pkl","rb")); C=pickle.load(open("classes2.pkl","rb")); K=27; pal=["black","#d02020","#1060d0","#109040","#b08000"]
    R=[]
    for c,key,only in items:
        L_=[r for r in D if key in C[r["id"]] and (only is None or r["style"] in only)]; vals=[v for v,_ in Counter(C[r["id"]][key] for r in L_).most_common()]
        R+=[(c,key,vals,L_[i:i+K],i==0) for i in range(0,len(L_),K)]
    f,ax=plt.subplots(len(R),K,figsize=(21,.8*len(R)))
    for x in ax.flat: x.axis("off")
    for line,(c,key,vals,ds,first) in zip(ax,R):
        if first: line[0].text(0,1.0,key+"  "+"  ".join(f"{p}={v}" for p,v in zip(["black","red","blue","green"],vals)),transform=line[0].transAxes,fontsize=9)
        for x,r in zip(line,ds):
            p=r["G"][c][0]; k=700/(r["cap"] if c.isupper() or c.isdigit() else r["xh"]*1.45); X=[u*k for q in p for u,w in q]; Y=[w*k for q in p for u,w in q]; m=(min(X)+max(X))/2; my=(min(Y)+max(Y))/2; h=max(max(Y)-min(Y),(max(X)-min(X))*.9)/2+15
            x.add_patch(patch([[(u*k,w*k) for u,w in q] for q in p],0,fc=pal[vals.index(C[r["id"]][key])])); x.set_xlim(m-h*1.1,m+h*1.1); x.set_ylim(my-h,my+h); x.set_aspect("equal"); x.text(0,0,str(r["id"]),transform=x.transAxes,fontsize=6,color="#505050")
    f.subplots_adjust(.002,.002,.998,.985,.02,.2); f.savefig(f"fix_{n}.png",dpi=72)
if __name__=="__main__":
    D=pickle.load(open("designs2.pkl","rb")); C=pickle.load(open("classes.pkl","rb"))
    with Pool(8) as p:
        for i,o in p.map(extra,D,chunksize=3): C[i].update(o)
        for k in ("w: form","G: spur"): [o.pop(k,None) for o in C.values()]
        pickle.dump(C,open("classes2.pkl","wb"))
        for k in ("R: leg","3: top","P: bowl","I: bars","n: foot"): print(k,Counter(o.get(k) for o in C.values()))
        print("g sorted one-storey but ink at the left under the bowl:",[i for i,o in C.items() if o.get("g: storeys")=="one-storey" and o.get("_gleft")])
        SL=["slanted serif","slanted sans","hand/display"]
        p.map(sheet,[(0,[("g","g: storeys",None),("y","y: form",SL)]),(1,[("R","R: leg",None),("3","3: top",None)]),(2,[("k","k: joint",None),("K","K: joint",None)]),(3,[("u","u: right stem",["sans"]+SL),("n","n: foot",SL),("P","P: bowl",["serif"]+SL)])],chunksize=1)
