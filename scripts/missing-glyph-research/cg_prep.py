"""Cyrillic and Greek from the Latin: seals 10 fonts, draws the Latin sheets, the similar fonts' letters and a catalogue per style. Prints no names."""
import os,pickle,random
import numpy as np
from collections import defaultdict
from ch_match import blocks,BL
from look import patch,plt
FAMOUS="arial times helvetica verdana georgia courier trebuchet calibri cambria tahoma comic impact palatino segoe candara constantia corbel consolas roboto noto open liberation dejavu lucida microsoft ms".split()
ABC="ДЛЖдтя"; GRK="αφΦΞπν"; WID="ЖФдяΩξφω"; SHOW="ДЛЖФдтя"; SHOWG="ΩΦΞαφπνξω"
R=pickle.load(open("cg.pkl","rb")); D=pickle.load(open("la.pkl","rb")); G=pickle.load(open("la_G.pkl","rb")); CH=pickle.load(open("ch.pkl","rb"))[0]; IX,SS,WW=pickle.load(open("ch_w.pkl","rb"))
I=[i for i in R if len(R[i][0])==2 and CH[i]]; T=lambda i:D[i]["base"].split()[0].lower(); X=[CH[i] for i in I]; B=blocks(X,X); z=sum(WW.values()); S=sum(WW[k]*np.minimum(B[k]/SS[k],4) for k in BL)/z+.5*B["sk"]/SS["sk"]
A=np.array([D[i]["F"][:,0] for i in I]); P=np.array([D[i]["P"] for i in I],np.float32); n=len(I); mono=A[:,:26].std(1)/A[:,:26].mean(1)<.05
def rel(a,b):
    if T(I[a])==T(I[b]) or (np.abs(A[a]-A[b])<1.5).sum()>15 and not(mono[a] and mono[b]): return True
    p,q=P[a],P[b]; s,t=p.sum(1),q.sum(1); return float(np.mean((s+t-2*(p*q).sum(1))/((s+t)/2+1e-6)))<.12
def twin(a,b):     # the same Cyrillic or Greek drawing or widths under another name
    g,h=R[I[a]][1],R[I[b]][1]; return sum(abs(g[c][1]-h[c][1])<1.5 for c in "ЖФДЮбжюяΩξφωψλ")>=9
rnd=random.Random(5150); order=list(range(n)); rnd.shuffle(order); want={"serif":3,"sans":3,"slanted serif":2,"slanted sans":2}; used=set(); K=[]
for a in order:
    s=D[I[a]]["style"]
    if not want.get(s) or T(I[a]) in used or T(I[a]) in FAMOUS or mono[a]: continue
    m=[]
    for b in np.argsort(S[a]):
        if b==a or rel(a,b) or twin(a,b) or any(rel(b,q) or twin(b,q) for q in m) or ("slanted" in D[I[b]]["style"])!=("slanted" in s): continue
        m.append(int(b))
        if len(m)==2: break
    if len(m)<2: continue
    want[s]-=1; used.add(T(I[a])); K.append(dict(i=I[a],a=a,style=s,match=[I[b] for b in m]))
rnd.shuffle(K); os.makedirs("sealed_cg",exist_ok=True); pickle.dump(K,open("sealed_cg/key.pkl","wb")); print(len(K),"fonts, missing",{k:v for k,v in want.items() if v})
def line(b,items,k,y,x=0,gap=60,col="black"):
    for q,w in items: b.add_patch(patch([[(u*k,v*k+y) for u,v in p] for p in q],x,fc=col)); x+=w*k+gap
    return x
