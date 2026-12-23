# GUI-JEV: Grounded Action Selection for Fast GUI Automation (arXiv:2611.35786): consistency check

The OSWorld-G scores in Tables 1, 3 and S6 are accuracies over one fixed set of items. The other 15 values in that column all fit 564 items, which is the only count from 100 to 2000 that fits them apart from its multiples. GUI-JEV's 75.58 and GUI-Owl-1.5-32B's 65.72 do not fit 564 items, and no count up to 3000 fits all 17 values.

## Paper

- Title: GUI-JEV: Grounded Action Selection for Fast GUI Automation
- arXiv: [2611.35786v1](https://arxiv.org/abs/2611.35786v1) (the version checked, sha256 `252cb2e0…b5af`)
- Hugging Face: [papers/2611.35786](https://huggingface.co/papers/2611.35786)
- Code: [XD111ds/GUI-JEV-REPO](https://github.com/XD111ds/GUI-JEV-REPO)
- CheckPaper report: [checkpaper.app/r/6xz7vpy75v](https://checkpaper.app/r/6xz7vpy75v)

## Findings

| Value | Where | Nearest k/564 |
|---|---|---|
| GUI-JEV 75.58 | Table 1 (p. 9), Table 3 Stage 3 (p. 10), Table S6 8×8 (p. 17) | 426/564 = 75.53, 427/564 = 75.71 |
| GUI-Owl-1.5-32B 65.72 | Table 1 (p. 9) | 370/564 = 65.60, 371/564 = 65.78 |

The other values fit exactly, for example Qwen3.8-Max 77.48 = 437/564, Table 3 Stage 1 68.26 = 385/564 and Table S6 4×4 73.58 = 415/564. Values printed with a trailing zero (69.50, 12.40, 64.50) are tested at one decimal.

If the OSWorld-G scorer gives partial credit or this run used a different item set, 75.58 can be correct; the paper does not say either. The deltas built on it (Table 3 +3.42, Table S6 +2.00 and +24.69) change by up to 0.13 points.

Also noted, without a conclusion: three Table S6 cells repeat values from other rows (2×2 ScreenSpot-v2 97.56 = Table 3 Stage 2; 2×2 OSWorld-G 68.26 = Table 3 Stage 1; 1×1 ScreenSpot-v2 94.50 = Qwen3.5-397B in Table 1).

## Reproduce

```bash
pip install -r ../../requirements.txt
python verify.py
```

The script downloads arXiv 2611.35786v1, checks its hash, quotes every OSWorld-G cell it uses, searches item counts 100 to 3000 and prints the nearest attainable values.

## Status

[Asked the authors](https://github.com/XD111ds/GUI-JEV-REPO/issues/2) on 2026-12-01.

## Author response

The authors replied on 2026-12-15 (on [#2](https://github.com/XD111ds/GUI-JEV-REPO/issues/2) and [#3](https://github.com/XD111ds/GUI-JEV-REPO/issues/3)): the reported OSWorld-G scores are corrected in the updated version of the paper.
