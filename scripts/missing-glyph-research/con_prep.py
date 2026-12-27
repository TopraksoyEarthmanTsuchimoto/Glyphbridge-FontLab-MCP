"""Construction test: do look-alikes help the agent choose how a hidden letter is built? Prints nothing that names a font.
con_prep.py = seal 26 candidates and draw them; con_prep.py 3 7 ... = drop these numbers (recognised), keep 20, draw all sheets."""
import os,pickle,random,sys
import numpy as np
from ch_match import blocks,BL
from look import patch,plt
AL="abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ"; HID="agJMQRW"
WANT={"slanted sans":(4,4),"slanted serif":(6,6),"serif":(9,9),"sans":(24,24)}     # candidates, kept (at most, 20 in all); slanted fonts are scarce and choose first
SEEN="""swis721 roboto liberation nachlieli adobe minion linux palatino constantia fenix chaparral redaction david caladea candara segoe leelawadee myriad katex_sansserif arial proxy firjar
bahnschrift tekton y14.5-2009 y14.5 ud barlow courier prestige monospac821 groto pt ubuntu sylfaen amiri scheherazade dejavu carlito corbel verdana batangche kozuka freesans source bevan century franklin noto dutch801 xmind
oswald clarity ms microsoft work yu cuprum open kripa fustat acumin cmss10 biz stixgeneral poplar patua jomhuria times helvetica georgia trebuchet calibri cambria tahoma comic impact garamond bookman""".split()
IX,SS,WW=pickle.load(open("ch_w.pkl","rb")); D0=pickle.load(open("la.pkl","rb")); G0=pickle.load(open("la_G.pkl","rb")); D=[D0[i] for i in IX]; G=[G0[i] for i in IX]
CX=[x for x in pickle.load(open("ch.pkl","rb"))[0] if x]; n=len(D)
def word(b,g,k,y,txt,x=0,gap=0,col="black",blank=700):
    for c in txt:
        if c==" ": x+=350; continue
        if c in HID and blank: b.text(x+blank/2,y+250,c,fontsize=13,color="#c33",ha="center"); x+=blank+gap; continue
        q0,w=g[c]; b.add_patch(patch([[(u*k,v*k+y) for u,v in q] for q in q0],x,fc=col)); x+=w*k+gap
if len(sys.argv)==1:
    F=np.array([d["F"] for d in D]); P=np.array([d["P"] for d in D],np.float32); top=[d["base"].split()[0].lower() for d in D]; tot=np.zeros((n,n))
    for c in range(52): a=P[:,c]; s=a.sum(1); tot+=(s[:,None]+s[None]-2*a@a.T)/((s[:,None]+s[None])/2+1e-6)
    adv=F[:,:,0]; mono=adv[:,:26].std(1)/adv[:,:26].mean(1)<.05; same=(np.abs(adv[:,None]-adv[None])<1.5).sum(2); same[np.ix_(mono,mono)]=0
    rel=np.array([[x==y for y in top] for x in top])|(same>15)|(tot/52<.12)
    L=np.array([i for i,c in enumerate(AL) if c not in HID]); X=[dict(x,cls={k:v for k,v in x["cls"].items() if k[0] not in HID},term=np.where(np.arange(len(x["term"]))==6,-1,x["term"])) for x in CX]
    B=blocks(X,X,L); z=sum(WW.values()); T=sum(WW[k]*np.minimum(B[k]/SS[k],4) for k in BL)/z
    rnd=random.Random(271226); order=list(range(n)); rnd.shuffle(order); order.sort(key=lambda i:"slanted" not in D[i]["style"]); got={s:[] for s in WANT}; used=set()
    for i in order:
        s=D[i]["style"]
        if s not in got or len(got[s])==WANT[s][0] or top[i] in SEEN or top[i] in used or mono[i]: continue
        ok=[j for j in np.argsort(B["sk"][i]) if not rel[i,j] and T[i,j]<.54]; m=[]
        for j in ok:
            if not any(top[j]==top[q] or rel[j,q] for q in m): m.append(int(j))
            if len(m)==2: break
        if len(m)<2: continue
        used.add(top[i]); rnd.shuffle(m); got[s].append(dict(i=i,style=s,match=m,sk=[float(B["sk"][i,j]) for j in m],score=[float(T[i,j]) for j in m]))
    C=[e for s in got for e in got[s]]; rnd.shuffle(C); os.makedirs("sealed_con",exist_ok=True)
    if os.path.exists("sealed_con/candidates.pkl"): O=pickle.load(open("sealed_con/candidates.pkl","rb")); C=O+[e for e in C if e["i"] not in {o["i"] for o in O}]     # more spares, old numbers kept
    pickle.dump(C,open("sealed_con/candidates.pkl","wb")); print(len(C),"candidates",{s:len(v) for s,v in got.items()})
    K=C; name="con_cand"
