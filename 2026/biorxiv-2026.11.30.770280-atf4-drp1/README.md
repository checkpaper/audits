# ATF4 influences endoplasmic reticulum dilation and mitochondria-ER contact distance in response to DRP1 loss in skeletal muscle (bioRxiv 10.64898/2026.11.30.770280): consistency check

The Results describe Fig. 3M as Hspa9 (GRP75); the Fig. 3 legend labels panel M as Hspa5 (BiP/GRP78), the gene already shown in panel H.

## Paper

- Title: ATF4 influences endoplasmic reticulum dilation and mitochondria-ER contact distance in response to DRP1 loss in skeletal muscle
- bioRxiv: [10.64898/2026.11.30.770280v1](https://www.biorxiv.org/content/10.64898/2026.11.30.770280v1) (the version checked, sha256 `be44b086…d613`)
- CheckPaper report: [checkpaper.app/r/hqsywgc6sm](https://checkpaper.app/r/hqsywgc6sm)

## Findings

1. **Gene in Fig. 3M.** Results (p. 5, lines 199–201): "Hspa9 mRNA increased after DRP1 deletion, as did Marchf5 mRNA (Fig. 3M-N). Hspa9 encodes glucose-regulated protein 75 (GRP75)". Fig. 3 legend (p. 27, lines 903–905): "BiP/GRP78 (H) … (M, N) Contact-site genes: Hspa5 (BiP/GRP78; M) and Marchf5". Hspa5 (GRP78) and Hspa9 (GRP75) are different genes, and Hspa5 is already panel H, so the legend for panel M looks like a typo for Hspa9 (GRP75).

## Reproduce

```bash
pip install -r ../../requirements.txt
python verify.py
```

The script uses the bioRxiv v1 PDF (place it in `.cache/` if the download is blocked), checks its hash and quotes both passages.

## Status

Emailed the corresponding author (Hinton) on 2026-12-04.

## Author response

None yet.
