# Dysregulation of the CeA-BNST pathway is associated with alcohol-induced anxiety-like behaviors in female mice (bioRxiv 2026.11.20.768212): consistency checks

One F statistic does not give its printed p value, two different outcomes carry the same statistic, and the oIPSC decay result is described in two opposite directions.

## Paper

- Title: Dysregulation of the CeA-BNST pathway is associated with alcohol-induced anxiety-like behaviors in female mice
- bioRxiv: [10.64898/2026.11.20.768212v1](https://www.biorxiv.org/content/10.64898/2026.11.20.768212v1) (the version checked, sha256 `89c2aed5…ae40`)
- CheckPaper report: [checkpaper.app/r/cg7cmma923](https://checkpaper.app/r/cg7cmma923)

## Findings

1. **Fig. 2Q legend (p. 19).** "main effect of approach, F(2,48) = 9.93, p = 0.03". F(2,48) = 9.93 gives p = 0.00025; p = 0.03 would need F = 3.78. One of the two numbers is mistyped; the effect is significant either way.
2. **Fig. 1W and 1Y legends (p. 17).** Time spent in each state (W) and BNST signal in each state (Y) are different outcomes, but both report the treatment × state interaction as F(3,56) = 6.03, p = 0.001.
3. **oIPSC decay (p. 8, p. 21).** Results and the Fig. 4E legend say CIE "reduced the decay rate" of oIPSCs in female mice; the section heading and the Fig. 4 title say CIE "speeds the decay". A lower decay rate means slower decay; the axis label "Decay Rate (Tau)" suggests tau, the time constant, was reduced.

## Reproduce

```bash
pip install -r ../../requirements.txt
python verify.py
```

The script downloads the bioRxiv v1 PDF, checks its hash, quotes each passage and recomputes the p values.

## Status

Asked the corresponding author by email on 2026-12-02.

## Author response

None yet.
