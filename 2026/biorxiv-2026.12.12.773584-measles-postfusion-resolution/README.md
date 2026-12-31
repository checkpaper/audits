# Intact measles virus particles (bioRxiv 2026.12.12.773584): consistency check

The post-fusion F map resolution is 16.6 Å in the Results and 16.1 Å in Supplementary Table 2. The same table prints one particle count as "27.438", and the Fig 5 caption gives a PDB ID that is not the measles post-fusion F structure.

## Paper

- Title: Molecular Architecture and Pleomorphism of Intact Measles Virus Particles
- bioRxiv: [10.64898/2026.12.12.773584v1](https://www.biorxiv.org/content/10.64898/2026.12.12.773584v1) (the version checked, sha256 `51b0249c…b286e62`)
- CheckPaper report: [checkpaper.app/r/5452x8saac](https://checkpaper.app/r/5452x8saac)

The PDF has no printed page numbers, so pages below are PDF pages.

## Findings

1. Post-fusion F resolution. Results, p. 7: "This resulted in 18.1 Å and 16.6 Å STA maps for pre- and post-fusion F, respectively". Supplementary Table 2 (p. 25) gives 18.1 for pre-fusion F, which agrees, and 16.1 for post-fusion F, which does not. The FSC plot in Fig S11B (p. 37) marks 16.6 Å, so the table value looks like the slip. The figure is an image; the script checks the text and the table, and the 16.6 Å label was read by eye.
2. Supplementary Table 2 gives the coated NC particle count as "27.438". The other four counts use a comma for thousands (50,179, 20,462, 23,121, 30,060), so this is presumably 27,438.

## Also noted

This one needs an outside database, so it is listed apart from the findings. The Fig 5 caption (p. 23) says the post-fusion F map was fitted with "PDB 9COE and 8UFT, respectively". The Methods (p. 14) use EMD-42539 as the post-fusion F reference. In the RCSB PDB, the model for EMD-42539 is 8UTF, "Structure of the Measles virus Fusion protein in the post-fusion conformation". 8UFT is a human endothelial nitric oxide synthase heme domain. The caption most likely means 8UTF.

## Reproduce

```bash
pip install -r ../../requirements.txt
python verify.py
```

The script downloads bioRxiv 10.64898/2026.12.12.773584v1, checks its hash, quotes the Results sentence, reads Supplementary Table 2, and quotes the Fig 5 caption and the Methods reference. Then it looks up 8UFT and 8UTF in the RCSB PDB API.

## Status

Asked the corresponding author by email on 2026-12-31.

## Author response

None yet.
