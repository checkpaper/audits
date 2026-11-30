"""Reproduce the check on BaseRSI (arXiv:2611.24578v1): which Table 1 mean ± std cells can come from
three runs on 128 questions with the sample standard deviation, as App. D states.

Run: python verify.py
"""
import itertools
import pathlib
import statistics
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from common import fetch, quote  # noqa: E402

doc = fetch("2611.24578", "v1", "08957f3a08baee6a7f1d5a04ec51dbf62e033fd08398e793cdf26ada5f6ad354")

print("Protocol")
quote(doc, 5, "each test set has 128 questions on unseen images")
quote(doc, 17, "The standard deviation in Table 1 is the sample standard deviation of the accuracy over the three runs of a method.")

ROWS = {
    "Self-consistency": "Self-consistency [65] 42.2±1.7 73.7±1.7 84.4±1.1 35.9±1.7 74.7±2.8 62.2±0.4 68.5±1.1 75.8±1.1 52.3±1.1 65.1±1.1 66.4±2.2 65.6±0.4",
    "LBS-27B": "LBS-27B [74] 49.0±1.7 71.9±1.1 80.5±4.4 41.9±2.8 70.1±3.9 62.7±2.1 67.7±2.8 75.8±1.1 52.3±3.3 61.5±6.1 64.1±2.2 64.3±0.2",
    "BaseRSI (control)": "BaseRSI (ours) 60.7±2.4 76.6±1.4 87.5±1.4 44.8±2.0 91.1±1.2 72.1±0.4 74.0±1.6 81.3±2.1 59.1±2.7 66.1±2.5 72.9±1.6 70.7±0.4",
}
NAMES = ["BabyVision", "BLINK", "CharXiv", "VisuLogic", "VLMs Are Biased",
         "ChartQAPro", "HallusionBench", "PerceptionBench", "SpatialViz", "VisualPuzzles"]

# Every (mean, sample SD) that three runs of 128 questions can give, in percent.
pairs = []
for ks in itertools.combinations_with_replacement(range(129), 3):
    acc = [100 * k / 128 for k in ks]
    pairs.append((statistics.mean(acc), statistics.stdev(acc), statistics.pstdev(acc)))


def feasible(m, s, which):
    # allow any rounding of the printed one-decimal values
    return any(abs(pm - m) <= 0.05 + 1e-9 and abs(ps - s) <= 0.05 + 1e-9
               for pm, *sds in pairs for ps in [sds[which]])


print("\nTable 1 (p. 6): benchmark cells, mean ± std over 3 runs × 128 questions")
for name, row in ROWS.items():
    quote(doc, 6, row)
    cells = [c.split("±") for c in row.split()[-12:]]
    cells = cells[:5] + cells[6:11]  # drop the two Avg. columns
    bad_s = bad_both = 0
    for bench, (m, s) in zip(NAMES, cells):
        m, s = float(m), float(s)
        ok_sample = feasible(m, s, 0)
        ok_pop = ok_sample or feasible(m, s, 1)
        bad_s += not ok_sample
        bad_both += not ok_pop
        print(f"  {name:18s} {bench:16s} {m:5.1f} ± {s:3.1f}   sample SD possible: {ok_sample!s:5s}  population SD possible: {ok_pop}")
    print(f"  -> {bad_s} of 10 cells impossible with the sample SD, {bad_both} with either SD\n")
