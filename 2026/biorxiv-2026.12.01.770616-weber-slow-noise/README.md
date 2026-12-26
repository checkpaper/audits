# Weber's law implies performance-limiting slow noise in evidence accumulation (bioRxiv 10.64898/2026.12.01.770616): consistency check

The paper tests 15 participants. The Results say fast-noise models fit better in 11 of them; the Fig. 4d notes say the slow-noise model is best for 8. That is 19 participants.

## Paper

- Title: Weber's law implies performance-limiting slow noise in evidence accumulation
- bioRxiv: [10.64898/2026.12.01.770616v1](https://www.biorxiv.org/content/10.64898/2026.12.01.770616v1) (the version checked, sha256 `99da1394…4982`)
- CheckPaper report: [checkpaper.app/r/yrm86synsv](https://checkpaper.app/r/yrm86synsv)

## Findings

1. **Participant counts in Fig. 4d.** Methods (p. 30): "We tested 15 participants". Results (p. 10): the best fast-noise models "in 11 participants achieve overall better quantitative fit quality than the simple slow noise model (Fig. 4d)", which leaves 4 participants for whom the slow-noise model is best. The Fig. 4d notes (p. 43): "For 8 participants slow noise model has the lowest (best) score, those points overlap at 0." 11 + 8 = 19, so one of the two counts is wrong.

## Reproduce

```bash
pip install -r ../../requirements.txt
python verify.py
```

The script uses the bioRxiv v1 PDF (place it in `.cache/` if the download is blocked), checks its hash and quotes the three passages.

## Status

Emailed the corresponding authors (Shavina, Mante) on 2026-12-04.

## Author response

2026-12-04, Victoria Shavina by email: the count in the Fig. 4d notes (p. 43) should be 4, not 8, which agrees with the 11 of 15 in the Results. It will be corrected in the next version.
