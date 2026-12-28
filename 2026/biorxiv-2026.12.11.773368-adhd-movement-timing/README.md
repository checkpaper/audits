# Movement and timing in adult ADHD (bioRxiv 2026.12.11.773368): consistency check

Four statistics in the Results do not match the numbers printed next to them. None of them changes the main ANOVA results; one changes how strongly a figure legend states a result.

## Paper

- Title: Movement Preferentially Enhances Time Perception and Decision Making in ADHD
- bioRxiv: [10.64898/2026.12.11.773368v1](https://www.biorxiv.org/content/10.64898/2026.12.11.773368v1) (the version checked, sha256 `afeeb883…49eec`)
- CheckPaper report: [checkpaper.app/r/q7fqhvvu58](https://checkpaper.app/r/q7fqhvvu58)

## Findings

1. **Corrective changes of mind, p. 15: "U = 66.5, p=0.071".** The two neighbouring Mann-Whitney tests print rank-biserial correlations that both imply n1 × n2 = 399, that is 21 ADHD × 19 controls, and with those group sizes U = 273 gives the printed p = 0.048. With the same sizes, U = 66.5 gives p ≈ 0.0003. U = 266.5 gives p ≈ 0.072, so a dropped digit is the likely cause and the "marginal" reading would stand.
2. **Short/Long Distance Ratio, p. 11: "F(2.437,90.154)=8.302, p<0.001 η2p=0.361".** η2p = F·df1 / (F·df1 + df2) = 0.183. η2p = 0.361 would need F ≈ 20.9. Either the F or the η2p is off. The duration effect is significant either way.
3. **Movement length, p. 12: "ß = 0.003, SE - 9.64e-5, 95% CI = [0.0011 0.0049], p = 0.002".** The CI and the p-value both imply SE ≈ 9.7e-4 (z = 3.09, p = 0.002). With the printed SE the CI would be [0.0028 0.0032] and z ≈ 31. The printed SE looks ten times too small. The conclusion is not affected.
4. **Figure 4 legend vs Results.** The Results (p. 13) give the movement × group interaction on the CV as "a marginal interaction with group [F(1,39)=4, p=0.053". The Figure 4 legend (p. 14) says "ADHD subjects exhibited a significantly larger increase in precision with movement than control subjects".

Methods (p. 5) give 20 controls and 21 ADHD participants. Finding 1 uses 21 × 19 because that is what the printed correlations imply. With 21 × 20, U = 273 would give p ≈ 0.10, not the printed 0.048. U = 66.5 is far from p = 0.071 under either size.

## Reproduce

```bash
pip install -r ../../requirements.txt
python verify.py
```

The script downloads bioRxiv 10.64898/2026.12.11.773368v1, checks its hash, finds each quoted statistic on its page, and recomputes it. Mann-Whitney p-values use the normal approximation with continuity correction.

## Status

Asked the corresponding author by email on 2026-12-28.

## Author response

None yet.
