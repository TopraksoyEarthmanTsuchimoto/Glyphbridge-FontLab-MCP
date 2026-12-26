import json,pickle
from look import patch,plt
from cat_table import KEYS,STY
from matplotlib.patches import Rectangle
D={r["id"]:r for r in pickle.load(open("designs2.pkl","rb"))}; C=pickle.load(open("classes3.pkl","rb")); T=json.load(open("catalogue.json"))
rows=[k for k in T]; half=(len(rows)+1)//2
# do not split one choice over two columns
while rows[half].split(" = ")[0]==rows[half-1].split(" = ")[0]: half+=1
cols=[rows[:half],rows[half:]]; n=max(map(len,cols)); f=plt.figure(figsize=(21,n*.5+1.7)); H=1/(n+3)
N={s:sum(D[i]["style"]==s for i in D) for s in STY}
for ci,R in enumerate(cols):
    x0=.01+ci*.5; ax=f.add_axes([x0+.255,0,.23,1]); ax.set_xlim(0,5); ax.set_ylim(n+3,0); ax.axis("off")
    for j,s in enumerate(STY): ax.text(j+.5,1.95,s.replace(" ","\n").replace("/","/\n"),ha="center",va="center",fontsize=11,weight="bold"); ax.text(j+.5,2.6,f"{N[s]} designs",ha="center",va="center",fontsize=8,color="#666")
    last=None
    for r,k in enumerate(R):
        key,v=k.split(" = "); y=r+2.9
        for j,s in enumerate(STY):
            p=T[k][s]; ax.add_patch(Rectangle((j+.03,y+.05),.94,.9,fc=plt.cm.Blues(p/100*.75),lw=0)); ax.text(j+.5,y+.52,f"{p} %",ha="center",va="center",fontsize=11,color="white" if p>75 else "black")
        t=f.add_axes([x0,1-(y+1)*H,.25,H]); t.set_xlim(0,10); t.set_ylim(0,1); t.axis("off")
        if key!=last: t.text(0,.5,key,fontsize=13,weight="bold",va="center"); t.axhline(.99,color="#999",lw=.8)
        last=key; t.text(3.9,.5,v,fontsize=12,va="center")
        c=key[0] if key!="figures" else "3"; s=max(STY,key=lambda s:T[k][s]); ids=[i for i in D if C[i].get(key)==v and D[i]["style"]==s and not D[i]["mono"]] or [i for i in D if C[i].get(key)==v]
        i=min(ids,key=lambda i:(i in (50,54,67,81,96,170),abs(D[i]["w"]-450),i)); g=D[i]["G"][c][0]; a=f.add_axes([x0+.205,1-(y+.97)*H,.045,H*.94]); X=[u for q in g for u,w in q]; Y=[w for q in g for u,w in q]; m=(min(X)+max(X))/2; my=(min(Y)+max(Y))/2; h=max(max(Y)-min(Y),(max(X)-min(X))*.5)/2+20
        a.add_patch(patch(g,0,fc="black")); a.set_xlim(m-h*2,m+h*2); a.set_ylim(my-h,my+h); a.set_aspect("equal"); a.axis("off")
f.text(.01,1-.8*H,"How each letter is built, and how often: 173 distinct designs among the installed fonts",fontsize=17,weight="bold",va="center"); f.savefig("catalogue.png",dpi=75)
