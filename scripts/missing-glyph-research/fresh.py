"""Fonts that programs bring along and that are not in the catalogue. Prints counts only."""
import os,pickle,re
from collections import Counter
from multiprocessing import Pool
import numpy as np
from cat_load import load,sig,pic
ROOTS=[r"C:\Program Files",r"C:\Program Files (x86)",os.path.expandvars(r"%LOCALAPPDATA%\Microsoft\FontCache"),os.path.expandvars(r"%LOCALAPPDATA%\Programs"),os.path.expandvars(r"%APPDATA%\Adobe"),r"C:\ProgramData"]
def walk(r):
    out=[]
    for d,s,f in os.walk(r):
        s[:]=[x for x in s if x.lower() not in ("$recycle.bin","windowsapps")]
        out+=[os.path.join(d,x) for x in f if x.lower().endswith((".ttf",".otf"))]
    return out
def l2(f):
    r=load((f,0))
    if r: r["path"]=f
    return r
def safe(r):
    try: return sig(r)
    except Exception: return None
if __name__=="__main__":
    with Pool(8) as p:
        W=p.map(walk,ROOTS,chunksize=1); F=[]; seen=set()
        for fs in W:
            for f in fs:
                try: k=(os.path.basename(f).lower(),os.path.getsize(f))
                except OSError: continue
                if k not in seen: seen.add(k); F.append(f)
        print("font files per place",[len(w) for w in W],"different",len(F))
        R=[r for r in p.map(l2,F,chunksize=4) if r]; R=[r for r in p.map(safe,R,chunksize=4) if r and .3<r['xh']/r['cap']<1.1]
        O=p.map(sig,pickle.load(open("designs2.pkl","rb")),chunksize=4)
    sl=lambda r:abs(r["lean"])>.06 or abs(r["ang"])>3
    fam1={o["base"].split()[0] for o in O}; new=[]
    for r in R:
        r["slant"]=sl(r)
        if r["base"].split()[0] in fam1: continue
        if any(((r["v"]^o["v"]).sum()<.09*min(r["v"].sum(),o["v"].sum())) for o in O+new if sl(o)==r["slant"]): continue
        if any(n["base"]==r["base"] and n["slant"]==r["slant"] for n in new): continue
        new.append(r)
    print("with the full alphabet",len(R),"new designs",len(new),Counter((r["slant"],r["serif"]==2 and r["nserif"]) for r in new),"family groups",len({r["base"].split()[0] for r in new}))
    pickle.dump(new,open("fresh.pkl","wb"))
