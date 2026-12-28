# SL-TMT-PELSA limited proteolysis pipeline (bioRxiv 2026.12.07.771435): consistency check

The Results give two counts of RIPK1 peptides altered by Necrostatin-2 that cannot both hold as written: 15 RIPK1 hits at 100 nM alone (p. 4), but only 13 RIPK1 peptides that changed at any dose (p. 6).

## Paper

- Title: A limited proteolysis pipeline for target deconvolution enables intelligent data acquisition strategies and reveals dynamics of protein complex architecture
- bioRxiv: [10.64898/2026.12.07.771435v1](https://www.biorxiv.org/content/10.64898/2026.12.07.771435v1) (the version checked, sha256 `e22fa93f…99ecc`)
- CheckPaper report: [checkpaper.app/r/q897fznhfs](https://checkpaper.app/r/q897fznhfs)

## Finding

1. **p. 4:** "Treatment with 100 nM Necrostatin-2 … produced a total of 18 significant peptide hits, 15 of which mapped to its primary target (Figure 1E)."
2. **p. 6:** "We detected a total of 19 RIPK1 peptides … All 13 peptides that localized to the kinase domain … experienced a dose-dependent decrease … The 6 peptides that localized outside of the kinase domain … were unaltered (Figure 3D-E and S5A-B)."

If the 6 peptides outside the kinase domain are unaltered, at most 13 of the 19 RIPK1 peptides changed at any dose, so 100 nM alone cannot give 15 RIPK1 hits. Both sections use the same hit rule (adjusted p ≤ 0.05 and fold change ≥ 1.5, p. 18 and Fig. 1D legend). Either one count is off, or the 15 hits on p. 4 are counted in a different unit from the 19 peptides on p. 6 (for example per precursor), which the text does not say.

## Reproduce

```bash
pip install -r ../../requirements.txt
python verify.py
```

The script downloads bioRxiv 10.64898/2026.12.07.771435v1, checks its hash, finds the quoted sentences on pp. 4 and 6, and compares the two counts.

## Status

Asked the corresponding author by email on 2026-12-28.

## Author response

None yet.
