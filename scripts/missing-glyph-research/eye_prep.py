"""Eye test of look-alikes: picks 12 fonts blind, hides 4 letters in each, seals names and answers in sealed_eye/.
Prints nothing that identifies a font. eye_sort.png is for the person only."""
import json, os, pickle, random
import numpy as np
from ch_match import blocks, BL
from look import patch, plt
AL = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ"
IX, SS, WW = pickle.load(open("ch_w.pkl", "rb"))
D0 = pickle.load(open("la.pkl", "rb")); G0 = pickle.load(open("la_G.pkl", "rb")); D = [D0[i] for i in IX]; G = [G0[i] for i in IX]
CX = [x for x in pickle.load(open("ch.pkl", "rb"))[0] if x]; n = len(D); assert n == len(CX) and all(a["base"] == b["base"] for a, b in zip(D, CX))
F = np.array([d["F"] for d in D]); P = np.array([d["P"] for d in D], np.float32); top = [d["base"].split()[0] for d in D]
# relatives, as in la_test2.py
tot = np.zeros((n, n))
for c in range(52):
    a = P[:, c]; s = a.sum(1); tot += (s[:, None]+s[None]-2*a@a.T)/((s[:, None]+s[None])/2+1e-6)
adv = F[:, :, 0]; mono = adv[:, :26].std(1)/adv[:, :26].mean(1) < .05
same = (np.abs(adv[:, None]-adv[None]) < 1.5).sum(2); same[np.ix_(mono, mono)] = 0
rel = np.array([[x == y for y in top] for x in top]) | (same > 15) | (tot/52 < .12)
z = sum(WW.values())
def score(i, hid):
    """distance to every design without the hidden letters"""
    L = np.array([k for k, c in enumerate(AL) if c not in hid]); q = dict(CX[i]); q["cls"] = {k: v for k, v in q["cls"].items() if k[0] not in hid}
    X = [dict(x, cls={k: v for k, v in x["cls"].items() if k[0] not in hid}) for x in CX]
    B = blocks([q], X, L); return sum(WW[k]*np.minimum(B[k][0]/SS[k], 4) for k in BL)/z
SEEN = """swis721 adobe constantia liberation candara katex_sansserif katex proxy tekton courier kozuka poplar caladea patua jomhuria carlito
 linux minion""".split()     # targets of the picture and of the earlier trials
rnd = random.Random(20261227); order = [i for i in range(n) if not mono[i] and top[i].lower() not in SEEN and D[i]["style"] != "hand/display"]; rnd.shuffle(order)
bins = {0: [], 1: [], 2: []}; used = set(); chosen = []
SWAP = (6, 11, 12)      # fonts the agent knew by heart; replaced before any estimate, same closeness group
def pick(i):
    hid = rnd.sample("egkmtwxz", 2)+rnd.sample("BDFGJKLMNPRUWXYZ", 2); d = np.where(rel[i], 9, score(i, hid)); m = []; t = set()
    for j in np.argsort(d):
        if top[j] in t or d[j] >= 9: continue
        t.add(top[j]); m.append(int(j))
        if len(m) == 3: break
    if d[m[2]] >= .50: return None                    # no strangers
    b = 0 if d[m[0]] < .23 else 1 if d[m[0]] < .32 else 2
    return b, dict(i=i, hid=hid, match=m, score=[float(d[j]) for j in m], bin=b)
def seal(e): rnd.shuffle(e["match"]); return e
at = 0
while len(chosen) < 12:
    i = order[at]; at += 1
    if top[i] in used: continue
    r = pick(i)
    if r is None or len(bins[r[0]]) == 4: continue
    used.add(top[i]); m0 = r[1]["match"][:]; s0 = dict(zip(m0, r[1]["score"])); seal(r[1]); r[1]["score"] = [s0[j] for j in r[1]["match"]]; bins[r[0]].append(r[1]); chosen.append(r[1])
rnd.shuffle(chosen)
for k in SWAP:
    while True:
        i = order[at]; at += 1
        if top[i] in used: continue
        r = pick(i)
        if r is None or r[0] != chosen[k-1]["bin"]: continue
        used.add(top[i]); s0 = dict(zip(r[1]["match"], r[1]["score"])); seal(r[1]); r[1]["score"] = [s0[j] for j in r[1]["match"]]; chosen[k-1] = r[1]; break
