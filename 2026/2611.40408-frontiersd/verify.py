"""Compare the Table 1 baseline cells of FrontierSD (arXiv:2611.40408v1) with Table 1 of OCSD (arXiv:2608.04788v1).

Run: python verify.py
"""
import pathlib
import re
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1]))
from common import fetch, page_text, quote  # noqa: E402

fsd = fetch("2611.40408", "v1", "ffd26e01282e968291b636924ef0a7cdb03ca180c9110b742235ca7454e6983d")
ocsd = fetch("2608.04788", "v1", "ea4916bdfdd59642ba8c079ea7eb856c80ca227d4b33f16ff876dd9f0057ff7d")

CELL = re.compile(r"−?\d+\.\d+±\d+\.\d+")
METHODS = ["GRPO", "OPSD", "GRPO+OPSD", "RLSD", "SDAR", "OCSD"]
COLS = ["Pick", "Look", "Clean", "Heat", "Cool", "Pick2", "Overall", "WebShop score", "WebShop success"]

# FrontierSD Table 1 (page 9): per backbone, Vanilla, Skill-prompt, six baselines, FrontierSD; 12 cells per row
# (ALFWorld 7, WebShop 2, MiniHack 1, ScienceWorld 2). Only the first 9 columns exist in OCSD.
text = page_text(fsd, 9).split("4.5 Joint Objective")[0]
cells = CELL.findall(text)
assert len(cells) == 2 * 9 * 12, len(cells)
fsd_rows = {}
for b, backbone in enumerate(["1.7B", "4B"]):
    for m, method in enumerate(METHODS):
        start = (b * 9 + 2 + m) * 12
        fsd_rows[backbone, method] = cells[start:start + 9]

# OCSD Table 1 (page 5): per backbone, Vanilla (no SD), then the same six methods with 9 cells each.
text = page_text(ocsd, 5).split("Table 1: Performance")[0]
cells = CELL.findall(text)
assert len(cells) == 3 * 6 * 9, len(cells)
ocsd_rows = {}
for b, backbone in enumerate(["1.7B", "4B"]):
    for m, method in enumerate(METHODS):
        start = (b * 6 + m) * 9
        ocsd_rows[backbone, method] = cells[start:start + 9]

same = total = 0
diffs = []
for key, row in fsd_rows.items():
    for col, a, b in zip(COLS, row, ocsd_rows[key]):
        total += 1
        if a == b:
            same += 1
        else:
            diffs.append((key, col, a, b))

print("1. Table 1 baseline cells (ALFWorld 7 + WebShop 2, six methods, Qwen3-1.7B and 4B)")
print(f"  identical to OCSD Table 1: {same}/{total}")
for (backbone, method), col, a, b in diffs:
    ma, sa = map(float, a.replace("−", "-").split("±"))
    mb, sb = map(float, b.split("±"))
    print(f"  differs: {backbone} {method} {col}: FrontierSD {a}  OCSD {b}  (mean {ma - mb:+.1f}, SD {sa - sb:+.1f})")

print("2. How the paper describes the baseline numbers")
quote(fsd, 10, "Baseline statistics follow their reported protocols")
quote(fsd, 10, "exceeds the strongest reported baseline, OCSD")
