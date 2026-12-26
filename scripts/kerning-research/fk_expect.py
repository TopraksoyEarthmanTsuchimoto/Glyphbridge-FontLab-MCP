"""Expected reply of find_forgotten_kerning from the font file: missed pairs of A-Z a-z, and every accented letter of the font against them."""
import sys; from fk_rule import *
from fontTools.ttLib import TTFont
if __name__=='__main__':
    for fn in sys.argv[1:]:
        f=TTFont('C:/Windows/Fonts/'+fn); cm=f.getBestCmap(); upm=f['head'].unitsPerEm; r=next(x for x in pickle.load(open(H+'/fk_fonts.pkl','rb')) if x['file']==fn); l,DR,DL,K=prep(r); F=miss(K,DR,DL,l,how='sum')
        acc=[c for c in cm if (lambda n:len(n)>1 and n[0] in L and all(unicodedata.category(x)=='Mn' for x in n[1:]) and '\u031b' not in n)(unicodedata.normalize('NFD',chr(c)))]
        kern={}
        if 'GPOS' in f:
            pass
        want={cm[ord(c)] for c in L}|{cm[c] for c in acc}
        if 'kern' in f and fn=='arial.ttf':
            for t in f['kern'].kernTables: kern.update({k:v for k,v in t.kernTable.items() if k[0] in want and k[1] in want and v})
        else:
            gp=f['GPOS'].table; idx={i for fr in gp.FeatureList.FeatureRecord if fr.FeatureTag=='kern' for i in fr.Feature.LookupListIndex}
            for i in sorted(idx):
                seen=set()
                for st in gp.LookupList.Lookup[i].SubTable:
                    st=getattr(st,'ExtSubTable',st)
                    if st.__class__.__name__!='PairPos': continue
                    if st.Format==1:
                        for g,ps in zip(st.Coverage.glyphs,st.PairSet):
                            for pv in ps.PairValueRecord:
                                p=(g,pv.SecondGlyph)
                                if p[0] in want and p[1] in want and p not in seen: seen.add(p); kern[p]=kern.get(p,0)+(getattr(pv.Value1,'XAdvance',0) or 0)
                    else:
                        c1,c2=st.ClassDef1.classDefs,st.ClassDef2.classDefs
                        for g in st.Coverage.glyphs:
                            if g not in want: continue
                            for h in want:
                                if (g,h) not in seen: seen.add((g,h)); kern[(g,h)]=kern.get((g,h),0)+(getattr(st.Class1Record[c1.get(g,0)].Class2Record[c2.get(h,0)].Value1,'XAdvance',0) or 0)
        kern={p:v for p,v in kern.items() if v}; rows=[]
        for c in acc:
            b=cm[ord(unicodedata.normalize('NFD',chr(c))[0])]
            for s in(0,1):
                P=[p for p in kern if p[s]==b and p[1-s] in {cm[ord(x)] for x in L}]; m=[p for p in P if ((cm[c],p[1]) if s==0 else (p[0],cm[c])) not in kern]
                if m: rows.append((chr(c),'LR'[s],len(m),len(P)))
        print(fn,'units',upm,'| pairs kerned',len([1 for p in kern if p[0] in {cm[ord(x)] for x in L} and p[1] in {cm[ord(x)] for x in L}]),'| missed',len(F),[(a+b,round(v[0]*upm/1000),v[1]) for (a,b),v in sorted(F.items(),key=lambda x:-abs(x[1][0]))[:8]],'| accented letters',len(acc),'lines',len(rows),'whole',sum(x[2]==x[3] for x in rows),rows[:6])
        json=__import__('json'); json.dump(dict(missed={a+b:[v[0]*upm/1000,v[1],[x[3][0]+x[3][1] for x in v[2]]] for (a,b),v in F.items()},rows=rows),open(H+'/fk_expect_%s.json'%fn[:5].lower(),'w'))
