"""Reproduce the check on Gaynor, Conover & Wakeley, "Modeling genetic variation in partially-selfing
autotetraploids with double reduction, conditional on the population pedigree", bioRxiv 10.64898/2026.12.18.775368 (v1).

Builds the 21x21 matrix A from the non-zero entries printed in Supplement Section 1 (p. 44) and checks that every
row sums to one, as a transition probability matrix must. Run: python verify.py
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from common import fetch_url, quote  # noqa: E402

doc = fetch_url("https://www.biorxiv.org/content/10.64898/2026.12.18.775368v1.full.pdf",
                "biorxiv-2026.12.18.775368v1.pdf",
                "145fcc25ceee0f9fb6e1c9b5efcb3df9e966773b7a02208cafcc23f67f435a59")

print("Paper, Supplement Section 1")
quote(doc, 44, "The 21×21 transition probability matrix A")
quote(doc, 44, "A3,2 = A8,19 = s(1 −α)/12")
quote(doc, 44, "A8,9 = A8,19 = A9,9 = A9,15 = 2A3,2")
quote(doc, 44, "A3,3 = A3,4 = A8,8 = A9,8 = A9,16 = 4A3,2")
quote(doc, 44, "A3,20 = A8,21 = A9,18 = A9,21 = sα/4")


def matrix(s, a, a819):
    """Non-zero entries as printed on p. 44; a819 picks which of the two printed values A8,19 takes."""
    A = {}

    def put(cells, v):
        for c in cells:
            A[c] = v

    put([(1, 1)], s * (1 - a) ** 2 / 6)
    put([(1, 2)], (1 - s) * (1 - a) ** 2 / 9)
    put([(1, 3), (1, 4)], 4 * A[1, 2])
    put([(1, 8)], s * (4 * (1 - a) ** 2 / 9 + 2 * a * (1 - a) / 3))
    put([(1, 9)], A[1, 8] / 2)
    put([(1, 11)], 2 * (1 - s) * a * (1 - a) / 3)
    put([(1, 13)], 2 * A[1, 11])
    put([(1, 15)], s * a * (1 - a) / 3)
    put([(1, 16)], 2 * A[1, 15])
    put([(1, 18)], s * ((1 - a) ** 2 / 18 + a ** 2 / 4))
    put([(1, 19)], 2 * A[1, 18])
    put([(1, 20)], (1 - s) * a ** 2)
    put([(1, 21)], s * a ** 2 / 4)
    for j in (2, 3, 4, 11, 13, 20):
        A[2, j] = A[1, j] / (1 - s)
    a32 = s * (1 - a) / 12
    put([(3, 2)], a32)
    put([(3, 3), (3, 4), (8, 8), (9, 8), (9, 16)], 4 * a32)
    put([(3, 5), (8, 10), (9, 11)], (1 - s) * (1 - a) / 3)
    put([(3, 6), (8, 12), (9, 13)], 2 * A[3, 5])
    put([(3, 11), (8, 15)], s * (1 - a) / 12 + s * a / 4)
    put([(3, 13), (8, 16)], 2 * A[3, 11])
    put([(3, 14), (8, 17), (9, 20)], (1 - s) * a)
    put([(3, 20), (8, 21), (9, 18), (9, 21)], s * a / 4)
    put([(4, 2), (4, 20)], s ** 2 / 16)
    put([(4, 3), (4, 4), (4, 13)], 4 * A[4, 2])
    put([(4, 5), (4, 14)], s * (1 - s) / 2)
    put([(4, 6)], 2 * A[4, 5])
    put([(4, 7)], (1 - s) ** 2)
    put([(4, 11)], s ** 2 / 8)
    put([(5, 5), (10, 10), (11, 11), (15, 15), (18, 18)], (1 - a) / 3)
    put([(5, 6), (10, 12), (11, 13), (15, 16), (18, 19)], 2 * A[5, 5])
    put([(5, 14), (10, 17), (11, 20), (15, 21), (18, 21)], a)
    put([(6, 5), (6, 14), (12, 10), (12, 17), (13, 11), (13, 20), (16, 15), (16, 21), (19, 18), (19, 21)], s / 4)
    put([(6, 6), (12, 12), (13, 13), (16, 16), (19, 19)], 2 * A[6, 5])
    put([(6, 7), (12, 14), (13, 14), (16, 17), (19, 20)], 1 - s)
    put([(7, 7), (14, 14), (17, 17), (20, 20), (21, 21)], 1.0)
    put([(8, 9), (9, 9), (9, 15)], 2 * a32)
    A[8, 19] = a32 if a819 == "first" else 2 * a32
    return A


def row_sums(A):
    return {i: sum(v for (r, _), v in A.items() if r == i) for i in range(1, 22)}


s, a = 0.5, 1 / 6
print(f"\nRow sums at s = {s}, alpha = 1/6 (A8,19 printed twice: s(1-alpha)/12 in line 7, 2A3,2 = s(1-alpha)/6 in the last line)")
for which in ("last", "first"):
    sums = row_sums(matrix(s, a, which))
    bad = {i: round(v, 4) for i, v in sums.items() if abs(v - 1) > 1e-12}
    print(f"  A8,19 = {'s(1-alpha)/6 ' if which == 'last' else 's(1-alpha)/12'}: rows not summing to 1: {bad}")
    assert set(bad) == {8, 9}

print("\nClosed forms of the two deficits, checked on a grid of (s, alpha)")
for s in (0.1, 0.3, 0.5, 0.9):
    for a in (0.05, 1 / 6, 0.25):
        sums = row_sums(matrix(s, a, "last"))
        assert abs(sums[9] - (1 - s * a / 2)) < 1e-12
        assert abs(sums[8] - (1 - s * (1 - a) / 12)) < 1e-12
        assert all(abs(v - 1) < 1e-12 for i, v in sums.items() if i not in (8, 9))
        fixed = matrix(s, a, "last")
        fixed[8, 18], fixed[9, 19] = s * (1 - a) / 12, s * a / 2
        assert all(abs(v - 1) < 1e-12 for v in row_sums(fixed).values())
print("  row 9 = 1 - s*alpha/2;  row 8 = 1 - s(1-alpha)/12 (or 1 - s(1-alpha)/6 with the first A8,19)")
print("  all other 19 rows sum to 1 at every grid point")
print("  one repair that makes all 21 rows sum to 1: read the first A8,19 as A8,18, and add A9,19 = s*alpha/2")
