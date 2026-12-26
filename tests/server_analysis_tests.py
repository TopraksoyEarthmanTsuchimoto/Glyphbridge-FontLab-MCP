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
print("   predicted : gap 50 + 0 + 60 = 110 at every height, limited 110, references ha:ha 100 -> 0 + 0.25 x (100 - 110) = -2.5 -> -3 "
      "(half away from zero; Python's round gives -2), closest 110 (then 107)")
print("   target    :", e["target"], "| depth", r["depth"], r["depth_source"][:30], "| step", r["step"], "| rows", len(e["profile"]), e["profile"][:2])
print("   reads     :", [(m, p.split("?")[0]) for m, p, h in LOG])
r = run(pairs=[["ha", "hb"]])
print("m1b self-pair fallback:", r["results"][0]["target"]["source"], "| target", r["results"][0]["target"]["smallest_gap_unkerned"], "(ha:ha 100, hb:hb 120) | suggestion", r["results"][0]["suggested_kerning"])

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
      "so with -80: %.2f; suggestion 0.25 x (100 - 310) = -52.5 -> -53" % (mean_lim0, mean_lim0 - 80))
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
print("m7b fraction  :", short(r["results"][0]), "(0.25 x (100 - 110.5) = -2.625 -> -3; the exact half is m1)")
GLYPHS["far2"] = legacy("far2", rect_nodes(2500, 0, 2600, 700), 6000)     # v0.126: self-pair gap 5900
GLYPHS["deep"] = legacy("deep", rect_nodes(-300, 0, 600, 700), 300)       # v0.126: sidebearings -300 / -300, self-pair gap -600
r = run(pairs=[["ha", "hb"]], references=[["far2", "far2"]], profile=False)
print("m7c beyond the UPM:", r["results"][0]["suggested_kerning"], r["results"][0].get("suggestion_beyond_upm"),
      "(predicted 0.25 x (5900 - 110) = 1447.5 -> 1448, True)")
r = run(pairs=[["ha", "hb"]], references=[["deep", "deep"]], profile=False)
print("m7d collision :", short(r["results"][0]), "| note:", r["results"][0].get("collision_note"))
print("    predicted : 0.25 x (-600 - 110) = -177.5 -> -178, collides (110 - 178 <= 0), limit -109, closest 0 at it")
r = run(pairs=[["lp", "dot"]], references=[["deep", "deep"]], profile=False)
print("m7e reaches in:", short(r["results"][0]), "| note:", r["results"][0].get("collision_note"))
print("    predicted : 0.25 x (-600 - 0) = -150; the dot lands at 150..200 inside lp's open side, 50 from its stem: collides, note")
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
print("    predicted : smallest 50 + 40 = 90 at y 260; row 455: t 0.5, x 300 - 195 = 105, gap 155; mean limited %.2f; suggestion "
      "0.25 x (100 - 90) = 2.5 -> 3" % q_mean0)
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
      "| unkerned-pairs warning:", "pairs they had left unkerned" in ins, "| no '54 units':", "54 units" not in ins,
      "| depth does not move the suggestion:", "does not change the suggestion" in ins)
print("m16d description: permission sentence:", "only after the person's permission" in srv.measure_pair_spacing.__doc__,
      "| 12.5 %:", "defaults to 12.5 % of the em" in srv.measure_pair_spacing.__doc__,
      "| not the suggestion:", "not the suggestion" in srv.measure_pair_spacing.__doc__, "| server", srv.SERVER_VERSION)

# 17. v0.126: the suggestion rests on the smallest gaps and keeps the references' kerning
r = run(pairs=[["T", "o"]], references=[["T", "o"]], profile=False)
e = r["results"][0]
print("m17 a reference pair:", short(e, ("suggested_kerning", "change_from_current", "collides")), "| target:", e["target"])
print("    predicted : the pair is its own reference: -80 + 0.25 x (310 - 310) = -80, change 0")
r = run(pairs=[["ha", "hb"]], references=[["T", "o"], ["ha", "ha"]], profile=False)
print("m17b two references:", r["results"][0]["suggested_kerning"], "(predicted -40 + 0.25 x (205 - 110) = -16.25 -> -16)")
GLYPHS["gp"] = legacy("gp", rect_nodes(50, 0, 100, 100) + rect_nodes(50, 500, 100, 600), 150)   # ink only below 100 and above 500
GLYPHS["mid"] = legacy("mid", rect_nodes(50, 200, 100, 400), 150)                              # ink only between 200 and 400
r = run(pairs=[["gp", "mid"]], references=[["ha", "ha"]], profile=False)
e = r["results"][0]
print("m18 no common height:", e["suggested_kerning"], "|", e["suggestion_withheld"], "| smallest:", e["smallest_gap"], "| collides:", "collides" in e)
r = run(pairs=[["ha", "hb"]], references=[["gp", "mid"]], profile=False)
e = r["results"][0]
print("m18b reference without it:", e["suggested_kerning"], "|", e["suggestion_withheld"])
r = run(pairs=[["T", "o"]], references=[["ha", "ha"]], profile=False)
e = r["results"][0]
t = e["target"]
print("m19 from the reply's own fields:", srv._round_half_away(t["kerning"] + 0.25 * (t["smallest_gap_unkerned"] - (e["smallest_gap"]["gap"] - e["kerning_used"]))),
      "== suggested", e["suggested_kerning"])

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
      "| v0.162 no question to the person:", not any(w in json.loads(c[0].text)["agent_instruction"] for w in ("ask the person", "research build")),
      "| ends:", json.loads(c[0].text)["agent_instruction"][-24:])
print("r9e v0.122 picture_note: first key:", list(json.loads(c[0].text))[0], "| the note:", json.loads(c[0].text)["picture_note"] == srv._PICTURE_NOTE,
      "| not in the instruction:", "folded" not in json.loads(c[0].text)["agent_instruction"])
print("r9d nothing written: only GET outline, GET width and POST /kerning/pairs:", all(p.startswith(("/glyph/outline", "/glyph/width")) or p == "/kerning/pairs" for _m, p, _h in LOG))
srv._call_listener = _get17

# ======================= v0.119: scan_kerning_collisions (faked listener replies, the same fonts as above) =======================
print("\n==== v0.119 scan_kerning_collisions ====")
MARKS = {"pairs": [], "version": "0.246", "error": None}
def fake_get19(path):
    if path == "/version":
        return {"version": MARKS["version"]}
    if path == "/font/intended-collisions":
        LOG.append(("GET", path, srv._target_headers("GET", path)))
        return {"open": True, "error": MARKS["error"]} if MARKS["error"] else {"open": True, "pairs": [list(p) for p in MARKS["pairs"]]}
    return fake_get(path)
srv._call_listener = fake_get19
def srun(**kw):
    srv._FONT_CALLS.clear(); srv._MASTER_CALLS.clear(); LOG.clear()
    try:
        return srv.scan_collisions(**kw)
    except ToolError as e:
        return "ToolError: " + str(e)
def sflags(r):
    return [(f["rank"], f["left"] + ":" + f["right"], f["smallest_gap"]["gap"], f["overlap"], f["contact"], f["closest_distance"],
             f["collision_limit"], f["status"]) for f in r["flags"]]

