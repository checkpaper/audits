"""Reproduce the check on Warman et al., "High-throughput phenotyping reveals natural variation in tomato pollen
responses to heat stress", bioRxiv 10.64898/2026.11.19.767983 (v1).

Compares the imaging interval in the Methods with the frame counts given later in the Methods.
Run: python verify.py
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from common import fetch_url, quote  # noqa: E402

doc = fetch_url("https://www.biorxiv.org/content/10.64898/2026.11.19.767983v1.full.pdf",
                "biorxiv-2026.11.19.767983v1.pdf",
                "ca1dd1f70a1c121591e545a17c1348c18c514bc9165eaff123bacddfe4197bcc")

print("Methods, p. 14")
quote(doc, 14, "We acquired images of germinating pollen every two minutes for two hours")
print("Methods, p. 17")
quote(doc, 17, "time series were acquired using two cameras operating at different frame rates")
quote(doc, 17, "camera 2 (66 frames per time series)")
quote(doc, 17, "camera 1 (83 frames per time series)")

minutes, step = 120, 2
print(f"\nEvery {step} min for {minutes} min, counting both ends: {minutes // step + 1} frames")
for cam, frames in (("camera 1", 83), ("camera 2", 66)):
    print(f"{cam}: {frames} frames over {minutes} min = {minutes / (frames - 1):.2f} min apart; "
          f"{frames} frames {step} min apart span {(frames - 1) * step} min")
