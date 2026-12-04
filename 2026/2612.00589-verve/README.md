# VERVE: Verified Visual Search (arXiv:2612.00589): consistency check

In Table 13, five methods report a VERVE-Binary paired accuracy higher than their accuracy on GT=no questions. Each pair holds one yes and one no question and counts only when both are answered correctly, so paired accuracy cannot exceed either per-class accuracy.

## Paper

- Title: VERVE: Verified Visual Search
- arXiv: [2612.00589v1](https://arxiv.org/abs/2612.00589v1) (the version checked, sha256 `b9a822e5…63d6`)
- Hugging Face: [papers/2612.00589](https://huggingface.co/papers/2612.00589)
- Code: [ExplainableML/verve](https://github.com/ExplainableML/verve)
- CheckPaper report: [checkpaper.app/r/wbm3jjhaep](https://checkpaper.app/r/wbm3jjhaep)

## Findings

1. **Paired accuracy above GT=no accuracy.** VERVE-Binary has 1,680 pairs (App. A.2, p. 18); each pair is a positive (answer yes) and a negative (answer no) question, "evaluated in separate contexts and scored with Eq. 2" (p. 4), which credits a pair only when both answers are right. Paired accuracy is therefore at most min(GT=yes, GT=no). Table 13 (p. 25) breaks this bound in 5 of 16 rows:

| Method | Paired | GT=yes | GT=no |
| --- | --- | --- | --- |
| Qwen2.5-VL-7B + TreeVGR | 57.08 | 97.54 | 53.85 |
| Qwen2.5-VL-7B + DeepEyes | 44.94 | 95.34 | 40.32 |
| Qwen2.5-VL-7B + DeepEyes-V2 | 20.24 | 99.89 | 10.25 |
| Qwen3VL-8B + ZwZ | 55.48 | 99.14 | 50.50 |
| Qwen3.5-9B + Vision-OPD | 59.46 | 99.25 | 55.12 |

TreeVGR, ZwZ and Vision-OPD are the three baselines whose paired accuracies (57.08, 55.48, 59.46) Sec. 2.2 uses for the loss-of-discriminativeness finding. The Macro column equals the mean of GT=yes and GT=no in every row, so the per-class columns are internally consistent; either the paired values or the per-class values for these rows come from a different evaluation.

## Reproduce

```bash
pip install -r ../../requirements.txt
python verify.py
```

The script downloads arXiv 2612.00589v1, checks its hash, quotes the definitions, parses all 16 rows of Table 13 and tests paired ≤ min(GT=yes, GT=no).

## Status

[Asked the authors](https://github.com/ExplainableML/verve/issues/2) on 2026-12-04, also on [Hugging Face](https://huggingface.co/papers/2612.00589). The authors explained the same day: 187 pairs are (yes, yes) after human relabelling; the paper will be clarified.

## Author response

[2026-12-04](https://github.com/ExplainableML/verve/issues/2#issuecomment-7405309826), sean-xr: VERVE-Binary was human audited and some "no" labels were flipped to "yes", so 187 of the 1,680 pairs are (yes, yes) rather than (yes, no), which breaks the bound. The description of the pairing will be clarified in the next version, and VERVE-Binary will be released.

This accounts for all five rows. With 1,493 GT=no and 1,867 GT=yes questions, paired accuracy is at most (correct GT=no answers + 187) / 1,680: TreeVGR 58.99, DeepEyes 46.96, DeepEyes-V2 20.24, ZwZ 56.01, Vision-OPD 60.12, all at or above the reported values. The GT=no accuracies also become whole counts out of 1,493 (804, 602, 153, 754, 823).
