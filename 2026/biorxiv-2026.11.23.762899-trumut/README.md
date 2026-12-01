# Pangenome-conserved k-mers for tandem repeat mutation calling (bioRxiv 2026.11.23.762899): consistency check

Methods give one minimum offset for every mutation call, at least 8 bp from the nearest allele in the comparison sample (p. 46), and p. 36 says the panel uses "the usual offset threshold (8 bp)". In the deposited calls, the pedigree trio file has calls at 8 and 9 bp. The tumor-normal file and both panel files, 30,142 calls in total, have none below 10 bp, although each has 247 to 904 calls at exactly 10 bp.

## Paper

- Title: Pangenome-conserved k-mers enable accurate de novo and somatic tandem repeat mutation calling from long reads
- bioRxiv: [10.64898/2026.11.23.762899v1](https://www.biorxiv.org/content/10.64898/2026.11.23.762899v1) (the version checked, sha256 `7ba72dcf…e17a`)
- Code: [erkim11/TRumut](https://github.com/erkim11/TRumut)
- Data: mutation calls, [Zenodo 10.5281/zenodo.23444518](https://doi.org/10.5281/zenodo.23444518) (record 23444519, files pinned by sha256)
- CheckPaper report: [checkpaper.app/r/bbbhmqnvdx](https://checkpaper.app/r/bbbhmqnvdx)

## Findings

Calls by absolute offset (bp):

| File | Calls | 8 | 9 | 10 | 11 | 12 | Minimum |
|---|---|---|---|---|---|---|---|
| CEPH1463.mutations.tsv (pedigree, child vs parents) | 167 | 11 | 8 | 9 | 3 | 4 | 8 |
| cancer_matched.mutations.tsv (tumor vs matched normal) | 4,149 | 0 | 0 | 496 | 324 | 308 | 10 |
| CEPH1463.mutations.pon.tsv (pedigree vs panel) | 4,929 | 0 | 0 | 247 | 217 | 171 | 10 |
| cancer_only.mutations.pon.tsv (cancer vs panel) | 21,064 | 0 | 0 | 904 | 486 | 797 | 10 |

The count at 10 bp is the largest in each of the last three files, so the empty 8 and 9 bp bins look like a 10 bp floor rather than a sparse tail. If these calls were made with a 10 bp minimum, the cancer and panel counts in the paper would be lower than an 8 bp run would give. The paper does not mention a different threshold for them.

## Reproduce

```bash
pip install -r ../../requirements.txt
python verify.py
```

The script checks the PDF hash, quotes the threshold statements, downloads the four call files from Zenodo, checks their hashes and tabulates the offsets. bioRxiv may block scripted downloads; if so, save the v1 full-text PDF as `.cache/biorxiv-2026.11.23.762899v1.pdf` and the hash check still applies.

## Status

Asked the corresponding author by email on 2026-12-01.
