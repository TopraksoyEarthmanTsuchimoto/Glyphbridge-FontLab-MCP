import json, collections
rows = json.load(open("fl_myriad_read.json"))
d = json.load(open("fl_myriad.json"))
nA = len(d["A"])
print("keys of a class row:", sorted(rows[0].keys()))
base = {(a, b): r for (a, b, _), r in zip(d["A"], rows[:nA])}
def cls(r):
    return tuple(sorted((k, str(v)) for k, v in r.items() if "class" in k and k != "source"))
# match each accented row to its base pair (same value in file and one glyph shared)
def strip(n):
    for s in ("acute", "grave", "circumflex", "dieresis"):
        if n.endswith(s) and len(n) > len(s): return n[:-len(s)]
    return n
out = collections.Counter(); ex = []
for (a, b, w, v), r in zip(d["B"], rows[nA:]):
    br = base.get((strip(a), strip(b)))
    if br is None: out["no base row"] += 1; continue
    if r["source"] == "none": out["not in any class entry (value 0)"] += 1; continue
    if r["source"] == "class : class" and cls(r) == cls(br): out["same class entry as base"] += 1
    elif r["source"] == "class : class": out["class entry, other classes"] += 1; ex.append((a, b, r["value"], cls(r), br["value"], cls(br)))
    else: out["exception: " + r["source"]] += 1; ex.append((a, b, r["value"], r["source"], br["value"]))
print(out)
print("sample class info:", cls(rows[0]))
for x in ex[:25]: print(" ", x)
