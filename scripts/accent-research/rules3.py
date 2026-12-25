"""Third round: the font's own accents against anchors on the same letters, and whether agreement tells the safe ones."""
import os, statistics as S

HERE = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(HERE, "rules2.py"), encoding="utf-8").read()
ns = {"__file__": os.path.join(HERE, "rules2.py")}
exec(compile(src[:src.index("one, west = {}, {}")], "rules2", "exec"), ns)
data, two_way, err, plain, table = ns["data"], ns["two_way"], ns["err"], ns["plain"], ns["table"]
t = {k: [] for k in ("own accents (bm)", "anchors", "own, both agree within 10", "own, they differ by more than 10", "anchors, they differ by more than 10", "own accents, -m b- --", "anchors there")}
w = {k: [] for k in t}
spread = {"donors agree within 10": [], "donors spread more": []}
for r, rows in data:
    for out, pick, targets in ((t, lambda x: [d for d in rows if d is not x], plain(rows)),
                               (w, lambda x: [d for d in rows if d["cp"] < 0x100], [x for x in plain(rows) if 0x100 <= x["cp"] < 0x180])):
        got = {k: [] for k in t}
        for x in targets:
            donors = pick(x)
            p = two_way(x, donors) if donors else None
            if not p or not x["a"]: continue
            (q, how), e, a = p, err(p[0], x), err(x["a"], x)
            if how == "bm":
                got["own accents (bm)"].append(e); got["anchors"].append(a)
                if max(abs(q[0] - x["a"][0]), abs(q[1] - x["a"][1])) <= 10: got["own, both agree within 10"].append(e)
                else: got["own, they differ by more than 10"].append(e); got["anchors, they differ by more than 10"].append(a)
            else: got["own accents, -m b- --"].append(e); got["anchors there"].append(a)
        for k in t: out[k].append(got[k])
    good, bad = [], []
    for x in plain(rows):
        near = [d for d in rows if d is not x and d["m"] == x["m"] and d["cp"] not in ns["CUSTOM"]]
        p = two_way(x, [d for d in rows if d is not x])
        if not p or p[1] != "bm" or len(near) < 3: continue
        dev = []                      # how well the same rule finds this accent on the other letters
        for d in sorted(near, key=lambda d: abs(d["f"]["top"] - x["f"]["top"]))[:3]:
            z = two_way(d, [k for k in rows if k is not d and k is not x])
            if z: dev.append(max(err(z[0], d)))
        (good if dev and S.median(dev) <= 10 else bad).append(err(p[0], x))
    spread["donors agree within 10"].append(good); spread["donors spread more"].append(bad)
table("G. Letters with an anchor pair, one hidden", t)
table("H. The same, only U+00C0-00FF known", w)
table("I. Can the font test itself? The rule tried first on three letters that exist", spread)
