"""Check the gene named for Fig. 3M in "ATF4 influences endoplasmic reticulum dilation and mitochondria-ER contact
distance in response to DRP1 loss in skeletal muscle", bioRxiv 10.64898/2026.11.30.770280 (v1).

Run: python verify.py
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from common import fetch_url, quote  # noqa: E402

doc = fetch_url("https://www.biorxiv.org/content/10.64898/2026.11.30.770280v1.full.pdf",
                "biorxiv-2026.11.30.770280v1.pdf",
                "be44b086b1a3c0014b776f8c83a9f8e262c5fa489af165af553bfb3b7326d613")

print("Results (p. 5)")
quote(doc, 5, "We then measured transcripts encoding contact-site proteins. Hspa9 mRNA increased")
quote(doc, 5, "as did Marchf5 mRNA (Fig. 3M-N)")
quote(doc, 5, "protein 75 (GRP75)")
print("Fig. 3 legend (p. 27)")
quote(doc, 27, "BiP/GRP78 (H)")
quote(doc, 27, "Contact-site genes: Hspa5 (BiP/GRP78; M)")
print("  Panel M is Hspa9/GRP75 in the Results and Hspa5/BiP/GRP78 in the legend; Hspa5 is already panel H")
