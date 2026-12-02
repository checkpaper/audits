# LegoReview: Scaling Code Review Data with Verification from Pull Request Histories (arXiv:2612.00862): consistency check

Sec. 3.1 says high-priority (P0/P1) findings are 32.4% of the 558k reference findings. Table 9's high-priority row sums to 171,841 of 558,184, which is 30.8%.

## Paper

- Title: LegoReview: Scaling Code Review Data with Verification from Pull Request Histories
- arXiv: [2612.00862v1](https://arxiv.org/abs/2612.00862v1) (the version checked, sha256 `e16aa7f0…eccc79`)
- Hugging Face: [papers/2612.00862](https://huggingface.co/papers/2612.00862)
- Code: [LegoX/LegoReview](https://github.com/LegoX/LegoReview)
- CheckPaper report: [checkpaper.app/r/qppentu4xa](https://checkpaper.app/r/qppentu4xa)

## Findings

1. **High-priority share.** Sec. 3.1 (p. 5): "High-priority findings (P0/P1) account for 32.4% of references". Table 9 (p. 15) lists 436,551 / 41,169 / 80,464 supported / opposed / uncertain findings (558,184 in total; these give the 78.2% / 7.4% / 14.4% in the text exactly) and 149,088 / 6,960 / 15,793 high-priority findings. The high-priority total, 171,841, is 30.79% of 558,184. 32.4% would be about 180,852, which is 9,011 more.

Either the Table 9 high-priority row or the 32.4% in the text needs updating.

## Reproduce

```bash
pip install -r ../../requirements.txt
python verify.py
```

The script downloads arXiv 2612.00862v1, checks its hash, quotes the text, parses the two Table 9 rows and recomputes the shares.

## Status

[Asked the authors](https://github.com/LegoX/LegoReview/issues/1) on 2026-12-03, also on [Hugging Face](https://huggingface.co/papers/2612.00862). Explained by the authors the same day; Table 9 will be updated.

## Author response

[2026-12-03](https://github.com/LegoX/LegoReview/issues/1#issuecomment-7355398020), yuanxinliu23: the calculation is correct. Sec. 3.1 counts all 180,681 P0/P1 findings (32.4%); Table 9's high-priority rows exclude 8,840 findings marked pre-existing (issues already present before the PR), leaving 171,841. The scope restriction was not stated. The authors will keep 32.4% and update Table 9's high-priority counts and task counts to include all P0/P1 findings.
