# Empathic pain and brain–body state matching in mice (bioRxiv 2026.12.11.773035): consistency check

For the 132 highlighted marker pairs in Fig. 3n,o, the correlation differs between the caption and the Results. At 0h, the caption's ρ is lower than Lin's concordance coefficient, which a Pearson correlation cannot be. The caption and the Methods also name different degree-of-freedom methods for the same contrasts.

## Paper

- Title: Empathic pain elicits brain–body state matching in mice
- bioRxiv: [10.64898/2026.12.11.773035v1](https://www.biorxiv.org/content/10.64898/2026.12.11.773035v1) (the version checked, sha256 `fd724bbd…cde24bdbf`)
- CheckPaper report: [checkpaper.app/r/5k78w9wsm2](https://checkpaper.app/r/5k78w9wsm2)

Pages below are PDF pages.

## Findings

1. Correlation for the 132 pairs (Fig. 3n,o). The caption (p. 8) gives "At 0h, ρ = 0.88, Lin's concordance correlation coefficient was 0.96" and "at 4h ρ = 0.68, the concordance coefficient was 0.55". The Results (p. 6) give the 4h values as "concordance coefficient 0.55; r = 0.86". The Methods (p. 21) say agreement "was summarized with Lin's concordance correlation coefficient and Pearson correlation", and name no other correlation. At 4h, then, the caption has 0.68 and the Results 0.86. At 0h, Lin's CCC equals the Pearson r times a bias factor between 0 and 1, so it can never exceed r in absolute value. A CCC of 0.96 therefore cannot go with a Pearson r of 0.88. If ρ is a Spearman correlation, the paper does not say so. For all 432 pairs the caption's numbers are consistent (CCC 0.85 and 0.69, Pearson r 0.85 and 0.83).
2. Degrees of freedom. The Fig. 3 caption (p. 8) says the pairwise contrasts for panels f to w used "two-sided t-tests with Kenward-Roger degrees of freedom". The Methods section "Statistical analyses (mass cytometry)" (p. 20), which describes the same lme4 models (data ~ group + (1 | cage)), says "Degrees of freedom were estimated by the Satterthwaite approximation".

## Reproduce

```bash
pip install -r ../../requirements.txt
python verify.py
```

The script downloads bioRxiv 10.64898/2026.12.11.773035v1, checks its hash, and quotes the caption, Results and Methods sentences. It also checks |CCC| ≤ |Pearson r| on 10,000 random data sets.

## Status

Asked the corresponding author by email on 2026-12-31.

## Author response

None yet.
