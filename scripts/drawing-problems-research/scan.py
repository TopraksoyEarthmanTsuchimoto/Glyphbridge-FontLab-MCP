# Read-only: counts possible drawing problems in the installed Windows fonts, outside FontLab; sizes in 1/1000 em. See README.md.
# python scan.py [glyphs per font, default 500]   writes scan.json into the current folder
import glob,os,sys,json,math,time,logging
from concurrent.futures import ProcessPoolExecutor
logging.disable(50)
CAP=int(sys.argv[1]) if sys.argv[1:2] and sys.argv[1].isdigit() else 500
def files():
    out=[]
    for d in ('C:/Windows/Fonts',os.path.expandvars('%LOCALAPPDATA%/Microsoft/Windows/Fonts').replace('\\','/')):
        out+=[p for p in glob.glob(d+'/*') if p.lower().endswith(('.ttf','.otf','.ttc','.otc'))]
    return sorted(out)
def bez(ps,t):
    while len(ps)>1: ps=[(a[0]+(b[0]-a[0])*t,a[1]+(b[1]-a[1])*t) for a,b in zip(ps,ps[1:])]
    return ps[0]
def turns(ps,ax):
    v=[p[ax] for p in ps]
    if len(v)==3:
        d=v[0]-2*v[1]+v[2]; r=[(v[0]-v[1])/d] if d else []
    else:
        a=-v[0]+3*v[1]-3*v[2]+v[3]; b=2*(v[0]-2*v[1]+v[2]); c=v[1]-v[0]
        if abs(a)<1e-9: r=[-c/b] if b else []
        else:
            q=b*b-4*a*c
            r=[] if q<=0 else [(-b-math.sqrt(q))/2/a,(-b+math.sqrt(q))/2/a]
    return [t for t in r if 1e-6<t<1-1e-6]
def ang(u,v):
    if not(u[0] or u[1]) or not(v[0] or v[1]): return None
    return abs(math.degrees(math.atan2(u[0]*v[1]-u[1]*v[0],u[0]*v[0]+u[1]*v[1])))
def glyf_contours(g,n):
    gl=g[n]
    if gl.numberOfContours<=0: return []
    s=0; out=[]
    for e in gl.endPtsOfContours:
        pts=[(tuple(gl.coordinates[i]),gl.flags[i]&1) for i in range(s,e+1)]; s=e+1
        if len(pts)<2: out.append(('few',len(pts),[])); continue
        full=[]
        for i,(p,on) in enumerate(pts):
            q,qon=pts[i-1]
            if not on and not qon: full.append((((p[0]+q[0])/2,(p[1]+q[1])/2),2))
            full.append((p,on))
        k=next((i for i,x in enumerate(full) if x[1]),None)
        if k is None: continue
        full=full[k:]+full[:k]; full.append(full[0]); seg=[]; i=0
        while i<len(full)-1:
            if full[i+1][1]: seg.append(([full[i][0],full[i+1][0]],full[i][1],full[i+1][1])); i+=1
            else: seg.append(([full[i][0],full[i+1][0],full[i+2][0]],full[i][1],full[i+2][1])); i+=2
        out.append(('ok',len(pts),seg))
    return out
def cff_contours(gs,n):
    from fontTools.pens.recordingPen import RecordingPen
    pen=RecordingPen(); gs[n].draw(pen); out=[]; seg=[]; cur=st=None
    for op,a in pen.value:
        if op=='moveTo': st=cur=a[0]; seg=[]
        elif op=='lineTo': seg.append(([cur,a[0]],1,1)); cur=a[0]
        elif op=='curveTo': seg.append(([cur,*a],1,1)); cur=a[-1]
        elif op in('closePath','endPath'):
            if cur!=st: seg.append(([cur,st],1,1))
            if seg: out.append(('ok',len(seg),seg))
    return out
