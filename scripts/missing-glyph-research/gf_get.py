"""Download one file per family from the public google/fonts repository. No names are printed."""
import json,os,random,re,urllib.request,urllib.parse
from concurrent.futures import ThreadPoolExecutor
UA={"User-Agent":"python-urllib"}
def get(u): return urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=60).read()
F=[f for f in json.load(open("gf_meta.json")) if "latin" in f.get("subsets",[]) and f["dateAdded"]>="2026-09-01"]; F.sort(key=lambda f:f["family"])
rnd=random.Random(44); it=[f["family"] for f in F if any(k.endswith("i") for k in f["fonts"])]; slant=set(rnd.sample(it,min(6,len(it))))
def one(a):
    i,f=a; d=re.sub(r"[^a-z0-9]","",f["family"].lower())
    try: L=json.loads(get(f"https://api.github.com/repos/google/fonts/contents/ofl/{d}"))
    except Exception as e: return i,"listing failed "+str(e)[:60]
    T=[x for x in L if x["name"].lower().endswith(".ttf")]; w=f["family"] in slant
    if not T:
        return i,"no ttf in the folder"
    T=[x for x in T if ("italic" in x["name"].lower())==w] or T
    x=min(T,key=lambda x:(not("[" in x["name"] or "regular" in x["name"].lower() or x["name"].lower().endswith("-italic.ttf")),len(x["name"])))
    b=get(x["download_url"]); open(f"gf/g{i:02d}.ttf","wb").write(b); return i,("italic" if w else "upright")+f" {len(b)//1024} KB"
with ThreadPoolExecutor(5) as p:
    for r in p.map(one,enumerate(F,1)): print(*r)
