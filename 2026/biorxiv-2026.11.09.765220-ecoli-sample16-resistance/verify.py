"""Reproduce the check on Moran and Hall, "Persistence of commensal Escherichia coli strains and plasmid transfer
in a healthy adult", bioRxiv 10.64898/2026.11.09.765220 (v1).

1. Sample 16: the Results (ll. 246-251) give 55 resistant and 45 sensitive isolates; Table S1 (p. 28) gives the
   sensitive 24-S8 as 55.0% and the resistant 24-S8R as 45.0%.
2. Chromosome sizes: "4.71 - 4.89 Mbp" in the Results (l. 272); Table 1 (p. 11) lists 4,970,131 bp for 24-R3.
3. Question: 140,874 + 777 - 258 = 141,393 bp, not the 141,409 bp given for pCESC3-v2 (ll. 436-438).
Run: python verify.py
"""
import pathlib
import re
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from common import fetch_url, page_text, quote  # noqa: E402

doc = fetch_url("https://www.biorxiv.org/content/10.64898/2026.11.09.765220v1.full.pdf",
                "biorxiv-2026.11.09.765220v1.pdf",
                "8ac8f2b9f789c044df077733b940697f1385632953be97a6deae71d3921c1bdf")

print("1. Sample 16, resistant vs sensitive isolates")
quote(doc, 10, "In sample 16 (day 548), 55/100 isolates were resistant to ApSmSuTp")
quote(doc, 10, "The remaining 45 isolates in")
quote(doc, 10, "sample 16 were antibiotic sensitive")
s1 = page_text(doc, 28)
m = re.search(r"16 548 [\d.]+ x 10\d+ (\S+) \d+ 11 A 24-S8 ([\d.]+) (\S+) \d+ 11 A 24-S8R ([\d.]+)", s1)
print(f"Table S1, sample 16: 24-S8 phenotype {m.group(1)!r} = {m.group(2)}%; 24-S8R phenotype {m.group(3)!r} = {m.group(4)}%")
print("Text: resistant 55, sensitive 45. Table S1: resistant 45.0%, sensitive 55.0%.\n")

print("2. Chromosome size range")
quote(doc, 10, "Each genome contained a chromosome (4.71 - 4.89 Mbp)")
rows = re.findall(r"(24-S\d+R?|24-R\d) (\d+) (?:A|B2|D) \d+ ([\d,]+) chromosome", page_text(doc, 11))
sizes = [(strain, sample, int(bp.replace(",", ""))) for strain, sample, bp in rows]
for strain, sample, bp in sizes:
    flag = "  <- outside 4.71-4.89 Mbp" if not 4.705e6 <= bp < 4.895e6 else ""
    print(f"  {strain:<7} sample {sample:>2}: {bp:,} bp{flag}")
print(f"{len(sizes)} genomes; chromosomes span {min(b for *_, b in sizes) / 1e6:.2f} - {max(b for *_, b in sizes) / 1e6:.2f} Mbp.\n")

print("3. pCESC3-v2 size (question)")
quote(doc, 18, "Relative to the 140,874 bp pCESC3 carried by 24-S1, the 141,409 bp pCESC3-v2 in 24.8-S7")
quote(doc, 18, "had an additional 777 bp immediately adjacent to a copy of insertion sequence IS1 and lacked")
quote(doc, 18, "a 258 bp backbone segment")
print(f"140,874 + 777 - 258 = {140874 + 777 - 258:,} bp; stated 141,409 bp; difference {141409 - (140874 + 777 - 258)} bp.")
