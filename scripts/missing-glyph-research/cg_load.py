"""Collects the designs that hold Latin, Cyrillic and Greek (cg.pkl). Prints counts only."""
import glob,os,pickle
from collections import Counter
from multiprocessing import Pool
from fontTools.ttLib import TTFont
from pilot import Flat
CY="АБВГДЕЖЗИЙКЛМНОПРСТУФХЦЧШЩЪЫЬЭЮЯабвгдежзийклмнопрстуфхцчшщъыьэюя"; GR="ΑΒΓΔΕΖΗΘΙΚΛΜΝΞΟΠΡΣΤΥΦΧΨΩαβγδεζηθικλμνξοπρςστυφχψω"
def one(a):
    k,f=a
    try:
        t=TTFont(f,lazy=True); cm=t.getBestCmap(); s=[x for x,S in (("cy",CY),("gr",GR)) if all(ord(c) in cm for c in S)]
        if not s: return k,None
        gs=t.getGlyphSet(); u=1000/t["head"].unitsPerEm; G={}
        for c in (CY if "cy" in s else "")+(GR if "gr" in s else "")+"0123456789.,;:!?&()\"'-":
            if ord(c) not in cm: continue
            p=Flat(gs); g=gs[cm[ord(c)]]; g.draw(p); G[c]=([[(round(x*u,1),round(y*u,1)) for x,y in z] for z in p.polys if len(z)>2],g.width*u,cm[ord(c)])
        if any(not G[c][0] for c in G): return k,None
        return k,(s,G,f)
    except Exception: return k,None
if __name__=="__main__":
    from fresh import ROOTS,walk
    D=pickle.load(open("la.pkl","rb")); CH=pickle.load(open("ch.pkl","rb"))[0]
    dirs=[r"C:\Windows\Fonts",os.path.expandvars(r"%LOCALAPPDATA%\Microsoft\Windows\Fonts")]; P={}
    for f in [f for d in dirs for f in glob.glob(d+r"\*")]+[f for r in ROOTS for f in walk(r)]+glob.glob("gf/**/*.*tf",recursive=True): P.setdefault(os.path.basename(f),f)
    J=[(i,P[x["file"]]) for i,x in enumerate(CH) if x and x["file"] in P and not x["file"].lower().endswith("ttc")]
    with Pool(8) as p: R={k:v for k,v in p.map(one,J,chunksize=4) if v}
    pickle.dump(R,open("cg.pkl","wb")); print(len(J),"designs looked at")
    for s in ("cy","gr"): I=[i for i in R if s in R[i][0]]; print(s,len(I),"designs,",len({D[i]["base"].split()[0] for i in I}),"family groups",dict(Counter(D[i]["style"] for i in I)))
    from con_prep_seen import SEEN; T=lambda i:D[i]["base"].split()[0].lower()
    B=[i for i in R if len(R[i][0])==2]; print("both",len(B),"groups",len({T(i) for i in B}),"| of these not met today:",dict(Counter(D[i]["style"] for i in B if T(i) not in SEEN)),"| cyrillic only, not met:",dict(Counter(D[i]["style"] for i in R if R[i][0]==["cy"] and T(i) not in SEEN)),"| greek only:",dict(Counter(D[i]["style"] for i in R if R[i][0]==["gr"] and T(i) not in SEEN)))
