import sys, random, contextlib, io
sys.path.insert(0, ".")
import numpy as np
with contextlib.redirect_stdout(io.StringIO()):
    import suggest as S

MORE = ["MinionPro-Regular.otf", "AGaramondPro-Regular.otf", "ACaslonPro-Regular.otf", "ChaparralPro-Regular.otf", "MyriadPro-Regular.otf",
        "calibri.ttf", "verdana.ttf", "constan.ttf", "segoeui.ttf", "corbel.ttf", "Candara.ttf", "trebuc.ttf", "MinionPro-It.otf",
        "MyriadPro-Bold.otf", "NuevaStd-Cond.otf", "bahnschrift.ttf", "TektonPro-Bold.otf", "Gabriola.ttf", "javatext.ttf", "SitkaVF.ttf",
        "segoepr.ttf", "BlackoakStd.otf", "meiryo.ttc", "yumin.ttf", "NachlieliCLM-Bold.otf", "BirchStd.otf", "GiddyupStd.otf", "ariblk.ttf",
        "FrankRuhlHofshi-Regular.otf"]
failed = []
for fn in MORE:
    try:
        S.FT[fn] = S.features(fn)
    except Exception as e:
        failed.append((fn, type(e).__name__))
MORE = [f for f in MORE if f in S.FT]
print("extra fonts scored:", len(MORE), "failed:", failed)


def rules(fn):
    cur = S.finish(S.deficit(fn, "mean", "self"), 0)
    low = S.deficit(fn, "low", "self")
    soft = S.deficit(fn, "soft", "self")
    return {"current rule": cur, "smallest gap x 0.25, no threshold": S.finish(0.25 * low, 0),
            "smallest gap x 0.25, zero under 5": S.finish(0.25 * low, 5), "smallest gap x 0.25, zero under 15": S.finish(0.25 * low, 15),
            "soft-min x 0.2, zero under 10": S.finish(0.2 * soft, 10)}


for label, group in (("11 test families", S.TEST), (f"{len(MORE)} more fonts", MORE)):
    res = {}
    small = []
    for fn in group:
        F = S.FT[fn]; valid = ~np.isnan(F["low"]); v = F["v"]; R = rules(fn)
        k = valid & (v != 0); u = valid & (v == 0)
        small.append(np.mean(np.abs(v[k]) < 15))
        for n, s in R.items():
            m = S.measures(s, v, valid)
            res.setdefault(n, []).append((m[0], m[1], m[2], m[3], np.mean(s[u] != 0), np.mean(s[k] == 0)))
    cur = np.array(res["current rule"])
    print(f"\n{label}: designers' own kerns smaller than 15 per 1000: {np.mean(small)*100:.0f}% (mean over fonts)")
    print(f"{'rule':36} {'kerned med':>10} {'all mean':>9} {'unk 20+':>8} {'found':>6} {'unk any':>8} {'kerned->0':>10} {'beats':>7}")
    for n, rows in res.items():
        a = np.array(rows)
        print(f"{n:36} {a[:,0].mean():10.1f} {a[:,1].mean():9.1f} {a[:,2].mean()*100:7.0f}% {np.nanmean(a[:,3])*100:5.0f}% {a[:,4].mean()*100:7.0f}% "
              f"{a[:,5].mean()*100:9.0f}% {int((a[:,0] < cur[:,0]).sum()):4d}/{len(group)}")
