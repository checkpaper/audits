"""Recompute four reported statistics in Hill, Srokova and Ekstrom, "Environmental differentiation during
virtual navigation in the absence of entorhinal grid-like signals", bioRxiv 10.64898/2026.11.23.768598 (v1).

Run: python verify.py
"""
import pathlib
import sys

from scipy import stats

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from common import fetch_url, quote  # noqa: E402

doc = fetch_url("https://www.biorxiv.org/content/10.64898/2026.11.23.768598v1.full.pdf",
                "biorxiv-2026.11.23.768598v1.pdf",
                "07b6a4ec560285d4acbd3e9c6c60a26b01ed8611837f58de1266feca0ffdf99d")


def f_p(f, df2=23):
    return stats.f.sf(f, 1, df2)


def eta2p(f, df2=23):
    return f / (f + df2)


print("1. Source memory, p. 12")
quote(doc, 12, "(t(44) = 0.60, p = .146)")
print(f"  t(44) = 0.60: two-tailed p = {2 * stats.t.sf(0.60, 44):.3f}, one-tailed {stats.t.sf(0.60, 44):.3f}; "
      f"p = .146 needs |t| = {stats.t.isf(0.146 / 2, 44):.2f}")

print("2. LEC 4-fold, environment, p. 17")
quote(doc, 17, "(F(1, 23) = 0.05, p = .296, η²p = .002, BF₁₀ = 0.22)")
quote(doc, 17, "(F(1, 23) = 1.14, p = .296, η²p = .047")
print(f"  F(1,23) = 0.05: p = {f_p(0.05):.3f} (F rounded 0.045-0.055: {f_p(0.055):.3f}-{f_p(0.045):.3f}); "
      f"p = .296 is the MEC hemisphere p printed just before")

print("3. MEC 4-fold, environment, p. 17")
quote(doc, 17, "(F(1, 23) = 3.14, p = .090, η²p = .210)")
print(f"  F(1,23) = 3.14: p = {f_p(3.14):.3f}, partial eta² = {eta2p(3.14):.3f}; "
      f"eta² = .210 needs F = {0.210 * 23 / (1 - 0.210):.2f}")

print("4. ERC: one F, two Bayes factors")
quote(doc, 12, "(F(1, 23) = 3.26, p = .084, η²p = .124, BF10 = 1.77)")
quote(doc, 17, "(F(1, 23) = 3.26, p = .084, η²p = .124). The Bayesian analysis, however, did provide moderate evidence favoring a main effect of environment (BF10 = 4.93)")
print(f"  F(1,23) = 3.26: p = {f_p(3.26):.3f}, partial eta² = {eta2p(3.26):.3f} (both match). The 6-fold GridCAT test (p. 12)"
      " and the 4-fold pattern-similarity test (p. 17) report the same F, p and eta² with BF10 1.77 and 4.93.")
