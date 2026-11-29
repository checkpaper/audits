"""Reproduce the check on Target-Part Preference Optimization for Part-Aware 3D Generation, arXiv:2611.30472v1.

Run: python verify.py
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from common import fetch, quote  # noqa: E402

doc = fetch("2611.30472", "v1", "b8244ad06f9b3d68d1f75e16ed5c0f835289ed60df963a84b21728e508ddfcb1")

print("Group sizes (Supp., p. 11)")
quote(doc, 11, "The multi-part lists contain 200 Objaverse inputs (135 with 2–4 parts and 65 with 5–8)")
quote(doc, 11, "The aggregation excludes failed evaluations and samples assigned part CD of at least 100.")

print("\nTable 1 (p. 5), Objaverse: Obj-CD, Obj-FS, Part-CD, Part-FS")
quote(doc, 5, "2–4 parts Pretrained 0.2631 0.5909 0.2574 0.5986 SFT 0.2568 0.5945 0.2620 0.5955 Ours 0.2491 0.6121 0.2485 0.6237")
quote(doc, 5, "5–8 parts Pretrained 0.2865 0.5332 0.3333 0.4646 SFT 0.2813 0.5463 0.3197 0.4846 Ours 0.2824 0.5520 0.3062 0.4912")
quote(doc, 5, "avg. Pretrained 0.2724 0.5680 0.2875 0.5453 SFT 0.2667 0.5751 0.2852 0.5509 Ours 0.2625 0.5881 0.2716 0.5707")
g24 = {"Pretrained": [0.2631, 0.5909, 0.2574, 0.5986], "SFT": [0.2568, 0.5945, 0.2620, 0.5955], "Ours": [0.2491, 0.6121, 0.2485, 0.6237]}
g58 = {"Pretrained": [0.2865, 0.5332, 0.3333, 0.4646], "SFT": [0.2813, 0.5463, 0.3197, 0.4846], "Ours": [0.2824, 0.5520, 0.3062, 0.4912]}
avg = {"Pretrained": [0.2724, 0.5680, 0.2875, 0.5453], "SFT": [0.2667, 0.5751, 0.2852, 0.5509], "Ours": [0.2625, 0.5881, 0.2716, 0.5707]}
names = ["Obj-CD", "Obj-FS", "Part-CD", "Part-FS"]
w = 65 / 200
print(f"\n  stated 5–8 share 65/200 = {w:.3f}; implied share (avg − 2–4) / (5–8 − 2–4) per cell, and the avg it would give:")
for m in g24:
    for i, n in enumerate(names):
        a, b, c = g24[m][i], g58[m][i], avg[m][i]
        print(f"  {m:10s} {n:8s} implied {(c - a) / (b - a):.3f}   avg with 65/200: {a + w * (b - a):.4f} (table {c:.4f})")
