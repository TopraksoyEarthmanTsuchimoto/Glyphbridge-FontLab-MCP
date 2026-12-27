"""The critic, first version: weight, width and white space of a letter predicted from the font's other letters.
crit.py measure = measure all designs, faults and the agent's drafts (crit.pkl); crit.py = test."""
import json,hashlib,os,pickle,sys
import numpy as np
from multiprocessing import Pool
from shapely.geometry import Polygon
from shapely.ops import unary_union
from pilot import row
AL="abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ"; MS=("weight","width","white")
def area(q): return sum(a[0]*b[1]-b[0]*a[1] for a,b in zip(q,q[1:]+q[:1]))/2
def shape(p):
    p=[q for q in p if len(q)>2 and abs(area(q))>1]; s=np.sign(area(max(p,key=lambda q:abs(area(q)))))
    g=unary_union([Polygon(q).buffer(0) for q in p if np.sign(area(q))==s]); o=[Polygon(q).buffer(0) for q in p if np.sign(area(q))!=s]
    return g.difference(unary_union(o)) if o else g
def polys(g):
    out=[]
    for z in (g.geoms if hasattr(g,"geoms") else [g]):
        if z.is_empty: continue
        out.append(list(z.exterior.coords)[:-1]); out+=[list(r.coords)[:-1] for r in z.interiors]
    return out
def meas(g,adv,h,xh,lean=0):
    """stroke thickness, ink width, white at both sides (depth limited, slant taken out); in x-heights"""
    x0,_,x1,_=g.bounds; t=2*g.area/g.length; cap=.4*xh; P=polys(g); L=R=0; ys=np.linspace(.03*h,.97*h,40)+.013
    for y in ys:
        v=[(a-lean*y,b-lean*y) for a,b in evenodd(P,y)]; L+=min(v[0][0],cap+0) if v else cap; R+=min(adv-v[-1][1],cap) if v else cap
    return [np.log(t/xh),(x1-x0)/xh,(L+R)/len(ys)/xh]
def evenodd(P,y):
    xs=sorted(x0+(y-y0)*(x1-x0)/(y1-y0) for p in P for (x0,y0),(x1,y1) in zip(p,p[1:]+p[:1]) if (y0<=y)!=(y1<=y)); return list(zip(xs[::2],xs[1::2]))
def lean_of(G,xh):
    a,b=row(G["l"][0],xh*.3),row(G["l"][0],xh*.7); return (b[0][0]-a[0][0])/(xh*.4) if a and b else 0
from shapely.affinity import scale,translate
def faults(g,adv,xh):
    """name -> (shape, advance); strokes made thicker or thinner, the letter wider or narrower, the sides moved"""
    t=2*g.area/g.length; x0,_,x1,_=g.bounds; out={}
    for k in (10,20,30):
        for s in (1,-1):
            d=t*k/100/2*s; b=g.buffer(d,join_style=2,mitre_limit=3)
            if not b.is_empty: out["weight",s*k]=(b,adv)
            f=1+s*k/100; out["width",s*k]=(scale(g,f,1,origin=(x0,0)),adv+(x1-x0)*(f-1))
            e=xh*.1*k/10/2*s; out["white",s*k]=(translate(g,e,0),adv+2*e)       # white on both sides together +-10, 20, 30 % of the x-height
    return out
def one(a):
    G,xh,cap,flt=a; L=lean_of(G,xh); M=np.full((52,3),np.nan); X={}
    for i,c in enumerate(AL):
        if c not in G: continue
        try:
            g=shape(G[c][0]); h=xh if c.islower() else cap; M[i]=meas(g,G[c][1],h,xh,L)
            if flt:
                for k,(b,v) in faults(g,G[c][1],xh).items(): X[i,k]=meas(b,v,h,xh,L)
        except Exception: M[i]=np.nan
    return M,X
def drafts():
    from look import flat
    out=[]
    def add(tag,known,O,D):
        kn=json.load(open(known)); G={c:([[tuple(p) for p in q] for q in v["polys"]],v["adv"]) for c,v in kn.items() if c in AL}; top=lambda c:max(y for q in G[c][0] for x,y in q)
        out.append((tag,O["file"],G,top("x"),top("H"),{c:([[tuple(p) for p in q] for q in v["polys"]],v["adv"]) for c,v in O["glyphs"].items()},{c:(flat(d),adv) for c,(adv,d) in D.items()}))
    for k in ("sans","display","italic"): add(k,f"trial_{k}/known.json",json.load(open(f"sealed/{k}.json")),{c:(v["adv"],v["d"]) for c,v in json.load(open(f"d_{k}.json")).items()})
    V=json.load(open("v1.json"))
    for n in range(1,7): add(f"f{n}",f"trial_f{n}/known.json",json.load(open(f"sealed/f{n}.json")),V[f"f{n}"])
    from cat_load import load
    f=json.load(open("sealed/font.json"))["file"]; g=load((f,0))["G"]; D=json.load(open("drafts_v1.json")); G={c:g[c] for c in AL if c not in D}; top=lambda c:max(y for q in G[c][0] for x,y in q)
    out.append(("font",f,G,top("x"),top("H"),{c:g[c] for c in D},{c:(flat(v["d"]),v["adv"]) for c,v in D.items()})); return out
if __name__=="__main__" and sys.argv[1:]==["measure"]:
    D=pickle.load(open("la.pkl","rb")); G=pickle.load(open("la_G.pkl","rb"))
    with Pool(8) as p: R=p.map(one,[(g,d["xh"],d["cap"],True) for g,d in zip(G,D)],chunksize=4)
    Q=[]
    for tag,f,g,xh,cap,O,dr in drafts():
        L=lean_of(g,xh); m=lambda c,p,a: meas(shape(p),a,xh if c.islower() else cap,xh,L); Q.append((tag,f,one((g,xh,cap,False))[0],{c:(m(c,*dr[c]),m(c,*O[c])) for c in dr},xh))
    pickle.dump(([d["base"] for d in D],[d["style"] for d in D],[r[0] for r in R],[r[1] for r in R],Q),open("crit.pkl","wb")); M=np.array([r[0] for r in R]); print("designs",len(M),"letters not measured",int(np.isnan(M[:,:,0]).sum()),"drafts",sum(len(q[3]) for q in Q))
