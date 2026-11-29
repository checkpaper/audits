# 3D CoCa v3: Contrastive Learners with Scene Graphs for Urban Scene Understanding (arXiv:2611.33835): consistency check

In Table 5, adding MSG to the CoCa decoder raises both single-hop and multi-hop accuracy, yet the overall accuracy falls from 62.89 to 62.62, and the text builds on that decrease. On one test set the overall accuracy is a fixed weighted mean of the two, so it cannot fall when both rise; with the weight implied by every other row it would be 63.62.

## Paper

- Title: 3D CoCa v3: Contrastive Learners with Scene Graphs for Urban Scene Understanding
- arXiv: [2611.33835v1](https://arxiv.org/abs/2611.33835v1) (the version checked, sha256 `8482c849…a40b`)
- Hugging Face: [papers/2611.33835](https://huggingface.co/papers/2611.33835)
- Code: [AIGeeksGroup/3DCoCav3](https://github.com/AIGeeksGroup/3DCoCav3)
- CheckPaper report: [checkpaper.app/r/29v7wambn9](https://checkpaper.app/r/29v7wambn9)

## Findings

1. **CoCa + MSG overall accuracy (Table 5, p. 7).** CoCa without MSG: single 74.86, multi 53.60, All 62.89; with MSG: 75.88, 54.11, 62.62. Sec. 5.4 says MSG "improves single-hop and multi-hop accuracy by 1.02 and 0.51 percentage points, respectively, although the reported overall accuracy slightly decreases." Writing All = w · single + (1 − w) · multi, the other six rows of Tables 4 and 5 all give w = 0.437; the CoCa + MSG row gives 0.391. With w = 0.437 its All is 63.62.

## Reproduce

```bash
pip install -r ../../requirements.txt
python verify.py
```

The script downloads arXiv 2611.33835v1, checks its hash, quotes the sentence and the seven rows, and computes the implied single-hop share of each row.

## Status

[Asked the authors](https://github.com/AIGeeksGroup/3DCoCav3/issues/2) on 2026-11-29.
