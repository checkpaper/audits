"""Reproduce the check on MarrBench, arXiv:2611.38006v1.

Run: python verify.py
"""
import pathlib
import re
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from common import fetch, page_text, quote  # noqa: E402

doc = fetch("2611.38006", "v1", "09db7c9738721265f39484aac35fd2561fe052987a6022277a6f528f6420b0b3")

print("1. Trajectory totals in Sec. 4.3 vs Table 4 means")
quote(doc, 9, "Across 540 main runs (22,680 steps, 28,131 views; figure 6-B, table 4)")
quote(doc, 10, "statistics across all 54 tasks (540 runs). Steps/1st/Rev.: mean total steps")
quote(doc, 10, "Views/Crop/Grid/Ov.: mean views per task")

# Table 4 rows: model, Steps, 1st, Rev., Views, Crop, Grid, Ov., Lits., Sub., Rep.
text = page_text(doc, 10)
start = text.index("Gemini 4 Argon [24]")
table = text[start:text.index("• Non-monotonic")]
rows = [(m.group(1), [float(x) for x in m.group(2).split()])
        for m in re.finditer(r"(\S[^\[]*?\[\d+\]) ((?:[\d.]+ ){9}[\d.]+)", table)]
assert len(rows) == 10, rows
for name, v in rows:
    k_sub, k_rep = round(v[8] * 54 / 100), round(v[9] * 54 / 100)
    assert round(100 * k_sub / 54, 1) == v[8] and round(100 * k_rep / 54, 1) == v[9], name
print("  all 10 Sub./Rep. rates are k/54, i.e. 54 runs per model, 540 in total")

for label, col, claimed in [("steps", 0, 22680), ("views", 3, 28131)]:
    total = sum(v[col] for _, v in rows)
    lo, hi = 54 * (total - 10 * 0.05), 54 * (total + 10 * 0.05)
    print(f"  {label}: sum of the 10 per-model means {total:.1f} x 54 runs = {54 * total:,.1f} "
          f"(rounding range {lo:,.0f}-{hi:,.0f}); paper {claimed:,} = {claimed / 540:.2f} per run")
