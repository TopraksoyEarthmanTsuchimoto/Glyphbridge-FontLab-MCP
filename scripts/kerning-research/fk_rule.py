from fk_first import *
def near(K,DR,DL,letters,T,how):
    ix={c:i for i,c in enumerate(letters)}; n=len(letters); f={'sum':lambda x,y:x+y,'mean':lambda x,y:(x+y)/2,'max':max}[how]
    RN=[[j for j in np.argsort(DR[i])[:9]] for i in range(n)]; LN=[[j for j in np.argsort(DL[i])[:9]] for i in range(n)]
    def look(i,j,me):
        c=[]
        for p in RN[i]:
            for q in LN[j]:
                if (p,q)==(i,j): continue
                d=f(DR[i,p],DL[j,q]); k=(letters[p],letters[q])
                if d<=T and k in K and K[k][1:]!=me: c.append((d,K[k][0],K[k][1] if K[k][1]!='p' else k,k))
        c.sort(key=lambda x:(x[0],x[3])); seen=set(); out=[]
        for x in c:
            if x[2] not in seen: seen.add(x[2]); out.append(x)          # classmates once
        return out[:5]
    return ix,look
def miss(K,DR,DL,letters,T=10,how='mean'):
    ix,look=near(K,DR,DL,letters,T,how); F={}
    for a in letters:
        for b in letters:
            if (a,b) in K: continue
            c=look(ix[a],ix[b],None)
            if not c: continue
            s=1 if sum(x[1]>0 for x in c)*2>len(c) else -1; g=[x[1] for x in c if x[1]*s>0]
            if len(g)>=.8*len(c): F[(a,b)]=(float(np.median(g)),len(g),c)
    return F
def incon(K,DR,DL,letters,T,how,off,need):
    ix,look=near(K,DR,DL,letters,T,how); F={}
    for (a,b),v in K.items():
        c=look(ix[a],ix[b],(v[1],) if v[1]!='p' else None)
        if len(c)<need: continue
        m=float(np.median([x[1] for x in c]))
        if sum(abs(x[1]-m)<=off/2 for x in c)>=.8*len(c) and abs(v[0]-m)>=off: F[(a,b)]=m
    return F
def prep(r):
    l=[c for c in L if c in r['G']]; return l,*dist(r['G'],l),{k:v for k,v in r['K'].items() if k[0] in l and k[1] in l}
def job(a):
    r,how=a; l,DR,DL,K=prep(r); F=miss(K,DR,DL,l,how=how); src=defaultdict(list)
    for k,v in K.items(): src[v[1] if v[1]!='p' else k].append(k)
    keys=sorted(src,key=str); hid=fd=top=0; I=[0,0,0,0,0]
    for seed in range(2):
        h=random.Random(seed).sample(keys,max(1,len(keys)//10)); gone={p for q in h for p in src[q] if abs(K[p][0])>=10}; F2=miss({k:v for k,v in K.items() if k not in {p for q in h for p in src[q]}},DR,DL,l,how=how)
        hid+=len(gone); fd+=sum(p in F2 for p in gone); top+=sum(p in gone for p in sorted(F2,key=lambda p:-abs(F2[p][0]))[:50])
    I[0]=len(incon(K,DR,DL,l,10,how,15,2))
    for n,sh in ((1,30),(3,-30)):
        h=random.Random(5).sample(keys,max(1,len(keys)//10)); g={p for q in h for p in src[q]}; F3=incon({k:((v[0]+sh,v[1]) if k in g else v) for k,v in K.items()},DR,DL,l,10,how,15,2); I[n]=len(g); I[n+1]=sum(p in F3 for p in g)
    return how,{p:(v[0],v[1]) for p,v in F.items()},hid,fd,top,I
if __name__=='__main__':
    fs=fonts(); cons,n=pickle.load(open(H+'/fk_first.pkl','rb'))[1:]; al=pickle.load(open(H+'/fk_fonts.pkl','rb'))
    with ProcessPoolExecutor(8) as ex: R=list(ex.map(job,[(r,h) for h in('sum','mean') for r in fs],chunksize=4))
    for how in('sum','mean'):
        Q=[q for q in R if q[0]==how]; c=sorted(len(q[1]) for q in Q); ok=lambda p,v:cons.get((*p,1 if v[0]>0 else -1),0)/n>=.4; Z=[(ok(p,v),v) for q in Q for p,v in q[1].items()]
        w=lambda s:'%.0f%% of %d'%(100*np.mean([z for z,v in Z if s(v)]),sum(1 for z,v in Z if s(v)))
        t10=[ok(*x) for q in Q for x in sorted(q[1].items(),key=lambda x:-abs(x[1][0]))[:10]]
        print(how,'| flags median',c[len(c)//2],'quartiles',c[len(c)//4],c[3*len(c)//4],'over 50 in',sum(x>50 for x in c),'fonts | hidden found %.0f%%, in first 50 %.0f%%'%tuple(100*sum(q[i] for q in Q)/sum(q[2] for q in Q) for i in(3,4)),'| commonly kerned: 1 look-alike',w(lambda v:v[1]==1),', 2+',w(lambda v:v[1]>1),', first ten %.0f%%'%(100*np.mean(t10)))
        u=sorted(q[5][0] for q in Q); print('   inconsistent: untouched median',u[len(u)//2],'3rd quartile',u[3*len(u)//4],'max',u[-1],'| +30 found %.0f%%, -30 found %.0f%%'%(100*sum(q[5][2] for q in Q)/sum(q[5][1] for q in Q),100*sum(q[5][4] for q in Q)/sum(q[5][3] for q in Q)))
    for fn in('arial.ttf','MyriadPro-Regular.otf'):
        r=next(x for x in al if x['file'].lower()==fn.lower()); l,DR,DL,K=prep(r); print(fn,'kerned letter pairs',len(K))
        for how in('sum','mean','max'):
            F=miss(K,DR,DL,l,how=how); print('  ',how,len(F),' '.join('%s%s%+.0f/%d'%(a,b,v[0],v[1]) for (a,b),v in sorted(F.items(),key=lambda x:-abs(x[1][0]))[:30]))
        B=lambda c:unicodedata.normalize('NFD',c)[0]; k=r['K']; rows=[]
        for a in r['G']:
            if a in L: continue
            for side in(0,1):
                P=[(p,v[0]) for p,v in K.items() if p[side]==B(a)]; m=[p for p,v in P if ((a,p[1]) if side==0 else (p[0],a)) not in k]
                if m: rows.append((a,'left' if side==0 else 'right',len(m),len(P)))
        print('   accented sides with pairs missing',len(rows),'of which whole',sum(x[2]==x[3] for x in rows),rows[:14])
