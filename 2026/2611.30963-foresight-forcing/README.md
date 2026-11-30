# Foresight Forcing: Learning Spatial Foresight for Robotic Manipulation (arXiv:2611.30963): consistency check

Size sorting is scored over 15 trials × 15 blocks = 225 items, so each score should be k / 225. Table 5 gives 96.2 for F² and 97.7 for π0.5, which are not on that grid; 89.3 for ImageWAM is.

## Paper

- Title: Foresight Forcing: Learning Spatial Foresight for Robotic Manipulation
- arXiv: [2611.30963v1](https://arxiv.org/abs/2611.30963v1) (the version checked, sha256 `d13a2e68…01f0`)
- Hugging Face: [papers/2611.30963](https://huggingface.co/papers/2611.30963)
- Code: [anson2333/ForesightForcing](https://github.com/anson2333/ForesightForcing)
- CheckPaper report: [checkpaper.app/r/ymn46dhakv](https://checkpaper.app/r/ymn46dhakv)

## Findings

1. **Size-sorting scores (Table 5, p. 10; App. C, pp. 18–19).** Each size-sorting trial has 15 blocks, every task has 15 trials, and the score is "the mean fraction of correctly sorted blocks across 15 trials", i.e. k / 225. F² 96.2 lies between 216/225 = 96.00 and 217/225 = 96.44; π0.5 97.7 between 219/225 = 97.33 and 220/225 = 97.78. ImageWAM 89.3 = 201/225. The six-task averages (computed before rounding, per the caption) fit 217/225 and 220/225, so this looks like a rounding or transcription slip in the two cells.

## Reproduce

```bash
pip install -r ../../requirements.txt
python verify.py
```

The script downloads arXiv 2611.30963v1, checks its hash, quotes the protocol and the Table 5 row, and tests each score against k / 225.

## Status

[Asked the authors](https://github.com/anson2333/ForesightForcing/issues/2) on 2026-11-30. The authors confirmed the same day: the two cells were recorded before evaluation finished and should read F² 217/225 = 96.4 and π0.5 220/225 = 97.8; the averages already used the final values. They will correct it in an updated arXiv version.
