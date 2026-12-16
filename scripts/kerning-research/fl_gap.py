import sys
sys.path.insert(0, ".")
import geom_lib as G
from kern_lib import load, pairs
f = load(r"C:\Windows\Fonts\MyriadPro-Regular.otf"); gs = f.getGlyphSet(); hm = f["hmtx"]
ys = list(range(-300, 1100))
def gap(a, b, k):
    R = G.profile(gs, a, ys)[1]; L = G.profile(gs, b, ys)[0]
    v = [hm[a][0] - r + l + k for r, l in zip(R, L) if r is not None and l is not None]
    return round(min(v)) if v else None
flat = pairs(f)[0]
for a in "TVWY":
    base, acc = flat.get((a, "i"), 0), flat.get((a, "idieresis"), 0)
    print(a, "idieresis: smallest gap at base", base, "=", gap(a,"idieresis",base), "| at the font's", acc, "=", gap(a,"idieresis",acc), "| plain i at base =", gap(a,"i",base))
