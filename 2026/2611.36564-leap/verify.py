"""Reproduce the check on LEAP: Lean as Policy for Verifiable Robot Control, arXiv:2611.36564v1.

Run: python verify.py
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from common import fetch, quote  # noqa: E402

doc = fetch("2611.36564", "v1", "4afed91250bdb254f963413e0ab020fa617af9632e422927aa167c38ee77a04b")

print("1. Table 3, LIBERO-PRO (p. 8)")
quote(doc, 8, "Success rate (%) on 50 instances per suite.")
quote(doc, 8, "Opus 5.5 EEF 56.5 90.0 45.5 0.0 48.0")
n = 50
for suite, v in [("Object", 56.5), ("Spatial", 90.0), ("Goal", 45.5), ("LIBERO-10", 0.0)]:
    k = v * n / 100
    print(f"  {suite:10s} {v:5.1f}% of {n} = {k:6.2f} successes  integer: {k == int(k)}")

print("\n2. Table 4, RoboDojo-Sim Overall (p. 8)")
quote(doc, 8, "Q0-Preview Agent + Planner ✓ 68.87 58.67 58.50 58.50 93.67 75.00")
quote(doc, 8, "COAPc [17] Agent + Code × 70.24 65.7 75.1 56.4 89.9 64.1")
quote(doc, 8, "LEAP (ours) Agent + Lean ✓ 73.8 72.5 78.8 61.3 91.7 70.0")
quote(doc, 8, "LEAP: one seed, 10 episodes per task.")
tasks = [12, 8, 8, 6, 8]
rows = {"Q0-Preview": (68.87, [58.67, 58.50, 58.50, 93.67, 75.00]),
        "COAP": (70.24, [65.7, 75.1, 56.4, 89.9, 64.1]),
        "LEAP": (73.8, [72.5, 78.8, 61.3, 91.7, 70.0])}
for name, (overall, dims) in rows.items():
    mean = sum(dims) / 5
    pooled = sum(d * t for d, t in zip(dims, tasks)) / sum(tasks)
    print(f"  {name:10s} Overall {overall:6.2f}  mean of 5 dimensions {mean:6.2f}  task-weighted {pooled:6.2f}")
