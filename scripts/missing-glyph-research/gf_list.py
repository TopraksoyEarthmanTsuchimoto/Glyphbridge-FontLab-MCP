"""Newest Google Fonts families: counts and dates only, no names."""
import json,urllib.request
from collections import Counter
q=urllib.request.Request("https://fonts.google.com/metadata/fonts",headers={"User-Agent":"python-urllib"})
t=urllib.request.urlopen(q,timeout=40).read().decode("utf-8"); t=t[t.index("{"):]; J=json.loads(t); F=J["familyMetadataList"]
json.dump(F,open("gf_meta.json","w"))
F=[f for f in F if "latin" in f.get("subsets",[])]; F.sort(key=lambda f:f["dateAdded"],reverse=True)
print(len(F),"families with Latin; keys",list(F[0])[:25])
for d in ("2026-12-01","2026-11-01","2026-10-15","2026-09-01","2026-07-01","2026-01-01"): 
    z=[f for f in F if f["dateAdded"]>=d]; print("added since",d,len(z),dict(Counter(f["category"] for f in z)),"with italic",sum(any(k.endswith("i") for k in f["fonts"]) for f in z))
