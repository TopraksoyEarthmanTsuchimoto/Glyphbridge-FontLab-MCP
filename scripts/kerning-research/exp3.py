import sys
sys.path.insert(0, ".")
from exp2 import *
print("TRAIN19 mean r; rows p, cols clip 250 320 450 700")
for p in (-2, -3, -5, -10, -30):
    print(f"p={p:>4}", "  ".join(f"{ev(train, c, p):.3f}" for c in (250, 320, 450, 700)))
