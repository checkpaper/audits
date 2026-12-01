# Decision-Native Multimodal Clinical Modeling via Anatomical Grounding and Confidence Calibration (arXiv:2611.32993): consistency check

Three statements do not match the paper's own tables or the released README: the 16% multiple-choice margin over the closed-source model (Table 2 gives 32.6 points), the "one to two orders of magnitude" calibration gain (Table 1 gives 1–3.5×), and the size of CT-Verdict-OOD (2,055 questions in the paper, 2,807 in the README).

## Paper

- Title: Decision-Native Multimodal Clinical Modeling via Anatomical Grounding and Confidence Calibration
- arXiv: [2611.32993v1](https://arxiv.org/abs/2611.32993v1) (the version checked, sha256 `35e112b9…c0ea`)
- Hugging Face: [papers/2611.32993](https://huggingface.co/papers/2611.32993)
- Code: [juntaoJianggavin/Radev](https://github.com/juntaoJianggavin/Radev) (commit `247f55c` checked)
- CheckPaper report: [checkpaper.app/r/zkba3n5x35](https://checkpaper.app/r/zkba3n5x35)

## Findings

1. **OOD margin (Sec. 5.2, Table 2, p. 8).** Radev-2B is said to surpass "the strongest closed-source models by 9% in binary and 16% in multiple-choice accuracy". GPT-5.4 is the only closed-source row: Noul 72.72 − 63.93 = 8.79, Choice 69.29 − 36.70 = 32.59. A 16-point gap matches Intern-Decision-4B (69.29 − 53.70 = 15.59), an open decision model.
2. **Calibration (Sec. 5.3, p. 9; Table 1, p. 7).** "This reduces calibration error by one to two orders of magnitude over the strongest baselines." The lowest baseline top-label ECE in Table 1 is 0.02 (Noul), 0.02 (Choice) and 0.07 (Score); Radev-2B has 0.01, 0.02 and 0.02, i.e. 2×, 1× and 3.5×.
3. **OOD set size (Sec. 4.2, p. 7).** The paper gives 2,055 questions (1,195 binary, 801 multiple-choice, 59 ordinal); the repository README describes "2,807 OOD questions".

## Reproduce

```bash
pip install -r ../../requirements.txt
python verify.py
```

The script downloads arXiv 2611.32993v1 and the README at the checked commit, checks both hashes, quotes the statements and table rows, and computes the margins and ECE ratios.

## Status

[Asked the authors](https://github.com/juntaoJianggavin/Radev/issues/2) on 2026-11-29.

The authors replied on 2026-11-30: (1) Jev-1.14 is also closed-source, and the 16-point Choice gap is measured against it (69.29 − 53.30 = 15.99); Table 2 will mark closed and open models. (2) "One to two orders of magnitude" refers to the Murphy reliability term (REL), about 13× below Jev-1.14 and 9× below Intern-Decision-4B, not top-label ECE; the wording will be clarified. (3) The OOD count in Sec. 4.2 will be corrected to match the release.

Update 2026-12-01 (reply on the Hugging Face paper page): the OOD count mismatch came from cases that should have been excluded being uploaded by mistake; the authors removed them and updated the release so the counts agree.
