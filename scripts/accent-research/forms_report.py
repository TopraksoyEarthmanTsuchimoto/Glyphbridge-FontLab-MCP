"""Reads forms.json (forms.py) and prints how the special letters are made. Each family counts once: its fonts share one vote."""
import json, os, statistics as S
from collections import Counter, defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
rs = [r for r in json.load(open(os.path.join(HERE, "forms.json"))) if "letters" in r and r["letters"]]
fam = Counter(r["family"] for r in rs)
W = lambda r: 1.0 / fam[r["family"]]
print(len(rs), "fonts,", len(fam), "families")


def share(rows):
    """rows of (weight, truth) -> percent"""
    t = sum(w for w, _ in rows)
    return f"{100 * sum(w for w, v in rows if v) / t:3.0f} %" if t else "  -  "


print("\nletter  fonts  made of parts | base outline kept whole | what the added piece is (share of those)")
for kind in ("beside", "turned", "comma", "cedilla", "ogonek", "bar"):
    for ch in dict.fromkeys(c for r in rs for c, v in r["letters"].items() if v["kind"] == kind):
        L = [(r, r["letters"][ch]) for r in rs if ch in r["letters"]]
        K = [(r, v) for r, v in L if "piece" in v]
        shapes = defaultdict(float)
        for r, v in K:
            shapes["/".join(sorted(f"{n} {h}" if h != "same" else n for n, h in v["kin"].items() if n not in ("U+0326", "U+0327", "U+0328", "U+0312", "U+0315", "U+0313", "U+02BC", "U+02BB"))[:2]) or "(own shape)"] += W(r)
        tot = sum(shapes.values()) or 1
        print(f"{ch}  {len(L):4d}  {share([(W(r), v['made'] == 'parts') for r, v in L])} | {share([(W(r), 'piece' in v) for r, v in L])} | " + ", ".join(f"{n} {100 * s / tot:.0f}%" for n, s in sorted(shapes.items(), key=lambda z: -z[1])[:5]))

print("\nDcroat drawn as Eth:", share([(W(r), r["Dcroat is Eth"]) for r in rs if r["Dcroat is Eth"] is not None]))
print("dotless i = i without its dot:", share([(W(r), r["dotless is i without its dot"]) for r in rs if "dotless is i without its dot" in r]))
for p in ("Ŀ", "ŀ", "ŉ", "Ĳ", "ĳ"):
    q = [(W(r), r["pair " + p]) for r in rs if "pair " + p in r]
    print("letter pair", p, len(q), share(q))
print("fonts that have:", {n: share([(W(r), n in r["has"]) for r in rs]) for n in ("quoteright", "quoteleft", "comma", "ogonek", "cedilla", "caron", "U+0315", "U+0312", "U+0326")})


def med(rows):
    """weighted median"""
    rows = sorted(rows)
    t, s = sum(w for _, w in rows), 0
    for v, w in rows:
        s += w
        if s >= t / 2:
            return v


def within(rows, c):
    e = [(w, abs(v - c)) for v, w in rows]
    return " ".join(share([(w, x <= k) for w, x in e]) for k in (10, 20, 40))


print("\nPLACE. value = median; then share within 10, 20, 40 of it")
up = [r for r in rs if abs(r["italic"]) < 0.5]
for ch in "ďľĽť":
    rows = [(r, r["letters"][ch]) for r in up if "gap" in r["letters"].get(ch, {}) and r["letters"][ch]["gap"] is not None]
    gap = [(v["gap"], W(r)) for r, v in rows]
    top = [(v["piece"][3] - v["base"][3], W(r)) for r, v in rows]
    wide = [(v["wider"], W(r)) for r, v in rows]
    past = [(v["piece"][2] - v["shift"] - v["adv"], W(r)) for r, v in rows]
    print(ch, len(rows), "gap to stem", round(med(gap)), within(gap, med(gap)), "| top above base top", round(med(top)), within(top, med(top)), "| wider by", round(med(wide)), "| piece's right edge past base width", round(med(past)))
print("same gap for d, l, t in one font (l against d, t against d):")
for a, b in ("dl", "dt", "lL"):
    m = {"d": "ď", "l": "ľ", "t": "ť", "L": "Ľ"}
    rows = [(r["letters"][m[b]]["gap"] - r["letters"][m[a]]["gap"], W(r)) for r in up if all("gap" in r["letters"].get(m[x], {}) and r["letters"][m[x]]["gap"] is not None for x in (a, b))]
    print("  ", b, "less", a, len(rows), within(rows, 0))
for ch in "ĄąĘęĮįŲų":
    rows = [(r, r["letters"][ch]) for r in up if r["letters"].get(ch, {}).get("foot") and None not in r["letters"][ch]["foot"]]
    if not rows:
        continue
    mk = lambda v: (v["piece"][0], v["piece"][2])
    right = [(v["piece"][2] - v["shift"] - v["foot"][1], W(r)) for r, v in rows]
    mid = [((v["piece"][0] + v["piece"][2]) / 2 - v["shift"] - (v["foot"][0] + v["foot"][1]) / 2, W(r)) for r, v in rows]
    print(ch, len(rows), "right edge against foot's right edge", round(med(right)), within(right, med(right)), "| center against foot's center", round(med(mid)), within(mid, med(mid)))
for ch in "ÇçŞşŢţĢĶķĻļŅņŖŗȘșȚț":
    rows = [(r, r["letters"][ch]) for r in up if r["letters"].get(ch, {}).get("foot") and None not in r["letters"][ch]["foot"]]
    if not rows:
        continue
    mid = [((v["piece"][0] + v["piece"][2]) / 2 - v["shift"] - (v["base"][0] + v["base"][2]) / 2, W(r)) for r, v in rows]
    top = [(v["piece"][3], W(r)) for r, v in rows]
    print(ch, len(rows), "center against base's center", round(med(mid)), within(mid, med(mid)), "| top of the piece", round(med(top)), within(top, med(top)))
