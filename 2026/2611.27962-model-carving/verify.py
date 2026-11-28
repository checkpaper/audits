"""Reproduce the check on Model Carving: Training Transformers That Optimize Their Own Topology, arXiv:2611.27962v1.

Run: python verify.py
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from common import fetch, quote  # noqa: E402

doc = fetch("2611.27962", "v1", "91c058c18c8a57f673a861d20b2f52ac8047487ef11f64890d497b9c04705131")

print("Claim (Sec. 4.5, p. 11)")
quote(doc, 11, "It passes with 99% test accuracy, and different seeds learned different attention-only sublayers to keep.")

print("\nTable 19 (p. 38), modular addition")
rows = [
    "0 2 attention of loop 3 layer 1 and of loop 4 layer 3 0.998",
    "1 2 attention of loop 3 layer 1 and of loop 4 layer 2 1.000",
    "2 2 attention of loop 3 layer 1 and of loop 4 layer 2 0.764",
]
for q in rows:
    quote(doc, 38, q)
kept = {r.split()[0]: " ".join(r.split()[2:-1]) for r in rows}
acc = {r.split()[0]: float(r.split()[-1]) for r in rows}
print(f"  seeds at or above 0.99: {[s for s, a in acc.items() if a >= 0.99]} of 3; seed 2 accuracy {acc['2']}")
print(f"  seeds 1 and 2 keep the same sublayers: {kept['1'] == kept['2']} ({kept['1']})")
