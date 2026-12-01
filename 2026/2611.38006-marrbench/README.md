# MarrBench: Can Multimodal Agents Solve Classic Vision Tasks? (arXiv:2611.38006): consistency check

Sec. 4.3 gives 22,680 steps and 28,131 views over the 540 main runs. Table 4's per-model means over the same 540 runs give 24,106 steps and 30,132 views.

## Paper

- Title: MarrBench: Can Multimodal Agents Solve Classic Vision Tasks?
- arXiv: [2611.38006v1](https://arxiv.org/abs/2611.38006v1) (the version checked, sha256 `09db7c97…b0b3`)
- Hugging Face: [papers/2611.38006](https://huggingface.co/papers/2611.38006)
- Code: [OceanMind-Lab/MarrBench](https://github.com/OceanMind-Lab/MarrBench)
- CheckPaper report: [checkpaper.app/r/swss9mbpth](https://checkpaper.app/r/swss9mbpth)

## Findings

1. **Trajectory totals.** Sec. 4.3 (p. 9): "Across 540 main runs (22,680 steps, 28,131 views; figure 6-B, table 4)". Table 4 (p. 10) reports per-model means over 54 tasks for 10 models (540 runs); every Sub./Rep. rate is k/54. The ten mean step counts sum to 446.4, so the runs total 54 × 446.4 = 24,105.6 steps (24,079–24,133 allowing for rounding), 6.3% above 22,680. The mean views sum to 558.0, giving 30,132 views (30,105–30,159), 7.1% above 28,131. 22,680 is exactly 42.00 steps per run, while Table 4 averages 44.64.

If the totals exclude some runs (for example retried or timed-out ones), the paper does not say so.

## Reproduce

```bash
pip install -r ../../requirements.txt
python verify.py
```

The script downloads arXiv 2611.38006v1, checks its hash, quotes the totals, parses the ten Table 4 rows, checks that Sub./Rep. are k/54, and recomputes both totals with their rounding range.

## Status

[Asked the authors](https://github.com/OceanMind-Lab/MarrBench/issues/1) on 2026-12-02, also on [Hugging Face](https://huggingface.co/papers/2611.38006).

## Author response

None yet.
