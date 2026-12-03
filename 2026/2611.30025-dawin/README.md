# DAWIN: Damped Atomic Wave Integration Neurons (arXiv:2611.30025): data provenance check

The paper reports Table 2 results on PhysioNet Challenge 2012, ETH/UCY + JAAD and MuJoCo Walker2d-v5 and links its code as "Code & Benchmarks". In that code, the benchmark runner never passes a data location, and without one the loaders generate synthetic PhysioNet patients and synthetic pedestrian trajectories; Walker2d-v5 is routed away from the MuJoCo simulator to an analytic system. The paper names only two synthetic tasks (damped oscillator, dt-irrelevant control).

## Paper

- Title: Damped Atomic Wave Integration Neurons (DAWIN): A Universal Primitive for Continuous-Time Spatiotemporal Learning
- arXiv: [2611.30025v1](https://arxiv.org/abs/2611.30025v1) (the version checked, sha256 `ac21788b…b806`)
- Hugging Face: [papers/2611.30025](https://huggingface.co/papers/2611.30025)
- Code: [yumakemore/DAWIN](https://github.com/yumakemore/DAWIN) at commit `3bb6ada` (files pinned by sha256)
- CheckPaper report: [checkpaper.app/r/haetd5bte7](https://checkpaper.app/r/haetd5bte7)

## Findings

1. `run_dawin_experiments.py:672` calls `get_benchmark_bundle(args.task)`, its only call, with no `data_root`. Neither the runner nor `run_all_dawin_benchmarks.py` has an argument or line for a data location.
2. `dawin_datasets.py:511-516`: with no `raw_dir`, PhysioNet loading falls back to `_generate_synthetic_physionet(n_patients=400)`. Lines 757-763 do the same for ETH/UCY + JAAD (`_generate_synthetic_pedestrian_trajectories`, 420 agents).
3. `dawin_datasets.py:203`: `if has_gym and env_name != 'Walker2d-v5'`, so Walker2d-v5 always takes the `else` branch (line 245), a linear + sin system (line 264).
4. Table 2 (p. 15) lists PhysioNet-12 mortality validation AUROC 1.0000 ± 0.0000 for five of six models.

Real PhysioNet or ETH data could have been loaded with unreleased code or a local edit; the paper does not say. Which data produced Table 2 is the question for the authors.

## Reproduce

```bash
pip install -r ../../requirements.txt
python verify.py
```

The script downloads arXiv 2611.30025v1 and the three code files at commit `3bb6ada`, checks their hashes, quotes the paper and prints the code lines above.

## Status

[Asked the authors](https://github.com/yumakemore/DAWIN/issues/1) on 2026-12-01.

The authors replied on 2026-12-01: the v1 and v2 Table 2 runs for PhysioNet-2012 and ETH/UCY + JAAD used the built-in synthetic generators, because the runners had no data-root option (this also explains the 1.0000 validation AUROC). HalfCheetah-v5, Hopper-v5 and Reacher-v5 ran live MuJoCo rollouts, while Walker2d-v5 hit the line 203 guard left from early testing and used the analytic system. Repository v1.0.6 will add `--data-root`, remove the Walker2d-v5 guard and log any fallback to generated data; arXiv v3 will state this and add runs on the external datasets.

Update 2026-12-01: [v1.0.6](https://github.com/yumakemore/DAWIN/releases/tag/v1.0.6) adds `--data-root` and `--strict-real-data` (fail instead of falling back to generated data), removes the Walker2d-v5 bypass, and records the data source in every results file. arXiv v3 is pending.

Update 2026-12-03: [arXiv v3](https://arxiv.org/abs/2611.30025v3) (2 Dec 2026) reruns all 10 seeds on PhysioNet-2012, ETH/UCY + JAAD and live MuJoCo Walker2d-v5 under `--strict-real-data`, and updates Sec. 6, Tables 2–3 and Figures 1–2 (for example PhysioNet-12 mortality AUROC 0.7800 ± 0.0104). [v1.0.8](https://github.com/yumakemore/DAWIN/releases) ships the external data bundle and reproduction commands. This check covers v1 only.
