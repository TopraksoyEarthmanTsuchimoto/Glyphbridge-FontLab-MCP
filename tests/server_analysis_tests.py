"""Tests of the server-side outline analysis (analyze_outline and friends) against REAL data captured from
FontLab 8: testglyph1 (element scale + offset), testglyph4 (10 degree slant), identity glyphs, the Power Brush
glyph A, plus simulated mirror / two-element / fallback / failure cases. The MCP SDK is stubbed, so only the
standard library is needed. PRINT based; compare with expected_server_output.txt (run_all.py does that)."""
import sys, types, json, math
import os
HERE = os.path.dirname(os.path.abspath(__file__))
def _find(name):
    """Locate a project file: next to this script, one folder up, or in the current folder."""
    for d in (os.path.join(HERE, ".."), HERE, os.getcwd()):
        p = os.path.join(d, name)
        if os.path.exists(p):
            return p
    raise SystemExit("cannot find " + name + ": put the tests folder inside the project folder (next to it), or run from there")
# stub the MCP SDK so the server module can be imported
m1=types.ModuleType("mcp"); m2=types.ModuleType("mcp.server"); m3=types.ModuleType("mcp.server.mcpserver"); m4=types.ModuleType("mcp.server.mcpserver.exceptions")
class ToolError(Exception): pass
m4.ToolError=ToolError
class MCPServer:
    def __init__(self,*a,**k): pass
    def tool(self): return lambda f: f
m2.MCPServer=MCPServer
m3.Context=type("Context",(),{})  # server v0.34 imports it for the tools' ctx parameter
class Image:  # server v0.117: render_glyph_line returns the SDK's Image beside a TextContent
    def __init__(self, path=None, data=None, format=None): self.path, self.data, self.format = path, data, format
m3.Image=Image
m5=types.ModuleType("mcp.types")
class TextContent:
    def __init__(self, type=None, text=None): self.type, self.text = type, text
m5.TextContent=TextContent
sys.modules.update({"mcp":m1,"mcp.server":m2,"mcp.server.mcpserver":m3,"mcp.server.mcpserver.exceptions":m4,"mcp.types":m5})
import importlib.util
spec=importlib.util.spec_from_file_location("srv",_find("glyphbridge_mcp_server.py")); srv=importlib.util.module_from_spec(spec); spec.loader.exec_module(srv)

def mk(name,nodes,bbox,margins,comp=0):
    contours=[]; cur=None
    for i,(x,y,kind,sm) in enumerate(nodes):
        if kind=="Move": cur=[]; contours.append(cur)
        cur.append({"index":i,"x":float(x),"y":float(y),"kind":kind,"smooth":sm})
    return {"open":True,"found":True,"name":name,"layer_route":"body","layer_name":"test_font","node_count":len(nodes),
            "contour_count_reported":len(contours),"contour_count_grouped":len(contours),
            "contours":[{"node_count":len(c),"nodes":c} for c in contours],
            "fontlab_bbox":bbox,"margins":margins,"component_count":comp}
def bb(l,r,b,t): return {"left":l,"right":r,"bottom":b,"top":t}

# ---- testglyph1 (the odd one), real captured data ----
# (x, y, on-curve flag) of every node, captured from FontLab 8 and embedded here so that no data files are needed
P=[
    (82, 378, 1), (99, 416, 0), (167, 430, 0), (201, 418, 1), (218, 412, 0), (243, 385, 0), (257, 350, 0), (255, 314,
    0), (245, 299, 1), (235, 284, 0), (214, 251, 0), (191, 223, 0), (169, 206, 0), (157, 207, 1), (145, 208, 0), (122,
    208, 0), (100, 214, 0), (82, 230, 0), (76, 248, 1), (64, 283, 0), (72, 355, 0), (167, 159, 1), (152, 153, 0),
    (127, 139, 0), (113, 123, 0), (113, 106, 0), (125, 97, 1), (137, 88, 0), (160, 70, 0), (183, 61, 0), (203, 63, 0),
    (212, 72, 1), (221, 81, 0), (237, 101, 0), (247, 120, 0), (247, 138, 0), (239, 146, 1), (223, 163, 0), (184, 167,
    0)]
n1=[(x,y,("Move" if i in (0,21) else "On" if on else "Off"),bool(on)) for i,(x,y,on) in enumerate(P)]
g1=mk("testglyph1",n1,bb(75.89375305175781,259.52647709846497,83.08723449707031,440.5165710449219),
      {"left":78.74814772605895,"right":74.30605468153954,"width":333.0})
r=srv.analyze_outline(g1); v=r["verification"]
print("testglyph1:",v["status"],v.get("calibration"))
n4=r["contours"][0]["nodes"][4]; print("  node 4:",n4["x"],n4["y"],"(FontLab readout 222.4, 423.1) raw",n4["raw_x"],n4["raw_y"])
print("  margins rebuilt:",v["margin_check"]["reconstructed_left_margin"],v["margin_check"]["reconstructed_right_margin"],"vs FontLab 78.748 / 74.306")
print("  ink_bbox:",r["ink_bbox"])

# ---- testglyph3 (after one TT conversion) ----
k3=["Move","On","Off","Off","Off","Off","On","Off","Off","Off","Off"]
xy3=[(128,414),(383,274),(357,267),(307,235),(255,208),(202,200),(173,217),(144,234),(110,281),(99,334),(111,389)]
n3=[(x,y,k,k in("Move","On")) for (x,y),k in zip(xy3,k3)]
g3=mk("testglyph3",n3,bb(99,383,200,414),{"left":101.86956521739131,"right":117.0,"width":500.0})
r=srv.analyze_outline(g3); print("testglyph3:",r["verification"]["status"],"| ink",r["ink_bbox"],"| curve type",r["contours"][0]["curve_type"])

# ---- testglyph2 (Pen, cubic, has a straight edge) ----
k2=[(128,414,"Move"),(383,274,"On"),(314,255,"Curve"),(250,172,"Curve"),(173,217,"On"),(96,262,"Curve"),(83,347,"Curve")]
n2=[(x,y,k,k in("Move","On")) for x,y,k in k2]
g2=mk("testglyph2",n2,bb(83,383,172,414),{"left":102.0,"right":117.0,"width":500.0})
r=srv.analyze_outline(g2); mc=r["verification"]["margin_check"]
print("testglyph2 rebuilt margins:",mc["reconstructed_left_margin"],mc["reconstructed_right_margin"],"| FontLab shows LSB 102, RSB 117 (displayed truncated)")
print("  svg:",r["contours"][0]["svg_path"])
g2["margins"]={"left":mc["reconstructed_left_margin"],"right":mc["reconstructed_right_margin"],"width":500.0}
print("  status when margins agree:",srv.analyze_outline(g2)["verification"]["status"])

