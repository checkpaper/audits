"""Reproduce the check on Zhang et al., "A stratified benchmark reveals distinct short- and long-read
performance gradients within difficult genomic regions", bioRxiv 10.64898/2026.11.26.769538 (v1).

Run: python verify.py
"""
import pathlib
import re
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from common import fetch_url, quote  # noqa: E402

doc = fetch_url("https://www.biorxiv.org/content/10.64898/2026.11.26.769538v1.full.pdf",
                "biorxiv-2026.11.26.769538v1.pdf",
                "3a8b35485c24ae81e5a356fdc676e5cd3946258add480ca91d10d745088d17c1")

print("Text (p. 4) and Fig. 4 caption (p. 16)")
quote(doc, 4, "190,930 loci, while the short-read analysis included 170,930 loci.")
quote(doc, 16, "n is the number of loci. a,b All variant loci called from each platform.")
quote(doc, 16, "c,d LR-only loci, called from LR but not SR data")
quote(doc, 16, "e,f SR-only loci, called from SR but not LR data, computed in the same way.")

# Read each "(n=...)" label with its position, and assign it to the panel letter above-left of it.
page = doc[15]
words = page.get_text("words")
panels = {w[4]: (w[0], w[1]) for w in words if w[4] in "abcdef" and len(w[4]) == 1 and 200 < w[1] < 500}
labels = {}
for x0, y0, _, _, text, *_ in words:
    m = re.fullmatch(r"\(n=([\d,]+)\)", text)
    if not m:
        continue
    col = "ace" if x0 < panels["b"][0] else "bdf"
    letter = max((p for p in col if panels[p][1] < y0), key=lambda p: panels[p][1])
    labels.setdefault(letter, []).append(int(m.group(1).replace(",", "")))

print("\nFig. 4 n labels (first LR, then SR), SNP panels a, c, e:")
for p, name in zip("ace", ["all loci", "LR-only loci", "SR-only loci"]):
    print(f"  {p} {name:13s} LR n = {labels[p][0]:7,d}   SR n = {labels[p][1]:7,d}")

sr_all, lr_all = labels["a"][1], labels["a"][0]
sr_only = labels["e"][1]
print(f"\nSR-only loci are a subset of all SR loci: {sr_only:,} <= {sr_all:,}? {sr_only <= sr_all}")
shared = lr_all - labels["c"][0]
print(f"From the other panels: shared = {lr_all:,} - {labels['c'][0]:,} = {shared:,}; SR-only = {sr_all:,} - {shared:,} = {sr_all - shared:,}")
