"""Reproduce the checks on "Dysregulation of the CeA-BNST pathway is associated with alcohol-induced
anxiety-like behaviors in female mice", bioRxiv 10.64898/2026.11.20.768212 (v1). Run: python verify.py
"""
import pathlib
import sys

from scipy import stats

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from common import fetch_url, quote  # noqa: E402

doc = fetch_url("https://www.biorxiv.org/content/10.64898/2026.11.20.768212v1.full.pdf",
                "biorxiv-2026.11.20.768212v1.pdf",
                "89c2aed5a5460313677ac3607d765bffddb13438afc4472bea95993c2855ae40")

print("1. Fig. 2Q legend: F and p")
quote(doc, 19, "main effect of approach, F(2,48) = 9.93, p = 0.03")
print(f"  F(2,48) = 9.93 gives p = {stats.f.sf(9.93, 2, 48):.6f}; p = 0.03 needs F = {stats.f.isf(0.03, 2, 48):.2f}")

print("\n2. Fig. 1W and 1Y legends: same statistic for two outcomes")
quote(doc, 17, "reduced time spent in state 2; 2-way ANOVA, treatment x state interaction, F(3,56) = 6.03, p = 0.001")
quote(doc, 17, "Y) CIE increased BNST signal during states 2 and 3, as well as when not in a state; treatment x state interaction effect, F(3,56) = 6.03, p = 0.001")
print(f"  F(3,56) = 6.03 gives p = {stats.f.sf(6.03, 3, 56):.4f}")

print("\n3. Direction of the oIPSC decay effect")
quote(doc, 8, "CIE reduced the decay rate of oIPSCs in this pathway in female but not male mice (Fig. 4E)")
quote(doc, 8, "CIE exposure speeds the decay of GABAAR-mediated synaptic currents driven by CeA inputs to the BNST in female mice")
quote(doc, 21, "Fig 4. CIE exposure speeds the decay of GABAA-R mediated synaptic currents")
