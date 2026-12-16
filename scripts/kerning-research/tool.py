import sys, string, os
sys.path.insert(0, ".")
import statistics as st
from exp import train, held, G, D
from exp2 import pred_p
from kern_lib import load
def measure(fn, depth_share=0.125, mode="mean"):
    f = load(os.path.join(D, fn)); upm = f["head"].unitsPerEm; s = 1000.0/upm
    gs = f.getGlyphSet(); cmap = f.getBestCmap(); depth = depth_share*upm
    step = max(1, int(upm/100)); ys = list(range(int(-0.35*upm), int(1.1*upm), step))
    letters = [c for c in string.ascii_letters if ord(c) in cmap]
    info = {}
    for c in letters:
        L, R = G.profile(gs, cmap[ord(c)], ys); idx = [i for i, v in enumerate(L) if v is not None]
        if not idx: continue
        info[c] = (L, R, idx[0], idx[-1], f["hmtx"][cmap[ord(c)]][0], min(v for v in L if v is not None), max(v for v in R if v is not None))
    def pair(a, b):
        A, B = info[a], info[b]; lo, hi = max(A[2], B[2]), min(A[3], B[3])
        if lo > hi: return None
        rsb = A[4]-A[6]; lsb = B[5]; tot = 0; smallest = None
        for i in range(lo, hi+1):
            x, y = A[1][i], B[0][i]
            wl = depth if x is None else min(A[6]-x, depth); wr = depth if y is None else min(y-B[5], depth)
            tot += rsb+wl+lsb+wr
            if x is not None and y is not None:
                g = (A[4]-x)+y; smallest = g if smallest is None else min(smallest, g)
        v = tot/(hi-lo+1) if mode == "mean" else smallest
        return None if v is None else v*s
    M = {(a, b): pair(a, b) for a in info for b in info}
    target = st.mean(M[p] for p in (("H","H"), ("n","n")) if M.get(p) is not None)
    return {a+b: target-v for (a, b), v in M.items() if v is not None}
def score(fonts, fun):
    rs=[]; pc=[]
    for fn, lp in fonts.items():
        pr = fun(fn); ks=[(pr[k], v) for k, v in lp.items() if v and k in pr]
        if len(ks) < 10: continue
        rs.append(G.corr([q[0] for q in ks], [q[1] for q in ks]))
        strong={k for k,v in lp.items() if v<=-40}; k20={k for k,v in lp.items() if v<=-20}; N=len(strong)
        if N>=5: pc.append(sum(1 for k in sorted(pr,key=lambda k:pr[k])[:N] if k in k20)/N)
    return round(st.mean(rs),3), round(st.mean(pc),3)
allf = dict(train); allf.update(held)
for lab, fun in (("tool mean-limited 12.5%", lambda f: measure(f)), ("tool smallest gap", lambda f: measure(f, mode="min")), ("V4 (offline)", lambda f: pred_p(f, 450, -10))):
    print(lab, "all29 r, topN prec:", score(allf, fun), " held10:", score(held, fun))
