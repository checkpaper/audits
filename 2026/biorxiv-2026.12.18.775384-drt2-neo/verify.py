"""Reproduce the check on Buyukyoruk, Wilkinson et al., "RNA-templated gene synthesis converges on membrane
depolarization for antiviral defense", bioRxiv 10.64898/2026.12.18.775384 (v1).

Recomputes the two percentages in the first paragraph of "Predicting NEO sequences from neoRNA template sequences".
Run: python verify.py
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from common import fetch_url, quote  # noqa: E402

doc = fetch_url("https://www.biorxiv.org/content/10.64898/2026.12.18.775384v1.full.pdf",
                "biorxiv-2026.12.18.775384v1.pdf",
                "0b4d7844e5fcbca1a2cdc5b914fa9c659a9f98142d625347da4227a813431fe6")

print("Results, p. 4 (the printed line numbers 94-96 fall inside these sentences)")
quote(doc, 4, "we analyzed 1,978 computationally")
quote(doc, 4, "and 94.7% (n =")
quote(doc, 4, "1,873) were divisible by three")
quote(doc, 4, "Of these, 93.7% (n = 1,856) lacked an in")

total, div3, no_stop = 1978, 1873, 1856
print(f"\n{div3}/{total} = {div3 / total:.1%} (printed 94.7%)")
print(f"{no_stop}/{div3} = {no_stop / div3:.1%} ('of these'; printed 93.7%)")
print(f"{no_stop}/{total} = {no_stop / total:.1%} (of all templates)")
print(f"93.7% of {div3} = {0.937 * div3:.0f}; 93.7% of {total} = {0.937 * total:.0f}")
