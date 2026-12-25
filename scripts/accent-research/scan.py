"""Offline, read only: how accents stand in the accented letters of the installed TrueType fonts. Writes scan.json beside this script."""
import glob, json, logging, os, sys, time, unicodedata as U
from concurrent.futures import ProcessPoolExecutor
from fontTools.ttLib import TTFont, TTCollection

logging.disable(logging.CRITICAL)
HERE = os.path.dirname(os.path.abspath(__file__))
CPS = [c for c in list(range(0xC0, 0x250)) + list(range(0x1E00, 0x1F00)) if len(U.normalize("NFD", chr(c))) == 2]


def files():
    out = []
    for d in ("C:/Windows/Fonts", os.path.expandvars("%LOCALAPPDATA%/Microsoft/Windows/Fonts").replace("\\", "/")):
        out += [p for p in glob.glob(d + "/*") if p.lower().endswith((".ttf", ".otf", ".ttc", ".otc"))]
    return sorted(out)


def marks_of(font):
    """[(mark name -> (class, x, y), base name -> {class: (x, y)})] of every mark-to-base subtable."""
    out = []
    if "GPOS" not in font or font["GPOS"].table.LookupList is None:
        return out
    for lk in font["GPOS"].table.LookupList.Lookup:
        for st in lk.SubTable:
            if st.LookupType == 9:
                st = st.ExtSubTable
            if st.LookupType != 4:
                continue
            m = {g: (r.Class, r.MarkAnchor.XCoordinate, r.MarkAnchor.YCoordinate) for g, r in zip(st.MarkCoverage.glyphs, st.MarkArray.MarkRecord) if r.MarkAnchor}
            b = {g: {i: (a.XCoordinate, a.YCoordinate) for i, a in enumerate(r.BaseAnchor) if a} for g, r in zip(st.BaseCoverage.glyphs, st.BaseArray.BaseRecord)}
            out.append((m, b))
    return out


def scan(job):
    path, k = job
    try:
        font = TTFont(path, fontNumber=k, lazy=True)
        if "glyf" not in font:
            return {"font": os.path.basename(path), "k": k, "skip": "no glyf"}
        glyf, cmap, hmtx, upm = font["glyf"], font.getBestCmap() or {}, font["hmtx"], font["head"].unitsPerEm
        f = 1000.0 / upm
        gpos = marks_of(font)
        italic = font["post"].italicAngle if "post" in font else 0
        cache = {}

        def box(g):
            if g not in cache:
                xy = glyf[g].getCoordinates(glyf)[0] if glyf[g].numberOfContours else []
                xs, ys = [p[0] for p in xy], [p[1] for p in xy]
                if not xs:
                    cache[g] = None
                else:
                    y0, y1 = min(ys), max(ys)
                    zone = 0.15 * (y1 - y0)
                    top, low = [x for x, y in xy if y >= y1 - zone], [x for x, y in xy if y <= y0 + zone]
                    cache[g] = [v * f for v in (min(xs), y0, max(xs), y1, (min(top) + max(top)) / 2, (min(low) + max(low)) / 2, hmtx[g][0])]
            return cache[g]

        rows, outlined, absent = [], 0, 0
        for cp in CPS:
            g = cmap.get(cp)
            base, mark = U.normalize("NFD", chr(cp))
            if g is None or ord(base) not in cmap:
                absent += 1
                continue
            gl = glyf[g]
            if gl.numberOfContours != -1:
                outlined += 1
                continue
            comps = gl.components
            bases = {cmap[ord(base)]} | {cmap.get(0x131 if base == "i" else 0x237 if base == "j" else -1)}
            if len(comps) != 2 or any(hasattr(c, "transform") or not hasattr(c, "x") for c in comps):
                rows.append({"cp": cp, "odd": len(comps)})
                continue
            b = [c for c in comps if c.glyphName in bases]
            if len(b) != 1:
                rows.append({"cp": cp, "odd": "base"})
                continue
            b = b[0]
            m = comps[1] if comps[0] is b else comps[0]
            bb, mb = box(b.glyphName), box(m.glyphName)
            if bb is None or mb is None:
                continue
            anchor, how = None, None
            for name, tag in ((m.glyphName, "same"), (cmap.get(ord(mark)), "combining")):
                nb = box(name) if name else None
                if anchor or nb is None or (tag == "combining" and (abs((nb[2] - nb[0]) - (mb[2] - mb[0])) > 1 or abs((nb[3] - nb[1]) - (mb[3] - mb[1])) > 1)):
                    continue
                for ms, bs in gpos:
                    for bn in (b.glyphName, cmap[ord(base)]):
                        if anchor is None and name in ms and bn in bs and ms[name][0] in bs[bn]:
                            a = bs[bn][ms[name][0]]
                            anchor, how = [(a[0] - ms[name][1]) * f + nb[0] - mb[0], (a[1] - ms[name][2]) * f + nb[1] - mb[1]], tag
            rows.append({"cp": cp, "b": b.glyphName, "m": m.glyphName, "o": [(m.x - b.x) * f, (m.y - b.y) * f], "bb": bb, "mb": mb, "a": anchor, "how": how,
                         "w": abs(hmtx[g][0] * f - bb[6]) < 0.6})
        return {"font": os.path.basename(path), "k": k, "italic": italic, "var": "fvar" in font, "rows": rows, "outlined": outlined, "absent": absent, "gpos": bool(gpos)}
    except Exception as e:
        return {"font": os.path.basename(path), "k": k, "skip": f"{type(e).__name__}: {e}"}


if __name__ == "__main__":
    t = time.time()
    jobs = []
    for p in files():
        n = 1
        if p.lower().endswith(("c",)):
            try:
                n = len(TTCollection(p, lazy=True).fonts)
            except Exception:
                n = 1
        jobs += [(p, k) for k in range(n)]
    with ProcessPoolExecutor(8) as ex:
        rs = list(ex.map(scan, jobs, chunksize=4))
    json.dump(rs, open(os.path.join(HERE, "scan.json"), "w"))
    ok = [r for r in rs if "rows" in r]
    print(len(jobs), "fonts;", len(ok), "read;", sum(1 for r in rs if r.get("skip") == "no glyf"), "without glyf;", sum(1 for r in rs if r.get("skip") not in (None, "no glyf")), "failed;",
          sum(1 for r in ok if any("o" in x for x in r["rows"])), "with composites;", sum(len([x for x in r["rows"] if "o" in x]) for r in ok), "accented letters;", round(time.time() - t, 1), "s")
    print([r["skip"] for r in rs if r.get("skip") not in (None, "no glyf")][:5])
