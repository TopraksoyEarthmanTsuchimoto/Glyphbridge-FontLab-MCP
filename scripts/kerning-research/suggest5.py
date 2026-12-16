"""The new rule against today's on pairs not scored before: punctuation and figures; exact server measure."""
import sys, io, contextlib, string
sys.path.insert(0, ".")
with contextlib.redirect_stdout(io.StringIO()):
    exec(open("suggest.py", encoding="utf-8").read().split("FT = {fn: features(fn)")[0])
import numpy as np

PUNCT = [".", ",", "-", ":", "'", '"', "’", "”"]
FIG = string.digits
CATS = {"letter + punctuation": [(a, b) for a in L52 for b in PUNCT] + [(b, a) for a in L52 for b in PUNCT],
        "figure + figure": [(a, b) for a in FIG for b in FIG],
        "letters (sample)": [(a, b) for a in "ATVWYLPFaovwyrenm" for b in "ATVWYJoaceyvwunm"]}


def run(fn):
    f = load(D + fn); upm = f["head"].unitsPerEm; s = 1000.0 / upm; gs = f.getGlyphSet(); cmap = f.getBestCmap()
    flat, _, _ = pairs(f)
    cache, meas = {}, {}

    def g(ch):
        if ch not in cache:
            cache[ch] = glyph(f, gs, cmap[ord(ch)])
        return cache[ch]

    def m(a, b):
        if (a, b) not in meas:
            r = ns["_mp_pair"](g(a), g(b), ns["_round_half_away"](0.125 * upm))
            v = flat.get((cmap[ord(a)], cmap[ord(b)]), 0)
            meas[a, b] = None if r is None else (r["mean_limited"], None if r["smallest"] is None else r["smallest"][0], v)
        return meas[a, b]

    out = {}
    for cat, lst in CATS.items():
        rows = []
        for a, b in lst:
            if ord(a) not in cmap or ord(b) not in cmap:
                continue
            p, A, B = m(a, b), m(a, a), m(b, b)
            if p is None or A is None or B is None or p[1] is None or A[1] is None or B[1] is None:
                rows.append(None); continue
            old = round(((A[0] + A[2]) + (B[0] + B[2])) / 2 - p[0])
            target = ((A[1] + A[2]) + (B[1] + B[2])) / 2
            new = ns["_round_half_away"](0.25 * (target - p[1]))
            rows.append((old * s, new * s, p[2] * s, p[1] + new <= 0, target <= 0))
        out[cat] = rows
    return out


res = {}
for fn in TEST:
    for cat, rows in run(fn).items():
        res.setdefault(cat, []).append(rows)
for cat, per in res.items():
    print(f"\n{cat}")
    for i, name in ((0, "today"), (1, "new")):
        med, allm, unk, found, nk = [], [], [], [], 0
        for rows in per:
            a = np.array([r[:3] for r in rows if r is not None])
            s, v = a[:, i], a[:, 2]; k = v != 0; nk += k.sum()
            if k.sum() >= 3: med.append(np.median(np.abs(s[k] - v[k])))
            allm.append(np.mean(np.abs(s - v))); unk.append(np.mean(np.abs(s[~k]) >= 20))
            big = np.abs(v) >= 20
            if big.sum() >= 3: found.append(np.mean((np.sign(s[big]) == np.sign(v[big])) & (np.abs(s[big]) >= 10)))
        print(f"  {name:6} kerned median err {np.mean(med):5.1f} ({len(med)} fonts, {nk} kerned pairs) | all mean err {np.mean(allm):5.1f} | "
              f"unkerned 20+ {np.mean(unk)*100:3.0f}% | finds {np.mean(found)*100:3.0f}%")
    print("  nothing: kerned median err %.1f, all mean %.1f" % (
        np.mean([np.median(np.abs(np.array([r[2] for r in rows if r is not None and r[2] != 0]))) for rows in per if sum(r is not None and r[2] != 0 for r in rows) >= 3]),
        np.mean([np.mean(np.abs([r[2] for r in rows if r is not None])) for rows in per])))
    ok = [r for rows in per for r in rows if r is not None]
    print(f"  no suggestion: {sum(r is None for rows in per for r in rows)} of {sum(len(rows) for rows in per)} pairs | new rule collides: "
          f"{sum(r[3] for r in ok)} (of those, target 0 or less: {sum(r[3] and r[4] for r in ok)})")

# the exact refined smallest gap against the whole-unit rows used for the scores (Arial, all 2,704 letter pairs)
F = features("arial.ttf"); upm = 2048
d = F["low"][np.arange(52) * 53] + F["v"][np.arange(52) * 53]
fast = np.round(np.nan_to_num(0.25 * (((d[:, None] + d[None, :]) / 2).ravel() - F["low"])))
CATS = {"x": [(a, b) for a in L52 for b in L52]}
rows = run("arial.ttf")["x"]
exact = np.array([np.nan if r is None else r[1] for r in rows])
diff = np.abs(np.nan_to_num(exact) - fast)
print(f"\nArial letters, exact measure against the fast one: {np.mean(diff > 0.5)*100:.1f}% differ, largest {diff.max():.1f} per 1000")
