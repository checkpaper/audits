# STLoD-GS: Spatio-Temporal Level-of-Detail 4D Gaussian Splatting via On-Demand Test-Time Densification (arXiv:2612.03230): consistency check

Sec. 9.2 says the two test-time densification (TTD) networks add 0.86 MB. The storage gap between STLoD-GS and STLoD-GS w/o TTD is 1.3 MB in Tables 1, 3 and 4 and 0.7 MB in Table 13; only Table 12 (0.9 MB) fits.

## Paper

- Title: STLoD-GS: Spatio-Temporal Level-of-Detail 4D Gaussian Splatting via On-Demand Test-Time Densification
- arXiv: [2612.03230v1](https://arxiv.org/abs/2612.03230v1) (the version checked, sha256 `6e5f4701…82e3ad`)
- Hugging Face: [papers/2612.03230](https://huggingface.co/papers/2612.03230)
- Code: [CMLab-Korea/arXiv-STLoD-GS](https://github.com/CMLab-Korea/arXiv-STLoD-GS)
- CheckPaper report: [checkpaper.app/r/pcamn7vzuy](https://checkpaper.app/r/pcamn7vzuy)

## Findings

1. **TTD storage.** Table 6 (p. 14) gives 225K parameters (0.45 MB) and 205K (0.41 MB); the text says "Together, they add 0.86 MB to the model in half precision", and every storage figure is in half precision. The MB column gives these gaps between the full model and the w/o TTD row (each value rounded to 0.1 MB, so a gap is known to ±0.1 MB):

| Table | w/o TTD | Ours | Gap | Fits 0.86? |
| --- | --- | --- | --- | --- |
| 1 (p. 7) | 52.4 | 53.7 | 1.3 | no |
| 3 (p. 7) | 39.8 | 41.1 | 1.3 | no |
| 4, a2 vs a3 (p. 8) | 53.9 | 55.2 | 1.3 | no |
| 12 (p. 20) | 44.5 | 45.4 | 0.9 | yes |
| 13 (p. 21) | 26.3 | 27.0 | 0.7 | no |

If the stored model includes something besides the two networks, or the w/o TTD rows are measured differently, the paper does not say so.

## Reproduce

```bash
pip install -r ../../requirements.txt
python verify.py
```

The script downloads arXiv 2612.03230v1, checks its hash, quotes the stated sizes and the ten table rows, and tests each gap against 0.86 MB.

## Status

[Asked the authors](https://github.com/CMLab-Korea/arXiv-STLoD-GS/issues/2) on 2026-12-04, also on [Hugging Face](https://huggingface.co/papers/2612.03230).

## Author response

The authors replied on 2026-12-08: the table-generation script added the Child Generator (about 0.455 MB) a second time in Tables 1, 3 and 4, although the evaluation code already counted it. Corrected full-model sizes are 53.2 MB (Table 1), 40.7 MB (Table 3) and 54.7 MB (Table 4, row a3). Table 12 sizes counted from the checkpoints are 44.50 / 45.36 MB. The DyCheck runs in Table 13 used a different stored representation for temporal relocation, so their TTD overhead (0.75 MB on average) differs from the 0.86 MB in Sec. 9.2. Reconstruction scores and rankings do not change; the next arXiv revision will remeasure storage with one procedure and explain it.
