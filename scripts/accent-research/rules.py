"""What each placement rule would have done for accents the designers placed (scan.json). Errors in thousandths of the em, each font counting once."""
import json, os, statistics as S, sys, unicodedata as U

HERE = os.path.dirname(os.path.abspath(__file__))
rs = [r for r in json.load(open(os.path.join(HERE, "scan.json"))) if "rows" in r]
BELOW = {0x323, 0x324, 0x325, 0x326, 0x327, 0x328, 0x32D, 0x32E, 0x330, 0x331}
med = S.median


def mark(cp): return ord(U.normalize("NFD", chr(cp))[1])
def feats(r):
    bb, mb, (ox, oy) = r["bb"], r["mb"], r["o"]
    mc = (mb[0] + mb[2]) / 2 + ox
    low = mark(r["cp"]) in BELOW
    return {"x_box": mc - (bb[0] + bb[2]) / 2, "x_zone": mc - (bb[5] if low else bb[4]), "x_adv": mc - bb[6] / 2, "dy": oy, "top": bb[3], "low": bb[1],
            "gap": (bb[1] - (mb[3] + oy)) if low else ((mb[1] + oy) - bb[3]), "below": low}


def by_font(target, donors, xkey):
    """(dx, dy) for the target from donors with the same mark glyph; None without one."""
    f, same = target["f"], [d for d in donors if d["m"] == target["m"]]
    if not same: return None
    edge = "low" if f["below"] else "top"
    near = sorted(same, key=lambda d: abs(d["f"][edge] - f[edge]))[:5]
    bb, mb = target["bb"], target["mb"]
    c = {"x_box": (bb[0] + bb[2]) / 2, "x_zone": bb[5] if f["below"] else bb[4], "x_adv": bb[6] / 2}[xkey]
    x = c + med(d["f"][xkey] for d in near) - (mb[0] + mb[2]) / 2
    close = [d for d in near if abs(d["f"][edge] - f[edge]) <= 25]
    if close: y = med(d["f"]["dy"] for d in close)
    else:
        g = med(d["f"]["gap"] for d in near)
        y = (bb[1] - g - mb[3]) if f["below"] else (bb[3] + g - mb[1])
    return x, y


def by_other_marks(target, donors, xkey):
    """No donor with this mark: the gap and centering of the font's other marks on the same side."""
    f = target["f"]
    same = [d for d in donors if d["f"]["below"] == f["below"]]
    if not same: return None
    near = sorted(same, key=lambda d: abs(d["f"]["top"] - f["top"]))[:8]
    bb, mb = target["bb"], target["mb"]
    c = {"x_box": (bb[0] + bb[2]) / 2, "x_zone": bb[5] if f["below"] else bb[4], "x_adv": bb[6] / 2}[xkey]
    x = c + med(d["f"][xkey] for d in near) - (mb[0] + mb[2]) / 2
    g = med(d["f"]["gap"] for d in near)
    return x, (bb[1] - g - mb[3]) if f["below"] else (bb[3] + g - mb[1])


def centered(target, donors, xkey):
    f, bb, mb = target["f"], target["bb"], target["mb"]
    return (bb[0] + bb[2]) / 2 - (mb[0] + mb[2]) / 2, (bb[1] - 60 - mb[3]) if f["below"] else (bb[3] + 60 - mb[1])


def table(title, per):
    print(title)
    for k, fonts in per.items():
        fonts = [e for e in fonts if e]
        if not fonts: print(f"   {k:<34} -"); continue
        n = sum(len(e) for e in fonts)
        share = lambda t, ax: 100 * S.mean(sum(1 for x in e if (max(x) if ax is None else x[ax]) <= t) / len(e) for e in fonts)
        print(f"   {k:<34} fonts {len(fonts):>3} letters {n:>6} | x median {med(med(x[0] for x in e) for e in fonts):5.1f}  y {med(med(x[1] for x in e) for e in fonts):5.1f} | within 5: {share(5, None):3.0f} %  10: {share(10, None):3.0f} %  20: {share(20, None):3.0f} %  40: {share(40, None):3.0f} % | x alone within 10: {share(10, 0):3.0f} %")


data = []
for r in rs:
    rows = [dict(x, f=feats(x)) for x in r["rows"] if "o" in x and (x["cp"] < 0x180 or 0x1E00 <= x["cp"])]
    if len(rows) >= 20: data.append((r, rows))
print(len(data), "fonts with at least 20 accented letters;", sum(1 for r, _ in data if r["gpos"]), "with mark anchors")
err = lambda p, x: (abs(p[0] - x["o"][0]), abs(p[1] - x["o"][1]))
print("width equals the base's:", round(100 * S.mean(sum(x["w"] for x in rows) / len(rows) for _, rows in data), 1), "% of letters a font")
an = [[err(x["a"], x) for x in rows if x["a"]] for r, rows in data]
print("letters with an anchor pair:", round(100 * S.mean(sum(1 for x in rows if x["a"]) / len(rows) for r, rows in data if r["gpos"]), 1), "% in fonts with anchors")
table("A. Anchors", {"all": an, "mark glyph itself": [[err(x["a"], x) for x in rows if x["how"] == "same"] for _, rows in data]})
half = {}
for key in ("x_box", "x_zone", "x_adv"):
    half["same mark elsewhere, " + key] = [[err(p, x) for x in rows for p in [by_font(x, [d for d in rows if d is not x], key)] if p] for _, rows in data]
half["centered, gap 60"] = [[err(centered(x, None, None), x) for x in rows] for _, rows in data]
table("B. One letter hidden, every other accent of the font known", half)
real = {}
for key in ("x_box", "x_zone"):
    a, b = [], []
    for _, rows in data:
        donors, targets = [d for d in rows if d["cp"] < 0x100], [x for x in rows if 0x100 <= x["cp"] < 0x180]
        if len(donors) < 10: continue
        a.append([err(p, x) for x in targets for p in [by_font(x, donors, key)] if p])
        b.append([err(p, x) for x in targets if by_font(x, donors, key) is None for p in [by_other_marks(x, donors, key)] if p])
    real["mark known from Latin-1, " + key], real["mark new, other marks, " + key] = a, b
real["anchors, the same letters"] = [[err(x["a"], x) for x in rows if x["a"] and 0x100 <= x["cp"] < 0x180] for _, rows in data]
table("C. Only the Western letters known (U+00C0-00FF); U+0100-017F predicted", real)
it = {}
for lab, cond in (("upright", lambda r: not r["italic"]), ("italic", lambda r: bool(r["italic"]))):
    it[lab + ", same mark, x_zone"] = [[err(p, x) for x in rows for p in [by_font(x, [d for d in rows if d is not x], "x_zone")] if p] for r, rows in data if cond(r)]
    it[lab + ", anchors"] = [[err(x["a"], x) for x in rows if x["a"]] for r, rows in data if cond(r)]
table("D. Upright and italic", it)
pm = {}
for m in (0x300, 0x301, 0x302, 0x303, 0x304, 0x306, 0x307, 0x308, 0x30A, 0x30B, 0x30C, 0x326, 0x327, 0x328, 0x323):
    pm[U.name(chr(m)).replace("COMBINING ", "").lower()] = [[err(p, x) for x in rows if mark(x["cp"]) == m for p in [by_font(x, [d for d in rows if d is not x], "x_zone")] if p] for _, rows in data]
table("E. By mark, one letter hidden, x_zone", pm)
