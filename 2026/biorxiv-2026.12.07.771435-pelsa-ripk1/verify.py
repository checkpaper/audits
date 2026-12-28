"""Reproduce the check on Bott, McGann et al., "A limited proteolysis pipeline for target deconvolution enables
intelligent data acquisition strategies and reveals dynamics of protein complex architecture",
bioRxiv 10.64898/2026.12.07.771435 (v1).

Compares two counts of RIPK1 peptides altered by Necrostatin-2: the 100 nM hit count on p. 4 and the
kinase-domain / outside split on p. 6. Run: python verify.py
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from common import fetch_url, quote  # noqa: E402

doc = fetch_url("https://www.biorxiv.org/content/10.64898/2026.12.07.771435v1.full.pdf",
                "biorxiv-2026.12.07.771435v1.pdf",
                "e22fa93fb14c0e6edaf027cdf0b8df1857c722ebfb77650ea225c8a14b599ecc")

print("Results, first section (p. 4)")
quote(doc, 4, "Treatment with 100 nM Necrostatin-2, an allosteric RIPK1 inhibitor, for example, produced a total of 18 "
              "significant peptide hits, 15 of which mapped to its primary target (Figure 1E)")
print("\nResults, kinase-domain section (p. 6)")
quote(doc, 6, "detected a total of 19 RIPK1 peptides in native lysates treated with Necrostatin-2")
quote(doc, 6, "All 13 peptides that localized to the kinase domain")
quote(doc, 6, "experienced a dose-dependent decrease compared to the DMSO control")
quote(doc, 6, "The 6 peptides that localized outside of the kinase domain")
quote(doc, 6, "were unaltered (Figure 3D-E and S5A-B)")

total, kinase, outside, hits_100nM = 19, 13, 6, 15
assert kinase + outside == total
max_altered = total - outside  # peptides described as altered at any dose
print(f"\nRIPK1 peptides: {kinase} in the kinase domain + {outside} outside = {total}")
print(f"Peptides described as altered at any dose: at most {max_altered}")
print(f"RIPK1 hits reported at 100 nM alone: {hits_100nM}")
print("Consistent" if hits_100nM <= max_altered else
      f"Inconsistent: {hits_100nM} hits at one dose exceed the {max_altered} RIPK1 peptides that changed at all")
