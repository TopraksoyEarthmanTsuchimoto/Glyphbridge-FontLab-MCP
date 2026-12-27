"""The critic's expected weight and white space beside the drafts' own. Reads no hidden letter."""
import contextlib,io,json,pickle,sys
import numpy as np
from look import flat
from crit import shape,meas,lean_of
s=open("crit_test.py").read().split('al=np.ones')[0]; exec(s)
K=pickle.load(open("sealed_dr/key.pkl","rb")); G=pickle.load(open("la_G.pkl","rb")); D=pickle.load(open("la.pkl","rb"))
def numbers(shapes):
    """shapes: {'1a': (shape, advance)} -> own and expected values, and the allowed range"""
    out={}
    for a,e in enumerate(K,1):
        i=e["i"]; Kn=M[i].copy(); g={c:v for c,v in G[i].items() if c not in e["hid"]}; vis=[z for z in range(52) if AL[z] not in e["hid"]]; xh,cap=D[i]["xh"],D[i]["cap"]; L=lean_of(g,xh)
        Kn[[AL.index(c) for c in e["hid"]]]=np.nan; same=(np.abs(M[:,vis]-Kn[vis]).max(2)<.004).sum(1)>10; use=~same&(top!=top[i])
        for c in e["hid"]:
            z=AL.index(c); own=meas(*shapes[f"{a}{c}"],xh if c.islower() else cap,xh,L); r=[]
            for m in (0,2):
                q=float(fit(M[use][:,:,m],w[use],z,vis)(Kn[None,:,m])[0]); r.append((own[m],q,wq(np.abs(oof(m,z,vis,use)[use]),w[use],1-FA)))
            out[f"{a}{c}"]=(r,xh)
    return out
if __name__=="__main__":
    V=json.load(open("dr_v1.json")); N=numbers({k:(shape(flat(d)),adv) for k,(adv,d) in V.items()}); pickle.dump(N,open("dr_num.pkl","wb"))
    for k,(((o,q,t),(a,b,u)),xh) in N.items(): print(f"{k}: strokes {np.exp(o)*xh:.0f}, expected {np.exp(q)*xh:.0f} ({100*(np.exp(o-q)-1):+.0f} %, allowed +-{100*(np.exp(t)-1):.0f} %) | white both sides {a*xh:.0f}, expected {b*xh:.0f} ({(a-b)*xh:+.0f}, allowed +-{u*xh:.0f}) | advance {V[k][0]}")
