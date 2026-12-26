import os,sys; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import glob,pickle,random
from multiprocessing import Pool
S=sys.path[0]
def ld(f):
    from cat_load import load,sig
    try:
        r=load((f,0)); r=sig(r) if r else None
        if r: r.pop("v",None); r["src"]="new"
        return f[-7:-4],r
    except Exception as e: return f[-7:-4],None
def draw(a):
    n,part=a
    from look import patch,plt
    T=pickle.load(open(S+"/exam.pkl","rb")); f,ax=plt.subplots(len(part)*2,1,figsize=(21,len(part)*2.05))
    for z,i in enumerate(part):
        G=T[i]["G"]; k=700/T[i]["cap"]
        for j,t in enumerate(("bcdefhijklmnopqrstuvwxyz","ABCDEFGHIKLNOPRSTUVWXYZ0123456789?&$")):
            x=0; b=ax[2*z+j]
            for c in t:
                if c in "agJMQ" or c not in G: continue
                p,w=G[c]; b.add_patch(patch([[(u*k,v*k) for u,v in q] for q in p],x,fc="black")); x+=w*k+60
            b.set_xlim(-900,max(x,22000)); b.set_ylim(-290,830); b.set_aspect("equal",anchor="W"); b.axis("off")
            if j==0: b.text(-800,200,str(i+1),fontsize=20,color="#c00000")
    f.subplots_adjust(0,0,1,1,0,.03); f.savefig(f"{S}/exam/sheet{n}.png",dpi=72)
if __name__=="__main__":
    with Pool(8) as p:
        R=p.map(ld,sorted(glob.glob(S+"/gf/*.ttf")))
        N=[r for g,r in R if r and .3<r["xh"]/r["cap"]<.9]; print("usable new",len(N),"left out",[g for g,r in R if not r or not .3<r["xh"]/r["cap"]<.9])
        for r in N: r["slant"]=abs(r["lean"])>.06 or abs(r["ang"])>3
        O=pickle.load(open(S+"/t20.pkl","rb"))
        for i,r in enumerate(O): r["src"]="old"; r["old"]=i
        T=N+O; random.Random(9).shuffle(T); pickle.dump(T,open(S+"/exam.pkl","wb")); print(len(T),"fonts in the exam")
        p.map(draw,[(n+1,range(n*7,min(n*7+7,len(T)))) for n in range(-(-len(T)//7))],chunksize=1)
