"""Reproduce the checks on Öztel, De Kock, Zhou, Dixon, Schweitzer, Joiner & Wiener, "Movement Preferentially Enhances
Time Perception and Decision Making in ADHD", bioRxiv 10.64898/2026.12.11.773368 (v1).

Recomputes four printed statistics from the numbers printed next to them. Run: python verify.py
"""
import math
import pathlib
import sys

from scipy import stats

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from common import fetch_url, quote  # noqa: E402

doc = fetch_url("https://www.biorxiv.org/content/10.64898/2026.12.11.773368v1.full.pdf",
                "biorxiv-2026.12.11.773368v1.pdf",
                "afeeb883afe9f986a8592b73b1f3bf31e9a586d87ce8130addfa7b74d1c49eec")


def mw_p(u, n1, n2):
    """Two-sided Mann-Whitney p from U, normal approximation with continuity correction (no tie correction)."""
    mu, sd = n1 * n2 / 2, math.sqrt(n1 * n2 * (n1 + n2 + 1) / 12)
    return 2 * stats.norm.sf((abs(u - mu) - 0.5) / sd)


print("1. Corrective changes of mind (pp. 14-15)")
quote(doc, 5, "Our final participant pool included 20 controls")
quote(doc, 5, "and 21 ADHD participants")
quote(doc, 14, "Mann-Whitney U = 273, p=0.048, rank biserial correlation = -0.368")
quote(doc, 15, "U = 278.5, p=0.029, rank biserial correlation = -0.396")
quote(doc, 15, "U = 66.5, p=0.071")
for u, r in ((273, -0.368), (278.5, -0.396)):
    print(f"   U = {u}, r = {r}: n1*n2 = 2U/(1-r) = {2 * u / (1 - r):.0f} (21 x 19 = 399)")
for n1, n2 in ((21, 19), (21, 20)):
    print(f"   n = {n1}/{n2}: U = 273 -> p = {mw_p(273, n1, n2):.3f};  U = 66.5 -> p = {mw_p(66.5, n1, n2):.5f};"
          f"  U = 266.5 -> p = {mw_p(266.5, n1, n2):.3f}")

print("\n2. Partial eta squared for the duration effect on the Short/Long Distance Ratio (p. 11)")
quote(doc, 11, "F(2.437,90.154)=8.302, p<0.001 η2p=0.361")
f, d1, d2 = 8.302, 2.437, 90.154
eta = f * d1 / (f * d1 + d2)
print(f"   eta2p = F*df1 / (F*df1 + df2) = {eta:.3f}; eta2p = 0.361 needs F = {0.361 * d2 / (d1 * (1 - 0.361)):.1f}")

print("\n3. Duration effect on movement length (p. 12)")
quote(doc, 12, "ß = 0.003, SE - 9.64e-5, 95% CI = [0.0011 0.0049], p = 0.002")
b, se, lo, hi = 0.003, 9.64e-5, 0.0011, 0.0049
se_ci = (hi - lo) / 2 / 1.96
print(f"   SE implied by the CI: {se_ci:.2e}; z = b/SE_ci = {b / se_ci:.2f}, p = {2 * stats.norm.sf(b / se_ci):.4f}")
print(f"   with the printed SE {se:.2e}: CI = [{b - 1.96 * se:.4f} {b + 1.96 * se:.4f}], z = {b / se:.0f}")

print("\n4. Movement-split CV interaction: Results (p. 13) vs Figure 4 legend (p. 14)")
quote(doc, 13, "a marginal interaction with group [F(1,39)=4, p=0.053")
quote(doc, 14, "ADHD subjects exhibited a significantly larger increase in precision with movement than control subjects")
print(f"   F(1,39) = 4 -> p = {stats.f.sf(4, 1, 39):.4f}")
