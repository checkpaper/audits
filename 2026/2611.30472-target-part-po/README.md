# Target-Part Preference Optimization for Part-Aware 3D Generation (arXiv:2611.30472): consistency check

The supplement says the Objaverse multi-part list has 135 inputs with 2–4 parts and 65 with 5–8. In Table 1, every 2–8 average sits at a 5–8 weight of about 0.40 instead of 65/200 = 0.325, for all three methods and all four metrics.

## Paper

- Title: Target-Part Preference Optimization for Part-Aware 3D Generation
- arXiv: [2611.30472v1](https://arxiv.org/abs/2611.30472v1) (the version checked, sha256 `b8244ad0…dcb1`)
- Hugging Face: [papers/2611.30472](https://huggingface.co/papers/2611.30472)
- Code: none listed
- CheckPaper report: [checkpaper.app/r/jj3fgxpg93](https://checkpaper.app/r/jj3fgxpg93)

## Findings

1. **2–8 averages vs group sizes (Table 1, p. 5; Supp., p. 11).** Writing avg = (1 − w) · (2–4) + w · (5–8), the twelve Objaverse cells give w = 0.397–0.404. With the stated w = 65/200 = 0.325 the averages would be, for example, Part-FS 0.5551 (pretrained) and 0.5806 (ours) instead of 0.5453 and 0.5707. The supplement notes that failed evaluations are excluded, but that would not produce the same w for every method and metric; a 120 / 80 split would.

## Reproduce

```bash
pip install -r ../../requirements.txt
python verify.py
```

The script downloads arXiv 2611.30472v1, checks its hash, quotes the group sizes and the Table 1 rows, and computes the implied weight for each cell.

## Status

No code repository or reachable contact address is listed; asked on the [Hugging Face paper page](https://huggingface.co/papers/2611.30472) on 2026-11-30.
