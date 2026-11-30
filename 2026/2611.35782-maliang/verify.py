"""Reproduce the check on MaLiang: Painting Playable Game Worlds from Numbers, arXiv:2611.35782v1.

Run: python verify.py
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from common import fetch, quote  # noqa: E402

doc = fetch("2611.35782", "v1", "4dee296292b2f757ccb21056b70732493b44e3437d9736308318e223ae67f1f3")

print("Table S5 (p. 13)")
quote(doc, 13, "Table S5: Live editing (33 world-anchored edits on held-out clips, applied at 2.3 s; averaged over edits)")
quote(doc, 13, "Add an object (rock / plant / building), n=21 1.5% 57.9% +56.4")
quote(doc, 13, "Remove a category, n=12 30.8% 85.0% +54.2")
quote(doc, 13, "All 33, live student 13.6% 69.1% +55.5")
print("Sec. 4 (p. 7)")
quote(doc, 7, "Edited pixels take the new class in 69.1% of cases, against 13.6% for the same pixels without the edit")

rows = [(21, 1.5, 57.9), (12, 30.8, 85.0)]
for col, name, printed in [(1, "without", 13.6), (2, "with", 69.1)]:
    mean = sum(r[0] * r[col] for r in rows) / 33
    lo = sum(r[0] * (r[col] - 0.05) for r in rows) / 33
    hi = sum(r[0] * (r[col] + 0.05) for r in rows) / 33
    print(f"  {name:7s}: mean over the 33 edits = {mean:.2f}  (any rounding of the rows: {lo:.2f} to {hi:.2f})  printed {printed}")
