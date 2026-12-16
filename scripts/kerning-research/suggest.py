"""Compare kerning-value suggestion rules. Uses the server's own profile code (extracted by ast), read-only."""
import ast, math, os, sys, string, random, __future__
sys.path.insert(0, ".")
import numpy as np
from kern_lib import load, pairs, letter_pairs
from fontTools.pens.basePen import BasePen

SRC = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "glyphbridge_mcp_server.py")
D = r"C:\Windows\Fonts" + "\\"
tree = ast.parse(open(SRC, encoding="utf-8").read())
keep = []
for n in tree.body:
    if isinstance(n, ast.FunctionDef) and (n.name.startswith("_mp_") or n.name in ("_num", "_tidy_number", "_round_half_away")):
        keep.append(n)
    elif isinstance(n, ast.Assign) and all(isinstance(t, ast.Name) and (t.id.startswith("_MEASURE") or t.id == "MARGIN_TOLERANCE") for t in n.targets):
        keep.append(n)
ns = {"math": math}
exec(compile(ast.Module(body=keep, type_ignores=[]), "server_mp", "exec", flags=__future__.annotations.compiler_flag), ns)
ns["_mp_glyph_pieces"] = lambda data, result: (data["pieces"], 0, None)


class Pieces(BasePen):
    def __init__(self, gs):
        super().__init__(gs); self.p = []; self.cur = self.start = None

    def _moveTo(self, a):
        self.cur = self.start = (float(a[0]), float(a[1]))

    def _lineTo(self, a):
        a = (float(a[0]), float(a[1]))
        if a != self.cur: self.p.append(("L", self.cur, a))
        self.cur = a

    def _curveToOne(self, a, b, c):
        a, b, c = [(float(q[0]), float(q[1])) for q in (a, b, c)]
        self.p.append(("C", self.cur, a, b, c)); self.cur = c

    def _qCurveToOne(self, a, c):
        a, c = [(float(q[0]), float(q[1])) for q in (a, c)]
        self.p.append(("Q", self.cur, a, c)); self.cur = c

    def _closePath(self):
        if self.cur != self.start: self.p.append(("L", self.cur, self.start))
        self.cur = self.start

    _endPath = _closePath


def glyph(f, gs, name):
    pen = Pieces(gs); gs[name].draw(pen)
    return ns["_mp_build_glyph"](name, {"pieces": pen.p}, {"advance_width": f["hmtx"][name][0], "source": "modern layer",
                                                          "verification": {"status": "verified"}})


# ---------- 2. features for every letter pair ----------
L52 = string.ascii_letters
OPEN = ["NotoSerif-Regular.ttf", "NotoSans-Regular.ttf", "Rubik-Regular.ttf", "Rubik-Bold.ttf", "MiriamLibre-Regular.otf", "Amiri-Regular.ttf",
        "LinLibertine_R_G.ttf", "LinBiolinum_R_G.ttf", "Caladea-Regular.ttf", "DejaVuSans.ttf"]
TEST = ["YuGothR.ttc", "ReemKufi.ttf", "segoesc.ttf", "PoplarStd.otf", "impact.ttf", "pala.ttf", "CooperBlackStd.otf", "HoboStd.otf",
        "times.ttf", "arial.ttf", "KozMinPro-Regular.otf"]


def features(fn):
    f = load(D + fn); upm = f["head"].unitsPerEm; s = 1000.0 / upm; gs = f.getGlyphSet(); cmap = f.getBestCmap()
    flat, _, _ = pairs(f)
    G = {c: glyph(f, gs, cmap[ord(c)]) for c in L52}
    y0 = int(math.floor(min(g["bottom"] for g in G.values()))); y1 = int(math.ceil(max(g["top"] for g in G.values())))
    L = np.full((52, y1 - y0 + 1), np.nan); R = L.copy()
    for i, c in enumerate(L52):
        for y, v in G[c]["rows"].items():
            if v is not None: L[i, y - y0], R[i, y - y0] = v
    right = np.array([G[c]["right"] for c in L52]); left = np.array([G[c]["left"] for c in L52]); adv = np.array([G[c]["advance"] for c in L52])
    bot = np.array([G[c]["bottom"] for c in L52]); top = np.array([G[c]["top"] for c in L52])
    depth = ns["_round_half_away"](0.125 * upm); clip = 450 * upm / 1000; floor = 10 * upm / 1000
    WL = np.where(np.isnan(R), depth, np.minimum(right[:, None] - R, depth))
    WR = np.where(np.isnan(L), depth, np.minimum(L - left[:, None], depth))
    mean = np.full(2704, np.nan); low = mean.copy(); soft = mean.copy()
    for a in range(52):
        for b in range(52):
            lo = math.ceil(max(bot[a], bot[b]) - 1e-9) - y0; hi = math.floor(min(top[a], top[b]) + 1e-9) - y0
            if lo > hi: continue
            sl = slice(lo, hi + 1); i = a * 52 + b
            mean[i] = (adv[a] - right[a] + left[b] + np.mean(WL[a, sl] + WR[b, sl])) * s
            g = (adv[a] - R[a, sl]) + L[b, sl]; ok = ~np.isnan(g)
            if not ok.any(): continue
            low[i] = g[ok].min() * s
            gg = np.clip(np.where(ok, g, clip), floor, clip)
            soft[i] = np.mean((gg * s) ** -10.0) ** -0.1
    v = np.zeros(2704)
    for (ca, cb), val in letter_pairs(f, flat).items():
        v[L52.index(ca) * 52 + L52.index(cb)] = val * s
    # whole-pair depth-limited gap profiles, every 2 % of the em (R1's c1)
    ys = [int(round(t * upm)) - y0 for t in np.arange(-0.30, 1.001, 0.02)]
    col = lambda M, side: np.stack([M[:, y] if 0 <= y < M.shape[1] else np.full(52, depth, float) for y in ys], 1)
    PL = col(WL, 0) + (adv - right)[:, None]; PR = col(WR, 1) + left[:, None]
    prof = ((PL[:, None, :] + PR[None, :, :]).reshape(2704, -1) * s).astype(np.float32)
    return dict(mean=mean, low=low, soft=soft, v=v, prof=prof)


