import pickle
from look import patch,plt
T=pickle.load(open("t20.pkl","rb")); L=[(6,"M"),(12,"M"),(1,"M"),(5,"M"),(8,"M"),(18,"M"),(13,"M"),(19,"M"),(7,"Q"),(14,"Q"),(18,"Q"),(8,"Q"),(20,"Q"),(9,"Q"),(4,"Q"),(6,"Q"),(8,"a"),(11,"a"),(14,"a"),(19,"a"),(2,"J"),(17,"J"),(19,"J"),(20,"a")]
f,ax=plt.subplots(3,8,figsize=(20,8))
for a,(i,c) in zip(ax.flat,L):
    r=T[i-1]; p=r["G"][c][0]; a.add_patch(patch(p,0,fc="black")); h=r["xh"] if c=="a" else r["cap"]; a.axhline(0,color="r",lw=.8); a.axhline(h,color="r",lw=.8); a.axhline(-.08*h,color="b",lw=.5); a.autoscale_view(); X=[u for q in p for u,w in q]; Y=[w for q in p for u,w in q]; a.set_xlim(min(X)-20,max(X)+20); a.set_ylim(min(Y)-30,max(Y)+30); a.set_aspect("equal"); a.axis("off"); a.set_title(f"{i} {c}")
f.tight_layout(); f.savefig("z20.png",dpi=65)
