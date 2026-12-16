import sys, glob, os
sys.path.insert(0, os.path.dirname(__file__))
from kern_lib import *
used = ["MinionPro-Regular","AGaramondPro-Regular","ACaslonPro-Regular","ChaparralPro-Regular","NotoSerif-Regular","MyriadPro-Regular","calibri","NotoSans-Regular","Rubik-Regular","verdana","constan","segoeui","corbel","Candara","trebuc","Caladea-Regular","MiriamLibre-Regular","TrajanPro-Regular","DejaVuSans"]
rows=[]
for p in sorted(glob.glob(r"C:\Windows\Fonts\*.[ot]tf")+glob.glob(r"C:\Windows\Fonts\*.ttc")):
    n=os.path.basename(p)
    if os.path.splitext(n)[0] in used or n.lower().startswith(("noto","georgia","carlito","minion","myriad","acaslon","agaramond","chaparral","rubik","lin","nueva","tekton","lithos","trajan","dejavu","caladea","miriamlibre","calibri","constan","corbel","segoeui","candara","trebuc","verdana")): continue
    try:
        f=load(p)
        if "GPOS" not in f and "kern" not in f: continue
        flat,_,_=pairs(f); lp=letter_pairs(f,flat)
        k=sum(1 for v in lp.values() if v)
        if k>=40: rows.append((k,n,f["head"].unitsPerEm))
    except Exception as e: pass
for r in sorted(rows,reverse=True): print(r)
