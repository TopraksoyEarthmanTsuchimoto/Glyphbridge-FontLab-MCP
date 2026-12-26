import pickle
from look import patch, plt
D=pickle.load(open("designs.pkl","rb"))
I=[13,28,44,50,54,56,64,67,69,70,77,79,81,84,86,87,95,99,101,103,110,119,121,122,127,128,131,133,138,143,144,146,150,151,152,153,155,156,157,158,159,160,163,164,165,167,169,171]
f,ax=plt.subplots(8,6,figsize=(21,13))
for a,i in zip(ax.flat,I):
    r=D[i]; x=0; k=700/r["cap"]
    for c in "HIlnaeg":
        p,w=r["G"][c]; a.add_patch(patch([[(u*k,v*k) for u,v in q] for q in p],x,fc="black")); x+=w*k
    a.set_xlim(-50,max(x,2900)+50); a.set_ylim(-280,800); a.set_aspect("equal"); a.axis("off"); a.set_title(str(i),fontsize=9,pad=0,loc="left")
f.subplots_adjust(0,0,1,.98,.02,.1); f.savefig("zoom.png",dpi=70)
