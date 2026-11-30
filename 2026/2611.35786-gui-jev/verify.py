"""Reproduce the check on GUI-JEV: Grounded Action Selection for Fast GUI Automation, arXiv:2611.35786v1.

OSWorld-G accuracies should be k/N for one item count N. Find the N that fits the column
and test the two values that do not fit it. Run: python verify.py
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from common import fetch, quote  # noqa: E402

doc = fetch("2611.35786", "v1", "252cb2e06842fbf3b3bb7f5ab42fbd5ce73a8aa955146f23a09dd5ab0b85b5af")

print("Table 1 (p. 9), OSWorld-G score is the 5th number after the model size")
quote(doc, 9, "Qwen3.8-Max [19] 2.4T 92.77 2.847 73.43 4.08 77.48 2.67")
quote(doc, 9, "Qwen3.8-27B [20] 27B 96.23 1.94 74.89 2.93 66.84")
quote(doc, 9, "Qwen3.5-397B [18] 397B 94.50 5.17 69.26 25.89 69.50")
quote(doc, 9, "MAI-Gym [21] 9B 89.47 0.58 31.12 1 43.62")
quote(doc, 9, "Qwen-CUA [13] 397B-A17B 73.98 3.31 42.19 3.24 65.07")
quote(doc, 9, "VideoJev [32] 35B-A3B 43.00 0.78 8.03 0.912 15.25")
quote(doc, 9, "Visual Jev [30] 4B 18.63 1.33 4.87 1.474 12.41")
quote(doc, 9, "SII-DECISION-4B [10] 4B 45.13 1.34 8.35 1.346 14.89")
quote(doc, 9, "SII-DECISION-27B [10] 27B 51.42 2.41 10.56 2.417 24.65")
quote(doc, 9, "CUA-S1 [5] 4B 10.80 0.397 10.00 0.879 12.40")
quote(doc, 9, "Qwen3.5-35B [18] base model 35B-A3B 95.20 1.31 67.40 8.98 64.50")
quote(doc, 9, "GUI-Owl-1.5-32B [28] 32B 95.05 2.64 71.28 2.91 65.72 2.71")
quote(doc, 9, "GUI-JEV 35B-A3B 97.72 0.417 79.95 0.492 75.58 0.264")
print("Table 3 (p. 10) and Table S6 (p. 17)")
quote(doc, 10, "Stage 1: Grounding 94.65 57.24 68.26 Stage 2: General agent with grounding replay 97.56 75.77 72.16")
quote(doc, 10, "Stage 3: type-free adaptation 97.72 79.95 75.58")
quote(doc, 17, "OSWorld-G 50.89 68.26 73.58 75.58")

column = {
    "Qwen3.8-Max": 77.48, "Qwen3.8-27B": 66.84, "Qwen3.5-397B": 69.50, "MAI-Gym": 43.62,
    "Qwen-CUA": 65.07, "VideoJev": 15.25, "Visual Jev": 12.41, "SII-DECISION-4B": 14.89,
    "SII-DECISION-27B": 24.65, "CUA-S1": 12.40, "Qwen3.5-35B base": 64.50,
    "Table 3 Stage 1": 68.26, "Table 3 Stage 2": 72.16, "Table S6 1x1": 50.89, "Table S6 4x4": 73.58,
}
tested = {"GUI-Owl-1.5-32B": 65.72, "GUI-JEV": 75.58}


def fits(value, n):
    """True if some k/n rounds to the value (values ending in 0 may be printed from one decimal)."""
    one_decimal = round(value * 100) % 10 == 0
    return any(round(100 * k / n, 2) == value or (one_decimal and round(100 * k / n, 1) == round(value, 1))
               for k in range(n + 1))


ns = [n for n in range(100, 2001) if all(fits(v, n) for v in column.values())]
print(f"\nItem counts 100-2000 that fit all {len(column)} other OSWorld-G values: {ns}")
n = ns[0]
for name, value in tested.items():
    near = [f"{k}/{n} = {100 * k / n:.2f}" for k in range(n + 1) if abs(100 * k / n - value) < 0.2]
    print(f"  {name} {value}: fits {n}? {fits(value, n)}   nearest: {', '.join(near)}")
print("Item counts 100-3000 that fit every value including these two:",
      [m for m in range(100, 3001) if all(fits(v, m) for v in list(column.values()) + list(tested.values()))])