# 1. rectangles: every gap by hand (sidebearings ha 50/50, hb 60/60, zz -20/-20, neg -85/-85; all 0..700 high; no kerning)
r = srun(glyphs=["ha", "hb", "zz", "neg"])
print("s1 counts:", {k: r[k] for k in ("glyph_count", "pairs_checked", "pairs_not_checked", "flags_total", "flags_unverified_total", "first_flag", "flags_shown")})
print("   flags:", sflags(r))
print("   predicted: neg:neg -170, zz:neg and neg:zz -105 (names order), zz:zz -40, ha:neg and neg:ha -35, hb:neg and neg:hb -25; 8 in all,")
print("              every one an overlap at closest 0; collision_limit floor(-gap) + 1 (no kerning): 171, 106, 106, 41, 36, 36, 26, 26")
print("   reads:", sorted(set((m, p.split("?")[0]) for m, p, h in LOG)), "| kerning pairs read:", 16)
print("   picture:", r["picture"]["flags_drawn"], r["picture"]["height_px"], "| png:", r["_png"][:8] == b"\x89PNG\r\n\x1a\n", "| no set note:", "glyph_set" not in r)
w, h, px = png_pixels(r["_png"])
print("   png", w, "x", h, "| md5", _hashlib.md5(r["_png"]).hexdigest())
mp = run(pairs=[["neg", "neg"]], references=[["ha", "ha"]], profile=False)["results"][0]
print("s1b the same measure as measure_pair_spacing: its smallest gap", mp["smallest_gap"]["gap"], "| scan", r["flags"][0]["smallest_gap"]["gap"])

# 2. touch at a gap of 0 (lp: sidebearings 0 / 0; dot: 0 / 0), and the coarse check's two filters
r = srun(glyphs=["lp", "dot"])
print("s2 touch:", sflags(r))
print("   predicted: lp:lp, lp:dot, dot:lp, dot:dot, each a touch at gap 0; collision_limit 1")
KERN[("quote", "period")] = (-100, "glyph : glyph", {})
r = srun(glyphs=["quote", "period"])
print("s2b no shared height: quote:period at -100 passes the sidebearing bound (50 + 50 - 100 = 0) but shares no band:", r["flags_total"], r["flags"])
KERN[("ha", "hb")] = (-109, "glyph : glyph", {})
r = srun(glyphs=["ha", "hb"])
print("s2c one unit short of a touch (-109):", r["flags_total"])
KERN[("ha", "hb")] = (-111, "glyph : glyph", {})
r = srun(glyphs=["ha", "hb"])
print("s2d one unit past (-111):", sflags(r), "| kerning:", r["flags"][0]["kerning"], "| predicted gap -1, limit floor(-110) + 1 = -109")
del KERN[("ha", "hb")], KERN[("quote", "period")]
r = srun(glyphs=["T", "o"])
print("s2e T and o: T:o (class kerning -80, gap 230) is not flagged; T:T touches along its bar (sidebearings 0 / 0):", sflags(r))

# 3. what cannot be checked is named, never counted as no collision
r = srun(glyphs=["ha", "comp", "empty", "nosuch"])
print("s3 not checked:", r["not_checked"], "| checked", r["pairs_checked"], "| not checked", r["pairs_not_checked"], "| flags", r["flags_total"])
r = srun(glyphs=["off", "neg"])
print("s3b unverified:", sflags(r), "| unverified total", r["flags_unverified_total"], "|", [f for f in r["flags"] if f["left"] == "off"][0]["unverified_reasons"][0][:70])
r = srun(glyphs=["mo", "neg"])
print("s3c modern route, open contour left out:", [(f["left"] + ":" + f["right"], f.get("open_contours_left_out")) for f in r["flags"]][:2])

# 4. text mode: the default set and characters without a glyph
r = srun()
print("s4 default:", r["glyph_set"], "| glyphs", r["glyph_count"], "| without glyph:", len(r["characters_without_glyph"]), "".join(r["characters_without_glyph"])[:12], "| flags", r["flags_total"])
r = srun(text="Tab")
print("s4b text:", r["glyph_set"], r["glyph_count"], r["pairs_checked"], "| without glyph:", r.get("characters_without_glyph"))
r = srun(text="T")
print("s4c one character:", r["glyph_count"], r["pairs_checked"])
print("s4d no glyph at all:", srun(text="xy")[:80].rstrip())

# 5. more than 50 flags: the first 50, the total, and more only after the person's yes
for _i in range(8):                     # eight glyphs with sidebearings -(10 + i): every one of the 64 pairs collides
    GLYPHS[f"n{_i}"] = legacy(f"n{_i}", rect_nodes(-10 - _i, 0, 310 + _i, 700), 300)
r = srun(glyphs=[f"n{_i}" for _i in range(8)])
print("s5 total", r["flags_total"], "| shown", r["flags_shown"], "| ranks", r["flags"][0]["rank"], "..", r["flags"][-1]["rank"], "| first", sflags(r)[0][:3],
      "| more:", r.get("more_flags"), "| picture", len(r["picture"]["flags_drawn"]), "flags,", r["picture"]["width_px"], "x", r["picture"]["height_px"])
print("   predicted: 64 flags, the first n7:n7 at -34, 14 after the first 50, 10 drawn within 1600 px")
r = srun(glyphs=[f"n{_i}" for _i in range(8)], first_flag=51, confirmed_more_flags=True)
print("s5a from rank 51:", r["flags_shown"], r["flags"][0]["rank"], r["flags"][-1]["rank"], "| more:", r.get("more_flags"), "| last gap", r["flags"][-1]["smallest_gap"]["gap"], "(n0:n0, -20)")
r = srun(glyphs=[f"n{_i}" for _i in range(8)], first_flag=65, confirmed_more_flags=True)
print("s5aa past the last flag:", r["flags_shown"], r["flags_total"], "| picture:", "picture" in r)
for _i in range(8):
    del GLYPHS[f"n{_i}"]
print("s5b first_flag 2 without the yes:", srun(glyphs=["ha", "neg"], first_flag=2)[:90], "| requests:", len(LOG))
r = srun(glyphs=["ha", "hb", "zz", "neg"], first_flag=6, confirmed_more_flags=True)
print("s5c from rank 6:", [(f["rank"], f["left"] + ":" + f["right"]) for f in r["flags"]], "| more:", r.get("more_flags"), "| picture:", r["picture"]["flags_drawn"])
r = srun(glyphs=["ha", "hb", "zz", "neg"], picture=False)
print("s5d picture false:", "_png" not in r and "picture" not in r, r["flags_total"])

# 6. limits and refusals before anything is read
r = srun(glyphs=[f"g{i}" for i in range(301)])
print("s6 301 glyphs:", r[:120], "| requests:", len(LOG))
r = srun(glyphs=[f"g{i}" for i in range(300)])
print("s6b 300 glyphs pass the limit (none exists here):", r["glyph_count"], r["pairs_checked"], r["pairs_not_checked"], len(r["not_checked"]["glyphs"]), r["flags_total"])
for kw in ({"glyphs": ["ha"], "text": "ab"}, {"glyphs": []}, {"glyphs": ["ha", 5]}, {"glyphs": ["ha"], "picture": "yes"}, {"text": ""},
           {"text": 5}, {"glyphs": ["ha"], "first_flag": 0}, {"glyphs": ["ha"], "first_flag": True}, {"glyphs": ["ha"], "confirmed_more_flags": 1}):
    r = srun(**kw)
    print("s6c", kw, "->", r[:100], "| requests:", len(LOG))

# 7. one call, one font and one master
def get_switching19(path):
    srv._FONT_CALLS.append(("Font A" if not srv._FONT_CALLS else "Font B", None, 2))
    return fake_get19(path)
