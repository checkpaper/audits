"""Reproduce the check on O'Hara, Zhang, ..., Gilbert and Smith, "Empathic pain elicits brain-body state matching
in mice", bioRxiv 10.64898/2026.12.11.773035 (v1).

1. Fig. 3n,o (132 pairs): the caption gives rho = 0.88 at 0h and 0.68 at 4h; the Results give r = 0.86 at 4h; the
   Methods name Lin's CCC and Pearson correlation. |CCC| <= |Pearson r| always, so CCC 0.96 cannot go with r = 0.88.
2. Fig. 3f-w contrasts: Kenward-Roger degrees of freedom in the caption, Satterthwaite in the Methods.
Run: python verify.py
"""
import pathlib
import sys

import numpy as np

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from common import fetch_url, page_text, quote  # noqa: E402

doc = fetch_url("https://www.biorxiv.org/content/10.64898/2026.12.11.773035v1.full.pdf",
                "biorxiv-2026.12.11.773035v1.pdf",
                "fd724bbda401fcce409e35af78f3247678cbf8429ac27cfc4e6dc90cde24bdbf")

print("1. Correlation for the 132 highlighted pairs (Fig. 3n,o)")
quote(doc, 8, "At 0h, ρ = 0.88, Lin’s concordance correlation coefficient was 0.96")
quote(doc, 8, "at 4h ρ = 0.68, the concordance coefficient was 0.55")
quote(doc, 6, "concordance coefficient 0.55; r = 0.86")
quote(doc, 21, "agreement was summarized with Lin’s concordance correlation coefficient [77] and Pearson correlation")
print("4h: caption rho = 0.68, Results r = 0.86.")


def ccc(x, y):
    """Lin's concordance correlation coefficient (population moments)."""
    return 2 * np.cov(x, y, bias=True)[0, 1] / (x.var() + y.var() + (x.mean() - y.mean()) ** 2)


# CCC = r * C_b with 0 < C_b <= 1, so |CCC| <= |r|. Show it on random data rather than take it on trust.
rng = np.random.default_rng(0)
worst = -1.0
for _ in range(10000):
    # 132 correlated (x, y) points with random scales and offsets
    x, y = rng.normal(size=(2, 2)) @ rng.normal(size=(2, 132)) + rng.normal(size=(2, 1))
    worst = max(worst, abs(ccc(x, y)) - abs(np.corrcoef(x, y)[0, 1]))
print(f"max(|CCC| - |Pearson r|) over 10,000 random 132-point data sets: {worst:.2e} (never positive)")
print("0h: CCC 0.96 > rho 0.88, impossible if rho is the Pearson correlation named in the Methods.\n")

print("2. Degrees of freedom for the Fig. 3f-w contrasts")
quote(doc, 8, "two-sided t-tests with Kenward-Roger degrees of freedom")
quote(doc, 20, "Statistical analyses (mass cytometry)")
quote(doc, 20, "Degrees of freedom were estimated by the Satterthwaite approximation [74, 75]")