# ---- A (Brush, 54 nodes cubic), real captured data ----
# (x, y, kind, smooth) of all 54 nodes, captured from FontLab 8 and embedded here (it used to be data/glyph_A.json)
nA=[
    (328.23883887862866, 366.2305774670247, 'Move', False), (345.46727382225595, 317.9526819282356, 'Curve', False),
    (356.767469245017, 267.6658039408988, 'Curve', False), (376.306807013645, 220.19451060675675, 'On', True),
    (387.5974254951141, 192.76368013520087, 'Curve', False), (402.17304066820077, 166.89093232081277, 'Curve', False),
    (415.6330506323567, 140.5050257220584, 'On', True), (421.624448768825, 128.75997708942037, 'Curve', False),
    (426.6192506934422, 116.50185143315981, 'Curve', False), (432.55136558110087, 104.79268386205109, 'On', True),
    (433.77519456295744, 102.37701611145674, 'Curve', False), (435.85110368202885, 100.46947337466405, 'Curve',
    False), (438.7277255219118, 100.46947337466405, 'On', True), (452.48414996349163, 100.46947337466405, 'Curve',
    False), (464.5339355293175, 123.57894148534155, 'Curve', False), (464.5339355293175, 135.5679261436826, 'On',
    True), (464.5339355293175, 137.28412428753188, 'Curve', False), (464.33230654185945, 139.00599235279572, 'Curve',
    False), (463.691163831836, 140.61080717749982, 'On', True), (449.0971513065585, 177.14040860059768, 'Curve',
    False), (427.34351794152894, 210.7122935774305, 'Curve', False), (411.4108268387242, 246.714814680223, 'On',
    True), (396.3062834284004, 280.84600064054683, 'Curve', False), (386.20826721059365, 316.8648455041332, 'Curve',
    False), (375.397281948539, 352.5052531787663, 'On', True), (372.2983246716432, 362.7215376373622, 'Curve', False),
    (357.6716880779047, 411.4046719982442, 'Curve', False), (353.54672763969535, 416.78468100736626, 'On', True),
    (352.1070449907513, 418.66239734855804, 'Curve', False), (349.9972617396382, 419.5279889310966, 'Curve', False),
    (347.6662261164027, 419.5279889310966, 'On', True), (326.18534780222524, 419.5279889310966, 'Curve', False),
    (283.52027910634206, 342.36503771087894, 'Curve', False), (273.15594822030636, 323.1828985725723, 'On', True),
    (258.9314101965357, 296.8563493191386, 'Curve', False), (241.41009652996118, 272.1059715102761, 'Curve', False),
    (230.4165130066987, 244.13170193069394, 'On', True), (213.42360402730668, 200.89155046189023, 'Curve', False),
    (209.33635635518328, 153.59783126156594, 'Curve', False), (194.55227719156198, 109.46812556176133, 'On', True),
    (193.3446264681785, 105.86335109990596, 'Curve', False), (192.46606447068254, 102.26183469417194, 'Curve', False),
    (192.46606447068254, 98.43207385631742, 'On', True), (192.46606447068254, 93.56611748525249, 'Curve', False),
    (194.5974180734857, 88.47201106890337, 'Curve', False), (200.3337738835973, 88.47201106890337, 'On', True),
    (210.68356740217916, 88.47201106890337, 'Curve', False), (220.18116225778962, 104.10291921716298, 'Curve', False),
    (223.44772280843802, 112.53187443823866, 'On', True), (243.40155224263856, 164.02026174410787, 'Curve', False),
    (241.30086252343926, 220.7889645625298, 'Curve', False), (271.3587168844717, 269.02879757237304, 'On', True),
    (291.1603464904365, 300.8084214284553, 'Curve', False), (304.80745431048996, 336.8400693737857, 'Curve', False)]
gA=mk("A",nA,bb(192.46606447068254,464.5339355293175,88.47201106890337,419.5279889310966),{"left":192.5,"right":174.5,"width":639.0})
r=srv.analyze_outline(gA); mc=r["verification"]["margin_check"]
print("A rebuilt margins:",mc["reconstructed_left_margin"],mc["reconstructed_right_margin"],"| FontLab shows LSB 192, RSB 174 -> expect [192,193) and [174,175)")
print("  A curve type",r["contours"][0]["curve_type"],"| contours",r["contour_count"],"| path pieces:",r["contours"][0]["svg_path"].count("C"),"cubics")

# ---- negative / edge cases ----
bad=json.loads(json.dumps(g3)); bad["margins"]["left"]=95.0
print("tampered margin ->",srv.analyze_outline(bad)["verification"]["status"])
nb=json.loads(json.dumps(g3)); nb["fontlab_bbox"]={"error":"boundingBox raised: x"}
print("no FontLab bbox ->",srv.analyze_outline(nb)["verification"]["status"])
cm=json.loads(json.dumps(g3)); cm["component_count"]=2
print("components note present:",any("component" in n for n in srv.analyze_outline(cm)["notes"]))
od=json.loads(json.dumps(g2)); od["contours"][0]["nodes"][2]["kind"]="Off"
ro=srv.analyze_outline(od); print("mixed handle kinds ->",ro["verification"]["status"],"|",ro["contours"][0].get("reconstruction_error"))
cb=json.loads(json.dumps(g2)); cb["contours"][0]["nodes"][3]["kind"]="Weird"
rb=srv.analyze_outline(cb); print("unknown kind ->",rb["verification"]["status"],"|",rb["contours"][0].get("reconstruction_error"))
nm=json.loads(json.dumps(g2)); nm["contours"][0]["nodes"][0]["kind"]="On"
rn=srv.analyze_outline(nm); print("no Move start ->",rn["verification"]["status"],"|",rn["contours"][0].get("reconstruction_error"))

print("---- new in v0.8 ----")
import copy
g1a=copy.deepcopy(g1); g1a["shape_count"]=1
r=srv.analyze_outline(g1a); v=r["verification"]
print("shape_count=1 ->",v["status"],"| as_element_transform:",v["calibration"]["as_element_transform"])
g1b=copy.deepcopy(g1); g1b["shape_count"]=2
r=srv.analyze_outline(g1b); print("shape_count=2 ->",r["verification"]["status"],"|",[n for n in r["notes"] if "elements" in n][0][:90])
g1c=copy.deepcopy(g1); g1c["shape_count"]=None
r=srv.analyze_outline(g1c); print("shape_count=None ->",r["verification"]["status"],"| has 'could not be read' note:",any("could not be read" in n for n in r["notes"]))
# slant simulation: x' = x + 0.3*y applied to testglyph2's raw nodes, FontLab reports slanted bbox/margins.
# The single-axis calibration must NOT be allowed to claim success.
import math
k2=[(128,414,"Move"),(383,274,"On"),(314,255,"Curve"),(250,172,"Curve"),(173,217,"On"),(96,262,"Curve"),(83,347,"Curve")]
sl=[(x+0.3*y,y) for x,y,_ in k2]
nsl=[(x,y,k,k in("Move","On")) for (x,y),(_,_,k) in zip(sl,k2)]
# the "FontLab" truth for a slanted ELEMENT: slant applied to the raw (unslanted) nodes
raw=mk("slanted",[(x,y,k,k in("Move","On")) for x,y,k in k2],bb(0,0,0,0),{})
truth=[(x+0.3*y,y) for x,y,_ in k2]
tb=bb(min(p[0] for p in truth),max(p[0] for p in truth),min(p[1] for p in truth),max(p[1] for p in truth))
# FontLab's margins come from the true slanted CURVE extremes:
tr=srv.analyze_outline(mk("t",[(sx_,sy_,k,k in("Move","On")) for (sx_,sy_),(_,_,k) in zip(truth,k2)],tb,{"left":0,"right":0,"width":500}))
ink=tr["ink_bbox"]; margins={"left":ink["left"],"right":500-ink["right"],"width":500.0}
raw=mk("slanted",[(x,y,k,k in("Move","On")) for x,y,k in k2],tb,margins); raw["shape_count"]=1
r=srv.analyze_outline(raw); mc=r["verification"]["margin_check"]
print("slanted element (not modelled): status =",r["verification"]["status"],"| margin check agrees:",mc["agrees"],
      "| rebuilt L/R margin",mc["reconstructed_left_margin"],mc["reconstructed_right_margin"],"vs FontLab",round(margins["left"],3),round(margins["right"],3))

