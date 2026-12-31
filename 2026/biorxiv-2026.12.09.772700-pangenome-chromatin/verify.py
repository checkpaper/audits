"""Reproduce the check on Minkina, Mah-Som, Mallory et al., "Genetic drivers of chromatin variation across the human
pangenome", bioRxiv 10.64898/2026.12.09.772700 (v1).

1. The Methods define a 1,004 bp LTR13 consensus; Fig. 7c labels it "LTR13 (1006 bp)".
2. The Results cite Fig. 2c for repeat elements and Fig. 2d for promoters; the Fig. 2 legend has them the other way round.
3. Side note: SRA BioProject PRJNA1567339 (plasmid Fiber-seq data) has no public NCBI record yet.
Run: python verify.py
"""
import json
import pathlib
import sys
import urllib.request

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from common import fetch_url, quote  # noqa: E402

doc = fetch_url("https://www.biorxiv.org/content/10.64898/2026.12.09.772700v1.full.pdf",
                "biorxiv-2026.12.09.772700v1.pdf",
                "be76fca36d1de11372d24befa1be4a88cd1b192807da85805a7653912342324d")

print("1. Length of the LTR13 consensus")
quote(doc, 25, "alignment with MAFFT to define a 1,004 bp consensus sequence, which we refer to as the custom contig")
quote(doc, 25, "positions 4,065,142 to 4,066,145, 99.6% identity, 4 mismatches over 1,004 bp")
print(f"4,066,145 - 4,065,142 + 1 = {4066145 - 4065142 + 1} bp")
quote(doc, 40, "LTR13 (1006 bp)")
print()

print("2. Fig. 2 panel letters")
quote(doc, 5, "enriched at rRNA, satellite, and simple repeat elements (Fig. 2c)")
quote(doc, 5, "enriched at gene promoters relative to reference peaks (median of 30.9% versus 25.1%; Fig. 2d)")
quote(doc, 13, "c, Percent of peaks per haplotype (n = 76) within gene promoters")
quote(doc, 13, "d, Percent of peaks per haplotype (n = 76) lying in various repetitive element classes")
print("The text and the legend swap c and d.\n")

print("3. Data availability (side note, external lookup)")
quote(doc, 27, "LTR13 construct are available from SRA BioProject PRJNA1567339")
url = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=bioproject&retmode=json&term="
for acc in ["PRJNA1567339", "PRJNA730823"]:
    n = json.load(urllib.request.urlopen(url + acc, timeout=60))["esearchresult"]["count"]
    print(f"NCBI BioProject {acc}: {n} record(s)")
