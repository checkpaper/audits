# 2,4-DTBP as an immaturity cue in Bactrocera dorsalis (bioRxiv 2026.12.15.774379): consistency check

In three places the Methods and a figure legend or supplementary table describe the same experiment differently. These are minor and do not change the conclusions, but a reader repeating the experiments cannot tell which value was used.

## Paper

- Title: A contact chemosensory cue prevents futile mating by signaling sexual immaturity
- bioRxiv: [10.64898/2026.12.15.774379v1](https://www.biorxiv.org/content/10.64898/2026.12.15.774379v1) (the version checked, sha256 `05cdcfd6…c9b02`)
- CheckPaper report: [checkpaper.app/r/9a2yfaa4af](https://checkpaper.app/r/9a2yfaa4af)

## Findings

1. **Male age in the 2,4-DTBP two-trap assay.** Methods p. 11 (the assay with 30 μg of 2,4-DTBP): "Groups of 40 adult males (10-15-day-old)". Fig. S1D legend p. 23 (the same two-trap test of 2,4-DTBP): "Groups of 40 adult males (9-day-old)".
2. **qRT-PCR replicates.** Methods p. 13: "Each experiment comprised 3 independent biological replicates and two technical replicates". Fig. 4C legend p. 21 (qRT-PCR of the GR36a knockout): "n = 4".
3. **CRISPR injection mix.** Methods p. 13: "300 ng/μL sgRNAs and 300 ng/μL Cas9 protein". Fig. S5A table p. 25: "Cas9 plasmid/sgRNA concentration (ng/μl)", row "BdGr36a sgRNA/Cas9", value 300/450. The table gives a different concentration (450) and says plasmid where the Methods say protein. The column header and the row label also list the two components in opposite orders. The hatching and pupation rates in the same row recompute (62/153 = 40.5%, 40/62 = 64.5%).

## Reproduce

```bash
pip install -r ../../requirements.txt
python verify.py
```

The script downloads bioRxiv 10.64898/2026.12.15.774379v1, checks its hash, and finds each quoted passage on its page.

## Status

Asked the corresponding author by email on 2026-12-28.

## Author response

None yet.
