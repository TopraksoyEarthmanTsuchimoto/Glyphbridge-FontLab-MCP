import sys, os, json, statistics as st
sys.path.insert(0, os.path.dirname(__file__))
import exp
from exp import *

def gapmat_p(fn, clip, p):
    prof, adv, top, upm, letters = prof_of(fn); s = 1000.0 / upm; cl = clip * upm / 1000; fl = 10 * upm / 1000
    M = {}
    for a in letters:
        for b in letters:
            ti = min(top[a], top[b])
            if ti < 0: continue
            acc = 0
            for i in range(ti + 1):
                ra, lb = prof[a][1][i], prof[b][0][i]
                g = cl if (ra is None or lb is None) else min((adv[a] - ra) + lb, cl)
                acc += (max(g, fl)) ** p if p != 1 else g
            m = acc / (ti + 1)
            M[(a, b)] = (m if p == 1 else m ** (1.0 / p)) * s
    return M

def pred_p(fn, clip, p):
    M = gapmat_p(fn, clip, p)
    ref = [M[(a, b)] for a in "HEIL" for b in "HEIL" if (a, b) in M] + [M[(a, b)] for a in "nmhr" for b in "nmhu" if (a, b) in M]
    base = st.median(ref)
    return {a + b: base - v for (a, b), v in M.items()}

def ev(fonts, clip, p):
    rs = []
    for fn, lp in fonts.items():
        pr = pred_p(fn, clip, p)
        ks = [(k, v) for k, v in lp.items() if v and k in pr]
        if len(ks) >= 10: rs.append(G.corr([pr[k] for k, v in ks], [v for k, v in ks]))
    return st.mean(rs)

print("TRAIN19 mean r by power p (rows) and clip (cols 200 250 320 450)")
for p in (1, -0.5, -1, -2):
    print(f"p={p:>4}", "  ".join(f"{ev(train, c, p):.3f}" for c in (200, 250, 320, 450)))
