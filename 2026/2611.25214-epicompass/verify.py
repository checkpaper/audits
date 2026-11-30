"""Reproduce the check on Steering Automated Scientific Discovery via Audited Epistemic Exploration
(EpiCompass), arXiv:2611.25214v1. Run: python verify.py
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from common import fetch, quote  # noqa: E402

doc = fetch("2611.25214", "v1", "06c5a5a0a7d08b5cb16f09a2b5bdfbc96a9117e50f13c33d067d7ae5e23465c9")


def attainable(value, n):
    return [k for k in range(n + 1) if round(100 * k / n, 1) == value]


print("1. Table 4 last row vs ReAct (Gemini-3.1-Flash-Lite)")
quote(doc, 8, "Each row further removes one component from the row above it.")
quote(doc, 8, "w/o Epistemic-Gain Hypothesis Exploration 70.4 50.9 22.2 47.8 25.46 0.300 64.2 0.023")
quote(doc, 6, "Gemini-3.1-Flash-Lite ReAct 0.300 25.46 0.0 0.0 0.0 64.2 0.023")
quote(doc, 7, "Gemini-3.1-Flash-Lite ReAct 86.1 74.1 44.4 74.1 55.6 22.2 38.0 21.3 3.7 46.6 1.376")
react_nb = [86.1, 74.1, 44.4, 74.1, 55.6, 22.2, 38.0, 21.3, 3.7]
groups = [sum(react_nb[i:i + 3]) / 3 for i in (0, 3, 6)]
print("  DiscoverPhysics nMSE / Expl.:  Table 4 25.46 / 0.300   ReAct 25.46 / 0.300   identical")
print("  Chem Acc / RMSLE:              Table 4 64.2 / 0.023    ReAct 64.2 / 0.023    identical")
print(f"  NewtonBench Vanilla/Simple/Complex/SA: Table 4 70.4 / 50.9 / 22.2 / 47.8   "
      f"ReAct {groups[0]:.1f} / {groups[1]:.1f} / {groups[2]:.1f} / 46.6   different")

print("\n2. Table 3 cell vs trial count")
quote(doc, 14, "across 12 domains")
quote(doc, 14, "Each domain includes 27 configurations spanning three equation difficulties, three law versions, and three system comple")
quote(doc, 14, "using three trials for each Gemini backbone (972 trials)")
quote(doc, 7, "Popper 92.6 85.2 48.1 88.0 61.6 33.3 45.4 25.0 3.7 53.7 0.985")
n = 12 * 3 * 3  # domains x law versions x trials in each difficulty/system cell
print(f"  trials per cell = 12 x 3 x 3 = {n}; 61.6 attainable: {attainable(61.6, n)}; "
      f"neighbours {100 * 66 / n:.2f}, {100 * 67 / n:.2f}")

print("\n3. Figure 5 rate vs 243 trajectories")
quote(doc, 7, "each category percentage uses all 243 analyzed trajectories as its denominator")
quote(doc, 7, "and cognitive errors from 15.7% to 9.5%")
for v in (25.1, 16.9, 15.7, 19.8, 14.8, 9.5):
    print(f"  {v}: k/243 = {attainable(v, 243)}")
print(f"  15.7 neighbours: 38/243 = {100 * 38 / 243:.2f}, 39/243 = {100 * 39 / 243:.2f}")
