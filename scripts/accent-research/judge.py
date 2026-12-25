"""The server's own planning (build_accented_letters) on real fonts reduced to their Western letters, against the designers' letters."""
import glob, json, os, sys, time
from collections import Counter, defaultdict
from concurrent.futures import ProcessPoolExecutor

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", ".."))
ASK = "".join(chr(c) for c in range(0x100, 0x180)) + "ȘșȚț"
WEST = lambda u: 0x20 <= u < 0x100 or 0x2C6 <= u <= 0x2DD or 0x2018 <= u <= 0x201E


def fake(srv, rec, keep):
    """The three reads of the server answered from the file's data, for the glyphs `keep` alone."""
    table = [[n, [u for u in us if keep is None or WEST(u) or n not in keep], *rest] for n, us, *rest in rec["table"]]
    if keep is not None:
        table = [[n, [u for u in us if WEST(u)], *rest] for n, us, *rest in table if n in keep]
    names = {r[0] for r in table}
    state = {r[0]: r[3] for r in table}

    def portions(path, columns, ok, what, k=None, query="", each=None, seconds=None):
        if path == "/glyph/table":
            rows = table
        elif path == "/glyph/anchors":
            rows = [[n, state[n], [], rec["anchors"].get(n, []), [], None] for n in names]
        else:
            from urllib.parse import unquote
            want = {unquote(p[5:]) for p in query.split("&") if p.startswith("name=")}
            rows = [[n, state[n], *rec["drawn"][n], {}, None] for n in names if n in want]
        out = [dict(zip(columns, r)) for r in rows]
        assert all(ok(r) for r in out), next(r for r in out if not ok(r))
        return out, len(table), None
    srv._read_font_portions = portions
    srv.read_current_font = lambda: {"units_per_em": rec["upm"], "cap_height": rec["cap"], "x_height": rec["xh"]}
    srv._MASTER_CALLS[:] = [{"master": "Regular", "count": 1}]


def west_names(rec):
    parts = {n: [p[1] for p in ps if p[1]] for n, (ps, _c) in rec["drawn"].items()}
    keep, todo = set(), [r[0] for r in rec["table"] if any(WEST(u) for u in r[1])]
    while todo:
        n = todo.pop()
        if n not in keep:
            keep.add(n)
            todo += parts[n]
    return keep


def work(path):
    import glyphbridge_mcp_server as srv
    rec, out = json.load(open(path)), []
    try:
        fake(srv, rec, None)
        srv_all = srv._ba_read(["A"])
        truth = {}
        for ch in ASK:
            n = srv_all.by_code.get(ord(ch))
            kind, base, _m = srv._ba_kind(ch)
            if not n or not base:
                continue
            for b in srv._ba_bases(srv_all, base, kind == "accent") + srv_all.coded(ord(base)):
                srv_all_shape, bs = srv_all.shape(n[0]) if n[0] in srv_all.drawn else None, srv_all.shape(b)
                fit = srv._ba_fit(srv_all_shape or [], bs or [])
                if fit and fit[1]:
                    box = srv._ba_box(fit[1])
                    truth[ch] = ([box[0] - fit[0][0], box[1] - fit[0][1], box[2] - fit[0][0], box[3] - fit[0][1]], srv_all.rows[n[0]]["width"])
                    break
            if kind in ("same", "dotless") and n[0] in srv_all.drawn:
                truth[ch] = (srv._ba_box(srv_all.shape(n[0])), srv_all.rows[n[0]]["width"])
        t = time.perf_counter()
        for scenario, keep in (("west", west_names(rec)),):
            fake(srv, rec, keep)
            asked = [c for c in ASK if ord(c) not in {u for r in rec["table"] if r[0] in keep for u in r[1] if WEST(u)}]
            font = srv._ba_read(asked)
            for ch in asked:
                p = srv._ba_plan(font, ch)
                row = [scenario, ch, p["state"], p["kind"], (p.get("basis") or p.get("why") or str(p.get("needs"))).split(" (")[0], bool(p.get("look")), None, None, p.get("base")]
                if p["state"] in ("ready", "draft"):
                    p = srv._ba_finish(font, p, None)
                    if ch in truth:
                        got = srv._ba_box([c for n, x, y in (p["borrowed"] or [(p["name"], 0, 0)]) for c in srv._ba_moved(font.shape(n), x, y)]) if p["borrowed"] or p["leaves"] is None else srv._ba_box(font.shape(p["base"]))
                        a, em = truth[ch][0], font.em
                        row[6] = max(abs(got[0] + got[2] - a[0] - a[2]), abs(got[1] + got[3] - a[1] - a[3])) / 2 / em
                        row[7] = (p["width"] - truth[ch][1]) / em
                out.append(row)
        return rec["family"], rec["file"], rec["italic"], bool(rec["anchors"]), out, round(time.perf_counter() - t, 2)
    except Exception as e:
        import traceback
        return rec["family"], rec["file"], "ERROR", traceback.format_exc()[-700:], [], 0


if __name__ == "__main__":
    paths = sorted(glob.glob(os.path.join(HERE, "fonts", "*.json")))
    if len(sys.argv) > 1:
        paths = paths[::int(sys.argv[1])]
    with ProcessPoolExecutor(8) as ex:
        rs = list(ex.map(work, paths, chunksize=2))
    bad = [r for r in rs if r[2] == "ERROR"]
    print(len(rs), "fonts", len(bad), "errors")
    for b in bad[:3]:
        print(b[1], b[3])
    rs = [r for r in rs if r[2] != "ERROR"]
    fam = Counter(r[0] for r in rs)
    json.dump(rs, open(os.path.join(HERE, "judged.json"), "w"))
    W = lambda r: 1 / fam[r[0]]
    pc = lambda q: f"{100 * sum(w for w, v in q if v) / max(1e-9, sum(w for w, _ in q)):3.0f}%"
    rows = [(W(r), x, r) for r in rs for x in r[4]]
    print("states:", {s: pc([(w, x[2] == s) for w, x, _ in rows]) for s in ("ready", "draft", "draw", "mark", "no", "there")}, "| slowest", max(r[5] for r in rs))

    def line(name, q):
        e = [(w, x[6]) for w, x, _ in q if x[6] is not None]
        if e:
            print(f"{name:75s} {len(e):6d} within 10 {pc([(w, v <= 10) for w, v in e])} 20 {pc([(w, v <= 20) for w, v in e])} 40 {pc([(w, v <= 40) for w, v in e])} | width within 5 {pc([(w, abs(x[7]) <= 5) for w, x, _ in q if x[7] is not None])}")
    for s in ("ready", "draft"):
        line(s, [q for q in rows if q[1][2] == s])
        for lk in (False, True):
            line(f"  {s}, look closely {lk}", [q for q in rows if q[1][2] == s and q[1][5] is lk])
        for b in sorted({x[4] for _w, x, _ in rows if x[2] == s}):
            line(f"  {s}: {b}", [q for q in rows if q[1][2] == s and q[1][4] == b])
    for ch in "ĢģĶķĻļŅņŖŗȘșȚțŞşŢţĄąĘęĮįŲųďľĽťĐıĭő":
        line(ch, [q for q in rows if q[1][1] == ch])
    print(Counter((x[2], x[4]) for _w, x, _ in rows if x[2] in ("no", "mark", "draw")).most_common(14))
