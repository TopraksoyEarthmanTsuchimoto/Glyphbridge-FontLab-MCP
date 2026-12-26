import json, os, sys
from look import flat, patch, here
from pilot import row, diff, shift, length
import numpy as np
import matplotlib.pyplot as plt
O = json.load(open(os.path.join(here, "sealed", "originals.json"))); D = json.load(open(os.path.join(here, "drafts_v2.json")))
print("font file:", os.path.basename(json.load(open(os.path.join(here, "sealed", "font.json")))["file"]))
fig, ax = plt.subplots(2, 4, figsize=(17, 11))
for i, c in enumerate("hsaR"):
    o, d = [[tuple(p) for p in q] for q in O[c]["polys"]], flat(D[c]["d"]); oa, da = O[c]["data"]["adv"], D[c]["adv"]
    ys = np.linspace(-20, 780, 401) + .37
    A, B = [row(d, y) for y in ys], [row(o, y) for y in ys]
    f = lambda s: 100 * diff([shift(r, s) for r in A], B)
    best = min(range(-40, 41), key=f)
    ink = sum(map(length, A)) / sum(map(length, B)) * 100
    X = lambda P: (min(x for q in P for x, y in q), max(x for q in P for x, y in q))
    print(f"{c}: area off as placed {f(0):.1f} %, moved {best} sideways {f(best):.1f} %; ink {ink:.0f} % of original; advance {da} vs {oa}; ink from-to {X(d)} vs {X(o)}")
    ax[0, i].add_patch(patch(o, fc="black")); ax[0, i].add_patch(patch(d, oa + 40, fc="#a33"))
    ax[0, i].set_xlim(-20, oa + da + 60); ax[0, i].set_title(f"{c}: black designer, red mine")
    ax[1, i].add_patch(patch(o, fc="#0077cc", alpha=.5)); ax[1, i].add_patch(patch(d, fc="#dd2200", alpha=.5))
    ax[1, i].set_xlim(-20, max(oa, da) + 20); ax[1, i].set_title("overlay: blue only designer, red only mine")
    for a in ax[:, i]: a.set_ylim(-40, 800); a.set_aspect("equal"); a.axis("off")
    print("   ", " ".join(op[0].upper() + " " + " ".join(f"{x:g},{y:g}" for x, y in a) for op, a in O[c]["data"]["ops"]))
fig.tight_layout(); fig.savefig(os.path.join(here, "compare.png"), dpi=70)
