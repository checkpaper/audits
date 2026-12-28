"""Reproduce the check on Lopez-Anido, de Oliveira Saad, McGibbon, Attenborough, Rawlinson, Reddien & Goodheart,
"The molecular underpinnings of a novel phagocyte in the nudibranch Berghia stephanieae", bioRxiv 10.64898/2026.12.18.774921 (v1).

Finds labels that differ between the main text, the figure legends, the Methods and the reference list. Run: python verify.py
"""
import pathlib
import re
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from common import fetch_url, page_text, quote  # noqa: E402

doc = fetch_url("https://www.biorxiv.org/content/10.64898/2026.12.18.774921v1.full.pdf",
                "biorxiv-2026.12.18.774921v1.pdf",
                "035f87c46fd56f5f08c84a792c930543df15be36547738692890052d0d7664e3")

print("1. Hmcn2: Results vs Figure 1 legend")
quote(doc, 7, "Hmcn2 (Hemicentin 2 [LOC144959451]) with HCR-FISH (Figure 1F)")
quote(doc, 8, "F HMCN2 (LOC144956125) expression in the distal ceras")

print("\n2. ManC: Results vs Figure 1 and Figure 5 legends")
quote(doc, 7, "ManC (mannose C [LOC144974393]) (Figure 1H, 1I)")
quote(doc, 8, "G ManC (LOC144974507) expression in the distal ceras")
quote(doc, 20, "E’’ ManC (LOC144974507) expression in clusters representing digestive tissues")

print("\n3. Figure 2A sample: legend vs Methods")
quote(doc, 11, "sample ID is bsILN8B")
quote(doc, 36, "For bsILN8A (Figure 2A)")

print("\n4. Citation numbers in the Methods vs the reference list")
quote(doc, 33, "Musser et al. 2021(109)")
quote(doc, 33, "Bump et al. 2026 (107)")
quote(doc, 37, "as specified in Goodheart et al. 2025 (113)")
quote(doc, 37, "and Goodheart et al. 2025 (115)")
quote(doc, 7, "Goodheart et al. 2025) (30)")
refs = " ".join(page_text(doc, p) for p in range(39, len(doc) + 1))
for n in (30, 55, 58, 107, 109, 113, 115):
    m = re.search(r"(?<![\d.:;(])%d\. ([A-Z][^,.]+)" % n, refs)
    print(f"   ref {n}: first author {m.group(1) if m else '?'}")
