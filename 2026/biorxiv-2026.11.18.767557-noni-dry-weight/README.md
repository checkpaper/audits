# Sex-specific hormesis in D. sechellia (bioRxiv 2026.11.18.767557): consistency check

The Results text says noni did not increase male dry weight; Fig. 3B marks a significant increase in males.

## Paper

- Title: Evolution of sex-specific hormesis in a toxic niche specialist
- bioRxiv: [10.64898/2026.11.18.767557v1](https://www.biorxiv.org/content/10.64898/2026.11.18.767557v1) (the version checked, sha256 `7978e96e…5d371c`)
- CheckPaper report: [checkpaper.app/r/vhnyscbtcc](https://checkpaper.app/r/vhnyscbtcc)

## Finding

Results, p. 5 (lines 221-222): "Rearing on noni increased both wet and dry body weight in females but not males (Figure 3A-B)".

Fig. 3B (dry weight, p. 44), read from the vector drawing:

| | Noni | Control | Mark |
|---|---|---|---|
| Females | 0.311 mg/fly | 0.235 mg/fly | ✱✱ |
| Males | 0.231 mg/fly | 0.195 mg/fly | ✱ |

The Fig. 3 legend (p. 25) says diets were compared within each sex by Šídák's test, that ✱ means P < 0.05, and that non-significant comparisons are not labelled. So Fig. 3B shows a significant increase in male dry weight (about 18%), which the sentence above rules out. The wet-weight half of the sentence matches Fig. 3A, where only females are marked.

## Reproduce

```bash
pip install -r ../../requirements.txt
python verify.py
```

The script downloads bioRxiv 10.64898/2026.11.18.767557v1, checks its hash, quotes the Results sentence and the Fig. 3 legend, and reads Fig. 3B from the PDF drawing: bar heights against the y-axis ticks, the diet of each bar's dots (matched to the legend text colour), and the sex each significance mark sits over.

## Status

Asked the corresponding authors by email on 2026-12-28.

## Author response

2026-12-28, Richard Benton by email: thanks for catching this; it will be corrected in a revised version.
