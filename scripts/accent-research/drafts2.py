"""Offline, read only: the stand-ins of drafts.py at the size designers use, measured against the designers' letters, and a picture of three fonts (a good, a middle and a poor one). The picture holds font outlines: never commit it."""
import json, logging, os, sys
from collections import Counter
from concurrent.futures import ProcessPoolExecutor
from fontTools.ttLib import TTFont, TTCollection

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from scan import files
from forms import WANT, box, edge
import drafts as D

logging.disable(logging.CRITICAL)
SIZE = {"beside": (0.87, 0.78), "turned": (0.88, 0.74), "comma": (0.87, 0.65), "cedilla": (1, 1), "ogonek": (1, 1)}
GAP = {"ď": 50, "ľ": 50, "Ľ": 115, "ť": 74}


def draft(kind, ch, base, cs):
    d = D.draft(kind, ch, base, cs)
    if d is None:
        return None
    m, (sx, sy) = d[0], SIZE[kind]
    a = box(m)
    m = [[((p[0] - a[0]) * sx, (p[1] - a[1]) * sy, p[2]) for p in c] for c in m]
    w, h, b, bb = (a[2] - a[0]) * sx, (a[3] - a[1]) * sy, cs(base), box(cs(base))
    if kind == "beside":
        top = bb[3] + (100 if ch == "ť" else 0)
        e = edge(b, top - h, top, 1)
        x, y = (bb[2] if e is None else e) + GAP[ch], top - h
    elif kind == "turned":
        x, y = (a[0] + a[2]) / 2 - w / 2, bb[3] + 55
    elif kind == "comma":
        x, y = (a[0] + a[2]) / 2 - w / 2, -55 - h
    else:
        x, y = a[0], a[1]
    return D.place(m, x, y)


def one(job):
    path, k = job
    try:
        font = TTFont(path, fontNumber=k, lazy=True)
        if "glyf" not in font or abs(font["post"].italicAngle if "post" in font else 0) > 0.5:
            return None
        cs, _ = D.shapes(font)
        rows = []
        for kind in SIZE:
            for ch, base in WANT[kind].items():
                if cs(ch) and cs(base):
                    own, d = D.split(ch, base, cs), draft(kind, ch, base, cs)
                    if own and d:
                        a, b = box(own), box(d)
                        rows.append((kind, ch, max(abs(b[0] + b[2] - a[0] - a[2]), abs(b[1] + b[3] - a[1] - a[3])) / 2, (a[2] - a[0]) / max(1, b[2] - b[0]), (a[3] - a[1]) / max(1, b[3] - b[1])))
        return {"family": font["name"].getBestFamilyName() or path, "job": job, "rows": rows}
    except Exception as e:
        return {"error": f"{type(e).__name__}: {e}"}


