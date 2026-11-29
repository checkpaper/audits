"""Reproduce the check on 3D CoCa v3: Contrastive Learners with Scene Graphs for Urban Scene Understanding, arXiv:2611.33835v1.

Run: python verify.py
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from common import fetch, quote  # noqa: E402

doc = fetch("2611.33835", "v1", "8482c849e82bd823b19df19476d13e8336b09fd973f92fa892491c52e24ba40b")

print("Claim (Sec. 5.4, p. 7)")
quote(doc, 7, "For the CoCa decoder, MSG improves single-hop and multi-hop accuracy by 1.02 and 0.51 percentage points, respectively, although the reported overall accuracy slightly decreases.")

print("\nTables 4 and 5 (p. 7): single-hop, multi-hop, All")
rows = {
    "T4 w/o view-level": "w/o View-level Alignment 74.70 52.24 62.05",
    "T4 w/o scene-level": "w/o Scene-level Alignment 76.47 53.28 63.42",
    "T4 full model": "Full Model 77.38 55.02 64.79",
    "T5 MLP, no MSG": "MLP ✗ 72.10 48.95 59.07",
    "T5 MLP, MSG": "MLP ✓ 73.37 48.80 59.53",
    "T5 CoCa, no MSG": "CoCa ✗ 74.86 53.60 62.89",
    "T5 CoCa, MSG": "CoCa ✓ 75.88 54.11 62.62",
}
for name, q in rows.items():
    quote(doc, 7, q)
    s, m, a = (float(x) for x in q.split()[-3:])
    w = (a - m) / (s - m)
    print(f"  {name:20s} single {s:.2f} multi {m:.2f} All {a:.2f}  implied single-hop share {w:.4f}")

print("\nOn one test set, All = w * single + (1 - w) * multi with a fixed w, so it rises when both rise.")
w = (62.89 - 53.60) / (74.86 - 53.60)
print(f"  with the CoCa no-MSG share w = {w:.4f}, CoCa + MSG gives All = {w * 75.88 + (1 - w) * 54.11:.2f} (table: 62.62)")
