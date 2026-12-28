# Cnidophage single-cell atlas in Berghia stephanieae (bioRxiv 2026.12.18.774921): consistency check

Some labels differ between the main text, the figure legends, the Methods and the reference list: two gene IDs, one Visium sample ID, and four citation numbers. These are slips. None of them changes a result, but they decide which gene, sample or method a reader looks up.

## Paper

- Title: The molecular underpinnings of a novel phagocyte in the nudibranch Berghia stephanieae (Á. Valdés, 2005)
- bioRxiv: [10.64898/2026.12.18.774921v1](https://www.biorxiv.org/content/10.64898/2026.12.18.774921v1) (the version checked, sha256 `035f87c4…664e3`)
- CheckPaper report: [checkpaper.app/r/eh5xtpnmyw](https://checkpaper.app/r/eh5xtpnmyw)

## Findings

1. **Hmcn2.** Results p. 7: "Hmcn2 (Hemicentin 2 [LOC144959451]) with HCR-FISH (Figure 1F)". Figure 1 legend p. 8: "F HMCN2 (LOC144956125)".
2. **ManC.** Results p. 7: "ManC (mannose C [LOC144974393])". Figure 1 legend p. 8 (panel G) and Figure 5 legend p. 20 (panel E''): "ManC (LOC144974507)". LOC144974507 is also one of the six C-type lectin receptor genes selected on p. 19.
3. **Figure 2A sample.** Figure 2 legend p. 11: "sample ID is bsILN8B". Methods p. 36: "For bsILN8A (Figure 2A)".
4. **Citation numbers in the Methods.** "Musser et al. 2021(109)" and "Bump et al. 2026 (107)" (p. 33), and "Goodheart et al. 2025 (113)" and "(115)" (p. 37). In the reference list, 109 is Marsh (scCustomize), 107 is Cantalapiedra, 113 is Zeng and 115 is Criswell & Gillis. Musser et al. is 55, Bump et al. is 58, and Goodheart et al. 2025 is 30, as cited on p. 7.

## Reproduce

```bash
pip install -r ../../requirements.txt
python verify.py
```

The script downloads bioRxiv 10.64898/2026.12.18.774921v1, checks its hash, finds each quoted label on its page, and prints the first author of each reference number involved.

## Status

Asked the corresponding author by email on 2026-12-28.

## Author response

None yet.
