# dvb gene cluster for delta-valerobetaine (bioRxiv 2026.12.18.775298): consistency check

The sentence that introduces the dvb cluster gives six genes, and the next sentence lists eight.

## Paper

- Title: Discovery of a biosynthetic pathway for metabolic disease-associated delta-valerobetaine by anaerobic human gut bacteria
- bioRxiv: [10.64898/2026.12.18.775298v1](https://www.biorxiv.org/content/10.64898/2026.12.18.775298v1) (the version checked, sha256 `1b40a884…722b3`)
- CheckPaper report: [checkpaper.app/r/edn5dmd7ry](https://checkpaper.app/r/edn5dmd7ry)

## Finding

Results p. 12: "We identified a top candidate gene cluster present in both dVB-producing organisms that consisted of six genes with high sequence identity, which we designate as dvbABCDEF (Figure 3A, Table S2). This minimum gene cluster includes a transcriptional regulator, a transporter, a dehydrogenase, four OFOR subunits (αβγδ), and a CoA ligase."

- The listed parts add up to 1 + 1 + 1 + 4 + 1 = 8 genes, not six.
- Six is the number of enzyme genes (dehydrogenase, four OFOR subunits, CoA ligase), which matches the six letters of dvbABCDEF.
- Figure 3A, which the sentence cites, draws eight genes: dvbR (regulator) and dvbT (transporter) besides dvbA to dvbF. The figure is an image, so the script does not check it.

The cluster probably has eight genes, six of them named dvbA to dvbF, and the sentence could say so. No result depends on the count.

## Reproduce

```bash
pip install -r ../../requirements.txt
python verify.py
```

The script downloads bioRxiv 10.64898/2026.12.18.775298v1, checks its hash, finds the quoted sentence on p. 12, and counts the listed genes.

## Status

Asked the corresponding author by email on 2026-12-28.

## Author response

None yet.
