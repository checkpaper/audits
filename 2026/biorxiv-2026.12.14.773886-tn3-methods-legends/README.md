# Arabidopsis TIR-NB protein TN3 and distal immunity (bioRxiv 2026.12.14.773886): consistency check

The Results and one Extended Data caption give the helper-NLR mutant different names, and that caption labels two panels (b). In four places the Methods and the figure captions give different values for the same experiment: two elicitor concentrations, the day Hpa Noco2 spores were counted and the inoculum for the petiole-exudate donors.

## Paper

- Title: Arabidopsis TIR-NB protein TN3 mediates distal immune responsiveness
- bioRxiv: [10.64898/2026.12.14.773886v1](https://www.biorxiv.org/content/10.64898/2026.12.14.773886v1) (the version checked, sha256 `e466edec…f8288e56`)
- CheckPaper report: [checkpaper.app/r/gm3c6n29vm](https://checkpaper.app/r/gm3c6n29vm)

Pages below are PDF pages.

## Findings

1. Helper-NLR mutant name. The Results (p. 7) introduce "adr1 adr1-L1 adr1-L2/nrg1.1 nrg1.2 (a3n2; helperless)" and use "a3n2" three times. The Extended Data Fig. 7 caption (p. 44) calls the same line "a2n3": "(e) and (f) Induction of TN3 in 5-week-old pad4-1 and a2n3 mutant plants". Three ADR1 genes and two NRG1 genes make a3n2.
2. Extended Data Fig. 7 panel letters. The caption (pp. 43–44) has panel headings (a), (b), (b), (c) and (d), (e) and (f): both the correlation matrix and the bulk RNA-seq heatmap are labelled (b). The Results (p. 7) cite Extended Data Fig. 7d for the TN3 time course, 7e for SADR1 and 7f and g for pad4-1 and a3n2, while the caption puts these at (c), (d) and (e), (f).
3. Elicitor concentrations, Extended Data Fig. 6. The Methods (p. 17) say "For Extended Data Figure 6c, 1 µM of the respective elicitor was infiltrated"; the caption of panel (c) (p. 42) gives "flg22 or nlp20 (0.5 µM)". For the ROS assay in panel (a), the Methods (p. 18) give "0.5 µM flg22 or nlp20" and the caption gives "flg22 (0.1 µM)".
4. Day of Hpa Noco2 scoring. The Methods (p. 17) say "Pathogen growth was assessed six days after infection". The captions of Fig. 3d (p. 30) and Fig. 4e (p. 32) say spores "were counted at 7 days after spray-inoculation".
5. Petiole-exudate donors (Fig. 5a). The Methods (p. 18) inoculate donor leaves with Pst DC3000 AvrRps4 "at OD600nm 0.01" and challenge the distal part of recipient leaves "at OD600nm 0.0005". The Fig. 5a caption (p. 33) describes the PeXs as "collected from Col-0 and tn3-1, after mock or Pst AvrRps4 (OD600: 0.0005) treatment".

Side note, which needs an outside source: the Methods (p. 12) list "RBA1 (AT1G47310)". UniProt F4HT77 (RBA1) gives the locus At1g47370, and UniProt Q9FX03 for At1g47310 is a signal peptidase I.

## Reproduce

```bash
pip install -r ../../requirements.txt
python verify.py
```

The script downloads bioRxiv 10.64898/2026.12.14.773886v1, checks its hash, quotes each sentence above and reads the panel headings of the Extended Data Fig. 7 caption.

## Status

Asked the corresponding authors by email on 2027-01-01.

## Author response

None yet.
