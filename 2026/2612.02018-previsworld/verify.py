"""Reproduce the check on PrevisWorld, arXiv:2612.02018v1.

Run: python verify.py
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from common import fetch, page_text, quote  # noqa: E402

doc = fetch("2612.02018", "v1", "bf770f4ab760cde47c191cd4c015435fc0fdc24573c8e7caa572679955a6273f")

print("1. Sec. 5 text (p. 14)")
quote(doc, 14, "mean fidelity increases from 3.97 at L1 to 4.11 at L2 and 4.17 at L3, while Perceptual Realism falls from 3.95 to 3.53 and 2.96")

print("2. Table 4, six-backend mean rows (p. 15): R-bar is the 8th value, Q3 (Perceptual Realism) the 12th")
t = page_text(doc, 15)
rows = {}
for lvl, nxt in [("L1", "L2"), ("L2", "L3"), ("L3", "R1")]:
    seg = t[t.index("Six-backend mean"):]
    seg = seg[seg.index(lvl) + 3:]
    vals = [float(x) for x in seg.split()[:13]]
    rows[lvl] = vals
    print(f"  {lvl}: R-bar {vals[7]:.2f}, Perceptual Realism {vals[11]:.2f}")
assert (rows["L1"][7], rows["L3"][7], rows["L1"][11], rows["L3"][11]) == (3.97, 4.17, 3.95, 2.96)

print("3. Conclusion (p. 21)")
quote(doc, 21, "reference fidelity rises from 4.01 at L1 to 4.23 at L3, while Perceptual Realism falls from 3.98 to 3.10")
print("  Conclusion minus Table 4: fidelity +0.04 (L1), +0.06 (L3); realism +0.03 (L1), +0.14 (L3)")
