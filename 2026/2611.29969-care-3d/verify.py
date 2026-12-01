"""Reproduce the check on CARE-3D (arXiv:2611.29969v1) against its released code
(xiaoqian-UQ/CARE-3D at 1243c4e). Run: python verify.py
"""
import pathlib
import sys
from fractions import Fraction

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from common import download, fetch, quote  # noqa: E402

doc = fetch("2611.29969", "v1", "b791b2bfcff1f9b7f991b95054ca6355de9ac28e7d69c9ca3a00d268a6df7d17")
COMMIT = "1243c4e133e46b4c0a1981d92cc534d28eb64ab2"
FILES = {
    "scripts/rl/train_care3d.sh": "6fea73639dcff6bc678ba9e300ad671675f7da315d23aed4fc4b797b3d3af35b",
    "scenecot_verl/agent/scenecot_agent_loop_manager.py": "39a823238fba50b6a4137bf4883439f5b4478c29f2cc2b51373e365c920c3fcb",
    "scenecot_verl/agent/gcs_coverage.py": "a67c0a35885f9b0e150f4782f0a78a8ede2363a5aad2c684e5c91e274799c87c",
}
src = {}
for f, h in FILES.items():
    url = f"https://raw.githubusercontent.com/xiaoqian-UQ/CARE-3D/{COMMIT}/{f}"
    src[f.rsplit("/", 1)[1]] = download(url, "care3d-" + f.rsplit("/", 1)[1], h).read_text().splitlines()


def show(f, *lines):
    for n in lines:
        print(f"  {f}:{n}: {src[f][n - 1].strip()}")


print("1. Group composition")
quote(doc, 5, "The resulting GRPO group contains eight rollouts: six free rollouts and two coverage rollouts.")
quote(doc, 12, "Each GRPO group contains six free rollouts and two GCS coverage rollouts.")
quote(doc, 8, "The two K = 2 variants use the same budget of six free and two coverage rollouts per prompt.")
quote(doc, 9, "2 (GCS) 65.7 64.5 25.7 4 64.4 60.9 23.4")
print(" Released training script (its header cites paper Table 8):")
show("train_care3d.sh", 9, 42, 47, 48)
show("scenecot_agent_loop_manager.py", 194, 195, 265)
print("  With these defaults: steps before 200 use 2 coverage + 6 free; from step 200 on (about two thirds of 600 steps) min(K, 1) = 1 coverage + 7 free.")
print("  A K = 4 run is capped the same way, so K = 2 and K = 4 share the 7 + 1 group from step 200 on.")

print("\n2. Tool selection rule")
quote(doc, 5, "GCS selects the two distinct tools with the lowest counts, including tools with zero occurrences")
show("gcs_coverage.py", 46, 55, 64)
counts = {"prob": 0, "loc_rect": 3, "loc_polar": 1, "highlight": 2}
rest = {m: Fraction(1, c + 1) for m, c in counts.items() if c > 0}
total = sum(rest.values())
print(f"  Example counts {counts}: paper rule picks prob + loc_polar every time.")
print("  Code: prob is taken first (zero count), then the second tool is drawn with weight 1/(count+1):")
for m, w in rest.items():
    print(f"    {m:10s} probability {float(w / total):.3f}")
