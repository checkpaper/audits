# DriveBlox: Driving Video Generation from Code-Defined Blocks World with Instance-Level Memory (arXiv:2612.04169): consistency check

Sec. 4.1 says the model is trained on about 12k scenes. The per-dataset counts in App. B add up to about 5.4k real scenes, or 8.7k with the Human3.6M composites.

## Paper

- Title: DriveBlox: Driving Video Generation from Code-Defined Blocks World with Instance-Level Memory
- arXiv: [2612.04169v1](https://arxiv.org/abs/2612.04169v1) (the version checked, sha256 `4b24857f…0203`)
- Hugging Face: [papers/2612.04169](https://huggingface.co/papers/2612.04169)
- Code: [minseop-kwak/DriveBlox](https://github.com/minseop-kwak/DriveBlox)
- CheckPaper report: [checkpaper.app/r/8g3zrqxmrf](https://checkpaper.app/r/8g3zrqxmrf)

## Findings

1. **Training-set size.** Sec. 4.1 (p. 7): "We train on ∼12k scenes from Waymo Open, Argoverse 2, nuPlan training split's curated subset (∼3k), and the nuScenes training split, together with 3.3k Human3.6M composites". App. B (p. 27): "Waymo Open (996 scenes), Argoverse 2 (729), a curated nuPlan subset (about 3k …), nuScenes train (700), and 3,311 Human3.6M composites". The four driving datasets sum to 996 + 729 + ~3,000 + 700 = 5,425 scenes, and 8,736 with the composites. Sec. 4.1 lists the composites separately from the ~12k, so ~12k is 2.2× the App. B real-scene total.

If ~12k counts clips or windows rather than scenes, the paper does not say so.

## Reproduce

```bash
pip install -r ../../requirements.txt
python verify.py
```

The script downloads arXiv 2612.04169v1, checks its hash, quotes both passages and adds up the counts.

## Status

[Asked the authors](https://github.com/minseop-kwak/DriveBlox/issues/2) on 2026-12-04, also on [Hugging Face](https://huggingface.co/papers/2612.04169). The authors confirmed the same day; Sec. 4.1 and App. B will be corrected in the next arXiv version.

## Author response

[2026-12-04](https://github.com/minseop-kwak/DriveBlox/issues/2#issuecomment-7401151271), minseop-kwak: the final model was trained without nuPlan, dropped in later training because of noisy annotations and repeated routes. The ~12k in Sec. 4.1 predates that change, and App. B still lists nuPlan. The final training set is Waymo Open (996), Argoverse 2 (729) and nuScenes train (700), 2,425 driving scenes, plus 3,311 Human3.6M composites (5,736 in total).