FT = {fn: features(fn) for fn in OPEN + TEST}
IDX = lambda a, b: L52.index(a) * 52 + L52.index(b)
DIAG = np.array([i * 52 + i for i in range(52)])


def target(F, key, mode):
    m, v = F[key], F["v"]
    if mode == "self":
        d = m[DIAG] + v[DIAG]
        return ((d[:, None] + d[None, :]) / 2).ravel()
    t = np.mean([m[IDX("H", "H")] + v[IDX("H", "H")], m[IDX("n", "n")] + v[IDX("n", "n")]])
    return np.full(2704, t)


def deficit(fn, key, mode):
    F = FT[fn]
    return target(F, key, mode) - F[key]


SUM = sum(FT[f]["v"] for f in OPEN)


def prior(fn):
    return (SUM - FT[fn]["v"]) / (len(OPEN) - 1) if fn in OPEN else SUM / len(OPEN)


def finish(s, t):
    s = np.round(np.nan_to_num(s))
    s[np.abs(s) < t] = 0
    return s


def measures(s, v, mask):
    k = mask & (v != 0); u = mask & (v == 0); big = mask & (np.abs(v) >= 20)
    return (np.median(np.abs(s[k] - v[k])), np.mean(np.abs(s[mask] - v[mask])), np.mean(np.abs(s[u]) >= 20),
            np.mean((np.sign(s[big]) == np.sign(v[big])) & (np.abs(s[big]) >= 10)) if big.any() else np.nan,
            np.mean(np.abs(s[k] - v[k])), np.mean(np.abs(s[u])))


def balanced(fn, s):
    r = measures(s, FT[fn]["v"], ~np.isnan(FT[fn]["low"]))
    return (r[4] + r[5]) / 2


TS = (0, 5, 10, 15, 20, 30, 40)


def fit_scale(key, mode):
    D0 = {f: deficit(f, key, mode) for f in OPEN}
    best = min((np.mean([balanced(f, finish(k * D0[f], t)) for f in OPEN]), k, t) for k in np.linspace(0, 1.0, 41) for t in TS)
    return best[1], best[2]


def fit_list():
    t = min((np.mean([balanced(f, finish(prior(f), t)) for f in OPEN]), t) for t in TS)[1]
    return t


def fit_both(mode):
    A, y, w = [], [], []
    for f in OPEN:
        v = FT[f]["v"]; d = deficit(f, "soft", mode); ok = ~np.isnan(d)
        A.append(np.stack([prior(f)[ok], d[ok]], 1)); y.append(v[ok])
        nk, nu = (v[ok] != 0).sum(), (v[ok] == 0).sum()
        w.append(np.where(v[ok] != 0, 1.0 / nk, 1.0 / nu))
    A, y, w = np.concatenate(A), np.concatenate(y), np.sqrt(np.concatenate(w))
    coef = np.linalg.lstsq(A * w[:, None], y * w, rcond=None)[0]
    t = min((np.mean([balanced(f, finish(coef[0] * prior(f) + coef[1] * deficit(f, "soft", mode), t)) for f in OPEN]), t) for t in TS)[1]
    return coef, t


FIT = {}
for mode in ("self", "Hn"):
    FIT["shrunk", mode] = fit_scale("mean", mode)
    FIT["soft", mode] = fit_scale("soft", mode)
FIT["list"] = fit_list()
FIT["both", "Hn"] = fit_both("Hn")
print("fitted on 10 licence-checked fonts (scale, dead band):",
      {str(k): (tuple(np.round(v[0], 2)), v[1]) if isinstance(v, tuple) and hasattr(v[0], "__len__") else (np.round(v, 3).tolist() if isinstance(v, tuple) else v)
       for k, v in FIT.items()})


