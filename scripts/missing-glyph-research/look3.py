"""look3.py kind out.png: drafts beside relatives and in words. Never reads the sealed folder."""
import json, os, sys
from look import flat, patch, here, plt
kind, out = sys.argv[1:3]
K = json.load(open(os.path.join(here, "trial_" + kind, "known.json"))); D = json.load(open(f"d_{kind}.json"))
G = {c: (v["polys"], v["adv"]) for c, v in K.items()}; G.update({c: (flat(v["d"]), v["adv"]) for c, v in D.items()})
ROW = {"sans": (["eaco", "zsScx", "CGOQ", "hkxK"], ["seasick goats Gasket", "speaks Gloss kayaks", "make a snack Gas"]),
       "italic": (["qadu", "csezS", "PRBK", "ygjq"], ["sagas Regards garage", "passing Rags glass", "Reading songs again"]),
       "display": (["cadn", "zsSc", "oecd", "PBRD"], ["seaside Bases Beast", "please Baseball ease", "sea Bass based"])}[kind]
def line(ax, t):
    x = 0
    for ch in t:
        if ch == " ": x += 230; continue
        p, a = G[ch]; ax.add_patch(patch(p, x, fc="black")); x += a
    ax.set_xlim(-60, x + 60); ax.set_ylim(-280, 820); ax.set_aspect("equal"); ax.axis("off"); ax.axhline(0, color="#c44", lw=.4)
f = plt.figure(figsize=(15, 13)); g = f.add_gridspec(5, 2, height_ratios=[4, 4, 1.9, 1.9, 1.9])
for i, t in enumerate(ROW[0]): line(f.add_subplot(g[i // 2, i % 2]), t)
for i, t in enumerate(ROW[1]): line(f.add_subplot(g[2 + i, :]), t)
f.tight_layout(pad=.3); f.savefig(out, dpi=72)
