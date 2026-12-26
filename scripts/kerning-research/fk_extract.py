"""Extract letters' side profiles and kerning from installed font files, one Regular per family -> fk_fonts.pkl"""
import sys, os, glob, pickle, string, unicodedata, time
from concurrent.futures import ProcessPoolExecutor
import numpy as np
from fontTools.ttLib import TTFont
from fontTools.pens.recordingPen import DecomposingRecordingPen
L=string.ascii_uppercase+string.ascii_lowercase; ACC=[chr(c) for c in range(0xC0,0x180) if unicodedata.decomposition(chr(c)) and unicodedata.normalize('NFD',chr(c))[0] in L]
def segs(gs,n):
    p=DecomposingRecordingPen(gs); gs[n].draw(p); out=[]; cur=st=None
    for op,a in p.value:
        if op=='moveTo': cur=st=a[0]
        elif op=='lineTo': out.append((cur,a[0])); cur=a[0]
        elif op=='curveTo':
            if len(a)!=3: return None
            t=np.linspace(0,1,9)[1:]; P=np.array([cur,*a],float); q=((1-t)**3)[:,None]*P[0]+(3*t*(1-t)**2)[:,None]*P[1]+(3*t*t*(1-t))[:,None]*P[2]+(t**3)[:,None]*P[3]
            for r in q: out.append((cur,tuple(r))); cur=tuple(r)
        elif op=='qCurveTo':
            pts=list(a)
            if pts[-1] is None: pts=pts[:-1]; pts.append(((pts[0][0]+pts[-1][0])/2,(pts[0][1]+pts[-1][1])/2)); cur=st=pts[-1]
            for i in range(len(pts)-1):
                c=pts[i]; e=pts[i+1] if i==len(pts)-2 else ((c[0]+pts[i+1][0])/2,(c[1]+pts[i+1][1])/2); p0=cur
                for t in (1/6,2/6,3/6,4/6,5/6,1): u=1-t; r=(u*u*p0[0]+2*u*t*c[0]+t*t*e[0],u*u*p0[1]+2*u*t*c[1]+t*t*e[1]); out.append((cur,r)); cur=r
        elif op in('closePath','endPath') and cur!=st: out.append((cur,st)); cur=st
    return out
def one(path):
    try:
        f=TTFont(path,lazy=True); cm=f.getBestCmap() or {}; upm=f['head'].unitsPerEm; nm=f['name']; fam=nm.getDebugName(16) or nm.getDebugName(1); sub=nm.getDebugName(17) or nm.getDebugName(2) or ''
        if any(ord(c) not in cm for c in L): return None
        want={}
        for c in list(L)+ACC:
            if ord(c) in cm: want.setdefault(cm[ord(c)],c)
        k={}
        if 'GPOS' in f:
            gp=f['GPOS'].table; idx=set()
            for fr in (gp.FeatureList.FeatureRecord if gp.FeatureList else []):
                if fr.FeatureTag=='kern': idx.update(fr.Feature.LookupListIndex)
            for i in sorted(idx):
                lk=gp.LookupList.Lookup[i]; seen=set()
                for st in lk.SubTable:
                    if st.LookupType==9: st=st.ExtSubTable
                    if st.__class__.__name__!='PairPos': continue
                    cov=[g for g in st.Coverage.glyphs]
                    if st.Format==1:
                        for g,ps in zip(cov,st.PairSet):
                            if g not in want: continue
                            for pv in ps.PairValueRecord:
                                if pv.SecondGlyph in want and (g,pv.SecondGlyph) not in seen:
                                    seen.add((g,pv.SecondGlyph)); v=getattr(pv.Value1,'XAdvance',0) or 0; q=k.get((g,pv.SecondGlyph),(0,))[0]; k[(g,pv.SecondGlyph)]=(q+v,'p')
                    else:
                        c1,c2=st.ClassDef1.classDefs,st.ClassDef2.classDefs
                        for g in cov:
                            if g not in want: continue
                            rec=st.Class1Record[c1.get(g,0)].Class2Record
                            for h in want:
                                if (g,h) in seen: continue
                                seen.add((g,h)); v=getattr(rec[c2.get(h,0)].Value1,'XAdvance',0) or 0
                                if v: q=k.get((g,h),(0,))[0]; k[(g,h)]=(q+v,('c',i,id(st)%99991,c1.get(g,0),c2.get(h,0)))
        if not k and 'kern' in f:
            for t in f['kern'].kernTables:
                for (a,b),v in getattr(t,'kernTable',{}).items():
                    if a in want and b in want and v: k[(a,b)]=(v,'p')
        K={(want[a],want[b]):(v*1000/upm,s) for (a,b),(v,s) in k.items() if v}
        if sum(1 for a,b in K if a in L and b in L)<25: return None
        gs=f.getGlyphSet(); G={}; ys=np.arange(-250,1001,20)*upm/1000+.37
        for n,c in want.items():
            s=segs(gs,n)
            if not s: continue
            A=np.array(s,float); lo=np.full(len(ys),np.nan); hi=lo.copy()
            for i,y in enumerate(ys):
                m=(A[:,0,1]<=y)!=(A[:,1,1]<=y)
                if m.any():
                    B=A[m]; x=B[:,0,0]+(y-B[:,0,1])*(B[:,1,0]-B[:,0,0])/(B[:,1,1]-B[:,0,1]); lo[i],hi[i]=x.min(),x.max()
            w=gs[n].width; G[c]=((lo*1000/upm).round(1),((w-hi)*1000/upm).round(1))
        return dict(file=os.path.basename(path),fam=fam,sub=sub,K=K,G=G)
    except Exception as e: return ('err',os.path.basename(path),type(e).__name__+str(e)[:60])
import logging; logging.disable(50)
if __name__=='__main__':
    t=time.time(); fs=[p for e in('ttf','otf') for p in glob.glob('C:/Windows/Fonts/*.'+e)]
    with ProcessPoolExecutor(9) as ex: R=list(ex.map(one,fs,chunksize=4))
    er=[r for r in R if isinstance(r,tuple)]; R=[r for r in R if isinstance(r,dict)]
    pickle.dump(R,open(os.path.dirname(os.path.abspath(__file__))+'/fk_fonts.pkl','wb')); print(len(fs),'files',len(R),'with letter kerning',len({r['fam'] for r in R}),'families; errors',len(er),er[:3],'%.0f s'%(time.time()-t))
