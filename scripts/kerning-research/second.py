import sys, os, json, string, statistics as st, collections
sys.path.insert(0, os.path.dirname(__file__))
from kern_lib import *
import geom_lib as G

D = r"C:\Windows\Fonts"
NEW = ["constan.ttf", "segoeui.ttf", "corbel.ttf", "Candara.ttf", "trebuc.ttf", "Caladea-Regular.ttf", "MiriamLibre-Regular.otf",
       "TrajanPro-Regular.otf", "DejaVuSans.ttf", "georgia.ttf"]
first = json.load(open("pairs10.json"))
cons = collections.defaultdict(list)
for fn, d in first.items():
    for k, v in d.items():
        if v:
            cons[k].append(v)
cons140 = {k: st.median(v) for k, v in cons.items() if len(v) >= 8}

# georgia diagnosis
f = load(os.path.join(D, "georgia.ttf"))
flat, ncl, np1 = pairs(f)
print("georgia flat", len(flat), list(flat.items())[:4], "cmap letters", sum(1 for c in string.ascii_letters if ord(c) in f.getBestCmap()))

res = {}
for fn in NEW:
    if not os.path.exists(os.path.join(D, fn)):
        print(fn, "missing"); continue
    f = load(os.path.join(D, fn))
    upm = f["head"].unitsPerEm
    flat, ncl, np1 = pairs(f)
    lp = {a + b: v * 1000.0 / upm for (a, b), v in letter_pairs(f, flat).items()}
    res[fn] = lp
    kerned = {k: v for k, v in lp.items() if v}
    cat = collections.defaultdict(list)
    for k, v in kerned.items():
        cat[("U" if k[0].isupper() else "L") + ("U" if k[1].isupper() else "L")].append(v)
    have = [k for k in cons140 if k in kerned]
    same = sum(1 for k in have if (kerned[k] < 0) == (cons140[k] < 0))
    ratio = st.median([kerned[k] / cons140[k] for k in have]) if have else 0
    both = [(k, kerned[k], kerned[k[1] + k[0]]) for k in kerned if k[1] + k[0] in kerned and k < k[1] + k[0]]
    close = sum(1 for k, x, y in both if abs(x - y) <= .3 * max(abs(x), abs(y)))
    print(f"\n{fn}: upm={upm} kerned={len(kerned)} classPP={ncl} cats={ {k:(len(v),round(st.median(v))) for k,v in sorted(cat.items())} }")
    print(f"   consensus: {len(have)}/140 kerned, same sign {same}, median ratio {ratio:.2f}; mirror close {close}/{len(both)}")
    if kerned:
        out = []
        r, rl = G.run(fn, lp, clips=(120, 200, 320, 450))
        for clip, pr in r.items():
            ks = [(k, v) for k, v in lp.items() if v and pr.get((k[0], k[1])) is not None]
            if len(ks) < 10:
                continue
            pv = [pr[(k[0], k[1])] for k, v in ks]; av = [v for k, v in ks]
            sg = [(p, a) for p, a in zip(pv, av) if a <= -20]
            out.append(f"clip{clip} r={G.corr(pv, av):.2f} sign={sum(1 for p, a in sg if p < 0) / max(1, len(sg)):.2f}")
        print("   geometry:", " | ".join(out))
json.dump(res, open("pairs10b.json", "w"))