srv._call_listener = get_switching19
print("s7 font changed:", srun(glyphs=["ha", "neg"])[:80].rstrip())
srv._call_listener = fake_get19
srv._call_listener_post = lambda p, pl, timeout=None: dict(fake_post(p, pl, timeout), master_count=2)
r = srun(glyphs=["ha", "neg"])
print("s7b two masters named in the instruction:", "This font has 2 masters: this scan read one" in r["agent_instruction"])
srv._call_listener_post = fake_post

# 8. the tool: text part and picture, or text alone; the master reaches every read; the description and the instruction
LOG.clear()
c = srv.scan_kerning_collisions(glyphs=["ha", "neg"], master="Bold")
print("s8 content:", [type(x).__name__ for x in c], "| image format", c[1].format, "| no _png in text:", "_png" not in c[0].text,
      "| font fields:", [k for k in json.loads(c[0].text) if k.startswith("font") or k.startswith("master")])
print("   headers:", sorted(set((m, p.split("?")[0], h.get("X-Glyphbridge-Target-Master")) for m, p, h in LOG)))
c = srv.scan_kerning_collisions(glyphs=["ha", "hb"])
print("s8b no flag, no picture:", [type(x).__name__ for x in c], json.loads(c[0].text)["flags_total"], "| picture_note:", "picture_note" in json.loads(c[0].text))
c = srv.scan_kerning_collisions(glyphs=["ha", "neg"])
print("s8g v0.122 picture_note: first key:", list(json.loads(c[0].text))[0], "| not in the instruction:", "folded" not in json.loads(c[0].text)["agent_instruction"])
c = srv.scan_kerning_collisions(glyphs=["ha", "neg"], picture=False)
print("s8h picture false: content", [type(x).__name__ for x in c], "| picture_note:", "picture_note" in json.loads(c[0].text))
_sig19 = _inspect.signature(srv.scan_kerning_collisions)
print("s8c master default None:", _sig19.parameters["master"].default is None, "| note in the description:", srv.MASTER_PARAM_NOTE in srv.scan_kerning_collisions.__doc__,
      "| first statement _note_client:", "_note_client(ctx)" in _inspect.getsource(srv.scan_kerning_collisions).split('"""')[2].strip().split("\n")[0],
      "| return annotation:", _sig19.return_annotation)
_ins19 = srv._SCAN_INSTRUCTION
print("s8d instruction: computed:", "COMPUTED by Glyphbridge" in _ins19, "| ask before more:", "never set that flag on your own" in _ins19,
      "| intent:", "can be the designer's intent" in _ins19, "| marks named (0.120):", "intended.left_out counts the pairs the person marked" in _ins19,
      "| not checked is not no collision:", "which is not the same as no collision" in _ins19)
print("s8e nothing written: only GET outline, GET marks and POST /kerning/pairs:", all(p.startswith("/glyph/outline") or p in ("/kerning/pairs", "/font/intended-collisions") and _m != "POST" or p == "/kerning/pairs" for _m, p, _h in LOG),
      "| server", srv.SERVER_VERSION)

# ======================= v0.120: likelihood, languages, intended marks, mark_intended_collisions =======================
print("\n==== v0.120 likelihood and intended marks ====")
_CH0 = dict(CHARS)
CHARS.update({"e": "neg", "q": "zz", "t": "ha", "x": "hb"})
for _k in ("T", "o", "a", "b"):
    CHARS.pop(_k, None)
_tab = srv._scan_pair_tables()
print("s9 tables:", sorted(_tab), {l: _tab[l]["total"] for l in _tab}, "| file:", srv._SCAN_PAIRS_FILE)
r = srun(glyphs=["ha", "hb", "zz", "neg"], languages=["en"])
print("s9a order, English named:", [(f["rank"], f["left"] + ":" + f["right"], f["smallest_gap"]["gap"], f.get("common_in"),
                                     (f.get("likelihood_per_10000") or {}).get("en")) for f in r["flags"]])
print("   expected from the table: the common pairs e:e, e:q, t:e, e:t, x:e, e:x first, each group by depth; then q:e and q:q (unseen in English)")
print("   languages:", r["languages"], "| common total:", r["flags_common_total"], "| picture order:", r["picture"]["flags_drawn"])
r = srun(glyphs=["ha", "hb", "zz", "neg"])
print("s9b default, few characters in the font:", r["languages"], "| first:", r["flags"][0]["left"] + ":" + r["flags"][0]["right"])
for _c in "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz" + "ìòğşı":
    CHARS.setdefault(_c, "far")
r = srun(glyphs=["ha", "hb", "zz", "neg"])
print("s9c default, A-Z a-z, ì ò and ğ ş ı present:", r["languages"]["used"], r["languages"]["chosen_by"], "| without table:", r["languages"]["covered_without_table"])
r = srun(glyphs=["ha", "hb", "zz", "neg"], languages=["de"])
print("s9d German named:", [(f["left"] + ":" + f["right"], f.get("common_in")) for f in r["flags"]][:4])
CHARS.update({"E": "neg", "Q": "zz"})
CHARS.pop("e"); CHARS.pop("q")
r = srun(glyphs=["zz", "neg"], languages=["en"])
print("s9e two capitals count as text in capitals:", [(f["left"] + ":" + f["right"], f.get("likelihood_counted_as"), f["likelihood_per_10000"]["en"], f["common_in"]) for f in r["flags"]])
for _c in ("ìòğşı",): pass
_tab_saved = srv._SCAN_PAIRS.pop("data")
_f0 = srv._SCAN_PAIRS_FILE; srv._SCAN_PAIRS_FILE = "no_such_file.json"
r = srun(glyphs=["zz", "neg"])
print("s9f no tables:", r["languages"].get("note"), "| likelihood:", r["flags"][0]["likelihood_per_10000"])
srv._SCAN_PAIRS_FILE = _f0; srv._SCAN_PAIRS["data"] = _tab_saved
for kw in ({"glyphs": ["ha"], "languages": ["xx"]}, {"glyphs": ["ha"], "languages": []}, {"glyphs": ["ha"], "languages": "en"}):
    r = srun(**kw)
    print("s9g", kw, "->", r[:90], "| requests:", len(LOG))
CHARS.clear(); CHARS.update(_CH0)
# marks
MARKS["pairs"] = [("neg", "neg"), ("zz", "neg")]
r = srun(glyphs=["ha", "hb", "zz", "neg"])
print("s10 marked pairs left out:", r["intended"], "| total", r["flags_total"], "| first", r["flags"][0]["left"] + ":" + r["flags"][0]["right"])
print("s10c v0.165 the word on masters, one master:", "marks_cover" in r["intended"], "marks cover every master" in r["agent_instruction"])
MARKS["pairs"] = [("lp", "dot"), ("neg", "neg"), ("ha", "hb"), ("nosuch", "neg")]
r = srun(glyphs=["ha", "hb", "lp", "dot", "neg"])
print("s10d a touch is overlap 0 and last; a marked pair that does not collide, or is not in the set, is not listed:", r["intended"])
KERN[("neg", "neg")] = (-30, "glyph : glyph", {}); r = srun(glyphs=["zz", "neg"]); print("s10e the kerning counts:", r["intended"]["pairs"]); del KERN[("neg", "neg")]
_rk = srv.read_kerning; srv.read_kerning = lambda *a, **k: dict(_rk(*a, **k), master="Bold", master_count=2)
r = srun(glyphs=["ha", "neg"]); print("s10f two masters:", r["intended"], "| told:", "left out on this master too" in r["agent_instruction"])
MARKS["pairs"] = [("ha", "hb")]; r = srun(glyphs=["ha", "neg"]); print("s10g two masters, no marked pair collides:", r["intended"], "| told:", "left out on this master too" in r["agent_instruction"], "| total", r["flags_total"])
srv.read_kerning = _rk
_m165 = srv._SCAN_MAX_FLAGS; srv._SCAN_MAX_FLAGS = 2
MARKS["pairs"] = [("neg", "neg"), ("zz", "neg"), ("neg", "zz")]; r = srun(glyphs=["zz", "neg"]); print("s10h more than fit:", r["intended"])
MARKS["pairs"] = MARKS["pairs"][:2]; r = srun(glyphs=["zz", "neg"]); print("s10h2 as many as fit:", r["intended"]); srv._SCAN_MAX_FLAGS = _m165
print("s10i texts: overlap told:", "how deep the deepest is" in srv._SCAN_INSTRUCTION, "| the marking tool:", "out on every master" in srv._INTENDED_INSTRUCTION,
      "| descriptions:", "the marks cover all of them" in srv.scan_kerning_collisions.__doc__, "the scan leaves the pair out on each" in srv.mark_intended_collisions.__doc__,
      "| under 4096:", len(srv.scan_kerning_collisions.__doc__) < 4096, len(srv.mark_intended_collisions.__doc__) < 4096)
