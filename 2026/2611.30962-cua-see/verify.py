"""Reproduce the check on Self-Evolving Evaluation Environments for Computer-Use Agents (CUA-SEE), arXiv:2611.30962v1.

Run: python verify.py
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from common import fetch, quote  # noqa: E402

doc = fetch("2611.30962", "v1", "337a25ba51de73266f86b60830ae01336eb491f45d5046a09386943b5380b4db")

print("Fig. 1 labels (p. 2): R0 score 79.8, R0 steps 19.3; R4 score 47.5, steps 39.3; '32.3 pts', '+103%'")
quote(doc, 2, "79.8 19.3 49.0 16.9")
quote(doc, 2, "47.5 39.3 69.7 62.9")
quote(doc, 2, "OSWorld CUA-SEE 32.3 pts +103%")

print("\nTable 2 (p. 6): Overall score and steps per agent")
rows = {
    "Kimi-K2.6": ("R0 90.0 92.9 77.8 94.1 84.6 100.0 75.0 100.0 89.0 89.0 12.5", "R4 71.6 57.7 44.9 56.2 52.8 41.7 59.3 47.7 53.6 19.0 41.8"),
    "Seed-2.1-Pro": ("R0 80.0 78.6 77.8 70.6 84.6 85.7 87.5 69.2 78.0 78.0 14.4", "R4 87.3 34.0 30.7 51.3 35.2 43.7 40.4 46.2 44.6 13.0 30.9"),
    "Gemini-3.5-Flash": ("R0 90.0 57.1 94.4 70.6 92.3 100.0 75.0 69.2 80.0 80.0 14.1", "R4 82.4 36.8 35.0 47.4 48.9 46.7 60.9 54.4 49.3 16.0 44.6"),
    "Qwen-3.7-Plus": ("R0 100.0 64.3 50.0 76.5 61.5 100.0 62.5 92.3 73.0 73.0 34.0", "R4 63.6 40.2 36.6 59.4 38.7 46.9 52.6 37.9 46.1 16.0 47.1"),
    "GPT-5.5": ("R0 80.0 64.3 61.1 70.6 61.5 100.0 87.5 46.2 68.0 68.0 22.6", "R4 50.5 43.8 30.1 38.7 26.1 37.5 73.4 68.4 44.0 18.0 31.9"),
}
s0, t0, s4, t4 = [], [], [], []
for name, (r0, r4) in rows.items():
    quote(doc, 6, r0)
    quote(doc, 6, r4)
    a, b = r0.split(), r4.split()
    s0.append(float(a[9])); t0.append(float(a[11])); s4.append(float(b[9])); t4.append(float(b[11]))
m = lambda v: sum(v) / len(v)
print(f"  mean over the five agents: R0 score {m(s0):.2f}, R0 steps {m(t0):.2f}; R4 score {m(s4):.2f}, R4 steps {m(t4):.2f}")
print(f"  R0 -> R4: score {m(s0) - m(s4):.1f} pts (Fig. 1: 32.3), steps +{100 * (m(t4) / m(t0) - 1):.0f}% (Fig. 1: +103%)")
print(f"  with Fig. 1's R0 (79.8, 19.3): {79.8 - m(s4):.1f} pts, +{100 * (m(t4) / 19.3 - 1):.0f}%")
