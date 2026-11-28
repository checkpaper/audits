"""Reproduce the check on LookAnything: A Foundation Model for Holistic Gaze Following, arXiv:2611.32351v1.

Run: python verify.py
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from common import fetch, quote  # noqa: E402

doc = fetch("2611.32351", "v1", "13c3894b4f9ab196c73b253f4e6375c75355fdbf35f499131c5b014262725acf")

print("Table 3 (p. 8): Avg. L2/AUC, VAT, GazeFollow (L2, Min L2, AUC), ChildPlay, GazeHOI (L2, AUC, GazeAcc), GOO-Real")
quote(doc, 8, "Avg. VAT GazeFollow ChildPlay GazeHOI GOO-Real Method L2↓ AUC↑ L2↓ AUC↑ L2↓ Min L2↓AUC↑ L2↓ AUC↑ L2↓ AUC↑GazeAcc↑ L2↓ AUC↑")
rows = {
    "Recasens et al.": "Recasens et al. [7] 0.253 0.809 0.242 0.789 0.227 0.155 0.857 0.292 0.754 0.259 0.817 0.371 0.245 0.829",
    "Lian et al.": "Lian et al. [46] 0.226 0.835 0.242 0.789 0.189 0.119 0.885 0.292 0.754 0.200 0.877 0.561 0.205 0.868",
    "Gaze-LLE (ViT-B)": "Gaze-LLE (ViT-B) [11] 0.132 0.930 0.105 0.932 0.104 0.045 0.956 0.115 0.945 0.162 0.906 0.705 0.175 0.909",
    "Gaze-LLE (ViT-L)": "Gaze-LLE (ViT-L) [11] 0.127 0.929 0.100 0.937 0.098 0.041 0.958 0.102 0.950 0.160 0.907 0.710 0.173 0.915",
    "LookAnything": "LookAnything (Ours) 0.109 0.942 0.098 0.941 0.091 0.048 0.945 0.094 0.956 0.130 0.940 0.771 0.132 0.927",
}
vals = {}
for name, q in rows.items():
    quote(doc, 8, q)
    vals[name] = [float(x) for x in q.split()[-14:]]

print("\n1. Avg. columns vs the mean of the five benchmarks")
for name, v in vals.items():
    l2 = [v[2], v[4], v[7], v[9], v[12]]
    auc = [v[3], v[6], v[8], v[10], v[13]]
    print(f"  {name:18s} Avg L2 {v[0]:.3f} (mean {sum(l2) / 5:.4f})   Avg AUC {v[1]:.3f} (mean {sum(auc) / 5:.4f})")

print("\n2. Recasens et al. vs Lian et al.")
a, b = vals["Recasens et al."], vals["Lian et al."]
for name, idx in [("VAT", (2, 3)), ("GazeFollow", (4, 5, 6)), ("ChildPlay", (7, 8)), ("GazeHOI", (9, 10, 11)), ("GOO-Real", (12, 13))]:
    same = all(a[i] == b[i] for i in idx)
    print(f"  {name:10s} Recasens {[a[i] for i in idx]}  Lian {[b[i] for i in idx]}  identical: {same}")
