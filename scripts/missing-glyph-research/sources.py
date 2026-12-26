"""What predicts a hidden letter besides its shape? All installed fonts, each family judged by the others."""
import glob, hashlib, os, statistics as st
from multiprocessing import Pool
import numpy as np
from fontTools.ttLib import TTFont
from pilot import Flat, LC, UC
AL = LC + UC


def load(f):
    try:
        t = TTFont(f); cm = t.getBestCmap()
        if not all(ord(c) in cm for c in AL) or t["post"].isFixedPitch: return None
        gs = t.getGlyphSet(); k = 1000 / t["head"].unitsPerEm; b = []
        for c in AL:
            p = Flat(gs); g = gs[cm[ord(c)]]; g.draw(p)
            X = [x * k for q in p.polys for x, y in q]; Y = [y * k for q in p.polys for x, y in q]
            if not X: return None
            b.append((g.width * k, min(X), g.width * k - max(X), max(X) - min(X), max(Y)))
        b = np.array(b)
        if not .3 < b[AL.index("x"), 4] / b[AL.index("H"), 4] < .9: return None
        n = t["name"]; fam = n.getDebugName(16) or n.getDebugName(1) or f
        for w in (" Light", " Semibold", " Black", " Medium", " Semilight", " Demi", " Bold", " Heavy", " Book", " Thin"): fam = fam.replace(w, "")
        return dict(fam=fam.strip(), top=fam.split()[0].lower(), ital=abs(t["post"].italicAngle) > .5, w=t["OS/2"].usWeightClass, b=b)
    except Exception: return None


if __name__ == "__main__":
    dirs = [r"C:\Windows\Fonts", os.path.expandvars(r"%LOCALAPPDATA%\Microsoft\Windows\Fonts")]
    files = sorted(f for d in dirs for f in glob.glob(d + r"\*") if f.lower().endswith((".ttf", ".otf")))
    with Pool(8) as p: R = [r for r in p.map(load, files, chunksize=4) if r]
    fold = lambda r: hashlib.md5(r["top"].encode()).digest()[0] % 8
    tops = {}
    for r in R: tops.setdefault(r["top"], []).append(r)
    print(len(R), "fonts,", len(tops), "family groups")
    names = ("advance", "left bearing", "right bearing", "ink width")
    for q, nm in enumerate(names):
        E = {m: {} for m in ("general", "own letters", "sister", "sister, same subset own letters")}; per = {}
        for fo in range(8):
            T = [r for r in R if fold(r) != fo]; V = [r for r in R if fold(r) == fo]
            if not V: continue
            A = np.array([r["b"][:, q] for r in T]); w = np.array([1 / len(tops[r["top"]]) for r in T])
            for i in range(52):
                o = [j for j in range(52) if j != i]; mu, my = np.average(A[:, o], axis=0, weights=w), np.average(A[:, i], weights=w)
                X = A[:, o] - mu; beta = np.linalg.solve(X.T @ (w[:, None] * X) + 30 * X.var() * w.mean() * np.eye(51), X.T @ (w * (A[:, i] - my)))
                case = [j for j in o if (j < 26) == (i < 26)]
                for r in V:
                    b = r["b"][:, q]
                    g = my + b[case].mean() - np.average(A[:, case], axis=0, weights=w).mean() if q in (1, 2) else my * b[case].mean() / np.average(A[:, case], axis=0, weights=w).mean()
                    own = my + (b[o] - mu) @ beta
                    E["general"].setdefault(r["top"], []).append(abs(g - b[i])); E["own letters"].setdefault(r["top"], []).append(abs(own - b[i]))
                    per.setdefault(AL[i], []).append(abs(own - b[i]))
                    sis = [s for s in tops[r["top"]] if s["fam"] == r["fam"] and s is not r and (s["ital"] != r["ital"] or s["w"] != r["w"])]
                    if sis:
                        # upright partner of like weight first
                        s = min(sis, key=lambda s: abs(s["w"] - r["w"]) + 150 * (s["ital"] != r["ital"])); sb = s["b"][:, q]
                        z = np.polyfit(sb[case], b[case], 1); E["sister"].setdefault(r["top"], []).append(abs(np.polyval(z, sb[i]) - b[i]))
                        E["sister, same subset own letters"].setdefault(r["top"], []).append(abs(own - b[i]))
        print(f"\n{nm}: median error, thousandths of the em, each family group once")
        for m, d in E.items():
            v = [st.median(x) for x in d.values()]; print(f"  {m:34s} {np.median(v):5.1f}  (quartiles {np.percentile(v,25):.1f}-{np.percentile(v,75):.1f}, {len(v)} groups)")
        print("  hardest from own letters:", " ".join(f"{c}{np.median(v):.0f}" for c, v in sorted(per.items(), key=lambda z: -np.median(z[1]))[:8]), "| s", round(np.median(per["s"])), "a", round(np.median(per["a"])))
