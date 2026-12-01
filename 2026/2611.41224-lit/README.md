# LiT: Towards Efficient Training for Continual Learning Intelligence (arXiv:2611.41224): consistency checks

Two places where the released repository records something different from the paper: how the TRACE learning rates were chosen, and the values of the RL table.

## Paper

- Title: LiT: Towards Efficient Training for Continual Learning Intelligence
- arXiv: [2611.41224v1](https://arxiv.org/abs/2611.41224v1) (the version checked, sha256 `5e422242…ca47`)
- Hugging Face: [papers/2611.41224](https://huggingface.co/papers/2611.41224)
- Code: [declare-lab/LiT](https://github.com/declare-lab/LiT), commit `9636c39`
- CheckPaper report: [checkpaper.app/r/yzsx3c33b4](https://checkpaper.app/r/yzsx3c33b4)

## Findings

1. **Learning-rate selection.** Sec. 4.1 (p. 4) sweeps seven rates for both methods and, "for each model, method, and setting", selects the rate with the best TRACE validation performance. `scripts/local/trace_pipeline/README.md` says "Historical 8B sequential selection used test OP; do not label it validation-selected" (line 36), and `tools/export_trace_matrices.py` fixes the Qwen3-8B rates (LoRA 5e-4, LiT 1e-3) with `selection = 'historical_test_OP'` (line 32); the 4B and 9B rates use validation. The same README narrows the Qwen3.5-9B grid to four LoRA and three LiT rates (lines 18–19) and excludes FOMC from selection because its evaluation prompts overlap the test set (lines 34–35).
2. **RL table.** `scripts/local/math_eval/table1_regrade.py` lists 21 rows of six benchmark scores as the table values and asserts each against the original score files (line 134). The Qwen3.5-9B rows and the Qwen3-8B DAPO rows equal Table 4 (p. 8) exactly. The other 11 rows differ, for example Qwen3-4B Vanilla average 13.23 vs 26.67 in Table 4, Qwen3-4B DAPO LoRA 11.25 vs 44.22, Qwen3-8B GRPO LiT 46.18 vs 48.43. With the repository values, Qwen3-8B GRPO orders Full 48.15 > LoRA 47.25 > LiT 46.18, whereas the paper states that LiT has the highest average in all six settings.

The repository may record an earlier evaluation that was later replaced; the paper does not say which evaluation each column uses.

## Reproduce

```bash
pip install -r ../../requirements.txt
python verify.py
```

The script downloads arXiv 2611.41224v1 and the three repository files at commit `9636c39`, checks their hashes, prints the quoted lines, parses Table 4 and compares all 21 rows.

## Status

Asked the last author by email on 2026-12-02 (blank issues are disabled on the repository).

## Author response

None yet.
