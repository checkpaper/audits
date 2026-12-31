"""Reproduce the check on Ghosh, Eperon, Sigismondi, Redman and Bottini, "Egocentric Navigation Induces Square
Grids: A Computational Account of Distortions in Grid Cells through Reference Frames",
bioRxiv 10.64898/2026.12.15.773922 (v2).

1. Fig. S3B shows the "top 0.5% (approx)" HD-like units; the Methods take the top 200 of 4096 units (4.9%).
2. The Methods rotate the autocorrelogram in 30 degree steps, but GS90 needs the 45 and 135 degree rotations.
3. Model x grid type interaction: omega^2 = 0.912 for F(1,18) = 245.27 (square arena) and 0.850 for
   F(1,18) = 114.05 (circular arena); one partial omega^2 formula reproduces 0.850 but gives 0.924 for 0.912.
Run: python verify.py
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from common import fetch_url, quote  # noqa: E402

doc = fetch_url("https://www.biorxiv.org/content/10.64898/2026.12.15.773922v2.full.pdf",
                "biorxiv-2026.12.15.773922v2.pdf",
                "53e2e0da63b8220c1d745e569b53decf7f2b86dbd7961c71c8834a96840e2e20")

print("1. Share of units shown as HD-like (Fig. S3B)")
quote(doc, 37, "Population directional tuning of the top 0.5% (approx) HD-like units in the two networks")
quote(doc, 44, "classified the cells with the top 200 scores (of each run) as head")
quote(doc, 22, "Architecture (# RNN units)")
quote(doc, 22, "4096")
print(f"200 / 4096 = {200 / 4096:.2%}, about ten times 0.5%.\n")

print("2. Rotation steps for the grid scores")
quote(doc, 23, "was rotated in steps of 30° and a correlation value was calculated")
quote(doc, 23, "the average of the correlation values at the expected troughs of 45° and 135°")
print(f"45 and 135 are multiples of 30: {45 % 30 == 0 and 135 % 30 == 0}\n")

print("3. Effect size of the model x grid type interaction (repeated-measures ANOVA)")
quote(doc, 7, "(F1,18=245.27, P<0.001, ω2=0.912; repeated-measures ANOVA)")
quote(doc, 34, "(F₁,₁₈ = 114.05, P < 0.001, ω² = 0.850; repeated-measures ANOVA)")
quote(doc, 11, "n = 10 runs per model")
# Two models x 10 runs = 20 networks; error df 18 = 20 - 2 groups.
# Partial omega squared from F: df1 (F - 1) / (df1 (F - 1) + N).
N = 20
for F, printed in [(245.27, "0.912"), (114.05, "0.850")]:
    w = (F - 1) / ((F - 1) + N)
    print(f"F = {F}: partial omega^2 = {w:.4f} (printed {printed})")
print("Same design and formula: 0.850 is reproduced, 0.912 is not (0.924).")
