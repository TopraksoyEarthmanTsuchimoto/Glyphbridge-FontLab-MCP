"""Rules for the second accent of the 32 letters with a circumflex or breve and a tone above, against the designers' letters (stacks.json).
Each family is judged with numbers taken from the other families; each family counts once. Thousandths of the em."""
import json, os, statistics as S, unicodedata as U
from collections import defaultdict
HERE = os.path.dirname(os.path.abspath(__file__))
rs = [r for r in json.load(open(os.path.join(HERE, "stacks.json"))) if len(r["rows"]) >= 40]
cx, wh = (lambda b: (b[0] + b[2]) / 2), (lambda b: (b[2] - b[0], b[3] - b[1]))
rows = []
for r in rs:
    for x in r["rows"]:
        if x["k"] != "stack" or not 0x1EA4 <= x["cp"] <= 0x1EF1 or not all(x.get(k) for k in ("marks", "first", "alone")) or len(x["marks"]) != 2:
            continue
        d = lambda b, t: abs(wh(b)[0] - wh(t)[0]) + abs(wh(b)[1] - wh(t)[1])
        a, b = x["marks"]
        if d(a, x["first"]) + d(b, x["alone"]) > d(b, x["first"]) + d(a, x["alone"]):
            a, b = b, a
        rows.append({"fam": r["family"], "file": (r["file"], r["k"]), "cp": x["cp"], "cap": chr(x["cp"]).isupper(), "hat": ord(U.normalize("NFD", chr(x["cp"]))[1]),
                     "tone": x["outer"], "base": U.normalize("NFD", chr(x["cp"]))[0], "f0": x["first"], "t0": x["alone"], "f": a, "t": b})
fams = sorted({x["fam"] for x in rows})
print(len(rows), "letters,", len(fams), "families")


def fmed(q):                                       # median of the families' medians
    by = defaultdict(list)
    for fam, v in q:
        by[fam].append(v)
    return S.median(S.median(v) for v in by.values())


def learn(train, small):
    """per (hat, tone): size of the tone, and its place against the hat as it is in the letter with one accent."""
    out = {}
    for key in {(x["hat"], x["tone"]) for x in rows}:
        q = [x for x in train if (x["hat"], x["tone"]) == key]
        out[key] = [fmed([(x["fam"], wh(x["t"])[i] / wh(x["t0"])[i]) for x in q]) if small else 1.0 for i in (0, 1)] + [
            fmed([(x["fam"], cx(x["t"]) - cx(x["f"])) for x in q]),
            fmed([(x["fam"], x["t"][0] - x["f"][2]) for x in q]), fmed([(x["fam"], x["t"][2] - x["f"][0]) for x in q]),
            fmed([(x["fam"], x["t"][1] - x["f"][3]) for x in q])]
    return out


def guess(x, know, how):
    w, h = (v * k for v, k in zip(wh(x["t0"]), know[:2]))
    c = cx(x["f0"]) + know[2]
    if how == "edge" and x["hat"] == 0x302 and x["tone"] in (0x301, 0x309):
        c = x["f0"][2] + know[3] + w / 2
    if how == "edge" and x["hat"] == 0x302 and x["tone"] == 0x300:
        c = x["f0"][0] + know[4] - w / 2
    if how == "centered":
        c = cx(x["f0"])
    y = x["f0"][3] + (know[5] if how != "centered" else 25)
    return [c - w / 2, y, c + w / 2, y + h]


def show(name, q):
    by = defaultdict(list)
    for fam, v in q:
        by[fam].append(v)
    p = lambda lim: 100 * S.mean(S.mean(a <= lim for a in v) for v in by.values())
    print(f"{name:66s} {len(q):5d} letters {len(by):3d} fam | within 20 {p(20):3.0f}% 40 {p(40):3.0f}% 60 {p(60):3.0f}% 100 {p(100):3.0f}% | median {S.median(S.median(v) for v in by.values()):4.0f}")


if __name__ == "__main__":
    off = lambda g, t: max(abs(cx(g) - cx(t)), abs((g[1] + g[3]) - (t[1] + t[3])) / 2)
    for small in (True, False):
        know = {f: learn([x for x in rows if x["fam"] != f], small) for f in fams}
        for how in ("edge", "center", "centered"):
            e = [(x["fam"], x, off(guess(x, know[x["fam"]][(x["hat"], x["tone"])], how), x["t"])) for x in rows]
            show(f"{'smaller tone' if small else 'tone as it is'}, {how}", [(f, v) for f, _x, v in e])
            if how == "edge":
                for hat in (0x302, 0x306):
                    for tone in (0x301, 0x300, 0x309, 0x303):
                        show(f"    {U.name(chr(hat))[10:]} + {U.name(chr(tone))[10:]}", [(f, v) for f, x, v in e if (x["hat"], x["tone"]) == (hat, tone)])
                for cap in (False, True):
                    show(f"    {'capitals' if cap else 'small letters'}", [(f, v) for f, x, v in e if x["cap"] == cap])
    # the same font shows the pair on another letter
    by = defaultdict(list)
    for x in rows:
        by[(x["file"], x["hat"], x["tone"], x["cap"])].append(x)
    q, size = [], []
    for g in by.values():
        for x in g:
            for d in [d for d in g if d is not x][:1]:
                m = [d["t"][i] - (cx(d["f0"]) if i % 2 == 0 else d["f0"][1]) + (cx(x["f0"]) if i % 2 == 0 else x["f0"][1]) for i in range(4)]
                q.append((x["fam"], off(m, x["t"])))
    show("the font shows the same pair on another letter of the case", q)
    q = []
    for (file, hat, tone, cap), g in by.items():
        if cap:
            for x in g:
                d = next(iter(by.get((file, hat, tone, False), [])), None)
                if d:
                    m = [d["t"][i] - (cx(d["f0"]) if i % 2 == 0 else d["f0"][1]) + (cx(x["f0"]) if i % 2 == 0 else x["f0"][1]) for i in range(4)]
                    q.append((x["fam"], off(m, x["t"])))
    show("a capital from the small letter with the same pair", q)
    print("numbers from all families (size w, h | center | left edge to the hat's right | right edge to its left | bottom to its top)")
    for k, v in sorted(learn(rows, True).items()):
        print("  ", U.name(chr(k[0]))[10:], "+", U.name(chr(k[1]))[10:], [round(a, 2) for a in v[:2]], [round(a) for a in v[2:]])
    side = defaultdict(list)
    for x in rows:
        if x["hat"] == 0x302 and x["tone"] == 0x300:
            side[x["fam"]].append(cx(x["t"]) - cx(x["f"]))
    s = [S.median(v) for v in side.values()]
    print("grave beside the circumflex: left", sum(v < -60 for v in s), "| over it", sum(-60 <= v <= 60 for v in s), "| right", sum(v > 60 for v in s), "of", len(s), "families")
