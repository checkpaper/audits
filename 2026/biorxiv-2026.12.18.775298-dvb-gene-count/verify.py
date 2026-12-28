"""Reproduce the check on Syberg, Hall et al., "Discovery of a biosynthetic pathway for metabolic disease-associated
delta-valerobetaine by anaerobic human gut bacteria",
bioRxiv 10.64898/2026.12.18.775298 (v1).

Counts the genes named in the sentence that introduces the dvb cluster (Results, p. 12).
Run: python verify.py
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from common import fetch_url, quote  # noqa: E402

doc = fetch_url("https://www.biorxiv.org/content/10.64898/2026.12.18.775298v1.full.pdf",
                "biorxiv-2026.12.18.775298v1.pdf",
                "1b40a88476f19f3483ea29e2103227ca4083e8b77a4456d2de42562ab06722b3")

print("Results, p. 12")
quote(doc, 12, "consisted of six genes with high sequence identity, which we designate as dvbABCDEF")
quote(doc, 12, "This minimum gene cluster includes a transcriptional regulator, a transporter, a dehydrogenase, "
               "four OFOR subunits")
quote(doc, 12, "and a CoA ligase")

parts = {"transcriptional regulator": 1, "transporter": 1, "dehydrogenase": 1, "OFOR subunits": 4, "CoA ligase": 1}
print(f"\nGenes in the listed cluster: {' + '.join(map(str, parts.values()))} = {sum(parts.values())}")
print(f"Letters in dvbABCDEF: {len('ABCDEF')}")
print(f"Enzyme genes only (dehydrogenase, OFOR subunits, CoA ligase): {1 + 4 + 1}")