MARKS["pairs"] = []; MARKS["version"] = "0.245"
r = srun(glyphs=["ha", "neg"])
print("s10a an older listener:", r["intended"], "| total", r["flags_total"])
MARKS["version"] = "0.246"; MARKS["error"] = "this font has 2 masters; intended collisions were not yet run on a font with several masters"
r = srun(glyphs=["ha", "neg"])
print("s10b a refusal from the listener:", r["intended"])
MARKS["error"] = None
# the marking tool
POSTS19 = []
def fake_post19(path, payload, timeout=None):
    if path == "/font/intended-collisions":
        POSTS19.append(payload)
        mode = MARKS.get("post", "ok")
        if mode == "multi": return {"open": True, "changed": False, "multi_master_refused": True, "error": "this font has 2 masters"}
        if mode == "unknown": return {"open": True, "changed": "unknown", "error": "assigning packageLib raised RuntimeError: boom"}
        if mode == "same": return {"open": True, "action": "add", "added": [], "already_marked": payload["pairs"], "changed": False, "count": 1, "note": "nothing to change, so nothing was written"}
        if mode == "closed": return {"open": False}
        return {"open": True, "action": "remove" if payload["remove"] else "add", ("removed" if payload["remove"] else "added"): payload["pairs"],
                "changed": True, "verified": MARKS.get("verified", True), "count": 2, "side_effect_detected": False,
                "fontlab_changed_mark": {"called": True, "via_glyph": payload["pairs"][0][0]}}
    return fake_post(path, payload, timeout)
srv._call_listener_post = fake_post19
def mrun(*a, **kw):
    try:
        return srv.mark_intended(*a, **kw)
    except ToolError as e:
        return "ToolError: " + str(e)
_c0 = dict(srv._CHANGES)
r = mrun([["Q", "J"], ["Q", "j"]])
print("s11 mark two pairs:", {k: r[k] for k in r if k != "agent_instruction"}, "| posted:", POSTS19[-1], "| counted:", srv._CHANGES["package"] - _c0["package"])
print("   instruction: only after the person said so:", "only after the person said" in r["agent_instruction"], "| save not tested:", "has NOT been tested" in r["agent_instruction"])
r = mrun([["Q", "J"]], remove=True)
print("s11a unmark:", r.get("action"), r.get("removed"), "| posted remove:", POSTS19[-1]["remove"])
MARKS["post"] = "same"; _c1 = srv._CHANGES["package"]
r = mrun([["Q", "J"]])
print("s11b already marked: nothing written, not counted:", r.get("already_marked"), r.get("font_modified"), srv._CHANGES["package"] - _c1)
MARKS["post"] = "multi"; print("s11c several masters:", mrun([["Q", "J"]])[:90])
MARKS["post"] = "unknown"; _u = srv._CHANGES["package_unsure"]; print("s11d outcome unknown:", mrun([["Q", "J"]])[:90], "| counted unsure:", srv._CHANGES["package_unsure"] - _u)
MARKS["post"] = "closed"; print("s11e no font:", mrun([["Q", "J"]])[:60])
MARKS["post"] = "ok"; MARKS["verified"] = False; print("s11f read-back differs:", mrun([["Q", "J"]]).get("warning", "")[:60]); MARKS["verified"] = True
_n = len(POSTS19)
for a, kw in ((([],), {}), (([["Q"]],), {}), (([["Q", 5]],), {}), (([["Q", "J"]],), {"remove": "yes"}), (([["Q", "J"]] * 201,), {})):
    print("s11g", a[0][:2] if a[0] else a[0], kw, "->", mrun(*a, **kw)[:80])
print("   nothing posted by a refusal:", len(POSTS19) == _n)
_rq = []; _rq0 = srv._require_listener
def _rq_refuse(minimum, feature):
    _rq.append((minimum, feature)); raise ToolError(f"{feature} needs listener v0.246 or newer (test)")
srv._require_listener = _rq_refuse
print("s11h the version gate:", mrun([["Q", "J"]])[:70], "| asked for:", _rq, "| posted:", len(POSTS19) != _n)
srv._require_listener = _rq0
srv._call_listener_post = fake_post
_sig20 = _inspect.signature(srv.mark_intended_collisions)
print("s12 tool: params", list(_sig20.parameters), "| no master:", "master" not in _sig20.parameters, "| only after the person:",
      "only after the person said its clash is intended" in " ".join(srv.mark_intended_collisions.__doc__.split()), "| never saves:", "never saves" in srv.mark_intended_collisions.__doc__,
      "| scan takes languages:", "languages" in _inspect.signature(srv.scan_kerning_collisions).parameters, "| server", srv.SERVER_VERSION)

# ======================= v0.172: render_glyph_shape (faked listener replies, the same fonts as above) =======================
print("\n==== v0.172 render_glyph_shape ====")
def rgb(png):
    """(width, height, at(x, y) -> (r, g, b)) of the RGB PNG the tool writes (filter 0 on every row)."""
    w, h = int.from_bytes(png[16:20], "big"), int.from_bytes(png[20:24], "big")
    assert png[24:26] == b"\x08\x02"
    pos, idat = 8, b""
    while pos < len(png):
        n = int.from_bytes(png[pos:pos + 4], "big")
        if png[pos + 4:pos + 8] == b"IDAT": idat += png[pos + 8:pos + 8 + n]
        pos += 12 + n
    raw = _zlib.decompress(idat)
    return w, h, lambda x, y: tuple(raw[y * (w * 3 + 1) + 1 + x * 3 + k] for k in range(3))
_get72, _FC72 = srv._call_listener, {"x_height": 500, "cap_height": 700, "metrics_master": "Regular"}
def fake_get72(path):
    if path == "/font/current":
        LOG.append(("GET", path, srv._target_headers("GET", path)))
        return dict({"open": True}, **_FC72)
    if path.startswith("/glyph/outline"): srv._MASTER_CALLS.append({"master": "Regular", "count": 2, "aligned": [], "created": []})
    return fake_get17(path)
srv._call_listener = fake_get72
def g72(tag, *a, keep=None, **k):
    LOG.clear()
    try: r = srv.render_shape(*a, **k)
    except ToolError as e: print(tag, "-> ToolError:", str(e)[:230], "| requests:", len(LOG), "| master left over:", srv._TARGET["name"]); return None
    print(tag, "->", {k: v for k, v in r.items() if k not in ("_png", "legend", "agent_instruction") and (keep is None or k in keep)})
    print("     asked:", [(p.split("&")[0], h.get("X-Glyphbridge-Target-Master")) for _m, p, h in LOG], "| legend:", list(r["legend"]))
    return r
