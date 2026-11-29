"""Reproduce the check on HEP-Ex-Bench: Evaluating Agentic Performance in High Energy Physics Experiment Data Analysis,
arXiv:2611.28194v1.

Run: python verify.py
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from common import fetch, quote  # noqa: E402

doc = fetch("2611.28194", "v1", "76bd10ccf8b551d7b6f45f8efd0cbb45b07e6eabdf240a6a80b88b5b7f32d991")

print("1. Number of JetCalib sealed worlds")
quote(doc, 4, "The results of HIGGSLEPMASS, HIGGSWIDTH, LEPCALIB and JETCALIB use 40, 30, 10 and 10 sealed worlds")
quote(doc, 15, "In JETCALIB, ten of the 32 worlds are timed, on one type of compute node, and all other terms use the 32 worlds.")
quote(doc, 21, "On the 32 sealed worlds, the reference agrees with the injected truths within its uncertainties.")

print("\n2. Penalty of a pull of 3")
quote(doc, 3, "a pull of 2 a penalty of 1.5, and a pull of 3 a penalty of 4.")
quote(doc, 3, "For the mass in HIGGSLEPMASS this penalty is about 4.5, that of a pull of 3 (App. B.3).")
for z in (1, 2, 3):
    print(f"  (z^2 - 1) / 2 at z = {z}: {(z * z - 1) / 2}")
print(f"  a penalty of 4.5 corresponds to z = {(2 * 4.5 + 1) ** 0.5:.2f}")
