import sys, os, json, string, statistics as st
sys.path.insert(0, os.path.dirname(__file__))
from kern_lib import *
import geom_lib as G
D = r"C:\Windows\Fonts"
HELD = ["MinionPro-It.otf","MyriadPro-Bold.otf","NuevaStd-Cond.otf","bahnschrift.ttf","LinLibertine_R_G.ttf","LinBiolinum_R_G.ttf","Rubik-Bold.ttf","TektonPro-Bold.otf","LithosPro-Regular.otf","Gabriola.ttf"]
real = json.load(open("pairs10.json")); real2 = json.load(open("pairs10b.json"))
train = {fn: d for fn, d in real.items()}; train.update({fn: d for fn, d in real2.items() if d and 'georgia' not in fn})
held = {}
for fn in HELD:
    f = load(os.path.join(D, fn)); upm = f["head"].unitsPerEm
    flat, _, _ = pairs(f)
    held[fn] = {a + b: v * 1000.0 / upm for (a, b), v in letter_pairs(f, flat).items()}

CACHE = {}
def prof_of(fn):
    if fn in CACHE: return CACHE[fn]
    f = load(os.path.join(D, fn)); upm = f["head"].unitsPerEm
    gs = f.getGlyphSet(); cmap = f.getBestCmap(); os2 = f["OS/2"]
    ch = getattr(os2, "sCapHeight", 0) or 700 * upm / 1000
    ys = list(range(0, int(ch) + 1, max(1, int(upm / 100))))
    letters = [c for c in string.ascii_letters if ord(c) in cmap]
    prof = {c: G.profile(gs, cmap[ord(c)], ys) for c in letters}
    adv = {c: f["hmtx"][cmap[ord(c)]][0] for c in letters}
    top = {c: max((i for i, v in enumerate(prof[c][0]) if v is not None), default=-1) for c in letters}
    CACHE[fn] = (prof, adv, top, upm, letters); return CACHE[fn]

def gapmat(fn, clip=250, p=1):
    prof, adv, top, upm, letters = prof_of(fn); s = 1000.0 / upm; cl = clip * upm / 1000
    M = {}
    for a in letters:
        for b in letters:
            ti = min(top[a], top[b])
            if ti < 0: continue
            acc = 0
            for i in range(ti + 1):
                ra, lb = prof[a][1][i], prof[b][0][i]
                g = cl if (ra is None or lb is None) else min((adv[a] - ra) + lb, cl)
                acc += g if p == 1 else 1.0 / max(g, 10 * upm / 1000)
            m = acc / (ti + 1)
            M[(a, b)] = (m if p == 1 else 1.0 / m) * s
    return M, letters

def polish(M, letters):
    R = dict(M)
    for _ in range(6):
        for a in letters:
            vals = [R[(a, b)] for b in letters if (a, b) in R]
            if vals:
                m = st.median(vals)
                for b in letters:
                    if (a, b) in R: R[(a, b)] -= m
        for b in letters:
            vals = [R[(a, b)] for a in letters if (a, b) in R]
            if vals:
                m = st.median(vals)
                for a in letters:
                    if (a, b) in R: R[(a, b)] -= m
    return R

def predict(fn, variant, clip=250):
    p = -1 if variant in ("V2", "V3") else 1
    M, letters = gapmat(fn, clip, 1 if p == 1 else -1)
    if variant in ("V1", "V3"):
        R = polish(M, letters)
        return {a + b: -v for (a, b), v in R.items()}
    ref = [M[(a, b)] for a in "HEIL" for b in "HEIL" if (a, b) in M] + [M[(a, b)] for a in "nmhr" for b in "nmhu" if (a, b) in M]
    base = st.median(ref)
    return {a + b: base - v for (a, b), v in M.items()}

def evaluate(fonts, variant, clip=250):
    rs, P, Rc = [], [], []
    for fn, lp in fonts.items():
        pr = predict(fn, variant, clip)
        ks = [(k, v) for k, v in lp.items() if v and k in pr]
        if len(ks) < 10: continue
        rs.append(G.corr([pr[k] for k, v in ks], [v for k, v in ks]))
        strong = {k for k, v in lp.items() if v <= -40}; k20 = {k for k, v in lp.items() if v <= -20}; N = len(strong)
        if N < 5: continue
        rank = sorted(pr, key=lambda k: pr[k]); top = rank[:N]; top2 = set(rank[:2 * N])
        P.append(sum(1 for k in top if k in k20) / N); Rc.append(sum(1 for k in strong if k in top2) / N)
    return st.mean(rs), st.mean(P), st.mean(Rc), len(rs), len(P)

if __name__ == "__main__":
    for name, fonts in (("TRAIN19", train), ("HELD10", held)):
        for v in ("V0", "V1", "V2", "V3"):
            r, p, rc, n1, n2 = evaluate(fonts, v)
            print(f"{name} {v}: mean r={r:.3f} top-N prec={p:.3f} recall2N={rc:.3f} (n={n1}/{n2})")
    print("\nheld-out per font, V0 vs V1:")
    for fn, lp in held.items():
        a = evaluate({fn: lp}, "V0"); b = evaluate({fn: lp}, "V1")
        print(f"{fn[:20]:20} kerned={sum(1 for v in lp.values() if v):4} V0 r={a[0]:.2f} prec={a[1]:.2f} rec={a[2]:.2f} | V1 r={b[0]:.2f} prec={b[1]:.2f} rec={b[2]:.2f}")
