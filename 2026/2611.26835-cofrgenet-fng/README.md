# Non-Expanding Gated Continued Fraction Architecture for Feedforward Layers in Language Models (arXiv:2611.26835): consistency checks

The GLUE results this paper reports for its new CoFrGeNet-FNG model are identical, means and standard deviations, to the results the same authors reported for CoFrGeNet-F in their earlier paper. The paper instead says its own CoFrGeNet-F matches the earlier results. Separately, its WNLI means cannot be averages of five runs on the 71-example WNLI dev set.

## Paper

- Title: Non-Expanding Gated Continued Fraction Architecture for Feedforward Layers in Language Models
- arXiv: [2611.26835v2](https://arxiv.org/abs/2611.26835v2) (the version checked, sha256 `8205ce9b…0412`)
- Earlier paper [14]: [arXiv:2601.21766v1](https://arxiv.org/abs/2601.21766v1) (sha256 `bcfaf0fe…c055`)
- Hugging Face: [papers/2611.26835](https://huggingface.co/papers/2611.26835)
- Code: [IBM/CoFrNets](https://github.com/IBM/CoFrNets)
- CheckPaper report: [checkpaper.app/r/farajkpp84](https://checkpaper.app/r/farajkpp84)

## Findings

1. **GLUE results.** Table 10 (p. 13) of this paper lists CoFrGeNet-FNG (985M) for GPT2-xl pre-trained on OWT and GW. All 16 cells (8 tasks × 2 datasets, mean ± SD) are identical to the CoFrGeNet-F (985M) rows of Table 8 (p. 18) in arXiv:2601.21766v1, e.g. OWT MNLI 87.26±.18, RTE 61.35±.32, GW MNLI 79.62±.63. This paper's own CoFrGeNet-F (972M) rows match none of those 16 cells. Sec. 4.2 (p. 9) says "the performance for CoFrGeNet-F matches that of those reported in [14], which did not use this replacement, but used incremental training".
2. **WNLI means.** Sec. 4.1 (p. 6) averages GLUE results over five runs. On the 71-example WNLI dev set a five-run mean accuracy is a multiple of 100/355 = 0.2817 points (…, 58.03, 58.31, 58.59, …). The reported WNLI values 58.28, 58.30 and 58.33 are none of these.

A relabelling between the two papers, or a different WNLI split, could explain these; the paper does not say.

## Reproduce

```bash
pip install -r ../../requirements.txt
python verify.py
```

The script downloads both arXiv versions, checks their hashes, quotes the claims, parses the GLUE mean ± SD rows from both tables and compares them, then tests every WNLI mean against the five-run grid.

## Status

[Asked the authors](https://github.com/IBM/CoFrNets/issues/5) on 2026-12-02, also on [Hugging Face](https://huggingface.co/papers/2611.26835).

## Author response

2026-12-01, [author on GitHub](https://github.com/IBM/CoFrNets/issues/5#issuecomment-7325581793): the arXiv version of [14] was updated to the newer architecture, so CoFrGeNet-FNG here is CoFrGeNet-F in the arXiv version of [14], which is why the results are the same; this paper's CoFrGeNet-F is the architecture of the original OpenReview version of [14]. The GLUE evaluations were automated with random percentage-based train/test splits, so test sizes may differ by one or two examples. [We suggested](https://github.com/IBM/CoFrNets/issues/5) noting both in the paper, since Sec. 4.2 says this paper's CoFrGeNet-F matches [14].

2026-12-02, [author on GitHub](https://github.com/IBM/CoFrNets/issues/5#issuecomment-7331771807): thanked us for the suggestion.
