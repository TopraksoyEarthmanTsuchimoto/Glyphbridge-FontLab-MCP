"""Six fonts blind, in three pairs; a coin decides which of a pair rehearses. h = hidden, r = held back for rehearsal."""
import glob, json, os, random, string
from multiprocessing import Pool
import prep2
from prep2 import *
from prep import KNOWN
SET = {"serif": ("asR", "cP"), "sans": ("geS", "cG"), "italic": ("akS", "uC")}
SEEN = ["kaiti", "kozgo", "kozuka", "hebrew", "poplar", "heiti", "adobe"]


def kind6(f):
    try:
        t = TTFont(f); cm = t.getBestCmap(); fam = t["name"].getBestFamilyName() or ""
        if not all(ord(c) in cm for c in ABC + "0123456789.,;:!?&()"): return None
        low = (fam + " " + os.path.basename(f)).lower()
        if t["post"].isFixedPitch or any(u in low for u in SEEN) or any(w.lower() in KNOWN for w in fam.split()[:2]): return None
        gs = t.getGlyphSet(); k = 1000 / t["head"].unitsPerEm; P = {}
        for c in "lnxHOo":
            p = Flat(gs); gs[cm[ord(c)]].draw(p); P[c] = [[(x * k, y * k) for x, y in q] for q in p.polys]
        top = lambda c: max(y for q in P[c] for x, y in q); m = top("x") * .45
        if not .3 < top("x") / top("H") < .9 or len(row(P["n"], m)) != 2 or len(row(P["l"], m)) != 1: return None
        serif = length(row(P["l"], top("l") * .02)) > 1.6 * length(row(P["l"], m)); ital = abs(t["post"].italicAngle) > 3
        g = lambda c: round(gs[cm[ord(c)]].width * k)
        return ("italic" if ital else "serif" if serif else "sans", fam, f, tuple(g(c) for c in "nohdHOxe"))
    except Exception: return None


def make6(n, kind, f):
    prep2.HID["f%d" % n] = "".join(SET[kind]); r = prep2.make("f%d" % n, f); h = SET[kind]
    s = os.path.join(here, "sealed", "f%d.json" % n); d = json.load(open(s)); d["reh"] = {c: d["glyphs"].pop(c) for c in h[1]}
    json.dump({"file": d["file"], "glyphs": d["glyphs"]}, open(s, "w")); json.dump(d["reh"], open(os.path.join(here, "sealed", "f%d_reh.json" % n), "w"))
    return n, kind, r[1], r[2], "hidden " + h[0], "held back " + h[1]


if __name__ == "__main__":
    dirs = [r"C:\Windows\Fonts", os.path.expandvars(r"%LOCALAPPDATA%\Microsoft\Windows\Fonts")]
    files = sorted(f for d in dirs for f in glob.glob(d + r"\*") if f.lower().endswith((".ttf", ".otf")))
    rnd = random.Random(611); jobs, arm, used = [], {}, set()
    with Pool(8) as p:
        R = [r for r in p.map(kind6, files, chunksize=4) if r]; n = 0
        for kind in SET:
            fams = {}
            for kd, fam, f, w in R:
                if kd == kind: fams.setdefault(fam, (f, w))
            names = sorted(fams); rnd.shuffle(names); two = []
            for fam in names:
                f, w = fams[fam]
                if fam.split()[0].lower() in used or any(w == fams[z][1] for z in two): continue
                two.append(fam); used.add(fam.split()[0].lower())
                if len(two) == 2: break
            print(kind, "candidates", len(names)); coin = rnd.random() < .5
            for j, fam in enumerate(two):
                n += 1; jobs.append((n, kind, fams[fam][0])); arm[n] = "rehearse" if (j == 0) == coin else "look"
        for r in p.starmap(make6, jobs): print(r, arm[r[0]])
    json.dump(arm, open("arms.json", "w"))
