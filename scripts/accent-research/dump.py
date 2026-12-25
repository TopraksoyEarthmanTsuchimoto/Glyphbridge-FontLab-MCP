"""Font files -> what the listener's three reads would give (table rows, anchor rows, drawings), one JSON per font."""
import sys, os, json, logging, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from concurrent.futures import ProcessPoolExecutor
from scan import files, marks_of
from fontTools.ttLib import TTFont, TTCollection
logging.disable(logging.CRITICAL)
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fonts")
KEEP = lambda u: 0x20 <= u < 0x250 or 0x1E00 <= u < 0x1F00 or 0x2B0 <= u < 0x370 or 0x2010 <= u < 0x2030
def one(job):
    path, k = job
    try:
        f = TTFont(path, fontNumber=k, lazy=True)
        if "glyf" not in f: return None
        cmap = f.getBestCmap() or {}
        if not all(c in cmap for c in (0xC9, 0xE9, 0xC7, 0x104, 0x10D, 0x136)): return None
        g, hm = f["glyf"], f["hmtx"]
        codes = {}
        for u, n in cmap.items():
            if KEEP(u): codes.setdefault(n, []).append(u)
        names, todo = {}, list(codes)
        while todo:
            n = todo.pop()
            if n in names: continue
            gl = g[n]
            if gl.numberOfContours == 0: names[n] = ([], []); continue
            if gl.numberOfContours == -1:
                parts = []
                for c in gl.components:
                    cnt = len(g[c.glyphName].getCoordinates(g)[1]) if g[c.glyphName].numberOfContours else 0
                    m = None
                    if not hasattr(c, "x"): return None
                    if hasattr(c, "transform"): m = [c.transform[0][0], c.transform[0][1], c.transform[1][0], c.transform[1][1], float(c.x), float(c.y)]
                    elif c.x or c.y: m = [1.0, 0.0, 0.0, 1.0, float(c.x), float(c.y)]
                    parts.append([cnt, c.glyphName, m, False]); todo.append(c.glyphName)
                names[n] = (parts, []); continue
            xy, ends, fl = g[n].getCoordinates(g); cs, s = [], 0
            for i, e in enumerate(ends):
                pts = [(float(xy[j][0]), float(xy[j][1]), 0 if fl[j] & 1 else 2) for j in range(s, e + 1)]; s = e + 1
                st = next((j for j, p in enumerate(pts) if p[2] == 0), None)
                if st is None: st = 0; pts = [((pts[0][0] + pts[-1][0]) / 2, (pts[0][1] + pts[-1][1]) / 2, 0)] + pts
                pts = pts[st:] + pts[:st]
                cs.append([i, True, [v for p in pts for v in p]])
            names[n] = ([[len(cs), None, None, False]], cs)
        table = [[n, codes.get(n, []), float(hm[n][0]), "outline" if p or c else "empty", len(c), sum(q[0] for q in p if q[1]), [q[1] for q in p if q[1]], False, None] for n, (p, c) in names.items()]
        anch = {}
        for i, (ms, bs) in enumerate(marks_of(f)):
            inv = {}
            for m, (cl, x, y) in ms.items(): inv.setdefault(cl, []).append(m)
            for cl, mm in inv.items():
                u = next((codes[m][0] for m in mm if m in codes), None)
                if u is None: continue
                an = f"t.uni{u:04X}" + ("" if i == 0 else f".{i}")
                for m in mm:
                    if m in names: anch.setdefault(m, []).append(["_" + an, float(ms[m][1]), float(ms[m][2]), None, None])
                for b, d in bs.items():
                    if b in names and cl in d: anch.setdefault(b, []).append([an, float(d[cl][0]), float(d[cl][1]), None, None])
        rec = {"family": f["name"].getBestFamilyName(), "file": os.path.basename(path), "k": k, "upm": f["head"].unitsPerEm, "italic": f["post"].italicAngle,
               "cap": getattr(f["OS/2"], "sCapHeight", None), "xh": getattr(f["OS/2"], "sxHeight", None), "table": table, "anchors": anch, "drawn": {n: [p, c] for n, (p, c) in names.items()}}
        json.dump(rec, open(os.path.join(OUT, f"{os.path.basename(path)}.{k}.json"), "w"))
        return rec["family"]
    except Exception as e: return f"!{type(e).__name__}: {e}"
if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True); jobs = []
    for p in files():
        try: n = len(TTCollection(p, lazy=True).fonts) if p.lower().endswith("c") else 1
        except Exception: n = 1
        jobs += [(p, k) for k in range(n)]
    with ProcessPoolExecutor(8) as ex: rs = [r for r in ex.map(one, jobs, chunksize=4) if r]
    print(len(rs), "fonts", len({r for r in rs if r[0] != "!"}), "families", [r for r in rs if r[0] == "!"][:3])
