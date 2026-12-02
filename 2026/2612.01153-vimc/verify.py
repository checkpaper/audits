"""Check reported MiniGrid success rates in VIMC (arXiv:2612.01153v1) against 8 seeds x 32 held-out episodes.

Run: python verify.py
"""
import math
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1]))
from common import fetch, quote  # noqa: E402

doc = fetch("2612.01153", "v1", "c62bc47ec6b60a245ba49ec9e3bfe56f84004d0d1b2749f511c4effa8aec9bc9")

print("Protocol")
quote(doc, 6, "32 held-out test instances across 8 seeds")
quote(doc, 16, "VIMC-Pro reached the goal in 187 of 256 episodes (32 held-out levels per training seed)")
quote(doc, 18, "mean and sample standard deviation over all 8 completed seeds")
print("  Each seed's success rate is c/32 (c = 0..32), so the 8-seed mean is k/256 (steps of 0.390625 points).")


def nearest(mean):
    k = mean * 2.56
    return k, 100 * math.floor(k) / 256, 100 * math.ceil(k) / 256


def any_seeds(mean):
    """Seed counts n = 1..8 (32 episodes each) for which the mean rounds to the printed value."""
    return [n for n in range(1, 9) if abs(round(mean * 32 * n / 100) * 100 / (32 * n) - mean) <= 0.005]


print("1. Means that are not k/256")
for page, phrase, mean in [(15, "Random sampling 0.45±0.05 56.17±6.24", 56.17),
                           (19, "CLIP [52] 0.49±0.12 58.31±7.89", 58.31),
                           (19, "SigLIP 2 0.59±0.03 74.07±8.23", 74.07)]:
    quote(doc, page, phrase)
    k, lo, hi = nearest(mean)
    print(f"  {mean}: k = {k:.2f}, nearest attainable {lo:.2f} / {hi:.2f}; seed counts that fit: {any_seeds(mean) or 'none of 1-8'}")
quote(doc, 7, "grouping alone raises MiniGrid success from 56.17% to 56.64%")


def sds(mean, n=8):
    """Total successes and total^2/n. With integer seed counts c_i, SS = sum c_i^2 - total^2/n, where sum c_i^2 is an integer."""
    total = round(mean * 32 * n / 100)
    return total, total * total / n


print("2. Sample SDs that no set of 8 integer seed results can give")
for page, phrase, mean, sd in [(19, "SigLIP 2 [61] 0.47±0.11 53.13±4.59", 53.13, 4.59),
                               (22, "ICR-RL w.o. 95% 0.51±0.16 66.80±12.36", 66.80, 12.36)]:
    quote(doc, page, phrase)
    total, base = sds(mean)
    target = (sd / 3.125) ** 2 * 7 + base  # implied sum of squared seed counts
    lo, hi = math.floor(target), math.ceil(target)
    sd_lo = 3.125 * math.sqrt((lo - base) / 7)
    sd_hi = 3.125 * math.sqrt((hi - base) / 7)
    print(f"  {mean}±{sd}: {total} successes over 8 seeds; implied sum of squared seed counts {target:.2f} (must be an integer); "
          f"neighbours give SD {sd_lo:.3f} or {sd_hi:.3f}")
