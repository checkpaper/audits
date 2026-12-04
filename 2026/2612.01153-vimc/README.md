# Visual In-Context Reinforcement Learning with General-Purpose Pretrained Regressors (VIMC, arXiv:2612.01153): consistency check

MiniGrid success rates are means over 8 seeds × 32 held-out episodes, so every mean must be a multiple of 100/256. Three reported means are not, and two reported standard deviations cannot come from 8 integer seed results.

## Paper

- Title: Visual In-Context Reinforcement Learning with General-Purpose Pretrained Regressors
- arXiv: [2612.01153v1](https://arxiv.org/abs/2612.01153v1) (the version checked, sha256 `c62bc47e…8aec9bc9`)
- Hugging Face: [papers/2612.01153](https://huggingface.co/papers/2612.01153)
- Code: [Fir-lat/VIMC](https://github.com/Fir-lat/VIMC)
- CheckPaper report: [checkpaper.app/r/8ngbdht8y4](https://checkpaper.app/r/8ngbdht8y4)

## Findings

Protocol: "32 held-out test instances across 8 seeds" (p. 6); "VIMC-Pro reached the goal in 187 of 256 episodes" (p. 16); results are the "mean and sample standard deviation over all 8 completed seeds" (p. 18). Each seed scores c/32, so the mean is k/256.

1. **Means off the grid.** Random sampling 56.17% (Table, p. 15; also Fig. 5a and the text on p. 7), VIMC with CLIP 58.31% and VIMC-Pro with SigLIP 2 74.07% (p. 19). The nearest attainable values are 55.86/56.25, 58.20/58.59 and 73.83/74.22. None of them fits any number of seeds from 1 to 8 with 32 episodes each. The other values checked, such as 73.05 = 187/256, are on the grid.
2. **Standard deviations.** VIMC with SigLIP 2, 53.13 ± 4.59 (p. 19): 136 successes over 8 seeds; the attainable sample SDs nearest 4.59 are 4.575 and 4.725. ICR-RL w.o. 95%, 66.80 ± 12.36 (p. 22): 171 successes; the nearest attainable SDs are 12.324 and 12.381.

These may be transcription or rounding slips, or some runs may use a different number of seeds or episodes than stated.

## Reproduce

```bash
pip install -r ../../requirements.txt
python verify.py
```

The script downloads arXiv 2612.01153v1, checks its hash, quotes the protocol and each value, and tests the means and SDs against every combination of integer seed results.

## Status

[Asked the authors](https://github.com/Fir-lat/VIMC/issues/1) on 2026-12-03, also on [Hugging Face](https://huggingface.co/papers/2612.01153). The authors replied on 2026-12-04: incomplete logs in five runs; these runs are being repeated.

## Author response

[2026-12-04](https://github.com/Fir-lat/VIMC/issues/1#issuecomment-7398824501), Fir-lat: each seed runs 32 test instances, and the per-seed success rate divides by the number of completely logged episodes. In the five flagged settings, I/O logging errors left 1–2 seeds with 29–31 complete records (missing 5, 2, 1, 4 and 3 of 256 for Random sampling, VIMC + CLIP, VIMC-Pro + SigLIP 2, VIMC + SigLIP 2 and ICR-RL w/o 95%). The paper does not describe this denominator. The authors are rerunning all seeds of these five settings and will update the numbers in the next arXiv revision.