def fixed(fn):
    """Rules that need no kerning of the font (except the reference pairs' own)."""
    out = {"suggest nothing": np.zeros(2704)}
    for mode in ("self", "Hn"):
        out[f"current rule [{mode}]"] = finish(deficit(fn, "mean", mode), 0)
        k, t = FIT["shrunk", mode]; out[f"current x scale [{mode}]"] = finish(k * deficit(fn, "mean", mode), t)
        k, t = FIT["soft", mode]; out[f"soft-min gap x scale [{mode}]"] = finish(k * deficit(fn, "soft", mode), t)
    out["pair list"] = finish(prior(fn), FIT["list"])
    c, t = FIT["both", "Hn"]; out["pair list + soft gap [Hn]"] = finish(c[0] * prior(fn) + c[1] * deficit(fn, "soft", "Hn"), t)
    return out


def infont(fn, known):
    """Rules that learn from the font's kerned pairs among `known`."""
    F = FT[fn]; v = F["v"]; out = {}
    base = fixed(fn)
    c, t = FIT["both", "Hn"]
    raw = {"current rule, font's scale [Hn]": (deficit(fn, "mean", "Hn"), FIT["shrunk", "Hn"][1]),
           "soft gap, font's scale [Hn]": (deficit(fn, "soft", "Hn"), FIT["soft", "Hn"][1]),
           "list + gap, font's scale": (c[0] * prior(fn) + c[1] * deficit(fn, "soft", "Hn"), t)}
    for name, (s0, dead) in raw.items():
        use = known & (v != 0) & (np.abs(np.nan_to_num(s0)) >= 10)
        k = float(np.clip(np.median(v[use] / s0[use]), 0, 3)) if use.sum() >= 5 else 1.0
        out[name] = finish(k * s0, dead)
    ki = np.where(known & ~np.isnan(F["low"]))[0]; qi = np.where(~known & ~np.isnan(F["low"]))[0]
    P = F["prof"]; s = np.zeros(2704)
    for start in range(0, len(qi), 200):
        q = qi[start:start + 200]
        d = np.abs(P[q][:, None, :] - P[ki][None, :, :]).mean(2)
        near = np.argpartition(d, 5, axis=1)[:, :5]
        dn = np.take_along_axis(d, near, 1); w = 1.0 / (dn + 1.0)
        s[q] = (w * v[ki][near]).sum(1) / w.sum(1)
    out["look-alikes (R1 c1)"] = finish(s, 0)
    return out


res = {}
for fn in TEST:
    F = FT[fn]; valid = ~np.isnan(F["low"])
    for seed in range(3):
        rng = random.Random(seed); half = np.array([rng.random() < 0.5 for _ in range(2704)])
        rules = dict(fixed(fn)); rules.update(infont(fn, half))
        for name, s in rules.items():
            res.setdefault(name, {}).setdefault(fn, []).append(measures(s, F["v"], valid & ~half))
print("\n11 independent families, scored on the half of the pairs not shown to any rule (per 1000 em; mean over fonts)")
print(f"{'rule':34} {'kerned: median err':>18} {'all pairs: mean err':>20} {'unkerned given 20+':>19} {'kerns found':>12} {'beats current':>14}")
cur = {fn: np.mean([r[0] for r in res["current rule [self]"][fn]]) for fn in TEST}
for name, per in res.items():
    a = np.array([np.nanmean(np.array(per[fn]), axis=0) for fn in TEST])
    wins = sum(a[i, 0] < cur[fn] for i, fn in enumerate(TEST))
    print(f"{name:34} {a[:,0].mean():18.1f} {a[:,1].mean():20.1f} {a[:,2].mean()*100:18.0f}% {np.nanmean(a[:,3])*100:11.0f}% {wins:10d}/11")

# ---------- 3. clearance the designers keep, and collisions of the current rule ----------
ratios, collide = [], []
for fn in OPEN:
    F = FT[fn]; v = F["v"]; low = F["low"]
    ref = np.mean([low[IDX("H", "H")] + v[IDX("H", "H")], low[IDX("n", "n")] + v[IDX("n", "n")]])
    k = (v < 0) & ~np.isnan(low)
    ratios.extend((low[k] + v[k]) / ref); collide.append(np.mean(low[k] + v[k] <= 0))
q = np.percentile(ratios, [1, 5, 25, 50])
print(f"\ndesigners' smallest gap at their own value, as a share of H:H / n:n (10 fonts, {len(ratios)} tightened pairs): "
      f"1st {q[0]:.2f}, 5th {q[1]:.2f}, 25th {q[2]:.2f}, median {q[3]:.2f}; pairs that touch or overlap {np.mean(collide)*100:.1f}%")
for mode in ("self", "Hn"):
    hit, below = [], []
    for fn in TEST:
        F = FT[fn]; s = fixed(fn)[f"current rule [{mode}]"]; m = (s <= -20) & ~np.isnan(F["low"])
        if m.sum() == 0: continue
        ref = np.mean([F["low"][IDX("H", "H")] + F["v"][IDX("H", "H")], F["low"][IDX("n", "n")] + F["v"][IDX("n", "n")]])
        hit.append(np.mean(F["low"][m] + s[m] <= 0)); below.append(np.mean(F["low"][m] + s[m] < q[1] * ref))
    print(f"current rule [{mode}], suggestions of -20 or tighter: collide {np.mean(hit)*100:.0f}%, closer than designers' 5th percentile {np.mean(below)*100:.0f}%")
