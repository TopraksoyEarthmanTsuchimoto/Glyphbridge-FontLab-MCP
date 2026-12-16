"""Final formula (B): live-check values for Fenix and Arial, and the punctuation and figure scores again."""
import sys, io, os, contextlib
sys.path.insert(0, ".")
src = open("suggest.py", encoding="utf-8").read()
with contextlib.redirect_stdout(io.StringIO()):
    exec(src.split("FT = {fn: features(fn)")[0])

FENIX = next(p for p in (D + "Fenix-Regular.ttf", os.path.expandvars(r"%LOCALAPPDATA%\Microsoft\Windows\Fonts\Fenix-Regular.ttf")) if os.path.exists(p))


def values(path, want, refs=None):
    f = load(path); upm = f["head"].unitsPerEm; gs = f.getGlyphSet(); cmap = f.getBestCmap(); flat, _, _ = pairs(f); c, mm = {}, {}
    g = lambda ch: c.setdefault(ch, glyph(f, gs, cmap[ord(ch)]))
    def m(a, b):
        if (a, b) not in mm:
            mm[a, b] = ns["_mp_pair"](g(a), g(b), ns["_round_half_away"](0.125 * upm))
        return mm[a, b]
    k = lambda a, b: flat.get((cmap[ord(a)], cmap[ord(b)]), 0)
    out = []
    for a, b in want:
        rs = refs or [(x, x) for x in dict.fromkeys((a, b))]
        G = sum(m(x, y)["smallest"][0] for x, y in rs) / len(rs); K = sum(k(x, y) for x, y in rs) / len(rs)
        C = m(a, b)["smallest"][0]
        s = ns["_round_half_away"](K + 0.25 * (G - C))
        out.append(f"{a}{b} {s}{' collides' if C + s <= 0 else ''} (designer {k(a, b)})")
    return ", ".join(out), upm


print("Fenix, self-pairs:", *values(FENIX, [("W", "A"), ("A", "V")]))
print("Fenix, H-H and O-O:", *values(FENIX, [("W", "A"), ("A", "V")], [("H", "H"), ("O", "O")]))
print("Arial, self-pairs (font units):", *values(D + "arial.ttf", [("A", "V"), ("T", "o"), ("L", "T"), ("Y", "o"), ("W", "a"), ("P", "A")]))

s5 = open("suggest5.py", encoding="utf-8").read()
s5 = s5.replace("target = ((A[1] + A[2]) + (B[1] + B[2])) / 2\n            new = ns[\"_round_half_away\"](0.25 * (target - p[1]))",
                "target = (A[1] + B[1]) / 2\n            new = ns[\"_round_half_away\"]((A[2] + B[2]) / 2 + 0.25 * (target - p[1]))")
assert "(A[2] + B[2]) / 2" in s5
with contextlib.redirect_stdout(io.StringIO()) as buf:
    exec(s5.split("# the exact refined smallest gap")[0], {"__name__": "s5", "__file__": __file__})
print(buf.getvalue())
