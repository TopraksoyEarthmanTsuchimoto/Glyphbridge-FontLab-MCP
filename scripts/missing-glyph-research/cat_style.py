import pickle
from look import patch, plt
D=pickle.load(open("designs.pkl","rb"))
def guess(r):
    if r["pan"][0]==3 or r["xh"]/r["cap"]>.9: return "hand/display"
    s="serif" if (r["serif"]==2 and r["nserif"]) or (r["slant"] and r["serif"]==2) else "sans"
    return ("slanted " if r["slant"] else "")+s
for r in D: r["style"]=guess(r)
D.sort(key=lambda r:(["serif","sans","slanted serif","slanted sans","hand/display"].index(r["style"]),r["base"]))
pickle.dump(D,open("designs.pkl","wb"))
cols=9; rows=-(-len(D)//cols)
f,ax=plt.subplots(rows,cols,figsize=(21,rows*1.05))
for a in ax.flat: a.axis("off")
for i,(a,r) in enumerate(zip(ax.flat,D)):
    x=0; k=700/r["cap"]
    for c in "HagRnsk":
        p,w=r["G"][c]; a.add_patch(patch([[(u*k,v*k) for u,v in q] for q in p],x,fc="black")); x+=w*k
    a.set_xlim(-50,max(x,3300)+50); a.set_ylim(-300,850); a.set_aspect("equal"); a.set_title(f"{i} {r['style']}"+(" mono" if r["mono"] else ""),fontsize=8,pad=0,loc="left")
f.subplots_adjust(0,0,1,.985,.02,.25); f.savefig("styles.png",dpi=72)
