# Combination antibiotic treatment and costly resistance in P. aeruginosa (bioRxiv 2026.12.14.773870): consistency check

For PA14, the printed F statistic and P value for the growth-rate comparison do not match each other. The per-clone mutation means imply about 192 mutations, while the mutation spectrum adds up to 181. For the parS mexR double mutant, the 95% confidence interval includes 1, yet the Holm-adjusted P is 0.027.

## Paper

- Title: Simultaneous exposure to multiple antibiotics steers resistance evolution toward costly adaptations
- bioRxiv: [10.64898/2026.12.14.773870v1](https://www.biorxiv.org/content/10.64898/2026.12.14.773870v1) (the version checked, sha256 `e84f849d…88d5d4ecd`)
- CheckPaper report: [checkpaper.app/r/baphrrbj5z](https://checkpaper.app/r/baphrrbj5z)

Pages below are PDF pages.

## Findings

1. Growth-rate ANOVA (Fig. 1, p. 6). For PAO1, "F = 33.27, df = 1,14, P = 4.87 × 10-5" is consistent: F(1,14) = 33.27 gives P = 4.87e-5. For PA14, "F = 16.214, df = 1,14, P = 2.22 × 10-3" is not: F(1,14) = 16.214 gives P = 1.25e-3, and P = 2.22e-3 needs F = 13.95. Either the F or the P value seems to be from a different fit. The Fig. 1B bracket (\*\*, P < 0.01) holds either way.
2. Mutation totals (p. 9). There were "eight replicate lines for each strain and treatment" (p. 18), so each of the two means in a comparison covers 16 clones (the F₁,₂₈ tests fit 32 clones). "Mean 6.9 versus 5.1 mutations per clone" and "mean 6.8 versus 5.2" both imply 16 × 12 = 192 mutations (190.4 to 193.6 allowing for rounding). The spectrum, "92 deletions followed by 68 base pair substitutions and 21 insertions", adds up to 181, 11 fewer. If other event types make up the difference, the text does not name them.
3. parS mexR double mutant (Fig. 4A, p. 12). The text gives "0.95, 95% CI: 0.905–1.002, Holm-adjusted t-test P =0.027". The interval includes 1. A Holm-adjusted P is never smaller than the raw P, so the raw P is at most 0.027, and a 95% interval from the same t-test would exclude 1.

## Reproduce

```bash
pip install -r ../../requirements.txt
python verify.py
```

The script downloads bioRxiv 10.64898/2026.12.14.773870v1, checks its hash, quotes the sentences above, computes the P values from the F statistics and adds up the mutation counts.

## Status

Asked the corresponding author by email on 2027-01-01.

## Author response

None yet.
