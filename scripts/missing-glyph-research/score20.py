import pickle
import numpy as np
from ask20 import K8,STY
adv,me,tr=pickle.load(open("t20_res.pkl","rb"))
fix={(6,"M: middle"):"stops above",(7,"Q: tail"):"enters the bowl",(8,"Q: tail"):"enters the bowl",(14,"Q: tail"):"enters the bowl",(8,"a: foot"):"no tail",(11,"a: foot"):"serif or tail",(19,"a: foot"):"serif or tail",(19,"g: storeys"):"one-storey",(19,"Q: tail"):None,(19,"J: top"):None}
for (i,k),v in fix.items(): tr[i-1,k]=v
Z=[z for z in tr if tr[z] is not None]; n=len(Z); pc=lambda f,S=Z:f"{sum(f(z) for z in S)}/{len(S)} = {100*np.mean([f(z) for z in S]):.0f} %"
M=lambda z:me[z]==tr[z]; C=lambda z:adv[z][0]==tr[z]; sure=lambda z:adv[z][1]>=.9
comb=lambda z:C(z) if sure(z) else M(z)
print("me alone",pc(M)); print("catalogue alone",pc(C)); print("combined",pc(comb))
S=[z for z in Z if sure(z)]; U=[z for z in Z if not sure(z)]
print("catalogue sure:",len(S),"catalogue",pc(C,S),"me there",pc(M,S)); print("catalogue unsure:",len(U),"catalogue",pc(C,U),"me there",pc(M,U))
for k in K8:
    s=[z for z in Z if z[1]==k]; print(f"  {k:12s} me {pc(M,s):15s} catalogue {pc(C,s):15s} combined {pc(comb,s)}")
print("disagreements:")
for z in Z:
    if me[z]!=adv[z][0]: print(f"  font {z[0]+1:2d} {STY[z[0]]:14s} {z[1]:11s} me: {me[z]:17s} catalogue: {adv[z][0]:17s} {adv[z][1]:.2f} -> {'me' if M(z) else 'catalogue'} right{' (it overrules)' if sure(z) else ''}")
both=[z for z in Z if not M(z) and not C(z)]; print("both wrong:",[(z[0]+1,z[1],adv[z][1]) for z in both])
print("two versions, one as I think and one the other way, wherever the catalogue is unsure: covers",pc(lambda z:C(z) if sure(z) else True))
hit=lambda t:(sum(adv[z][1]<t for z in Z),sum((not M(z)) and adv[z][1]<t for z in Z)); E=sum(not M(z) for z in Z); print("my errors",E,"of them flagged unsure:",hit(.9)[1],"flags",hit(.9)[0])
# flag when it disagrees with me, whatever its certainty
d=[z for z in Z if me[z]!=adv[z][0]]; print("flag only where the two disagree:",len(d),"flags, covers",pc(lambda z:M(z) or C(z)))
rng=np.random.default_rng(1); a=np.array([[sum(M(z) for z in Z if z[0]==i),sum(comb(z) for z in Z if z[0]==i),sum(z[0]==i for z in Z)] for i in range(20)]); b=[(lambda s:(s[1]-s[0])/s[2]*100)(a[rng.integers(0,20,20)].sum(0)) for _ in range(5000)]; print("combined minus me, points: %.1f, 90 %% range %.1f to %.1f"%((a.sum(0)[1]-a.sum(0)[0])/a.sum(0)[2]*100,*np.percentile(b,[5,95])))
