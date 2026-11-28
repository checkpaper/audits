# Model Carving: Training Transformers That Optimize Their Own Topology (arXiv:2611.27962): consistency check

Sec. 4.5 says the carved modular-addition model passes with 99% test accuracy and that different seeds keep different sublayers. In Table 19, seed 2 reaches 0.764, and seeds 1 and 2 keep the same two sublayers.

## Paper

- Title: Model Carving: Training Transformers That Optimize Their Own Topology
- arXiv: [2611.27962v1](https://arxiv.org/abs/2611.27962v1) (the version checked, sha256 `91c058c1…1705`)
- Hugging Face: [papers/2611.27962](https://huggingface.co/papers/2611.27962)
- Code: [KadenZheng/model-carving](https://github.com/KadenZheng/model-carving)
- CheckPaper report: [checkpaper.app/r/hc3y4hap8g](https://checkpaper.app/r/hc3y4hap8g)

## Findings

1. **Modular addition (Sec. 4.5, p. 11; Table 19, p. 38).** The text: "It passes with 99% test accuracy, and different seeds learned different attention-only sublayers to keep." Table 19 gives test exact match 0.998, 1.000 and 0.764 for seeds 0, 1 and 2. Seed 0 keeps the attention of loop 3 layer 1 and loop 4 layer 3; seeds 1 and 2 both keep the attention of loop 3 layer 1 and loop 4 layer 2.

## Reproduce

```bash
pip install -r ../../requirements.txt
python verify.py
```

The script downloads arXiv 2611.27962v1, checks its hash, and quotes the claim and the three Table 19 rows.

## Status

[Asked the authors](https://github.com/KadenZheng/model-carving/issues/1) on 2026-11-29.
