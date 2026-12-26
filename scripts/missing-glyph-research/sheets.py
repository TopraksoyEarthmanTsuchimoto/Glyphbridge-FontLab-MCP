import pickle
from multiprocessing import Pool
S=["serif","sans","slanted serif","slanted sans","hand/display"]
FIX={"serif":[56,77,84,87,95,101,104,110,121,160,162,165,168,172],"slanted serif":[64,145,151],"slanted sans":[119,122,127,128,131,133,136],"hand/display":[50,54,67,81,103,152,156,158,170],"sans":[169]}
SC={78,94,104,136,162,168,170,172}
def draw(a):
    n,letters=a
    from look import patch, plt
    D=pickle.load(open("designs2.pkl","rb")); C=29
    f=plt.figure(figsize=(21,20)); H=6
    ax=f.subplots(H*len(letters),C)
    for x in ax.flat: x.axis("off")
    for j,c in enumerate(letters):
        L=[r for r in D if not (c.islower() and r["sc"])]
        for a_,r in zip(ax[j*H:(j+1)*H].flat,L):
            p,w=r["G"][c]; k=700/r["cap"]; col=["black","#1c4fa0","#a02020","#1b7a35","#8a5a00"][S.index(r["style"])]
            a_.add_patch(patch([[(u*k,v*k) for u,v in q] for q in p],0,fc=col)); X=[u*k for q in p for u,v in q]; m=(min(X)+max(X))/2
            lo,hi=(-260,760) if c.islower() or c in "QJ0123456789" else (-60,740); hw=max((hi-lo)/2*.95,(max(X)-min(X))/2+10); a_.set_xlim(m-hw,m+hw); a_.set_ylim(lo,hi); a_.set_aspect("equal"); a_.set_title(str(r["id"]),fontsize=5.5,pad=0)
    f.subplots_adjust(.002,.002,.998,.99,.02,.12); f.savefig(f"ls_{n}.png",dpi=72)
if __name__=="__main__":
    D=pickle.load(open("designs.pkl","rb"))
    for i,r in enumerate(D):
        r["id"]=i; r["sc"]=i in SC
        for s,v in FIX.items():
            if i in v: r["style"]=s
    D.sort(key=lambda r:(S.index(r["style"]),r["id"])); pickle.dump(D,open("designs2.pkl","wb"))
    from collections import Counter; print(Counter(r["style"] for r in D))
    G=["agyk","fjtr","QRJG","eblu","dpqi","KMWA","CSUY","1234","6790","5wvx","mnhz","cosE","BPDF","NVXZ","ITLH"]
    with Pool(8) as p: p.map(draw,list(enumerate(G)),chunksize=1)
