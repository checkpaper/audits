"""Check which evaluation-set sizes the Table 1 MB/KRIS means of DOMINO (arXiv:2611.39488v1) fit.

MB (MultiBanana Physical, 1-10) and KRIS Knowledge (1-5) are integer rubric scores, so a mean over n items is k/n.
Run: python verify.py
"""
import pathlib
import re
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1]))
from common import fetch, page_text, quote  # noqa: E402

doc = fetch("2611.39488", "v1", "94bba29eb84d992532de8eda60d6c63b670905de9f10e54092399e14ef8a5b85")

print("Stated evaluation sets")
quote(doc, 15, "benchmark contains 151 sequences: 50 one-turn, 45 two-turn, 36 three-turn")
quote(doc, 22, "The MagicBrush development split contains 266 editing sequences with 528 turns")
quote(doc, 22, "On PICABench, we use each of the 900 single-turn inputs")
quote(doc, 6, "For each method and metric, we average valid scores over successfully generated outputs")

t = page_text(doc, 6)
body = t[t.index("Image editing DreamOmni2"):t.index("evaluate DOMINO on")]
cells = re.findall(r"−?\d\.\d{4}", body)
assert len(cells) == 11 * 11, len(cells)
rows = [cells[i * 11:(i + 1) * 11] for i in range(11)]  # 11 methods, 11 columns each
COLS = {"DOMINO-Bench MB": 0, "DOMINO-Bench KRIS": 1, "MagicBrush MB": 5, "MagicBrush KRIS": 6, "PICABench MB": 8, "PICABench KRIS": 9}
values = {col: [float(r[i]) for r in rows] for col, i in COLS.items()}


def fits(v, n):
    """True if some integer total k gives k/n that rounds to v at 4 decimals."""
    return abs(round(v * n) / n - v) <= 0.00005 + 1e-12


print("1. Table 1 (p. 6): 11 methods x 6 MB/KRIS columns = 66 means; how many are k/n")
print("  column              n=151  n=398  n=528  n=900")
for col, vs in values.items():
    print(f"  {col:<19} " + "  ".join(f"{sum(fits(v, n) for v in vs):>3}/11" for n in (151, 398, 528, 900)))
allv = [v for vs in values.values() for v in vs]
print(f"  all 66: on the 1/151 grid {sum(fits(v, 151) for v in allv)}/66")
for col in ("MagicBrush MB", "PICABench KRIS"):
    print(f"  e.g. {col}: " + ", ".join(f"{v} x 151 = {v * 151:.3f}" for v in values[col][:3]))
mb_pica = [v for c in ("MagicBrush MB", "MagicBrush KRIS", "PICABench MB", "PICABench KRIS") for v in values[c]]
best = [n for n in range(2, 1001) if all(fits(v, n) for v in mb_pica)]
print(f"  n <= 1000 that fit all 44 MagicBrush/PICABench means: {best[:6]}")