else:
    C=pickle.load(open("sealed_con/candidates.pkl","rb")); drop={int(a) for a in sys.argv[1:]}; left={s:v[1] for s,v in WANT.items()}; K=[]
    for a,e in enumerate(C,1):
        if a not in drop and left[e["style"]] and len(K)<20: left[e["style"]]-=1; K.append(e)
    pickle.dump(K,open("sealed_con/key.pkl","wb")); print("kept",len(K),{s:v[1]-left[s] for s,v in WANT.items()}); name="con_font"
for old in range(9):
    if os.path.exists(f"{name}{old}.png"): os.remove(f"{name}{old}.png")
per=7
for pg in range(21 if name=="con_cand" else 0,len(K),per):
    f,ax=plt.subplots(per,1,figsize=(24,23))
    for r in range(per):
        b=ax[r]; b.axis("off")
        if pg+r>=len(K): continue
        i=K[pg+r]["i"]; k=700/D[i]["cap"]
        word(b,G[i],k,1200,AL[:26],gap=70); word(b,G[i],k,0,AL[26:],gap=70); b.set_xlim(-900,20500); b.set_ylim(-330,2100); b.set_aspect("equal",anchor="W"); b.text(-850,900,str(pg+r+1),fontsize=24,weight="bold")
    f.subplots_adjust(.003,0,1,1,0,.01); f.savefig(f"{name}{pg//per+1}.png",dpi=75); plt.close(f)
if name=="con_font":
    def sheet(rows,fn):
        f,ax=plt.subplots(10,2,figsize=(24,20))
        for a,i in enumerate(rows):
            b=ax[a%10,a//10]; b.axis("off"); b.axhline(0,color="#9bc",lw=.8,zorder=0); word(b,G[i],700/D[i]["cap"],0,HID,gap=260,blank=0); b.set_xlim(-900,8800); b.set_ylim(-380,1000); b.set_aspect("equal",anchor="W"); b.text(-850,200,str(a+1),fontsize=22,weight="bold")
        f.subplots_adjust(.003,0,1,1,0,.02); f.savefig(fn,dpi=75); plt.close(f)
    sheet([e["match"][0] for e in K],"con_roundA.png"); sheet([e["match"][1] for e in K],"con_roundB.png"); sheet([e["i"] for e in K],"con_truth.png")
    f,ax=plt.subplots(30,2,figsize=(24,31))
    for a,e in enumerate(K):
        for r,i in enumerate([e["i"]]+e["match"]):
            b=ax[(a%10)*3+r,a//10]; col="#a01010" if r==0 else "black"; word(b,G[i],700/D[i]["cap"],0,"Hamburgefonstiv RSQJ gyk",col=col,blank=0)
            b.set_xlim(-1700,14000); b.set_ylim(-270,820); b.set_aspect("equal",anchor="W"); b.axis("off"); b.text(-1600,230,f"{a+1}" if r==0 else f"{a+1}{'AB'[r-1]}",fontsize=22 if r==0 else 17,color=col,va="center",weight="bold")
            if r==0: b.axhline(815,color="#999",lw=1)
    f.subplots_adjust(.005,0,1,.998,.01,.02); f.savefig("con_sort.png",dpi=62)
