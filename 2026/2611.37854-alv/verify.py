"""Reproduce the check on ALV: Advancing Whole-Body Intelligence in Reverse, arXiv:2611.37854v1.

Table 2(b) success is defined as the minimum over the Noitom, OMG and ReactiveBFM tests;
Table 3 gives those per-test values. Run: python verify.py
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from common import fetch, quote  # noqa: E402

doc = fetch("2611.37854", "v1", "1af3d1f2f826e1ceda20dfeca42b082b662c1dd749cfeb4489103089baffd135")

print("Definitions (p. 7)")
quote(doc, 7, "Success and 5× open-loop fall rate (%) are the minimum and maximum across Noitom, OMG, and ReactiveBFM under 100 N random pushes, respectively.")
quote(doc, 7, "At 1×, ALV succeeds in 99.1–100% of episodes in all nine columns.")

print("\nTable 2(b): last four columns are 1× open, 5× open, 5× closed success and max fall")
quote(doc, 7, "OMG-500M [34] 0.589 41.7 0.535 65.1 26.2 43.8 27.0 7.8 37.5 38.6 95.6 63.0 38.8 9.2")
quote(doc, 7, "Kimodo-G1 [71] 0.311 82.2 0.482 45.5 57.7 84.4 55.1 33.6 85.9 120.6 89.8 8.2 – 63.2")
quote(doc, 7, "ARDY-G1 [105] 0.284 70.3 0.467 47.8 46.5 78.5 53.1 7.8 79.3 91.7 91.3 86.6 – 2.2")
quote(doc, 7, "TextOp [88] 0.525 31.2 0.552 24.2 11.6 24.2 6.6 3.9 51.2 393.3 92.6 79.6 – 5.8")
quote(doc, 7, "ALV (ours) 0.088 90.4 0.157 85.0 63.4 84.8 68.0 37.5 75.0 46.0 98.9 98.8 98.6 0.0")

print("\nTable 3, Humanoid-GPT columns (Noitom, OMG, RBFM)")
rows = {
    "OMG-500M": ("OMG-500M [34] 78.4 80.9 63.0", [78.4, 80.9, 63.0], 63.0),
    "Kimodo-G1": ("Kimodo-G1 [71] 49.0 91.8 8.2", [49.0, 91.8, 8.2], 8.2),
    "ARDY-G1": ("ARDY-G1 [105] 90.4 87.1 86.6", [90.4, 87.1, 86.6], 86.6),
    "TextOp": ("TextOp [88] 96.9 79.6 79.8", [96.9, 79.6, 79.8], 79.6),
    "OMG-500M closed": ("OMG-500M, closed loop 81.5 38.8 48.7", [81.5, 38.8, 48.7], 38.8),
    "ALV 5× open": ("ALV 100.0 99.8 98.7", [100.0, 99.8, 98.7], 98.8),
    "ALV 5× closed": ("ALV, closed loop 100.0 99.8 98.4", [100.0, 99.8, 98.4], 98.6),
}
for name, (phrase, vals, t2_value) in rows.items():
    quote(doc, 7, phrase)
    print(f"  {name:15s} min of Table 3 = {min(vals):5.1f}   Table 2 = {t2_value:5.1f}   match: {min(vals) == t2_value}")

print("\n1× open loop: Table 3 caption says every column is 99.1–100%, so the minimum is at least 99.1; Table 2 gives 98.9.")
