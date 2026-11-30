# Maco-RL: Scaling Agent Capabilities with Mixed-Task Reinforcement Learning (arXiv:2611.34703): consistency check

Table 1's Claw-Anything column mixes two test sets. Table 12 lists 288 Claw-Anything tasks, and Table 13 says it uses a common 150-task subset. The Qwen3.5 and Qwen3.8 base scores in Table 1 (12.0, 46.0) are the 150-task values from Table 13, while the Maco-RL-3.5 (S2) and Maco-RL-3.8 scores (64.6, 55.2) are only reachable as k/288. The +52.6 and +9.2 gains subtract one from the other.

## Paper

- Title: Maco-RL: Scaling Agent Capabilities with Mixed-Task Reinforcement Learning
- arXiv: [2611.34703v1](https://arxiv.org/abs/2611.34703v1) (the version checked, sha256 `98d25d63…2dd8`)
- Hugging Face: [papers/2611.34703](https://huggingface.co/papers/2611.34703)
- Code: [LiberCoders/Maco-RL](https://github.com/LiberCoders/Maco-RL)
- CheckPaper report: [checkpaper.app/r/qkkdny6nnp](https://checkpaper.app/r/qkkdny6nnp)

## Findings

1. **Claw-Anything test sets (Table 1 p. 6, Table 12 p. 23, Table 13 p. 26).** Of the 11 Claw-Anything values in Table 1, 7 are multiples of 1/150 and not of 1/288 (DeepSeek 43.3, GLM 30.0, GPT 21.3, Kimi 28.0, Qwen3.5 12.0, Qwen3.8 46.0, Maco-RL-3.5 S1 51.3), 3 are multiples of 1/288 only (Qwen3.6 14.2, Maco-RL-3.5 S2 64.6, Maco-RL-3.8 55.2), and Claude-Opus-5 34.7 fits both. Table 13 gives the base scores 12.00 and 46.00 on the 150-task subset, with trained scores 71.33 and 52.67.
2. **Gains.** On one test set (Table 13) the gains are +59.33 (Qwen3.5 → S2) and +6.67 (Qwen3.8 → Maco-RL-3.8, 95% CI [−1.33, 14.67]). Table 1 reports +52.6 and +9.2, each a 288-task score minus a 150-task score. The Overall column inherits the mix.

## Reproduce

```bash
pip install -r ../../requirements.txt
python verify.py
```

The script downloads arXiv 2611.34703v1, checks its hash, quotes the protocol and table rows, and tests each Claw-Anything value against the k/288 and k/150 grids.

## Status

[Asked the authors](https://github.com/LiberCoders/Maco-RL/issues/2) on 2026-12-01.
