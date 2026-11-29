# Self-Evolving Evaluation Environments for Computer-Use Agents (arXiv:2611.30962): consistency check

Fig. 1 gives the OSWorld (R0) baseline as 79.8 average score and 19.3 steps, and the change to Round 4 as −32.3 points and +103% steps. Averaging the five agents in Table 2 gives R0 77.6 and 19.52 steps, so the change is −30.1 points and +101%. The R4 values (47.5, 39.3) match.

## Paper

- Title: Self-Evolving Evaluation Environments for Computer-Use Agents
- arXiv: [2611.30962v1](https://arxiv.org/abs/2611.30962v1) (the version checked, sha256 `337a25ba…b4db`)
- Hugging Face: [papers/2611.30962](https://huggingface.co/papers/2611.30962)
- Code: none listed
- CheckPaper report: [checkpaper.app/r/brmvfdy7nb](https://checkpaper.app/r/brmvfdy7nb)

## Findings

1. **R0 baseline in Fig. 1 (p. 2) vs Table 2 (p. 6).** Table 2 Overall scores at R0 are 89.0, 78.0, 80.0, 73.0 and 68.0 (mean 77.6) with steps 12.5, 14.4, 14.1, 34.0 and 22.6 (mean 19.52). At R4 they are 53.6, 44.6, 49.3, 46.1, 44.0 (mean 47.5) and 41.8, 30.9, 44.6, 47.1, 31.9 (mean 39.3), as in Fig. 1. Fig. 1 labels R0 as 79.8 and 19.3, which gives its −32.3 pts and +103%; Table 2 gives −30.1 pts and +101%. Fig. 7 shows the same R0 values as Fig. 1.

## Reproduce

```bash
pip install -r ../../requirements.txt
python verify.py
```

The script downloads arXiv 2611.30962v1, checks its hash, quotes the Fig. 1 labels and the R0/R4 rows of Table 2, and recomputes the means.

## Status

No code repository or reachable contact address is listed; asked on the [Hugging Face paper page](https://huggingface.co/papers/2611.30962) on 2026-11-30.
