# Proteomic markers of nirmatrelvir–ritonavir response (bioRxiv 2026.12.14.773924): consistency check

In Table S1 the EPIC-SR serostatus rows add up to 320 for a cohort of 307. The Fig. 1 legend gives EPIC-HR placebo n = 1,044, while Fig. 1a shows 1,064 and the Methods total of 2,113 needs 1,064. The clinical laboratory population is 1,910 and 602 in the Results but 2,091 and 631 in Table S1. EPIC-HR is called immunologically naïve, while Table S1 lists 618 of its 1,092 participants as antibody positive at baseline.

## Paper

- Title: Proteomic Markers of Nirmatrelvir–Ritonavir Response and Severe COVID-19 Progression
- bioRxiv: [10.64898/2026.12.14.773924v1](https://www.biorxiv.org/content/10.64898/2026.12.14.773924v1) (the version checked, sha256 `4caef5e9…a4791b21aa734bd2ec36`)
- CheckPaper report: [checkpaper.app/r/6vrgg9g5xh](https://checkpaper.app/r/6vrgg9g5xh)

Pages below are PDF pages.

## Findings

1. EPIC-SR serostatus rows. Table S1 (p. 55) lists anti-S/anti-N IgG status for the proteomics participants. For EPIC-HR the rows N/A 13, −/− 461, −/+ 38, +/− 274, +/+ 306 add up to 1,092, the number analysed. For EPIC-SR the rows N/A 13, −/− 6, −/+ 0, +/− 222, +/+ 79 add up to 320, while 307 were analysed (p. 6). Without the N/A row, which has the same count as in EPIC-HR, they add up to 307.
2. EPIC-HR group sizes. The Fig. 1 legend (p. 33) gives "NMV-r, n-1,049; placebo, n=1,044", which is 2,093. Fig. 1a (p. 48) shows placebo n=1064 and a full analysis set of 2113, and the Methods (p. 39) give 2,113 for EPIC-HR. 1,049 + 1,064 = 2,113, so 1,044 looks like a typo. The same legend says the 738 EPIC-SR participants "all passed QC", while Fig. 1a and the Results show 150 + 157 = 307 after QC.
3. Clinical laboratory population. The Results (p. 6) say clinical laboratory data were available for 1,910 EPIC-HR participants (942 NMV-r; 968 placebo) and 602 EPIC-SR participants (302; 300). The "Clinical Labs Assessment" column of Table S1 (p. 55) gives 2,091 (1,038; 1,053) and 631 (317; 314).
4. "Immunologically naïve". The abstract (p. 2) describes EPIC-HR as "immunologically naïve (EPIC-HR, n=1092)". Table S1 lists 274 + 38 + 306 = 618 of these 1,092 participants as anti-S and/or anti-N IgG positive at baseline and 461 as double negative. "Unvaccinated" fits the table; "naïve" does not, unless the baseline positives are early responses to the current infection, which the paper does not discuss.

## Reproduce

```bash
pip install -r ../../requirements.txt
python verify.py
```

The script downloads bioRxiv 10.64898/2026.12.14.773924v1, checks its hash, quotes the sentences above, reads the Table S1 serostatus rows and recomputes the sums. The Fig. 1a numbers are in an image, so the script only prints them.

## Status

Asked the corresponding author by email on 2027-01-01.

## Author response

None yet.
