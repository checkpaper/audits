# HEP-Ex-Bench: Evaluating Agentic Performance in High Energy Physics Experiment Data Analysis (arXiv:2611.28194): consistency check

Sec. 5 says the JetCalib results use 10 sealed worlds, while App. B.5 and App. E.4 describe 32 JetCalib worlds (10 of them timed). Separately, Sec. 3.2.1 gives the penalty of a pull of 3 as 4 in one sentence and as about 4.5 in another.

## Paper

- Title: HEP-Ex-Bench: Evaluating Agentic Performance in High Energy Physics Experiment Data Analysis
- arXiv: [2611.28194v1](https://arxiv.org/abs/2611.28194v1) (the version checked, sha256 `76bd10cc…7d32`)
- Hugging Face: [papers/2611.28194](https://huggingface.co/papers/2611.28194)
- Code: [hep-ex-bench/hep-ex-bench](https://github.com/hep-ex-bench/hep-ex-bench)
- CheckPaper report: [checkpaper.app/r/wsxbwkc5mh](https://checkpaper.app/r/wsxbwkc5mh)

## Findings

1. **JetCalib sealed worlds.** Sec. 5 (p. 4): "HIGGSLEPMASS, HIGGSWIDTH, LEPCALIB and JETCALIB use 40, 30, 10 and 10 sealed worlds". App. B.5 (p. 15): "In JETCALIB, ten of the 32 worlds are timed ... and all other terms use the 32 worlds." App. E.4 (p. 21): "On the 32 sealed worlds, the reference agrees with the injected truths".
2. **Pull of 3.** Sec. 3.2.1 (p. 3) gives the penalty (z² − 1) / 2, "a pull of 3 a penalty of 4", and two paragraphs later "this penalty is about 4.5, that of a pull of 3". A penalty of 4.5 corresponds to z = 3.16.

## Reproduce

```bash
pip install -r ../../requirements.txt
python verify.py
```

The script downloads arXiv 2611.28194v1, checks its hash, and quotes the four passages.

## Status

[Asked the authors](https://github.com/hep-ex-bench/hep-ex-bench/issues/4) on 2026-11-30. Confirmed by the authors on 2026-12-02; fixed in the next revision.

## Author response

[2026-12-02](https://github.com/hep-ex-bench/hep-ex-bench/issues/4#issuecomment-7354145772), yiyangzha: both confirmed. JetCalib is scored on 32 sealed worlds with 10 timed; the "10" in Sec. 5 was left from an earlier draft and is corrected to 32. The missing-measurement penalty of about 4.5 corresponds to a pull of about 3.16; Sec. 3.2.1 now reads "about 4.5, slightly above that of a pull of 3". Both changes go into the next revision.
