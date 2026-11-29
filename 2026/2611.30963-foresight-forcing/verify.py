"""Reproduce the check on Foresight Forcing: Learning Spatial Foresight for Robotic Manipulation, arXiv:2611.30963v1.

Run: python verify.py
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from common import fetch, quote  # noqa: E402

doc = fetch("2611.30963", "v1", "d13a2e6837fbfd3238f8fb2d9df9e594e467d7101f0effc24a3ad05140dc01f0")

print("Protocol (App. C.1 p. 18, C.2 p. 19)")
quote(doc, 18, "size sorting (15 blocks per trial) are scored per item.")
quote(doc, 18, "Every task is evaluated over 15 trials.")
quote(doc, 19, "We report the mean fraction of correctly sorted blocks across 15 trials.")

print("\nTable 5 (p. 10)")
quote(doc, 10, "Size sorting∗ 97.7 89.3 96.2 Average 83.5 70.2 85.8")
n = 15 * 15
for name, v in [("π0.5", 97.7), ("ImageWAM", 89.3), ("F2", 96.2)]:
    k = round(v * n / 100)
    ok = any(round(100 * j / n, 1) == v for j in (k - 1, k, k + 1))
    near = ", ".join(f"{j}/{n} = {100 * j / n:.2f}" for j in (k - 1, k, k + 1))
    print(f"  {name:9s} {v:.1f}  on the k / {n} grid: {ok}   ({near})")
