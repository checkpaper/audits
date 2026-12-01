"""Reproduce the checks on Non-Expanding Gated Continued Fraction Architecture for Feedforward Layers
(CoFrGeNet-FNG), arXiv:2611.26835v2, against the authors' earlier CoFrGeNet paper, arXiv:2601.21766v1.

Run: python verify.py
"""
import pathlib
import re
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from common import fetch, page_text, quote  # noqa: E402

new = fetch("2611.26835", "v2", "8205ce9b03670c0c04b8b5b0b609d58f1ced2e356bf16183fd6ea1c570270412")
old = fetch("2601.21766", "v1", "bcfaf0fef301360f0ed09f9f53ea991649d9d902b3ed2093e7d40c3d8c1ec055")
TASKS = ["MNLI", "QQP", "QNLI", "SST2", "COLA", "MRPC", "RTE", "WNLI"]


def rows(text, label):
    """The OWT and GW rows of a GLUE mean±SD table for one model label."""
    cell = r"(\d+\.\d+(?:±\.\d+)?)"
    return [m.groups() for m in re.finditer(re.escape(label) + " " + " ".join([cell] * 8), text)]


print("1. GLUE results: this paper's Table 10 vs the earlier paper's Table 8")
quote(new, 9, "the performance for CoFrGeNet-F matches that of those reported in [14], which did not use this replace")
new_t, old_t = page_text(new, 13), page_text(old, 18)
pairs = [("this paper CoFrGeNet-FNG (985M)", rows(new_t, "CoFrGeNet-FNG (985M)")),
         ("this paper CoFrGeNet-F (972M)", rows(new_t, "CoFrGeNet-F (972M)"))]
earlier = rows(old_t, "CoFrGeNet-F (985M)")
assert len(earlier) == 2 and all(len(r) == 2 for _, r in pairs)
for name, rs in pairs:
    for data, a, b in zip(["OWT", "GW"], rs, earlier):
        same = sum(x == y for x, y in zip(a, b))
        print(f"  {name}, {data}: {same}/8 cells identical (mean and SD) to earlier CoFrGeNet-F (985M)")
for data, a in zip(["OWT", "GW"], pairs[0][1]):
    print(f"    {data} FNG: " + " ".join(f"{t} {v}" for t, v in zip(TASKS, a)))

print("\n2. WNLI means over five runs")
quote(new, 6, "We average results over five runs")
step = 100 / (71 * 5)  # WNLI dev set: 71 examples; a 5-run mean of accuracies is a multiple of 100/355
labels = ["GPT2-xl (1.5B)", "CoFrGeNet-F (972M)", "CoFrGeNet-FNG (985M)", "GPT2-xl-NG (985M)"]
wnli = sorted({float(r[7].split("±")[0]) for label in labels for r in rows(new_t, label)})
for v in wnli:
    k = round(v / step)
    print(f"  {v:.2f}: nearest attainable {k * step:.2f} / {(k + 1 if k * step < v else k - 1) * step:.2f}"
          f"  ({'attainable' if abs(k * step - v) < 0.005 else 'not attainable'})")
