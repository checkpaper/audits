# Bipolar disorder and education (medRxiv 2026.11.13.26368023): consistency check

Table 1 prints the female share of one sample as 48.08%; its own counts give 49.08%. A hazard-percentage formula on p. 13 has a misplaced bracket.

## Paper

- Title: Bipolar Disorder and Education: Deciphering a Complex Relationship using Genetic and Sibling Differences in a Multi-cohort Study
- medRxiv: [10.64898/2026.11.13.26368023v1](https://www.medrxiv.org/content/10.64898/2026.11.13.26368023v1) (the version checked, sha256 `2a708a2e…f499c485`)
- CheckPaper report: [checkpaper.app/r/pwev735cj5](https://checkpaper.app/r/pwev735cj5)

## Finding

1. Table 1 (p. 10), "Females, n(%)", Analysis 1, "Bipolar PGS and academic performance", MoBa + SSB population sample: 36,368 of N = 74,104 is printed as 48.08%. 36,368 / 74,104 = 49.08%. The other nine female percentages in the table all match their counts, including the sibling sample of the same analysis (9,354 / 19,091 = 49%).
2. p. 13: the percentage for hazard ratios below 1 is given as "((1/HR) – 1 * 100)". Read as printed, that is 1/HR − 100 (−98.8 for HR = 0.84). The 19% in the same sentence follows from ((1/HR) − 1) × 100, which matches the formula for HR above 1 earlier on the page, "(HR – 1) * 100".

Neither affects the estimates.

## Reproduce

```bash
pip install -r ../../requirements.txt
python verify.py
```

The script downloads medRxiv 10.64898/2026.11.13.26368023v1, checks its hash, recomputes every female percentage in Table 1 from the printed counts and sample sizes, and quotes and evaluates the two formulas on p. 13.

## Status

Asked the corresponding author by email on 2026-12-28.
