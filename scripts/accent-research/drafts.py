"""Offline, read only: a stand-in from the font's own Western glyphs, placed by one rule per kind, against the designer's letter. Upright fonts; each family one vote. Prints only."""
import json, logging, os, sys, time
from collections import Counter, defaultdict
from concurrent.futures import ProcessPoolExecutor
from fontTools.ttLib import TTFont, TTCollection

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from scan import files
from forms import WANT, box, edge, same, turned

logging.disable(logging.CRITICAL)


def shapes(font):
    glyf, cmap, f = font["glyf"], font.getBestCmap() or {}, 1000.0 / font["head"].unitsPerEm

    def cs(ch):
        g = cmap.get(ord(ch))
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
    return cs, (lambda ch: font["hmtx"][cmap[ord(ch)]][0] * f if ord(ch) in cmap else None)


def place(cs, dx, dy):
    return [[(p[0] + dx, p[1] + dy, p[2]) for p in c] for c in cs]


def draft(kind, ch, base, cs):
    """(the stand-in's contours in place, its name) or None; numbers in thousandths of the em."""
    b = cs(base)
    if not b:
        return None
    bb = box(b)
    if kind == "beside":
        m = cs("\u2019") or cs(",")
        if not m:
            return None
        mb = box(m)
        top = max(box(cs("d") or b)[3], bb[3]) if ch == "ť" else bb[3]
        e = edge(b, top - (mb[3] - mb[1]), top, 1)
        e = bb[2] if e is None else e
        return place(m, e + 50 - mb[0], top - mb[3]), "quoteright"
    if kind == "turned":
        m = cs("\u2018") or [turned(c) for c in cs(",")]
        i = cs("\u0131") or cs("i")
        if not m or not i:
            return None
        mb = box(m)
        return place(m, (bb[0] + bb[2]) / 2 - (mb[0] + mb[2]) / 2, bb[3] + 55 - mb[1]), "quoteleft"
    if kind == "comma":
        m = cs(",")
        if not m:
            return None
        mb = box(m)
        return place(m, (bb[0] + bb[2]) / 2 - (mb[0] + mb[2]) / 2, -55 - mb[3]), "comma"
    if kind == "cedilla":
        m = cs("\u00b8")
        if not m:
            return None
        mb = box(m)
        return place(m, (bb[0] + bb[2]) / 2 - (mb[0] + mb[2]) / 2, 0), "cedilla"
    if kind == "ogonek":
        m = cs("\u02db")
        if not m:
            return None
        mb = box(m)
        foot = [edge(b, bb[1], bb[1] + 0.12 * (bb[3] - bb[1]), s) for s in (-1, 1)]
        if None in foot:
            return None
        x = foot[1] - mb[2] if base in "AaEeIiu" else (foot[0] + foot[1]) / 2 - (mb[0] + mb[2]) / 2
        return place(m, x, 0), "ogonek"
    return None


def split(ch, base, cs):
    """The designer's added piece, moved so that the base stands where the plain base stands; None when it is merged into the outline."""
    whole, part = cs(ch), cs(base)
    rest, shift = list(whole), None
    for c in part:
        hit = next((w for w in rest if same(w, c)), None)
        if hit is None:
            return None
        rest.remove(hit)
        shift = min(p[0] for p in hit) - min(p[0] for p in c)
    return place(rest, -shift, 0) if rest and shift is not None else None


