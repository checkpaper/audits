"""Compare the full-depth baseline rows of LeanWAM (arXiv:2612.02077v1) with Fast-WAM (arXiv:2603.16666v1).

Run: python verify.py
"""
import pathlib
import re
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1]))
from common import fetch, page_text, quote  # noqa: E402

lean = fetch("2612.02077", "v1", "948d15e7a57bf203e51c944dda0ab6cd64b4cf23c344d5d0d24701d20287ae99")
fast = fetch("2603.16666", "v1", "b6073c88133654d662ce6f044c8f04fd57fc4ec77e785a59a22f1ac47ab11e45")


def row(text, label, n):
    """The n numbers after the first '<label> ✗' in text."""
    m = re.search(re.escape(label) + r" ✗((?: [\d.]+){%d})" % n, text)
    if not m:
        sys.exit(f"row not found: {label}")
    return m.group(1).split()


# (table, LeanWAM page, Fast-WAM page, cells per row); Fast-WAM's own rows sit under "Fast-WAM Variants"
TABLES = [("RoboTwin 2.0 (clean, randomized, average)", 5, 7, 3), ("LIBERO (Spatial, Object, Goal, Long, average)", 6, 8, 5)]
NAMES = [("Fast-WAM", "Fast-WAM"), ("Joint-WAM", "Fast-WAM-Joint"), ("IDM-WAM", "Fast-WAM-IDM")]

print("1. Full-depth baseline rows: LeanWAM Tables 1-2 vs Fast-WAM's own results")
same = total = 0
for table, lp, fp, n in TABLES:
    lt, ft = page_text(lean, lp), page_text(fast, fp).split("Fast-WAM Variants")[1]
    for ln, fn in NAMES:
        a, b = row(lt, ln, n), row(ft, fn, n)
        total += n
        same += sum(x == y for x, y in zip(a, b))
        print(f"  {table}: LeanWAM {ln} {' '.join(a)} | Fast-WAM paper {fn} {' '.join(b)}")
print(f"  identical cells: {same}/{total}")

lt = page_text(lean, 8)
full = re.search(r"Full \(Original\)((?: [\d.]+){9})", lt).group(1).split()
print(f"  LeanWAM Table 4 'Full (Original)' row: {' '.join(full)}")

print("2. Training steps")
quote(lean, 6, "LeanWAM uses the same training data, optimization settings, and number of training steps as its corresponding full-depth WAM")
quote(lean, 11, "10 epochs (21,700 steps) on LIBERO")
quote(lean, 11, "5 epochs (29,355 steps) on RoboTwin 2.0")
quote(fast, 6, "All models are trained for 20k steps")
quote(fast, 6, "All models are trained for 30k steps")
