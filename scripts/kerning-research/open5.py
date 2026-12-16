import sys, numpy as np
sys.path.insert(0, ".")
import round5 as R, learn as L
print("open fonts", len(R.OPEN))
dep=[]
for f in R.TEST:
    cs=[np.corrcoef(L.Y[f][k],L.Y[o][k])[0,1] for o in R.DEV for k in [(L.Y[f]!=0)&(L.Y[o]!=0)] if k.sum()>=20]
    if max(cs, default=0)>0.95: dep.append(f)
indep=[f for f in R.TEST if not L.FEAT[f][2] and f not in dep]
strict=[f for f in indep if not f.startswith(("impact","ReemKufi"))]
const=R.const_of(R.OPEN)
for n,m in (("ridge",R.ridge(R.OPEN)),("trees d3",R.gbm(R.OPEN,depth=3,rounds=200)),("open list",lambda fn:R.F[fn][:,9])):
    p={f:m(f) for f in R.TEST}
    print(f"{n:10} indep11", R.score(indep,p,const)); print(f"{n:10} strict9", R.score(strict,p,const))
