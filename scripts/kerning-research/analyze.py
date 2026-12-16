import sys, os, statistics as st, json, collections
sys.path.insert(0, os.path.dirname(__file__))
from kern_lib import *
D = r"C:\Windows\Fonts"
FONTS = ["MinionPro-Regular.otf", "AGaramondPro-Regular.otf", "ACaslonPro-Regular.otf", "ChaparralPro-Regular.otf", "NotoSerif-Regular.ttf",
         "MyriadPro-Regular.otf", "calibri.ttf", "NotoSans-Regular.ttf", "Rubik-Regular.ttf", "verdana.ttf"]
data = {}
for n in FONTS:
    f = load(os.path.join(D, n))
    flat, _, _ = pairs(f)
    lp = letter_pairs(f, flat)
    upm = f["head"].unitsPerEm
    data[n] = {k: v * 1000.0 / upm for k, v in lp.items()}
json.dump({n: {a + b: v for (a, b), v in d.items()} for n, d in data.items()}, open("pairs10.json", "w"))

def cat(a, b):
    return ("U" if a.isupper() else "L") + ("U" if b.isupper() else "L")

print("per font: kerned letter pairs by category, median value")
for n, d in data.items():
    c = collections.defaultdict(list)
    for (a, b), v in d.items():
        if v:
            c[cat(a, b)].append(v)
    print(f"{n[:18]:18}", {k: (len(v), round(st.median(v))) for k, v in sorted(c.items())})

allp = collections.defaultdict(list)
for n, d in data.items():
    for k, v in d.items():
        if v:
            allp[k].append(v)
print("\npairs kerned in >=8 fonts (count, median, min, max):")
rows = [(k, len(v), st.median(v), min(v), max(v)) for k, v in allp.items() if len(v) >= 8]
rows.sort(key=lambda r: r[2])
print(len(rows), "pairs")
for r in rows[:40]:
    print(f"{r[0][0]}{r[0][1]} n={r[1]} med={r[2]:.0f} [{r[3]:.0f},{r[4]:.0f}]")
print("...positive medians:", [(r[0][0] + r[0][1], round(r[2])) for r in rows if r[2] > 0][:15])

print("\nagreement of sign across fonts for pairs in >=8 fonts:", sum(1 for k, v in allp.items() if len(v) >= 8 and (all(x < 0 for x in v) or all(x > 0 for x in v))), "of", len(rows))

print("\nmirror symmetry (|AV-VA| <= 30% of larger), per font, pairs kerned both ways")
for n, d in data.items():
    both = [(k, d[k], d[(k[1], k[0])]) for k in d if (k[1], k[0]) in d and k < (k[1], k[0]) and d[k] and d[(k[1], k[0])]]
    ok = sum(1 for k, x, y in both if abs(x - y) <= 0.3 * max(abs(x), abs(y)))
    print(f"{n[:18]:18} both-way={len(both):4} close={ok}")

# coverage of font-specific
print("\nkerned pair counts per font:", {n[:10]: sum(1 for v in d.values() if v) for n, d in data.items()})
# agreement between fonts on pairs: rank correlation of values for shared pairs
import itertools
def corr(x, y):
    mx, my = st.mean(x), st.mean(y)
    num = sum((a - mx) * (b - my) for a, b in zip(x, y)); den = (sum((a - mx) ** 2 for a in x) * sum((b - my) ** 2 for b in y)) ** .5
    return num / den if den else 0
print("\npairwise Pearson on pairs kerned in both (selected):")
names = list(data)
for a, b in [(0, 1), (0, 3), (0, 5), (5, 6), (5, 7), (7, 9), (4, 7), (0, 4)]:
    sh = [k for k in data[names[a]] if data[names[a]][k] and data[names[b]].get(k)]
    print(names[a][:10], names[b][:10], len(sh), round(corr([data[names[a]][k] for k in sh], [data[names[b]][k] for k in sh]), 2))
