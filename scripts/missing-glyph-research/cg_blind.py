"""The person's blind picture: eight words, each drawn three ways in a shuffled order (sealed_cg/order.pkl)."""
import pickle,random
from look import patch,plt
from crit import polys
K=pickle.load(open("sealed_cg/key.pkl","rb")); R=pickle.load(open("cg.pkl","rb")); G=pickle.load(open("la_G.pkl","rb")); D=pickle.load(open("la.pkl","rb")); V=[None,pickle.load(open("cg_v1.pkl","rb")),pickle.load(open("cg_v2.pkl","rb"))]
W=[(3,"надежда"),(3,"дождя"),(4,"фабула"),(4,"бифлекс"),(1,"αξιωμα"),(1,"φωτιζω"),(9,"λοδο"),(9,"ψολο")]; rnd=random.SystemRandom(); O=[]
f,ax=plt.subplots(8,1,figsize=(24,30))
for q,(b,(n,w)) in enumerate(zip(ax,W)):
    o=[0,1,2] if n!=9 else [1,2]; rnd.shuffle(o); O.append(o); i=K[n-1]["i"]; k=700/D[i]["cap"]; x=0
    for c in "Hamburg":
        p,a=G[i][c]; b.add_patch(patch([[(u*k,v*k) for u,v in z] for z in p],x,fc="#888")); x+=a*k
    for z,v in enumerate(o):
        x=5000+z*5300; b.text(x-330,250,"ABC"[z],fontsize=26,color="#b02020",weight="bold")
        for c in w:
            p,a=R[i][1][c][:2] if n!=9 or c!='ο' else G[i]['o']
            if v and (n,c) in V[v]: a,g=V[v][n,c]; p=polys(g)
            b.add_patch(patch([[(u*k,y*k) for u,y in s] for s in p],x,fc="black")); x+=a*k
    b.set_xlim(-500,20800); b.set_ylim(-330,860); b.set_aspect("equal",anchor="W"); b.axis("off"); b.text(-490,250,str(q+1),fontsize=26,weight="bold")
f.subplots_adjust(.003,0,1,1,0,.01); f.savefig("cg_blind.png",dpi=80); pickle.dump((W,O),open("sealed_cg/order.pkl","wb")); print("done")
