"""Read letter-pair kerning from font files (GPOS PairPos, format 1 and 2). Research helper, read-only."""
import sys, glob, os, string
from fontTools.ttLib import TTFont

LETTERS = set(string.ascii_letters)


def load(path):
    f = TTFont(path, lazy=True, fontNumber=0)
    return f


def kern_lookups(f):
    if "GPOS" not in f:
        return []
    gpos = f["GPOS"].table
    idx = set()
    for fr in gpos.FeatureList.FeatureRecord:
        if fr.FeatureTag == "kern":
            idx.update(fr.Feature.LookupListIndex)
    out = []
    for i in sorted(idx):
        lk = gpos.LookupList.Lookup[i]
        for st in lk.SubTable:
            if lk.LookupType == 9:
                st = st.ExtSubTable
            if st.LookupType if hasattr(st, "LookupType") else True:
                out.append(st)
    return out


def pairs(f):
    """Return (flat, classes) where flat={(l,r):v} for glyph-name pairs (first lookup wins) and
    stats about class use. Values are xAdvance of the first glyph."""
    cmap = f.getBestCmap()
    g2c = {}
    for c, g in cmap.items():
        g2c.setdefault(g, c)
    flat = {}
    nclass = 0
    npair1 = 0
    for st in kern_lookups(f):
        if st.__class__.__name__ != "PairPos":
            continue
        cov = st.Coverage.glyphs
        if st.Format == 1:
            for g1, ps in zip(cov, st.PairSet):
                for pv in ps.PairValueRecord:
                    v = pv.Value1.XAdvance if pv.Value1 and hasattr(pv.Value1, "XAdvance") else 0
                    npair1 += 1
                    flat.setdefault((g1, pv.SecondGlyph), v)
        elif st.Format == 2:
            cd1 = st.ClassDef1.classDefs
            cd2 = st.ClassDef2.classDefs
            # members per class
            m1 = {}
            for g in cov:
                m1.setdefault(cd1.get(g, 0), []).append(g)
            gl2 = f.getGlyphOrder()
            m2 = {}
            for g in gl2:
                m2.setdefault(cd2.get(g, 0), []).append(g)
            nclass += 1
            for c1, rec in enumerate(st.Class1Record):
                for c2, r2 in enumerate(rec.Class2Record):
                    v = r2.Value1.XAdvance if r2.Value1 and hasattr(r2.Value1, "XAdvance") else 0
                    if not v:
                        continue
                    for a in m1.get(c1, []):
                        for b in m2.get(c2, []):
                            flat.setdefault((a, b), v)
    return flat, nclass, npair1


def letter_pairs(f, flat):
    cmap = f.getBestCmap()
    g2c = {}
    for c, g in cmap.items():
        g2c.setdefault(g, c)
    out = {}
    for (a, b), v in flat.items():
        ca, cb = g2c.get(a), g2c.get(b)
        if ca is None or cb is None:
            continue
        if chr(ca) in LETTERS and chr(cb) in LETTERS:
            out[(chr(ca), chr(cb))] = v
    return out
