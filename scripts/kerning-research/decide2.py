"""Draw the current and the proposed suggestion beside the designer's kerning (Arial), and check the big kerns."""
import sys, io, contextlib
sys.path.insert(0, ".")
with contextlib.redirect_stdout(io.StringIO()):
    exec(open("suggest.py", encoding="utf-8").read().split("FT = {fn: features(fn)")[0])
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.path import Path
from matplotlib.patches import PathPatch
from matplotlib.transforms import Affine2D
from fontTools.pens.basePen import BasePen

IDX = lambda a, b: L52.index(a) * 52 + L52.index(b)
DIAG = np.array([i * 52 + i for i in range(52)])


def rules(F):
    out = {}
    for key, scale, name in (("mean", 1.0, "today"), ("low", 0.25, "new")):
        d = F[key][DIAG] + F["v"][DIAG]
        t = ((d[:, None] + d[None, :]) / 2).ravel()
        out[name] = np.round(np.nan_to_num(scale * (t - F[key])))
    return out


# ---- big and small kerns, 11 test families ----
rows = {}
for fn in TEST:
    F = features(fn); R = rules(F); v = F["v"]
    for label, mask in (("big (-60 or tighter)", v <= -60), ("small (-30 to -1)", (v < 0) & (v >= -30))):
        if mask.sum() < 3: continue
        for n, s in R.items():
            rows.setdefault((label, n), []).append((np.median(s[mask] / v[mask]), np.median(np.abs(s[mask] - v[mask])), mask.sum()))
print("11 families: share of the designer's value that each rule applies (median), and median error per 1000")
for (label, n), a in sorted(rows.items()):
    a = np.array(a)
    print(f"  {label:22} {n:6} share {a[:,0].mean():.2f}  error {a[:,1].mean():5.1f}   ({len(a)} fonts, {int(a[:,2].sum())} pairs)")

# ---- picture: Arial ----
PAIRS = ["AV", "To", "LT", "Yo", "Wa", "PA", "TH", "oc"]
import os
FENIX = next(p for p in (D + "Fenix-Regular.ttf", os.path.expandvars(r"%LOCALAPPDATA%\Microsoft\Windows\Fonts\Fenix-Regular.ttf")) if os.path.exists(p))
F = features("arial.ttf"); R = rules(F)
f = load(D + "arial.ttf"); gs = f.getGlyphSet(); cmap = f.getBestCmap(); upm = f["head"].unitsPerEm


class Mpl(BasePen):
    def __init__(self, g):
        super().__init__(g); self.v = []; self.c = []

    def _moveTo(self, p): self.v.append(p); self.c.append(Path.MOVETO)

    def _lineTo(self, p): self.v.append(p); self.c.append(Path.LINETO)

    def _curveToOne(self, a, b, c): self.v += [a, b, c]; self.c += [Path.CURVE4] * 3

    def _qCurveToOne(self, a, c): self.v += [a, c]; self.c += [Path.CURVE3] * 2

    def _closePath(self): self.v.append((0, 0)); self.c.append(Path.CLOSEPOLY)


PATHS = {}
def path(ch):
    if ch not in PATHS:
        pen = Mpl(gs); gs[cmap[ord(ch)]].draw(pen); PATHS[ch] = (Path(pen.v, pen.c), f["hmtx"][cmap[ord(ch)]][0])
    return PATHS[ch]


def word(ax, pair, kern, x, y):
    a, b = pair
    pre = "HH" if a.isupper() else "nn"
    post = "HH" if b.isupper() else "nn"
    text = pre + pair + post
    for i, ch in enumerate(text):
        p, adv = path(ch)
        ax.add_patch(PathPatch(p, transform=Affine2D().translate(x, y) + ax.transData, facecolor="#111111" if i in (2, 3) else "#b4b4b4", linewidth=0))
        x += adv + (kern if i == 2 else 0)


