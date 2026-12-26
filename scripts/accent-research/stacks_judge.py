"""The server's own planning of letters with two accents, on real fonts that lost some letters, against the designers' letters (stacks.json, fonts/*.json).
Runs with the repository's venv. A number after the command takes every n-th font."""
import glob, json, os, sys, unicodedata as U
from collections import Counter, defaultdict
from concurrent.futures import ProcessPoolExecutor
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [HERE, os.path.join(HERE, "..", "..")]
from judge import WEST, fake
from stacks import TWO, kind
VIET = [c for c in TWO if 0x1EA4 <= c <= 0x1EF1]
EXT = lambda u: WEST(u) or 0x100 <= u < 0x180
SETS = {"small two-accent letters there": lambda u: u not in TWO or chr(u).islower(), "one-accent letters all there": lambda u: u not in TWO, "and the two-accent letters on a": lambda u: u not in TWO or U.normalize("NFD", chr(u))[0] in "aA",
        "U+0000-017F only": EXT, "U+0000-00FF only": WEST}
cx, wh = (lambda b: (b[0] + b[2]) / 2), (lambda b: (b[2] - b[0], b[3] - b[1]))


def truth(x):
    """The box of the outer mark in the designer's letter."""
    if x["k"] == "horn":
        return x.get("second")
    if not all(x.get(k) for k in ("marks", "first", "alone")):
        return x.get("second")
    if len(x["marks"]) != 2:
        return x.get("second")
    d = lambda b, t: abs(wh(b)[0] - wh(t)[0]) + abs(wh(b)[1] - wh(t)[1])
    a, b = x["marks"]
    if x["k"] == "below":
        return min((a, b), key=lambda m: m[1])
    return b if d(a, x["first"]) + d(b, x["alone"]) <= d(b, x["first"]) + d(a, x["alone"]) else a


def without(rec, keep):
    parts, coded = {n: [p[1] for p in ps if p[1]] for n, (ps, _c) in rec["drawn"].items()}, set()
    names, todo = set(), [r[0] for r in rec["table"] if any(keep(u) for u in r[1])]
    while todo:
        n = todo.pop()
        if n not in names:
            names.add(n)
            todo += parts[n]
    return dict(rec, table=[[n, [u for u in us if keep(u)], *rest] for n, us, *rest in rec["table"] if n in names])


def work(job):
    import glyphbridge_mcp_server as srv
    path, row = job
    rec, out = json.load(open(path)), []
    real = {x["cp"]: x for x in row["rows"]}
    try:
        for name, keep in SETS.items():
            cut = without(rec, keep)
            ask = [c for c in TWO if c in real and not any(c in r[1] for r in cut["table"])]
            for part in (ask[:100], ask[100:]):
                fake(srv, cut, None)
                font = srv._ba_read([chr(c) for c in part])
                for c in part:
                    p = srv._ba_plan(font, chr(c))
                    e = None
                    if p["state"] in ("ready", "draft"):
                        p = srv._ba_finish(font, p, None)
                        b = [v / font.em for v in srv._ba_box([k for n, x, y in p["borrowed"] for k in srv._ba_moved(font.shape(n), x, y)])]
                        t = truth(real[c])
                        if p.get("whole") and real[c].get("marks"):      # both accents came from another letter: judged together
                            m = real[c]["marks"]
                            t = [min(v[0] for v in m), min(v[1] for v in m), max(v[2] for v in m), max(v[3] for v in m)]
                            own = {n for b0 in srv._ba_bases(font, U.normalize("NFD", chr(c))[0], True) + font.coded(ord(U.normalize("NFD", chr(c))[0])) for n, _x, _y in font.leaves(b0) or []}
                            b = [v / font.em for v in srv._ba_box([k for n, x, y in p["leaves"] + p["borrowed"] if n not in own for k in srv._ba_moved(font.shape(n), x, y)])]
                        if t:
                            e = max(abs(cx(b) - cx(t)), abs(b[1] + b[3] - t[1] - t[3]) / 2)
                    out.append((name, c, p["state"], (p.get("basis") or p.get("why") or "needs " + p["needs"]["name"]).split(" (")[0], e, bool(p.get("look"))))
        return row["family"], row["file"], out
    except Exception:
        import traceback
        return row["family"], row["file"], "ERROR " + traceback.format_exc()[-900:]


if __name__ == "__main__":
    rows = [r for r in json.load(open(os.path.join(HERE, "stacks.json"))) if len(r["rows"]) >= 40][::int(sys.argv[1]) if len(sys.argv) > 1 else 1]
    with ProcessPoolExecutor(8) as ex:
        rs = list(ex.map(work, [(os.path.join(HERE, "fonts", f"{r['file']}.{r['k']}.json"), r) for r in rows], chunksize=2))
    bad = [r for r in rs if isinstance(r[2], str)]
    print(len(rs), "fonts,", len(bad), "errors", *[b[1] + b[2] for b in bad[:2]])
    rs = [r for r in rs if not isinstance(r[2], str)]
    fam = Counter(r[0] for r in rs)
    q = [(1 / fam[r[0]], *x) for r in rs for x in r[2]]
    pc = lambda v: f"{100 * sum(w for w, t in v if t) / max(1e-9, sum(w for w, _ in v)):3.0f}%"
    for s in SETS:
        for group, inside in (("Vietnamese", lambda c: c in VIET), ("others", lambda c: c not in VIET)):
            z = [x for x in q if x[1] == s and inside(x[2])]
            print(f"\n== {s} | {group}: ", {k: pc([(x[0], x[3] == k) for x in z]) for k in ("ready", "draft", "mark", "no")})
            for k in ("horn", "below", "stack"):
                for st in ("ready", "draft"):
                    e = [x for x in z if x[3] == st and kind(x[2])[0] == k and x[5] is not None]
                    if e:
                        print(f"   {k:6s} {st:6s}{len(e):6d} letters within 10 {pc([(x[0], x[5] <= 10) for x in e])} 20 {pc([(x[0], x[5] <= 20) for x in e])} 40 {pc([(x[0], x[5] <= 40) for x in e])} 100 {pc([(x[0], x[5] <= 100) for x in e])}")
            print("   ", Counter(x[4].split(", as for")[0][:90].split(" on the font's own")[0].split("; its")[0] for x in z).most_common(7))
