"""Reproduce the check on Panagaki, Sarcani, Flores Vazquez and Montejo-Kovacevich, "editha: a low-cost, no-code
workflow for digitising written biodiversity records with vision-language models", bioRxiv 10.64898/2026.12.21.775822 (v1).

Lists every Ultralytics citation in the text and every Ultralytics entry in the reference list.
Run: python verify.py
"""
import pathlib
import re
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from common import fetch_url, page_text, quote  # noqa: E402

doc = fetch_url("https://www.biorxiv.org/content/10.64898/2026.12.21.775822v1.full.pdf",
                "biorxiv-2026.12.21.775822v1.pdf",
                "e625793b16e6a0c169c2224eef89ed948d9a1d9d02632ac44778f715a7aaef1a")

print("Section 2.3, p. 7")
quote(doc, 7, "Accuracy was measured as mAP50–95, which rewards both finding each label and drawing its box tightly "
              "(Ultralytics, 2024d)")
print("References, p. 24")
quote(doc, 24, "Ultralytics. (2024a). Ultralytics YOLOv8 documentation.")
quote(doc, 24, "Ultralytics. (2024b). Mean average precision (mAP).")

cited, listed = set(), set()
for n in range(1, len(doc) + 1):
    text = page_text(doc, n)
    cited |= set(re.findall(r"Ultralytics, (2024[a-z])", text))
    listed |= set(re.findall(r"Ultralytics\. \((2024[a-z])\)", text))
print(f"\nCited in the text: {sorted(cited)}")
print(f"In the reference list: {sorted(listed)}")
print(f"Cited but not listed: {sorted(cited - listed)}; listed but never cited: {sorted(listed - cited)}")
