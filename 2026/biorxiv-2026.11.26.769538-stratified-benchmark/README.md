# A stratified benchmark of short- and long-read small-variant calling (bioRxiv 2026.11.26.769538): consistency check

Fig. 4e plots SNP loci called from short reads but not long reads (SR-only) and labels them n = 185,527. That subset is larger than the full short-read set of 170,930 SNP loci given in the text and in Fig. 4a. The other panels imply about 3,803 SR-only loci.

## Paper

- Title: A stratified benchmark reveals distinct short- and long-read performance gradients within difficult genomic regions
- Authors: Xiwen Zhang, Yichen Henry Liu, Yujie Wang, Xin Maizie Zhou (corresponding)
- bioRxiv: [10.64898/2026.11.26.769538v1](https://doi.org/10.64898/2026.11.26.769538) (the version checked, sha256 `3a8b3548…17c1`)
- CheckPaper report: [checkpaper.app/r/gzrrwnwwja](https://checkpaper.app/r/gzrrwnwwja)

## Findings

1. **Fig. 4 (p. 16) against the text (p. 4).** The caption defines n as the number of loci, and panels e,f as "SR-only loci, called from SR but not LR data". The SNP panels read:

   | Panel | Loci | LR n | SR n |
   |---|---|---|---|
   | a | all LowMap SNP loci | 190,930 | 170,930 |
   | c | LR-only | 23,803 | 22,643 |
   | e | SR-only | 185,525 | 185,527 |

   SR-only loci are a subset of the 170,930 short-read loci, so n cannot be 185,527. From panels a and c, the shared loci are 190,930 − 23,803 = 167,127, leaving 170,930 − 167,127 = 3,803 SR-only loci. Panel e's counts are close to the size of the full long-read set, so the panel may have been computed on a different set of positions.

## Reproduce

```bash
pip install -r ../../requirements.txt
python verify.py
```

The script checks the PDF hash, quotes the text and the caption, reads each "(n=…)" label in Fig. 4 by position and assigns it to its panel, and compares the counts. bioRxiv may block scripted downloads; if so, save the v1 full-text PDF as `.cache/biorxiv-2026.11.26.769538v1.pdf` and the hash check still applies.

## Status

Asked the corresponding author by email on 2026-12-01.
