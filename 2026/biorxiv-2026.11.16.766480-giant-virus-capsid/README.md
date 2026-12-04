# Integrative structural biology of a giant marine virus reveals architectural and functional complexity beyond icosahedral symmetry (bioRxiv 10.64898/2026.11.16.766480): consistency check

The Fig. 6f legend calls 62 of 145 cross-links "most", and its 93% is not a whole number of the 62. Two glycosylated MCPv1 residues are serines in two places and threonines in a third.

## Paper

- Title: Integrative structural biology of a giant marine virus reveals architectural and functional complexity beyond icosahedral symmetry
- bioRxiv: [10.64898/2026.11.16.766480v1](https://www.biorxiv.org/content/10.64898/2026.11.16.766480v1) (the version checked, sha256 `be28ebf8…d799`)
- CheckPaper report: [checkpaper.app/r/5ps92udmhg](https://checkpaper.app/r/5ps92udmhg)

## Findings

1. **Cross-link counts in the Fig. 6f legend.** p. 43: "Most inter-protein cross-links passed the pLDDT cutoff of >50 (62 out of 145), and 93% of them satisfied distance constraints." 62/145 = 42.8%, a minority. No count out of 62 gives 93%: 57/62 = 91.9% and 58/62 = 93.5%.
2. **Residues 357 and 366.** p. 6 lists "Ser357, Ser366, Thr380, Ser382" and p. 13 "S357/S366/T380/S382"; p. 14 refers to "the combined T357/T366 and T380/S382 sites".

## Reproduce

```bash
pip install -r ../../requirements.txt
python verify.py
```

The script uses the bioRxiv v1 PDF (place it in `.cache/` if the download is blocked), checks its hash, quotes the passages and lists the attainable percentages out of 62.

## Status

Emailed the corresponding authors (Otaegi-Ugartemendia, San Martín) on 2026-12-04.

## Author response

None yet.
