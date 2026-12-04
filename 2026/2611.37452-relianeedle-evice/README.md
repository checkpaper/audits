# When Does Temporal Grounding Help Video Reasoning? (arXiv:2611.37452): train/benchmark overlap check

App. F says no EviCe video appears in ReliaNeedle. In the released datasets, 90 of the 646 ReliaNeedle needles come from Charades videos that are also EviCe training videos, and 25 of those items have the same question and answer in EviCe. The released EviCe has 1,524 Charades samples; Table 7 does not list Charades.

## Paper

- Title: When Does Temporal Grounding Help Video Reasoning?
- arXiv: [2611.37452v1](https://arxiv.org/abs/2611.37452v1) (the version checked, sha256 `bbc1888e…05d4`)
- Hugging Face: [papers/2611.37452](https://huggingface.co/papers/2611.37452)
- Code: [shuyansy/TGR-Reliance](https://github.com/shuyansy/TGR-Reliance)
- Data checked: [sy1998/ReliaNeedle](https://huggingface.co/datasets/sy1998/ReliaNeedle) at `2cd9be6c`, [sy1998/EviCe](https://huggingface.co/datasets/sy1998/EviCe) at `a7110126`
- CheckPaper report: [checkpaper.app/r/868cu2ddhe](https://checkpaper.app/r/868cu2ddhe)

## Findings

1. **Paper.** App. D (p. 18): "Needles are clips from STAR [86] and Charades [73]". App. F.1 (p. 19-20): "Matching video hashes, no video of EviCe appears in ReliaNeedle". Table 7 (p. 21) lists twelve EviCe sources, none of them Charades.
2. **Released EviCe.** `video_sources.json` labels 1,524 of 20,624 samples as Charades (936 distinct Charades videos).
3. **Shared source videos.** 646 ReliaNeedle items record a Charades needle video; for 90 of them that Charades video is also in EviCe.
4. **Same question and answer.** For 25 of the 90, EviCe has the identical question with the same answer, and its evidence span overlaps the clip used as the needle (all 25 are listed by the script).

A ReliaNeedle video is a Charades clip inserted into a Video-MME video, so its file hash differs from the Charades video in EviCe; hash matching would not detect this overlap. The released EviCe may also differ from the version used for training. The paper's numbers were not recomputed.

## Reproduce

```bash
pip install -r ../../requirements.txt
python verify.py
```

The script downloads the PDF and the two annotation files at the pinned dataset revisions, checks their hashes, and matches Charades video IDs, questions and answers.

## Status

[Asked the authors](https://github.com/shuyansy/TGR-Reliance/issues/1) on 2026-12-02, also on [Hugging Face](https://huggingface.co/papers/2611.37452). The authors reproduced the overlap on 2026-12-03 and removed it from the release.

## Author response

[2026-12-03](https://github.com/shuyansy/TGR-Reliance/issues/1#issuecomment-7379158277), shuyansy: the authors reproduced the numbers. The EviCe release on Hugging Face (a7110126) was exported before the overlap filtering against ReliaNeedle; the training set behind the paper's results is the deduplicated one. Release commit 89e6e950 removes every EviCe sample whose source video is a ReliaNeedle needle: 150 samples over 97 videos, covering 96 needle videos (the 90 found here under the Charades label plus 6 labelled LLaVA-Video-178K). The release now has 20,474 samples over 17,224 videos. The paper will update the deduplication description in App. F.1 and the source list in Table 7.
