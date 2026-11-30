# LEAP: Lean as Policy for Verifiable Robot Control (arXiv:2611.36564): consistency check

Table 3 evaluates 50 instances per LIBERO-PRO suite, so each success rate should be a multiple of 2%. The Opus 5.5 (EEF) row gives 56.5 for Object and 45.5 for Goal, which would be 28.25 and 22.75 successes. Separately, the Table 4 Overall column is the mean of the five dimensions for every baseline, but the task-weighted mean for LEAP.

## Paper

- Title: LEAP: Lean as Policy for Verifiable Robot Control
- arXiv: [2611.36564v1](https://arxiv.org/abs/2611.36564v1) (the version checked, sha256 `4afed912…a04b`)
- Hugging Face: [papers/2611.36564](https://huggingface.co/papers/2611.36564)
- Code: [WeichenFan/LEAP](https://github.com/WeichenFan/LEAP)
- CheckPaper report: [checkpaper.app/r/mjbhepef4j](https://checkpaper.app/r/mjbhepef4j)

## Findings

1. **Table 3 (p. 8).** The caption says "Success rate (%) on 50 instances per suite." Opus 5.5 (EEF) Object 56.5 and Goal 45.5 are not multiples of 2 (28.25/50 and 22.75/50). Every other cell in the table is. The row's All value, 48.0, is the mean of its four cells.
2. **Table 4 (p. 8).** For every baseline, Overall equals the unweighted mean of the five dimension scores (Q0-Preview 68.87, COAP 70.24). LEAP's 73.8 matches the task-weighted mean (310/420 = 73.81); the unweighted mean of its five dimensions is 74.86. The two aggregations differ by about one point, so the 4.9 and 3.6 margins in Sec. 5.5 compare different averages.

## Reproduce

```bash
pip install -r ../../requirements.txt
python verify.py
```

The script downloads arXiv 2611.36564v1, checks its hash, quotes the two table rows and captions, and recomputes the counts and averages.

## Status

[Asked the authors](https://github.com/WeichenFan/LEAP/issues/2) on 2026-12-01.
