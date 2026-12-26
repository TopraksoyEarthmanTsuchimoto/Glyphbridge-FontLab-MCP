"""Open only the held-back letters. Fonts 2, 4, 6: compared with my rehearsal. Fonts 1, 3, 5: shown."""
import json, os
import numpy as np
from look import flat, patch, here, plt
from pilot import row, diff, shift, length
arms = json.load(open("arms.json")); M = json.load(open("reh.json")); al = {}
fig, ax = plt.subplots(2, 6, figsize=(20, 7))
for n in range(1, 7):
    k = f"f{n}"; O = json.load(open(os.path.join(here, "sealed", k + "_reh.json"))); al[k] = O; re = arms[str(n)] == "rehearse"
    top = 480 if n == 3 else 760
    print("==", k, arms[str(n)])
    for i, (c, v) in enumerate(O.items()):
        o = [[tuple(p) for p in q] for q in v["polys"]]; a = ax[i, n - 1]; a.set_title(f"{k} {c} " + ("mine red, designer blue" if re else "shown only"), fontsize=9)
        X = lambda P: (min(x for q in P for x, y in q), max(x for q in P for x, y in q))
        print(c, "designer advance", v["adv"], "ink", [round(z) for z in X(o)])
        if re:
            adv, d = M[k][c]; d = flat(d); ys = np.linspace(-20, 720, 371) + .37; B = [row(o, y) for y in ys]; A = [row(d, y) for y in ys]
            f = lambda s: 100 * diff([shift(r, s) for r in A], B); s = min(range(-60, 61, 2), key=f)
            print(f"   mine advance {adv} ink {[round(z) for z in X(d)]}: area off {f(0):.1f} %, best shift {s:+d} {f(s):.1f} %, my ink {100 * sum(map(length, A)) / sum(map(length, B)):.0f} % of designer's")
            a.add_patch(patch(o, fc="#0077cc", alpha=.5)); a.add_patch(patch(d, fc="#dd2200", alpha=.5))
        else: a.add_patch(patch(o, fc="black"))
        print("  ", v["d"])
        a.set_xlim(-40, max(v["adv"], 300) + 60); a.set_ylim(-60, top); a.set_aspect("equal"); a.axis("off")
json.dump(al, open("open_reh.json", "w")); fig.tight_layout(pad=.3); fig.savefig("reh.png", dpi=72)
