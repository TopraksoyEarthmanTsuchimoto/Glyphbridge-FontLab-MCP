"""Fifth round: sideways only. FontLab's placement without anchors (accent centered on half the advance width, live 4251-4255) against the font's own accents."""
import os, statistics as S
HERE = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(HERE, "rules2.py"), encoding="utf-8").read()
ns = {"__file__": os.path.join(HERE, "rules2.py")}
exec(compile(src[:src.index("one, west = {}, {}")], "rules2", "exec"), ns)
got = {"FontLab without anchors": [], "own accents": [], "anchors": []}
for r, rows in ns["data"]:
    donors, a, b, c = [d for d in rows if d["cp"] < 0x100], [], [], []
    if len(donors) < 10: continue
    for x in ns["plain"](rows):
        if not 0x100 <= x["cp"] < 0x180 or x["f"]["below"]: continue
        a.append(abs(x["bb"][6] / 2 - (x["mb"][0] + x["mb"][2]) / 2 - x["o"][0]))
        p = ns["two_way"](x, donors)
        if p: b.append(abs(p[0][0] - x["o"][0]))
        if x["a"]: c.append(abs(x["a"][0] - x["o"][0]))
    for k, v in zip(got, (a, b, c)):
        if v: got[k].append(v)
for k, f in got.items():
    print(f"{k:26s} fonts {len(f):3d} | sideways within 10: {100*S.mean(sum(1 for v in e if v <= 10)/len(e) for e in f):3.0f} %  20: {100*S.mean(sum(1 for v in e if v <= 20)/len(e) for e in f):3.0f} %  40: {100*S.mean(sum(1 for v in e if v <= 40)/len(e) for e in f):3.0f} %")
