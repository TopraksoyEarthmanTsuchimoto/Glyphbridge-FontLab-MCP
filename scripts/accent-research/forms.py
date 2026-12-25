"""Offline, read only: how installed TrueType fonts make the letters that base + accent does not cover (beside-the-stem caron, comma forms, ogonek, cedilla, bars, dotless i, letter pairs). Writes forms.json beside this script."""
import json, logging, os, sys, time, unicodedata as U
from concurrent.futures import ProcessPoolExecutor
from fontTools.ttLib import TTFont, TTCollection

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from scan import files, marks_of

logging.disable(logging.CRITICAL)
WANT = {
    "beside": {"ď": "d", "ľ": "l", "Ľ": "L", "ť": "t"},
    "turned": {"ģ": "g"},
    "comma": {"Ģ": "G", "Ķ": "K", "ķ": "k", "Ļ": "L", "ļ": "l", "Ņ": "N", "ņ": "n", "Ŗ": "R", "ŗ": "r", "Ș": "S", "ș": "s", "Ț": "T", "ț": "t"},
    "cedilla": {"Ç": "C", "ç": "c", "Ş": "S", "ş": "s", "Ţ": "T", "ţ": "t"},
    "ogonek": {"Ą": "A", "ą": "a", "Ę": "E", "ę": "e", "Į": "I", "į": "i", "Ų": "U", "ų": "u"},
    "bar": {"Ł": "L", "ł": "l", "Đ": "D", "đ": "d", "Ħ": "H", "ħ": "h", "Ŧ": "T", "ŧ": "t", "Ø": "O", "ø": "o"},
}
SHAPES = {"quoteright": 0x2019, "quoteleft": 0x2018, "quotesingle": 0x27, "comma": 0x2C, "quotereversed": 0x201B, "low quote": 0x201A, "caron": 0x2C7, "acute": 0xB4, "cedilla": 0xB8, "ogonek": 0x2DB,
          "U+0312": 0x312, "U+0313": 0x313, "U+0315": 0x315, "U+0326": 0x326, "U+0327": 0x327, "U+0328": 0x328, "U+02BC": 0x2BC, "U+02BB": 0x2BB}


def norm(c):
    """A contour with its lowest-left corner at 0,0 and a fixed starting point."""
    x0, y0 = min(p[0] for p in c), min(p[1] for p in c)
    q = [(p[0] - x0, p[1] - y0, p[2]) for p in c]
    k = min(range(len(q)), key=lambda i: (round(q[i][0] + q[i][1], 0), q[i][0]))
    return q[k:] + q[:k]


def same(a, b, tol=1.6):
    """The same shape at the same size (any starting point)."""
    if len(a) != len(b):
        return False
    a, b, n = norm(a), norm(b), len(a)
    for s in range(n):
        if all(abs(a[i][0] - b[(i + s) % n][0]) <= tol and abs(a[i][1] - b[(i + s) % n][1]) <= tol and a[i][2] == b[(i + s) % n][2] for i in range(n)):
            return True
    return False


def height(c):
    return max(p[1] for p in c) - min(p[1] for p in c)


def scaled(c, k):
    return [(p[0] * k, p[1] * k, p[2]) for p in c]


def turned(c):
    return [(-p[0], -p[1], p[2]) for p in c]


def box(cs):
    xs, ys = [p[0] for c in cs for p in c], [p[1] for c in cs for p in c]
    return [min(xs), min(ys), max(xs), max(ys)]


def kin(piece, ref):
    """How one piece relates to another glyph's outline: same, scaled, turned, turned and scaled, or None."""
    if len(piece) != len(ref) or not ref:
        return None
    for tag, f in (("same", lambda c: c), ("turned", turned)):
        if all(same(p, f(r)) for p, r in zip(piece, ref)):
            return tag
    h = height(ref[0])
    if h > 5 and len(piece) == 1:
        k = height(piece[0]) / h
        if 0.4 < k < 1.6:
            for tag, f in (("scaled", lambda c: c), ("turned+scaled", turned)):
                if same(piece[0], scaled(f(ref[0]), k), 3):
                    return tag
    return None


def edge(cs, y0, y1, side):
    """The outermost x of the outline between two heights, from sampled edges."""
    best = None
    for c in cs:
        n = len(c)
        for i in range(n):
            a, b = c[i], c[(i + 1) % n]
            for t in range(0, 21):
                x, y = a[0] + (b[0] - a[0]) * t / 20, a[1] + (b[1] - a[1]) * t / 20
                if y0 <= y <= y1 and (best is None or (x > best if side > 0 else x < best)):
                    best = x
    return best


