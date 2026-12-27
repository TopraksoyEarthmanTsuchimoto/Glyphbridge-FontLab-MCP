import hashlib,json,pickle
import numpy as np
from look import flat,patch,plt
from crit import shape,polys
for l in open("dr_frozen.txt"):
    h,f=l.split(" *"); assert hashlib.sha256(open(f.strip(),"rb").read()).hexdigest()==h,f
print("all locks ok"); K=pickle.load(open("sealed_dr/key.pkl","rb")); G=pickle.load(open("la_G.pkl","rb")); D=pickle.load(open("la.pkl","rb")); V=json.load(open("dr_v1.json")); O=pickle.load(open("dr_v2.pkl","rb")); WEIGHT="2S 3S 7S 3k 6B 7k 8K 2a 8s".split(); WHITE="1a 4g 4G 7S 8K".split()
off=lambda g,t:100*g.symmetric_difference(t).area/t.area; th=lambda g:2*g.area/g.length; R={}; f,ax=plt.subplots(4,8,figsize=(26,16))
from shapely.affinity import translate
for a,e in enumerate(K,1):
    print(a,D[e["i"]]["fam"],e["style"])
    for z,c in enumerate(e["hid"]):
        k=f"{a}{c}"; p,ad=G[e["i"]][c]; t=shape(p); g=shape(flat(V[k][1])); h,ah=O.get(k,(g,V[k][0])); sh=lambda g:min(off(translate(g,s,0),t) for s in range(-60,61,3)); R[k]=(off(g,t),off(h,t),sh(g),sh(h))
        print(f"  {k}: area off {R[k][0]:5.1f} -> {R[k][1]:5.1f} | shifted {R[k][2]:5.1f} -> {R[k][3]:5.1f} | strokes {th(g):.0f} -> {th(h):.0f}, designer {th(t):.0f} | advance {V[k][0]} -> {ah:.0f}, designer {ad:.0f} {'' if k in O else '(not corrected)'}")
        b=ax[(a-1)//2,((a-1)%2)*4+z*2]
        for q,(s,col) in enumerate(((g,"#dd2200"),(h,"#dd2200"))):
            b=ax[(a-1)//2,((a-1)%2)*4+z*2+q]; b.add_patch(patch(polys(t),fc="#0077cc",alpha=.5)); b.add_patch(patch(polys(s),fc=col,alpha=.5)); b.autoscale_view(); b.set_aspect("equal"); b.axis("off"); b.set_title(f"{k} v{q+1}: {R[k][q]:.0f} %",fontsize=15)
f.tight_layout(); f.savefig("dr_compare.png",dpi=60)
C=[k for k in R if k in O]; A=np.array([R[k] for k in C]); al=np.array(list(R.values()))
print(f"\nfirst drafts, all 16: median {np.median(al[:,0]):.1f} %, mean {al[:,0].mean():.1f} % (shifted {np.median(al[:,2]):.1f})")
def line(n,S): A=np.array([R[k] for k in S]); print(f"{n} ({len(S)}): total error {A[:,0].sum():.0f} -> {A[:,1].sum():.0f} ({100*(A[:,1].sum()/A[:,0].sum()-1):+.0f} %), improved {int((A[:,1]<A[:,0]).sum())} | shifted {100*(A[:,3].sum()/A[:,2].sum()-1):+.0f} %, improved {int((A[:,3]<A[:,2]-1e-9).sum())}")
line("CORRECTED",C); line("weight only",[k for k in C if k not in WHITE]); line("white only",[k for k in C if k not in WEIGHT]); line("all 16",list(R))
N=pickle.load(open("dr_num.pkl","rb")); d=[]
for a,e in enumerate(K,1):
    for c in e["hid"]:
        k=f"{a}{c}"; t=np.log(th(shape(G[e["i"]][c][0]))); (o,q,_),_2=N[k][0]; xh=np.log(N[k][1]); d.append((abs(o+xh-t),abs(q+xh-t)))
d=np.array(d); print(f"weight: typical distance to the designer: draft {100*np.median(d[:,0]):.1f} %, critic's expectation {100*np.median(d[:,1]):.1f} %; critic nearer in {int((d[:,1]<d[:,0]).sum())} of 16")
