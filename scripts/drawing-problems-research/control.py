# The scanner's control: two small fonts with one known problem per glyph, written into the current folder
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import scan
from collections import Counter
from fontTools.fontBuilder import FontBuilder
from fontTools.pens.ttGlyphPen import TTGlyphPen
from fontTools.pens.t2CharStringPen import T2CharStringPen
def path(pen,cs):
    for c in cs:
        pen.moveTo(c[0])
        for s in c[1:]:
            if isinstance(s[0],tuple): (pen.curveTo if len(s)==3 and pen.k=='ps' else pen.qCurveTo)(*s)
            else: pen.lineTo(s)
        pen.closePath()
sq=lambda x,y,w,h,ps: ([(x,y),(x+w,y),(x+w,y+h),(x,y+h)] if ps else [(x,y),(x,y+h),(x+w,y+h),(x+w,y)])
def T(ps):
    S=lambda *a: sq(*a,ps); r=lambda c:c if not ps else [c[0]]+c[:0:-1]
    G={'clean':[S(0,0,300,500)],'hole':[S(0,0,300,500),sq(50,50,100,100,not ps)],
     'double':[r([(0,0),(0,500),(0,500),(300,500),(300,0)])],'tiny':[r([(0,0),(0,500),(3,500),(300,500),(300,0)])],
     'online':[r([(0,0),(0,200),(0,500),(300,500),(300,0)])],'nearly':[r([(0,0),(0,500),(300,502),(300,0)])],'spike':[r([(0,0),(0,500),(300,500),(500,500),(300,500),(300,0)])],
     'turned':[sq(0,0,300,500,not ps)],'hole_same':[S(0,0,300,500),S(50,50,100,100)],'twice':[S(0,0,300,500),S(0,0,300,500)]}
    if ps:
        G['ext']=[[(0,0),(300,0),((300,100),(400,300),(300,500)),(0,500)]]; G['s']=[[(0,0),(300,0),((400,100),(200,300),(300,500)),(0,500)]]
        G['onehandle']=[[(0,0),(300,0),((300,0),(380,300),(300,500)),(0,500)]]; G['kink']=[[(0,0),(300,0),((400,0),(500,100),(500,200)),((510,300),(400,400),(300,400)),(0,400)]]
        G['isline']=[[(0,0),(300,0),((300,0),(300,500),(300,500)),(0,500)]]
    else:
        G['ext']=[[(0,0),(0,500),(300,500),((450,200),(300,0))]]; G['implied']=[[(0,0),(0,400),(100,400),((300,400),(300,0),(100,0))]]
        G['kink']=[[(0,0),(0,400),(200,400),((400,400),(400,200)),((410,0),(200,0))]]
    return G
for ps in (0,1):
    G=T(ps); names=['.notdef']+list(G); fb=FontBuilder(1000,isTTF=not ps); fb.setupGlyphOrder(names); fb.setupCharacterMap({33+i:n for i,n in enumerate(G)}); gl={}
    for n in names:
        pen=T2CharStringPen(600,None) if ps else TTGlyphPen(None); pen.k='ps' if ps else 'tt'; path(pen,G.get(n,[])); gl[n]=pen.getCharString(optimize=False) if ps else pen.glyph(dropImpliedOnCurves=False)
    (fb.setupCFF('c',{},gl,{}) if ps else fb.setupGlyf(gl)); fb.setupHorizontalMetrics({n:(600,0) for n in names}); fb.setupHorizontalHeader(); fb.setupNameTable({}); fb.setupOS2(); fb.setupPost()
    p=f'control.{"otf" if ps else "ttf"}'; fb.save(p); R=scan.scan(p); print(p,R['kind'],R.get('error'))
    for n in G: print('  ',n,[(h[0],h[3],h[4]) for h in R['hits'] if h[1]==n])
