"""Reproduce the check on Rodriguez-Polo, Cantoral Rebordinos, ..., Wang and Moris, "Cell fate emergence in
primate gastruloids mirrors primate embryo dynamics and enables endothelial co-development",
bioRxiv 10.64898/2026.12.16.773492 (v1).

1. Embryonic cells matched by the kNN projection: 18,729 (Results) vs 18,815 (Methods).
2. VEGF121/FGF2 window for the 144 h cultures: from 48 h onwards / 48 to 144 h (Results, Methods)
   vs between 48 and 72 h (Fig. 5l and Extended Data Fig. 10g captions).
3. Rendering: the PDF has characters with no glyph, drawn as boxes; on p. 4 both P values print as "10⁻¹" + box.
Run: python verify.py
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from common import fetch_url, page_text, quote  # noqa: E402

doc = fetch_url("https://www.biorxiv.org/content/10.64898/2026.12.16.773492v1.full.pdf",
                "biorxiv-2026.12.16.773492v1.pdf",
                "a9101e0fcf881f0dc1b3cae20d7a97351670db1427e0a062db5294381d0a4fea")

print("1. Embryonic cells matched to the human gastruloid cells (CS11 projection)")
quote(doc, 7, "identified 18,729 embryonic cells that matched one or more of the gastruloid cells")
quote(doc, 25, "In total, 26,449")
quote(doc, 25, "gastruloid cells were mapped to 18,815 unique embryonic cells")
print(f"Results 18,729 vs Methods 18,815: difference {18815 - 18729}.\n")

print("2. VEGF121/FGF2 supplementation in the 144 h cultures")
quote(doc, 12, "Gastruloids were cultured with or without additional VEGF and FGF supplementation")
quote(doc, 12, "from 48h onwards (Figure 5k)")
quote(doc, 18, "From 48 to 144")
quote(doc, 18, "either without additional growth")
quote(doc, 18, "factors or supplemented with VEGF121")
quote(doc, 29, "cultured in E6 medium alone or supplemented with VEGF121 and FGF2 between 48 and")
quote(doc, 29, "72h after aggregation, to assess endothelial cell progression")
quote(doc, 33, "gastruloids at 144h cultured in E6 medium alone or supplemented with VEGF121 and FGF2")
quote(doc, 33, "between 48 and 72h after aggregation")
print("Results and Methods: 48 h to 144 h. Fig. 5l (p. 29) and Extended Data Fig. 10g (p. 33): 48 h to 72 h.")

print("\n3. Characters the PDF cannot render (drawn as empty boxes)")
boxes = sum(page.get_text().count("\x00") for page in doc)
print(f"Characters with no glyph in the whole PDF: {boxes} (e.g. the narrow spaces in '144 h', '100 ng/ml', p. 18)")
p4 = page_text(doc, 4)
print("p. 4 as printed:", [p4[i - 22:i + 3] for i in range(len(p4)) if p4.startswith("10⁻¹\x00", i - 4)])
assert p4.count("p < 2.2 × 10⁻¹\x00") == 2
print("Both P values read 'p < 2.2 × 10⁻¹' followed by a box, i.e. p < 0.22 as printed (presumably 2.2 × 10⁻¹⁶).")
