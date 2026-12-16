import sys
sys.path.insert(0, ".")
import statistics as st
from exp import train, held
for name, fonts in (("TRAIN19", train), ("HELD10", held)):
    z=[]; c=[]
    for fn, lp in fonts.items():
        av=[v for v in lp.values() if v]
        if len(av) < 10: continue
        others=[v for f, d in fonts.items() if f != fn for v in d.values() if v]
        med=st.median(others)
        z.append(st.median(abs(v) for v in av)); c.append(st.median(abs(v-med) for v in av))
    print(name, "MAE predict-zero", round(st.mean(z),1), " MAE constant other-font median", round(st.mean(c),1))
