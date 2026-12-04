"""Reproduce the check on DriveBlox, arXiv:2612.04169v1.

Run: python verify.py
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from common import fetch, quote  # noqa: E402

doc = fetch("2612.04169", "v1", "4b24857f009b2b7475bfc6f8a6b569fac711e1654022ae858a12dfb661380203")

print("1. Sec. 4.1 (p. 7)")
quote(doc, 7, "We train on ∼12k scenes from Waymo Open")
quote(doc, 7, "together with 3.3k Human3.6M")

print("2. App. B (p. 27)")
quote(doc, 27, "The training data comprises Waymo Open (996 scenes), Argoverse 2 (729), a curated nuPlan subset (about 3k; Las Vegas, Boston, Pittsburgh), nuScenes train (700), and 3,311 Human3.6M composites")
real = 996 + 729 + 3000 + 700
print(f"  real scenes: 996 + 729 + ~3,000 + 700 = {real:,}; with the 3,311 composites {real + 3311:,}")
print(f"  ~12k is {12000 / real:.1f}x the real-scene total and {12000 / (real + 3311):.1f}x the total with composites")
