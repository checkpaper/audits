# Genetic drivers of chromatin variation across the human pangenome (bioRxiv 2026.12.09.772700): consistency check

The Methods define a 1,004 bp LTR13 consensus, while Fig. 7c,d labels the element "LTR13 (1006 bp)". The Results cite Fig. 2c for repeat elements and Fig. 2d for promoters, while the legend and the figure have promoters in c and repeat classes in d. Side note: the SRA BioProject for the plasmid Fiber-seq data has no public NCBI record yet.

## Paper

- Title: Genetic drivers of chromatin variation across the human pangenome
- bioRxiv: [10.64898/2026.12.09.772700v1](https://www.biorxiv.org/content/10.64898/2026.12.09.772700v1) (the version checked, sha256 `be76fca3…a85805a7653912342324d`)
- CheckPaper report: [checkpaper.app/r/aufpn6hdbg](https://checkpaper.app/r/aufpn6hdbg)

Pages below are PDF pages.

## Findings

1. Length of LTR13. The Methods (p. 25) align the insertion sequences "to define a 1,004 bp consensus sequence", and the BLAST hit on chr6_GL000256v2_alt (positions 4,065,142 to 4,066,145) is also 1,004 bp. Fig. 7c,d (p. 40) labels the element "LTR13 (1006 bp)". If the plasmid insert carries 2 extra bases, the legend does not say so.
2. Fig. 2 panel letters. The Results (p. 5) cite "rRNA, satellite, and simple repeat elements (Fig. 2c)" and "gene promoters ... (median of 30.9% versus 25.1%; Fig. 2d)". The Fig. 2 legend (p. 13) and the figure (p. 35) have promoters in panel c and repetitive element classes in panel d.
3. Side note, external lookup: the Data availability section (p. 27) says the plasmid library and LTR13 construct data "are available from SRA BioProject PRJNA1567339". On 2027-01-01, NCBI BioProject returns no record for PRJNA1567339 (PRJNA730823, also cited, returns one). It may simply not be released yet.

## Reproduce

```bash
pip install -r ../../requirements.txt
python verify.py
```

The script downloads bioRxiv 10.64898/2026.12.09.772700v1, checks its hash, quotes the sentences above and queries NCBI for the two BioProjects.

## Status

Asked the corresponding authors by email on 2027-01-01.

## Author response

None yet.
