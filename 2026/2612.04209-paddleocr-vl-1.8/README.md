# PaddleOCR-VL-1.8: Higher Accuracy, Faster Inference and Broader Language Coverage for Document Parsing (arXiv:2612.04209): consistency check

The paper groups MDPBench into 8 non-Latin languages, but the Non-Latin column of Table 4 equals the mean of only 7 of them, leaving out Traditional Chinese (ZH-CHT), in all 25 rows.

## Paper

- Title: PaddleOCR-VL-1.8: Higher Accuracy, Faster Inference and Broader Language Coverage for Document Parsing
- arXiv: [2612.04209v1](https://arxiv.org/abs/2612.04209v1) (the version checked, sha256 `084cfb6d…f50a`)
- Hugging Face: [papers/2612.04209](https://huggingface.co/papers/2612.04209)
- Code: [PaddlePaddle/PaddleOCR](https://github.com/PaddlePaddle/PaddleOCR)
- CheckPaper report: [checkpaper.app/r/tscap89xhq](https://checkpaper.app/r/tscap89xhq)

## Findings

1. **Non-Latin column omits ZH-CHT.** Sec. 4.2.4 (p. 18): "Languages are grouped into the benchmark's Latin (9) and non-Latin (8) script groups", and PaddleOCR-VL-1.8 "leads both script groups (Latin 90.93, non-Latin 91.80)". Table 16 (p. 36) gives the eight non-Latin languages (ZH, ZH-CHT, JP, KO, AR, HI, TH, RU). For all 25 models in Table 4 (p. 19), the Non-Latin value equals the mean of the seven languages other than ZH-CHT (within 0.006), and none equals the mean of all eight. For PaddleOCR-VL-1.8 the seven-language mean is 91.80; with ZH-CHT (86.44) it is 91.13. The Latin column equals the mean of the nine Latin languages of Table 17 in 24 of 25 rows.

With all eight languages PaddleOCR-VL-1.8 still leads the non-Latin group (91.13, next OvisOCR3 88.23), so the top ranking does not change, but every printed Non-Latin value covers seven languages.

## Reproduce

```bash
pip install -r ../../requirements.txt
python verify.py
```

The script downloads arXiv 2612.04209v1, checks its hash, parses Tables 4, 16 and 17, and compares each Non-Latin value with the seven- and eight-language means.

## Status

Asked the authors by email (paddleocr@baidu.com, the contact address on the paper) on 2026-12-04, as the repository accepts only bug reports as issues; also on [Hugging Face](https://huggingface.co/papers/2612.04209).

## Author response

None yet.
