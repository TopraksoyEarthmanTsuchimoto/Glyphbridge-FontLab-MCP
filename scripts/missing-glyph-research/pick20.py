import pickle,random
from multiprocessing import Pool
def draw(a):
    n,part=a
    from look import patch,plt
    T=pickle.load(open("t20.pkl","rb")); f,ax=plt.subplots(len(part)*2,1,figsize=(21,len(part)*2.05))
    for z,i in enumerate(part):
        G=T[i]["G"]; k=700/T[i]["cap"]
        for j,t in enumerate(("bcdefhijklmnopqrstuvwxyz","ABCDEFGHIKLNOPRSTUVWXYZ0123456789?&$")):
            x=0; b=ax[2*z+j]
            for c in t:
                if c in "agJMQ" or c not in G: continue
                p,w=G[c]; b.add_patch(patch([[(u*k,v*k) for u,v in q] for q in p],x,fc="black")); x+=w*k+60
            b.set_xlim(-700,max(x,22000)); b.set_ylim(-290,830); b.set_aspect("equal",anchor="W"); b.axis("off")
            if j==0: b.text(-600,200,str(i+1),fontsize=20,color="#c00000")
    f.subplots_adjust(0,0,1,1,0,.03); f.savefig(f"t20_{n}.png",dpi=72)
if __name__=="__main__":
    F=[r for r in pickle.load(open("fresh.pkl","rb")) if r["xh"]/r["cap"]<.88 and "0" in r["G"]]; rnd=random.Random(2027); rnd.shuffle(F)
    kind=lambda r:"slant" if r["slant"] else "serif" if r["serif"]==2 and r["nserif"] else "sans"
    used,T=set(),[]
    for want,n in (("slant",7),("serif",6),("sans",7)):
        k=0
        for r in F:
            w=r["base"].split()[0]
            if kind(r)==want and w not in used and k<n: used.add(w); T.append(r); k+=1
        print(want,k)
    rnd.shuffle(T); pickle.dump(T,open("t20.pkl","wb")); print(len(T))
    with Pool(4) as p: p.map(draw,[(0,range(0,7)),(1,range(7,14)),(2,range(14,len(T)))])
