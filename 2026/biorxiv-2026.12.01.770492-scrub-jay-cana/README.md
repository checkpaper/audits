# Isolation and introgression in Aphelocoma californica cana (bioRxiv 2026.12.01.770492): consistency check

The Results say that in each of the three Eagle Mountain individuals the timing of inbreeding and of introgression does not differ significantly. The authors' own released output gives p = 0.0161 for MVZ 94204. The abstract defines contemporary timescales as < 100 generations, the Results and Discussion as < 1000 generations.

## Paper

- Title: The contrasting evolutionary forces of isolation and introgression shape the evolutionary history of the enigmatic subspecies Aphelocoma californica cana
- bioRxiv: [10.64898/2026.12.01.770492v1](https://www.biorxiv.org/content/10.64898/2026.12.01.770492v1) (the version checked, sha256 `362d5931…f6ffc065b4beaac4d6c`)
- Code: [github.com/DevonDeRaad/eagle.mountain](https://github.com/DevonDeRaad/eagle.mountain) at commit `9ec9dbc` (2026-12-11)
- CheckPaper report: [checkpaper.app/r/bk7hdmprus](https://checkpaper.app/r/bk7hdmprus)

Pages below are PDF pages.

## Findings

1. Timing of inbreeding versus introgression. The Results (p. 26) say: "In each A. californica cana individual, we found no significant difference in the timing of inbreeding versus introgression". The paper does not name the test. The released notebook output `vis.ROH.vs.Anc.html` compares ancestry chunk ages with ROH ages by Welch two-sample t-tests: MVZ 93535 p = 0.2591, MVZ 94205 p = 0.3523, MVZ 94204 t = 2.4195, df = 316.97, p = 0.0161. So one of the three individuals differs at the 0.05 level.
2. Contemporary timescales. The abstract (p. 2) says most introgressed segments "were inherited on contemporary timescales (i.e., < 100 generations ago)". The Results (p. 22) say "nearly all introgressed ancestry has been inherited on contemporary timescales (i.e., <1000 generations ago)", and the Discussion (p. 30) says "nearly all introgressed ancestry dating to <1K generations". Both statements may hold for the reported ages (medians 15.9–30.3 generations), but the same phrase is given two thresholds a factor of ten apart.

## Reproduce

```bash
pip install -r ../../requirements.txt
python verify.py
```

The script downloads bioRxiv 10.64898/2026.12.01.770492v1 and `vis.ROH.vs.Anc.html` at the pinned commit, checks both hashes, quotes the sentences above and reads the three t-test results from the notebook output.

## Status

Asked the corresponding authors by email on 2027-01-01.

## Author response

None yet.
