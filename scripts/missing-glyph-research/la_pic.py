import pickle,random
import numpy as np
from look import patch,plt
D=pickle.load(open("la.pkl","rb")); G=pickle.load(open("la_G.pkl","rb")); NB,dm,test=pickle.load(open("la_nb.pkl","rb")); rnd=random.Random(12)
o=sorted(test,key=lambda i:dm[i]); t=len(o)//3; pick=[]; used=set()
for name,g in (("good match",o[:t]),("middling match",o[t:2*t]),("poor match",o[2*t:])):
    st=set(); g=g[:]; rnd.shuffle(g); k=0
    for i in g:
        if D[i]["style"] in st or D[i]["base"].split()[0] in used: continue
        st.add(D[i]["style"]); used.add(D[i]["base"].split()[0]); pick.append((name,i)); k+=1
        if k==3: break
f,ax=plt.subplots(9*4,1,figsize=(17,27)); a=iter(ax)
for name,i in pick:
    j,_,d=NB[i,0]
    for r,(z,col) in enumerate([(i,"#a01010")]+[(x,"black") for x in j[:3]]):
        b=next(a); x=0; k=700/D[z]["cap"]
        for c in "Hamburgefonstiv RSQJ gyk":
            if c==" ": x+=350; continue
            p,w=G[z][c]; b.add_patch(patch([[(u*k,v*k) for u,v in q] for q in p],x,fc=col)); x+=w*k
        b.set_xlim(-5200,15500); b.set_ylim(-270,820); b.set_aspect("equal",anchor="W"); b.axis("off")
        b.text(-5100,230,(f"{name}: {D[z]['fam']}" if r==0 else f"     {D[z]['fam']}   ({d[r-1]:.2f})"),fontsize=12,color=col,va="center",weight="bold" if r==0 else "normal")
        if r==0: b.axhline(815,color="#999",lw=1)
f.subplots_adjust(0.005,0,1,1,0,.02); f.savefig("lookalikes.png",dpi=62)
