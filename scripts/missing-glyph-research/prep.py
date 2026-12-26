"""Pick a lesser-known serif font without naming it, hide h s a R, draw sheets of the rest, dump their outlines."""
import glob, json, os, random, string, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pilot import load, Flat
from fontTools.ttLib import TTFont
from fontTools.pens.recordingPen import DecomposingRecordingPen
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.path import Path
from matplotlib.patches import PathPatch

HID = "hsaR"
KNOWN = """arial times georgia verdana calibri cambria candara consolas constantia corbel segoe tahoma trebuchet courier garamond
palatino book century bodoni gill franklin bahnschrift helvetica sitka microsoft ms malgun yu simsun nsimsun mingliu batang gulim
leelawadee nirmala gadugi ebrima javanese myanmar mv sylfaen lucida comic impact baskerville rockwell perpetua californian
goudy elephant cooper bookman noto roboto open source playfair merriweather lora dejavu liberation gabriola ink bell""".split()
here = os.path.dirname(os.path.abspath(__file__)); D = os.path.join(here, "trial"); S = os.path.join(here, "sealed")
os.makedirs(D, exist_ok=True); os.makedirs(S, exist_ok=True)


def path_of(polys):
    v, c = [], []
    for p in polys:
        v += p + [p[0]]; c += [Path.MOVETO] + [Path.LINETO] * (len(p) - 1) + [Path.CLOSEPOLY]
    return Path(v, c)


def main():
    dirs = [r"C:\Windows\Fonts", os.path.expandvars(r"%LOCALAPPDATA%\Microsoft\Windows\Fonts")]
    files = sorted(f for d in dirs for f in glob.glob(d + r"\*") if f.lower().endswith((".ttf", ".otf")))
    byfam = {}
    for f in files:
        r = load((f, 0))
        if not isinstance(r, dict) or not r["serif"]: continue
        if any(w.lower() in KNOWN for w in r["fam"].split()[:2]): continue
        t = TTFont(f)
        if not 350 <= t["OS/2"].usWeightClass <= 500 or t["head"].macStyle & 1: continue
        cm = t.getBestCmap()
        if not all(ord(c) in cm for c in "0123456789.,;:!?&()"): continue
        byfam.setdefault(r["fam"], f)
    print("candidates:", len(byfam))
    f = byfam[random.Random(20261226).choice(sorted(byfam))]
    json.dump({"file": f}, open(os.path.join(S, "font.json"), "w"))
    t = TTFont(f); cm = t.getBestCmap(); gs = t.getGlyphSet(); k = 1000 / t["head"].unitsPerEm
    chars = [c for c in string.ascii_uppercase + string.ascii_lowercase + string.digits + ".,;:!?'\"()[]{}-–—/&@#$%*+=<>‘’“”†‡§¶" if ord(c) in cm]
    data, polys = {}, {}
    for c in chars:
        g = gs[cm[ord(c)]]; rec = DecomposingRecordingPen(gs); g.draw(rec); pen = Flat(gs); g.draw(pen)
        P = [[(x * k, y * k) for x, y in q] for q in pen.polys]
        ops = [[op, [[round(x * k, 1), round(y * k, 1)] for x, y in a if True]] if None not in a else [op, "implied"] for op, a in rec.value]
        data[c] = {"adv": round(g.width * k, 1), "ops": ops}; polys[c] = P
    json.dump({c: {"data": data[c], "polys": polys[c]} for c in HID}, open(os.path.join(S, "originals.json"), "w"))
    json.dump({c: {"data": data[c], "polys": polys[c]} for c in chars if c not in HID}, open(os.path.join(D, "known.json"), "w"))
    show = [c for c in chars if c not in HID]
    H = [y for p in polys["H"] for x, y in p]; X = [y for p in polys["x"] for x, y in p]
    lines = (0, max(X), max(H))
    groups = [[c for c in show if c in string.ascii_uppercase], [c for c in show if c in string.ascii_lowercase],
              [c for c in show if c in string.digits], [c for c in show if not c.isalnum()]]
    n = 0
    for g, per in zip(groups, (6, 6, 5, 16)):
        for i in range(0, len(g), per):
            part = g[i:i + per]; cols = 3 if per < 10 else 6; rows = -(-len(part) // cols)
            fig, ax = plt.subplots(rows, cols, figsize=(5 * cols if per < 10 else 2.6 * cols, 5 * rows if per < 10 else 2.8 * rows), squeeze=False)
            for a in ax.flat: a.axis("off")
            for a, c in zip(ax.flat, part):
                adv = data[c]["adv"]
                for y in lines: a.axhline(y, color="#c44", lw=.6)
                for x in (0, adv): a.axvline(x, color="#48c", lw=.6)
                if polys[c]: a.add_patch(PathPatch(path_of(polys[c]), fc="black", lw=0))
                m = max(adv, 1050) / 2; a.set_xlim(adv / 2 - m, adv / 2 + m); a.set_ylim(-300, 850 if max(H) < 780 else 1000); a.set_aspect("equal")
                a.set_title(f"{c}   adv {adv:.0f}", fontsize=10)
            n += 1; fig.tight_layout(); fig.savefig(os.path.join(D, f"sheet{n}.png"), dpi=70); plt.close(fig)
    print("sheets", n, "glyphs shown", len(show), "x-height", lines[1], "cap", lines[2], "quadratic", "glyf" in t)


if __name__ == "__main__": main()
