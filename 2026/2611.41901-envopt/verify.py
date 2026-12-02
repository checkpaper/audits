"""Compare two evaluations of the same untrained models in EnvOpt (arXiv:2611.41901v1), from its public LaTeX source.

Run: python verify.py
"""
import gzip
import io
import pathlib
import re
import sys
import tarfile

import fitz  # PyMuPDF

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1]))
from common import download  # noqa: E402

src = download("https://arxiv.org/e-print/2611.41901v1", "2611.41901v1-src.tar.gz",
               "fef037035b103cca694e9308e2c6cdbb63b979628ba8c7b004aa83d106165068")
tar = tarfile.open(fileobj=io.BytesIO(gzip.decompress(src.read_bytes())))


def read(name):
    return tar.extractfile(name).read().decode()


fig = read("figures/joint_optimization_float.tex").splitlines()
print("1. Fig. 6a dev curves (figures/joint_optimization_float.tex, comment lines 1-27)")
for line in fig[1:3]:
    print("  " + line)
rows = {}
block = None
for line in fig[3:27]:
    if line.startswith("% 4B"):
        block = "4B"
    elif line.startswith("% 8B"):
        block = "8B"
    else:
        it, *vals = line[1:].split()
        rows[block, int(it)] = [float(v) for v in vals]
orig = {"4B": [29.74, 22.58, 5.35], "8B": [30.70, 45.83, 17.70]}  # from the comment on line 3
assert f"4B {'/'.join(f'{v:.2f}' for v in orig['4B'])}; 8B {'/'.join(f'{v:.2f}' for v in orig['8B'])}" in fig[2]
for model in ("4B", "8B"):
    r0, r10 = rows[model, 0], rows[model, 10]
    for j, bench in enumerate(["Tau2", "BFCL", "AppWorld TGC"]):
        print(f"  {model} {bench:<12} plotted R0 {r0[j]:6.2f}  original R0 {orig[model][j]:6.2f}  R10 {r10[j]:6.2f}  "
              f"gain {r10[j] - r0[j]:+6.2f} vs {r10[j] - orig[model][j]:+6.2f}")

print("2. ACEBench for the untrained models")
table = read("tables/benchmark_results.tex")
for line in table.splitlines():
    if line.startswith("% ACEBench values") or "| None |" in line:
        print("  " + line)
print("  Fig. 6b OOD panel (figures/joint_optimization.pdf) labels the base models 35.56 (4B) and 44.72 (8B) on ACEBench,"
      " with EnvOpt-Joint 36.11 (+0.56 pp) and 48.89 (+4.17 pp).")
pdf = tar.extractfile("figures/joint_optimization.pdf").read()
labels = re.sub(r"\s+", " ", fitz.open(stream=pdf, filetype="pdf")[0].get_text())
assert "35.56 36.11 +0.56 pp 44.72 48.89 +4.17 pp ACEBench" in labels
print("  confirmed in the figure PDF: '35.56 36.11 +0.56 pp 44.72 48.89 +4.17 pp ACEBench'")
print(f"  4B: 35.56 vs 41.11 ({35.56 - 41.11:+.2f}); against 41.11 the joint result 36.11 is {36.11 - 41.11:+.2f} pp")
print(f"  8B: 44.72 vs 43.89 ({44.72 - 43.89:+.2f}); against 43.89 the joint result 48.89 is {48.89 - 43.89:+.2f} pp")
