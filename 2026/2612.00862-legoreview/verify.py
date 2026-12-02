"""Check the high-priority share of reference findings in LegoReview, arXiv:2612.00862v1.

Run: python verify.py
"""
import pathlib
import re
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1]))
from common import fetch, page_text, quote  # noqa: E402

doc = fetch("2612.00862", "v1", "e16aa7f0fcb51a07cbc89e80572a65773c03387329878ed074629d1aa2eccc79")


def nums(s):
    return [int(x.replace(",", "")) for x in s.split()]


print("1. Text (Sec. 3.1, p. 5)")
quote(doc, 5, "High-priority findings (P0/P1) account for 32.4% of references")
quote(doc, 5, "78.2% are labeled supported, 7.4% opposed, and 14.4% uncertain")

print("2. Table 9 (p. 15), reference findings (defect): supported / opposed / uncertain")
t = page_text(doc, 15)
findings = nums(re.search(r"Supported Opposed Uncertain Findings ([\d,]+ [\d,]+ [\d,]+)", t).group(1))
high = nums(re.search(r"High-priority findings ([\d,]+ [\d,]+ [\d,]+)", t).group(1))
total, hp = sum(findings), sum(high)
print(f"  Findings {findings} -> total {total:,}")
print(f"  shares: " + ", ".join(f"{x / total:.1%}" for x in findings) + "  (text: 78.2%, 7.4%, 14.4%)")
print(f"  High-priority findings {high} -> total {hp:,} = {hp / total:.2%} of findings  (text: 32.4%)")
print(f"  32.4% of {total:,} = {0.324 * total:,.0f}; gap {0.324 * total - hp:,.0f}")
