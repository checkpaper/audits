# A hydrocarbon pheromone mediates ant group cohesion (bioRxiv 2026.11.25.769233): consistency check

The "nest B" column of Table S1 matches the mean ± SD of nest samples N1-N7 in the released data, but the data file has eight nest samples (N1-N8). Two analysis scripts read data files under names that are not in the repository.

## Paper

- Title: A hydrocarbon pheromone mediates ant group cohesion
- bioRxiv: [10.64898/2026.11.25.769233v1](https://www.biorxiv.org/content/10.64898/2026.11.25.769233v1) (the version checked, sha256 `f45c4a3c…07ac`)
- Code and data: [MatteoRossiRU/Obiroi_aggregation](https://github.com/MatteoRossiRU/Obiroi_aggregation) at `4f8ae4c`
- CheckPaper report: [checkpaper.app/r/apugdrgqry](https://checkpaper.app/r/apugdrgqry)

## Findings

1. **Table S1, nest B.** `data/Fig5A_FigS7A_table_CHC_clonal_lines_and_nest.txt` and its metadata list eight nest samples, N1-N8. With all eight, the twelve nest B values differ from Table S1 (p. 32) by up to 0.43 (11,15-DiMeC27; 2-MeC27: 44.44 ± 4.21 vs 44.87 ± 4.35 printed). With N1-N7 only, every value matches to within 0.004. Either N8 was left out of the table, or it was added to the data later. The cuticle columns were not rechecked here.
2. **File names in the scripts.** `Fig5A_CHC_clonal_lines_and_nest_heatmap.R` (lines 20, 22) reads `Fig5A_S6A_table_clonal_lines_and_nest.txt` and `Fig5A_S6A_metadata_clonal_lines_and_nest.txt`; the repository has them as `Fig5A_FigS7A_*`. `Fig4_FigS6_prop_time_spentonCHCpatch_or_hexane_.R` line 74 reads `Fig4B_FisS6B_…` (typo for `FigS6B`, spelled correctly on line 10). The scripts do not run as released without these edits.

## Reproduce

```bash
pip install -r ../../requirements.txt
python verify.py
```

The script downloads the bioRxiv PDF and the data and scripts at commit `4f8ae4c`, checks their hashes, recomputes the nest B column with and without N8, and checks each file the two scripts read.

## Status

Asked the corresponding authors by email on 2026-12-02.

## Author response

None yet.
