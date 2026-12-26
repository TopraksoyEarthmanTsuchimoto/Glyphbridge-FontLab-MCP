"""Pick a sans, an italic and a heavy/decorative font blind; hide letters; sheets and outlines of the rest."""
import glob, json, os, random, string
from multiprocessing import Pool
from fontTools.ttLib import TTFont
from fontTools.pens.recordingPen import DecomposingRecordingPen, RecordingPen
from fontTools.pens.qu2cuPen import Qu2CuPen
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from pilot import Flat, row, length
from prep import KNOWN, path_of, PathPatch, here
ABC = string.ascii_uppercase + string.ascii_lowercase
CHARS = ABC + string.digits + ".,;:!?'\"()[]{}-–/&@#$%*+=“”§¶ß"
HID = {"sans": "asGk", "italic": "asRg", "display": "aseB"}
USED = "kaiti"


def info(f):
    try:
        t = TTFont(f); cm = t.getBestCmap(); fam = t["name"].getBestFamilyName() or ""
        if not all(ord(c) in cm for c in ABC + "0123456789.,;:!?&()"): return None
        low = (fam + " " + os.path.basename(f)).lower()
        if t["post"].isFixedPitch or USED in low or any(w.lower() in KNOWN for w in fam.split()[:2]): return None
        gs = t.getGlyphSet(); k = 1000 / t["head"].unitsPerEm; P = {}
        for c in "lnxH":
            p = Flat(gs); gs[cm[ord(c)]].draw(p); P[c] = [[(x * k, y * k) for x, y in q] for q in p.polys]
        top = lambda c: max(y for q in P[c] for x, y in q)
        if not .3 < top("x") / top("H") < .9: return None
        # small letters must be small-letter shaped: l one stroke, n two
        m = top("x") * .45
        if len(row(P["n"], m)) != 2 or len(row(P["l"], m)) != 1: return None
        serif = length(row(P["l"], top("l") * .02)) > 1.6 * length(row(P["l"], m))
        ital = abs(t["post"].italicAngle) > 3; w = t["OS/2"].usWeightClass; pan = t["OS/2"].panose.bFamilyType
        kind = "display" if (pan in (3, 4) or w >= 800) and not ital else "italic" if ital and serif | (pan == 2) and w <= 500 else "sans" if not serif and not ital and 350 <= w <= 500 else None
        return (kind, fam, f)
    except Exception: return None


def make(kind, f):
    t = TTFont(f); cm = t.getBestCmap(); gs = t.getGlyphSet(); k = 1000 / t["head"].unitsPerEm; hid = HID[kind]
    data = {}
    for c in CHARS:
        if ord(c) not in cm: continue
        g = gs[cm[ord(c)]]; rec = DecomposingRecordingPen(gs); g.draw(rec); fl = Flat(gs); g.draw(fl)
        out = RecordingPen()
        try: rec.replay(Qu2CuPen(out, max_err=1.0 / k, all_cubic=True)) if "glyf" in t else rec.replay(out)
        except Exception: out = rec
        s = []
        for op, a in out.value:
            if op in ("moveTo", "lineTo", "curveTo"): s.append(op[0].upper() + " " + " ".join(f"{x*k:.0f},{y*k:.0f}" for x, y in a))
            elif op == "closePath": s.append("Z")
        data[c] = {"adv": round(g.width * k), "polys": [[(x * k, y * k) for x, y in q] for q in fl.polys], "d": " ".join(s)}
    D = os.path.join(here, "trial_" + kind); os.makedirs(D, exist_ok=True)
    json.dump({c: v for c, v in data.items() if c not in hid}, open(os.path.join(D, "known.json"), "w"))
    json.dump({"file": f, "glyphs": {c: data[c] for c in hid}}, open(os.path.join(here, "sealed", kind + ".json"), "w"))
    Y = lambda c, fn: fn(y for q in data[c]["polys"] for x, y in q)
    lines = (0, Y("x", max), Y("H", max)); show = [c for c in data if c not in hid]
    lo = min(Y(c, min) for c in "pyjQ" if c in show) - 30; hi = max(Y(c, max) for c in "lbdHf" if c in show) + 40
    for n, (part, cols) in enumerate((([c for c in show if c in string.ascii_uppercase], 7), ([c for c in show if c in string.ascii_lowercase], 7), ([c for c in show if c not in ABC], 9)), 1):
        rows = -(-len(part) // cols); half = max(500, max(data[c]["adv"] for c in part) / 2 + 20) if cols == 7 else 420
        fig, ax = plt.subplots(rows, cols, figsize=(20, 20 / cols * rows * (hi - lo) / (2 * half) + .25 * rows), squeeze=False)
        for a in ax.flat: a.axis("off")
        for a, c in zip(ax.flat, part):
            adv = data[c]["adv"]
            for y in lines: a.axhline(y, color="#c44", lw=.6)
            for x in (0, adv): a.axvline(x, color="#48c", lw=.6)
            if data[c]["polys"]: a.add_patch(PathPatch(path_of(data[c]["polys"]), fc="black", lw=0))
            a.set_xlim(adv / 2 - half, adv / 2 + half); a.set_ylim(lo, hi); a.set_aspect("equal"); a.set_title(f"{c} {adv}", fontsize=9, pad=1)
        fig.subplots_adjust(0, 0, 1, .97, .01, .08); fig.savefig(os.path.join(D, f"sheet{n}.png"), dpi=75); plt.close(fig)
    return kind, [round(v) for v in lines], len(show)


if __name__ == "__main__":
    dirs = [r"C:\Windows\Fonts", os.path.expandvars(r"%LOCALAPPDATA%\Microsoft\Windows\Fonts")]
    files = sorted(f for d in dirs for f in glob.glob(d + r"\*") if f.lower().endswith((".ttf", ".otf")))
    with Pool(8) as p:
        R = [r for r in p.map(info, files, chunksize=4) if r and r[0]]
        jobs = []
        for i, kind in enumerate(HID):
            fams = {}
            for kd, fam, f in R:
                if kd == kind: fams.setdefault(fam, f)
            print(kind, "candidates", len(fams))
            if fams: jobs.append((kind, fams[random.Random(7000 + i).choice(sorted(fams))]))
        for r in p.starmap(make, jobs): print(r)
