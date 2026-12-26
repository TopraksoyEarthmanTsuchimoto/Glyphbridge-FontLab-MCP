import glob, json, os, random
from multiprocessing import Pool
import numpy as np
from prep6 import kind6, make6, here
from prep2 import TTFont
def adv(f):
    t=TTFont(f); c=t.getBestCmap(); k=1000/t["head"].unitsPerEm; h=t["hmtx"]
    return np.array([h[c[ord(x)]][0]*k for x in "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ"])
if __name__=="__main__":
    dirs=[r"C:\Windows\Fonts",os.path.expandvars(r"%LOCALAPPDATA%\Microsoft\Windows\Fonts")]
    files=sorted(f for d in dirs for f in glob.glob(d+r"\*") if f.lower().endswith((".ttf",".otf")))
    old=[adv(json.load(open(os.path.join(here,"sealed",s+".json")))["file"]) for s in ("f1","f2","f3","f4","f5","f6","sans","italic","display")]
    top={json.load(open(os.path.join(here,"sealed",f"f{n}.json")))["file"] for n in range(1,7)}
    with Pool(8) as p: R=[r for r in p.map(kind6,files,chunksize=4) if r]
    first={r[1].split()[0].lower() for r in R if r[2] in top}; c={}
    for kd,fam,f,w in R:
        if kd!="italic" or fam.split()[0].lower() in first: continue
        a=adv(f)
        if any(np.corrcoef(a,o)[0,1]>.985 for o in old): continue
        c.setdefault(fam,f)
    print("candidates left",len(c)); f=c[random.Random(5).choice(sorted(c))]; print(make6(5,"italic",f))
    K=json.load(open("trial_f5/known.json"))
    for g in "dqnhesxzGOKR83l": print("##",g,K[g]["adv"],K[g]["d"])