# ha: a rectangle x 50..250, y 0..700, advance 300. Height 768 - 68 = 700 pixels for 700 units: 1 pixel a unit; x0 = 0, so x px = 34 + x, y px = 734 - y
r = g72("g1 a rectangle", "ha", height=768); w, h, at = rgb(r["_png"])
print("   size", w, h, "(predicted 300 + 68 = 368 x 768) | inside", at(184, 380), "(fill 222 222 226) | outside", at(360, 100), "(white) | on the left edge", at(84, 500), "(dark) | x-height", at(20, 234), "(metric, y 734 - 500) | the advance", at(334, 60), "(side blue)")
print("   corners: node (50, 0)", at(84, 734), "node (250, 700)", at(284, 34), "(both corner blue)")
print("   the figures near node 0.0:", sum(1 for x in range(91, 113) for y in range(715, 727) if at(x, y) == (0, 0, 0)), "black pixels (two 0 of 12 and a point of 1, each 2 x 2: predicted 25 x 4 = 100)")
r = g72("g2 without nodes", "ha", height=768, nodes=False); w, h, at = rgb(r["_png"]); print("   node (50, 0):", at(84, 734) != (20, 90, 200), "| fill still:", at(184, 380))
r = g72("g3 another glyph over it", "ha", with_glyph="hb", height=768); w, h, at = rgb(r["_png"])
print("   hb's right edge at x 260 ->", at(294, 400), "(red) | hb adds no fill at x 257:", at(291, 420), "(white)")
r = g72("g4 another master over it", "ha", with_master="Bold", height=768)
print("   the first keeps its own master:", r["master"], "| the overlay:", r["laid_over_in_red"]["master"], "| target cleared:", srv._TARGET["name"], srv._TARGET["value"])
g72("g5 the named master is not the current one", "ha", master="Bold", keep=("master", "current_master", "heights_note", "status"))
g72("g5b a named master and another glyph: both on it", "ha", master="Bold", with_glyph="hb", keep=("master", "laid_over_in_red"))
_FC72.update(metrics_master=None); g72("g5c whose heights they are is not known", "ha", keep=("heights_note",))
_FC72.update(metrics_master="Regular", x_height=None); g72("g5d no x-height", "ha", keep=("heights_note",)); _FC72.update(x_height=500)
for tag, a, k in (("over itself", ("ha",), {"with_glyph": "ha"}), ("over itself, master named twice", ("ha",), {"master": "Bold", "with_master": "Bold"}), ("over itself, known after the reads", ("ha",), {"with_master": "Regular"}),
                  ("no name", (" ",), {}), ("name 5", (5,), {}), ("height 299", ("ha",), {"height": 299}), ("height true", ("ha",), {"height": True}), ("nodes 1", ("ha",), {"nodes": 1}),
                  ("with_glyph empty", ("ha",), {"with_glyph": ""}), ("master empty", ("ha",), {"with_master": " "}), ("a composite on the older route", ("comp",), {}), ("empty", ("empty",), {}), ("no such glyph", ("nosuch",), {}),
                  ("the overlay is not there", ("ha",), {"with_glyph": "nosuch", "with_master": "Bold"})):
    g72("g6 " + tag, *a, **k)
GLYPHS["line"] = modern("line", [(False, [(0, 400, "On"), (0, 0, "On"), (300, 0, "On"), (300, 400, "On")])], 400)   # a U: a fill would show between its sides
r = g72("g7 only an open contour", "line", height=768, keep=("open_contours", "contours", "status")); w, h, at = rgb(r["_png"]); s72 = r["picture"]["pixels_per_unit"]
print("   its inside is white:", at(34 + int(150 * s72), 34 + int(500 * s72)), "| the line at (300, 200):", at(34 + round(300 * s72), 34 + round(500 * s72)))
r = g72("g8 quadratic, older view", "qo", keep=("status", "nodes")); w, h, at = rgb(r["_png"])
r = g72("g8b quadratic, modern route", "mqo", keep=("status", "nodes")); print("   same picture as the older view gives, nodes left out (the two stand-ins differ in smooth):", srv.render_shape("mqo", nodes=False)["_png"] == srv.render_shape("qo", nodes=False)["_png"])
r = g72("g9 unverified", "off", keep=("status", "status_reason"))
GLYPHS["many"] = legacy("many", [(i, (i % 2) * 5, "Move" if i == 0 else "On", False) for i in range(601)] + [(600, 300, "On", False), (0, 300, "On", False)], 700)
g72("g10 603 nodes", "many", keep=("nodes", "nodes_note", "numbers_left_out"))
GLYPHS["tight"] = legacy("tight", [(i, 0, "Move" if i == 0 else "On", False) for i in range(60)] + [(59, 700, "On", False), (0, 700, "On", False)], 700)
r = g72("g10b numbers without room", "tight", keep=("nodes",)); print("   left out:", r["numbers_left_out"]["count"], r["numbers_left_out"]["first"][:3], "| all counted:", 0 < r["numbers_left_out"]["count"] < 62)
def get72b(path):
    srv._FONT_CALLS.append(("Font A" if len(LOG) < 2 else "Font B", None, 2)); return fake_get72(path)
srv._call_listener = get72b; g72("g11 the font changed between the reads", "ha", with_glyph="hb")
def get72c(path):
    r = fake_get72(path)
    if path.startswith("/glyph/outline") and len(LOG) > 1: srv._MASTER_CALLS[-1]["master"] = "Bold"
    return r
srv._call_listener = get72c; g72("g11b FontLab's master changed between them", "ha", with_glyph="hb"); srv._call_listener = fake_get72
_sh = srv._shape_contours({"component_count": 1}, {"source": "modern layer", "contours": [dict(index=i, closed=True, node_list=[{"x": x, "y": y, "kind": "On"} for x, y in ((0, 0), (9, 0), (9, 9))]) for i in range(3)],
                          "elements": [{"contours": 2, "is_component": True, "component_glyph": "acute"}, {"contours": 1, "is_component": False}]})
