# EnvOpt: Closed-Loop Environment Optimization for Agent Post-Training (arXiv:2611.41901): consistency check

The paper's own LaTeX source records two evaluations of the same untrained models that differ by up to 5.6 points. Which one is used as the starting point changes several of the joint-optimization gains.

## Paper

- Title: EnvOpt: Closed-Loop Environment Optimization for Agent Post-Training
- arXiv: [2611.41901v1](https://arxiv.org/abs/2611.41901v1); LaTeX source checked: [e-print v1](https://arxiv.org/e-print/2611.41901v1) (sha256 `fef03703…6165068`)
- Hugging Face: [papers/2611.41901](https://huggingface.co/papers/2611.41901)
- Code: [microsoft/EnvOpt](https://github.com/microsoft/EnvOpt)
- CheckPaper report: [checkpaper.app/r/c4w9b73x4d](https://checkpaper.app/r/c4w9b73x4d)

## Findings

1. **Fig. 6a starting points.** The comments in `figures/joint_optimization_float.tex` list the dev-curve data and say: "Iteration 0 uses the author-requested Figure 3 EnvOpt display references. Original supplied R0: 4B 29.74/22.58/5.35; 8B 30.70/45.83/17.70." For Qwen3-8B the listed iteration-0 values are BFCL 42.00 and AppWorld TGC 15.23, against 45.83 and 17.70 originally supplied. With round 10 at 47.92 and 25.51, the 8B dev gains are +5.92 and +10.28 from the plotted start, or +2.09 and +7.81 from the original one. The 4B and τ²-Bench starts differ by at most 0.16.
2. **ACEBench for the untrained models.** Fig. 6b labels the base models 35.56 (4B) and 44.72 (8B) on ACEBench, with EnvOpt-Joint at 36.11 (+0.56 pp) and 48.89 (+4.17 pp). An ACEBench column removed from Table 1 and kept as a comment in `tables/benchmark_results.tex` ("retained for restoration") gives the same untrained models 41.11 and 43.89. Against 41.11 the 4B joint result is −5.00 pp; against 43.89 the 8B result is +5.00 pp.

The two sets of untrained-model scores may come from different evaluation runs or settings; the paper does not say which reference the gains use or how large the run-to-run spread is. The Fig. 6a test gains use the Table 1 "None" row and are not affected.

## Reproduce

```bash
pip install -r ../../requirements.txt
python verify.py
```

The script downloads the arXiv v1 source, checks its hash, reads the comment lines from the two files, recomputes the dev gains under both starting points, and checks the ACEBench labels in the figure PDF.

## Status

[Asked the authors](https://github.com/microsoft/EnvOpt/issues/7) on 2026-12-03, also on [Hugging Face](https://huggingface.co/papers/2611.41901). The authors replied on 2026-12-03 and closed the issue.

## Author response

[2026-12-03](https://github.com/microsoft/EnvOpt/issues/7#issuecomment-7365239477), zisu-t: iteration 0 is the dev-split evaluation of the untrained model, precomputed and reused as initial feedback. The commented-out values came from an early pipeline version that re-evaluated the untrained model instead of loading the precomputed result; the reported runs fixed this, so the Fig. 6a iteration-0 points were changed to the shared reference. The two ACEBench untrained-model values come from separate runs under the same setting; ACEBench-Agent is small, with a run-to-run SD of about 6 pp, so it is reported only as an OOD benchmark and the Qwen3-4B result is read as comparable to the untrained model, not a gain.
