"""Reproduce the checks on Marshall et al., "Common early-life exposure of the colorectal epithelium to the
microbiome-derived mutagen colibactin", bioRxiv 10.64898/2026.11.16.766949 (v1). Run: python verify.py
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from common import fetch_url, quote  # noqa: E402

doc = fetch_url("https://www.biorxiv.org/content/10.64898/2026.11.16.766949v1.full.pdf",
                "biorxiv-2026.11.16.766949v1.pdf",
                "cf1c8d59ef50cec0ca4872f8f616585f2a3612e0428bdc3020f9ad11b9843531")

print("1. Number of colibactin-positive biopsies")
quote(doc, 4, "exhibited colibactin mutagenesis in at least one colon biopsy (67 biopsies were colibactin")
quote(doc, 5, "Amongst colibactin positive biopsies, 59% (n=39 biopsies of 66) showed SBS88/ID18")
print(f"  39/66 = {39 / 66:.1%} (matches 59%); 39/67 = {39 / 67:.1%}")

print("\n2. IBD vs non-IBD signature burdens: three intervals printed upper bound first")
quote(doc, 4, "(SBS1: 67 mutations 95% CI [108, 26], p")
quote(doc, 4, "value=0.002; SBS5: 35 mutations 95% CI [68, 2], p-value=0.044; SBS18: 47 mutations 95%")
quote(doc, 4, "CI [73, 21], p-value=0.001)")
for name, est, a, b in [("SBS1", 67, 108, 26), ("SBS5", 35, 68, 2), ("SBS18", 47, 73, 21)]:
    print(f"  {name}: estimate {est}, interval [{a}, {b}]: lower bound > upper bound; "
          f"read as [{b}, {a}] it is centred at {(a + b) / 2:g}")

print("\n3. Unit of the total ID difference")
quote(doc, 4, "total ID mutation burdens (3.9 mutations/year 95% CI [-4.9, 12.7] p-value=0.398")
quote(doc, 4, "and SBS18 total mutation burdens per crypt")
print("  the neighbouring SBS differences are burdens per crypt; the ID difference is given in mutations/year")