def one(job):
    path, k = job
    try:
        font = TTFont(path, fontNumber=k, lazy=True)
        if "glyf" not in font or abs(font["post"].italicAngle if "post" in font else 0) > 0.5:
            return None
        cs, adv = shapes(font)
        out = {"family": font["name"].getBestFamilyName() or path, "font": os.path.basename(path), "k": k, "rows": [], "keep": {}, "has": {c: bool(cs(c)) for c in "\u2019\u2018,\u00b8\u02db"}}
        pieces = {}
        for kind, table in WANT.items():
            for ch, base in table.items():
                if not cs(ch) or not cs(base):
                    continue
                if kind == "bar":
                    nodes = [(p[0], p[1]) for c in cs(ch) for p in c]
                    b = [(p[0], p[1]) for c in cs(base) for p in c]
                    dx = {round(n[0] - q[0]) for n in nodes for q in b if abs(n[1] - q[1]) < 1}
                    best = max((sum(any(abs(n[0] - d - q[0]) < 1.6 and abs(n[1] - q[1]) < 1.6 for n in nodes) for q in b) / len(b), -abs(d)) for d in list(dx)[:400]) if dx and len(b) < 80 else None
                    out["keep"][ch] = (None if best is None else best[0], None if adv(ch) is None else adv(ch) - adv(base))
                    continue
                own = split(ch, base if base != "i" or not cs("\u0131") or kind != "ogonek" else "i", cs)
                d = draft(kind, ch, base, cs)
                if own is None:
                    out["rows"].append((kind, ch, "merged" if d else "nothing to borrow", None))
                    continue
                pieces[ch] = own
                if d is None:
                    out["rows"].append((kind, ch, "nothing to borrow", None))
                    continue
                a, b = box(own), box(d[0])
                out["rows"].append((kind, ch, "drafted", [(b[0] + b[2] - a[0] - a[2]) / 2, (b[1] + b[3] - a[1] - a[3]) / 2, (a[2] - a[0]) / max(1, b[2] - b[0]), (a[3] - a[1]) / max(1, b[3] - b[1]), a[0] - b[0], a[3] - b[3]]))
        eq = lambda p, q: len(pieces[p]) == len(pieces[q]) and all(any(same(x, y) for y in pieces[q]) for x in pieces[p]) if p in pieces and q in pieces else None
        out["pairs"] = {f"{p}~{q}": eq(p, q) for p, q in (("Ķ", "Ș"), ("Ņ", "Ș"), ("Ķ", "Ņ"), ("Ķ", "Ç"), ("Ņ", "Ç"), ("Ķ", "Ş"), ("Ş", "Ç"), ("Ţ", "Ç"), ("Ţ", "Ț"), ("ď", "ľ"), ("ď", "ť"), ("ľ", "Ľ"))}
        return out
    except Exception as e:
        return {"error": f"{type(e).__name__}: {e}"}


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
        rs = [r for r in ex.map(one, jobs, chunksize=4) if r]
    bad = [r["error"] for r in rs if "error" in r]
    rs = [r for r in rs if "error" not in r and (r["rows"] or r["keep"])]
    fam = Counter(r["family"] for r in rs)
    W = lambda r: 1.0 / fam[r["family"]]
    pc = lambda rows: f"{100 * sum(w for w, v in rows if v) / max(1e-9, sum(w for w, _ in rows)):3.0f}%"

    def med(rows):
        rows, s = sorted(rows), 0
        tot = sum(w for _, w in rows)
        for v, w in rows:
            s += w
            if s >= tot / 2:
                return v
    print(len(rs), "upright fonts,", len(fam), "families,", len(bad), "failed", bad[:2], round(time.time() - t, 1), "s")
    print("same added piece in one font:")
    for key in rs[0]["pairs"]:
        q = [(W(r), r["pairs"][key]) for r in rs if r["pairs"][key] is not None]
        print("  ", key, len(q), pc(q))
    print("letter fonts  merged  nothing | center: within 20, 40, 80 (both ways) | sideways within 20, 40 | upright within 20, 40 | designer's piece / stand-in, width and height (median; share 0.8-1.25 both)")
    for kind in ("beside", "turned", "comma", "cedilla", "ogonek"):
        for ch in WANT[kind]:
            L = [(W(r), x) for r in rs for x in r["rows"] if x[1] == ch]
            if not L:
                continue
            D = [(w, x[3]) for w, x in L if x[2] == "drafted"]
            c = lambda k, i=None: pc([(w, (max(abs(v[0]), abs(v[1])) if i is None else abs(v[i])) <= k) for w, v in D])
            print(f"{ch} {len(L):4d}  {pc([(w, x[2] == 'merged') for w, x in L])}  {pc([(w, x[2][0] == 'n') for w, x in L])} | {c(20)} {c(40)} {c(80)} | {c(20, 0)} {c(40, 0)} | {c(20, 1)} {c(40, 1)} | {med([(v[2], w) for w, v in D]):.2f} {med([(v[3], w) for w, v in D]):.2f} {pc([(w, 0.8 <= v[2] <= 1.25 and 0.8 <= v[3] <= 1.25) for w, v in D])}")
    print("bar letters: share of the base's nodes that the letter still has (median), fonts with at least 80 %, same width as the base within 2")
    for ch in WANT["bar"]:
        K = [(W(r), r["keep"][ch]) for r in rs if ch in r["keep"] and r["keep"][ch][0] is not None]
        print("  ", ch, len(K), round(med([(v[0], w) for w, v in K]), 2), pc([(w, v[0] >= 0.8) for w, v in K]), pc([(w, abs(v[1]) <= 2) for w, v in K]))
