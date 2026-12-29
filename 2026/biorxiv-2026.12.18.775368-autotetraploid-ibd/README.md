# Partially-selfing autotetraploids with double reduction (bioRxiv 2026.12.18.775368): consistency check

Supplement Section 1 (p. 44) lists the non-zero entries of the 21×21 transition probability matrix A. As printed, rows 8 and 9 do not sum to one, and A8,19 is given two different values.

## Paper

- Title: Modeling genetic variation in partially-selfing autotetraploids with double reduction, conditional on the population pedigree
- bioRxiv: [10.64898/2026.12.18.775368v1](https://www.biorxiv.org/content/10.64898/2026.12.18.775368v1) (the version checked, sha256 `145fcc25…5a59`)
- Code: [mgaynor1/AutoCoal](https://github.com/mgaynor1/AutoCoal)
- CheckPaper report: [checkpaper.app/r/qewhxbjff7](https://checkpaper.app/r/qewhxbjff7)

## Findings

1. **A8,19 is assigned twice.** Line 7 of the list gives "A3,2 = A8,19 = s(1 −α)/12". The last line gives "A8,9 = A8,19 = A9,9 = A9,15 = 2A3,2", which is s(1 − α)/6.
2. **Rows 8 and 9 do not sum to one.** Row 9 sums to 1 − sα/2 (0.9583 at s = 0.5, α = 1/6). Row 8 sums to 1 − s(1 − α)/12 if A8,19 takes the last value (0.9653), or 1 − s(1 − α)/6 if it takes the first (0.9306). The other 19 rows sum to one.

One repair that makes every row sum to one is to read the first A8,19 as A8,18 and to add A9,19 = sα/2. We have not checked this against the authors' Mathematica notebook. Eqs. (20)-(24) in the main text are not affected; the issue is only that the printed matrix cannot be used as written.

## Reproduce

```bash
pip install -r ../../requirements.txt
python verify.py
```

The script downloads bioRxiv 10.64898/2026.12.18.775368v1, checks its hash, finds the printed entries on p. 44, builds A from them, and prints the row sums at s = 0.5, α = 1/6 and on a grid of (s, α).

## Status

Asked the corresponding author by email on 2026-12-26.

## Author response

2026-12-29, John Wakeley by email: both are typos. The suggested fix (A8,18 in place of the first A8,19, and A9,19 = sα/2) is correct and matches autotetraploidIBDmarg.nb. It will be corrected in the next version.
