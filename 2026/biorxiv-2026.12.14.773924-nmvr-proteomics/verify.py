"""Reproduce the check on Baniecki, Jean-Beltran et al., "Proteomic Markers of Nirmatrelvir-Ritonavir Response and
Severe COVID-19 Progression", bioRxiv 10.64898/2026.12.14.773924 (v1).

1. Table S1: the EPIC-SR serostatus rows add up to 320, not to the 307 participants analysed; without the N/A row
   (13, the same count as in EPIC-HR) they add up to 307.
2. The Fig. 1 legend gives EPIC-HR placebo n = 1,044; with NMV-r n = 1,049 that is 2,093, while the Methods give 2,113.
3. Clinical laboratory population: 1,910 and 602 in the Results vs 2,091 and 631 in Table S1.
4. EPIC-HR is called "immunologically naive", while Table S1 lists 618 of its 1,092 participants as anti-S and/or
   anti-N IgG positive.
Run: python verify.py
"""
import pathlib
import re
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from common import fetch_url, quote  # noqa: E402

doc = fetch_url("https://www.biorxiv.org/content/10.64898/2026.12.14.773924v1.full.pdf",
                "biorxiv-2026.12.14.773924v1.pdf",
                "4caef5e959eb856ca3a7aff491c677c09213da3fce78a4791b21aa734bd2ec36")

# Table S1 (p. 55): signs are separate tokens, so read the raw text (page_text would join "-" line ends).
table = " ".join(doc[54].get_text().split())
rows = re.findall(r"N/A N/A (\d+) - - (\d+) - \+ (\d+) \+ - (\d+) \+ \+ (\d+)", table)
assert len(rows) == 2, rows
hr, sr = [list(map(int, r)) for r in rows]

print("1. Table S1 serostatus rows (N/A, S-N-, S-N+, S+N-, S+N+)")
quote(doc, 6, "proteomic data were available for 1,092 participants in EPIC-HR (544 NMV-r; 548 placebo) "
              "and 307 participants in EPIC-SR (150 NMV-r; 157 placebo)")
print(f"EPIC-HR {hr}: sum {sum(hr)} (1,092 analysed)")
print(f"EPIC-SR {sr}: sum {sum(sr)} (307 analysed); without N/A {sum(sr[1:])}\n")

print("2. EPIC-HR group sizes before Olink QC")
quote(doc, 33, "EPIC-HR randomization high-risk adults (NMV-r, n-1,049; placebo, n=1,044)")
quote(doc, 39, "EPIC-HR: 2,113; EPIC-SR: 738")
print(f"1,049 + 1,044 = {1049 + 1044}, not 2,113. Fig. 1a (p. 48, image) shows placebo n=1064: "
      f"1,049 + 1,064 = {1049 + 1064}.")
quote(doc, 33, "(NMV-r, n=374; placebo, n=364) all passed QC")
print("The same legend says all 738 EPIC-SR participants passed QC; 307 were analysed.\n")

print("3. Clinical laboratory population")
quote(doc, 6, "clinical laboratory data were available for 1,910 EPIC-HR participants (942 NMV-r; 968 placebo) "
              "and 602 EPIC-SR participants (302 NMV-r; 300 placebo)")
quote(doc, 55, "Clinical Labs Assessment")
quote(doc, 55, "2091 participants (1038 NVM-r; 1053 Pbo) cardiovascular disease (n=677)")
quote(doc, 55, "631 vaccinated high-risk participants (317 NVM-r; 314 Pbo)")
print(f"Results: {942 + 968} and {302 + 300}; Table S1: {1038 + 1053} and {317 + 314}.\n")

print("4. Baseline antibodies in EPIC-HR")
quote(doc, 2, "immunologically naïve (EPIC-HR, n=1092)")
print(f"Table S1, EPIC-HR: anti-S and/or anti-N IgG positive {sum(hr[2:])} of {sum(hr)}; "
      f"double negative {hr[1]}; N/A {hr[0]}.")
