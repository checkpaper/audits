"""Reproduce the check on SIA: Selective Image Analogy, arXiv:2611.33894v1.

Run: python verify.py
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from common import fetch, quote  # noqa: E402

doc = fetch("2611.33894", "v1", "0ff3a713fb26915f2ea1aa88394f407245517637434eb7a81f23bdd1333311fd")

print("Text-baseline user study (Supp. B, p. 13; Table 4, p. 12)")
quote(doc, 13, "We collect responses from 20 participants over 8 examples.")
quote(doc, 13, "is chosen as the best overall result in 65.4% of trials, compared with 30.1% for Text Only and 4.4% for Full Transfer + Removal.")
quote(doc, 12, "Text Only 7.00 30.1 Full Transfer + Removal 5.78 4.4 SIA (Ours) 8.86 65.4")

n = 20 * 8
print(f"\n{n} trials; each share must be k / {n}")
for name, v in [("SIA", 65.4), ("Text Only", 30.1), ("Full Transfer + Removal", 4.4)]:
    k = round(v * n / 100)
    near = ", ".join(f"{j}/{n} = {100 * j / n:.2f}%" for j in (k - 1, k, k + 1) if round(100 * j / n, 1) != v)
    ok = any(round(100 * j / n, 1) == v for j in (k - 1, k, k + 1))
    print(f"  {name:24s} {v:.1f}%  fits: {ok}" + ("" if ok else f"  (neighbours {near})"))
fits = [m for m in range(1, 400) if all(any(round(100 * j / m, 1) == v for j in range(m + 1)) for v in (65.4, 30.1, 4.4))]
print(f"  smallest trial count that fits all three: {fits[0]}")
