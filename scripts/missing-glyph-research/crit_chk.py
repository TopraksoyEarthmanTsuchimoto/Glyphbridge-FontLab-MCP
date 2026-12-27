import re,os,pickle
import numpy as np
from crit import drafts,shape,area,AL
from pilot import row,length
bad=[]
for tag,f,G,xh,cap,O,D in drafts():
    for c,(p,adv) in D.items():
        g=shape(p); A1=g.area; ys=np.arange(-300,900,2)+.37; A2=sum(length(row(p,y)) for y in ys)*2; eo=abs(sum(area(q) for q in p))
        s="".join("+" if area(q)>0 else "-" for q in p)
        if abs(A1/A2-1)>.02 or (tag,c) in (("font","a"),("display","B"),("f6","S"),("f5","S")): print(tag,c,"contours",s,f"shape {A1:.0f}, as drawn (winding) {A2:.0f}, designer {shape(O[c][0]).area:.0f}")
s=open("crit_test.py").read(); s=s.split("print(\"\\nthe agent's drafts")[0]
import io,contextlib
with contextlib.redirect_stdout(io.StringIO()): exec(s)
for tag,f,K,DD,xh in Q:
    vis=[i for i in range(52) if not np.isnan(K[i,0]) and AL[i] not in DD]; nam=os.path.basename(f).lower(); d=np.abs(M[:,vis]-K[vis]).max(2); same=(d<.004).sum(1)>10; use=~same&~np.array([t.lower()[:6] in nam for t in top]); near=np.argsort(np.where(use,np.median(d,1),9))[:2]
    print(tag,os.path.basename(f),"| left out:",sorted({base[i] for i in np.where(~use)[0]}),"| nearest still used:",[(base[i],round(float(np.median(d[i])),3)) for i in near])
