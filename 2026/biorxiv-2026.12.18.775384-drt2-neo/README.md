# NEO prediction from DRT2 neoRNA templates (bioRxiv 2026.12.18.775384): consistency check

One percentage in the Results does not match the counts printed beside it.

## Paper

- Title: RNA-templated gene synthesis converges on membrane depolarization for antiviral defense
- bioRxiv: [10.64898/2026.12.18.775384v1](https://www.biorxiv.org/content/10.64898/2026.12.18.775384v1) (the version checked, sha256 `0b4d7844…431fe6`)
- CheckPaper report: [checkpaper.app/r/5bzfwmb9xf](https://checkpaper.app/r/5bzfwmb9xf)

## Finding

Results p. 4: "we analyzed 1,978 computationally predicted neoRNA template sequences … 94.7% (n = 1,873) were divisible by three … Of these, 93.7% (n = 1,856) lacked an in-frame stop codon".

- 1,873 / 1,978 = 94.7%, as printed.
- "Of these" makes the denominator 1,873, and 1,856 / 1,873 = 99.1%, not 93.7%. 93.7% of 1,873 would be 1,755.
- Measured against all 1,978 templates, 1,856 / 1,978 = 93.8%, which is close to the printed 93.7% but still not equal to it.

Either the percentage should read 99.1%, or the sentence means 1,856 of all 1,978 (93.8%). If it is 99.1%, the in-frame stop depletion the paragraph describes is stronger than printed. The count of 1,856 NEO sequences used later in the paper is not affected.

## Reproduce

```bash
pip install -r ../../requirements.txt
python verify.py
```

The script downloads bioRxiv 10.64898/2026.12.18.775384v1, checks its hash, finds the quoted sentence on p. 4, and recomputes both percentages.

## Status

Asked the corresponding author by email on 2026-12-28.

## Author response

None yet.
