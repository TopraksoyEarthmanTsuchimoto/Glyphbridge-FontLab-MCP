import sys, json
import os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
sys.dont_write_bytecode = True
import glyphbridge_mcp_server as S
d = json.load(open("fl_myriad.json"))
pairs = [[a, b] for a, b, _ in d["A"]] + [[a, b] for a, b, *_ in d["B"]]
assert len(pairs) <= 250, len(pairs)
res = S.read_kerning(pairs=pairs)
rows = res["results"]
json.dump(rows, open("fl_myriad_read.json", "w"))
want = [v for *_, v in d["A"]] + [q[2] for q in d["B"]]
err = [r for r in rows if "error" in r]
diff = [(p, w, r.get("value"), r.get("source")) for p, w, r in zip(pairs, want, rows) if "error" not in r and r["value"] != w]
print("font:", res.get("font"), "| read", len(rows), "| errors", len(err), "| differ from the file", len(diff))
nA = len(d["A"])
print("A differ:", sum(1 for x in diff if x[0] in pairs[:nA]), " A kerned<=-20:", sum(r.get("value", 0) <= -20 for r in rows[:nA]))
B = rows[nA:]
base = [q[3] for q in d["B"]]
same = sum(abs(r["value"] - v) <= 10 for r, v in zip(B, base))
print("B:", len(B), "carry base within 10:", same, "| zero:", sum(r["value"] == 0 and abs(v) > 10 for r, v in zip(B, base)))
for x in diff[:40]: print("  DIFF", x)
for p in (["T","idieresis"],["V","idieresis"],["W","idieresis"],["Y","idieresis"],["F","idieresis"],["T","agrave"],["A","Ycircumflex"],["T","o"],["A","V"],["L","T"],["V","A"],["Y","o"]):
    if p in pairs:
        r = rows[pairs.index(p)]; print(p, r.get("value"), r.get("source"))
from collections import Counter
print("sources:", Counter(r.get("source") for r in rows))
