# LeanWAM: Lean Imagination for Efficient World Action Model Training (arXiv:2612.02077): consistency check

LeanWAM says each full-depth baseline was trained with the same number of steps as LeanWAM. The baseline rows in Tables 1, 2 and 4 match the Fast-WAM paper (arXiv:2603.16666) in all 24 cells, and the two papers give different step counts.

## Paper

- Title: LeanWAM: Lean Imagination for Efficient World Action Model Training
- arXiv: [2612.02077v1](https://arxiv.org/abs/2612.02077v1) (the version checked, sha256 `948d15e7…87ae99`)
- Compared with: Fast-WAM, [2603.16666v1](https://arxiv.org/abs/2603.16666v1) (sha256 `b6073c88…ab11e45`)
- Hugging Face: [papers/2612.02077](https://huggingface.co/papers/2612.02077)
- Code: [Lexie-YU/LeanWAM](https://github.com/Lexie-YU/LeanWAM)
- CheckPaper report: [checkpaper.app/r/75q755devu](https://checkpaper.app/r/75q755devu)

## Findings

1. **Baseline rows.** The Fast-WAM, Joint-WAM and IDM-WAM full-depth rows in Table 1 (RoboTwin 2.0, p. 5) and Table 2 (LIBERO, p. 6) equal the Fast-WAM, Fast-WAM-Joint and Fast-WAM-IDM rows of the Fast-WAM paper (p. 7, p. 8) in 24/24 cells, e.g. RoboTwin 91.88 / 91.78 / 91.8 and LIBERO 98.2 / 100.0 / 97.0 / 95.2 / 97.6. The "Full (Original)" row of Table 4 (p. 8) repeats the same RoboTwin values. The two papers have no authors in common, and the LeanWAM tables do not cite Fast-WAM as the source of these rows.
2. **Training steps.** LeanWAM, p. 6: "LeanWAM uses the same training data, optimization settings, and number of training steps as its corresponding full-depth WAM". LeanWAM, p. 11: 21,700 steps on LIBERO and 29,355 steps on RoboTwin 2.0. Fast-WAM, p. 6: "All models are trained for 20k steps" (LIBERO) and "30k steps" (RoboTwin 2.0).

If the full-depth rows were retrained and happened to match, or were copied with matched settings, the paper does not say which. The 1-2 point gains in Tables 1, 2 and 4 depend on it.

## Reproduce

```bash
pip install -r ../../requirements.txt
python verify.py
```

The script downloads both arXiv versions, checks their hashes, compares the six baseline rows cell by cell, prints the Table 4 full-depth row, and quotes the training-step statements.

## Status

[Asked the authors](https://github.com/Lexie-YU/LeanWAM/issues/3) on 2026-12-03, also on [Hugging Face](https://huggingface.co/papers/2612.02077).

## Author response

None yet.
