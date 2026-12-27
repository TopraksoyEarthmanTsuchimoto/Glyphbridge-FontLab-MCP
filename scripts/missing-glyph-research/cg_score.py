import hashlib,pickle
import numpy as np
for l in open("cg_frozen.txt"):
    h,f=l.split(" *"); assert hashlib.sha256(open(f.strip(),"rb").read()).hexdigest()==h,f
print("all locks ok"); K=pickle.load(open("sealed_cg/key.pkl","rb")); R=pickle.load(open("cg.pkl","rb")); D=pickle.load(open("la.pkl","rb")); W="ЖФдяΩξφω"; N="Д Л Ж д т я α φ Φ Ξ π ν".split()
rd=lambda f:{int(l.split()[0]):l.split()[1:] for l in open(f,encoding="utf-8") if l[0]!="#"}
E0,T,A=rd("cg_ans0.txt"),rd("cg_truth.txt"),{"similar fonts":rd("cg_ansS.txt"),"catalogue":rd("cg_ansC.txt")}
for a,e in enumerate(K,1): print(a,D[e["i"]]["fam"],"|"," / ".join(D[i]["fam"] for i in e["match"]))
w0=[(a,N[q]) for a in T for q in range(12) if E0[a][q]!=T[a][q]]; print(f"constructions, Latin alone: {120-len(w0)} of 120 right = {100*(1-len(w0)/120):.0f} %; wrong:",w0)
for nm,V in A.items():
    ch=[(a,N[q],"better" if V[a][q]==T[a][q] else "worse" if E0[a][q]==T[a][q] else "still wrong") for a in T for q in range(12) if V[a][q]!=E0[a][q]]; w=sum(V[a][q]!=T[a][q] for a in T for q in range(12)); b=[c[2] for c in ch]
    print(f"  {nm}: wrong {len(w0)} -> {w} ({100*(w/len(w0)-1):+.0f} %), changes {len(ch)}: better {b.count('better')}, worse {b.count('worse')}, still wrong {b.count('still wrong')} |",*ch)
F=[1,2,3,4,5,6,8,10]; t={(a,q):R[K[a-1]["i"]][1][c][1] for a in F for q,c in enumerate(W)}; err=lambda V:{k:abs(float(V[k[0]][12+k[1]])-t[k]) for k in t}; e0=err(E0)
for lab,S in (("all 8 fonts with own widths",F),("without the pixel font",F[:-1])):
    k0=[k for k in t if k[0] in S]; print(f"widths, {lab}: Latin alone median {np.median([e0[k] for k in k0]):.0f}, mean {np.mean([e0[k] for k in k0]):.0f}")
    for nm,V in A.items():
        e=err(V); c=[k for k in k0 if V[k[0]][12+k[1]]!=E0[k[0]][12+k[1]]]; print(f"  {nm}: median {np.median([e[k] for k in k0]):.0f} ({100*(np.median([e[k] for k in k0])/np.median([e0[k] for k in k0])-1):+.0f} %), mean {np.mean([e[k] for k in k0]):.0f}; improved {100*np.mean([e[k]<e0[k] for k in c]):.0f} % of {len(c)} changes")
print("by letter, Latin alone / similar / catalogue, and direction of the first guess:"); es,ec=err(A["similar fonts"]),err(A["catalogue"])
for q,c in enumerate(W): k=[(a,q) for a in F[:-1]]; print(f"  {c}: {np.median([e0[x] for x in k]):.0f} / {np.median([es[x] for x in k]):.0f} / {np.median([ec[x] for x in k]):.0f}, first guess {np.mean([float(E0[x[0]][12+q])-t[x] for x in k]):+.0f}")
