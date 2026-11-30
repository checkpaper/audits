# Steering Automated Scientific Discovery via Audited Epistemic Exploration (arXiv:2611.25214): consistency check

The last row of the cumulative ablation (Table 4, all three EpiCompass components removed) repeats the Gemini-3.1-Flash-Lite ReAct results of Table 2 to every digit on DiscoverPhysics and ActiveSciBench-Chem, while on NewtonBench it differs from ReAct in Table 3. Two percentages also cannot be reached with the stated denominators.

## Paper

- Title: Steering Automated Scientific Discovery via Audited Epistemic Exploration
- arXiv: [2611.25214v1](https://arxiv.org/abs/2611.25214v1) (the version checked, sha256 `06c5a5a0…65c9`)
- Hugging Face: [papers/2611.25214](https://huggingface.co/papers/2611.25214)
- Code: [tianyi-lab/EpiCompass](https://github.com/tianyi-lab/EpiCompass)
- CheckPaper report: [checkpaper.app/r/usdz6bxjqs](https://checkpaper.app/r/usdz6bxjqs)

## Findings

1. Table 4 (p. 8), last row, against ReAct with the same backbone:

| | Table 4 last row | ReAct (Tables 2, 3) |
|---|---|---|
| DiscoverPhysics nMSE / Expl. | 25.46 / 0.300 | 25.46 / 0.300 |
| Chem Acc / RMSLE | 64.2 / 0.023 | 64.2 / 0.023 |
| NewtonBench Vanilla / Simple / Complex / SA | 70.4 / 50.9 / 22.2 / 47.8 | 68.2 / 50.6 / 21.0 / 46.6 |

The ReAct NewtonBench group values are the means of the three difficulty cells in Table 3. nMSE is a geometric mean over 33 runs, so an independent run matching it to four digits would be a coincidence; the paper does not say whether this row reuses the ReAct runs.

2. Table 3 (p. 7), Flash-Lite Popper, Simple-medium 61.6. Each cell has 12 domains × 3 law versions × 3 trials = 108 trials (App. B.3, p. 14). 66/108 = 61.11 and 67/108 = 62.04; 61.6 is not attainable. With 62.0 the row average stays 53.7.

3. Section 4.3 and Figure 5 (p. 7): rates use all 243 trajectories as denominator. ReAct cognitive 15.7% is not attainable (38/243 = 15.64, 39/243 = 16.05); the other five rates are (61, 41, 48, 36, 23 of 243).

## Reproduce

```bash
pip install -r ../../requirements.txt
python verify.py
```

The script downloads arXiv 2611.25214v1, checks its hash, quotes each cell and recomputes the group means and attainable values.

## Status

[Asked the authors](https://github.com/tianyi-lab/EpiCompass/issues/2) on 2026-12-01.
