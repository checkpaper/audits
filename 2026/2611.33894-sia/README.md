# SIA: Selective Image Analogy (arXiv:2611.33894): consistency check

The text-baseline user study has 20 participants × 8 examples = 160 trials, but two of the three "best overall" shares, 65.4% and 30.1%, cannot be k / 160.

## Paper

- Title: SIA: Selective Image Analogy
- arXiv: [2611.33894v1](https://arxiv.org/abs/2611.33894v1) (the version checked, sha256 `0ff3a713…11fd`)
- Hugging Face: [papers/2611.33894](https://huggingface.co/papers/2611.33894)
- Code: [alimohammadiamirhossein/selective-image-analogy](https://github.com/alimohammadiamirhossein/selective-image-analogy)
- CheckPaper report: [checkpaper.app/r/79mg7fhqff](https://checkpaper.app/r/79mg7fhqff)

## Findings

1. **User-study shares.** Supp. B (p. 13): "We collect responses from 20 participants over 8 examples", and SIA "is chosen as the best overall result in 65.4% of trials, compared with 30.1% for Text Only and 4.4% for Full Transfer + Removal" (also Table 4, p. 12). With 160 trials, 65.4% lies between 104/160 = 65.0% and 105/160 = 65.6%, and 30.1% between 48/160 = 30.0% and 49/160 = 30.6%. Only 4.4% (7/160) fits. The smallest trial count that fits all three is 136 (17 × 8, e.g. 89 / 41 / 6).

## Reproduce

```bash
pip install -r ../../requirements.txt
python verify.py
```

The script downloads arXiv 2611.33894v1, checks its hash, quotes the study description and Table 4, and tests each share against k / 160.

## Status

[Asked the authors](https://github.com/alimohammadiamirhossein/selective-image-analogy/issues/2) on 2026-11-29.
