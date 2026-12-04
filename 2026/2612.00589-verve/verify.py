"""Reproduce the check on VERVE, arXiv:2612.00589v1.

Run: python verify.py
"""
import pathlib
import re
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from common import fetch, page_text, quote  # noqa: E402

doc = fetch("2612.00589", "v1", "b9a822e58bee1f8478f14ad027e2efe7a292679777df0bb57295a24a2c4963d6")

print("Definitions")
quote(doc, 3, "We choose Accpaired to prevent models from exploiting")
quote(doc, 4, "Both questions are evaluated in separate contexts and scored with Eq. 2")
quote(doc, 18, "yielding a final set of 1,680 paired binary questions for VERVE-BINARY")
print("  Each pair is one GT=yes and one GT=no question, and a pair counts only if both are right.")
print("  So paired accuracy <= min(GT=yes, GT=no) and >= GT=yes + GT=no - 100.")

print("Table 13 (p. 25): Method, paired Avg/obj/attr/rel, GT=yes, GT=no, Macro")
t = page_text(doc, 25)
t = t[t.index("Table 13"):t.index("report model")]
rows = re.findall(r"(\+?[A-Za-z][\w.\-]*?(?:-[\w.]+)*)\s+((?:\d+\.\d\d\s+){6}\d+\.\d\d)", t[t.index("Gemini-3.7-Flash"):])
assert len(rows) == 16, len(rows)
bad = 0
for name, nums in rows:
    v = [float(x) for x in nums.split()]
    paired, yes, no, macro = v[0], v[4], v[5], v[6]
    assert abs((yes + no) / 2 - macro) <= 0.006, name
    flag = paired > min(yes, no) + 0.005
    bad += flag
    print(f"  {name:16s} paired {paired:6.2f}  GT=yes {yes:6.2f}  GT=no {no:6.2f}  {'paired > min: impossible' if flag else 'ok'}")
print(f"  {bad} of 16 rows report paired accuracy above min(GT=yes, GT=no)")
