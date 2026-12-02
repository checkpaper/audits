# Hippocampal spatial representations during evasion of a mobile predatory threat (bioRxiv 2026.11.30.770340): consistency check

The mouse counts in Methods do not add up, the Fig. 4e paired t is larger than the reported dispersion allows if the ± values are across the 7 mice, and one Supplementary Fig. 3 p-value does not match its t.

## Paper

- Title: Hippocampal spatial representations during evasion of a mobile predatory threat (Angeloni, Yu, Lai, MacIver, Dombeck)
- bioRxiv: [10.64898/2026.11.30.770340v1](https://www.biorxiv.org/content/10.64898/2026.11.30.770340v1) (the version checked, sha256 `b70e0395…f8072ae51f`)
- CheckPaper report: [checkpaper.app/r/qexff6xu88](https://checkpaper.app/r/qexff6xu88)

## Findings

1. **Mouse counts (Methods, p. 11).** "18 C57BL6/J mice (6 females, 10 males)" and "a final n=16 mice; 6 females and 8 males". 6 + 10 = 16 and 6 + 8 = 14. The cohort descriptions (8 Neuropixels and 8 muscimol mice, one excluded from each, n = 7 + 7) fit 16 and 14.
2. **Fig. 4e (p. 6 and legend p. 23).** Decoding error 20.8 ± 4.4 cm moving vs 48.8 ± 15.4 cm stationary; "paired t-test (n=7 mice): t(6)=-15.5". The p matches t. But t = −15.5 implies an SD of the per-mouse differences of 4.78 cm. If the ± values are SDs across the 7 mice, the SD of the differences is at least 15.4 − 4.4 = 11.0 cm and |t| is at most 6.73; if they are SEMs, at most 2.55. The direction of the effect is not in doubt; either the ± values describe something other than the 7 per-mouse means (e.g. sessions), or the t needs correcting.
3. **Supplementary Fig. 3a (legend, p. 25).** "t(6)=4.43, p=2.4e-3": t(6) = 4.43 gives p = 0.0044 two-sided (0.0022 one-sided). The same t(6) = 4.43 appears in panel e with p = 0.004.

## Reproduce

```bash
pip install -r ../../requirements.txt scipy
python verify.py
```

The script downloads bioRxiv v1, checks its hash, quotes each statement and recomputes the sums, the t bound and the p-values.

## Status

Emailed the corresponding authors on 2026-12-03.

## Author response

None yet.
