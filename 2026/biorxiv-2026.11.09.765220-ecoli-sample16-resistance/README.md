# Persistent commensal E. coli in one adult (bioRxiv 2026.11.09.765220): consistency check

In sample 16, the Results and Table S1 swap the resistant and sensitive shares. The chromosome size range in the Results leaves out the two 24-R3 genomes in Table 1.

## Paper

- Title: Persistence of commensal Escherichia coli strains and plasmid transfer in a healthy adult
- bioRxiv: [10.64898/2026.11.09.765220v1](https://www.biorxiv.org/content/10.64898/2026.11.09.765220v1) (the version checked, sha256 `8ac8f2b9…d3921c1bdf`)
- CheckPaper report: [checkpaper.app/r/t399sustsj](https://checkpaper.app/r/t399sustsj)

## Findings

1. Sample 16. Results, ll. 246–251: "In sample 16 (day 548), 55/100 isolates were resistant to ApSmSuTp … The remaining 45 isolates in sample 16 were antibiotic sensitive". Table S1 (p. 28) lists sample 16 as 24-S8 (no resistance, "-") 55.0% and 24-S8R (ApSmSuTp) 45.0%. The text has 55 resistant and the table has 45. Figure 2 plots the two strains as well, but it is an image and the script does not read it.
2. Chromosome sizes. Results, l. 272: "Each genome contained a chromosome (4.71 - 4.89 Mbp)". Table 1 (p. 11) lists 11 genomes. Nine fall in 4.708–4.886 Mbp, but both 24-R3 chromosomes (samples 12 and 15) are 4,970,131 bp, or 4.97 Mbp.

## Question, not counted as a finding

pCESC3-v2, ll. 436–438: "Relative to the 140,874 bp pCESC3 carried by 24-S1, the 141,409 bp pCESC3-v2 in 24.8-S7 had an additional 777 bp … and lacked a 258 bp backbone segment". 140,874 + 777 − 258 = 141,393 bp, 16 bp less than 141,409. There may be another small difference that the text does not mention, so we asked the authors.

## Reproduce

```bash
pip install -r ../../requirements.txt
python verify.py
```

The script downloads bioRxiv 10.64898/2026.11.09.765220v1, checks its hash, and quotes the sample 16 sentences. It then reads sample 16 from Table S1 and every chromosome size from Table 1, and redoes the pCESC3-v2 sum.

## Status

Asked the corresponding authors by email on 2026-12-31.

## Author response

None yet.