print("g12 whose contours:", [c["from"] for c in _sh])
c = srv.render_glyph_shape("ha"); t72 = json.loads(c[0].text)
print("g13 the tool:", [type(x).__name__ for x in c], "| first key:", list(t72)[0], "| nothing private left:", [k for k in t72 if k.startswith("_")], "| description under 4096:", len(srv.render_glyph_shape.__doc__) < 4096, "| placeholder left:", "MASTER_PARAM" in srv.render_glyph_shape.__doc__)
# v0.174: align. ha: ink 50..250; hb: ink 60..260, advance 320; hc (below): left edge a curve whose control points reach x = 0, ink 25..225
GLYPHS["hc"] = modern("hc", [(True, [(100, 0, "On"), (225, 0, "On"), (225, 700, "On"), (100, 700, "On"), (0, 467, "Curve"), (0, 233, "Curve")])], 280)
r = g72("g14 left edges", "ha", with_glyph="hb", align="left", height=768, keep=("laid_over_in_red",)); w, h, at = rgb(r["_png"])
print("   size", w, "(predicted x -10..310: 320 + 68 = 388) | on the shared left edge x 50:", at(94, 400), "(red) | the old place, x 60:", at(104, 400), "(fill) | hb's own x = 0 at -10:", at(34, 60), "(red) | x = 0:", at(44, 60), "(blue) | hb's advance at 310:", at(354, 60), "(red)")
print("   legend:", r["legend"]["red"])
r = g72("g14b centers, a curved left edge", "ha", with_glyph="hc", align="center", height=768, keep=("laid_over_in_red",))
print("   predicted 150 - 125 = 25:", r["laid_over_in_red"]["moved_x"], "| left edge, predicted 50 - 25 = 25:", srv.render_shape("ha", with_glyph="hc", align="left")["laid_over_in_red"]["moved_x"])
r = g72("g14c nothing to move", "ha", with_glyph="line", align="center", height=768, keep=("laid_over_in_red",)); print("   an open contour alone counts, predicted 150 - 150 = 0")
GLYPHS["hd"] = modern("hd", [(True, [(80, 0, "On"), (380, 0, "On"), (380, 700, "On"), (80, 700, "On")]), (False, [(-90, 0, "On"), (-90, 50, "On")])], 400)
for al in ("left", "center"): print("g14d", al, "a stray open contour does not count, predicted -30 / -80:", srv.render_shape("ha", with_glyph="hd", align=al)["laid_over_in_red"]["moved_x"])
r = g72("g14e another master of the other glyph", "ha", with_glyph="hb", with_master="Bold", align="left", keep=("master", "laid_over_in_red"))
r = g72("g14f x = 0 stays the default", "ha", with_glyph="hb", height=768, keep=("laid_over_in_red",)); print("   legend:", r["legend"]["red"])
for tag, a, k in (("align alone", ("ha",), {"align": "left"}), ("two masters", ("ha",), {"with_master": "Bold", "align": "left"}), ("the same glyph on another master", ("ha",), {"with_glyph": "ha", "with_master": "Bold", "align": "center"}),
                  ("align right", ("ha",), {"with_glyph": "hb", "align": "right"}), ("align empty", ("ha",), {"with_glyph": "hb", "align": ""}), ("align a list", ("ha",), {"with_glyph": "hb", "align": ["left"]})):
    g72("g15 " + tag, *a, **k)
c = srv.render_glyph_shape("ha", with_glyph="hb", align="left"); print("g16 the tool passes align on:", json.loads(c[0].text)["laid_over_in_red"].get("moved_x"), "| description under 4096:", len(srv.render_glyph_shape.__doc__) < 4096)
srv._call_listener = _get72
# ======================= v0.185: preview_edit's picture (faked listener reply; pixels read back) =======================
print("\n==== v0.185 preview_edit: the picture ====")
_k85 = lambda *pts: {"closed": True, "nodes": [{"x": x, "y": y, "kind": "On", "smooth": False} for x, y in pts]}
_keep85 = srv._call_listener_post, srv._require_listener
srv._call_listener_post = lambda p, b, **k: {"open": True, "plan_only": True, "before": [_k85((0, 0), (90, 0), (90, 90))], "planned": [_k85((0, 0), (99, 0), (90, 90))], "width_before": 100.0, "width_after": 100.0}; srv._require_listener = lambda *a: None
c = srv.preview_edit("move_nodes", {"name": "x", "moves": [{"contour": 0, "node": 1, "from": {"x": 90, "y": 0}, "to": {"x": 99, "y": 0}}]}); t85 = json.loads(c[0].text); srv._call_listener_post, srv._require_listener = _keep85
print("g16b the tool:", [type(x).__name__ for x in c], "| first keys:", list(t85)[:5], "| private left:", [k for k in t85 if k.startswith("_")], "| says nothing changed:", t85["agent_instruction"][:27])
def g85(before, planned, w0=300.0, w1=300.0, tool="move_nodes", height=768, nodes=False):
    keep = srv._call_listener_post, srv._require_listener
    srv._call_listener_post = lambda p, b, **k: {"open": True, "plan_only": True, "before": before, "planned": planned, "width_before": w0, "width_after": w1}; srv._require_listener = lambda *a: None
    try: return srv.read_edit_preview(tool, {"name": "x", "moves": [{"contour": 0, "node": 0, "from": {"x": 0, "y": 0}, "to": {"x": 1, "y": 0}}]}, height, nodes)
    finally: srv._call_listener_post, srv._require_listener = keep
# before: x 50..250, y 0..700; planned: the right side at 200. 1 pixel a unit: x px = 34 + x, y px = 734 - y
r = g85([_k85((50, 0), (250, 0), (250, 700), (50, 700))], [_k85((50, 0), (200, 0), (200, 700), (50, 700))]); w, h, at = rgb(r["_png"])
print("g17 size", w, h, "(predicted 368 x 768) | inside the plan", at(134, 380), "(fill) | what goes", at(260, 380), "(white) | the old right side, x 250:", at(284, 380), "(red) | the planned one, x 200:", at(234, 380), "(dark) | the shared left side:", at(84, 380), "(dark, not red) | the advance, x 300:", at(334, 60), "(blue)")
r = g85([_k85((50, 0), (250, 0), (250, 700), (50, 700))], [_k85((50, 0), (200, 0), (200, 700), (50, 700))], 300.0, 270.0); w, h, at = rgb(r["_png"]); print("g17b another width: 300 now", at(334, 60), "(red) | 270 planned", at(304, 60), "(blue)")
_arc85 = {"closed": True, "nodes": [{"x": x, "y": y, "kind": k, "smooth": False} for x, y, k in ((0, 0, "On"), (600, 0, "On"), (600, 933, "Curve"), (0, 933, "Curve"))]}
r = g85([_arc85], [_arc85]); w, h, at = rgb(r["_png"])      # one long curve, its top at 0.75 * 933 = 700
_pt85 = lambda t: srv._mp_point(("C", (600.0, 0.0), (600.0, 933.0), (0.0, 933.0), (0.0, 0.0)), t); _sc85 = r["picture"]["pixels_per_unit"]
print("g17f a long curve keeps to its shape: dark at every 1/97 of it:", all(min(sum(at(min(max(int(34 + x * _sc85) + i, 0), w - 1), min(max(int(h - 34 - y * _sc85) + j, 0), h - 1))) for i in (-1, 0, 1) for j in (-1, 0, 1)) < 330 for k in range(98) for x, y in [_pt85(k / 97)]))
r = g85([_k85((50, 0), (250, 0), (250, 700), (50, 700))], []); w, h, at = rgb(r["_png"]); print("g17c everything goes: inside", at(134, 380), "(white) | the old side", at(284, 380), "(red) |", r["shape_note"])
r = g85([_k85((50, 0), (250, 0), (250, 700), (50, 700)), _k85((100, 100), (100, 600), (200, 600), (200, 100))], [_k85((50, 0), (250, 0), (250, 700), (50, 700))]); w, h, at = rgb(r["_png"]); print("g17d a counter goes: filled now", at(184, 380), "(fill) | its old edge, x 100:", at(134, 380), "(red) | the outer edge:", at(84, 380), "(dark)")
r = g85([_k85((50, 0), (250, 0), (250, 700), (50, 700))], [_k85((50, 0), (250, 0), (250, 700), (50, 700))], nodes=True); w, h, at = rgb(r["_png"]); print("g17e the same shape:", r.get("shape_note"), "| a node:", at(84, 734), "(corner blue) | any red:", any(at(x, y)[0] > 180 and at(x, y)[1] < 90 for x in range(0, w, 3) for y in range(0, h, 7)))

