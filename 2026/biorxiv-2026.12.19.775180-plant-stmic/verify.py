"""Reproduce the check on Himmel, Carron et al., "Plant homologs of insect chemosensory receptors reveal structural
and functional variation", bioRxiv 10.64898/2026.12.19.775180 (v1).

1. The Fig. 4f caption gives "R2 < 0.25, P = 2.2 x 10^-16"; the panel prints R2 = 0.25, and 2.2e-16 is the floor
   that R prints for p-values (so "P < 2.2 x 10^-16").
2. References 40 and 63 are the same DeepLoc 2.1 paper.
Run: python verify.py
"""
import pathlib
import re
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from common import fetch_url, page_text, quote  # noqa: E402

doc = fetch_url("https://www.biorxiv.org/content/10.64898/2026.12.19.775180v1.full.pdf",
                "biorxiv-2026.12.19.775180v1.pdf",
                "f10bad22bc01f48ab990f95a3b5a4408fe4ee9e32c630ee5d21255e5ca9abd68")

print("1. Fig. 4f fit statistics")
quote(doc, 29, "The two are negatively correlated (R²< 0.25, P = 2.2 × 10⁻¹⁶; phylogenetically")
print("Fig. 4f itself (p. 28, image) prints 'R² =0.25'.")
print(f"2.2e-16 is the double-precision machine epsilon ({sys.float_info.epsilon:.3g}), the value below which "
      "R prints p-values as '< 2.2e-16'.\n")

print("2. Duplicate references")
ref40 = re.search(r"40\. (Ødum, M\. T\. et al\. DeepLoc 2\.1:.{0,160}?\(20\d\d\))", page_text(doc, 20)).group(1)
ref63 = re.search(r"63\. (Ødum, M\. T\. et al\. DeepLoc 2\.1:.{0,160}?\(20\d\d\))", page_text(doc, 21)).group(1)
# Drop the PDF line numbers that sit inside the reference text.
ref40, ref63 = (re.sub(r" \d{3,4} ", " ", r) for r in (ref40, ref63))
print("ref 40:", ref40)
print("ref 63:", ref63)
print("identical:", ref40 == ref63)
quote(doc, 14, "Membrane localization predictions were performed using the DeepLoc2.1 webserver40")
quote(doc, 37, "compartment63")
