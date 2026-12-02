# MaLiang: Painting Playable Game Worlds from Numbers (arXiv:2611.35782): consistency check

Table S5 averages the live-editing scores over 33 edits: 21 additions and 12 removals. The mean of those two rows is 12.15% without the edit and 67.75% with it, but the "All 33" row, quoted in Sec. 4, gives 13.6% and 69.1%.

## Paper

- Title: MaLiang: Painting Playable Game Worlds from Numbers
- arXiv: [2611.35782v1](https://arxiv.org/abs/2611.35782v1) (the version checked, sha256 `4dee2962…f1f3`)
- Hugging Face: [papers/2611.35782](https://huggingface.co/papers/2611.35782)
- Code: [YeyingLab/MaLiang](https://github.com/YeyingLab/MaLiang)
- CheckPaper report: [checkpaper.app/r/w4cy2rddxu](https://checkpaper.app/r/w4cy2rddxu)

## Findings

1. **Table S5 (p. 13) and Sec. 4 (p. 7).** The caption says "33 world-anchored edits ... averaged over edits". Add an object (n=21): 1.5% → 57.9%. Remove a category (n=12): 30.8% → 85.0%. Their mean over 33 edits is (21 × 1.5 + 12 × 30.8) / 33 = 12.15% and (21 × 57.9 + 12 × 85.0) / 33 = 67.75%. Any rounding of the two rows keeps these within 12.10–12.20 and 67.70–67.80. The "All 33" row and Sec. 4 give 13.6% and 69.1%.
2. Both printed values fit an average over 29 edits, 17 additions and 12 removals (13.62% and 69.11%). That may mean four additions were not scored.

## Reproduce

```bash
pip install -r ../../requirements.txt
python verify.py
```

The script downloads arXiv 2611.35782v1, checks its hash, quotes Table S5 and the Sec. 4 sentence, and recomputes the 33-edit mean with rounding bounds.

## Status

[Asked the authors](https://github.com/YeyingLab/MaLiang/issues/1) on 2026-12-01.

## Author response

2026-12-02, [authors on GitHub](https://github.com/YeyingLab/MaLiang/issues/1#issuecomment-7333193879): the "All" row averages 29 edits, not 33. Four of the 21 additions have fewer than 50 visible edit pixels in the last 2 s because the object leaves the view, so their score is undefined and was skipped, while the labels still counted all edits. 13.63% / 69.13% are correct for 17 + 12 = 29 edits. The teacher row is now reported on the same 29 edits (without 12.4 / 12.0 / 11.5%, with 66.3 / 69.5 / 68.8%); conclusions unchanged. The exp4 scripts now report `n` and `n_scored`, `exp4_table_s5.py` rebuilds the table, and arXiv v2 will correct Table S5 and Sec. 4.4. [We thanked them](https://github.com/YeyingLab/MaLiang/issues/1#issuecomment-7334131238).