# ======================= v0.193: find_forgotten_kerning (faked listener replies; every glyph a rectangle, so the sides are known) =======================
print("\n==== v0.193 find_forgotten_kerning ====")
_KEEP43 = (dict(GLYPHS), dict(KERN), srv._call_listener, srv._call_listener_post)
def box43(n, lsb, rsb, top=500, bottom=0, wide=200): return legacy(n, rect_nodes(lsb, bottom, lsb + wide, top), lsb + wide + rsb)
def set43(kern=None, more=None, codes=None, **k):
    """T and V: right sides 50 and 52; o d c n: left sides 40 42 47 90, right sides 40 60 100 90. Sides of like height differ by exactly these units."""
    GLYPHS.clear(); KERN.clear(); LOG.clear(); W43.clear(); W43.update(dict(master_count=1, cut=False, upm=1000), **k)
    for n, l, r, t in (("T", 50, 50, 700), ("V", 90, 52, 700), ("H", 90, 90, 700), ("o", 40, 40, 500), ("d", 42, 60, 500), ("c", 47, 100, 500), ("n", 90, 90, 500)): GLYPHS[n] = box43(n, l, r, t)
    GLYPHS.update(more or {}); W43["codes"] = dict({n: [ord(n)] for n in "TVHodcn"}, **(codes or {}))
    for p, v in (kern if kern is not None else {("T", "o"): -40}).items(): KERN[p] = v if isinstance(v, tuple) else (v, "glyph : glyph", {})
W43 = {}
def get43(path):
    if path.startswith("/glyph/table"):
        LOG.append(("GET", path, srv._target_headers("GET", path))); at, names = int(path.split("start=")[1].split("&")[0]), list(GLYPHS)
        return {"open": True, "glyph_count": len(names), "start": at, "next_start": None, "columns": list(srv._TABLE_COLUMNS), "rows": [[n, W43["codes"].get(n, []), 300, "outline", 1, 0, [], False, None] for n in names[at:]]}
    if W43.get("switch"): srv._FONT_CALLS.append(("Font A" if not srv._FONT_CALLS else "Font B", None, 2))
    return fake_get(path)
def post43(path, payload, timeout=None):
    W43["asked"] = W43.get("asked", 0) + len(payload["pairs"]); return dict(fake_post(path, payload, timeout), master_count=W43["master_count"], units_per_em=W43["upm"])
srv._call_listener, srv._call_listener_post = get43, post43
def fk(tag, show=("pairs",), **kw):
    srv._FONT_CALLS.clear(); srv._MASTER_CALLS.clear(); LOG.clear()
    try: r = srv.forgotten_kerning(**kw)
    except ToolError as e: print(tag, "-> refused:", str(e)[:150], "| requests", len(LOG)); return None
    short = lambda p: (p["rank"], p["left"] + ":" + p["right"], p["suggested"], [(q["pair"], q["kerning"], q.get("left_group"), q.get("right_group")) for q in p["look_alikes"]]) + tuple(k for k in ("would_collide", "status") if k in p)
    print(tag, "->", {k: [short(p) for p in r[k]] if k == "pairs" else r[k] for k in show if k in r}); return r
_ALL43 = dict(glyphs=["T", "V", "o", "d", "c", "n"], picture=False)
set43(); r = fk("f1 T:o alone is kerned", ("pairs_total", "pairs", "accented", "glyph_count"), **_ALL43); print("   by hand: T:d (sides 2 apart), V:o (2), V:d (4), T:c (7), V:c (9); not T:n (50); all -40, in the order of the list")
set43({("T", "o"): -40, ("V", "o"): -60}); fk("f2 largest first, the middle of two", **_ALL43); set43({("T", "o"): -40, ("V", "o"): 30}); fk("f2b one closer, one wider: they do not agree", **_ALL43); set43({("T", "o"): 40}); fk("f2c a positive value", **_ALL43)
_cl = lambda v, l="T_l", rr="o_r": (v, "class : class", {"left_class": l, "right_class": rr})
set43({("T", "o"): _cl(-40), ("V", "o"): _cl(-40), ("T", "d"): -90}); fk("f3 pairs of one group entry count once", **_ALL43); set43({("T", "o"): (-40, "glyph : class", {"right_class": "o_r"}), ("V", "o"): (-44, "class : glyph", {"left_class": "V_l"})}); fk("f3b the groups are named", **_ALL43)
set43({("T", "o"): -40, ("T", "d"): (0, "glyph : glyph", {}), ("V", "n"): (0, "glyph : glyph", {})}); fk("f4 an entry of 0 is a choice, counted when it would be listed", ("pairs", "set_to_zero"), **_ALL43)
set43({("T", "o"): -93}); fk("f5 gaps of 92 97 92 94 99 closed by 93: T:d and V:o marked", **_ALL43); set43({("T", "o"): -0.4}); fk("f5b rounds to 0: not listed", **_ALL43); set43({}); fk("f5c nothing kerned", ("pairs", "nothing_to_learn_from"), **_ALL43)
_six = {f"k{i}": box43(f"k{i}", 40, 40 + 30 * i) for i in range(6)}; set43({("T", f"k{i}"): -10 * i - 10 for i in range(6)}, more=_six); fk("f6 five nearest of six count", glyphs=["T", "d"] + list(_six), picture=False)
_ten = {f"k{i}": box43(f"k{i}", 40, 40 + 30 * i) for i in range(10)}; set43({("T", "k9"): -50}, more=_ten); r = fk("f6b only the 8 nearest sides are looked at", glyphs=["T"] + list(_ten), picture=False)
set43(more={"d": box43("d", 42, 60, 700)}); fk("f7 ink where the other has none: 250 deep, cut", **_ALL43); set43(upm=2000); fk("f7b in an em of 2000 the same units differ half as much: T:n (25) still not", **_ALL43)
# accented letters
set43({("T", "far1"): -40}, {"far1": box43("far1", 260, 40), "far2": box43("far2", 400, 40)}); fk("f7c deeper than a quarter of the em counts as a quarter", glyphs=["T", "far1", "far2"], picture=False)
_AC = {"oacute": box43("oacute", 40, 40, 700), "ograve": box43("ograve", 40, 40, 700), "ohorn": box43("ohorn", 40, 0), "Tcaron": box43("Tcaron", 50, 50, 900), "ocircumflexacute": box43("ocircumflexacute", 40, 40, 800)}
_CD = {"oacute": [0xF3], "ograve": [0xF2], "ohorn": [0x1A1], "Tcaron": [0x164], "ocircumflexacute": [0x1ED1]}
_K8 = {("T", "o"): _cl(-40), ("V", "o"): _cl(-70, "V_l"), ("o", "T"): -20, ("T", "n"): -30}; _S8 = ("accented_total", "accented", "accented_letters", "set_to_zero", "collision_not_checked", "not_checked", "more_flags")
set43(_K8, _AC, _CD); r = fk("f8 accented letters", _S8, glyphs=["T", "V", "o", "n"], picture=False); print("   pairs:", [p["left"] + ":" + p["right"] for p in r["pairs"]], "| pairs read", W43["asked"], "= 4 x 4 + 4 letters x 4 x 2; the letter with a horn is not compared")
set43(_K8 | {("T", "oacute"): -40, ("V", "oacute"): (0, "glyph : glyph", {}), ("V", "ograve"): -70}, _AC, _CD); fk("f8b one kerned, one set to 0, one half done", _S8, glyphs=["T", "V", "o", "n"], picture=False)
set43({("T", "o"): -40, ("T", "ograve"): -40}, _AC, _CD); fk("f8b2 one wholly kerned, the others not at all", _S8[:1] + _S8[2:3], glyphs=["T", "o"], picture=False); set43({("T", "o"): -100}, dict(_AC, Tcaron=box43("Tcaron", 200, 50, 900), oacute=box43("oacute", 40, 200, 700)), _CD); fk("f8b3 only the sides that face each other count", ("accented",), glyphs=["T", "o"], picture=False); set43(_K8, _AC, _CD); fk("f8c the base letter is not named: a glyph like any other", _S8, glyphs=["T", "oacute"], picture=False); set43(_K8, _AC, _CD); fk("f8d named with its base letter: only in the second list", ("glyph_count", "pairs", "accented_total"), glyphs=["T", "V", "o", "oacute"], picture=False)
set43({("T", "o"): -40}, dict(_AC, oacute=box43("oacute", 0, 40, 700)), _CD); fk("f8e with the value it would touch", _S8, glyphs=["T", "o"], picture=False); _old43 = {k: getattr(srv, k) for k in ("_FK_MAX_ACCENTED", "_FK_MAX_OUTLINES", "_FK_SECONDS", "_FK_NAMES", "_FK_PAIRS", "_SCAN_MAX_FLAGS")}
srv._FK_MAX_ACCENTED = 2; set43(_K8, _AC, _CD); fk("f8f past the limit", _S8, glyphs=["T", "V", "o", "n"], picture=False); srv._FK_MAX_ACCENTED = 600; srv._FK_MAX_OUTLINES = 5; set43(_K8, _AC, _CD); fk("f8g outlines past the limit", _S8[3:5], glyphs=["T", "V", "o", "n"], picture=False)
srv._FK_MAX_OUTLINES, srv._FK_SECONDS = 300, -1; set43(_K8, _AC, _CD); fk("f8h the time is up", _S8[4:5], glyphs=["T", "V", "o", "n"], picture=False); srv._FK_SECONDS, srv._FK_NAMES, srv._FK_PAIRS = 40.0, 1, 1; set43({("T", "o"): -100, ("V", "o"): -20}, _AC, _CD); fk("f8i names and pairs cut, counted", ("accented",), glyphs=["T", "V", "o"], picture=False); srv._FK_SECONDS = -1; set43(_K8, _AC, _CD); fk("f8k more letters not looked at than named", ("collision_not_checked", "collision_not_checked_count"), glyphs=["T", "V", "o"], picture=False)
for _k, _v in _old43.items(): setattr(srv, _k, _v)
print("f8j base letters:", {hex(c): srv._fk_base(c) for c in (0xC1, 0x1EBF, 0x1A0, 0x41, 0x451, 0x3AC, 0x2260, 0xB4, 0x149, 0x110000, -1)}, srv._fk_base(None))
# what cannot be read, limits, more than 50
set43(more={"e0": mk("e0", [], bb(0, 0, 0, 0), {"left": 0, "right": 0, "width": 500.0}), "bad": legacy("bad", rect_nodes(40, 0, 240, 500), 280, left_off=5.0)}); fk("f9 empty, unknown and unverified glyphs", ("pairs", "not_checked"), glyphs=["T", "o", "e0", "nosuch", "bad"], picture=False)
srv._SCAN_MAX_FLAGS = 2; set43(_K8, _AC, _CD); r = fk("f10 two at a time", ("pairs_total", "pairs", "accented_total", "more_flags"), **_ALL43); print("   entries", len(r["accented"])); r = fk("f10b from the third", ("first_flag", "pairs", "more_flags"), first_flag=3, confirmed_more_flags=True, **_ALL43); print("   entries", [a["rank"] for a in r["accented"]]); fk("f10c past the end", ("pairs", "accented", "more_flags"), first_flag=99, confirmed_more_flags=True, **_ALL43); srv._SCAN_MAX_FLAGS = 50
for kw in ({"glyphs": ["T"], "text": "T"}, {"glyphs": []}, {"glyphs": ["a b"]}, {"glyphs": "T"}, {"text": ""}, {"text": 5}, {"first_flag": 0}, {"first_flag": True}, {"first_flag": 2}, {"picture": "yes"}, {"confirmed_more_flags": 1}, {"glyphs": [f"g{i}" for i in range(301)]}):
    fk(f"f11 {str(kw)[:50]}", **kw)
