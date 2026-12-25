"""Offline: what the installed Western-only fonts (they have the accented letters of U+00C0-00FF but lack the special letters) hold to borrow from."""
import sys, os, logging
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from scan import files
from fontTools.ttLib import TTFont, TTCollection
logging.disable(logging.CRITICAL)
fam = {}
for p in files():
    try:
        n = len(TTCollection(p, lazy=True).fonts) if p.lower().endswith("c") else 1
        for k in range(n):
            f = TTFont(p, fontNumber=k, lazy=True)
            c = f.getBestCmap() or {}
            if all(x in c for x in (0xC9, 0xE9, 0xC7, 0xE7, 0xF1, 0xFC)):
                fam.setdefault(f["name"].getBestFamilyName(), []).append(c)
    except Exception as e:
        print(os.path.basename(p), type(e).__name__)
print(len(fam), "families with the Western letters")
for ch, needs in (("Ą", {"ogonek": 0x2DB, "comb. ogonek": 0x328}), ("Ş", {"cedilla": 0xB8}), ("ď", {"right quote": 0x2019, "comma": 0x2C}), ("ģ", {"left quote": 0x2018}), ("Ķ", {"comma": 0x2C, "comma below": 0x326}), ("Đ", {"Eth": 0xD0}), ("ı", {"i": 0x69}), ("Ł", {"stroke overlays": 0x335}), ("ő", {"double acute": 0x2DD}), ("ă", {"breve": 0x2D8}), ("č", {"caron": 0x2C7}), ("ż", {"dot": 0x2D9})):
    lack = [v[0] for v in fam.values() if ord(ch) not in v[0]]
    print(ch, "missing in", len(lack), {n: f"{sum(cp in c for c in lack)}" for n, cp in needs.items()})
