"""look6.py v1.json out.png: all six fonts, drafts among visible letters. Never reads the sealed folder."""
import json, os, sys
from look import flat, patch, here, plt
D = json.load(open(sys.argv[1]))
T = {"f1": ["uaeszSBRK", "as roast Rears tease"], "f2": ["uaeszSBRK", "as roast Rears tease"], "f3": ["dgqeosSBO", "eggs Seed geese Sage"],
     "f4": ["dgqeosSBO", "eggs Seed geese Sage"], "f5": ["dahkxsSGO", "ask Sank kayaks Sea"], "f6": ["dahkxsSGO", "ask Sank kayaks Sea"]}
fig, ax = plt.subplots(6, 2, figsize=(21, 20))
for r, k in enumerate(T):
    K = json.load(open(os.path.join(here, "trial_" + k, "known.json"))); G = {c: (v["polys"], v["adv"]) for c, v in K.items()}
    if os.path.exists("open_reh.json"): G.update({c: (v["polys"], v["adv"]) for c, v in json.load(open("open_reh.json"))[k].items()})
    G.update({c: (flat(d), a) for c, (a, d) in D[k].items()})
    for a, t in zip(ax[r], T[k]):
        x = 0
        for ch in t:
            if ch == " ": x += 200; continue
            p, w = G[ch]; a.add_patch(patch(p, x, fc="black" if ch not in D[k] else "#8a1010")); x += w
        top = 480 if k == "f3" else 760
        a.set_xlim(-60, x + 60); a.set_ylim(-.33 * top, top); a.set_aspect("equal"); a.axis("off")
fig.tight_layout(pad=.2); fig.savefig(sys.argv[2], dpi=72)
