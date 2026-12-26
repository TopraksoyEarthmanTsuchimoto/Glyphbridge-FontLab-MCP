import pickle
from collections import Counter
D={r["id"]:r for r in pickle.load(open("designs2.pkl","rb"))}; C=pickle.load(open("classes3.pkl","rb")); T=pickle.load(open("cat_test.pkl","rb"))
def cond(t,style,k):
    g={}
    for i in D:
        if D[i]["style"]==style and C[i].get(t) and C[i].get(k): g.setdefault(C[i][k],Counter())[C[i][t]]+=1
    return "; ".join(f"{k}={v}: "+", ".join(f"{a} {n}" for a,n in c.most_common()) for v,c in g.items())
for t,s,k in (("a: storeys","slanted sans","e: bar"),("a: storeys","slanted sans","f: foot"),("a: storeys","hand/display","e: bar"),("a: storeys","slanted serif","e: bar"),("g: storeys","sans","e: bar"),("g: storeys","sans","M: sides"),("g: storeys","slanted serif","k: joint"),("g: storeys","slanted serif","Q: tail"),("a: foot","sans","t: foot"),("a: foot","sans","l: foot"),("a: foot","slanted sans","l: foot"),("a: foot","slanted sans","u: right stem"),("l: foot","slanted sans","a: foot"),("J: foot","serif","f: foot"),("K: joint","serif","k: joint"),("K: joint","sans","k: joint")): print(f"[{s}] {t} | "+cond(t,s,k))
print()
for n in ("tekton","biolinum","hebrew","poplar","kozgo","kozuka","caladea","patua","carlito","jomhuria","lato"):
    for i in D:
        if n in (D[i]["base"]+" "+D[i]["file"]).lower():
            print(i,D[i]["base"],D[i]["file"],D[i]["style"])
            for k in ("a: storeys","a: foot","g: storeys","K: joint"):
                for r in T[k]:
                    if r["id"]==i: print("    ",k,"is",C[i][k],"| style alone right:",r["style"][0],round(r["style"][1],2),"| with clue",r["use"],"right:",r["clue"][0],round(r["clue"][1],2))
