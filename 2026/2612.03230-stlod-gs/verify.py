"""Reproduce the check on STLoD-GS, arXiv:2612.03230v1.

Run: python verify.py
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from common import fetch, quote  # noqa: E402

doc = fetch("2612.03230", "v1", "6e5f47015178f9da1e41ff8fac0ac393e8d1e5ddf65304a8927786114f82e3ad")

print("1. Stated size of the two TTD networks")
quote(doc, 14, "Parameters 225K (0.45 MB) 205K (0.41 MB)")
quote(doc, 14, "Together, they add 0.86 MB to the model in half precision")
quote(doc, 14, "The storage of every method is measured in half precision")

print("2. Storage of STLoD-GS minus STLoD-GS w/o TTD (last column, MB)")
cases = [
    ("Table 1", 7, "25.61/.801/.281/.0185 52.4", "25.74/.801/.268/.0181 53.7", 52.4, 53.7),
    ("Table 3", 7, "27.93 .897 .046 .176 .0035 39.8", "28.28 .901 .045 .132 .0038 41.1", 39.8, 41.1),
    ("Table 4", 8, "(a2) Hybrid base w/o TTD 24.19 .801 .273 3.315 .0238 53.9", "(a3) Hybrid base w/ TTD (ours) 24.48 .803 .266 2.923 .0233 55.2", 53.9, 55.2),
    ("Table 12", 20, "30.15 .936 .066 49.13 7.03 31.38 9.14 44.5", "30.15 .936 .066 50.71 6.89 34.64 8.64 45.4", 44.5, 45.4),
    ("Table 13", 21, "16.62 .438 .580 1.337 .0158 26.3", "16.66 .434 .563 1.334 .0165 27.0", 26.3, 27.0),
]
for name, page, base, ours, b, o in cases:
    quote(doc, page, base)
    quote(doc, page, ours)
    d = o - b
    lo, hi = d - 0.1, d + 0.1  # each value rounded to 0.1 MB
    print(f"  {name}: {o} - {b} = {d:.1f} MB (rounding range {lo:.2f}-{hi:.2f}); "
          f"{'consistent with' if lo <= 0.86 <= hi else 'excludes'} 0.86 MB")