os.makedirs("sealed_eye", exist_ok=True)
pickle.dump(chosen, open("sealed_eye/key.pkl", "wb")); print(len(chosen), "fonts; closeness groups", [len(v) for v in bins.values()])
ix = {c: k for k, c in enumerate(AL)}
with open("eye_table.txt", "w") as f:
    for a, e in enumerate(chosen, 1):
        i = e["i"]; f.write(f"FONT {a}: x-height {D[i]['xh']:.0f}, cap height {D[i]['cap']:.0f}; hidden: {' '.join(e['hid'])}\n")
        for S in (AL[:26], AL[26:]): f.write("  "+"  ".join(f"{c} {F[i,ix[c],0]:.0f}/{F[i,ix[c],1]:.0f}" for c in S if c not in e["hid"])+"\n")
for r in range(3):                                    # one look-alike a round, its numbers scaled to the font
    out = []
    for a, e in enumerate(chosen, 1):
        i, j = e["i"], e["match"][r]; s = []
        for c in e["hid"]:
            o = [ix[x] for x in (AL[:26] if c.islower() else AL[26:]) if x not in e["hid"]]; v = [F[j, ix[c], q]*F[i, o, q].sum()/F[j, o, q].sum() for q in (0, 1)]
            s.append(f"{c} {v[0]:.0f}/{v[1]:.0f}")
        rel3 = [f"{c} {F[j,ix[c],0]*F[i,:,0][[ix[x] for x in 'nouHOE']].sum()/F[j,:,0][[ix[x] for x in 'nouHOE']].sum():.0f}" for c in "nocsaHOESA" if c not in e["hid"]]
        out.append(f"FONT {a}: "+"  ".join(s)+"   | its advances for "+" ".join(rel3))
    open(f"eye_round{r+1}.txt", "w").write("\n".join(out)+"\n")
def word(b, g, k, y, txt, hid=(), num=None, col="black", gap=0, cell=None):
    x = 0
    for c in txt:
        if c == " ": x += 350; continue
        q0, w = g[c]
        if c in hid: b.text(x+300, y+300, c, fontsize=17, color="#c33", ha="center"); b.text(x+300, y-330, "?", fontsize=12, color="#c33", ha="center"); x += 600+gap; continue
        b.add_patch(patch([[(u*k, v*k) for u, v in q] for q in q0], x, fc=col) if y == 0 else patch([[(u*k, v*k+y) for u, v in q] for q in q0], x, fc=col)); x += w*k+gap
for pg in range(3):
    f, ax = plt.subplots(4, 1, figsize=(24, 21))
    for r in range(4):
        a = pg*4+r; e = chosen[a]; i = e["i"]; b = ax[r]; k = 700/D[i]["cap"]
        for y, S in ((1250, AL[:26]), (0, AL[26:])):
            for h in (0, D[i]["xh"]*k if y else 700): b.axhline(y+h, color="#cde", lw=.8, zorder=0)
            word(b, G[i], k, y, S, e["hid"], gap=60)
        b.set_xlim(-900, 20500); b.set_ylim(-380, 2150); b.set_aspect("equal", anchor="W"); b.axis("off"); b.text(-850, 1000, str(a+1), fontsize=26, weight="bold")
    f.subplots_adjust(.003, 0, 1, 1, 0, .02); f.savefig(f"eye_{pg+1}.png", dpi=75); plt.close(f)
f, ax = plt.subplots(24, 2, figsize=(24, 26))
for a, e in enumerate(chosen):
    for r, j in enumerate([e["i"]]+e["match"]):
        b = ax[(a % 6)*4+r, a//6]; col = "#a01010" if r == 0 else "black"; word(b, G[j], 700/D[j]["cap"], 0, "Hamburgefonstiv RSQJ gyk", col=col)
        b.set_xlim(-1500, 14000); b.set_ylim(-270, 820); b.set_aspect("equal", anchor="W"); b.axis("off"); b.text(-1400, 230, f"{a+1}" if r == 0 else f"{a+1}{'ABC'[r-1]}", fontsize=22 if r == 0 else 17, color=col, va="center", weight="bold")
        if r == 0: b.axhline(815, color="#999", lw=1)
f.subplots_adjust(.005, 0, 1, .998, .01, .02); f.savefig("eye_sort.png", dpi=62); print("done")
