# EvoWorld: Towards Out-of-Sight World Evolution in Generative Video Models (arXiv:2611.06748): consistency check

Under the stated protocol (120 cases, three-level scores), every Subject Consistency and Reaction value must be a multiple of 1/240. Seven values in Tables 1 and 2 are not.

## Paper

- Title: EvoWorld: Towards Out-of-Sight World Evolution in Generative Video Models
- arXiv: [2611.06748v1](https://arxiv.org/abs/2611.06748v1) (the version checked, sha256 `9342ca25…2a32`)
- Hugging Face: [papers/2611.06748](https://huggingface.co/papers/2611.06748)
- Code: [Tommy-Bie/EvoWorld](https://github.com/Tommy-Bie/EvoWorld)
- CheckPaper report: [checkpaper.app/r/jy6v9gjxdk](https://checkpaper.app/r/jy6v9gjxdk)

## Findings

1. **Attainable values (Tables 1 and 2, pp. 7-8).** App. A says Event and Revisit success are binary, the other criteria (including Reaction Quality and Subject Consistency) use {0, 0.5, 1}, and three-level metrics are averaged over all 120 cases. A three-level mean is then k/240, i.e. a multiple of 0.417 points. All binary columns and most three-level values fit, but these do not:

   | Row | Column | Reported | Nearest attainable |
   |---|---|---|---|
   | LingBot-World | Subj. Cons. | 87.6 | 87.50 / 87.92 |
   | LingBot-World-v2 | Subj. Cons. | 82.6 | 82.50 / 82.92 |
   | SANA-WM | Subj. Cons. | 67.7 | 67.50 / 67.92 |
   | Echo-WM | Subj. Cons. | 97.6 | 97.50 / 97.92 |
   | Evoke | Subj. Cons. | 93.5 | 93.33 / 93.75 |
   | Evoke-Turbo | Subj. Cons. | 97.0 | 96.67 / 97.08 |
   | Stage 1 + IAA (Table 2) | React. | 83.9 | 83.75 / 84.17 |

   These values must come from a different number of cases or a different computation from the one App. A describes. All values in the EvoWorld rows fit.

## Reproduce

```bash
pip install -r ../../requirements.txt
python verify.py
```

The script downloads arXiv 2611.06748v1, checks its hash, quotes the protocol and tests every Table 1 value and the Table 2 row.

## Status

Explained. The authors replied on 2026-12-30: Subject Consistency in v1 was averaged only over the cases where the subject reappears, not over all 120, and 83.9 is a typo for 83.8. The revised arXiv version will report both aggregations. Asked in [the EvoWorld repository](https://github.com/Tommy-Bie/EvoWorld/issues/1) on 2026-11-27.

## Author response

2026-12-30, Tommy-Bie (repository owner), in [the issue](https://github.com/Tommy-Bie/EvoWorld/issues/1):

> Thank you for your careful reading.
>
> The discrepancy in Subject Consistency mainly arose from an update to our evaluation protocol. Initially, we adopted a conditional aggregation scheme, under which Subject Consistency is averaged only over cases where the subject reappears and its identity can be assessed. We later realized that this scheme alone may overestimate a model’s overall capability. We therefore introduced an all-case aggregation scheme, under which missing identity scores are treated as zero and the metric is averaged over all 120 cases. We apologize for not making this distinction clear in the previous version of our paper. YUME-1.5 was evaluated later using this updated scheme. Taking LingBot-World as an example, 117 out of 120 cases have valid Subject Consistency scores, with a cumulative score of 102.5. The conditional average is therefore 102.5/117 = 87.6%, whereas the all-case average is 102.5/120 = 85.4%. Regarding the Reaction Quality of Stage 1 + IAA in Table 2, the reported value of 83.9% was a typo and should be 83.8%.
>
> The above clarifications do not affect the Core Task Success scores or any of the main conclusions of EvoWorld. We sincerely appreciate your valuable feedback. In the revised arXiv version, we will explicitly report both conditional and all-case Subject Consistency scores and clarify their respective aggregation protocols.

The numbers check out: 102.5/117 = 87.61% and 102.5/120 = 85.42%; 83.8 is 201/240 = 83.75% rounded. Each of the six Subject Consistency values fits a three-level mean over fewer than 120 cases (for example 117 for LingBot-World), as a conditional average would.
