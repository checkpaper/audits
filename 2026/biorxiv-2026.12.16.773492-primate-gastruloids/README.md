# Cell fate emergence in primate gastruloids (bioRxiv 2026.12.16.773492): consistency check

The Results and the Methods give different counts for the embryonic cells matched by the kNN projection. For the 144 h cultures, the Results and Methods add VEGF121 and FGF2 from 48 h to the end, while two figure captions give 48 to 72 h. The PDF also draws 136 characters as empty boxes. On p. 4, this leaves both P values printed as "10⁻¹".

## Paper

- Title: Cell fate emergence in primate gastruloids mirrors primate embryo dynamics and enables endothelial co-development
- bioRxiv: [10.64898/2026.12.16.773492v1](https://www.biorxiv.org/content/10.64898/2026.12.16.773492v1) (the version checked, sha256 `a9101e0f…d0a4fea`)
- CheckPaper report: [checkpaper.app/r/ypykm3569f](https://checkpaper.app/r/ypykm3569f)

Pages below are PDF pages.

## Findings

1. Matched embryonic cells. The Results (p. 7) say the 10 nearest neighbours of each human gastruloid cell "identified 18,729 embryonic cells that matched one or more of the gastruloid cells". The Methods (p. 25) say "26,449 gastruloid cells were mapped to 18,815 unique embryonic cells". The two counts differ by 86.
2. VEGF121/FGF2 window in the 144 h cultures. The Results (p. 12) say gastruloids "were cultured with or without additional VEGF and FGF supplementation from 48h onwards (Figure 5k)". The Methods (p. 18) say "From 48 to 144 h", the medium was used without growth factors or with VEGF121 and FGF2. The Fig. 5l caption (p. 29) and the Extended Data Fig. 10g caption (p. 33) describe the same 144 h gastruloids as "supplemented with VEGF121 and FGF2 between 48 and 72h after aggregation".
3. Rendering. The PDF contains 136 characters that have no glyph and are drawn as empty boxes, mostly narrow spaces such as in "144 h" and "100 ng/ml" (p. 18). On p. 4 both Wilcoxon P values print as "p < 2.2 × 10⁻¹" followed by a box. As printed, that reads as p < 0.22, which does not support "significantly different". The intended value is presumably 2.2 × 10⁻¹⁶.

## Reproduce

```bash
pip install -r ../../requirements.txt
python verify.py
```

The script downloads bioRxiv 10.64898/2026.12.16.773492v1, checks its hash, quotes the sentences above and counts the characters that have no glyph.

## Status

Asked the corresponding author by email on 2027-01-01.

## Author response

None yet.
