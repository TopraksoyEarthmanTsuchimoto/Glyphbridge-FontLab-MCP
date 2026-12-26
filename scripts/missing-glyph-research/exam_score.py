import os
from exam_lib import *
T,src=truth(); Z=[z for z in T if T[z] is not None]; rng=np.random.default_rng(3)
def pc(f,S): return f"{sum(f(z) for z in S)}/{len(S)} {100*np.mean([f(z) for z in S]):.1f}%" if S else "-"
for n in ("opus","sonnet","haiku"):
    A,S=answers("answers_"+n); B,S2=answers("second_"+n); W=catalogue(S); print("\n==",n)
    a=lambda z:A[z]==T[z]; b=lambda z:B[z]==T[z]; w=lambda z:W[z][0]==T[z]; sure=lambda z:W[z][1]>=.9; o=lambda z:w(z) if sure(z) else a(z)
    for name,G in (("all",Z),("new Google",[z for z in Z if src[z[0]]=="new"]),("20 older",[z for z in Z if src[z[0]]=="old"])):
        print(f"  {name:11s} alone {pc(a,G)} | after objections {pc(b,G)} | catalogue overrules {pc(o,G)} | catalogue alone {pc(w,G)}")
    s=[z for z in Z if sure(z)]; print("  where the catalogue is sure: agent",pc(a,s),"catalogue",pc(w,s))
    D=[z for z in Z if sure(z) and W[z][0]!=A[z]]; ch=[z for z in A if A[z]!=B[z]]; asked=[z for z in A if sure(z) and W[z][0]!=A[z]]
    print(f"  objections {len(asked)}, scored {len(D)}: catalogue right {sum(map(w,D))}, agent right {sum(map(a,D))}; changed {len(ch)} (outside the list {len([z for z in ch if z not in asked])}), better {sum(b(z) and not a(z) for z in Z)}, worse {sum(a(z) and not b(z) for z in Z)}")
    d=np.array([sum(int(b(z))-int(a(z)) for z in Z if z[0]==i) for i in range(1,36)]); m=[d[rng.integers(0,35,35)].sum()/len(Z)*100 for _ in range(5000)]; print("  gain %.1f points, 90 %% range %.1f to %.1f"%(d.sum()/len(Z)*100,*np.percentile(m,[5,95])))
    print("  by choice:"," ".join(f"{k}:{100*np.mean([a(z) for z in Z if z[1]==k]):.0f}" for k in K8))
    for z in D: print("    ",z,src[z[0]],"agent",A[z],"| catalogue",W[z][0],"| truth",T[z],"| finally",B[z])
