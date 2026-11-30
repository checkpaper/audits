"""Reproduce the check on DAWIN (arXiv:2611.30025v1) against its released code (yumakemore/DAWIN at 3bb6ada).

The paper reports results on PhysioNet Challenge 2012, ETH/UCY + JAAD and MuJoCo Walker2d-v5.
This script shows which data the released benchmark runner loads for those tasks. Run: python verify.py
"""
import pathlib
import re
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from common import download, fetch, quote  # noqa: E402

doc = fetch("2611.30025", "v1", "ac21788b0fbf8e79dd5bf362a3efa0fe4e76904feabb8ac021d8cd3976c0b806")
COMMIT = "3bb6adad15158582dac1a032f86b4898fab55155"
FILES = {
    "run_dawin_experiments.py": "73e973d85b78bbcd944a66127a7f6efa66e80cbf988cdf52a444e810784e1524",
    "dawin_datasets.py": "2547eded96228efbc0a4fddd5340408288834882ff73e7c42914df2c1c410037",
    "run_all_dawin_benchmarks.py": "1838dab4761dcc44328a17e7ecb8de8652435ff6309c71dfae09ffb9b24d9a2e",
}
src = {f: download(f"https://raw.githubusercontent.com/yumakemore/DAWIN/{COMMIT}/{f}", f"dawin-{f}", h)
       .read_text().splitlines() for f, h in FILES.items()}


def show(f, n):
    print(f"  {f}:{n}: {src[f][n - 1].strip()}")


print("Paper")
quote(doc, 1, "Code & Benchmarks: https://github.com/yumakemore/DAWIN")
quote(doc, 7, "(HalfCheetah-v5, Hopper-v5, Reacher-v5, Walker2d-v5)")
quote(doc, 7, "patient-disjoint PhysioNet Challenge 2012 clinical sequences")
quote(doc, 7, "agentdisjoint ETH/UCY + JAAD pedestrian trajectories")
quote(doc, 15, "PhysioNet-12 (Mortality) DAWIN (Ours) 246,657 1.0000 ± 0.0000 0.9993 ± 0.0015")
print("  The only synthetic tasks the paper names are damped_oscillator and dt_irrelevant (p. 7).")

print("\n1. The runner never passes a data location")
show("run_dawin_experiments.py", 672)
calls = [n + 1 for n, l in enumerate(src["run_dawin_experiments.py"]) if "get_benchmark_bundle(" in l]
print(f"  get_benchmark_bundle calls: lines {calls}")
for f in ("run_dawin_experiments.py", "run_all_dawin_benchmarks.py"):
    hits = [n + 1 for n, l in enumerate(src[f]) if re.search(r"data_root|data-root|raw_dir|npz", l)]
    print(f"  {f}: lines mentioning data_root/raw_dir/npz: {hits}")
show("dawin_datasets.py", 850)

print("\n2. Without a data location the loaders generate synthetic data")
for n in (510, 511, 512, 513, 514, 515, 516):
    show("dawin_datasets.py", n)
for n in (757, 758, 759, 760, 761, 762, 763):
    show("dawin_datasets.py", n)

print("\n3. Walker2d-v5 is excluded from the gymnasium branch")
show("dawin_datasets.py", 203)
show("dawin_datasets.py", 245)
show("dawin_datasets.py", 264)
print("  so Walker2d-v5 always uses the analytic linear + sin system, not the MuJoCo simulator.")