COLS = [("no kerning", None), ("Arial's designer", "designer"), ("today's rule", "today"), ("new rule", "new")]
colw, rowh = 4.9 * upm, 1.22 * upm
fig = plt.figure(figsize=(13, 9.4), dpi=110)
ax = fig.add_axes([0, 0, 1, 1]); ax.set_aspect("equal"); ax.axis("off")
x0 = 0.75 * upm
for j, (title, _) in enumerate(COLS):
    ax.text(x0 + j * colw + 0.1 * upm, 0.95 * upm, title, fontsize=15, fontweight="bold", color="#111111")
for i, pair in enumerate(PAIRS):
    y = -(i + 0.25) * rowh
    ax.text(0.05 * upm, y + 0.25 * upm, pair, fontsize=15, color="#555555")
    k = IDX(pair[0], pair[1])
    for j, (_, key) in enumerate(COLS):
        val = 0 if key is None else (F["v"][k] if key == "designer" else R[key][k])
        word(ax, pair, round(val * upm / 1000), x0 + j * colw, y)
        if key is not None:
            ax.text(x0 + j * colw + 0.1 * upm, y - 0.30 * upm, f"{int(round(val)):+d}" if round(val) else "0", fontsize=11, color="#555555")
ax.set_xlim(0, x0 + 4 * colw); ax.set_ylim(-(len(PAIRS) - 0.25) * rowh - 0.4 * upm, 1.3 * upm)
fig.savefig("arial_rules.png", facecolor="white")
print("Arial (per 1000):", " | ".join(f"{p} designer {int(round(F['v'][IDX(*p)]))}, today {int(R['today'][IDX(*p)])}, new {int(R['new'][IDX(*p)])}" for p in PAIRS))

# ---- Fenix: the case of record 2994 ----
_load = load
FN = FENIX
def features_path(p):
    global D
    old = D; D = os.path.dirname(p) + "\\"
    try:
        return features(os.path.basename(p))
    finally:
        D = old
FF = features_path(FN)
H = FF["mean"][IDX("H", "H")] + FF["v"][IDX("H", "H")]; O = FF["mean"][IDX("O", "O")] + FF["v"][IDX("O", "O")]
print("copy, today's rule, references H-H and O-O, target %.1f:" % ((H + O) / 2),
      {p: int(np.round((H + O) / 2 - FF["mean"][IDX(*p)])) for p in ("WA", "AV", "VE")})
RF = rules(FF)
print("Fenix, self-pair references:", " | ".join(f"{p} designer {int(round(FF['v'][IDX(*p)]))}, today {int(RF['today'][IDX(*p)])}, new {int(RF['new'][IDX(*p)])}" for p in ("WA", "AV")))
fb = _load(FN); gs = fb.getGlyphSet(); cmap = fb.getBestCmap(); upm = fb["head"].unitsPerEm; f = fb; PATHS.clear()
F = FF; R = RF
colw = 4.9 * upm; rowh = 1.22 * upm; x0 = 0.75 * upm
fig = plt.figure(figsize=(13, 2.9), dpi=110)
ax = fig.add_axes([0, 0, 1, 1]); ax.set_aspect("equal"); ax.axis("off")
for j, (title, _) in enumerate(COLS):
    ax.text(x0 + j * colw + 0.1 * upm, 0.95 * upm, title.replace("Arial's", "Fenix's"), fontsize=15, fontweight="bold", color="#111111")
for i, pair in enumerate(("WA", "AV")):
    y = -(i + 0.25) * rowh
    ax.text(0.05 * upm, y + 0.25 * upm, pair, fontsize=15, color="#555555")
    k = IDX(pair[0], pair[1])
    for j, (_, key) in enumerate(COLS):
        val = 0 if key is None else (F["v"][k] if key == "designer" else R[key][k])
        word(ax, pair, round(val * upm / 1000), x0 + j * colw, y)
        if key is not None:
            ax.text(x0 + j * colw + 0.1 * upm, y - 0.30 * upm, f"{int(round(val)):+d}" if round(val) else "0", fontsize=11, color="#555555")
ax.set_xlim(0, x0 + 4 * colw); ax.set_ylim(-1.75 * rowh, 1.3 * upm)
fig.savefig("fenix_rules.png", facecolor="white")