print("---- testglyph4 (real slant 10 deg case) ----")
k4=[(128,414,"Move"),(383,274,"On"),(314,255,"Curve"),(250,172,"Curve"),(173,217,"On"),(96,262,"Curve"),(83,347,"Curve")]
g4=mk("testglyph4",[(x,y,k,k in("Move","On")) for x,y,k in k4],
      bb(142.198,431.314,172,414),{"left":158.87538476707536,"right":68.68640728588059,"width":500.0})
g4["shape_count"]=1
r=srv.analyze_outline(g4)
print("status:",r["verification"]["status"])
print("coordinate_space:",r["coordinate_space"][:80],"...")
print("node 0 shown as:",r["contours"][0]["nodes"][0],"(raw expected: 128, 414; displayed is really ~201.0)")
print("has attempted_calibration_NOT_applied:","attempted_calibration_NOT_applied" in r["verification"],"| has 'calibration':","calibration" in r["verification"])
print("ink_bbox:",r["ink_bbox"])
print("explanatory note present:",any("rotation or slant" in n for n in r["notes"]))
# regression: coordinate_space for the other statuses
for nm,g in (("testglyph1",g1a),("testglyph3",g3)):
    rr=srv.analyze_outline(g); print(nm,rr["verification"]["status"],"|",rr["coordinate_space"][:60])

# ======================= v0.9: DIRECT route with real element matrices =======================
import copy, math
print("\n==== v0.9 direct route ====")
IDM=dict(m11=1.0,m12=0.0,m21=0.0,m22=1.0,dx=0.0,dy=0.0,isIdentity=True)
def els(*shapes,wrapper="cached"):
    return {"available":True,"wrapper":wrapper,"source":"flGlyph(fgGlyph, fgFont)","layer_name":"test_font","shapes":list(shapes)}
def shp(contours,matrix,composite=False,component=False):
    return {"shape_type":"ShapeContours","contours":contours,"is_component":component,"is_composite":composite,"matrix":matrix}

# 1. testglyph1: real matrix, real FontLab box + margins
d=copy.deepcopy(g1); d["elements"]=els(shp(2,dict(m11=0.9514648914337158,m12=0.0,m21=0.0,m22=0.9686431884765625,dx=15.0,dy=24.0)))
r=srv.analyze_outline(d); v=r["verification"]
n0=r["contours"][0]["nodes"][0]; n4=r["contours"][0]["nodes"][4]
print("1 testglyph1:",v["status"],"|",v["transform_source"][:42],"| node0 (%s, %s) raw (%s, %s)"%(n0["x"],n0["y"],n0["raw_x"],n0["raw_y"]),"(FontLab shows 93, 390.1)")
print("   node4 (%s, %s) (FontLab 222.4, 423.1) | margins rebuilt %s / %s vs 78.748 / 74.306"%(n4["x"],n4["y"],v["margin_check"]["reconstructed_left_margin"],v["margin_check"]["reconstructed_right_margin"]))
print("   element:",r["elements"][0]["description"])

# 2. testglyph4: the 10 degree slant that the estimate had to REFUSE
d=copy.deepcopy(g4); d["elements"]=els(shp(1,dict(m11=1.0,m12=0.0,m21=0.17632697522640228,m22=1.0,dx=0.0,dy=0.0)))
r=srv.analyze_outline(d); v=r["verification"]; n0=r["contours"][0]["nodes"][0]
print("2 testglyph4:",v["status"],"(was 'unverified' before) | node0 x=%s (expected 128+0.17633*414 = 201.0)"%n0["x"],"| margins %s / %s vs FontLab 158.875 / 68.686"%(v["margin_check"]["reconstructed_left_margin"],v["margin_check"]["reconstructed_right_margin"]))
print("   element:",r["elements"][0]["description"])
print("   svg:",r["contours"][0]["svg_path"][:70],"...")

# 3. identity glyphs
for nm,g,sh in (("testglyph3",g3,shp(1,IDM)),("testglyph2",g2,shp(1,IDM)),("A",gA,shp(1,IDM,composite=True))):
    dd=copy.deepcopy(g); dd["elements"]=els(sh)
    if nm in("testglyph2","A"):   # their margins in the earlier tests were placeholders: take what the direct build reproduces
        tmp,_p,_ok,_n=srv._build_contours_with_matrices(dd["contours"],[(1,0,0,1,0,0)]*len(dd["contours"]))
        ib=srv._box(_p); dd["margins"]={"left":ib["left"],"right":dd["margins"]["width"]-ib["right"],"width":dd["margins"]["width"]}
    r=srv.analyze_outline(dd); print("3",nm,":",r["verification"]["status"],"|",r["elements"][0]["description"],"| composite note:",any("composite" in n for n in r["notes"]))

# 4. MIRROR: same bounding box and margins as the original, but the nodes are reversed. Estimate vs direct.
raw=[(128,414,"Move"),(383,274,"On"),(314,255,"Curve"),(250,172,"Curve"),(173,217,"On"),(96,262,"Curve"),(83,347,"Curve")]
mir=(-1.0,0.0,0.0,1.0,466.0,0.0)
dm=mk("mirrored",[(x,y,k,k in("Move","On")) for x,y,k in raw],bb(83,383,172,414),{"left":0,"right":0,"width":500.0}); dm["shape_count"]=1
_c,_p,_ok,_n=srv._build_contours_with_matrices(dm["contours"],[mir]); ib=srv._box(_p)
dm["margins"]={"left":ib["left"],"right":500.0-ib["right"],"width":500.0}
est=srv.analyze_outline(copy.deepcopy(dm))
dm["elements"]=els(shp(1,dict(m11=-1.0,m12=0.0,m21=0.0,m22=1.0,dx=466.0,dy=0.0)))
dr=srv.analyze_outline(dm)
print("4 mirrored glyph")
print("   WITHOUT the matrix (estimate only):",est["verification"]["status"],"| node0 x =",est["contours"][0]["nodes"][0]["x"],"<- raw, WRONG but 'verified'?" if est["verification"]["status"]=="verified" else "")
print("   WITH the real matrix              :",dr["verification"]["status"],"| node0 x =",dr["contours"][0]["nodes"][0]["x"],"(true mirrored position 466-128 = 338) |",dr["elements"][0]["description"])

