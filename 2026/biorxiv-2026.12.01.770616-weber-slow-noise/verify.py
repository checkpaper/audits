"""Check the participant counts behind Fig. 4d in "Weber's law implies performance-limiting slow noise in evidence
accumulation", bioRxiv 10.64898/2026.12.01.770616 (v1).

Run: python verify.py
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from common import fetch_url, quote  # noqa: E402

doc = fetch_url("https://www.biorxiv.org/content/10.64898/2026.12.01.770616v1.full.pdf",
                "biorxiv-2026.12.01.770616v1.pdf",
                "99da1394095b0d2e408c6b281b26d3d843d8ef56a011d9f77a82db1f5bfa4982")

quote(doc, 30, "We tested 15 participants")
quote(doc, 10, "in 11 participants achieve overall better quantitative fit quality than the simple slow noise model (Fig. 4d)")
quote(doc, 43, "For 8 participants slow noise model has the lowest (best) score, those points overlap at 0")
print(f"  11 (fast noise better) + 8 (slow noise best) = {11 + 8} participants, but 15 were tested;"
      f" the Results imply slow noise is best for {15 - 11}, the figure notes say 8")
