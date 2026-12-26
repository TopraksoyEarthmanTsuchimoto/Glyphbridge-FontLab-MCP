"""Collect the distinct Latin designs among the installed fonts into designs.pkl. Read only."""
import glob, os, pickle, re, string
from collections import Counter
from multiprocessing import Pool
import numpy as np
from fontTools.ttLib import TTFont, TTCollection
from pilot import Flat, row, length
ABC = string.ascii_lowercase + string.ascii_uppercase; CH = ABC + string.digits + "&?§$ß"
STY = r"\b(thin|hairline|extra ?light|ultra ?light|light|semi ?light|demi ?light|book|regular|roman|medium|semi ?bold|demi ?bold|demi|bold|extra ?bold|ultra ?bold|heavy|black|italic|oblique|ital|obl|std|pro)\b"


def load(a):
    f, i = a
    try:
        t = TTCollection(f).fonts[i] if f.lower().endswith("ttc") else TTFont(f)
        cm = t.getBestCmap()
        if not cm or not all(ord(c) in cm for c in ABC + "0123456789"): return None
        gs = t.getGlyphSet(); k = 1000 / t["head"].unitsPerEm; G = {}
        for c in CH:
            if ord(c) not in cm: continue
            p = Flat(gs); g = gs[cm[ord(c)]]; g.draw(p); q = [[(round(x * k, 1), round(y * k, 1)) for x, y in z] for z in p.polys if len(z) > 2]
            if q: G[c] = (q, g.width * k)
        if not all(c in G for c in ABC): return None
        n = t["name"]; fam = n.getBestFamilyName() or n.getDebugName(1) or os.path.basename(f); o = t["OS/2"]; pn = o.panose
        ang = t["post"].italicAngle
        return dict(file=os.path.basename(f), fam=fam, base=re.sub(r"\s+", " ", re.sub(STY, "", fam.lower())).strip() or fam.lower(), ang=ang, mono=bool(t["post"].isFixedPitch) or pn.bProportion == 9 and pn.bFamilyType == 2,
                    w=o.usWeightClass, pan=(pn.bFamilyType, pn.bSerifStyle), G=G)
    except Exception: return None


def pic(p, y0, y1, n=20, w=24):
    s = (y1 - y0) / n; x0 = min(x for q in p for x, y in q); cx = x0 + (np.arange(w) + .5) * s; M = np.zeros((n, w), bool)
    for i in range(n):
        for a, b in row(p, y0 + (i + .5) * s + .01): M[i] |= (cx > a) & (cx < b)
    return M


def sig(d):
    G = d["G"]; top = lambda c: max(y for q in G[c][0] for x, y in q); xh, cap = top("x"), top("H")
    d["xh"], d["cap"] = xh, cap; m = xh * .45; l = row(G["l"][0], m); st = length(l) if l else 1
    # slant measured on l and I, not taken from the name
    def lean(c, h):
        a, b = row(G[c][0], h * .3), row(G[c][0], h * .7); return (b[0][0] - a[0][0]) / (h * .4) if a and b and len(a) == len(b) == 1 else None
    L = [v for v in (lean("l", top("l")), lean("I", cap)) if v is not None]; d["lean"] = max(L, key=abs) if L else 0
    d["stem"] = st / xh; e = [length(row(G["I"][0], cap * z)) for z in (.02, .98)]; mi = length(row(G["I"][0], cap * .5)) or 1
    d["serif"] = sum(v > 1.45 * mi for v in e); n = row(G["n"][0], xh * .03); nm = row(G["n"][0], m)
    d["nserif"] = bool(nm) and length(n) > 1.35 * length(nm)
    d["v"] = np.concatenate([pic(G[c][0], 0, xh if c.islower() else cap).ravel() for c in "aegnsRGSM"])
    return d


if __name__ == "__main__":
    dirs = [r"C:\Windows\Fonts", os.path.expandvars(r"%LOCALAPPDATA%\Microsoft\Windows\Fonts")]
    T = []
    for f in sorted(f for d in dirs for f in glob.glob(d + r"\*")):
        if f.lower().endswith((".ttf", ".otf")): T.append((f, 0))
        elif f.lower().endswith(".ttc"): T += [(f, i) for i in range(len(TTCollection(f).fonts))]
    with Pool(8) as p: R = [r for r in p.map(load, T, chunksize=4) if r]; R = p.map(sig, R, chunksize=4)
    R = [r for r in R if r["cap"] > 0 and r["xh"] > 0]
    slant = lambda r: abs(r["lean"]) > .06 or abs(r["ang"]) > 3
    par = list(range(len(R)))
    def find(i):
        while par[i] != i: par[i] = par[par[i]]; i = par[i]
        return i
    for i, a in enumerate(R):
        for j in range(i):
            b = R[j]
            if slant(a) != slant(b): continue
            if a["base"] == b["base"] or (a["v"] ^ b["v"]).sum() < .075 * min(a["v"].sum(), b["v"].sum()): par[find(i)] = find(j)
    grp = {}
    for i, r in enumerate(R): grp.setdefault(find(i), []).append(r)
    out = []
    for g in grp.values():
        r = min(g, key=lambda r: abs(r["w"] - 400)); r["n"] = len(g); r["slant"] = slant(r); r.pop("v"); out.append(r)
    pickle.dump(out, open("designs.pkl", "wb"))
    print(len(T), "fonts,", len(R), "with the full alphabet,", len(out), "distinct designs", Counter((("slanted" if r["slant"] else "upright"), ("serif" if r["serif"] == 2 and r["nserif"] else "I or n only" if r["serif"] == 2 or r["nserif"] else "sans")) for r in out))
    print("panose", Counter(r["pan"][0] for r in out), "mono", sum(r["mono"] for r in out), "small caps for small letters", sum(r["xh"] / r["cap"] > .9 for r in out))
