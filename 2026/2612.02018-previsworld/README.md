# PrevisWorld: Benchmarking Agentic Video Creation through Multi-Level 3D Previsualization (arXiv:2612.02018): consistency check

The Conclusion gives proxy-reference fidelity 4.01 → 4.23 and Perceptual Realism 3.98 → 3.10 from L1 to L3. Sec. 5 and Table 4 give 3.97 → 4.17 and 3.95 → 2.96.

## Paper

- Title: PrevisWorld: Benchmarking Agentic Video Creation through Multi-Level 3D Previsualization
- arXiv: [2612.02018v1](https://arxiv.org/abs/2612.02018v1) (the version checked, sha256 `bf770f4a…273f`)
- Hugging Face: [papers/2612.02018](https://huggingface.co/papers/2612.02018)
- Code: [PrevisWorld/PrevisWorld](https://github.com/PrevisWorld/PrevisWorld)
- CheckPaper report: [checkpaper.app/r/gkk2jf6ngf](https://checkpaper.app/r/gkk2jf6ngf)

## Findings

1. **Conclusion vs Table 4.** Sec. 5 (p. 14): "mean fidelity increases from 3.97 at L1 to 4.11 at L2 and 4.17 at L3, while Perceptual Realism falls from 3.95 to 3.53 and 2.96". The six-backend mean rows of Table 4 (p. 15) give the same values (R̄ 3.97 / 4.11 / 4.17; Q3 Perceptual Realism 3.95 / 3.53 / 2.96). The Conclusion (p. 21) says fidelity "rises from 4.01 at L1 to 4.23 at L3, while Perceptual Realism falls from 3.98 to 3.10". All four Conclusion values are higher than the table: +0.04, +0.06, +0.03 and +0.14. The L3 realism gap (3.10 vs 2.96) is the largest and understates the realism drop from 0.99 to 0.88.

## Reproduce

```bash
pip install -r ../../requirements.txt
python verify.py
```

The script downloads arXiv 2612.02018v1, checks its hash, quotes Sec. 5 and the Conclusion, and parses the six-backend mean rows of Table 4.

## Status

[Asked the authors](https://github.com/PrevisWorld/PrevisWorld/issues/1) on 2026-12-04, also on [Hugging Face](https://huggingface.co/papers/2612.02018).

## Author response

The authors replied on 2026-12-10: the four values in the v1 Conclusion came from an earlier evaluation on 108 tasks and were not updated with the 205-task results. They confirmed the check: across the six backends, fidelity goes 3.97 → 4.11 → 4.17 and Perceptual Realism 3.95 → 3.53 → 2.96 from L1 to L3. The Conclusion is corrected in [arXiv v2](https://arxiv.org/abs/2612.02018).
