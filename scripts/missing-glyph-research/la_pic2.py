import pickle,random
import numpy as np
from look import patch,plt
D=pickle.load(open("la.pkl","rb")); G=pickle.load(open("la_G.pkl","rb")); NB,dm,test=pickle.load(open("la_nb.pkl","rb")); N2=pickle.load(open("la_nb2.pkl","rb"))[0]; IX=pickle.load(open("ch_w.pkl","rb"))[0]; back={v:k for k,v in enumerate(IX)}; rnd=random.Random(12)
o=sorted(test,key=lambda i:dm[i]); t=len(o)//3; pick=[]; used=set()
for name,g in (("good match",o[:t]),("middling match",o[t:2*t]),("poor match",o[2*t:])):
    st=set(); g=g[:]; rnd.shuffle(g); k=0
    for i in g:
        if D[i]["style"] in st or D[i]["base"].split()[0] in used: continue
        st.add(D[i]["style"]); used.add(D[i]["base"].split()[0]); pick.append((name,i)); k+=1
        if k==3: break
f,ax=plt.subplots(9*4,2,figsize=(24,25))
for g,(name,i) in enumerate(pick):
    new=[IX[z] for z in N2[back[i],0][0][:3]]
    for side,L in enumerate((NB[i,0][0][:3],new)):
        for r,z in enumerate([i]+list(L)):
            b=ax[g*4+r,side]; col="#a01010" if r==0 else "black"; x=0; k=700/D[z]["cap"]
            for c in "Hamburgefonstiv RSQJ gyk":
                if c==" ": x+=350; continue
                q0,w=G[z][c]; b.add_patch(patch([[(u*k,v*k) for u,v in q] for q in q0],x,fc=col)); x+=w*k
            b.set_xlim(-4600,13500); b.set_ylim(-270,820); b.set_aspect("equal",anchor="W"); b.axis("off"); b.text(-4500,230,D[z]["fam"][:26],fontsize=13,color=col,va="center",weight="bold" if r==0 else "normal")
            if r==0: b.axhline(815,color="#999",lw=1)
f.text(.01,.988,"BEFORE: matched by black area",fontsize=18,weight="bold"); f.text(.51,.988,"NEW: matched by character",fontsize=18,weight="bold"); f.subplots_adjust(0.005,0,1,.982,.01,.02); f.savefig("lookalikes2.png",dpi=62)
