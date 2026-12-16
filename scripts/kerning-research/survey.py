import sys, glob, os
sys.path.insert(0, os.path.dirname(__file__))
from kern_lib import *

rows = []
for p in sorted(glob.glob(r"C:\Windows\Fonts\*.[ot]tf")):
    n = os.path.basename(p)
    if not any(k in n for k in ("Regular", "-Roman")) and not n.lower().endswith(("arial.ttf", "times.ttf", "georgia.ttf", "verdana.ttf", "calibri.ttf", "cambria.ttc", "segoeui.ttf", "tahoma.ttf", "candara.ttf", "constan.ttf", "corbel.ttf", "palat.ttf", "trebuc.ttf")):
        continue
    try:
        f = load(p)
        flat, ncl, np1 = pairs(f)
        lp = letter_pairs(f, flat)
        upm = f["head"].unitsPerEm
        rows.append((n, upm, len(flat), len(lp), ncl, np1, "kern" in f))
    except Exception as e:
        rows.append((n, 0, 0, 0, 0, 0, str(e)[:40]))
for r in sorted(rows, key=lambda r: -r[3]):
    print(r)
