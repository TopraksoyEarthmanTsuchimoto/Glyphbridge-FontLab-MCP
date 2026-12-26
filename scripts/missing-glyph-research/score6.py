import json, os
import numpy as np
from look import flat, patch, here, plt
from pilot import row, diff, shift, length
V1, V2 = json.load(open("v1.json")), json.load(open("v2.json")); arms = json.load(open("arms.json"))
fig, ax = plt.subplots(6, 6, figsize=(17, 19)); res = {}
for n in range(1, 7):
    k = f"f{n}"; O = json.load(open(os.path.join(here, "sealed", k + ".json"))); arm = arms[str(n)]; em = 500 / 283 if n == 3 else 1
    print(f"\n== {k} {os.path.basename(O['file'])} [{arm}]")
    for i, (c, v) in enumerate(O["glyphs"].items()):
        o = [[tuple(p) for p in q] for q in v["polys"]]; Y = [y for q in o for x, y in q]
        ys = np.linspace(min(-280, min(Y)) - 5, max(Y) + 40, 480) + .37; B = [row(o, y) for y in ys]; r = []
        W = max(x for q in o for x, y in q) - min(x for q in o for x, y in q)
        for V in (V1, V2):
            adv, d = V[k][c]; p = flat(d); A = [row(p, y) for y in ys]; f = lambda s: 100 * diff([shift(z, s) for z in A], B)
            s = min(range(-60, 61, 2), key=f); w = max(x for q in p for x, y in q) - min(x for q in p for x, y in q)
            r += [f(0), f(s), abs(adv - v["adv"]) * em, abs(w - W) * em]
        same = V1[k][c] == V2[k][c]; res[k + c] = (arm, same, r)
        print(f"{c}: as placed {r[0]:5.1f} -> {r[4]:5.1f} | best sideways {r[1]:5.1f} -> {r[5]:5.1f} | advance error {r[2]:3.0f} -> {r[6]:3.0f} | ink width error {r[3]:3.0f} -> {r[7]:3.0f} {'(unchanged)' if same else ''}")
        a = ax[n - 1, 2 * i]; adv, d = V2[k][c]; a.add_patch(patch(o, fc="black")); a.add_patch(patch(flat(d), v["adv"] + 30, fc="#a33")); a.set_xlim(-60, v["adv"] + adv + 90)
        b = ax[n - 1, 2 * i + 1]; b.add_patch(patch(o, fc="#0077cc", alpha=.5)); b.add_patch(patch(flat(d), fc="#dd2200", alpha=.5)); b.set_xlim(-60, max(adv, v["adv"]) + 60); b.set_title(f"{c}  {r[4]:.0f} %", fontsize=9)
        for z in (a, b): z.set_ylim(*((-125, 410) if n == 3 else (-200, 715))); z.set_aspect("equal"); z.axis("off")
print()
for arm in ("rehearse", "look"):
    R = [r for a, s, r in res.values() if a == arm]; C = [r for a, s, r in res.values() if a == arm and not s]; q = lambda i, S=R: np.median([r[i] for r in S])
    print(f"{arm}: median area {q(0):.1f} -> {q(4):.1f}, best sideways {q(1):.1f} -> {q(5):.1f}, advance {q(2):.0f} -> {q(6):.0f}, ink width {q(3):.0f} -> {q(7):.0f}; mean area {np.mean([r[0] for r in R]):.1f} -> {np.mean([r[4] for r in R]):.1f}; "
          f"better {sum(r[4] < r[0] - .3 for r in R)}, worse {sum(r[4] > r[0] + .3 for r in R)}, same {sum(abs(r[4] - r[0]) <= .3 for r in R)}; mean change of the changed ones {np.mean([r[4] - r[0] for r in C]):+.1f} (n={len(C)})")
ch = {k: r[4] - r[0] for k, (a, s, r) in res.items()}
A = [ch[k] for k in ch if res[k][0] == "rehearse"]; L = [ch[k] for k in ch if res[k][0] == "look"]; rng = np.random.default_rng(1); allv = np.array(A + L); d0 = np.mean(A) - np.mean(L)
print("difference of mean change", round(d0, 2), "share of random splits at least as good", np.mean([(lambda z: z[:9].mean() - z[9:].mean())(rng.permutation(allv)) <= d0 for _ in range(20000)]))
fig.tight_layout(pad=.3); fig.savefig("compare6.png", dpi=72)
