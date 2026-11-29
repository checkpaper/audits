"""Reproduce the check on Decision-Native Multimodal Clinical Modeling via Anatomical Grounding and Confidence
Calibration (Radev), arXiv:2611.32993v1.

Run: python verify.py
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from common import download, fetch, quote  # noqa: E402

doc = fetch("2611.32993", "v1", "35e112b958bfcbbcdda5fdfa17591149e85db26cf4205f80fae705825c1fc0ea")
COMMIT = "247f55c78b8a6d2d59613dde7a039a0cd7baa4a8"
readme = download(f"https://raw.githubusercontent.com/juntaoJianggavin/Radev/{COMMIT}/README.md",
                  "radev_247f55c_README.md",
                  "58d28349acdc2e96d409d249a43e85c8135a7decd3fed5d744878ff438134f5a").read_text()

print("1. OOD margin over the closed-source model (Sec. 5.2, Table 2, p. 8)")
quote(doc, 8, "surpassing the strongest closed-source models by 9% in binary and 16% in multiple-choice accuracy.")
quote(doc, 8, "GPT-5.4 (OpenAI, 2025) 63.93 – 36.70 – 0.763 –")
quote(doc, 8, "Intern-Decision-4B (Zhu et al., 2026) 63.30 64.60 53.70 58.60 0.321 0.106")
quote(doc, 8, "Radev-2B (ours) 72.72 77.61 69.29 75.16 0.234 0.028")
print(f"  GPT-5.4 (the only closed-source row): Noul {72.72 - 63.93:.2f} pts, Choice {69.29 - 36.70:.2f} pts")
print(f"  Intern-Decision-4B (open decision model): Choice {69.29 - 53.70:.2f} pts")

print("\n2. Calibration (Sec. 5.3, p. 9; Table 1, p. 7): top-label ECE, Noul / Choice / Score")
quote(doc, 9, "This reduces calibration error by one to two orders of magnitude over the strongest baselines")
quote(doc, 7, "HealthGPT-Pro-8B (Lin et al., 2025) 62.03 68.04 77.31 0.02 0.45 35.93 55.89 67.80 0.08 0.76 0.93 0.15 0.34 0.09 0.77")
quote(doc, 7, "Intern-Decision-4B Zhu et al. (2026) 64.57 60.42 72.04 0.03 0.43 45.49 57.37 65.17 0.02 0.68 0.52 0.10 0.35 0.13 0.73")
quote(doc, 7, "Jev-1.14 (Typesafe.ai, 2025) 71.39 65.14 79.31 0.04 0.37 50.99 58.52 71.78 0.02 0.63 0.60 0.12 0.36 0.21 0.79")
quote(doc, 7, "Radev-2B(Ours) 90.08 71.79 87.79 0.01 0.15 71.33 62.06 81.91 0.02 0.41 0.39 0.06 0.54 0.02 0.41")
best = {"Noul": 0.02, "Choice": 0.02, "Score": 0.07}  # lowest baseline ECE in each family of Table 1
radev = {"Noul": 0.01, "Choice": 0.02, "Score": 0.02}
for k in best:
    print(f"  {k:6s} lowest baseline ECE {best[k]:.2f}  Radev-2B {radev[k]:.2f}  ratio {best[k] / radev[k]:.1f}x")

print("\n3. Size of CT-Verdict-OOD")
quote(doc, 7, "It contains 2,055 questions, comprising 1,195 binary, 801 multiple-choice, and 59 ordinal questions")
phrase = "plus 2,807 OOD questions on external"
if phrase not in readme:
    sys.exit("README: phrase not found")
print(f'  README (commit {COMMIT[:7]}): "{phrase}"')
