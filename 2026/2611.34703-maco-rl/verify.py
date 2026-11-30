"""Reproduce the check on Maco-RL: Scaling Agent Capabilities with Mixed-Task Reinforcement Learning, arXiv:2611.34703v1.

Run: python verify.py
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from common import fetch, quote  # noqa: E402

doc = fetch("2611.34703", "v1", "98d25d639f9e460ebd63f165fc5df5704798b5abdb924d19ce243f2b4bcc2dd8")

print("Protocol")
quote(doc, 23, "Claw-Anything 288 ClawAgent")
quote(doc, 26, "Claw-Anything uses the common 150-task subset, so its trained scores and the resulting Overall values differ from Table 1.")
quote(doc, 26, "Claw-Anything Pass@1 12.00 →71.33 [51.33, 67.33] 46.00 →52.67 [−1.33, 14.67]")

print("\nTable 1 (p. 6)")
quote(doc, 6, "Qwen3.5-27B 60.2 12.0 40.5")
quote(doc, 6, "Qwen3.8-27B 71.4 46.0 68.9")
quote(doc, 6, "Maco-RL-3.5 (S2) 73.3 64.6 54.3")
quote(doc, 6, "S2 gain over Qwen3.5-27B +13.1 +52.6")
quote(doc, 6, "Maco-RL-3.8 74.5 55.2 72.3")
quote(doc, 6, "Gain over Qwen3.8-27B +3.1 +9.2")


def on_grid(v, n):
    return any(round(100 * k / n, 1) == v for k in range(n + 1))


print("\nClaw-Anything Pass@1 in Table 1: which test-set size can give the value?")
for name, v in [("Claude-Opus-5", 34.7), ("DeepSeek-V4-Pro", 43.3), ("GLM-5.3", 30.0), ("GPT-5.6-Sol", 21.3),
                ("Kimi-K3", 28.0), ("Qwen3.5-27B", 12.0), ("Qwen3.6-27B", 14.2), ("Qwen3.8-27B", 46.0),
                ("Maco-RL-3.5 (S1)", 51.3), ("Maco-RL-3.5 (S2)", 64.6), ("Maco-RL-3.8", 55.2)]:
    print(f"  {name:17s} {v:5.1f}  k/288: {on_grid(v, 288)!s:5s}  k/150: {on_grid(v, 150)}")

print("\nGains on one test set (Table 13, 150 tasks) vs Table 1")
print(f"  Qwen3.5 -> S2:  Table 1 64.6 - 12.0 = {64.6 - 12.0:.1f}   Table 13 71.33 - 12.00 = {71.33 - 12.00:.2f}")
print(f"  Qwen3.8 -> 3.8: Table 1 55.2 - 46.0 = {55.2 - 46.0:.1f}    Table 13 52.67 - 46.00 = {52.67 - 46.00:.2f}")
