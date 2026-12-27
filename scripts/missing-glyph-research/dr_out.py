import pickle,sys
from fontTools.ttLib import TTFont
from fontTools.pens.recordingPen import DecomposingRecordingPen
from fontTools.pens.qu2cuPen import Qu2CuPen
from fontTools.pens.transformPen import TransformPen
K=pickle.load(open("sealed_dr/key.pkl","rb"))
for arg in sys.argv[1:]:
    n,L=arg.split(":"); e=K[int(n)-1]; t=TTFont(e["file"]); gs=t.getGlyphSet(); cm=t.getBestCmap(); k=1000/t["head"].unitsPerEm; print("FONT",n)
    for c in L:
        if c in e["hid"]: print(c,"HIDDEN"); continue
        g=gs[cm[ord(c)]]; r=DecomposingRecordingPen(gs); p=TransformPen(Qu2CuPen(r,1.0/k,all_cubic=True) if "glyf" in t else r,(k,0,0,k,0,0)); q=TransformPen(r,(1,0,0,1,0,0)); g.draw(p); s=""
        for o,a in r.value:
            if o=="qCurveTo": s+="Q "+" ".join("%.0f,%.0f"%z for z in a if z)+" "; continue
            s+={"moveTo":"M ","lineTo":"L ","curveTo":"C ","closePath":"Z ","endPath":"Z "}[o]+" ".join(f"{x:.0f},{y:.0f}" for x,y in a)+" "
        print(f"{c} adv {g.width*k:.0f}: {s}")