# 5. two elements, each with its own transform
tw=copy.deepcopy(g1)
ms=[(1.0,0.0,0.0,1.0,0.0,0.0),(0.5,0.0,0.0,0.5,100.0,50.0)]
_c,_p,_ok,_n=srv._build_contours_with_matrices(tw["contours"],ms); ib=srv._box(_p)
allt=[srv._apply_matrix(ms[ci],n["x"],n["y"]) for ci,c in enumerate(tw["contours"]) for n in c["nodes"]]; tb=srv._box(allt)
tw["fontlab_bbox"]={"left":tb["left"],"right":tb["right"],"bottom":tb["bottom"],"top":tb["top"]}
tw["margins"]={"left":ib["left"],"right":333.0-ib["right"],"width":333.0}
tw["elements"]=els(shp(1,dict(m11=1.0,m12=0.0,m21=0.0,m22=1.0,dx=0.0,dy=0.0)),shp(1,dict(m11=0.5,m12=0.0,m21=0.0,m22=0.5,dx=100.0,dy=50.0)))
r=srv.analyze_outline(tw)
print("5 two elements:",r["verification"]["status"],"|",len(r["elements"]),"elements |",[e["description"][:30] for e in r["elements"]],"| mapping note:",any("2 elements" in n for n in r["notes"]))

# 6. fallbacks (the estimating route must still work, and say why)
d=copy.deepcopy(g4); d["elements"]={"available":False,"error":"RuntimeError: boom"}
r=srv.analyze_outline(d); print("6a unavailable    :",r["verification"]["status"],"| note:",[n for n in r["notes"] if "could not be read" in n][0][:60])
d=copy.deepcopy(g4); d["elements"]={"available":False,"error":"disabled (modern=no)"}
r=srv.analyze_outline(d); print("6b switched off   :",r["verification"]["status"],"| extra note:",any("element transforms" in n for n in r["notes"]))
d=copy.deepcopy(g1); d["shape_count"]=1; d["elements"]=els(shp(2,IDM))     # matrices contradict FontLab's box
r=srv.analyze_outline(d); print("6c matrix disagrees:",r["verification"]["status"],"(estimate takes over) | note:",[n for n in r["notes"] if "did not reproduce" in n][0][:70])
d=copy.deepcopy(g1); d["elements"]=els(shp(3,IDM))
r=srv.analyze_outline(d); print("6d contour mismatch:",any("mapping is unclear" in n for n in r["notes"]))
d=copy.deepcopy(g1); d["elements"]=els(shp(2,IDM,component=True))
r=srv.analyze_outline(d); print("6e component      :",any("component reference" in n for n in r["notes"]))
d=copy.deepcopy(g4); d["elements"]=els(shp(1,{"m11":1.0}))
r=srv.analyze_outline(d); print("6f incomplete matrix:",any("incomplete" in n for n in r["notes"]))
d=copy.deepcopy(g4); r=srv.analyze_outline(d); print("6g no 'elements' key (old listener):",r["verification"]["status"],"| no extra note:",not any("element transforms" in n for n in r["notes"]))
d=copy.deepcopy(g1); d["elements"]=els(shp(2,dict(m11=0.9514648914337158,m12=0.0,m21=0.0,m22=0.9686431884765625,dx=15.0,dy=24.0))); d["fontlab_bbox"]={"error":"boom"}
r=srv.analyze_outline(d); print("6h no FontLab bbox:",r["verification"]["status"],"| note:",any("unavailable" in n for n in r["notes"]))

# 7. matrix descriptions
for mx in ((1,0,0,1,0,0),(0.9514648914337158,0,0,0.9686431884765625,15,24),(1,0,0.17632697522640228,1,0,0),(-1,0,0,1,466,0),(math.cos(0.5),math.sin(0.5),-math.sin(0.5),math.cos(0.5),0,0)):
    print("7",srv._describe_matrix(mx))

# ======================= v0.114: measure_pair_spacing (faked listener replies) =======================
print("\n==== v0.114 measure_pair_spacing ====")
print("m0 default depth share:", srv._MEASURE_DEPTH_SHARE, "| the hand predictions below use 10 %")
_SHARE0 = srv._MEASURE_DEPTH_SHARE
srv._MEASURE_DEPTH_SHARE = 0.10
KAPPA = 0.5522847498

def rect_nodes(x0, y0, x1, y1):
    return [(x0, y0, "Move", False), (x1, y0, "On", False), (x1, y1, "On", False), (x0, y1, "On", False)]

def circle_nodes(cx, cy, r):
    k = KAPPA * r
    return [(cx + r, cy, "Move", True), (cx + r, cy + k, "Curve", False), (cx + k, cy + r, "Curve", False), (cx, cy + r, "On", True),
            (cx - k, cy + r, "Curve", False), (cx - r, cy + k, "Curve", False), (cx - r, cy, "On", True),
            (cx - r, cy - k, "Curve", False), (cx - k, cy - r, "Curve", False), (cx, cy - r, "On", True),
            (cx + k, cy - r, "Curve", False), (cx + r, cy - k, "Curve", False)]

def legacy(name, nodes, width, comp=0, left_off=0.0):
    """A legacy-route outline reply whose FontLab box and margins agree with its nodes (left_off breaks the left margin)."""
    xs = [n[0] for n in nodes]; ys = [n[1] for n in nodes]
    box = bb(min(xs), max(xs), min(ys), max(ys))
    return mk(name, nodes, box, {"left": min(xs) + left_off, "right": width - max(xs), "width": float(width)}, comp)

def modern(name, contours, width, comp=0):
    """A modern-first reply (listener 0.120+): contours as (closed, [(x, y, kind)]) with kind On / Curve."""
    mcs, on = [], []
    for ci, (closed, pts) in enumerate(contours):
        mcs.append({"index": ci, "closed": closed, "clockwise": True,
                    "nodes": [{"x": float(x), "y": float(y), "isOn": k == "On", "isCurve": k == "Curve", "smooth": False} for x, y, k in pts]})
        on += [(x, y) for x, y, k in pts]
    xs = [p[0] for p in on]
    return {"open": True, "found": True, "name": name, "source": "modern", "component_count": comp,
            "modern_outline": {"available": True, "contours": mcs, "node_count": len(on),
                               "margins": {"lsb": min(xs), "rsb": width - max(xs), "advance": float(width)}}}