def scan(job):
    path, k = job
    try:
        font = TTFont(path, fontNumber=k, lazy=True)
        if "glyf" not in font:
            return None
        glyf, cmap, hmtx, f = font["glyf"], font.getBestCmap() or {}, font["hmtx"], 1000.0 / font["head"].unitsPerEm

        def cs(g):
            if g is None or glyf[g].numberOfContours == 0:
                return []
            xy, ends, flags = glyf[g].getCoordinates(glyf)
            out, s = [], 0
            for e in ends:
                pts = [(xy[i][0] * f, xy[i][1] * f, flags[i] & 1) for i in range(s, e + 1)]
                if len(pts) > 2:
                    out.append(pts)
                s = e + 1
            return out

        ref = {n: cs(cmap.get(cp)) for n, cp in SHAPES.items()}
        rec = {"font": os.path.basename(path), "k": k, "family": (font["name"].getBestFamilyName() or path) if "name" in font else path, "italic": (font["post"].italicAngle if "post" in font else 0), "letters": {}, "has": [n for n in ref if ref[n]]}
        for kind, table in WANT.items():
            for ch, base in table.items():
                g, b = cmap.get(ord(ch)), cmap.get(ord(base))
                if g is None or b is None:
                    continue
                if base == "i" and 0x131 in cmap and kind != "ogonek":
                    b = cmap[0x131]
                whole, part = cs(g), cs(b)
                if not whole or not part:
                    continue
                r = {"kind": kind, "made": "parts" if glyf[g].numberOfContours == -1 else "drawn"}
                if glyf[g].numberOfContours == -1:
                    r["names"] = [c.glyphName for c in glyf[g].components]
                rest, left, shift = list(whole), [], None
                for c in part:
                    hit = next((w for w in rest if same(w, c)), None)
                    if hit is None:
                        left.append(c)
                    else:
                        rest.remove(hit)
                        shift = min(p[0] for p in hit) - min(p[0] for p in c)
                r["base kept"] = not left
                r["wider"] = (hmtx[g][0] - hmtx[b][0]) * f
                if not left and rest:
                    mb, bb = box(rest), box(part)
                    r.update(piece=mb, base=bb, shift=shift, adv=hmtx[b][0] * f, kin={n: kin(rest, q) for n, q in ref.items() if q and kin(rest, q)})
                    if kind == "beside":
                        e = edge(part, mb[1], mb[3], 1)
                        r["gap"] = None if e is None else mb[0] - e
                    if kind in ("ogonek", "cedilla", "comma"):
                        lo = [bb[1], bb[1] + 0.12 * (bb[3] - bb[1])]
                        r["foot"] = [edge(part, *lo, -1), edge(part, *lo, 1)]
                rec["letters"][ch] = r
        # what a font could borrow
        same_as = lambda a, b: bool(a and b and len(a) == len(b) and all(any(same(p, q) for q in b) for p in a) and abs(box(a)[0] - box(b)[0]) < 3 and abs(box(a)[1] - box(b)[1]) < 3)
        G = lambda ch: cs(cmap.get(ord(ch)))
        rec["Dcroat is Eth"] = same_as(G("Đ"), G("Ð")) if G("Đ") and G("Ð") else None
        i, di = G("i"), G("ı")
        if i and di:
            low = [c for c in i if not any(p[1] < 0.5 * box(i)[3] for p in c)]
            stem = [c for c in i if c not in low]
            rec["dotless is i without its dot"] = same_as(stem, di)
        for ch, a, b in (("Ŀ", "L", "·"), ("ŀ", "l", "·"), ("ŉ", "’", "n"), ("Ĳ", "I", "J"), ("ĳ", "i", "j")):
            if G(ch) and G(a) and G(b):
                pool = G(a) + G(b)
                rec["pair " + ch] = len(G(ch)) == len(pool) and all(any(same(w, p) for p in pool) for w in G(ch))
        return rec
    except Exception as e:
        return {"font": os.path.basename(path), "error": f"{type(e).__name__}: {e}"}


if __name__ == "__main__":
    t, jobs = time.time(), []
    for p in files():
        n = 1
        if p.lower().endswith("c"):
            try:
                n = len(TTCollection(p, lazy=True).fonts)
            except Exception:
                n = 1
        jobs += [(p, k) for k in range(n)]
    with ProcessPoolExecutor(8) as ex:
        rs = [r for r in ex.map(scan, jobs, chunksize=4) if r]
    json.dump(rs, open(os.path.join(HERE, "forms.json"), "w"))
    bad = [r for r in rs if "error" in r]
    print(len(jobs), "fonts,", len(rs) - len(bad), "read,", len(bad), "failed", [b["error"] for b in bad[:3]], round(time.time() - t, 1), "s")
