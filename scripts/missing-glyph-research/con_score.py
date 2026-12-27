"""Scores the construction test: locked choices against the locked truth; strangers left out."""
import hashlib,pickle
import numpy as np
for l in open("con_frozen.txt"):
    h,f=l.split(" *"); f=f.strip(); assert hashlib.sha256(open(f,"rb").read()).hexdigest()==h,f
print("all locks ok"); N="a storeys,a foot,g storeys,J foot,J top,M sides,M middle,Q tail,R leg,W middle".split(",")
rd=lambda f:{int(l.split()[0]):l.split()[1:] for l in open(f) if l[0]!="#"}
T,E0,RV=rd("con_truth.txt"),rd("con_ans0.txt"),{"A":rd("con_ansA.txt"),"B":rd("con_ansB.txt")}; RAW=rd("con_script.txt"); X=open("con_strangers.txt").read().split()
K=pickle.load(open("sealed_con/key.pkl","rb")); IX=pickle.load(open("ch_w.pkl","rb"))[0]; D0=pickle.load(open("la.pkl","rb")); nm=lambda i:D0[IX[i]]["fam"]; tg={e["i"] for e in K}
for a,e in enumerate(K,1): print(a,nm(e["i"]),"|"," / ".join(f"{nm(j)}{' (X)' if f'{a}{s}' in X else ''}{' *' if j in tg else ''}" for s,j in zip("AB",e["match"])))
def score(name,T,X,fonts):
    b=af=0; ch=[]; pf=[]
    for a in fonts:
        s=[r for r in "AB" if f"{a}{r}" not in X]
        if not s: continue
        w0=sum(x!=t for x,t in zip(E0[a],T[a])); w1=np.mean([sum(x!=t for x,t in zip(RV[r][a],T[a])) for r in s]); b+=w0; af+=w1; pf.append(w1-w0)
        for r in s:
            for q in range(10):
                if RV[r][a][q]!=E0[a][q]: ch.append(("better" if RV[r][a][q]==T[a][q] else "worse" if E0[a][q]==T[a][q] else "still wrong",a,r,N[q]))
    n=len(pf); c=[x[0] for x in ch]; print(f"{name}: {n} fonts, wrong {b} -> {af:.1f} of {10*n} ({100*(af/b-1):+.0f} %); changes {len(ch)}: better {c.count('better')}, worse {c.count('worse')}, still wrong {c.count('still wrong')}; fonts better/worse/same {sum(x<0 for x in pf)}/{sum(x>0 for x in pf)}/{sum(x==0 for x in pf)}"); return ch
F=range(1,17); w=[(a,N[q]) for a in F for q in range(10) if E0[a][q]!=T[a][q]]; print(f"alone: right {160-len(w)} of 160 = {100*(1-len(w)/160):.0f} %"); print("wrong alone:",w)
ch=score("MAIN",T,X,F); print(*ch,sep="\n")
score("15 in the group",T,[x for x in X if x[:2]!="15"],F); score("script's truth",RAW,X,F)
sh=[a for a,e in enumerate(K,1) if e["i"] in {j for k in K for j in k["match"]}]; print("test fonts that were also look-alikes:",sh); score("without them",T,X,[a for a in F if a not in sh])
ind=[(a,r,q) for a in F for r in "AB" if f"{a}{r}" not in X for q in range(10)]
CX=[x for x in pickle.load(open("ch.pkl","rb"))[0] if x]; M=dict(zip(N,[("a: storeys",{"two-storey":"2","one-storey":"1"}),("a: foot",{"tail":"t","serif":"t","no tail":"n"}),("g: storeys",{"two-storey":"2","one-storey":"1"}),("J: foot",{"on the line":"L","descends":"B"}),("J: top",{"bar or serif":"b","plain":"p"}),("M: sides",{"upright":"u","splayed":"s"}),("M: middle",{"down to the line":"d","stops above":"a"}),("Q: tail",{"outside the bowl":"o","enters the bowl":"i"}),("R: leg",{"straight, slanting":"s","upright":"u","curved":"c"}),("W: middle",{"full height":"f","shorter":"s","crossed":"x"})]))
ok=[M[N[q]][1].get(CX[K[a-1]["match"]["AB".index(r)]]["cls"].get(M[N[q]][0]))==RAW[a][q] for a,r,q in ind]; print(f"copying the look-alike outright (script's reading on both sides): {100*np.mean(ok):.0f} % right")
