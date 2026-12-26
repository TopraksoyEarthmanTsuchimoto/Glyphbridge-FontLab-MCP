import pickle
from multiprocessing import Pool
from ask20 import both,K8
def job(a):
    i,r=a
    try: return i,both(r)[1]
    except Exception as e: return i,{"err":repr(e)[:80]}
def pic(part):
    from look import patch,plt
    T=pickle.load(open("exam.pkl","rb")); N=[i for i,r in enumerate(T) if r["src"]=="new"][part[0]:part[1]]
    f,ax=plt.subplots(len(N),5,figsize=(15,len(N)*2.9))
    for row,i in zip(ax,N):
        for a,c in zip(row,"agJMQ"):
            r=T[i]; p=r["G"][c][0]; h=r["xh"] if c in "ag" else r["cap"]; a.add_patch(patch(p,0,fc="black")); X=[u for q in p for u,w in q]; Y=[w for q in p for u,w in q]
            a.axhline(0,color="r",lw=.8); a.axhline(-.08*r["cap"],color="b",lw=.5); a.set_xlim(min(X)-25,max(X)+25); a.set_ylim(min(min(Y),-.1*r["cap"])-20,max(Y)+20); a.set_aspect("equal"); a.axis("off")
        row[0].set_title(str(i+1),loc="left",color="#c00000",fontsize=14,pad=1)
    f.tight_layout(pad=.2); f.savefig(f"truth_{part[0]}.png",dpi=62)
if __name__=="__main__":
    T=pickle.load(open("exam.pkl","rb"))
    for i,r in enumerate(T): r["id"]=i; r["sc"]=False
    with Pool(8) as p:
        X=dict(p.map(job,list(enumerate(T)),chunksize=1)); p.map(pic,[(0,8),(8,15)])
    pickle.dump(X,open("exam_feat.pkl","wb"))
    for i,r in enumerate(T):
        if r["src"]=="new": print(i+1,X[i].get("err") or [X[i].get(k) for k in K8])
