"""Second round: base and mark each contribute to the sideways position. Same data and scores as rules.py."""
import os, re, statistics as S, unicodedata as U

HERE = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(HERE, "rules.py"), encoding="utf-8").read()
ns = {"__file__": os.path.join(HERE, "rules.py")}
exec(compile(src[:src.index("data = []")], "rules", "exec"), ns)
rs, feats, table, mark, med = ns["rs"], ns["feats"], ns["table"], ns["mark"], ns["med"]
CUSTOM = {0x10F, 0x13D, 0x13E, 0x165, 0x123} | {c for c in range(0xC0, 0x1F00) if len(U.normalize("NFD", chr(c))) == 2 and ord(U.normalize("NFD", chr(c))[1]) in (0x327, 0x328, 0x31B, 0x326)}


def center(x): return (x["bb"][0] + x["bb"][2]) / 2


def two_way(target, donors, want="both"):
    """dx, dy and what they rest on: base ("b") and mark ("m") each known or not."""
    f = target["f"]
    side = [d for d in donors if d["f"]["below"] == f["below"] and d["cp"] not in CUSTOM]
    if not side: return None
    mc = lambda d: (d["mb"][0] + d["mb"][2]) / 2 + d["o"][0]
    raw = {}
    for d in side: raw.setdefault(d["m"], []).append(mc(d) - center(d))
    mdev = {m: med(v) for m, v in raw.items()}
    bdev = {}
    for d in side: bdev.setdefault(d["b"], []).append(mc(d) - center(d) - mdev[d["m"]])
    bdev = {b: med(v) for b, v in bdev.items()}
    again = {}
    for d in side: again.setdefault(d["m"], []).append(mc(d) - center(d) - bdev[d["b"]])
    mdev = {m: med(v) for m, v in again.items()}
    kb, km = target["b"] in bdev, target["m"] in mdev
    x = center(target) + (bdev[target["b"]] if kb else 0) + (mdev[target["m"]] if km else med(mdev.values())) - (target["mb"][0] + target["mb"][2]) / 2
    edge = "low" if f["below"] else "top"
    same = [d for d in side if d["m"] == target["m"]]
    pool = same or side
    near = sorted(pool, key=lambda d: abs(d["f"][edge] - f[edge]))[:5]
    if same and abs(near[0]["f"][edge] - f[edge]) <= 25: y = med(d["f"]["dy"] for d in near if abs(d["f"][edge] - f[edge]) <= 25)
    else:
        g = med(d["f"]["gap"] for d in near)
        y = (target["bb"][1] - g - target["mb"][3]) if f["below"] else (target["bb"][3] + g - target["mb"][1])
    return (x, y), ("b" if kb else "-") + ("m" if km else "-")


data = []
for r in rs:
    rows = [dict(x, f=feats(x)) for x in r["rows"] if "o" in x and (x["cp"] < 0x180 or 0x1E00 <= x["cp"])]
    if len(rows) >= 20: data.append((r, rows))
err = lambda p, x: (abs(p[0] - x["o"][0]), abs(p[1] - x["o"][1]))
plain = lambda rows: [x for x in rows if x["cp"] not in CUSTOM]
one, west = {}, {}
for r, rows in data:
    got = {}
    for x in plain(rows):
        p = two_way(x, [d for d in rows if d is not x])
        if p: got.setdefault(p[1], []).append(err(p[0], x)); got.setdefault("all", []).append(err(p[0], x))
    for k in ("all", "bm", "-m", "b-", "--"): one.setdefault("two-way, " + k, []).append(got.get(k))
    donors, got = [d for d in rows if d["cp"] < 0x100], {}
    if len(donors) >= 10:
        for x in plain(rows):
            if 0x100 <= x["cp"] < 0x180:
                p = two_way(x, donors)
                if p: got.setdefault(p[1], []).append(err(p[0], x)); got.setdefault("all", []).append(err(p[0], x))
        for k in ("all", "bm", "-m", "b-", "--"): west.setdefault("two-way, " + k, []).append(got.get(k))
an = [[err(x["a"], x) for x in plain(rows) if x["a"]] for _, rows in data]
one["anchors, same letters"] = an
west["anchors"] = [[err(x["a"], x) for x in plain(rows) if x["a"] and 0x100 <= x["cp"] < 0x180] for _, rows in data]
print("b: this base carries other accents; m: this accent stands on other bases; custom letters left out")
table("B2. One letter hidden", one)
table("C2. Only U+00C0-00FF known, U+0100-017F predicted", west)
cu = [[err(p[0], x) for x in rows if x["cp"] in CUSTOM for p in [two_way(x, [d for d in rows if d is not x])] if p] for _, rows in data]
table("F. The custom letters by the same rule", {"custom": cu, "anchors": [[err(x["a"], x) for x in rows if x["a"] and x["cp"] in CUSTOM] for _, rows in data]})
big = {}
for _, rows in data:
    for x in plain(rows):
        p = two_way(x, [d for d in rows if d is not x])
        if p and max(err(p[0], x)) > 40: big[x["cp"]] = big.get(x["cp"], 0) + 1
print("letters most often more than 40 off:", " ".join(f"{chr(c)}{n}" for c, n in sorted(big.items(), key=lambda t: -t[1])[:40]).encode("ascii", "backslashreplace").decode())
self_same = [S.mean(1 for _ in rows) for _, rows in data]
par = lambda n: re.sub(r"[-_ ]?(bold|italic|regular|light|semi|black|medium|thin|extra|bd|bi|it|b|i|z|l|sl|bl|li|sb|r)+$", "", n.lower().rsplit(".", 1)[0])
print("file names reduced to families:", len({par(r["font"]) for r, _ in data}))
