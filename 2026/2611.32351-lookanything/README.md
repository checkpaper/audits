# LookAnything: A Foundation Model for Holistic Gaze Following (arXiv:2611.32351): consistency check

In Table 3, the Gaze-LLE (ViT-L) Avg. AUC is 0.929, but its five benchmark AUCs average 0.933, which would make it second best. Separately, the Recasens et al. and Lian et al. rows are identical on VAT and ChildPlay while differing on the other three benchmarks.

## Paper

- Title: LookAnything: A Foundation Model for Holistic Gaze Following
- arXiv: [2611.32351v1](https://arxiv.org/abs/2611.32351v1) (the version checked, sha256 `13c3894b…acf`)
- Hugging Face: [papers/2611.32351](https://huggingface.co/papers/2611.32351)
- Code: [Look-Anything/LookAnything](https://github.com/Look-Anything/LookAnything)
- CheckPaper report: [checkpaper.app/r/dqpq6au5hg](https://checkpaper.app/r/dqpq6au5hg)

## Findings

1. **Gaze-LLE (ViT-L) Avg. AUC (Table 3, p. 8).** The row's AUCs are 0.937 (VAT), 0.958 (GazeFollow), 0.950 (ChildPlay), 0.907 (GazeHOI) and 0.915 (GOO-Real), mean 0.933. The table prints 0.929, and the second-best underline goes to Gaze-LLE (ViT-B) at 0.930. The other averages checked match their rows.
2. **Recasens et al. and Lian et al. (Table 3).** Both rows give VAT 0.242 / 0.789 and ChildPlay 0.292 / 0.754 exactly, but differ on GazeFollow (0.227 / 0.155 / 0.857 vs 0.189 / 0.119 / 0.885), GazeHOI and GOO-Real.

## Reproduce

```bash
pip install -r ../../requirements.txt
python verify.py
```

The script downloads arXiv 2611.32351v1, checks its hash, quotes the Table 3 rows, recomputes the averages and compares the two rows.

## Status

[Asked the authors](https://github.com/Look-Anything/LookAnything/issues/2) on 2026-11-29.

## Author response

2026-12-01, [authors on GitHub](https://github.com/Look-Anything/LookAnything/issues/2#issuecomment-7306564753): clarified in the paper. [arXiv v2](https://arxiv.org/abs/2611.32351v2) (sha256 `64bb237d…efcb`) fixes both points: Gaze-LLE (ViT-L) Avg. AUC is now 0.933, and Lian et al. has its own VAT (0.157 / 0.883) and ChildPlay (0.167 / 0.908) values, with Avg. AUC 0.884 matching the row. `verify.py` checks v1.
