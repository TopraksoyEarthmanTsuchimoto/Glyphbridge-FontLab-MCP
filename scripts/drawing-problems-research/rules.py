# What a set of rules would report per font, from scan.json (scan.py): with fixed limits, and with each font's own habit
import json
from collections import Counter
rs=[r for r in json.load(open('scan.json')) if r['contours']>100]
def n(r,f): return [h for h in r['hits'] if f(h)]
def rules(r,habit=True):
    out={}; H=r['hits']; G=r['glyphs']; lim=.02 if habit else 9
    def put(k,hs,base,l=None):
        if hs and base and len(hs)/base<=(l or lim): out[k]=hs
    if not r['var']:
        put('double node',n(r,lambda h:h[0] in('double_node','curve_to_itself')),1,1e9); put('shows nothing',n(r,lambda h:h[0]=='shows_nothing'),1,1e9)
    put('same contour twice',n(r,lambda h:h[0]=='same_contour'),1,1e9); put('stray points',n(r,lambda h:h[0]=='few_nodes'),1,1e9)
    put('turned',n(r,lambda h:h[0]=='outer_turned'),r['contours'],.1 if habit else 9)
    if not r['var']: put('doubles back',n(r,lambda h:h[0]=='spike' and 0<h[5]<=5),1,1e9)
    put('no extreme',n(r,lambda h:h[0]=='extreme_inside' and h[4]>2),sum(1 for h in H if h[0]=='extreme_inside' and h[4]>2)+r.get('ext_on',0))
    put('kink',n(r,lambda h:h[0]=='kink' and h[6]>2 and 1<h[4]<=8),r.get('joins',0))
    put('tiny',n(r,lambda h:h[0] in('tiny_line','tiny_curve') and h[4]<=1.1),r['contours'])
    put('nearly straight',n(r,lambda h:h[0]=='nearly_straight' and h[4]<=1.1),r['contours'])
    return out
for habit in (False,True):
    print('\nwith the font\'s own habit' if habit else '\nfixed limits only'); per=[]
    A=[(r,rules(r,habit)) for r in rs]
    for k in ('double node','shows nothing','same contour twice','stray points','turned','doubles back','no extreme','kink','tiny','nearly straight'):
        v=sorted(100*len({h[1] for h in o.get(k,[])})/r['glyphs'] for r,o in A); on=[x for x in v if x]
        print(f"  {k:19s} fonts {len(on):3d}/{len(v)}  glyphs per 100: median of those {on[len(on)//2] if on else 0:.1f}, 90th {on[len(on)*9//10] if on else 0:.1f}")
    v=sorted(100*len({h[1] for hs in o.values() for h in hs})/r['glyphs'] for r,o in A)
    print('  any finding: glyphs per 100: 10th',round(v[len(v)//10],1),'median',round(v[len(v)//2],1),'90th',round(v[len(v)*9//10],1),'| fonts with none',sum(x==0 for x in v))
    c=sorted(100*len({h[1] for k,hs in o.items() if k in('double node','shows nothing','same contour twice','stray points','turned','doubles back') for h in hs})/r['glyphs'] for r,o in A)
    print('  certain kinds only: median',round(c[len(c)//2],1),'90th',round(c[len(c)*9//10],1),'| fonts with none',sum(x==0 for x in c))
print('\nWITHOUT KINKS')
v=sorted(100*len({h[1] for k,hs in o.items() if k!='kink' for h in hs})/r['glyphs'] for r in rs for o in [rules(r)]); print('glyphs per 100: 10th',round(v[len(v)//10],1),'median',round(v[len(v)//2],1),'90th',round(v[len(v)*9//10],1),'none',sum(x==0 for x in v))
for l in (.005,.01,.02,.05):
    def cnt(r):
        m=sum(1 for h in r['hits'] if h[0]=='extreme_inside' and h[4]>2); return m/(m+r.get('ext_on',0)) if m+r.get('ext_on',0)>200 else None
    x=[c for c in map(cnt,rs) if c is not None]; print('habit limit',l,'extremes: fonts under it with a finding',sum(0<c<=l for c in x),'over it',sum(c>l for c in x),'none missing',sum(c==0 for c in x),'of',len(x))
print('var',sum(r['var'] for r in rs))