GLYPHS = {
    "ha": legacy("ha", rect_nodes(50, 0, 250, 700), 300),                 # lsb 50, rsb 50
    "hb": legacy("hb", rect_nodes(60, 0, 260, 700), 320),                 # lsb 60, rsb 60
    "hc": legacy("hc", rect_nodes(60.5, 0, 260.5, 700), 321),             # lsb 60.5: ha:hc = 110.5
    "T": legacy("T", rect_nodes(0, 640, 600, 700) + rect_nodes(270, 0, 330, 640), 600),
    "o": legacy("o", circle_nodes(300, 260, 260) + circle_nodes(300, 260, 180), 600),
    "comp": legacy("comp", rect_nodes(50, 0, 250, 700), 300, comp=1),
    "empty": mk("empty", [], bb(0, 0, 0, 0), {"left": 0, "right": 0, "width": 500.0}),
    "off": legacy("off", rect_nodes(50, 0, 250, 700), 300, left_off=5.0),
    "far": legacy("far", rect_nodes(1500, 0, 1600, 700), 4000),           # self-pair gap 3900
    "zz": legacy("zz", rect_nodes(-20, 0, 320, 700), 300),                # sidebearings -20 / -20
    "lp": legacy("lp", rect_nodes(0, 0, 60, 500) + rect_nodes(250, 0, 300, 500), 300),
    "dot": legacy("dot", rect_nodes(0, 200, 50, 250), 50),
    "neg": legacy("neg", rect_nodes(-85, 0, 385, 700), 300),             # sidebearings -85 / -85: limited self gap -170
    "quote": legacy("quote", rect_nodes(50, 600, 100, 700), 150),
    "period": legacy("period", rect_nodes(50, 0, 100, 100), 150),
    "mo": modern("mo", [(True, [(40, 0, "On"), (560, 0, "On"), (560, 520, "On"), (40, 520, "On")]),
                        (False, [(100, 100, "On"), (200, 300, "On")])], 600, comp=1),
}
KERN = {("T", "o"): (-80, "glyph : class", {"right_class": "o_cls"})}
CHARS = {"T": "T", "o": "o", "a": "ha", "b": "hb"}
LOG = []
srv._require_listener = lambda *a, **k: None

def _kern_entry(a, b):
    v, s, extra = KERN.get((a, b), (0, "none", {}))
    if a not in GLYPHS or b not in GLYPHS:
        return {"left": a, "right": b, "error": f"no glyph named '{a if a not in GLYPHS else b}'"}
    return dict({"left": a, "right": b, "value": v, "source": s}, **extra)

def fake_get(path):
    LOG.append(("GET", path, srv._target_headers("GET", path)))
    if path.startswith("/glyph/outline?name="):
        name = srv.unquote(path.split("=", 1)[1].split("&")[0])
        if name not in GLYPHS:
            return {"open": True, "found": False}
        return copy.deepcopy(GLYPHS[name])
    raise AssertionError("unexpected GET " + path)

def fake_post(path, payload, timeout=None):
    LOG.append(("POST", path, srv._target_headers("POST", path)))
    assert path == "/kerning/pairs", path
    if "pairs" in payload:
        res = [_kern_entry(a, b) for a, b in payload["pairs"]]
    else:
        t = payload["text"]
        res = []
        for c1, c2 in zip(t, t[1:]):
            if c1 not in CHARS or c2 not in CHARS:
                res.append({"left": CHARS.get(c1), "right": CHARS.get(c2), "chars": c1 + c2, "error": "a character has no glyph"})
            else:
                res.append(dict(_kern_entry(CHARS[c1], CHARS[c2]), chars=c1 + c2))
    return {"open": True, "results": res, "units_per_em": 1000, "master": "Regular", "master_count": 1, "table_size": len(KERN)}

srv._call_listener = fake_get
srv._call_listener_post = fake_post

def run(**kw):
    srv._FONT_CALLS.clear(); srv._MASTER_CALLS.clear(); LOG.clear()
    try:
        return srv.measure_pairs(**kw)
    except ToolError as e:
        return "ToolError: " + str(e)

def short(r, keys=("kerning_used", "kerning_source", "measured_heights", "smallest_gap", "mean_gap", "mean_limited_gap", "status",
                   "suggested_kerning", "change_from_current", "collides", "collision_limit", "closest_distance",
                   "closest_distance_at_suggestion", "error")):
    return {k: r[k] for k in keys if k in r}

# 1. two rectangles: every gap by hand
r = run(pairs=[["ha", "hb"]], references=[["ha", "ha"]])
e = r["results"][0]
print("m1 rectangles:", short(e))
print("   predicted : gap 50 + 0 + 60 = 110 at every height, limited 110, target ha:ha 100 -> suggestion -10, closest 110 (then 100)")
print("   target    :", e["target"], "| depth", r["depth"], r["depth_source"][:30], "| step", r["step"], "| rows", len(e["profile"]), e["profile"][:2])
print("   reads     :", [(m, p.split("?")[0]) for m, p, h in LOG])
r = run(pairs=[["ha", "hb"]])
print("m1b self-pair fallback:", r["results"][0]["target"]["source"], "| target", r["results"][0]["target"]["mean_limited_gap"], "(ha:ha 100, hb:hb 120) | suggestion", r["results"][0]["suggested_kerning"])

# 2. what if
r = run(pairs=[["ha", "hb", -30]], references=[["ha", "ha"]], profile=False)
e = r["results"][0]
print("m2 what if -30:", short(e), "| current:", e["current_kerning"], "| profile left out:", "profile" not in e)

# 3. T and o: the depth limit (independent check: the exact circle)
r = run(pairs=[["T", "o"]], references=[["ha", "ha"]], profile=False)
e = r["results"][0]
def x_left_o(y):
    return 300 - math.sqrt(max(0.0, 260 ** 2 - (y - 260) ** 2))
D = 100.0
mean_lim0 = sum(0 + min(600 - 330, D) + 40 + min(x_left_o(y) - 40, D) for y in range(0, 521)) / 521
print("m3 T:o       :", short(e))
print("   predicted : heights 0..520, smallest raw 270 + 40 - 80 = 230 at y 260, mean limited with no kerning (exact circle) %.2f, "
      "so with -80: %.2f; suggestion 100 - %.2f = %d" % (mean_lim0, mean_lim0 - 80, mean_lim0, srv._round_half_away(100 - mean_lim0)))
print("   current   :", e["current_kerning"], "| checks:", srv._mp_build_glyph("o", GLYPHS["o"], srv.analyze_outline(copy.deepcopy(GLYPHS["o"])))["check"])

# 4. cases that cannot be measured, never a 0
for pair in (["ha", "comp"], ["ha", "empty"], ["ha", "nosuch"], ["quote", "period"]):
    r = run(pairs=[pair], references=[["ha", "ha"]], profile=False)
    print("m4", pair, "->", r["results"][0].get("error"), "| has a gap:", "smallest_gap" in r["results"][0])

