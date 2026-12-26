import pickle,os,random,string,unicodedata,time,sys
import numpy as np
from collections import defaultdict,Counter
from concurrent.futures import ProcessPoolExecutor
H=os.path.dirname(os.path.abspath(__file__)); L=string.ascii_uppercase+string.ascii_lowercase
def fonts():
    R=pickle.load(open(H+'/fk_fonts.pkl','rb')); by=defaultdict(list)
    for r in R: by[r['fam']].append(r)
    out=[]
    for f,rs in by.items():
        rs.sort(key=lambda r:(r['sub'].lower() not in('regular','roman','book','normal'),'ital' in r['sub'].lower() or 'obl' in r['sub'].lower(),len(r['sub']),r['file'])); out.append(rs[0])
    # drop families whose letter kerning copies another's (correlation > .95)
    V=[]; keep=[]
    for r in out:
        v=np.array([[r['K'].get((a,b),(0,))[0] for b in L] for a in L],float).ravel()
        if any(np.corrcoef(v,w)[0,1]>.95 for w in V): continue
        V.append(v); keep.append(r)
    return keep
def dist(G,letters):
    def mat(s):
        X=np.array([np.where(np.isnan(G[c][s]),250,np.clip(G[c][s],-250,250)) for c in letters]); I=np.array([~np.isnan(G[c][s]) for c in letters])
        n=len(letters); D=np.zeros((n,n))
        for i in range(n):
            u=I|I[i]; D[i]=(np.abs(X-X[i])*u).sum(1)/np.maximum(u.sum(1),1)
        return D
    return mat(1),mat(0)
def flags(K,DR,DL,letters,T,near=5,agree=.8,nn=8):
    """unkerned (a,b) -> (suggestion, kerned look-alikes, share of close look-alikes that are kerned)"""
    ix={c:i for i,c in enumerate(letters)}; n=len(letters); V=np.zeros((n,n))
    for (a,b),v in K.items():
        if a in ix and b in ix: V[ix[a],ix[b]]=v[0]
    RN=[[j for j in np.argsort(DR[i])[:nn+1] if DR[i,j]<=T] for i in range(n)]; LN=[[j for j in np.argsort(DL[i])[:nn+1] if DL[i,j]<=T] for i in range(n)]
    out={}
    for i in range(n):
        for j in range(n):
            if V[i,j]: continue
            c=[(DR[i,p]+DL[j,q],V[p,q]) for p in RN[i] for q in LN[j] if (p,q)!=(i,j) and DR[i,p]+DL[j,q]<=T]
            k=sorted((d,v) for d,v in c if v)[:near]
            if not k: continue
            s=1 if sum(v>0 for _,v in k)*2>len(k) else -1; g=[v for _,v in k if v*s>0]
            if len(g)<agree*len(k): continue
            out[(letters[i],letters[j])]=(float(np.median(g)),len(g),sum(1 for _,v in c if v)/len(c))
    return out
def run(args):
    r,T=args; letters=[c for c in L if c in r['G']]; DR,DL=dist(r['G'],letters); K={k:v for k,v in r['K'].items() if k[0] in letters and k[1] in letters}
    base=flags(K,DR,DL,letters,T); src=defaultdict(list)
    for k,v in K.items(): src[v[1] if v[1]!='p' else k].append(k)
    keys=sorted(src,key=str); hid=found=0; err=[]
    for seed in range(3):
        h=set(random.Random(seed).sample(keys,max(1,len(keys)//10))); gone=[p for q in h for p in src[q]]; K2={k:v for k,v in K.items() if k not in set(gone)}; F=flags(K2,DR,DL,letters,T)
        for p in gone:
            if abs(K[p][0])<10: continue
            hid+=1
            if p in F: found+=1; err.append(abs(F[p][0]-K[p][0]))
    return r['fam'],T,len(K),base,hid,found,err
if __name__=='__main__':
    t=time.time(); fs=fonts(); print(len(fs),'independent families')
    cons=Counter(); 
    for r in fs:
        for (a,b),v in r['K'].items():
            if a in L and b in L and abs(v[0])>=10: cons[(a,b,1 if v[0]>0 else -1)]+=1
    n=len(fs); own={r['fam']:r['K'] for r in fs}
    with ProcessPoolExecutor(8) as ex: R=list(ex.map(run,[(r,T) for T in (6,10,15,20) for r in fs],chunksize=6))
    pickle.dump((R,dict(cons),n),open(H+'/fk_first.pkl','wb'))
    for T in (6,10,15,20):
        Q=[q for q in R if q[1]==T]; fl=sorted(len(q[3]) for q in Q); pr=lambda sel:(lambda z:'%d of %d = %.0f%%'%(sum(z),len(z),100*np.mean(z) if z else 0))([cons.get((*p,1 if v[0]>0 else -1),0)/n>=.4 for q in Q for p,v in q[3].items() if sel(v)])
        print('T',T,'flags median',fl[len(fl)//2],'quartiles',fl[len(fl)//4],fl[3*len(fl)//4],'max',fl[-1],'| hidden found %.0f%% (median font %.0f%%)'%(100*sum(q[5] for q in Q)/sum(q[4] for q in Q),100*np.median([q[5]/max(1,q[4]) for q in Q])),'median error %.0f'%np.median(sum((q[6] for q in Q),[])))
        print('    kerned by 40%+ of the families:',pr(lambda v:1),'| 1 look-alike',pr(lambda v:v[1]==1),'| 2+',pr(lambda v:v[1]>=2),'| 3+',pr(lambda v:v[1]>=3)); print('    by share of close look-alikes kerned: <.3',pr(lambda v:v[2]<.3),'| .3-.6',pr(lambda v:.3<=v[2]<.6),'| .6+',pr(lambda v:v[2]>=.6),'| |value| >= 20',pr(lambda v:abs(v[0])>=20),'| <10',pr(lambda v:abs(v[0])<10))
    un=[(a,b) for a in L for b in L]; print('any unkerned pair at random:','%.1f%%'%(100*np.mean([max(cons.get((a,b,1),0),cons.get((a,b,-1),0))/n>=.4 for r in fs for a,b in un if (a,b) not in r['K']])),'%.0f s'%(time.time()-t))
