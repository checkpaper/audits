"""Recompute three reported numbers in Angeloni et al., "Hippocampal spatial representations during evasion of a
mobile predatory threat", bioRxiv 10.64898/2026.11.30.770340 (v1).

Run: python verify.py
"""
import math
import pathlib
import sys

from scipy import stats

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from common import fetch_url, quote  # noqa: E402

doc = fetch_url("https://www.biorxiv.org/content/10.64898/2026.11.30.770340v1.full.pdf",
                "biorxiv-2026.11.30.770340v1.pdf",
                "b70e03953ad4862b943daee33a14d8d32b334492ee6d3589aed3f5f8072ae51f")

print("1. Mouse counts (Methods, p. 11)")
quote(doc, 11, "18 C57BL6/J mice (6 females, 10 males;")
quote(doc, 11, "2 were excluded from analysis, leaving")
quote(doc, 11, "a final n=16 mice; 6 females and 8 males;")
print(f"  6 + 10 = {6 + 10} (text: 18); 6 + 8 = {6 + 8} (text: 16)")

print("2. Fig. 4e: decoding error, moving vs stationary, paired over n = 7 mice")
quote(doc, 6, "20.8±4.4 cm when the mouse was moving to 48.8±15.4 cm when the mouse was stationary")
quote(doc, 23, "paired t-test (n=7 mice): t(6)=-15.5, p=4.58e-06")
n, diff = 7, 48.8 - 20.8
sd_diff_implied = diff / 15.5 * math.sqrt(n)
sd_diff_min = 15.4 - 4.4  # SD of a difference is at least |SD1 - SD2|
print(f"  t = -15.5 implies an SD of per-mouse differences of {sd_diff_implied:.2f} cm")
print(f"  if ± are SDs across the 7 mice, SD of differences >= 15.4 - 4.4 = {sd_diff_min:.1f} cm, so |t| <= {diff / (sd_diff_min / math.sqrt(n)):.2f}")
print(f"  if ± are SEMs, SDs are {4.4 * math.sqrt(n):.1f} and {15.4 * math.sqrt(n):.1f} cm, so |t| <= {diff / (15.4 - 4.4):.2f}")
print(f"  p for t(6) = -15.5: {2 * stats.t.sf(15.5, 6):.2e} (matches)")

print("3. Supplementary Fig. 3a legend (p. 25)")
quote(doc, 25, "above shuffle was significantly higher than far bins (t(6)=4.43, p=2.4e-3)")
quote(doc, 25, "compared to far (t(6)=4.43, p=0.004)")
print(f"  t(6) = 4.43: two-sided p = {2 * stats.t.sf(4.43, 6):.4f}, one-sided {stats.t.sf(4.43, 6):.4f}; "
      f"p = 2.4e-3 two-sided needs t = {stats.t.isf(0.0024 / 2, 6):.2f}. The same t(6) = 4.43 appears in panel e with p = 0.004.")
