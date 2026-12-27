"""Drawing test with the critic's numbers: 8 unseen fonts, two letters hidden in each. Prints no names. dr_out.py N letters = outlines of visible letters."""
import glob,os,pickle,random
from look import patch,plt
from con_prep_seen import SEEN
AL="abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ"
from fresh import ROOTS,walk
D=pickle.load(open("la.pkl","rb")); G=pickle.load(open("la_G.pkl","rb")); CH=[x for x in pickle.load(open("ch.pkl","rb"))[0]]
dirs=[r"C:\Windows\Fonts",os.path.expandvars(r"%LOCALAPPDATA%\Microsoft\Windows\Fonts")]; P={}
for f in [f for d in dirs for f in glob.glob(d+r"\*")]+[f for r in ROOTS for f in walk(r)]+glob.glob("gf/**/*.*tf",recursive=True): P.setdefault(os.path.basename(f),f)
WANT={"serif":3,"sans":3,"slanted serif":1,"slanted sans":1}; rnd=random.Random(2712264); order=list(range(len(D))); rnd.shuffle(order); used=set(); K=[]
for i in order:
    x=CH[i]; t=D[i]["base"].split()[0].lower(); s=D[i]["style"]
    if not x or x["base"]!=D[i]["base"] or not WANT.get(s) or t in SEEN or t in used or x["file"] not in P or x["file"].lower().endswith("ttc"): continue
    WANT[s]-=1; used.add(t); K.append(dict(i=i,file=P[x["file"]],style=s,hid=rnd.choice("aesgk")+rnd.choice("SRBGK")))
rnd.shuffle(K); os.makedirs("sealed_dr",exist_ok=True); pickle.dump(K,open("sealed_dr/key.pkl","wb")); print(len(K),"fonts, not found:",WANT)
for a,e in enumerate(K,1):
    i=e["i"]; k=700/D[i]["cap"]; f,ax=plt.subplots(4,1,figsize=(22,15)); print(a,e["style"],"hidden",e["hid"],f"x-height {D[i]['xh']:.0f} cap {D[i]['cap']:.0f}")
    for b,txt in zip(ax,("abcdefghijklm","nopqrstuvwxyz","ABCDEFGHIJKLM","NOPQRSTUVWXYZ")):
        for h in (0,D[i]["xh"]*k if txt.islower() else 700): b.axhline(h,color="#9bc",lw=.8,zorder=0)
        x=0
        for c in txt:
            if c in e["hid"]: b.text(x+250,300,c+"?",fontsize=20,color="#c33",ha="center"); x+=560; continue
            q,w=G[i][c]; b.add_patch(patch([[(u*k,v*k) for u,v in z] for z in q],x,fc="black")); x+=w*k+90
        b.set_xlim(-60,11000); b.set_ylim(-260,860); b.set_aspect("equal",anchor="W"); b.axis("off")
    f.subplots_adjust(.003,0,1,1,0,.01); f.savefig(f"dr_{a}.png",dpi=62); plt.close(f)
