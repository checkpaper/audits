"""Recompute the Wilcoxon signed-rank tests in Haase Cox et al., "Phenotypic and molecular convergence of a
cancer-associated pigmentation trait in Xiphophorus evelynae", bioRxiv 10.64898/2026.11.25.769034 (v1).

Run: python verify.py
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from common import fetch_url, quote  # noqa: E402

doc = fetch_url("https://www.biorxiv.org/content/10.64898/2026.11.25.769034v1.full.pdf",
                "biorxiv-2026.11.25.769034v1.pdf",
                "9901f82cdf8f9cbea802f3dae7020b713376c653426a5f3a20e700ed56704266")

print("Results (p. 12) and Fig. 2 legend (p. 13) report the same two tests")
quote(doc, 12, "paired Wilcoxon signed-rank test: V = 12, p = 0.0171")
quote(doc, 12, "(V = 45, p = 0.00391)")
quote(doc, 13, "paired Wilcoxon signed-rank test: V = 7, p =")
quote(doc, 13, "(V = 45, p = 0.00391)")


def exact_p(v, n):
    """Exact two-sided p-value of the signed-rank statistic V with n pairs and no ties or zeros."""
    counts = [1]
    for k in range(1, n + 1):
        new = [0] * (len(counts) + k)
        for s, c in enumerate(counts):
            new[s] += c
            new[s + k] += c
        counts = new
    total = sum(counts)
    if v >= len(counts):
        return None
    return min(1.0, 2 * min(sum(counts[:v + 1]), sum(counts[v:])) / total)


for v, target, tol in [(12, 0.0171, 5e-5), (7, 0.0171, 5e-5), (45, 0.00391, 5e-6)]:
    fits = [n for n in range(5, 21) if (p := exact_p(v, n)) is not None and abs(p - target) <= tol]
    print(f"  V = {v}: n with exact p = {target}: {fits or 'none in 5-20'}"
          + (f" (p = {exact_p(v, fits[0]):.6f})" if fits else ""))
