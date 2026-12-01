# Polytropos: What Do Vision-Language Model Descriptions Make of a Cultural Object? (arXiv:2611.29355): provenance check

The paper evaluates five description models, admitted from fifteen because more than 90% of their descriptions passed screening (p. 2, Table 2). Table 9 and Appendix H present seven qualitative cases with verbatim candidate passages. In the released corpus, each of the seven passages occurs exactly once, and every one is a Claude Haiku 4.5 description. Claude Haiku 4.5 passed 88.13% and is not one of the five evaluated models. All quantitative results are separate from this point.

## Paper

- Title: Polytropos: What Do Vision-Language Model Descriptions Make of a Cultural Object?
- arXiv: [2611.29355v1](https://arxiv.org/abs/2611.29355v1) (the version checked, sha256 `c677ebd1…b58f`)
- Hugging Face: [papers/2611.29355](https://huggingface.co/papers/2611.29355)
- Data: [Carolyn-Jiang/Culture-Ground-Description](https://huggingface.co/datasets/Carolyn-Jiang/Culture-Ground-Description) at revision `52901ff` (files pinned by sha256)
- CheckPaper report: [checkpaper.app/r/r6qe7hwaq5](https://checkpaper.app/r/r6qe7hwaq5)

## Findings

| Case (App. H) | Phrase searched | Found in | Object in the 374-object set |
|---|---|---|---|
| 1, votive painting (p. 36) | "syncretic religious practice of votive offerings" | Claude Haiku 4.5 only | yes |
| 2, landscape album (p. 37) | "Painted album by Wang Jian (1609" | Claude Haiku 4.5 only | yes |
| 3, calligraphy (p. 38) | "A handscroll of poems composed by Zhao Mengjian in 1260" | Claude Haiku 4.5 only | yes |
| 4, wall painting (p. 39) | "The figure is shown in frontal pose wearing layered garments" | Claude Haiku 4.5 only | no |
| 5, goldfish print (p. 40) | "appears almost paradoxically lifelike" | Claude Haiku 4.5 only | yes |
| 6, bird-and-flower print (p. 41) | "Japanese text in gold" (reported excerpt) | Claude Haiku 4.5 only | yes |
| 7, stone wall panels (p. 42) | "Set of four 19th-century Chinese wall panels featuring stone paintings" | Claude Haiku 4.5 only | yes |

The search covers all fifteen models' description files. Appendix H says the cases are "retained from the supplied manuscripts" but does not name the model; Sec. 4.3 uses them as illustrations of the evaluated descriptions.

## Reproduce

```bash
pip install -r ../../requirements.txt
python verify.py
```

The script downloads arXiv 2611.29355v1, the fifteen description files and the 374-object cohort file at revision `52901ff`, checks their hashes, quotes the paper and searches every description for each case phrase.

## Status

Asked the corresponding author by email on 2026-12-01.
