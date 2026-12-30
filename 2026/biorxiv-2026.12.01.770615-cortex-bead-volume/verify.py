"""Reproduce the check on Lachuer, Vermeil, Jawahar, Girard, Gottardi, Brasselet, Mavrakis, du Roure, Heuvingh and Borghi,
"Intercellular adhesion triggers a mechanical transition in the actin cortex", bioRxiv 10.64898/2026.12.01.770615 (v1).

1. Methods, p. 23, l. 1231: the bead volume is written (4/3) pi r^2. The PDF draws small digits with private glyphs, so the
   script reads them from the same page: the subscripts of m1(B) and m2(B) give the glyphs for 1 and 2,
   and the exponent on r is the glyph used for the 2.
2. References: [44] = [70] and [58] = [94] are the same entries; [32] has given and family names swapped.
Run: python verify.py
"""
import pathlib
import re
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from common import fetch_url, page_text, quote  # noqa: E402

doc = fetch_url("https://www.biorxiv.org/content/10.64898/2026.12.01.770615v1.full.pdf",
                "biorxiv-2026.12.01.770615v1.pdf",
                "4c0e7d369a95567f09f68884c38d12c72b3b35dbcfbd306c1f4db4eb562afb13")


def spans(page):
    """(text, font size) of every span on a 1-indexed page, in reading order."""
    out = []
    for block in doc[page - 1].get_text("dict")["blocks"]:
        for line in block.get("lines", []):
            out += [(s["text"], s["size"]) for s in line["spans"]]
    return out


p23 = spans(24)  # printed page 23 is PDF page 24
texts = [t for t, _ in p23]
# Subscripts of m1(B) and m2(B): the small span right after each "m" (l. 1223 and 1227-1228).
line_m = [k for k, t in enumerate(texts) if t.strip().startswith("𝑚") and k + 1 < len(texts)]
m_subs = [texts[k + 1] for k in line_m if p23[k + 1][1] < 8]
one, two = m_subs[-2], m_subs[-1]
print(f"Glyphs for the subscripts of m1(B), m2(B): {one!r} = 1, {two!r} = 2")

k = next(k for k, t in enumerate(texts) if "the volume of the bead (" in t)
four, three, r, exp = texts[k + 1], texts[k + 2], texts[k + 4], texts[k + 5]
assert r == "𝜋𝑟", r
print(f"l. 1231 bead volume: ({four!r}/{three!r}) pi r^{exp!r}")
print(f"Exponent on r is the glyph for 2: {exp == two}")
quote(doc, 24, "the volume of the bead")
print("A volume is (4/3) pi r^3; (4/3) pi r^2 has units of area.\n")

print("References")
refs = " ".join(page_text(doc, n) for n in range(30, 36))
for a, b, head in ((44, 70, "Benjamin, J. M. et al. AlphaE-catenin regulates"),
                   (58, 94, "Martins, C. S. et al. Genetically encoded")):
    hits = [int(m.group(1)) for m in re.finditer(r"(\d+)\.\s+" + re.escape(head), refs)]
    print(f"[{a}] and [{b}] both read \"{head} ...\": entries found at {sorted(set(hits))}")
m = re.search(r"32\.\s+(Reda, B\., Alphée, M\., Julien, H\. & Olivia, du R\.)", refs)
print(f"[32] authors as printed: {m.group(1) if m else 'not found'}")
quote(doc, 1, "Julien Heuvingh")
print("Julien Heuvingh and Olivia du Roure are authors of this preprint (p. 1); [32] lists them as \"Julien, H.\" and "
      "\"Olivia, du R.\".")
