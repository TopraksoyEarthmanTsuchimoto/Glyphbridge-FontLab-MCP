"""Which glyph predicts which feature of a letter? All installed fonts; each family group counts once per kind."""
import glob, json, math, os, string, sys
from collections import Counter, defaultdict
from multiprocessing import Pool
import numpy as np
from fontTools.ttLib import TTFont
from pilot import Flat, row, length
LC, UC, DG = string.ascii_lowercase, string.ascii_uppercase, string.digits
ALL = LC + UC + DG + "§?&"
N = 24


def terminal(polys, side=1):
    """The stroke end at the top (side 1 right, -1 left): sharp corners between the outer top and the inner apex, and its depth."""
    P = max(polys, key=lambda p: max(y for x, y in p)); P = [p for i, p in enumerate(P) if p != P[i - 1]]
    ys = [y for x, y in P]; top, H = max(ys), max(ys) - min(y for q in polys for x, y in q); n = len(P)
    s = max((i for i in range(n) if ys[i] > top - .004 * H), key=lambda i: side * P[i][0])
    # outward direction: the neighbour chain that goes further to the side
    d = max((1, -1), key=lambda d: side * P[(s + 3 * d) % n][0])
    low = top; peak = None; corners = []; i = s
    for k in range(1, n):
        i = (s + k * d) % n; y = ys[i]
        a, b, c = P[(i - d) % n], P[i], P[(i + d) % n]
        t = abs((math.degrees(math.atan2(c[1] - b[1], c[0] - b[0]) - math.atan2(b[1] - a[1], b[0] - a[0])) + 180) % 360 - 180)
        if peak is None or y > peak[0]:
            if y > low + .02 * H: peak = (y, len(corners), i)
        if t > 35: corners.append(t)
        if y < low and peak is None: low = y
        if peak and y < peak[0] - .12 * H: break
        if peak is None and y < top - .6 * H: return None
    if not peak or peak[0] > top - .004 * H: return None
    c = peak[1]; return ("soft" if c == 0 else "one corner" if c == 1 else "cut", round((top - low) / H, 3))


def turn(polys): return [[(-x, -y) for x, y in p] for p in polys]


def foot(polys, h):
    """The lower right end of a letter: nothing, flat (serif on the line) or hook (a tail that lifts off)."""
    r = row(polys, .3 * h)
    if not r: return None
    a, b = r[-1]; w = b - a; low = [row(polys, h * f) for f in (.01, .03, .06, .1, .14)]
    ends = [q[-1][1] for q in low if q]
    if not ends or w <= 0: return None
    e = max(ends) - b
    if e < .18 * w: return "none"
    return "flat" if ends[0] > max(ends) - .12 * w else "hook"


def raster(polys, y0, y1):
    s = (y1 - y0) / N; x0 = min(x for p in polys for x, y in p); x1 = max(x for p in polys for x, y in p); W = max(12, math.ceil((x1 - x0) / s))
    M = np.zeros((N, W), np.float32); cx = x0 + (np.arange(W) + .5) * s
    for i in range(N):
        for a, b in row(polys, y0 + (i + .5) * s + .01): M[i, (cx > a) & (cx < b)] = 1
    return M


def one(f):
    try:
        t = TTFont(f); cm = t.getBestCmap()
        if not all(ord(c) in cm for c in LC + UC + DG) or t["post"].isFixedPitch: return None
        gs = t.getGlyphSet(); k = 1000 / t["head"].unitsPerEm; P = {}
        for c in ALL:
            if ord(c) not in cm: continue
            p = Flat(gs); gs[cm[ord(c)]].draw(p); q = [[(x * k, y * k) for x, y in z] for z in p.polys if len(z) > 2]
            if q: P[c] = q
        top = lambda c: max(y for q in P[c] for x, y in q); xh, cap = top("x"), top("H")
        if not .3 < xh / cap < .9 or len(row(P["n"], xh * .45)) != 2 or len(row(P["l"], xh * .45)) != 1: return None
        ital = abs(t["post"].italicAngle) > 3; stem = length(row(P["l"], xh * .45))
        kind = "italic" if ital else "serif" if length(row(P["l"], top("l") * .02)) > 1.6 * stem else "sans"
        F = {}
        for c in "csSCGfr§6": F[c + " top"] = terminal(P[c], 1) if c in P else None
        for c in "a23?": F[c + " top"] = terminal(P[c], -1) if c in P else None
        for c in "sS§359yjJ": F[c + " bottom"] = terminal(turn(P[c]), 1) if c in P else None
        ft = {c: foot(P[c], xh if c in LC else cap) for c in "aduliunhmtkRKALQ" if c in P}
        area = lambda p: sum(a[0] * b[1] - b[0] * a[1] for a, b in zip(p, p[1:] + p[:1])) / 2
        def holes(c):
            A = [area(p) for p in P[c]]; o = max(A, key=abs); return [p for p, a in zip(P[c], A) if a * o < 0 and abs(a) > 150]
        ha, hg = holes("a"), holes("g"); st = {}
        if ha: st["a"] = 1 if max(y for p in ha for x, y in p) > .78 * xh else 2
        st["g"] = 2 if len(hg) >= 2 else 1
        # normalised quarter pictures
        R = {c: raster(P[c], 0, xh if c in LC else cap) if c != "§" else raster(P[c], min(y for q in P[c] for x, y in q), top("§")) for c in P}
        don, key = [], []
        for c, M in R.items():
            for tn, T in (("", M), ("turned", M[::-1, ::-1]), ("mirrored", M[:, ::-1]), ("upside down", M[::-1])):
                E = np.pad(T, ((0, 0), (2, 14)))
                for sh in range(-2, 3): don.append(E[:, 2 + sh:14 + sh]); key.append((c, tn, "L"))
                E = np.pad(T, ((0, 0), (14, 2)))
                for sh in range(-2, 3): z = E.shape[1] - 2 + sh; don.append(E[:, z - 12:z]); key.append((c, tn, "R"))
        don = np.array(don); best = {}
        for c in LC + UC + DG:
            M = R[c]
            for zn, rows, cols in (("top left", slice(12, 24), slice(0, 12)), ("top right", slice(12, 24), slice(-12, None)), ("bottom left", slice(0, 12), slice(0, 12)), ("bottom right", slice(0, 12), slice(-12, None))):
                q = M[rows, cols].reshape(-1); ink = q.sum()
                if ink < 12: continue
                D = don[:, rows, :].reshape(len(don), -1); e = (D.sum(1) + ink - 2 * D @ q) / ink; b = {}
                sd = "L" if zn.endswith("left") else "R"
                for kk, v in zip(key, e):
                    if kk[0] != c and kk[2] == sd and (kk[:2] not in b or v < b[kk[:2]]): b[kk[:2]] = float(v)
                best[c + "|" + zn] = {"|".join(a): round(v, 3) for a, v in b.items() if v < .8}
        fam = (t["name"].getBestFamilyName() or f).split()[0].lower()
        return dict(fam=fam, kind=kind, F=F, ft=ft, st=st, best=best)
    except Exception as e: return ("ERR", os.path.basename(f), repr(e)[:80])


