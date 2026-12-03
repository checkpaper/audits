# DOMINO: A Cause-and-Effect-Aware Graph-based Agent and Real-World Benchmark (arXiv:2611.39488): consistency check

All 66 MB and KRIS means in Table 1, on all three benchmarks, are multiples of 1/151. DOMINO-Bench has 151 sequences, but the paper evaluates MagicBrush on 528 turns and PICABench on 900 inputs.

## Paper

- Title: DOMINO: A Cause-and-Effect-Aware Graph-based Agent and Real-World Benchmark for Physical Image Editing
- arXiv: [2611.39488v1](https://arxiv.org/abs/2611.39488v1) (the version checked, sha256 `94bba29e…f8a5b85`)
- Hugging Face: [papers/2611.39488](https://huggingface.co/papers/2611.39488)
- Code: [CMLab-Korea/arXiv-DOMINO](https://github.com/CMLab-Korea/arXiv-DOMINO)
- CheckPaper report: [checkpaper.app/r/9c8nny6xng](https://checkpaper.app/r/9c8nny6xng)

## Findings

1. **Table 1 evaluation-set size.** MB (MultiBanana Physical, 1-10) and KRIS Knowledge (1-5) are integer rubric scores, so a mean over n items is k/n. Table 1 (p. 6) has 11 methods × 3 benchmarks × 2 metrics = 66 such means, and all 66 are k/151 to the 4 printed decimals (e.g. MagicBrush MB 8.9934 × 151 = 1358.003; PICABench KRIS 3.6093 × 151 = 545.004). The paper states 151 DOMINO-Bench sequences (p. 15), "266 editing sequences with 528 turns" for MagicBrush and "each of the 900 single-turn inputs" for PICABench (p. 22), and that scores are averaged "over successfully generated outputs" (p. 6). n = 528 fits at most 2 of 11 values in any column and n = 900 at most 4; the only n ≤ 1000 that fit all 44 MagicBrush and PICABench means are 151 and its multiples (302, 453, 604, 755, 906).

The numbers fit an evaluation on 151 items per benchmark (or a multiple), which the paper does not describe. Per-item scores would settle it.

## Reproduce

```bash
pip install -r ../../requirements.txt
python verify.py
```

The script downloads arXiv 2611.39488v1, checks its hash, quotes the stated set sizes, parses Table 1 and counts which means are k/n for n = 151, 398, 528 and 900.

## Status

[Asked the authors](https://github.com/CMLab-Korea/arXiv-DOMINO/issues/1) on 2026-12-03, also on [Hugging Face](https://huggingface.co/papers/2611.39488). The authors replied the same day: MagicBrush and PICABench were scored on 151 inputs each; the 151 are a random sample, the same for every method; item IDs will be added to the supplement.

## Author response

[2026-12-03](https://github.com/CMLab-Korea/arXiv-DOMINO/issues/1#issuecomment-7367606899), oh-gnues-iohc: some baselines (SGEdit and some agent-based methods) did not always return an edited image, so failed inputs were retried, and methods were compared on inputs for which all of them produced an output. The 151 DOMINO-Bench sequences were used as the target evaluation-set size for MagicBrush and PICABench; 528 and 900 are the starting sets before retries and filtering. The authors will expand the evaluation description and report the number of valid scores behind each MB and KRIS mean.

[Follow-up](https://github.com/CMLab-Korea/arXiv-DOMINO/issues/1#issuecomment-7367907760): asked how the 151 items were chosen from the inputs where all methods produced an output, whether the same 151 are used for every method, and for the item IDs.

[2026-12-03](https://github.com/CMLab-Korea/arXiv-DOMINO/issues/1#issuecomment-7369265058), oh-gnues-iohc: for each benchmark the 151 items were randomly sampled from the inputs where all methods produced an output after retries; every method was scored on the same 151 MagicBrush turns and the same 151 PICABench inputs. The sampling procedure and item IDs will be added to the supplementary material.
