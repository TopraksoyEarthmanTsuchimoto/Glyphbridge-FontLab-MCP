"""Widths and right edges of h s a R from the font's 48 other letters, learned from other fonts. Same setting as the pilot's 'light'."""
import glob, json, os
from multiprocessing import Pool
import numpy as np
import pilot
from pilot import LC, UC

def slim(fam, file, g):
    xh, cap = g["x"].y1, g["H"].y1; mid = xh * .45
    if len(g["n"].r(mid)) != 2 or len(g["H"].r(cap * .25)) != 2 or len(g["l"].r(mid)) != 1: return None
    if not .3 < xh / cap < .9 or g["p"].y0 > -60: return None
    lm = g["l"].r(mid)[0]
    return dict(fam=fam, file=file, serif=pilot.length(g["l"].r(g["l"].y1 * .02)) > 1.6 * (lm[1] - lm[0]),
                adv=[g[c].adv for c in LC + UC], right=[g[c].x1 for c in LC + UC])
pilot.analyse = slim

if __name__ == "__main__":
    here = os.path.dirname(os.path.abspath(__file__)); F = json.load(open(os.path.join(here, "sealed", "font.json")))["file"]
    dirs = [r"C:\Windows\Fonts", os.path.expandvars(r"%LOCALAPPDATA%\Microsoft\Windows\Fonts")]
    files = sorted(f for d in dirs for f in glob.glob(d + r"\*") if f.lower().endswith((".ttf", ".otf")))
    with Pool(8) as p: R = [r for r in p.map(pilot.load, [(f, 0) for f in files], chunksize=4) if isinstance(r, dict)]
    me = next(r for r in R if r["file"] == os.path.basename(F)); hid = [(LC + UC).index(c) for c in "hsaR"]
    vis = [i for i in range(52) if i not in hid]; key = lambda r: r["fam"].split()[0].lower()
    same = [r for r in R if sum(abs(r["adv"][i] - me["adv"][i]) < 1.5 for i in vis) > 15 or key(r) == key(me)]
    T = [r for r in R if r not in same]; print("fonts", len(R), "left out as relatives", len(same), "families used", len({key(r) for r in T}))
    for label, S in (("all fonts", T), ("serif fonts", [r for r in T if r["serif"]])):
        w = np.array([1 / sum(key(q) == key(r) for q in S) for r in S])
        for what in ("adv", "right"):
            A = np.array([r[what] for r in S]); b = np.array(me[what]); out = []
            for i in hid:
                mu, my = np.average(A[:, vis], axis=0, weights=w), np.average(A[:, i], weights=w); X = A[:, vis] - mu
                beta = np.linalg.solve(X.T @ (w[:, None] * X) + 30 * (X.var() + 1e-9) * w.mean() * np.eye(len(vis)), X.T @ (w * (A[:, i] - my)))
                out.append(f"{(LC+UC)[i]} {my + (b[vis] - mu) @ beta:.0f} (designer {b[i]:.0f})")
            print(label, "advance" if what == "adv" else "right edge", " | ".join(out))
