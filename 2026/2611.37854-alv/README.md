# ALV: Advancing Whole-Body Intelligence in Reverse (arXiv:2611.37854): consistency check

Table 2(b) defines success as the minimum over the Noitom, OMG and ReactiveBFM tests, and Table 3 lists those per-test values. For every baseline, the Table 2 success equals the minimum of its Table 3 row. For ALV, all three success cells differ from Table 3 and its caption, each time in ALV's favour.

## Paper

- Title: ALV: Advancing Whole-Body Intelligence in Reverse, from Action to Language to Vision
- arXiv: [2611.37854v1](https://arxiv.org/abs/2611.37854v1) (the version checked, sha256 `1af3d1f2…d135`)
- Hugging Face: [papers/2611.37854](https://huggingface.co/papers/2611.37854)
- Code: [GalaxyGeneralRobotics/ALV](https://github.com/GalaxyGeneralRobotics/ALV)
- CheckPaper report: [checkpaper.app/r/d6r5mz7d4c](https://checkpaper.app/r/d6r5mz7d4c)

## Findings

All on p. 7. Table 3 columns are the Humanoid-GPT tracker, which reproduces every baseline row of Table 2.

| Cell | Table 2 | From Table 3 |
|---|---|---|
| OMG-500M 5× open | 63.0 | min(78.4, 80.9, 63.0) = 63.0 |
| Kimodo-G1 5× open | 8.2 | min(49.0, 91.8, 8.2) = 8.2 |
| ARDY-G1 5× open | 86.6 | min(90.4, 87.1, 86.6) = 86.6 |
| TextOp 5× open | 79.6 | min(96.9, 79.6, 79.8) = 79.6 |
| OMG-500M 5× closed | 38.8 | min(81.5, 38.8, 48.7) = 38.8 |
| **ALV 5× open** | **98.8** | min(100.0, 99.8, 98.7) = 98.7 |
| **ALV 5× closed** | **98.6** | min(100.0, 99.8, 98.4) = 98.4 |
| **ALV 1× open** | **98.9** | caption: "At 1×, ALV succeeds in 99.1–100% of episodes in all nine columns", so ≥ 99.1 |

The other two trackers do not give 98.8 or 98.6 either (ALV 5× open minimum 99.0 with SONIC, 99.4 with ScaleBFM). The differences are small and do not change any ranking.

## Reproduce

```bash
pip install -r ../../requirements.txt
python verify.py
```

The script downloads arXiv 2611.37854v1, checks its hash, quotes the definitions and the table rows, and recomputes each minimum.

## Status

[Asked the authors](https://github.com/GalaxyGeneralRobotics/ALV/issues/1) on 2026-12-01.

## Author response

The authors replied on 2026-12-07: the finding is correct; Table 2(b) and Table 3 come from different runs, which should have been labelled, and they will label them in future versions.
