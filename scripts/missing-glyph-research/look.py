"""Draw the drafts beside the font's own letters. Never reads the sealed folder. look.py drafts.json out"""
import json, os, re, sys
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.path import Path
from matplotlib.patches import PathPatch
here = os.path.dirname(os.path.abspath(__file__))


def flat(d):
    polys, cur = [], []
    t = re.findall(r"[MLCZ]|-?[\d.]+,-?[\d.]+", d); i = 0
    pt = lambda s: tuple(map(float, s.split(",")))
    while i < len(t):
        if t[i] == "M": cur = [pt(t[i + 1])]; i += 2
        elif t[i] == "L": cur.append(pt(t[i + 1])); i += 2
        elif t[i] == "C":
            p, a, b, c = cur[-1], *map(pt, t[i + 1:i + 4]); i += 4
            for n in range(1, 13):
                s = n / 12; u = 1 - s
                cur.append(tuple(u**3*p[k] + 3*u*u*s*a[k] + 3*u*s*s*b[k] + s**3*c[k] for k in (0, 1)))
        elif t[i] == "Z": polys.append(cur); i += 1
        else: raise SystemExit("bad path near " + t[i])
    return polys


def patch(polys, dx=0, **kw):
    v, c = [], []
    for p in polys:
        v += [(x + dx, y) for x, y in p + [p[0]]]; c += [Path.MOVETO] + [Path.LINETO] * (len(p) - 1) + [Path.CLOSEPOLY]
    return PathPatch(Path(v, c), lw=0, **kw)


if __name__ == "__main__":
    K = json.load(open(os.path.join(here, "trial", "known.json"))); D = json.load(open(sys.argv[1]))
    G = {c: (v["polys"], v["data"]["adv"]) for c, v in K.items()}
    G.update({c: (flat(v["d"]), v["adv"]) for c, v in D.items()})
    def line(ax, text, col="black"):
        x = 0
        for ch in text:
            if ch == " ": x += 260; continue
            p, adv = G[ch]; ax.add_patch(patch(p, x, fc=col)); x += adv
        ax.set_xlim(-30, x + 30); ax.set_ylim(-290, 800); ax.set_aspect("equal"); ax.axis("off")
        for y in (0, 501, 740): ax.axhline(y, color="#c44", lw=.4)
    big = ["nhbl", "caet", "zseS", "PRKB"]; words = ["shares hands that Rush had", "chase Rasa Search asks", "handgloves Rhapsody"]
    fig = plt.figure(figsize=(16, 15)); gs = fig.add_gridspec(5, 2, height_ratios=[4, 4, 1.7, 1.7, 1.7])
    for i, t in enumerate(big): line(fig.add_subplot(gs[i // 2, i % 2]), t)
    for i, t in enumerate(words): line(fig.add_subplot(gs[2 + i, :]), t)
    fig.tight_layout(); fig.savefig(sys.argv[2], dpi=75)
