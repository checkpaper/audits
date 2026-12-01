# Combining language model embeddings and evolutionary rate covariation enhances functional inference of proteins (bioRxiv 2026.11.30.769728): consistency checks

Two counts in the text do not agree with each other.

## Paper

- Title: Combining language model embeddings and evolutionary rate covariation enhances functional inference of proteins
- bioRxiv: [10.64898/2026.11.30.769728v1](https://www.biorxiv.org/content/10.64898/2026.11.30.769728v1) (the version checked, sha256 `f5a82eb3…5d9e`)
- CheckPaper report: [checkpaper.app/r/7z8thv43vf](https://checkpaper.app/r/7z8thv43vf)

## Findings

1. **Mammal genes analysed.** p. 5 gives 17,933 mammal genes analysed; p. 8 says 1,498 of 19,279 mammal genes (8%) were not analysed, which leaves 17,781. Equivalently, 17,933 analysed would leave 1,346 unanalysed. The Drosophilidae counts on the same pages agree (13,953 − 3,042 = 10,911).
2. **ERC cluster categories.** p. 10: the ERC clusters hold 3,484 genes. p. 11: 66% of them are in functional modules and 35% in clusters classed as other, and the other two categories appear only for ESP and STEER. Of 3,484 genes, 66% is 2,283–2,316 and 35% is 1,202–1,236, so the two shares sum to at least 3,485.

## Reproduce

```bash
pip install -r ../../requirements.txt
python verify.py
```

The script downloads the bioRxiv v1 PDF, checks its hash, quotes each passage and does the arithmetic.

## Status

Asked the author by email on 2026-12-02.

## Author response

None yet.
