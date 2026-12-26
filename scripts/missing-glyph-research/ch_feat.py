"""Character measures for every pool design and for the other weights of their families."""
import glob,math,os,pickle,sys
import numpy as np
from collections import Counter
from multiprocessing import Pool
from cat_load import load,sig,pic
from cat_class import classify
from cat_fix import extra
from guide import terminal,turn
from pilot import row,length
AL="abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ"
def thin(B):
    """Zhang-Suen thinning of a stack of small pictures"""
    B=B.copy()
    while True:
        ch=False
        for s in (0,1):
            Q=np.pad(B,((0,0),(1,1),(1,1))); g=lambda dy,dx:Q[:,1+dy:Q.shape[1]-1+dy,1+dx:Q.shape[2]-1+dx]
            p=[g(-1,0),g(-1,1),g(0,1),g(1,1),g(1,0),g(1,-1),g(0,-1),g(-1,-1)]; n=sum(x.astype(np.int8) for x in p); t=sum(((~p[i])&p[(i+1)%8]).astype(np.int8) for i in range(8))
            c=~(p[0]&p[2]&p[4])&~(p[2]&p[4]&p[6]) if s==0 else ~(p[0]&p[2]&p[6])&~(p[0]&p[4]&p[6])
            r=B&(n>=2)&(n<=6)&(t==1)&c
            if r.any(): B&=~r; ch=True
        if not ch: return B
def sharp(p):
    """share of all turning that happens in sharp corners"""
    a=b=0
    for q in p:
        q=[x for i,x in enumerate(q) if x!=q[i-1]]; m=len(q)
        for i in range(m):
            u,v,w=q[i-1],q[i],q[(i+1)%m]; t=abs((math.degrees(math.atan2(w[1]-v[1],w[0]-v[0])-math.atan2(v[1]-u[1],v[0]-u[0]))+180)%360-180); a+=t; b+=t if t>40 else 0
    return b/max(a,1)
def feat(r):
    from scipy.ndimage import gaussian_filter
    try:
        G,xh,cap=r["G"],r["xh"],r["cap"]; r["id"]=0; r["sc"]=xh/cap>.9; o={}; I=[]
        for c in AL:
            h=xh if c.islower() else cap; p=G[c][0]; y0=min(y for q in p for x,y in q); x0=min(x for q in p for x,y in q); x1=max(x for q in p for x,y in q); k=max(1,(x1-x0)/h/1.7)
            # leading edge kept at the left, wide letters squeezed into the frame
            I.append(pic([[((x-x0)/k,y) for x,y in q] for q in p],-.5*h,1.6*h,42,36))
        S=thin(np.array(I)); o["sk"]=np.array([gaussian_filter(x.astype(np.float32),1.6) for x in S]); o["sk"]/=np.sqrt((o["sk"]**2).sum((1,2),keepdims=True))+1e-9; o["sk"]=o["sk"].reshape(52,-1).astype(np.float32)
        W=np.array([max(x for q in G[c][0] for x,y in q)-min(x for q in G[c][0] for x,y in q) for c in AL]); A=np.array([G[c][1] for c in AL]); st=length(row(G["l"][0],xh*.5)); o["w"]=np.log((W+.3*xh)/xh); o["adv"]=A
        O=G["o"][0]; X=[x for q in O for x,y in q]; Y=[y for q in O for x,y in q]; cy=(min(Y)+max(Y))/2; m=row(O,cy); side=(m[0][1]-m[0][0]) if m else st; cx=(m[0][0]+m[-1][1])/2 if m else 0
        col=[(q[1],q[0]) for q in ()]; sw=[[(y,x) for x,y in q] for q in O]; v=row(sw,cx); thinw=min(b-a for a,b in v) if v else side
        hb=[length(z) for z in ()]; H=[[(y,x) for x,y in q] for q in G["H"][0]]; hx=(min(x for q in G["H"][0] for x,y in q)+max(x for q in G["H"][0] for x,y in q))/2; b=row(H,hx); bar=(b[0][1]-b[0][0]) if b else st; hs=row(G["H"][0],cap*.25); hs=hs[0][1]-hs[0][0] if hs else st
        o["contrast"]=np.array([math.log(max(thinw,1)/max(side,1)),math.log(max(bar,1)/max(hs,1))])
        def ser(c,h):
            z=row(G[c][0],h*.5); f=[length(row(G[c][0],h*t)) for t in (.015,.04,.08)]; s=length(z); return [(x-s)/h for x in f]
        o["serif"]=np.array(ser("l",xh)+ser("I",cap)+ser("n",xh)); a,bb=(max(X)-min(X)),(max(Y)-min(Y)); ar=max(abs(sum(p[0]*q[1]-q[0]*p[1] for p,q in zip(z,z[1:]+z[:1]))/2) for z in O); o["square"]=np.array([ar/(a*bb)])
        o["sharp"]=np.array([sharp(G[c][0]) for c in "ElTvcs"]); T=[terminal(G[c][0],1) for c in "csfrCS"]+[terminal(G["a"][0],-1),terminal(turn(G["y"][0]),1),terminal(turn(G["j"][0]),1)]; o["term"]=np.array([-1 if t is None else {"soft":0,"one corner":1,"cut":2}[t[0]] for t in T])
        o["mono"]=np.array([np.std(A[:26])/np.mean(A[:26])]); o["lean"]=np.array([r["lean"]]); o["prop"]=np.array([xh/cap]); o["weight"]=np.array([math.log(st/xh)])
        k=classify(r)[1]; k.update(extra(r)[1]); k.pop("_gleft",None); k.pop("w: form",None); k.pop("G: spur",None); o["cls"]=k
        for z in ("contrast","serif","square","sharp","mono","lean","prop","weight","w"): assert np.isfinite(o[z]).all()
        o["base"],o["fam"],o["wt"],o["file"],o["pan"]=r["base"],r["fam"],r["w"],r["file"],r["pan"]; return o
    except Exception as e: return None
def lf(a):
    r=load(a)
    try: return sig(r) if r else None
    except Exception: return None
if __name__=="__main__":
    A=[r for r in pickle.load(open("designs2.pkl","rb")) if not r["sc"]]; B=[r for r in pickle.load(open("fresh.pkl","rb")) if r["xh"]/r["cap"]<.9]; C=[r for r in pickle.load(open("exam.pkl","rb")) if r["src"]=="new"]; R=A+B+C
    from fresh import ROOTS,walk
    fs=[]; seen=set()
    dirs=[r"C:\Windows\Fonts",os.path.expandvars(r"%LOCALAPPDATA%\Microsoft\Windows\Fonts")]
    for f in [f for d in dirs for f in glob.glob(d+r"\*") if f.lower().endswith((".ttf",".otf"))]+[f for r in ROOTS for f in walk(r)]:
        k=(os.path.basename(f).lower(),os.path.getsize(f))
        if k not in seen: seen.add(k); fs.append((f,0))
    with Pool(8) as p:
        E=[r for r in p.map(lf,fs,chunksize=6) if r and .3<r["xh"]/max(r["cap"],1)<.9]; bases={r["base"] for r in R}; files={r["file"] for r in R}
        E=[r for r in E if r["base"] in bases and r["file"] not in files]; print("pool",len(R),"other members of their families",len(E))
        for r in E: r.pop("v",None)
        X=p.map(feat,R,chunksize=4); Y=[y for y in p.map(feat,E,chunksize=4) if y]
    print("pool measured",sum(x is not None for x in X),"family members measured",len(Y)); pickle.dump((X,Y),open("ch.pkl","wb"))
