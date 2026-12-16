import sys
from fontTools.ttLib import TTFont
F = ["NotoSerif-Regular.ttf","NotoSans-Regular.ttf","Rubik-Regular.ttf","Rubik-Bold.ttf","MiriamLibre-Regular.otf","Caladea-Regular.ttf","DejaVuSans.ttf",
     "LinLibertine_R_G.ttf","LinBiolinum_R_G.ttf","Amiri-Regular.ttf","FrankRuhlHofshi-Regular.otf"]
for n in F:
    f = TTFont(r"C:\Windows\Fonts" + "\\" + n, lazy=True)
    t = f["name"]
    def get(i):
        v = t.getDebugName(i)
        return " ".join(v.split()) if v else None
    print(n, "|13:", (get(13) or "none")[:170], "|14:", (get(14) or "none")[:80])
