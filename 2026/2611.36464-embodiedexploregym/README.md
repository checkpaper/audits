# EmbodiedExploreGym: Completing Embodied Tasks through Exploration, Interaction, and Memory (arXiv:2611.36464): consistency check

The paper annotates 1,448 subtasks (mean 4.72 per task). The released subtask annotations, which the released scorer uses for the Subtask Completion Rate, contain 1,383 (mean 4.50), and the repository's own dataset check asserts 1,383.

## Paper

- Title: EmbodiedExploreGym: Completing Embodied Tasks through Exploration, Interaction, and Memory
- arXiv: [2611.36464v1](https://arxiv.org/abs/2611.36464v1) (the version checked, sha256 `08bac207…e414`)
- Hugging Face: [papers/2611.36464](https://huggingface.co/papers/2611.36464)
- Code: [NJU-LINK/EmbodiedExploreGym](https://github.com/NJU-LINK/EmbodiedExploreGym), commit `e0b23b7`
- CheckPaper report: [checkpaper.app/r/bx2sy4p27x](https://checkpaper.app/r/bx2sy4p27x)

## Findings

1. **Subtask count.** Fig. 4a and Sec. 4.2 (p. 7) give 307 tasks and 1,448 subtasks, "2 to 11 subtasks, with an average of 4.72". The 307 files in `subtasks/` at commit `e0b23b7` contain 1,383 milestones: 2 to 11 per task, mean 4.50, 65 fewer than the paper. `src/embodied_explore_bench/evaluation/check_dataset.py` sums the same milestones and asserts `units == 1383` (line 68).

SCR is the per-task fraction of these subtasks, so it matters which annotation version produced the Table 2 SCR values; the paper and the release do not say.

## Reproduce

```bash
pip install -r ../../requirements.txt
python verify.py
```

The script downloads arXiv 2611.36464v1 and checks its hash, quotes the two statements, rebuilds the `subtasks/` git tree (`f041e6b`) to check it against the commit, downloads each file and checks its blob hash, then counts milestones. Set `GITHUB_TOKEN` if the anonymous GitHub API limit is reached.

## Status

[Asked the authors](https://github.com/NJU-LINK/EmbodiedExploreGym/issues/1) on 2026-12-02, also on [Hugging Face](https://huggingface.co/papers/2611.36464).

## Author response

2026-12-01, [authors on GitHub](https://github.com/NJU-LINK/EmbodiedExploreGym/issues/1#issuecomment-7322383763): some subtask files in the initial release were an earlier annotation version; all affected files and the validation code are now updated. Checked at commit `66c0885`: the 307 files in `subtasks/` contain 1,448 subtasks (2 to 11 per task, mean 4.72) and `check_dataset.py` asserts 1448, matching the paper. `verify.py` checks the earlier commit `e0b23b7`.
