"""Check three numbers in "Integrative structural biology of a giant marine virus" (PkV-RF02),
bioRxiv 10.64898/2026.11.16.766480 (v1).

Run: python verify.py
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from common import fetch_url, quote  # noqa: E402

doc = fetch_url("https://www.biorxiv.org/content/10.64898/2026.11.16.766480v1.full.pdf",
                "biorxiv-2026.11.16.766480v1.pdf",
                "be28ebf8441bb88c3ae4cb7cfc8cad2afd02f97973c34cfba3dbb7e2eaefd799")

print("1. Fig. 6f legend (p. 43)")
quote(doc, 43, "passed the pLDDT cutoff of >50 (62 out of 145), and 93% of them satisfied distance")
quote(doc, 43, "Most inter-protein cross-links")
print(f"  62/145 = {62 / 145:.1%}, a minority")
near = [(k, 100 * k / 62) for k in range(55, 62)]
print("  k/62 near 93%: " + ", ".join(f"{k}/62 = {v:.1f}%" for k, v in near if 90 <= v <= 96)
      + f"; none rounds to 93% (needs 92.5-93.5)")
assert not any(92.5 <= v < 93.5 for _, v in near)

print("2. Glycosylated MCPv1 residues")
quote(doc, 6, "(Ser357, Ser366, Thr380, Ser382)")
quote(doc, 13, "MCPv1 residues S357/S366/T380/S382")
quote(doc, 14, "Glycans associated to the combined T357/T366 and T380/S382 sites")
print("  Residues 357 and 366 are serines on pp. 6 and 13 and threonines on p. 14")