AL="abcdefghijklmnopqrstuvwxyz"; txt=[]
for pg in range(0,len(K),5):
    f,ax=plt.subplots(5,1,figsize=(24,26))
    for r in range(5):
        b=ax[r]; b.axis("off"); i=K[pg+r]["i"]; k=700/D[i]["cap"]; g=R[i][1]
        for y in (2100,1000,0):
            for h in (0,D[i]["xh"]*k if y==2100 else 700): b.axhline(y+h,color="#cde",lw=.8,zorder=0)
        line(b,[G[i][c] for c in AL],k,2100); line(b,[G[i][c] for c in AL.upper()],k,1000); line(b,[g[c][:2] for c in "0123456789.,;:!?&()" if c in g],k,0)
        b.set_xlim(-900,20500); b.set_ylim(-300,3000); b.set_aspect("equal",anchor="W"); b.text(-850,1300,str(pg+r+1),fontsize=26,weight="bold")
        txt.append(f"FONT {pg+r+1} ({K[pg+r]['style']}): xh {D[i]['xh']:.0f} cap {D[i]['cap']:.0f} | "+" ".join(f"{c}{G[i][c][1]:.0f}" for c in "nmouvwxkdbaepqyHKXMOQRDANPTVW")+f" | 3 {g['3'][1]:.0f} 6 {g['6'][1]:.0f} 8 {g['8'][1]:.0f}")
    f.subplots_adjust(.003,0,1,1,0,.01); f.savefig(f"cg_latin{pg//5+1}.png",dpi=72); plt.close(f)
open("cg_latin.txt","w",encoding="utf-8").write("\n".join(txt)+"\n")
# what the aids show
ref=lambda i:sum(G[i][c][1] for c in "nouHOKX")
def sheet(rows,fn,big):
    f,ax=plt.subplots(len(rows),1,figsize=(24,big*len(rows)))
    for b,(lab,i) in zip(np.atleast_1d(ax),rows):
        k=700/D[i]["cap"]; g=R[i][1]; x=line(b,[g[c][:2] for c in SHOW],k,0,gap=110); line(b,[g[c][:2] for c in SHOWG],k,0,x=x+400,gap=110); b.axhline(0,color="#cde",lw=.8,zorder=0); b.set_xlim(-900,15500); b.set_ylim(-330,900); b.set_aspect("equal",anchor="W"); b.axis("off"); b.text(-850,200,lab,fontsize=20,weight="bold")
    f.subplots_adjust(.003,0,1,1,0,.01); f.savefig(fn,dpi=62); plt.close(f)
sheet([(f"{a}{'AB'[q]}",i) for a,e in enumerate(K,1) for q,i in enumerate(e["match"])],"cg_similar.png",1.35)
open("cg_similar.txt","w",encoding="utf-8").write("\n".join(f"{a}{'AB'[q]}: "+" ".join(f"{c} {R[i][1][c][1]*ref(e['i'])/ref(i):.0f}" for c in WID) for a,e in enumerate(K,1) for q,i in enumerate(e["match"]))+"\n")
tset={e["i"] for e in K}; out=[]
for s in ("serif","sans","slanted serif","slanted sans"):
    g=defaultdict(list)
    for a,i in enumerate(I):
        if D[i]["style"]==s and i not in tset and T(i) not in {T(j) for j in tset} and not any(twin(a,e["a"]) or rel(a,e["a"]) for e in K): g[T(i)].append(i)
    J=[]
    for v in g.values():
        j=rnd.choice(v)
        if not any(twin(I.index(j),I.index(q)) for q in J): J.append(j)
    out.append(f"{s} ({len(J)} families), share of the width of n o u H O K X together, per 1000: "+" ".join(f"{c} {1000*np.median([R[i][1][c][1]/ref(i) for i in J]):.0f}" for c in WID))
    sheet([(str(q+1),i) for q,i in enumerate(J[:12])],f"cg_cat_{s.replace(' ','_')}.png",1.35)
open("cg_cat.txt","w",encoding="utf-8").write("\n".join(out)+"\n"+"\n".join(f"FONT {a}: n o u H O K X together {ref(e['i']):.0f}" for a,e in enumerate(K,1))+"\n")
f,ax=plt.subplots(len(K),1,figsize=(24,1.35*len(K))); plt.close(f); sheet([(str(a),e["i"]) for a,e in enumerate(K,1)],"cg_truth.png",1.35); print("done")
