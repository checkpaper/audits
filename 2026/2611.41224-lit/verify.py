"""Reproduce the checks on LiT, arXiv:2611.41224v1.

Run: python verify.py
"""
import pathlib
import re
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from common import download, fetch, page_text, quote  # noqa: E402

doc = fetch("2611.41224", "v1", "5e42224268dc4d42c855b5a3e77cae8ff6a2fbe7ad1a5b1cf0509b434d24ca47")
RAW = "https://raw.githubusercontent.com/declare-lab/LiT/9636c39bff5e50534de3e79b4a3314bbc32a1fe8/scripts/local/"


def lines(path, name, sha):
    return download(RAW + path, name, sha).read_text().splitlines()


def show(src, name, numbers):
    for n in numbers:
        print(f"  {name} line {n}: {src[n - 1].strip()}")


print("1. Learning-rate selection for TRACE")
quote(doc, 4, "We sweep learning rates over {3 × 10−5, 5 × 10−5, 1 × 10−4, 2 × 10−4, 5 × 10−4, 1 × 10−3, 2 × 10−3} for both methods")
quote(doc, 4, "For each model, method, and setting, we select the learning rate that achieves the best performance on the TRACE validation set")
readme = lines("trace_pipeline/README.md", "lit-trace-README.md",
               "f4d8bed5454852ae82d6daf32a07b5a347f8c9a7452afbbe8c7ac1260038c10e")
show(readme, "trace_pipeline/README.md", [18, 19, 34, 35, 36])
export = lines("tools/export_trace_matrices.py", "lit-export_trace_matrices.py",
               "d0bc298df960624197e858573f86530d6f6058ad87f963c4878a84093e96017f")
show(export, "tools/export_trace_matrices.py", [29, 30, 31, 32, 36])

print("\n2. Table 4 vs the table values recorded in math_eval/table1_regrade.py")
regrade = lines("math_eval/table1_regrade.py", "lit-table1_regrade.py",
                "bc3d6e00438580b0287c165e498fc70ebfd370005cabbea0aea9b240c34d9b4a")
show(regrade, "math_eval/table1_regrade.py", [1, 19, 134])
methods = ["Vanilla", "GRPO Full", "GRPO LoRA", "GRPO LiT", "DAPO Full", "DAPO LoRA", "DAPO LiT"]
repo = {}
for line in regrade[69:72]:
    model, body = re.match(r"\s*'(\w+)': (.*),?$", line).groups()
    repo[model] = eval(body.rstrip(","))  # literal list of 7 rows x 6 benchmarks

text = page_text(doc, 8)
quote(doc, 8, "LiT achieves the highest average accuracy across all six evaluated settings")
benches = ["MATH500", "AIME25", "AMC23", "Minerva", "Olympiad", "College"]
paper = {m: [[0.0] * 6 for _ in range(7)] for m in ["4B", "8B", "9B"]}
for b, bench in enumerate(benches):
    vals = [float(x) for x in re.search(bench + r" ((?:[\d.]+ ){20}[\d.]+)", text).group(1).split()]
    for k, m in enumerate(["4B", "8B", "9B"]):
        for i in range(7):
            paper[m][i][b] = vals[7 * k + i]

same = 0
for m in ["4B", "8B", "9B"]:
    for i, meth in enumerate(methods):
        match = all(abs(p - r) < 0.006 for p, r in zip(paper[m][i], repo[m][i]))
        same += 6 * match
        pa, ra = sum(paper[m][i]) / 6, sum(repo[m][i]) / 6
        print(f"  Qwen {m:2} {meth:9}  paper avg {pa:6.2f}  repo avg {ra:6.2f}  {'same' if match else 'differs'}")
print(f"  identical cells: {same} of 126")
g = {meth: sum(repo['8B'][i]) / 6 for i, meth in enumerate(methods) if meth.startswith('GRPO')}
print("  Qwen3-8B GRPO with the repo values: " + ", ".join(f"{k} {v:.2f}" for k, v in g.items()))
