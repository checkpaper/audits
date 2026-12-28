"""Reproduce the check on Li, Ren et al., "A contact chemosensory cue prevents futile mating by signaling sexual
immaturity", bioRxiv 10.64898/2026.12.15.774379 (v1).

Finds three places where the Methods and a figure legend or table describe the same experiment differently,
and recomputes the rates in Fig. S5A. Run: python verify.py
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from common import fetch_url, quote  # noqa: E402

doc = fetch_url("https://www.biorxiv.org/content/10.64898/2026.12.15.774379v1.full.pdf",
                "biorxiv-2026.12.15.774379v1.pdf",
                "05cdcfd6a5ebbcc59e14abfa2149f22c5cfa3470848efcc42a89671a30cc9b02")

print("1. Age of the males in the 2,4-DTBP two-trap assay")
quote(doc, 11, "Groups of 40 adult males (10-15-day-old) were introduced into the cage")
quote(doc, 23, "Behavioral responses of B. dorsalis to 2,4-DTBP as determined by a two-trap experiment")
quote(doc, 23, "Groups of 40 adult males (9-day-old) were introduced into the cage")

print("\n2. Replicates of the qRT-PCR check of the GR36a knockout")
quote(doc, 13, "Each experiment comprised 3 independent biological replicates and two technical replicates")
quote(doc, 21, "GR36a mutants showed no GR36a mRNA expression, as determined by qRT-PCR. n = 4")

print("\n3. CRISPR injection mix")
quote(doc, 13, "a mixture of 300 ng/μL sgRNAs and 300 ng/μL Cas9 protein")
quote(doc, 25, "Cas9 plasmid/sgRNA concentration (ng/μl)")
quote(doc, 25, "BdGr36a sgRNA/Cas9 300/450 153 62 40.50 40 64.50")
print(f"   Fig. S5A rates recompute: hatched 62/153 = {62 / 153:.2%}, pupated 40/62 = {40 / 62:.2%}")
