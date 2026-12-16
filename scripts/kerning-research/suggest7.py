"""Predicted values for a live check on Myriad Pro (exact server measure), and how many pairs would lose their suggestion."""
import sys, io, math, contextlib, string
sys.path.insert(0, ".")
with contextlib.redirect_stdout(io.StringIO()):
    exec(open("suggest.py", encoding="utf-8").read().split("FT = {fn: features(fn)")[0])

f = load(D + "MyriadPro-Regular.otf"); gs = f.getGlyphSet(); cmap = f.getBestCmap(); flat, _, _ = pairs(f)
cache = {}
g = lambda n: cache.setdefault(n, glyph(f, gs, n))
k = lambda a, b: flat.get((a, b), 0)
M = lambda a, b: ns["_mp_pair"](g(a), g(b), 125.0)
R = ns["_round_half_away"]
print("pair                  current  today  new  smallest(unkerned)  target  collides  limit")
for a, b in (("A", "V"), ("T", "o"), ("L", "T"), ("V", "A"), ("Y", "o"), ("T", "T"), ("n", "n"), ("T", "idieresis"), ("V", "idieresis"),
             ("Y", "idieresis")):
    refs = list(dict.fromkeys((a, b)))
    m = M(a, b); C = m["smallest"][0]
    old = R(sum(M(x, x)["mean_limited"] + k(x, x) for x in refs) / len(refs) - m["mean_limited"])
    G = sum(M(x, x)["smallest"][0] for x in refs) / len(refs); K = sum(k(x, x) for x in refs) / len(refs)
    new = R(K + 0.25 * (G - C))
    print(f"{a + ':' + b:20} {k(a, b):7} {old:6} {new:4} {C:12.2f} {G + K:14.2f} {str(C + new <= 0):>8} {math.floor(-C) + 1:6}")

# pairs that get a value today but none under the new rule (no height where both glyphs have ink)
TESTF = TEST
P = [".", ",", "-", ":", "'", '"', "’", "”"]
lst = [(a, b) for a in L52 for b in P] + [(b, a) for a in L52 for b in P]
none_both = none_new = total = 0
for fn in TESTF:
    f = load(D + fn); upm = f["head"].unitsPerEm; gs = f.getGlyphSet(); cmap = f.getBestCmap(); c = {}
    gg = lambda ch: c.setdefault(ch, glyph(f, gs, cmap[ord(ch)]))
    for a, b in lst:
        if ord(a) not in cmap or ord(b) not in cmap:
            continue
        total += 1
        x, y = gg(a), gg(b)
        lo, hi = max(x["bottom"], y["bottom"]), min(x["top"], y["top"])
        if lo > hi:
            none_both += 1; continue
        both = any(x["rows"].get(t) is not None and y["rows"].get(t) is not None for t in range(math.ceil(lo), math.floor(hi) + 1))
        none_new += not both
print(f"letter + punctuation on 11 fonts: {total} pairs; no shared height (refused today too) {none_both}; "
      f"a value today but none under the new rule {none_new}")
