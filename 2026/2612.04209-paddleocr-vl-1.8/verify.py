"""Reproduce the check on PaddleOCR-VL-1.8, arXiv:2612.04209v1.

Run: python verify.py
"""
import pathlib
import re
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from common import fetch, page_text, quote  # noqa: E402

doc = fetch("2612.04209", "v1", "084cfb6d1c9cc19fdd2968f96eb878504b28f3825a4050e8bc433f518f8ed50a")

quote(doc, 18, "Languages are grouped into the benchmark’s Latin (9) and non-Latin (8) script groups")
quote(doc, 18, "leads both script groups (Latin 90.93, non-Latin 91.80)")

NUM = r"((?:\d+\.\d\d\s+){%d}\d+\.\d\d)"


def table(page, start, end, n):
    t = page_text(doc, page)
    t = t[t.index(start):t.index(end)]
    t = re.sub(r"(Specialized OCR and document-parsing models|General-purpose multimodal models|PaddleOCR-VL series)", " ", t)
    return {m.group(1).strip(): [float(x) for x in m.group(2).split()]
            for m in re.finditer(r"([A-Za-z][\w .\-]*?)\s+" + NUM % (n - 1), t)}


t4 = table(19, "DeepSeek-OCR 2", "(87.59", 9)          # All Digital Photo Text Formula Table ReadOrder Latin NonLatin
t16 = table(36, "MiniCPM-OCR 1.0", "Table 17", 8)      # ZH ZH-CHT JP KO AR HI TH RU
p37 = page_text(doc, 36) + " " + page_text(doc, 37)
t17_text = p37[p37.index("Table 17"):]
t17 = {m.group(1).strip(): [float(x) for x in m.group(2).split()]
       for m in re.finditer(r"([A-Za-z][\w .\-]*?)\s+" + NUM % 8, re.sub(r"(Specialized OCR and document-parsing models|General-purpose multimodal models|PaddleOCR-VL series)", " ", t17_text[t17_text.index("MiniCPM"):]))}
common_models = [m for m in t4 if m in t16 and m in t17]
print(f"Table 4 rows matched in Tables 16 and 17: {len(common_models)}")
n7 = n8 = nl = 0
for m in common_models:
    nonlatin = t4[m][8]
    v = t16[m]
    mean8 = sum(v) / 8
    mean7 = (sum(v) - v[1]) / 7
    lat = sum(t17[m]) / 9
    n7 += abs(mean7 - nonlatin) <= 0.006
    n8 += abs(mean8 - nonlatin) <= 0.006
    nl += abs(lat - t4[m][7]) <= 0.006
    if m.startswith("PaddleOCR-VL-1.8"):
        print(f"  {m}: Non-Latin {nonlatin}; mean of 7 without ZH-CHT {mean7:.2f}; mean of all 8 {mean8:.2f} (ZH-CHT {v[1]})")
print(f"  Non-Latin = mean of 7 languages without ZH-CHT: {n7}/{len(common_models)} rows; = mean of all 8: {n8}/{len(common_models)}")
print(f"  Latin = mean of the 9 Latin languages: {nl}/{len(common_models)} rows")
