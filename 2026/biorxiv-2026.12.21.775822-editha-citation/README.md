# editha, label digitisation with vision-language models (bioRxiv 2026.12.21.775822): consistency check

One in-text citation points to a reference-list entry that does not exist.

## Paper

- Title: editha: a low-cost, no-code workflow for digitising written biodiversity records with vision-language models
- bioRxiv: [10.64898/2026.12.21.775822v1](https://www.biorxiv.org/content/10.64898/2026.12.21.775822v1) (the version checked, sha256 `e625793b…aef1a`)
- CheckPaper report: [checkpaper.app/r/ywf7fgwc9q](https://checkpaper.app/r/ywf7fgwc9q)

## Finding

Section 2.3, p. 7: "Accuracy was measured as mAP50–95, which rewards both finding each label and drawing its box tightly (Ultralytics, 2024d)."

- The reference list (p. 24) has two Ultralytics entries: 2024a (YOLOv8 documentation) and 2024b (Mean average precision (mAP), Ultralytics Glossary).
- The text cites 2024a and 2024d. There is no 2024d entry, and 2024b is never cited.

The mAP sentence most likely means 2024b.

## Reproduce

```bash
pip install -r ../../requirements.txt
python verify.py
```

The script downloads bioRxiv 10.64898/2026.12.21.775822v1, checks its hash, finds the quoted sentence on p. 7 and the two reference entries on p. 24, and lists every Ultralytics citation and entry in the PDF.

## Status

Asked the corresponding author by email on 2026-12-28.

## Author response

None yet.
