"""Stage 2 drawings: a glyph is (advance, [pieces added], [pieces cut], [pen paths (path, width)]). cg_draw.py FILE.py OUT.pkl picture.png"""
import pickle,sys
from shapely.geometry import Polygon,LineString
from shapely.ops import unary_union
from shapely.affinity import scale
from look import flat,patch,plt
from crit import polys
def pen(d,w,cap="flat"):
    q=flat(d+" Z")[0]; return LineString(q).buffer(w/2,cap_style={"flat":2,"round":1}[cap],join_style=1)
def glyph(add=(),cut=(),pens=(),mirror=None):
    g=[Polygon(flat(p)[0]).buffer(0) for p in add]+[pen(*p) for p in pens]
    if mirror is not None: g+=[scale(x,-1,1,origin=(mirror,0)) for x in g]
    g=unary_union(g); return g.difference(unary_union([Polygon(flat(p)[0]).buffer(0) for p in cut])) if cut else g
if __name__=="__main__":
    ns={}; exec(open(sys.argv[1],encoding="utf-8").read(),ns); V=ns["V"]; pickle.dump(V,open(sys.argv[2],"wb"))
    K=pickle.load(open("sealed_cg/key.pkl","rb")); G=pickle.load(open("la_G.pkl","rb")); D=pickle.load(open("la.pkl","rb")); f,ax=plt.subplots(4,1,figsize=(20,16))
    for b,(n,L) in zip(ax,((3,"no{0}ka{1}ex{2}Hp"),(4,"no{0}ka{1}ex{2}Hp"),(1,"no{0}pa{1}uv{2}Ho"),(9,"no{0}pa{1}uv{2}Ho"))):
        i=K[n-1]["i"]; k=700/D[i]["cap"]; x=0; ks=[c for m,c in V if m==n]
        import re
        for t in re.findall(r"\{\d\}|.",L):
            if t[0]=="{": adv,g=V[n,ks[int(t[1])]]; q=polys(g); col="#b02020"
            else: q,adv=G[i][t]; col="black"
            b.add_patch(patch([[(u*k,v*k) for u,v in p] for p in q],x,fc=col)); x+=adv*k
        for h in (0,D[i]["xh"]*k): b.axhline(h,color="#9bc",lw=.8,zorder=0)
        b.set_xlim(-40,7600); b.set_ylim(-330,860); b.set_aspect("equal",anchor="W"); b.axis("off")
    f.subplots_adjust(.003,0,1,1,0,.01); f.savefig(sys.argv[3],dpi=70)
