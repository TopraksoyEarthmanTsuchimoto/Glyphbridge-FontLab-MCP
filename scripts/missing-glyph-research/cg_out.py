"""Outlines in short: cg_out.py 3:kxa = visible (ASCII) letters of test font 3; 3A:ждя = the same letters of its similar font A (stage 2 only)."""
import pickle,sys
from fontTools.ttLib import TTFont
from fontTools.pens.recordingPen import DecomposingRecordingPen
from fontTools.pens.basePen import decomposeQuadraticSegment
sys.stdout.reconfigure(encoding="utf-8")
K=pickle.load(open("sealed_cg/key.pkl","rb")); R=pickle.load(open("cg.pkl","rb"))
for arg in sys.argv[1:]:
    n,L=arg.split(":"); e=K[int(n.rstrip("AB"))-1]; i=e["i"] if n.isdigit() else e["match"]["AB".index(n[-1])]; t=TTFont(R[i][2]); gs=t.getGlyphSet(); cm=t.getBestCmap(); k=1000/t["head"].unitsPerEm; print("FONT",n)
    for c in L:
        if n.isdigit() and ord(c)>126: print(c,"HIDDEN"); continue
        g=gs[cm[ord(c)]]; r=DecomposingRecordingPen(gs); g.draw(r); s=""; cur=None; f=lambda p:f"{p[0]*k:.0f},{p[1]*k:.0f}"
        for o,a in r.value:
            if o=="qCurveTo":
                if a[-1] is None: a=list(a[:-1]); m=((a[-1][0]+a[0][0])/2,(a[-1][1]+a[0][1])/2); cur=m; s+="M "+f(m)+" "; a=a+[m]
                for q,p in decomposeQuadraticSegment(a): s+="Q "+f(q)+" "+f(p)+" "; cur=p
            else: s+={"moveTo":"M","lineTo":"L","curveTo":"C","closePath":"Z","endPath":"Z"}[o]+" "+" ".join(map(f,a))+" "; cur=a[-1] if a else cur
        print(f"{c} adv {g.width*k:.0f}: {s}")
