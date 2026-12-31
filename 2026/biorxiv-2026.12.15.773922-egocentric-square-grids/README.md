# Egocentric navigation and square grids in RNN models (bioRxiv 2026.12.15.773922): consistency check

The Fig. S3B caption shows the top 0.5% of HD-like units, while the Methods take the top 200 of 4096 units (4.9%). The Methods rotate the autocorrelogram in 30° steps, but GS90 uses the 45° and 135° rotations. The two interaction effect sizes come from the same design, yet only one matches its F under the usual formula.

## Paper

- Title: Egocentric Navigation Induces Square Grids: A Computational Account of Distortions in Grid Cells through Reference Frames
- bioRxiv: [10.64898/2026.12.15.773922v2](https://www.biorxiv.org/content/10.64898/2026.12.15.773922v2) (the version checked, sha256 `53e2e0da…6840e2e20`)
- CheckPaper report: [checkpaper.app/r/xvpukz68cr](https://checkpaper.app/r/xvpukz68cr)

Pages below are PDF pages.

## Findings

1. Share of HD-like units. The Fig. S3B caption (p. 37) shows the "Population directional tuning of the top 0.5% (approx) HD-like units in the two networks". The Methods (p. 44) "classified the cells with the top 200 scores (of each run) as head direction cells", and the parameter table (p. 22) gives 4096 RNN units. 200 / 4096 = 4.9%, about ten times 0.5%.
2. Rotation steps for the grid scores. The Methods (p. 23) say the autocorrelogram "was rotated in steps of 30°". GS90 then uses "the expected troughs of 45° and 135°", which 30° steps do not reach.
3. Effect sizes of the model × grid type interaction. The square arena gives "F1,18=245.27, P<0.001, ω2=0.912" (p. 7), and the circular arena gives "F₁,₁₈ = 114.05, P < 0.001, ω² = 0.850" (p. 34). Both come from 2 models × 10 runs (p. 11: "n = 10 runs per model"), so N = 20. Partial ω² = (F − 1) / (F − 1 + N) gives 0.850 for the circular arena but 0.924 for the square arena, not 0.912. The conclusion, a very large interaction, does not change.

## Reproduce

```bash
pip install -r ../../requirements.txt
python verify.py
```

The script downloads bioRxiv 10.64898/2026.12.15.773922v2, checks its hash, quotes the sentences above and recomputes the share of units and the two effect sizes.

## Status

Asked the corresponding author by email on 2027-01-01.

## Author response

None yet.
