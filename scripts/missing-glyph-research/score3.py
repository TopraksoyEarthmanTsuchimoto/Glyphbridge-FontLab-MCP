import glob, json, os
from multiprocessing import Pool
import numpy as np
from look import flat, patch, here, plt
from pilot import row, diff, shift, length
from sources import load, AL

def calc(me, R, hid, q):
    vis = [i for i in range(52) if AL[i] not in hid]
    T = [r for r in R if r["top"] != me["top"] and sum(abs(r["b"][i, 0] - me["b"][i, 0]) < 1.5 for i in vis) <= 15]
    n = {}
    for r in T: n[r["top"]] = n.get(r["top"], 0) + 1
    w = np.array([1 / n[r["top"]] for r in T]); A = np.array([r["b"][:, q] for r in T]); out = {}
    for c in hid:
        i = AL.index(c); mu, my = np.average(A[:, vis], axis=0, weights=w), np.average(A[:, i], weights=w); X = A[:, vis] - mu
        beta = np.linalg.solve(X.T @ (w[:, None] * X) + 30 * X.var() * w.mean() * np.eye(len(vis)), X.T @ (w * (A[:, i] - my)))
        out[c] = my + (me["b"][vis, q] - mu) @ beta
    return out

if __name__ == "__main__":
    dirs = [r"C:\Windows\Fonts", os.path.expandvars(r"%LOCALAPPDATA%\Microsoft\Windows\Fonts")]
    files = sorted(f for d in dirs for f in glob.glob(d + r"\*") if f.lower().endswith((".ttf", ".otf")))
    with Pool(8) as p: R = [r for r in p.map(load, files, chunksize=4) if r]
    fig, ax = plt.subplots(3, 8, figsize=(22, 11))
    for a in ax.flat: a.axis("off"); a.set_aspect("equal")
    for k, kind in enumerate(("sans", "italic", "display")):
        O = json.load(open(os.path.join(here, "sealed", kind + ".json"))); D = json.load(open(f"d_{kind}.json")); me = load(O["file"])
        sis = [r for r in R if r["fam"] == me["fam"]]
        print("\n==", kind, os.path.basename(O["file"]), "| fonts of the same family installed:", len(sis))
        hid = "".join(O["glyphs"]); cw, ci = calc(me, R, hid, 0), calc(me, R, hid, 3)
        for i, c in enumerate(hid):
            o, d = [[tuple(p) for p in q] for q in O["glyphs"][c]["polys"]], flat(D[c]["d"]); oa, da = O["glyphs"][c]["adv"], D[c]["adv"]
            ys = np.linspace(-300, 850, 460) + .37; B = [row(o, y) for y in ys]; A = [row(d, y) for y in ys]
            X = lambda P: (min(x for q in P for x, y in q), max(x for q in P for x, y in q)); (a0, a1), (b0, b1) = X(d), X(o)
            f = lambda rows, s=0: 100 * diff([shift(r, s) for r in rows], B); s = min(range(-60, 61, 2), key=lambda s: f(A, s))
            def st(w): z = [[((x - a0) * w / (a1 - a0) + a0, (y - a0) * w / (a1 - a0) + a0) for x, y in r] for r in A]; return min(f(z, s) for s in range(-60, 61, 4))
            print(f"{c}: area off {f(A):4.1f} %, best shift {s:+d} {f(A, s):4.1f} % | stretched to calculated ink width {st(ci[c]):4.1f} %, to the true one {st(b1 - b0):4.1f} % | advance mine {da} calculated {cw[c]:.0f} designer {oa} | ink width mine {a1-a0:.0f} calc {ci[c]:.0f} designer {b1-b0:.0f}")
            x = ax[k, 2 * i]; x.add_patch(patch(o, fc="black")); x.add_patch(patch(d, oa + 30, fc="#a33")); x.set_xlim(-30, oa + da + 60)
            x = ax[k, 2 * i + 1]; x.add_patch(patch(o, fc="#0077cc", alpha=.5)); x.add_patch(patch(d, fc="#dd2200", alpha=.5)); x.set_xlim(-40, max(oa, da) + 40)
            for x in ax[k, 2 * i:2 * i + 2]: x.set_ylim(-280, 830)
    ax[0, 0].set_title("black: designer, red: mine"); ax[0, 1].set_title("overlay: blue only designer, red only mine")
    fig.tight_layout(pad=.4); fig.savefig("compare3.png", dpi=70)