def scan(p):
    from fontTools.ttLib import TTFont,TTCollection
    t0=time.time(); R={'file':os.path.basename(p),'hits':[], 'segs':0,'curves':0,'glyphs':0,'contours':0}
    try:
        f=TTCollection(p,lazy=True).fonts[0] if p.lower().endswith('c') else TTFont(p,lazy=True)
        R['kind']='tt' if 'glyf' in f else 'ps' if 'CFF ' in f else None
        if not R['kind']: return R
        R['var']='fvar' in f; u=1000/f['head'].unitsPerEm; R['upm']=f['head'].unitsPerEm; order=f.getGlyphOrder(); cm=f.getBestCmap() or {}
        base=[cm[c] for c in list(range(33,127))+list(range(0xC0,0x180)) if c in cm]; rest=[n for n in order if n not in set(base)]
        k=max(0,CAP-len(base)); step=max(1,len(rest)/k) if k else 0
        names=base+[rest[int(i*step)] for i in range(min(k,len(rest)))]
        g=f['glyf'] if R['kind']=='tt' else f.getGlyphSet(); seen=set()
    except Exception as e: R['error']=repr(e)[:80]; return R
    H=R['hits']
    for n in names:
        try: cs=glyf_contours(g,n) if R['kind']=='tt' else cff_contours(g,n)
        except Exception as e: R['bad']=R.get('bad',0)+1; continue
        if not cs: continue
        R['glyphs']+=1; polys=[]; keys=[]
        for ci,(st,npts,seg) in enumerate(cs):
            if st=='few': H.append(('few_nodes',n,ci,None,npts)); polys.append(None); continue
            o=seg[0][0][0]; key=tuple((round(x-o[0],2),round(y-o[1],2)) for s in seg for x,y in s[0]); akey=(o,key)
            if akey in keys: H.append(('same_contour',n,ci,o,1))
            keys.append(akey)
            poly=[q for s in seg for q in ([s[0][0]] if len(s[0])==2 else [bez(s[0],t/4) for t in range(4)])]; polys.append(poly)
            if key in seen: continue
            seen.add(key); R['contours']+=1; R['segs']+=len(seg)
            area=abs(sum(a[0]*b[1]-a[1]*b[0] for a,b in zip(poly,poly[1:]+poly[:1])))/2*u*u
            if area<1: H.append(('no_area',n,ci,o,round(area,2)))
            m=len(seg)
            for i,(ps,on0,on1) in enumerate(seg):
                a,b=ps[0],ps[-1]; L=math.dist(a,b)*u; cur=len(ps)>2; R['curves']+=cur
                if L==0 and on0==1 and on1==1: H.append(('double_node' if not cur else 'curve_to_itself',n,ci,a,0))
                elif L<6 and on0==1 and on1==1: H.append(('tiny_curve' if cur else 'tiny_line',n,ci,a,round(L,2)))
                if cur:
                    for ax in (0,1):
                        for t in turns(ps,ax):
                            v=bez(ps,t)[ax]; d=max(min(a[ax],b[ax])-v,v-max(a[ax],b[ax]))*u
                            if d>0.05: H.append(('extreme_inside',n,ci,tuple(round(z,1) for z in bez(ps,t)),round(d,2),round(L,1)))
                    if len(ps)==4:
                        z=(ps[1]==a)+(ps[2]==b)
                        if z==2: H.append(('curve_is_line',n,ci,a,round(L,1)))
                        elif z==1: H.append(('one_handle',n,ci,a,round(L,1)))
                        elif L>0:
                            c1=(b[0]-a[0])*(ps[1][1]-a[1])-(b[1]-a[1])*(ps[1][0]-a[0]); c2=(b[0]-a[0])*(ps[2][1]-a[1])-(b[1]-a[1])*(ps[2][0]-a[0])
                            if c1*c2<0: H.append(('s_curve',n,ci,a,round(min(abs(c1),abs(c2))/math.dist(a,b)*u,2)))
                else:
                    dx,dy=abs(a[0]-b[0])*u,abs(a[1]-b[1])*u; s,l=min(dx,dy),max(dx,dy)
                    if 0<s<=5 and l>40: H.append(('nearly_straight',n,ci,a,round(s,2),round(l)))
                nx,_x,_y=seg[(i+1)%m]; B=nx[0]
                v=next(((b[0]-q[0],b[1]-q[1]) for q in ps[-2::-1] if q!=b),(0,0)); w=next(((q[0]-B[0],q[1]-B[1]) for q in nx[1:] if q!=B),(0,0))
                an=ang(v,w)
                if on1==2:
                    # an implied point that is an extreme: the curve turns there though no node is drawn
                    for ax in (0,1):
                        p0=ps[-2][ax]-b[ax]; p1=nx[1][ax]-b[ax]
                        if p0*p1>0: H.append(('extreme_at_implied',n,ci,b,0))
                        elif p0==0 and p1==0:
                            q0=a[ax]-b[ax]; q1=nx[-1][ax]-b[ax]
                            if q0*q1>0: H.append(('extreme_at_implied',n,ci,b,0))
                    continue
                if on1==1 and (cur or len(nx)>2):
                    for ax in (0,1):
                        p0=v[ax]; p1=w[ax]
                        q0=ps[-2][ax]-b[ax]; q1=nx[1][ax]-b[ax]
                        far0=a[ax]-b[ax]; far1=nx[-1][ax]-b[ax]
                        s0=q0 or far0; s1=q1 or far1
                        if s0*s1>0 and an is not None and an<30: R['ext_on']=R.get('ext_on',0)+1
                if an is None: continue
                if (cur or len(nx)>2) and an<15: R['joins']=R.get('joins',0)+1
                ln=math.dist(*nx[::len(nx)-1])*u
                if not cur and len(nx)==2:
                    if an<1.5 and L>0: H.append(('node_on_line',n,ci,b,round(an,2),round(min(L,ln),1)))
                elif 0.3<an<15: H.append(('kink',n,ci,b,round(an,2),round(min(L,ln),1),round(min(math.hypot(*v),math.hypot(*w))*math.sin(math.radians(an)),2)))
                if an>175: H.append(('spike',n,ci,b,round(an,1),round(min(L,ln),1)))
        # direction: a contour's nesting depth against its turn
        pl=[(i,q) for i,q in enumerate(polys) if q]
        if 0<len(pl)<=10:
            sg={i:sum(a[0]*b[1]-a[1]*b[0] for a,b in zip(q,q[1:]+q[:1])) for i,q in pl}
            def inside(pt,q):
                c=False
                for (x0,y0),(x1,y1) in zip(q,q[1:]+q[:1]):
                    if (y0>pt[1])!=(y1>pt[1]) and pt[0]<(x1-x0)*(pt[1]-y0)/(y1-y0)+x0: c=not c
                return c
            want=-1 if R['kind']=='tt' else 1
            for i,q in pl:
                votes=[sum(inside(pt,r)*(1 if sg[j]>0 else -1) for j,r in pl if j!=i) for pt in q[::max(1,len(q)//5)]]
                clear=len(set(votes))==1
                if clear and abs(sg[i])*u*u>20:
                    # winding outside the contour and inside it: both filled, or both empty = the contour shows nothing
                    s=1 if sg[i]>0 else -1
                    if (votes[0]!=0)==(votes[0]+s!=0): H.append(('shows_nothing',n,i,q[0],votes[0]))
                    if votes[0]==0 and s!=want: H.append(('outer_turned',n,i,q[0],1))
    R['s']=round(time.time()-t0,2); return R
if __name__=='__main__':
    t=time.time(); fs=files(); fs.sort(key=lambda p:-os.path.getsize(p))
    with ProcessPoolExecutor(8) as ex: rs=list(ex.map(scan,fs))
    json.dump(rs,open('scan.json','w')); print(len(rs),'fonts',round(time.time()-t,1),'s; errors',[(r['file'],r.get('error')) for r in rs if r.get('error')][:8],'bad glyphs',sum(r.get('bad',0) for r in rs),'slowest',sorted((r.get('s',0),r['file']) for r in rs)[-3:])
    print('glyphs',sum(r['glyphs'] for r in rs),'contours',sum(r['contours'] for r in rs),'segments',sum(r['segs'] for r in rs))
