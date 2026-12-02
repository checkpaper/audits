# Environmental differentiation during virtual navigation in the absence of entorhinal grid-like signals (bioRxiv 2026.11.23.768598): consistency check

Three reported statistics do not match their own test values, and one F test appears twice with two different Bayes factors.

## Paper

- Title: Environmental differentiation during virtual navigation in the absence of entorhinal grid-like signals (Hill, Srokova, Ekstrom)
- bioRxiv: [10.64898/2026.11.23.768598v1](https://www.biorxiv.org/content/10.64898/2026.11.23.768598v1) (the version checked, sha256 `07b6a4ec…ffdf99d`)
- CheckPaper report: [checkpaper.app/r/375pemcrgg](https://checkpaper.app/r/375pemcrgg)

## Findings

1. **Source memory (p. 12).** "t(44) = 0.60, p = .146": t(44) = 0.60 gives p = .552 two-tailed (.276 one-tailed); p = .146 needs |t| ≈ 1.48. Either way the difference is not significant.
2. **LEC 4-fold, environment (p. 17).** "F(1, 23) = 0.05, p = .296": F = 0.05 gives p = .825 (.817 to .834 allowing for rounding). .296 is the p of the MEC hemisphere effect printed two sentences earlier.
3. **MEC 4-fold, environment (p. 17).** "F(1, 23) = 3.14, p = .090, η²p = .210": the p matches, but F = 3.14 gives η²p = 3.14 / (3.14 + 23) = .120; .210 needs F ≈ 6.11.
4. **ERC environment effect.** The 6-fold GridCAT test (p. 12) and the 4-fold pattern-similarity test (p. 17) both report F(1, 23) = 3.26, p = .084, η²p = .124, with BF10 = 1.77 and BF10 = 4.93. The p. 17 result is described as moderate evidence for an environment effect. If both tests really give the same F, the different Bayes factors need explaining; otherwise one of the two lines may be a copy.

None of these changes the main conclusion that the 6-fold tests are null, but items 3 and 4 concern the exploratory evidence for environment effects.

## Reproduce

```bash
pip install -r ../../requirements.txt scipy
python verify.py
```

The script downloads bioRxiv v1, checks its hash, quotes each statistic and recomputes p and partial η² from F and t.

## Status

Emailed the corresponding author on 2026-12-03. No follow-up planned.

## Author response

None yet.
