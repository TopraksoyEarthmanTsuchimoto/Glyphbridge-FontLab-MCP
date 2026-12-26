"""How designers build letters with two accents (Vietnamese and others): which parts stay as they are in the letters with one accent, and where
the second accent stands. Reads fonts/*.json (dump.py) through the server's own shape code; writes stacks.json. Runs with the repository's venv."""
import glob, json, os, sys, unicodedata as U
from concurrent.futures import ProcessPoolExecutor
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, "..", ".."))
RANGE = [*range(0xC0, 0x250), *range(0x1E00, 0x1F00)]
DEEP = lambda c: U.normalize("NFD", chr(c))
TWO = [c for c in RANGE if len(DEEP(c)) == 3]


def kind(cp):
    """horn (a tone on a letter with a horn), below (one accent above, one under the letter), stack (both above) or other; the inner letter and the outer mark."""
    d = U.decomposition(chr(cp)).split()
    inner, outer = int(d[0], 16), int(d[1], 16)
    a, b = (U.combining(x) for x in DEEP(cp)[1:])
    if DEEP(cp)[1] == "\u031b":
        return "horn", inner, outer
    if {a, b} == {220, 230}:                       # Unicode puts the mark below first; designers add it to the letter with the mark above
        top, low = (x for x in sorted(DEEP(cp)[1:], key=lambda x: -U.combining(x)))
        both = U.normalize("NFC", DEEP(cp)[0] + top)
        return ("below", ord(both), ord(low)) if len(both) == 1 else ("below", inner, outer)
    return ("stack" if (a, b) == (230, 230) else "other"), inner, outer


def load(srv, rec):
    font = srv._AccentFont(rec["upm"] / 1000, rec["cap"], rec["xh"], [dict(zip(srv._TABLE_COLUMNS, r)) for r in rec["table"]],
                           [{"name": n, "anchors": a} for n, a in rec["anchors"].items()])
    font.drawn = {r[0]: (r[2], *rec["drawn"][r[0]]) for r in rec["table"]}
    return font


def work(path):
    import glyphbridge_mcp_server as srv
    rec = json.load(open(path))
    font, out = load(srv, rec), []
    em, first = font.em, lambda c: next(iter(font.coded(c)), None)
    seat = lambda n, bases: next(((b, *f) for b in bases for f in [srv._ba_fit(font.shape(n) or [], font.shape(b) or [])] if f), None)
    for cp in TWO:
        n = first(cp)
        if n is None or not font.shape(n):
            continue
        k, inner, outer = kind(cp)
        base = DEEP(cp)[0]
        plain = U.normalize("NFC", base + chr(outer))
        row = {"cp": cp, "k": k, "inner": inner, "outer": outer, "parts": [p[1] for p in font.drawn[n][1]], "w": font.drawn[n][0] / em,
               "bw": font.drawn[first(ord(base))][0] / em if first(ord(base)) else None}
        i = first(inner)
        row["iw"] = font.drawn[i][0] / em if i else None
        row["box"] = [v / em for v in srv._ba_box(font.shape(n))]
        bases = srv._ba_bases(font, base, True) + font.coded(ord(base))
        if i and font.shape(i):
            row["ibox"] = [v / em for v in srv._ba_box(font.shape(i))]
            f = srv._ba_fit(font.shape(n), font.shape(i))
            row["keeps_inner"] = bool(f)
            s = seat(i, bases)
            if s and s[2]:                         # the inner letter's own accent, from the base's place
                b = srv._ba_box(s[2])
                row["first"] = [(v - s[1][j % 2]) / em for j, v in enumerate(b)]
            if f and f[1]:
                b = srv._ba_box(f[1])
                row["second"], row["moved"] = [v / em for v in b], [f[0][0] / em, f[0][1] / em]
                row["own"] = [v / em for v in b]
        s = seat(n, bases)
        row["keeps_base"] = bool(s)
        if s:
            row["marks"] = [[v / em for v in srv._ba_box([c])] for c in s[2]]
        p = first(ord(plain)) if len(plain) == 1 else None        # the letter with the outer mark alone
        if p and font.shape(p):
            s = seat(p, bases)
            if s and s[2]:
                b = srv._ba_box(s[2])
                row["alone"] = [(v - s[1][j % 2]) / em for j, v in enumerate(b)]
                if row.get("second") and f:
                    g = srv._ba_fit(f[1], s[2])
                    row["same_mark"] = bool(g and not g[1])
        out.append(row)
    asc = [srv._ba_box(font.shape(first(c)))[3] / em for c in (0x64, 0x48, 0xC9) if first(c) and font.shape(first(c))]
    return {"family": rec["family"], "file": rec["file"], "k": rec["k"], "italic": rec["italic"], "tops": asc, "rows": out}


if __name__ == "__main__":
    with ProcessPoolExecutor(8) as ex:
        rs = list(ex.map(work, sorted(glob.glob(os.path.join(HERE, "fonts", "*.json"))), chunksize=2))
    json.dump(rs, open(os.path.join(HERE, "stacks.json"), "w"))
    print(len(rs), "fonts;", sum(1 for r in rs if len(r["rows"]) >= 40), "with 40 or more letters with two accents;", len({r["family"] for r in rs if len(r["rows"]) >= 40}), "families")