set43(); fk("f12 the default set", ("glyph_set", "glyph_count", "characters_without_glyph", "pairs_total"), picture=False); fk("f12b characters", ("glyph_set", "glyph_count", "characters_without_glyph"), text="TodoX", picture=False); fk("f12c no glyph at all", text="xyz")
set43(switch=True); fk("f13 another font came to the front", **_ALL43); set43(master_count=3); r = fk("f13b three masters", ("glyph_count",), **_ALL43); print("   said:", "This font has 3 masters, each with its own kerning" in r["agent_instruction"])
_keep_port = srv._read_font_portions; srv._read_font_portions = lambda *a, **k: (_keep_port(*a, **k)[0], 9, 5); set43(); fk("f13c the glyph table was cut short", ("incomplete_note",), **_ALL43); srv._read_font_portions = _keep_port
# the picture and the tool
set43({("T", "o"): -40, ("H", "T"): -30, ("n", "n"): 10}); r = fk("f14 the picture", ("picture",), glyphs=["T", "V", "o", "d"]); w, h, px = png_pixels(r["_png"]); print("   png", w, "x", h, "| kerning read for the neighbours too:", W43["asked"], "| md5", _hashlib.md5(r["_png"]).hexdigest())
_got = []; _pk = srv._fk_picture; srv._fk_picture = lambda items, upm: (_got.append([(k, [(x, g["name"]) for x, g in a], [(x, g["name"]) for x, g in b]) for k, a, b in items]), _pk(items, upm))[1]
set43({("T", "o"): -40, ("H", "T"): -30, ("d", "n"): 10}); fk("f14b placed", ("pairs_total",), glyphs=["T", "o", "d"]); print("  ", _got[-1]); print("   by hand: H 0, T 380 - 30 = 350, d 350 + 300 = 650 and 40 less, n + 302 + 10")
set43({("T", "o"): -40}); del GLYPHS["H"], GLYPHS["n"]; fk("f14c no H and no n in the font: the pair alone", ("pairs_total",), glyphs=["T", "o", "d"]); print("  ", _got[-1]); srv._fk_picture = _pk
set43({("H", "H"): -10}, {"H2": box43("H2", 90, 91, 700)}, {"H2": []}); srv._fk_picture = lambda items, upm: (_got.append([(k, [(x, g["name"]) for x, g in a], [(x, g["name"]) for x, g in b]) for k, a, b in items]), _pk(items, upm))[1]; fk("f14d H beside H: only the pair in the middle gets the value", ("pairs",), glyphs=["H", "H2"]); print("  ", _got[-1][:1]); srv._fk_picture = _pk
set43(); c = srv.find_forgotten_kerning(glyphs=["T", "o", "d"], master="Bold"); print("f15 content:", [type(x).__name__ for x in c], "| picture_note first:", list(json.loads(c[0].text))[0], "| master sent:", sorted({(p.split("?")[0], h.get("X-Glyphbridge-Target-Master")) for _m, p, h in LOG}))
c = srv.find_forgotten_kerning(glyphs=["T", "o"], picture=True); print("f15b nothing found, no picture:", [type(x).__name__ for x in c], json.loads(c[0].text)["pairs_total"]); print("f15c the description:", len(srv.find_forgotten_kerning.__doc__) < 4096, "| master note:", srv.MASTER_PARAM_NOTE in srv.find_forgotten_kerning.__doc__, "| tools it names:", [t for t in ("change_kerning_group_members", "scan_kerning_collisions", "set_kerning") if not hasattr(srv, t)], "| only reads:", all(m == "GET" or p == "/kerning/pairs" for m, p, _h in LOG))
GLYPHS.clear(); GLYPHS.update(_KEEP43[0]); KERN.clear(); KERN.update(_KEEP43[1]); srv._call_listener, srv._call_listener_post = _KEEP43[2:]
