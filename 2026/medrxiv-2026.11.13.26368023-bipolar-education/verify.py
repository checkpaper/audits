"""Reproduce the check on Madhavan, Demange, Ayorech, Hottenga, Bartels, Ystrom, Nivard and Akingbuwa, "Bipolar
Disorder and Education: Deciphering a Complex Relationship using Genetic and Sibling Differences in a Multi-cohort
Study", medRxiv 10.64898/2026.11.13.26368023 (v1).

Recomputes every "Females, n(%)" percentage in Table 1 (p. 10) from the count and the sample size printed above it,
then quotes the two hazard-percentage formulas on p. 13 and evaluates them for the hazard ratios given there.
Run: python verify.py
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from common import fetch_url, quote  # noqa: E402

doc = fetch_url("https://www.medrxiv.org/content/10.64898/2026.11.13.26368023v1.full.pdf",
                "medrxiv-2026.11.13.26368023v1.pdf",
                "2a708a2ed122944a184e7698e9a9d40f191b0c4ae11c5eac9fa0135af499c485")

print("Table 1, p. 10")
quote(doc, 10, "Table 1. Sample Characteristics.")
words = doc[9].get_text("words")


def row(y):
    """Words of the table row printed at height y, left to right, without the row label."""
    return [w for w in sorted(words, key=lambda w: w[0]) if abs(w[1] - y) < 2 and w[0] > 150]


label = {w[4]: w[1] for w in words if w[4] in ("Size,", "Females,")}
sizes = row(label["Size,"])
counts = row(label["Females,"] - 6)  # each cell prints the count on one line and "(xx.xx%)" just below
shares = row(label["Females,"] + 5)
assert len(sizes) == len(counts) == len(shares) == 10, (len(sizes), len(counts), len(shares))
columns = ["PGS and EA, MoBa + SSB, population", "PGS and EA, MoBa + SSB, siblings",
           "PGS and EA, UKB, population", "PGS and EA, UKB, siblings",
           "PGS and academic performance, MoBa + SSB, population", "PGS and academic performance, MoBa + SSB, siblings",
           "Academic performance and diagnosis, SSB, population", "Academic performance and diagnosis, SSB, siblings",
           "Academic performance and diagnosis, CBS, population", "Academic performance and diagnosis, CBS, siblings"]
bad = []
for name, n, k, s in zip(columns, sizes, counts, shares):
    assert abs(n[0] - k[0]) < 8, "count and sample size are not in the same column"
    total, females = int(n[4].replace(",", "")), int(k[4].replace(",", ""))
    printed = float(s[4].strip("(%)"))
    actual = 100 * females / total
    decimals = len(s[4].strip("(%)").partition(".")[2])
    ok = round(actual, decimals) == printed
    print(f"  {name:52s} {females:>7,} / {total:>9,} = {actual:6.2f}%   printed {s[4]:9s} {'ok' if ok else 'MISMATCH'}")
    if not ok:
        bad.append(name)

print("\nHazard percentages, p. 13")
quote(doc, 13, "The hazard percentage is calculated as (HR – 1) * 100.")
quote(doc, 13, "(HRW = 0.84, 95% CI [0.73, 0.96]), corresponding to a 19% higher hazards of diagnosis")
quote(doc, 13, "(calculated as ((1/HR) – 1 * 100) for HR less than 1)")
for hr in (0.84, 0.72):
    print(f"  HR = {hr}: ((1/HR) - 1 * 100) as printed = {(1 / hr) - 1 * 100:.1f};"
          f" ((1/HR) - 1) * 100 = {((1 / hr) - 1) * 100:.1f}")
quote(doc, 13, "(HRW = 0.72, 95% CI [0.61, 0.85]), corresponding")
quote(doc, 13, "to a 38% higher hazard of diagnosis per unit-SD decline in test score.")
print("  (0.72 is rounded; any HR from 0.715 to 0.725 gives 37.9% to 39.9%, so 38% is consistent)")

print(f"\nTable 1 mismatches: {bad or 'none'}")
