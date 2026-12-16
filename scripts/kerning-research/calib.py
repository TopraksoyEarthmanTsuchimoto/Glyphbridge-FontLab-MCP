import sys, os, json, statistics as st
sys.path.insert(0, os.path.dirname(__file__))
from kern_lib import *
import geom_lib as G
D = r"C:\Windows\Fonts"
real = json.load(open("pairs10.json")); real2 = json.load(open("pairs10b.json"))
fonts = {fn: d for fn, d in real.items()}; fonts.update({fn: d for fn, d in real2.items() if d})
GRID = (100, 130, 160, 200, 250, 320, 400, 500)
rows = []
for fn, lp in fonts.items():
    r, _ = G.run(fn, {}, clips=GRID)
    best = None; rs = {}
    for clip, pr in r.items():
        ks = [(k, v) for k, v in lp.items() if v and pr.get((k[0], k[1])) is not None]
        pv = [pr[(k[0], k[1])] for k, v in ks]; av = [v for k, v in ks]
        rs[clip] = G.corr(pv, av)
    bc = max(rs, key=rs.get)
    # reference gap: unclipped-ish (clip 500) HH/nn median
    G.run  # BASES filled by run: base at clip 500 is gap-ish: base = median ref gap at that clip
    rows.append((fn, bc, rs[bc], G.BASES[500], rs))
    # BASES overwritten per font; copy
print(f"{'font':26} best  r     refgap  best/ref   r at best*0.6..1.6 (nearest grid)")
for fn, bc, r, ref, rs in rows:
    print(f"{fn[:24]:26}{bc:4}  {r:.2f}  {ref:6.0f}  {bc/ref:5.2f}   " + " ".join(f"{c}:{v:.2f}" for c, v in rs.items()))
rat = [bc / ref for fn, bc, r, ref, rs in rows if ref > 0 and 'Trajan' not in fn]
print("ratio median", round(st.median(rat), 2), "min", round(min(rat), 2), "max", round(max(rat), 2), "cv", round(st.pstdev(rat) / st.mean(rat), 2))
# fixed clip performance
for c in (200, 250, 320):
    print("fixed clip", c, "mean r", round(st.mean(rs[c] for *_, rs in rows), 2), "min", round(min(rs[c] for *_, rs in rows), 2))
print("per-font best-clip mean r", round(st.mean(r for _, _, r, _, _ in rows), 2))
