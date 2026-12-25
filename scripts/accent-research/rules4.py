"""Fourth round: the rule as it would ship, when only the Western letters (U+00C0-00FF) are known. Eight processes, one per share of the fonts."""
import json, os, statistics as S, unicodedata as U
from collections import Counter
from concurrent.futures import ProcessPoolExecutor

HERE = os.path.dirname(os.path.abspath(__file__))
SPECIAL = {0x10F, 0x13D, 0x13E, 0x165, 0x123}                       # the caron beside the stem, the turned comma over g
ATTACHED = {0x327, 0x328, 0x31B, 0x326}
SETS = {"Polish": "ĆćŃńŚśŹźŻżĄąĘę", "Turkish": "ĞğİŞş", "Czech": "ČčĚěŇňŘřŠšŤŽžŮůĎďť", "Hungarian": "ŐőŰű", "Romanian": "ĂăŞşŢţ", "Baltic": "ĀāČčĒēĢģĪīĶķĻļŅņŠšŪūŽžĄąĘęĖėĮįŲų", "Croatian": "ČčĆćŠšŽž"}


def load():
    ns = {"__file__": os.path.join(HERE, "rules2.py")}
    src = open(os.path.join(HERE, "rules2.py"), encoding="utf-8").read()
    exec(compile(src[:src.index("one, west = {}, {}")], "rules2", "exec"), ns)
    return ns


def work(part):
    ns = load()
    data, two_way, by_font, err, mark = ns["data"], ns["two_way"], ns["ns"]["by_font"], ns["err"], ns["mark"]
    out = []
    for r, rows in data[part::8]:
        donors = [d for d in rows if d["cp"] < 0x100]
        if len(donors) < 10: continue
        res = []
        for x in rows:
            if not 0x100 <= x["cp"] < 0x180: continue
            m, how, p = mark(x["cp"]), None, None
            if x["cp"] in SPECIAL: how = "left out: special form"
            elif m in ATTACHED:
                if x["a"]: p, how = x["a"], "anchors, attached mark"
                else:
                    p = by_font(x, donors, "x_zone")
                    how = "own accents, attached mark" if p else "left out: attached mark, no basis"
            else:
                q = two_way(x, donors)
                if q and q[1] == "bm": p, how = q[0], "own accents, base and mark known"
                elif x["a"]: p, how = x["a"], "anchors"
                elif q: p, how = q[0], {"b-": "own accents, only the base known", "-m": "own accents, only the mark known"}.get(q[1], "own accents, neither known")
                else: how = "left out: no basis"
            up = chr(x["cp"]).isupper()
            sib = Counter(d["m"] for d in donors if mark(d["cp"]) == m and chr(d["cp"]).isupper() == up)
            res.append((x["cp"], m, how, err(p, x) if p else None, (sib.most_common(1)[0][0] == x["m"]) if sib else None))
        out.append((r["font"], bool(r["gpos"]), res))
    return out


def line(name, fonts):
    fonts = [f for f in fonts if f]
    if not fonts: return print(f"   {name:<40} -")
    e = [[x[3] for x in f if x[3]] for f in fonts]
    placed = 100 * S.mean(len(a) / len(f) for a, f in zip(e, fonts))
    e = [x for x in e if x]
    sh = lambda t: 100 * S.mean(sum(1 for a in x if max(a) <= t) / len(x) for x in e) if e else 0
    print(f"   {name:<40} fonts {len(fonts):>3} letters {sum(map(len, fonts)):>6} placed {placed:3.0f} % | within 10: {sh(10):3.0f} %  20: {sh(20):3.0f} %  40: {sh(40):3.0f} %")


if __name__ == "__main__":
    with ProcessPoolExecutor(8) as ex: fonts = [f for part in ex.map(work, range(8)) for f in part]
    print(len(fonts), "fonts; only U+00C0-00FF known, U+0100-017F predicted")
    line("everything", [f[2] for f in fonts])
    line("fonts with mark anchors", [f[2] for f in fonts if f[1]]); line("fonts without", [f[2] for f in fonts if not f[1]])
    print("By basis")
    for h in sorted({x[2] for f in fonts for x in f[2]}): line(h, [[x for x in f[2] if x[2] == h] for f in fonts])
    print("By accent")
    for m in sorted({x[1] for f in fonts for x in f[2]}): line(U.name(chr(m)).replace("COMBINING ", "").lower(), [[x for x in f[2] if x[1] == m] for f in fonts])
    print("By language (only the letters Unicode takes apart)")
    for n, s in SETS.items(): line(n, [[x for x in f[2] if chr(x[0]) in s] for f in fonts])
    pick = [[x[4] for x in f[2] if x[4] is not None] for f in fonts]
    pick = [p for p in pick if p]
    print("accent glyph taken from the same case, where the accent is used already: right in", round(100 * S.mean(sum(p) / len(p) for p in pick)), "% ;", sum(map(len, pick)), "letters")