def agree(R, get, target, donors, need=8):
    """Share of families whose donor shows the same class; the share of the commonest class as the bar to beat."""
    out = []
    for d in donors:
        fam = defaultdict(list); cl = Counter(); pairs = defaultdict(list)
        for r in R:
            a, b = get(r, target), get(r, d)
            if a is None or b is None: continue
            fam[r["fam"]].append(a == b)
        if len(fam) >= need: out.append((np.mean([np.mean(v) for v in fam.values()]), d, len(fam)))
    fam = defaultdict(Counter)
    for r in R:
        a = get(r, target)
        if a is not None: fam[r["fam"]][a] += 1
    tot = Counter()
    for c in fam.values():
        for k, v in c.items(): tot[k] += v / sum(c.values())
    s = sum(tot.values())
    return sorted(out, reverse=True), {k: round(v / s, 2) for k, v in tot.most_common()} if s else {}, len(fam)


if __name__ == "__main__":
    dirs = [r"C:\Windows\Fonts", os.path.expandvars(r"%LOCALAPPDATA%\Microsoft\Windows\Fonts")]
    files = sorted(f for d in dirs for f in glob.glob(d + r"\*") if f.lower().endswith((".ttf", ".otf")))
    with Pool(8) as p: res = p.map(one, files, chunksize=3)
    err = [r for r in res if isinstance(r, tuple)]; R = [r for r in res if isinstance(r, dict)]
    print(len(R), "fonts, errors", len(err), err[:3], Counter(r["kind"] for r in R))
    cls = lambda r, k: (r["F"].get(k) or (None,))[0]; ends = sorted({k for r in R for k in r["F"]})
    for kind in ("serif", "italic", "sans"):
        S = [r for r in R if r["kind"] == kind]; print(f"\n===== {kind}: {len({r['fam'] for r in S})} family groups")
        for t in ("s top", "s bottom", "a top", "c top", "f top", "r top", "S top", "y bottom", "j bottom", "2 top", "3 top"):
            o, base, n = agree(S, cls, t, [e for e in ends if e != t])
            print(f"end of {t:9s} n={n:3d} {base} | " + "  ".join(f"{d} {100*v:.0f}%" for v, d, m in o[:7]) + "  ...  " + "  ".join(f"{d} {100*v:.0f}%" for v, d, m in o[-3:]))
        for t in "auR":
            o, base, n = agree(S, lambda r, k: r["ft"].get(k), t, [c for c in "adultihnmkRKLQ" if c != t])
            print(f"foot of {t} n={n} {base} | " + "  ".join(f"{d} {100*v:.0f}%" for v, d, m in o[:6]))
        o, base, n = agree(S, lambda r, k: r["st"].get(k), "g", ["a"]); o2, b2, n2 = agree(S, lambda r, k: r["st"].get(k), "a", ["g"])
        print("storeys g", base, "a", b2, "same", o)
    G = {}
    for kind in ("serif", "italic", "sans"):
        S = [r for r in R if r["kind"] == kind]
        for tz in sorted({k for r in S for k in r["best"]}):
            acc = defaultdict(lambda: defaultdict(list)); fams = set()
            for r in S:
                if tz not in r["best"]: continue
                fams.add(r["fam"])
                for d, v in r["best"][tz].items(): acc[d][r["fam"]].append(v)
            # a donor missing from a family's list was worse than .8
            sc = sorted((float(np.median([np.median(a[f]) if f in a else .8 for f in fams])), d) for d, a in acc.items())
            G[f"{kind}|{tz}"] = sc[:6]
    json.dump(G, open("guide_parts.json", "w"), indent=0)
    for c in "aegsRGSBk25":
        for kind in ("serif", "italic", "sans"):
            print(c, kind, " || ".join(z + ": " + ", ".join(f"{d.split('|')[0]}{' ' + d.split('|')[1] if d.split('|')[1] else ''} {100*v:.0f}" for v, d in G.get(f"{kind}|{c}|{z}", [])[:3]) for z in ("top left", "top right", "bottom left", "bottom right")))
