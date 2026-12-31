# Plant homologs of insect chemosensory receptors (bioRxiv 2026.12.19.775180): consistency check

The Fig. 4f caption gives "R² < 0.25, P = 2.2 × 10⁻¹⁶", while the panel prints R² = 0.25, and 2.2 × 10⁻¹⁶ is the floor below which R prints p-values, so the caption should read P < 2.2 × 10⁻¹⁶. References 40 and 63 are the same DeepLoc 2.1 paper.

## Paper

- Title: Plant homologs of insect chemosensory receptors reveal structural and functional variation
- bioRxiv: [10.64898/2026.12.19.775180v1](https://www.biorxiv.org/content/10.64898/2026.12.19.775180v1) (the version checked, sha256 `f10bad22…c630ee5d21255e5ca9abd68`)
- CheckPaper report: [checkpaper.app/r/u7s9vm4x5c](https://checkpaper.app/r/u7s9vm4x5c)

Pages below are PDF pages.

## Findings

1. Fig. 4f statistics. The caption (p. 29) says CL3 charge and lateral-conduit charge "are negatively correlated (R²< 0.25, P = 2.2 × 10⁻¹⁶; phylogenetically independent contrasts)". The panel (p. 28) prints "R² =0.25". 2.2 × 10⁻¹⁶ is double-precision machine epsilon, which R prints as "< 2.2e-16" for any smaller p-value; with R² ≈ 0.25 across several hundred sequences the exact value is far smaller, so the caption should read P < 2.2 × 10⁻¹⁶.
2. Duplicate references. Reference 40 (p. 20, cited for the DeepLoc 2.1 webserver in the Methods, p. 14) and reference 63 (p. 21, cited in the Extended Data Fig. 4b legend, p. 37) are the same paper: Ødum et al., DeepLoc 2.1, Nucleic Acids Res. 52, W215–W220 (2024).

## Reproduce

```bash
pip install -r ../../requirements.txt
python verify.py
```

The script downloads bioRxiv 10.64898/2026.12.19.775180v1, checks its hash, quotes the caption and both references, and compares the two references. The Fig. 4f panel value is in an image, so the script only prints it.

## Status

Asked the corresponding authors by email on 2027-01-01.

## Author response

None yet.