# 5. unverified: no suggestion
r = run(pairs=[["off", "hb"]], references=[["ha", "ha"]], profile=False)
e = r["results"][0]
print("m5 unverified:", e["status"], "| suggestion", e["suggested_kerning"], "|", e.get("suggestion_withheld"), "|", e["unverified_reasons"][0][:90])
r = run(pairs=[["ha", "hb"]], references=[["off", "off"]], profile=False)
e = r["results"][0]
print("m5b unverified reference:", e["status"], "| suggestion", e["suggested_kerning"], "|", e["unverified_reasons"][0][:60])
r = run(pairs=[["ha", "hb"]], references=[["comp", "comp"]], profile=False)
print("m5c unmeasurable reference:", r["results"][0]["target"], "|", r["results"][0]["suggestion_withheld"][:60])
_tol = srv._MEASURE_CHECK_TOLERANCE; srv._MEASURE_CHECK_TOLERANCE = -1.0
r = run(pairs=[["ha", "hb"]], references=[["ha", "ha"]], profile=False)
print("m5d profile check failing:", r["results"][0]["status"], "|", r["results"][0]["unverified_reasons"][0][:110])
srv._MEASURE_CHECK_TOLERANCE = _tol

# 6. the modern route: a component is read in place, an open contour is left out
r = run(pairs=[["ha", "mo"]], references=[["ha", "ha"]], profile=False)
e = r["results"][0]
print("m6 modern     :", short(e), "| open contours left out:", e.get("open_contours_left_out"))

# 7. rounding halves away from zero; beyond the UPM; a collision; reaching in without touching
print("m7 _round_half_away:", [srv._round_half_away(v) for v in (2.5, -2.5, 0.5, -0.5, 1.4, -1.6, 10.5, -10.5)], "| Python round:", [round(v) for v in (2.5, -2.5, -10.5)])
r = run(pairs=[["ha", "hc"]], references=[["ha", "ha"]], profile=False)
print("m7b half unit:", short(r["results"][0]), "(100 - 110.5 = -10.5 -> -11)")
r = run(pairs=[["ha", "hb"]], references=[["far", "far"]], profile=False)
print("m7c beyond the UPM:", r["results"][0]["suggested_kerning"], r["results"][0].get("suggestion_beyond_upm"))
r = run(pairs=[["ha", "hb"]], references=[["zz", "zz"]], profile=False)
print("m7d collision :", short(r["results"][0]), "| note:", r["results"][0].get("collision_note"))
r = run(pairs=[["lp", "dot"]], references=[["neg", "neg"]], profile=False)
print("m7e reaches in:", short(r["results"][0]), "| note:", r["results"][0].get("collision_note"))
_ins = r["agent_instruction"]
print("m7f collision told (0.118):", "When collides is true, say so with the suggestion" in _ins,
      "| touch or reach past:", "only reach past each other without touching otherwise" in _ins,
      "| both values, the person's choice:", "give both values and leave the choice to the person" in _ins)

# 8. text mode, and a character without a glyph
r = run(text="Tox", references=[["ha", "ha"]], profile=False)
print("m8 text:", r["mode"], [(x.get("chars"), x.get("left"), x.get("right"), x.get("suggested_kerning"), x.get("error")) for x in r["results"]])

# 9. limits: 50 pairs, 500 rows
r = run(pairs=[["ha", "hb"]] * 51)
print("m9 51 pairs:", str(r)[:120], "| requests sent:", len(LOG))
r = run(pairs=[["ha", "hb"]] * 51, confirmed_large_read=True, profile=False)
print("m9b approved:", r["count"] if isinstance(r, dict) else r)
r = run(pairs=[["T", "o"]], references=[["ha", "ha"]], step=1)
print("m9c 521 rows:", "profile" in r["results"][0], "|", r.get("profile_left_out", "")[:60])
r = run(pairs=[["T", "o"]], references=[["ha", "ha"]], step=1, confirmed_large_read=True)
print("m9d approved rows:", len(r["results"][0]["profile"]), "| summaries kept:", r["results"][0]["suggested_kerning"])

# 10. refusals before anything is read
for kw in ({"pairs": [["ha", "hb"]], "text": "ab"}, {}, {"pairs": [["ha", "hb", 1.5]]}, {"pairs": [["ha", "hb", True]]},
           {"pairs": [["ha", "hb"]], "references": [["ha", "ha"]] * 11}, {"pairs": [["ha", "hb"]], "depth": 0},
           {"pairs": [["ha", "hb"]], "step": float("inf")}, {"pairs": [["ha", "hb"]], "profile": "yes"},
           {"pairs": [["ha", "hb"]], "references": [["ha"]]}):
    r = run(**kw)
    print("m10", kw, "->", r[:110], "| requests:", len(LOG))

# 11. one call, one font and one master
_orig_get = srv._call_listener
def get_switching(path):
    srv._FONT_CALLS.append(("Font A" if not srv._FONT_CALLS else "Font B", None, 2))
    return fake_get(path)
srv._call_listener = get_switching
print("m11 font changed:", run(pairs=[["ha", "hb"]], references=[["ha", "ha"]])[:80])
def get_master(path):
    srv._MASTER_CALLS.append({"master": "Regular" if not srv._MASTER_CALLS else "Bold", "count": 2})
    return fake_get(path)
srv._call_listener = get_master
print("m11b master changed:", run(pairs=[["ha", "hb"]], references=[["ha", "ha"]])[:80])
srv._call_listener = _orig_get

# 12. the tool: master reaches both reads; the description
LOG.clear()
r = srv.measure_pair_spacing(pairs=[["ha", "hb"]], references=[["ha", "ha"]], profile=False, master="Bold")
print("m12 master named: suggestion", r["results"][0]["suggested_kerning"], "| headers:", sorted(set((m, p.split("?")[0], h.get("X-Glyphbridge-Target-Master")) for m, p, h in LOG)))
import inspect as _inspect
_sig = _inspect.signature(srv.measure_pair_spacing)
print("m12b master default None:", _sig.parameters["master"].default is None, "| note in the description:", srv.MASTER_PARAM_NOTE in srv.measure_pair_spacing.__doc__,
      "| first statement _note_client:", "_note_client(ctx)" in _inspect.getsource(srv.measure_pair_spacing).split('"""')[2].strip().split("\n")[0])
print("m12c one master: no several-masters sentence:", "not yet been run live" not in r["agent_instruction"], "| server", srv.SERVER_VERSION)
_post = srv._call_listener_post
srv._call_listener_post = lambda p, pl, timeout=None: dict(fake_post(p, pl, timeout), master_count=2)
r = run(pairs=[["ha", "hb"]], references=[["ha", "ha"]], profile=False)
print("m12d two masters:", "This font has 2 masters: this tool read one (master names it)" in r["agent_instruction"], "| no claim it never ran there:", "not yet been run live" not in r["agent_instruction"])
srv._call_listener_post = _post
print("m12e nothing written: only GET outline and POST /kerning/pairs:", all(p.startswith("/glyph/outline") or p == "/kerning/pairs" for _m, p, _h in LOG))

