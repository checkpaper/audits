# Phenotypic and molecular convergence of a cancer-associated pigmentation trait in Xiphophorus evelynae (bioRxiv 10.64898/2026.11.25.769034): consistency check

The Results and the Fig. 2 legend report the same Wilcoxon signed-rank test with V = 12 and V = 7. Only V = 12 gives the stated p = 0.0171.

## Paper

- Title: Phenotypic and molecular convergence of a cancer-associated pigmentation trait in Xiphophorus evelynae
- bioRxiv: [10.64898/2026.11.25.769034v1](https://www.biorxiv.org/content/10.64898/2026.11.25.769034v1) (the version checked, sha256 `9901f82c…6266`)
- CheckPaper report: [checkpaper.app/r/rfvc9bxn8m](https://checkpaper.app/r/rfvc9bxn8m)

## Findings

1. **Two V values for one test.** Results (p. 12, lines 459–461): "paired Wilcoxon signed-rank test: V = 12, p = 0.0171" for the first vs second time point. The Fig. 2 legend (p. 13, lines 474–476) reports the same comparison as "V = 7, p = 0.0171". The exact two-sided p-value is 0.01709 for V = 12 with 13 pairs; V = 7 gives p = 0.0171 for no number of pairs from 5 to 20, so the legend value looks like a typo.

The second test (V = 45, p = 0.00391, both places) matches only 9 pairs, all changing in the same direction (45 = 1 + … + 9). If fewer fish were measured at the third time point than at the first two, stating the numbers per comparison would make this clear.

## Reproduce

```bash
pip install -r ../../requirements.txt
python verify.py
```

The script uses the bioRxiv v1 PDF (place it in `.cache/` if the download is blocked), checks its hash, quotes both passages and computes exact signed-rank p-values for n = 5–20.

## Status

Emailed the corresponding authors (Haase Cox, Aguillón, Schumer) on 2026-12-04.

## Author response

None yet.