def picture(picks, out):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib.path import Path
    from matplotlib.patches import PathPatch

    def path_of(cs):
        v, c = [], []
        for pts in cs:
            q = []
            for i, p in enumerate(pts):
                n = pts[(i + 1) % len(pts)]
                q.append(p)
                if not p[2] and not n[2]:
                    q.append(((p[0] + n[0]) / 2, (p[1] + n[1]) / 2, 1))
            s = next(i for i, p in enumerate(q) if p[2])
            q = q[s:] + q[:s] + [q[s]]
            v.append(q[0][:2]); c.append(Path.MOVETO)
            for p in q[1:]:
                v.append(p[:2]); c.append(Path.LINETO if p[2] else Path.CURVE3)
            # quadratic pairs: an on point after an off point belongs to the curve
            for i in range(len(c) - len(q) + 1, len(c)):
                if c[i] == Path.LINETO and c[i - 1] == Path.CURVE3 and (i - 2 < 0 or not (c[i - 2] == Path.CURVE3 and used.get(i - 2))):
                    c[i] = Path.CURVE3
                    used[i - 1] = True
        return Path(v, c)
    show = [("beside", "ď"), ("beside", "Ľ"), ("beside", "ť"), ("turned", "ģ"), ("comma", "Ķ"), ("comma", "ņ"), ("cedilla", "Ş"), ("ogonek", "Ą"), ("ogonek", "ę"), ("ogonek", "ų")]
    fig, axes = plt.subplots(2 * len(picks), len(show), figsize=(15, 3.3 * len(picks)))
    for r, (label, job) in enumerate(picks):
        cs, _ = D.shapes(TTFont(job[0], fontNumber=job[1], lazy=True))
        for c, (kind, ch) in enumerate(show):
            base = WANT[kind][ch]
            for row in (0, 1):
                ax = axes[2 * r + row][c]
                ax.set_xlim(-80, 900); ax.set_ylim(-330, 960); ax.set_aspect("equal"); ax.axis("off")
                used = {}
                if row == 0:
                    ax.add_patch(PathPatch(path_of(cs(ch)), fc="#333333", lw=0))
                else:
                    ax.add_patch(PathPatch(path_of(cs(base)), fc="#333333", lw=0))
                    used = {}
                    d = draft(kind, ch, base, cs)
                    if d:
                        ax.add_patch(PathPatch(path_of(d), fc="#d9480f", lw=0))
                if c == 0:
                    ax.text(-150, 1010, f"{label}: " + ("the designer's letters" if row == 0 else "drafts (borrowed mark in orange)"), fontsize=10, ha="left")
    plt.subplots_adjust(left=0.02, right=0.99, top=0.97, bottom=0.01, wspace=0.02, hspace=0.16)
    plt.savefig(out, dpi=80)


if __name__ == "__main__":
    jobs = []
    for p in files():
        n = 1
        if p.lower().endswith("c"):
            try:
                n = len(TTCollection(p, lazy=True).fonts)
            except Exception:
                n = 1
        jobs += [(p, k) for k in range(n)]
    with ProcessPoolExecutor(8) as ex:
        rs = [r for r in ex.map(one, jobs, chunksize=4) if r]
    print([r["error"] for r in rs if "error" in r][:3])
    rs = [r for r in rs if r.get("rows")]
    fam = Counter(r["family"] for r in rs)
    pc = lambda rows: f"{100 * sum(w for w, v in rows if v) / max(1e-9, sum(w for w, _ in rows)):3.0f}%"
    for kind in SIZE:
        for ch in list(WANT[kind]) + [None]:
            q = [(1 / fam[r["family"]], x) for r in rs for x in r["rows"] if x[0] == kind and ch in (None, x[1])]
            if q:
                print(kind if ch is None else ch, len(q), "place within 20, 40, 80:", *(pc([(w, x[2] <= k) for w, x in q]) for k in (20, 40, 80)), "| size within a quarter:", pc([(w, 0.8 <= x[3] <= 1.25 and 0.8 <= x[4] <= 1.25) for w, x in q]))
    full = {}
    for r in rs:
        kinds = {}
        for x in r["rows"]:
            kinds.setdefault(x[0], []).append(x[2])
        if len(kinds) >= 4 and len(r["rows"]) >= 18 and r["family"] not in full:
            full[r["family"]] = (sum(sum(v) / len(v) for v in kinds.values()) / len(kinds), r["job"])
    order = sorted((v[0], f, v[1]) for f, v in full.items())
    print(len(order), "families with enough letters; mean error from", round(order[0][0]), "to", round(order[-1][0]))
    picks = [(f"{f} ({w})", j) for w, (_, f, j) in (("close", order[len(order) // 10]), ("middle", order[len(order) // 2]), ("poor", order[9 * len(order) // 10]))]
    if sys.argv[1:]:
        picks = [(n, next(r["job"] for r in rs if r["family"] == n)) for n in sys.argv[1:]]
    print([p[0] for p in picks])
    globals()["used"] = {}
    picture(picks, os.path.join(HERE, "drafts.png"))
