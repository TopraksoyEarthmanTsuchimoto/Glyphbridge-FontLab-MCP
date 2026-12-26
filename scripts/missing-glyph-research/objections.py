import sys
from exam_lib import *
n=sys.argv[1]; A,S=answers("answers_"+n); W=catalogue(S); inv=[{v:c for c,v in m.items()} for m in CODE]; L=["a_storeys","a_foot","g_storeys","J_foot","J_top","M_sides","M_middle","Q_tail"]
O=[(i,j) for i in range(1,36) for j,k in enumerate(K8) if W[i,k][1]>=.9 and W[i,k][0]!=A[i,k]]
print(n,len(O),"objections")
for i,j in O: print(f"font {i}, {L[j]}: you said {inv[j][A[i,K8[j]]]}, the catalogue says {inv[j][W[i,K8[j]][0]]} ({100*W[i,K8[j]][1]:.0f} % sure)")
