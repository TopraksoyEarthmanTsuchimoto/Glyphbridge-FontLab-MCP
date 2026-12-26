from fk_first import *
import json
from collections import defaultdict
P=json.load(open(H+'/../../glyphbridge_letter_pairs.json',encoding='utf-8'))['languages']['en']
def per(a,b):
    d=P['folded'].get((a+b).lower(),0) if a.isupper() and b.isupper() else P['as_written'].get(a+b,0); return d*1e4/P['total']
R,cons,n=pickle.load(open(H+'/fk_first.pkl','rb')); fs=fonts()
Q=[q for q in R if q[1]==10]
ords={'value':lambda p,v:-abs(v[0]),'value x share':lambda p,v:-abs(v[0])*v[2],'value x sqrt share':lambda p,v:-abs(v[0])*v[2]**.5,'common, then value':lambda p,v:(per(*p)<1,-abs(v[0])),'common, value x sqrt share':lambda p,v:(per(*p)<1,-abs(v[0])*v[2]**.5),'look-alikes':lambda p,v:(-v[1],-abs(v[0]))}
ok=lambda p,v:cons.get((*p,1 if v[0]>0 else -1),0)/n>=.4
for k,f in ords.items():
    a10,a50=[],[]
    for q in Q:
        s=sorted(q[3].items(),key=lambda x:f(*x)); z=[ok(*x) for x in s]; a10+=z[:10]; a50+=z[:50]
    print('%-28s first 10: %.0f%%  first 50: %.0f%%'%(k,100*np.mean(a10),100*np.mean(a50)))
# hidden pairs that land in the first 50
def hid50(r):
    letters=[c for c in L if c in r['G']]; DR,DL=dist(r['G'],letters); K={k:v for k,v in r['K'].items() if k[0] in letters and k[1] in letters}; src=defaultdict(list)
    for k,v in K.items(): src[v[1] if v[1]!='p' else k].append(k)
    keys=sorted(src,key=str); c=Counter()
    h=set(random.Random(1).sample(keys,max(1,len(keys)//10))); gone={p for q in h for p in src[q] if abs(K[p][0])>=10}; F=flags({k:v for k,v in K.items() if k not in {p for q in h for p in src[q]}},DR,DL,letters,10)
    for k,f in ords.items():
        s=[p for p,_ in sorted(F.items(),key=lambda x:f(*x))][:50]; c[k]=sum(p in gone for p in s)
    return c,len(gone),sum(p in F for p in gone)
Z=[hid50(r) for r in fs]; print('hidden',sum(z[1] for z in Z),'flagged',sum(z[2] for z in Z),'in the first 50:',{k:sum(z[0][k] for z in Z) for k in ords})
# accents
base=lambda c:unicodedata.normalize('NFD',c)[0]
A=[]
for r in fs:
    ac=[c for c in r['G'] if c not in L]; K=r['K']
    if len(ac)<20: continue
    miss=same=other=0; sides=defaultdict(lambda:[0,0,0])
    for a in r['G']:
        for b in r['G']:
            if (a in L)==(b in L): continue          # exactly one accented
            v=K.get((base(a),base(b)),(0,))[0]
            if abs(v)<10: continue
            w=K.get((a,b),(0,))[0]; t=sides[(a,'left') if a not in L else (b,'right')]; t[0]+=1
            if not w: miss+=1; t[1]+=1
            elif abs(w-v)<=2: same+=1
            else: other+=1; t[2]+=1
    A.append((r['fam'],miss,same,other,len(sides),sum(t[1]==t[0] for t in sides.values()),sum(0<t[1]<t[0] for t in sides.values())))
tot=[a for a in A if a[1]+a[2]+a[3]]
print(len(tot),'families with 20+ accented letters | no accented pair kerned at all:',sum(a[2]+a[3]==0 for a in tot),'| none missing',sum(a[1]==0 for a in tot))
for a in sorted(tot,key=lambda a:-a[1])[:60:4]: print('  %-26s missing %5d same %5d other %4d | sides %3d wholly missing %3d partly %3d'%a)
# list ii
def two(r,T,tol,need,shift=None):
    letters=[c for c in L if c in r['G']]; DR,DL=dist(r['G'],letters); K={k:v[0] for k,v in r['K'].items() if k[0] in letters and k[1] in letters}; ix={c:i for i,c in enumerate(letters)}; s=set()
    if shift: s=set(random.Random(2).sample(sorted(K),max(1,len(K)//10))); K={k:v+(shift if hash(k)%2 or 1 else -shift) if k in s else v for k,v in K.items()}
    F={}
    by=list(K)
    for (a,b) in by:
        c=sorted((DR[ix[a],ix[p]]+DL[ix[b],ix[q]],K[(p,q)]) for (p,q) in by if (p,q)!=(a,b) and DR[ix[a],ix[p]]+DL[ix[b],ix[q]]<=T)[:5]
        if len(c)<need: continue
        m=np.median([v for _,v in c]); g=sum(abs(v-m)<=tol/2 for _,v in c)/len(c)
        if g>=.8 and abs(K[(a,b)]-m)>=tol: F[(a,b)]=m
    return len(F),len(s),sum(p in F for p in s)
def tw(a): return a[1:],two(*a)
if __name__=='__main__':
    with ProcessPoolExecutor(8) as ex: W=list(ex.map(tw,[(r,T,tol,need,sh) for T in(10,20) for tol in(15,25) for need in(2,3) for sh in(None,30) for r in fs],chunksize=8))
    g=defaultdict(list)
    for k,v in W: g[k].append(v)
    for T in(10,20):
        for tol in(15,25):
            for need in(2,3):
                u=sorted(v[0] for v in g[(T,tol,need,None)]); s=g[(T,tol,need,30)]; print('inconsistent T',T,'off by',tol,'needs',need,'| untouched flags median',u[len(u)//2],'3rd quartile',u[3*len(u)//4],'max',u[-1],'| shifted by 30 found %.0f%%'%(100*sum(v[2] for v in s)/sum(v[1] for v in s)))
