"""Reproduce the check on Gilchrist, Pentz, Karlsson, Libby and Lind, "Simultaneous exposure to multiple
antibiotics steers resistance evolution toward costly adaptations", bioRxiv 10.64898/2026.12.14.773870 (v1).

1. Fig. 1B (PA14): F = 16.214 with df = 1,14 gives P = 1.25e-3, not the printed 2.22e-3.
2. Mutation counts: the per-clone means (16 clones per group) imply about 192 mutations; the spectrum lists 181.
3. parS mexR double mutant: the 95% CI 0.905-1.002 includes 1, yet the Holm-adjusted P is 0.027.
Run: python verify.py
"""
import pathlib
import sys

from scipy.optimize import brentq
from scipy.stats import f

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from common import fetch_url, quote  # noqa: E402

doc = fetch_url("https://www.biorxiv.org/content/10.64898/2026.12.14.773870v1.full.pdf",
                "biorxiv-2026.12.14.773870v1.pdf",
                "e84f849df08a3e8f9cdcf9fe030c728a16fc4f85dab25cfd0f6bacf88d5d4ecd")

print("1. Growth-rate ANOVA, Fig. 1")
quote(doc, 6, "PAO1: F = 33.27, df = 1,14, P = 4.87 × 10-5")
quote(doc, 6, "(Fig. 1B, PA14: F =")
quote(doc, 6, "16.214, df = 1,14, P = 2.22 × 10-3")
print(f"PAO1: P(F(1,14) > 33.27) = {f.sf(33.27, 1, 14):.3g} (printed 4.87e-5, matches)")
print(f"PA14: P(F(1,14) > 16.214) = {f.sf(16.214, 1, 14):.3g} (printed 2.22e-3)")
print(f"P = 2.22e-3 needs F = {brentq(lambda x: f.sf(x, 1, 14) - 2.22e-3, 1, 100):.2f}\n")

print("2. Mutation totals")
quote(doc, 18, "There were eight replicate lines for each strain and treatment")
quote(doc, 9, "(mean 6.9 versus 5.1")
quote(doc, 9, "mutations per clone; two-way ANOVA, F₁,₂₈ = 5.66, P = 0.024)")
quote(doc, 9, "(mean 6.8 versus 5.2 mutations per clone,")
quote(doc, 9, "F₁,₂₈ = 4.88, P = 0.036)")
quote(doc, 9, "The mutation spectrum was dominated by 92 deletions followed by")
quote(doc, 9, "68 base pair substitutions and 21 insertions")
# 2 strains x 2 treatments x 8 lines = 32 clones (F df 1,28 = 32 - 4); each mean is over 16 clones.
for a, b in [(6.9, 5.1), (6.8, 5.2)]:
    lo, hi = 16 * (a + b - 0.1), 16 * (a + b + 0.1)
    print(f"16 x {a} + 16 x {b} = {16 * a + 16 * b:.0f} (rounding range {lo:.1f} to {hi:.1f})")
print(f"Spectrum: 92 + 68 + 21 = {92 + 68 + 21}\n")

print("3. Reconstructed parS mexR double mutant, Fig. 4A")
quote(doc, 12, "(0.95, 95% CI: 0.905–1.002, Holm-adjusted t-test P =0.027)")
print("The interval includes 1. A Holm-adjusted P is never below the raw P, so the raw P is at most 0.027;")
print("a 95% interval from the same t-test would then exclude 1.")
