"""Reproduce the checks on Choi, "Combining language model embeddings and evolutionary rate covariation enhances
functional inference of proteins", bioRxiv 10.64898/2026.11.30.769728 (v1). Run: python verify.py
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from common import fetch_url, quote  # noqa: E402

doc = fetch_url("https://www.biorxiv.org/content/10.64898/2026.11.30.769728v1.full.pdf",
                "biorxiv-2026.11.30.769728v1.pdf",
                "f5a82eb35fb4de8ff3aca2e68eaff2155bdf37be79077b46966fa7fadccf5d9e")

print("1. Mammal genes analysed")
quote(doc, 5, "This resulted in a total of 17,933 genes analyzed for mammals and 10,911 genes analyzed for Drosophilidae")
quote(doc, 8, "and in mammals 8% (1,498 of 19,279) were not analyzed because they lacked an ortholog or a reliable alignment")
print(f"  19,279 - 1,498 = {19279 - 1498:,} analysed (p. 5 says 17,933); 19,279 - 17,933 = {19279 - 17933:,} not analysed")
print(f"  Drosophilidae for comparison: 13,953 - 3,042 = {13953 - 3042:,} (p. 5 says 10,911, consistent)")

print("\n2. ERC cluster categories")
quote(doc, 10, "The ERC network spanned 10,380 genes and gave 33 clusters of at least 10 genes with a total of 3,484 genes")
quote(doc, 11, "holding 66% of the genes clustered by ERC")
quote(doc, 11, "About a third of the clustered genes were in clusters classed as other (35%, 35% and 36%)")
quote(doc, 11, "Gene families and protein-type classes appeared only for ESP and")
n = 3484
fm = [k for k in range(n + 1) if round(100 * k / n) == 66]
ot = [k for k in range(n + 1) if round(100 * k / n) == 35]
print(f"  of {n:,} genes, 66% means {fm[0]:,}-{fm[-1]:,} and 35% means {ot[0]:,}-{ot[-1]:,}; "
      f"smallest sum {fm[0] + ot[0]:,} > {n:,}, so the two shares cannot both hold with only two categories")
