# CARE-3D: Reinforcement Learning for Evidence Grounded Agentic Reasoning in Situated 3D Scenes (arXiv:2611.29969): code check

The paper describes Group Coverage Sampling (GCS) as six free plus two coverage rollouts in every GRPO group, with the two least-used tools chosen for coverage. The released training script and code do two things differently: from step 200 on they keep only one coverage rollout, and they choose coverage tools by weighted random draw rather than by lowest count.

## Paper

- Title: CARE-3D: Reinforcement Learning for Evidence Grounded Agentic Reasoning in Situated 3D Scenes
- arXiv: [2611.29969v1](https://arxiv.org/abs/2611.29969v1) (the version checked, sha256 `b791b2bf…7d17`)
- Hugging Face: [papers/2611.29969](https://huggingface.co/papers/2611.29969)
- Code: [xiaoqian-UQ/CARE-3D](https://github.com/xiaoqian-UQ/CARE-3D) at commit `1243c4e` (files pinned by sha256)
- CheckPaper report: [checkpaper.app/r/9fhrk4ypxs](https://checkpaper.app/r/9fhrk4ypxs)

## Findings

1. Group composition. The paper (p. 5, p. 8, App. A.1 p. 12) says each group has six free and two coverage rollouts, and that both K = 2 variants in Table 3 use that budget. `scripts/rl/train_care3d.sh` line 9 says "6 free + 2 GCS coverage rollouts, 1 coverage after step 200", and lines 42, 47 and 48 set coverage 2, anneal step 200, anneal number 1. `scenecot_agent_loop_manager.py` lines 194-195 apply `min(coverage_num, anneal_num)` from step 200, and line 265 gives the rest to free rollouts. With these defaults, two thirds of the 600 steps use 7 free + 1 coverage, and a K = 4 run is capped to the same 7 + 1 group.
2. Tool selection. The paper (p. 5, App. A.5) selects "the two distinct tools with the lowest counts". `gcs_coverage.py` takes zero-count tools first (line 46) and then draws the rest with weight 1/(count + 1) (lines 55-64). For counts prob 0, loc_rect 3, loc_polar 1, highlight 2, the paper rule always picks prob and loc_polar; the code picks loc_polar as the second tool with probability 0.462.

The authors may have overridden these defaults in the runs behind Tables 2 and 3; no training logs are released to show it.

## Reproduce

```bash
pip install -r ../../requirements.txt
python verify.py
```

The script downloads arXiv 2611.29969v1 and the three code files at commit `1243c4e`, checks their hashes, quotes the paper and prints the code lines, then computes the selection probabilities for the example.

## Status

[Asked the authors](https://github.com/xiaoqian-UQ/CARE-3D/issues/1) on 2026-12-01.

The authors replied on 2026-12-01: (1) the step-200 anneal is leftover ablation code that was not used in the paper runs; the main CARE-3D training log shows coverage_num = 2 (48 coverage and 144 free rollouts per step) at every logged step, and the K = 2 tool-selection baselines in Table 3 were launched with `SCENECOT_GCS_COVERAGE_ANNEAL_NUM=2`. (2) The code is the rule used for all reported runs and the paper simplifies it: unused tools always get coverage slots first, and only remaining slots are drawn without replacement with weight 1/(count + 1); when at least two tools are unused, this is exactly the two least-used tools. We asked whether the K = 4 row also ran without the anneal.