# 13. a height with no ink inside the measured range counts the full depth (an i-like glyph: stem 0..400, dot 500..600)
GLYPHS["ii"] = legacy("ii", rect_nodes(100, 0, 160, 400) + rect_nodes(100, 500, 160, 600), 260)
r = run(pairs=[["ii", "hb"]], references=[["ha", "ha"]], step=20)
e = r["results"][0]
print("m13 no-ink rows:", short(e, ("measured_heights", "smallest_gap", "mean_gap", "mean_limited_gap", "suggested_kerning")),
      "| row 440:", [x for x in e["profile"] if x["y"] == 440])
print("    predicted : rsb 100 + lsb 60 = 160 where both have ink; 99 heights (401..499) add the full depth 100: 160 + 9900 / 601 = %.2f" % (160 + 9900 / 601))

# 14. the smallest gap lies between whole-unit heights: a slanted stem against a circle (independent: the exact circle, sampled finely)
GLYPHS["sl"] = legacy("sl", [(0, 0, "Move", False), (100, 0, "On", False), (400, 520, "On", False), (300, 520, "On", False)], 450)
r = run(pairs=[["sl", "o"]], references=[["ha", "ha"]], profile=False)
e = r["results"][0]
best = min((450 - (100 + 300 * (j / 1000) / 520) + x_left_o(j / 1000), j / 1000) for j in range(0, 520001))
print("m14 refined   :", e["smallest_gap"], "| exact circle: gap %.2f at y %.2f (a cubic circle is not exact: the gap agrees within 0.1, the height within 0.5 at this flat minimum)" % best)

# 15. quadratic outlines (TrueType): a quadratic "circle" (on-curve points at the four extremes, off-curve points at the box's
# corners) through a legacy reply (Off nodes) and through a modern reply (neither isOn nor isCurve); and a quadratic arch whose top
# extreme lies inside a segment (t = 0.5), on the modern route. By hand, on the left quarter from (cx, cy + r) via (cx - r, cy + r) to
# (cx - r, cy): y = cy + r (1 - t^2), x = cx - r t (2 - t).
def qcircle(cx, cy, r):
    return [(cx + r, cy, "Move", True), (cx + r, cy + r, "Off", False), (cx, cy + r, "On", True), (cx - r, cy + r, "Off", False),
            (cx - r, cy, "On", True), (cx - r, cy - r, "Off", False), (cx, cy - r, "On", True), (cx + r, cy - r, "Off", False)]
GLYPHS["qo"] = legacy("qo", qcircle(300, 260, 260), 600)
GLYPHS["mqo"] = modern("mqo", [(True, [(x, y, "On" if k in ("Move", "On") else "Off") for x, y, k, _s in qcircle(300, 260, 260)])], 600)
GLYPHS["dome"] = modern("dome", [(True, [(100, 0, "On"), (500, 0, "On"), (500, 300, "On"), (300, 700, "Off"), (100, 300, "On")])], 600)
def x_left_q(y):
    t = math.sqrt(1 - abs(y - 260) / 260)
    return 300 - 260 * t * (2 - t)
q_mean0 = sum(50 + 0 + 40 + min(x_left_q(y) - 40, 100.0) for y in range(0, 521)) / 521
for nm in ("qo", "mqo"):
    r = run(pairs=[["ha", nm]], references=[["ha", "ha"]], step=65)
    e = r["results"][0]
    print("m15", nm, ":", short(e, ("measured_heights", "smallest_gap", "mean_limited_gap", "status", "suggested_kerning")),
          "| row 455:", [x for x in e["profile"] if x["y"] == 455])
print("    predicted : smallest 50 + 40 = 90 at y 260; row 455: t 0.5, x 300 - 195 = 105, gap 155; mean limited %.2f; suggestion %d"
      % (q_mean0, srv._round_half_away(100 - q_mean0)))
r = run(pairs=[["dome", "ha"]], references=[["ha", "ha"]], step=50)
e = r["results"][0]
print("m15 dome:", short(e, ("measured_heights", "smallest_gap", "status")), "| rows 300, 450, 500:", [x for x in e["profile"] if x["y"] in (300, 450, 500)])
print("    predicted : heights 0..500 (the arch's top, inside the segment); row 300: 600 - 500 + 50 = 150; row 450: t 0.25, x 400, gap 250; "
      "row 500: x 300, gap 350")

# 16. v0.116: the default depth 12.5 % (the user's choice after 2851 and R1); its wording; the permission rule (DECISIONS 2026-12-12)
srv._MEASURE_DEPTH_SHARE = _SHARE0
r = run(pairs=[["ha", "hb"]], references=[["ha", "ha"]], profile=False)
print("m16 default share:", _SHARE0, "| UPM 1000: depth", r["depth"], "|", r["depth_source"])
_post16 = srv._call_listener_post
srv._call_listener_post = lambda p, pl, timeout=None: dict(fake_post(p, pl, timeout), units_per_em=2048)
r2 = run(pairs=[["ha", "hb"]], references=[["ha", "ha"]], profile=False)
srv._call_listener_post = _post16
print("m16b UPM 2048: depth", r2["depth"], "| step", r2["step"])
ins = r["agent_instruction"]
print("m16c instruction: permission sentence:", "apply it with set_kerning only after the person's permission" in ins,
      "| unkerned-pairs warning:", "pairs the designer had left unkerned" in ins, "| no '54 units':", "54 units" not in ins,
      "| names 12.5 %:", "12.5 % of the em" in ins)
print("m16d description: permission sentence:", "only after the person's permission" in srv.measure_pair_spacing.__doc__,
      "| 12.5 %:", "defaults to 12.5 % of the em" in srv.measure_pair_spacing.__doc__, "| server", srv.SERVER_VERSION)

# ======================= v0.117: render_glyph_line (faked listener replies, the same fonts as above) =======================
print("\n==== v0.117 render_glyph_line ====")
import zlib as _zlib, hashlib as _hashlib
def png_pixels(png):
    """(width, height, rows of grey values) of the 8-bit grey PNG the server writes (filter 0 on every row)."""
    assert png[:8] == b"\x89PNG\r\n\x1a\n"
    w, h = int.from_bytes(png[16:20], "big"), int.from_bytes(png[20:24], "big")
    pos, idat = 8, b""
    while pos < len(png):
        n = int.from_bytes(png[pos:pos + 4], "big"); tag = png[pos + 4:pos + 8]
        if tag == b"IDAT": idat += png[pos + 8:pos + 8 + n]
        pos += 12 + n
    raw = _zlib.decompress(idat)
    return w, h, [raw[1 + y * (w + 1): (y + 1) * (w + 1)] for y in range(h)]
_get17 = srv._call_listener
def fake_get17(path):
    if path.startswith("/glyph/width?name="):
        LOG.append(("GET", path, srv._target_headers("GET", path)))
        name = srv.unquote(path.split("=", 1)[1])
        return {"open": True, "found": name in GLYPHS, "width": GLYPHS.get(name, {}).get("margins", {}).get("width")}
    return fake_get(path)
