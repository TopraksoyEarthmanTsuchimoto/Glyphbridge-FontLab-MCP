"""Applies the agent's decisions to the drafts: strokes to the expected thickness (height and width kept), white space moved half way. Reads no hidden letter."""
import json,pickle
import numpy as np
from shapely.affinity import scale,translate
from look import flat
from crit import shape
WEIGHT="2S 3S 7S 3k 6B 7k 8K 2a 8s".split(); WHITE="1a 4g 4G 7S 8K".split()
V=json.load(open("dr_v1.json")); N=pickle.load(open("dr_num.pkl","rb")); O={}
def fitbox(g,b): x0,y0,x1,y1=g.bounds; g=scale(g,(b[2]-b[0])/(x1-x0),(b[3]-b[1])/(y1-y0),origin=(x0,y0)); return translate(g,b[0]-x0,b[1]-y0)
for k in V:
    if k not in WEIGHT+WHITE: continue
    g=shape(flat(V[k][1])); adv=V[k][0]; ((o,q,_),(a,b,_)),xh=N[k]; box=g.bounds; th=lambda g:2*g.area/g.length
    if k in WEIGHT:
        want=np.exp(q)*xh; lo,hi=-30,30
        for _ in range(30): d=(lo+hi)/2; h=fitbox(g.buffer(d,join_style=2,mitre_limit=3),box); lo,hi=(d,hi) if th(h)<want else (lo,d)
        print(k,f"strokes {th(g):.0f} -> {th(h):.0f}, moved {d:+.1f} on each side"); g=h
    if k in WHITE: e=(b-a)*xh/2; g=translate(g,e/2,0); adv+=e; print(k,f"white {e:+.0f}, advance {adv:.0f}")
    O[k]=(g,adv)
pickle.dump(O,open("dr_v2.pkl","wb")); print(len(O),"corrected")
