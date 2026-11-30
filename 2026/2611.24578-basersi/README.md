# BaseRSI (arXiv:2611.24578): consistency check

Table 1 reports accuracy as mean ± std over three runs, each test set has 128 questions, and App. D says the std is the sample standard deviation over the three runs. Under that protocol only a discrete set of (mean, std) pairs can occur. 18 of the 20 benchmark cells in the Self-consistency and LBS-27B rows are not in that set, and 7 are not reachable with a population SD either. All 10 cells of the BaseRSI row are reachable.

## Paper

- Title: BaseRSI: Recursive Self-Improvement of a Base Vision-Language Model via Training
- arXiv: [2611.24578v1](https://arxiv.org/abs/2611.24578v1) (the version checked, sha256 `08957f3a…d354`)
- Hugging Face: [papers/2611.24578](https://huggingface.co/papers/2611.24578)
- Code: [beita6969/BaseRSI](https://github.com/beita6969/BaseRSI)
- CheckPaper report: [checkpaper.app/r/sak7akn9by](https://checkpaper.app/r/sak7akn9by)

## Findings

1. **Table 1 (p. 6), App. D (p. 17).** For every triple of correct counts (k1, k2, k3) out of 128, the script computes the mean accuracy and the sample SD and accepts a printed cell if both match within rounding (±0.05).
   - Self-consistency: 10 of 10 benchmark cells are impossible with the sample SD. BLINK 73.7 ± 1.7, VLMs Are Biased 74.7 ± 2.8, ChartQAPro 68.5 ± 1.1 and SpatialViz 65.1 ± 1.1 are impossible with a population SD too.
   - LBS-27B: 8 of 10 are impossible with the sample SD. BabyVision 49.0 ± 1.7, VisuLogic 41.9 ± 2.8 and ChartQAPro 67.7 ± 2.8 are impossible with a population SD too.
   - Control: all 10 cells of the BaseRSI row are possible. The means of the two rows are possible on their own (k / 384), so the question is how the SDs were computed.
2. These two rows are not the strongest baselines, so the ranking in Table 1 does not depend on them.

## Reproduce

```bash
pip install -r ../../requirements.txt
python verify.py
```

The script downloads arXiv 2611.24578v1, checks its hash, quotes the protocol and the three Table 1 rows, and tests each cell against every possible set of three runs (about 10 s).

## Status

[Asked the authors](https://github.com/beita6969/BaseRSI/issues/1) on 2026-12-01. The issue was deleted from the repository the same day, and the matching comment on the [Hugging Face paper page](https://huggingface.co/papers/2611.24578) was hidden, both without a reply.