srv._call_listener = fake_get17
def rrun(**kw):
    srv._FONT_CALLS.clear(); srv._MASTER_CALLS.clear(); LOG.clear()
    try:
        return srv.render_line(**kw)
    except ToolError as e:
        return "ToolError: " + str(e)
def rshort(r):
    return {k: r[k] for k in ("lines", "picture", "glyphs", "pairs", "not_drawn", "drawn_from_unverified_reads", "what_if_not_in_line") if k in r}

# 1. two lines of rectangles and T:o; pixels by hand: scale 100 / 1350 per unit, margin 120 units; line 1 baseline at y 74.07 px,
# ha x 170..370 units -> 12.6..27.4 px, hb at 300 + 60..260 -> 35.6..50.4 px, both 0..700 high -> rows 22.2..74.1
r = rrun(glyphs=["ha", "hb", "|", "T", "o"], height=100)
w, h, px = png_pixels(r["_png"])
print("r1 summary:", rshort(r))
print("   png", w, "x", h, "| md5", _hashlib.md5(r["_png"]).hexdigest(), "| reads:", [(m, p.split("?")[0]) for m, p, _h in LOG])
print("   pixels row 50: x5", px[50][5], "(white 255) | x20", px[50][20], "(ink 0) | x30", px[50][30], "(white) | x43", px[50][43], "(ink) | x55", px[50][55], "(white)")
print("   predicted : width from the longer line, T:o 600 + 600 - 80 = 1120 units + margins 240 -> ceil(1360 / 13.5) = 101 (line 1 needs 64); height 2 x 100 = 200")
print("   pixel row 10 (above the rectangles, line 1):", px[10][20], "| row 150 (line 2, T stem at 120 + 270..330 units -> 28.9..33.3 px):", px[150][31], px[150][26])

# 2. what if: hb moves 40 units left (2.96 px): x 34 is ink now, current value given
r = rrun(glyphs=["ha", "hb"], kerning=[["ha", "hb", -40], ["x", "y", 5]], height=100)
w, h, px = png_pixels(r["_png"])
print("r2 what if:", r["pairs"], "| not in line:", r.get("what_if_not_in_line"), "| x34 row 50:", px[50][34], "(ink) | x52:", px[50][52], "(white)")

# 3. what cannot be drawn: a composite on the older route, a name with no glyph; their gaps; an empty glyph drawn as white space
r = rrun(glyphs=["ha", "comp", "nosuch", "empty", "hb"], height=100)
print("r3 not drawn:", r["not_drawn"])
print("   pairs:", [(p["left"], p["right"], p["kerning_used"], p.get("kerning_note", p.get("kerning_source"))[:40]) for p in r["pairs"]])
print("   glyphs:", r["glyphs"], "| unverified list:", r.get("drawn_from_unverified_reads"), "| width", r["picture"]["width_px"],
      "| predicted ceil((300 + 300 + 500 + 500 + 320 + 240) / 13.5) =", math.ceil((300 + 300 + 500 + 500 + 320 + 240) / 13.5))
print("   reads:", [(m, p.split("?")[0]) for m, p, _h in LOG])

# 4. text mode: characters mapped by the kerning read; '|' starts a line; a character without a glyph
r = rrun(text="To|ab", height=60)
print("r4 text:", r["lines"], [(p["line"], p["left"], p["right"], p["kerning_used"]) for p in r["pairs"]], r["picture"])
r = rrun(text="Tx", height=60)
print("r4b no glyph for x:", r.get("not_drawn"), "| pairs:", r["pairs"])

# 5. unverified read drawn and named; open contours left out; the modern route
r = rrun(glyphs=["off", "mo"], height=60)
print("r5 unverified / modern:", r["glyphs"], "| unverified list:", r.get("drawn_from_unverified_reads"), "| open contours:", r.get("open_contours_left_out"))

# 6. limits: 61 glyphs before any read; a picture wider than 2000 px after the reads
r = rrun(glyphs=["ha"] * 61)
print("r6 61 glyphs:", r[:110], "| requests:", len(LOG))
r = rrun(glyphs=["far", "far"], height=400)
print("r6b too wide:", r[:120], "| reads were made:", len(LOG) > 0)

# 7. refusals before anything is read
for kw in ({"glyphs": ["ha"], "text": "ab"}, {}, {"glyphs": ["ha"], "height": 30}, {"glyphs": ["ha"], "height": True},
           {"glyphs": ["ha"], "height": 100.0}, {"glyphs": ["|", "ha"]}, {"glyphs": ["ha", 5]}, {"glyphs": []},
           {"glyphs": ["ha"], "kerning": [["ha", "hb", 1.5]]}, {"glyphs": ["ha"], "kerning": [["ha", "hb"]]}, {"text": "a"},
           {"text": "ab|c"}, {"text": 5}):
    r = rrun(**kw)
    print("r7", kw, "->", r[:100], "| requests:", len(LOG))

# 8. one call, one font and one master
def get_switching17(path):
    srv._FONT_CALLS.append(("Font A" if not srv._FONT_CALLS else "Font B", None, 2))
    return fake_get17(path)
srv._call_listener = get_switching17
print("r8 font changed:", rrun(glyphs=["ha", "hb"])[:80])
srv._call_listener = fake_get17

# 9. the tool: text part and picture; the master reaches every read; the description
LOG.clear()
c = srv.render_glyph_line(glyphs=["ha", "hb"], height=100, master="Bold")
print("r9 content:", [type(x).__name__ for x in c], "| text type", c[0].type, "| image format", c[1].format, "| png bytes", c[1].data[:8] == b"\x89PNG\r\n\x1a\n",
      "| no _png in text:", "_png" not in c[0].text, "| font fields:", [k for k in json.loads(c[0].text) if k.startswith("font") or k.startswith("master")])
print("   headers:", sorted(set((m, p.split("?")[0], h.get("X-Glyphbridge-Target-Master")) for m, p, h in LOG)))
_sig17 = _inspect.signature(srv.render_glyph_line)
print("r9b master default None:", _sig17.parameters["master"].default is None, "| note in the description:", srv.MASTER_PARAM_NOTE in srv.render_glyph_line.__doc__,
      "| first statement _note_client:", "_note_client(ctx)" in _inspect.getsource(srv.render_glyph_line).split('"""')[2].strip().split("\n")[0],
      "| return annotation:", _sig17.return_annotation)
print("r9c instruction: drawn not rendered:", "DRAWN by Glyphbridge" in json.loads(c[0].text)["agent_instruction"],
      "| research question:", "ask the person whether the picture appeared in the chat" in json.loads(c[0].text)["agent_instruction"])
print("r9d nothing written: only GET outline, GET width and POST /kerning/pairs:", all(p.startswith(("/glyph/outline", "/glyph/width")) or p == "/kerning/pairs" for _m, p, _h in LOG))
srv._call_listener = _get17
