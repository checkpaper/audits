# Common early-life exposure of the colorectal epithelium to colibactin (bioRxiv 2026.11.16.766949): consistency check

The Results give 67 colibactin-positive biopsies in one paragraph and 66 in the next. Three IBD burden intervals are printed upper bound first.

## Paper

- Title: Common early-life exposure of the colorectal epithelium to the microbiome-derived mutagen colibactin
- bioRxiv: [10.64898/2026.11.16.766949v1](https://www.biorxiv.org/content/10.64898/2026.11.16.766949v1) (the version checked, sha256 `cf1c8d59…3531`)
- Code: [hmarshall14/ChildhoodColibactinExposure](https://github.com/hmarshall14/ChildhoodColibactinExposure)
- CheckPaper report: [checkpaper.app/r/usmgc2qcrz](https://checkpaper.app/r/usmgc2qcrz)

## Findings

1. **Positive biopsies.** p. 4, l. 162-163: "67 biopsies were colibactin positive". p. 5, l. 178-179: "Amongst colibactin positive biopsies, 59% (n=39 biopsies of 66)". 39/66 = 59.1% matches the 59%; 39/67 would be 58.2%.
2. **Interval order.** p. 4, l. 154-156: "SBS1: 67 mutations 95% CI [108, 26]", "SBS5: 35 mutations 95% CI [68, 2]", "SBS18: 47 mutations 95% CI [73, 21]". Each is centred on its estimate when read low to high, so this looks like a formatting slip.
3. **Unit.** p. 4, l. 157: the total ID difference between children with and without IBD is given as "3.9 mutations/year", while the neighbouring SBS differences are burdens per crypt.

## Reproduce

```bash
pip install -r ../../requirements.txt
python verify.py
```

The script downloads the bioRxiv PDF, checks its hash and quotes each passage.

## Status

[Asked the authors](https://github.com/hmarshall14/ChildhoodColibactinExposure/issues/1) on 2026-12-02.

## Author response

None yet.
