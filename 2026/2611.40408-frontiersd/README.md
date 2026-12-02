# Pushing the Error Frontier: FrontierSD (arXiv:2611.40408): consistency check

106 of the 108 ALFWorld/WebShop baseline cells in Table 1 are identical to Table 1 of the OCSD paper (arXiv:2608.04788v1). The two that differ, Qwen3-4B OPSD WebShop score and success, are exactly +20.0 above the OCSD values with the same SDs.

## Paper

- Title: Pushing the Error Frontier: Recursive Self-Improvement of Long-Horizon Agents via Frontier-Aligned Self-Distillation
- arXiv: [2611.40408v1](https://arxiv.org/abs/2611.40408v1) (the version checked, sha256 `ffd26e01…983d`)
- Compared with: [2608.04788v1](https://arxiv.org/abs/2608.04788v1) (OCSD, sha256 `ea4916bd…ff7d`)
- Hugging Face: [papers/2611.40408](https://huggingface.co/papers/2611.40408)
- Code: [namespace-ERI/FrontierSD](https://github.com/namespace-ERI/FrontierSD)
- CheckPaper report: [checkpaper.app/r/3tp8zdvsg3](https://checkpaper.app/r/3tp8zdvsg3)

## Findings

1. **Baseline cells.** For GRPO, OPSD, GRPO+OPSD, RLSD, SDAR and OCSD at Qwen3-1.7B and Qwen3-4B, the seven ALFWorld columns and two WebShop columns of Table 1 (p. 9) match OCSD Table 1 (p. 5) in 106 of 108 cells, mean and SD. The paper says "Baseline statistics follow their reported protocols" (p. 10) and calls OCSD "the strongest reported baseline", which fits numbers taken from that paper, but it does not name the source table.
2. **Two cells off by 20.0.** Qwen3-4B OPSD WebShop: FrontierSD 47.8±2.9 score and 24.7±0.6 success; OCSD 27.8±2.9 and 4.7±0.6. Both means differ by exactly +20.0 and both SDs are equal, which looks like a transcription slip. It does not change which method is best.

## Reproduce

```bash
pip install -r ../../requirements.txt
python verify.py
```

The script downloads both PDFs, checks their hashes, reads every mean±SD cell of the two Table 1s and compares them cell by cell.

## Status

[Asked the authors](https://github.com/namespace-ERI/FrontierSD/issues/2) on 2026-12-02, also on [Hugging Face](https://huggingface.co/papers/2611.40408).

## Author response

2026-12-02, [authors on GitHub](https://github.com/namespace-ERI/FrontierSD/issues/2#issuecomment-7333784814): the ALFWorld and WebShop baseline results were taken from Table 1 of the OCSD paper because the setup is the same, and the source should have been stated. The two Qwen3-4B OPSD WebShop cells are transcription errors; the correct values are 27.8 ± 2.9 and 4.7 ± 0.6. The paper will correct them and attribute the baseline rows to OCSD Table 1. [We thanked them](https://github.com/namespace-ERI/FrontierSD/issues/2#issuecomment-7334128054).
