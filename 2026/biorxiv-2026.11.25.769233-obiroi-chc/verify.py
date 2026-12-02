"""Reproduce the checks on Rossi et al., "A hydrocarbon pheromone mediates ant group cohesion",
bioRxiv 10.64898/2026.11.25.769233 (v1), against the released repository. Run: python verify.py
"""
import csv
import pathlib
import re
import statistics
import sys
import urllib.error
import urllib.request

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from common import download, fetch_url, page_text  # noqa: E402

doc = fetch_url("https://www.biorxiv.org/content/10.64898/2026.11.25.769233v1.full.pdf",
                "biorxiv-2026.11.25.769233v1.pdf",
                "f45c4a3cb8000558f22940cced0053fa1669dff6a3b7a7d8e23cd2d6683207ac")
RAW = "https://raw.githubusercontent.com/MatteoRossiRU/Obiroi_aggregation/4f8ae4cce4cdaff48264736e609a8badbc876597/"
table = download(RAW + "data/Fig5A_FigS7A_table_CHC_clonal_lines_and_nest.txt", "obiroi-table.txt",
                 "6e7241cc62e88ba1bf7857dc2b8d9ff2d5c0f95a2ecca516b8320c1abc3c4922")
meta = download(RAW + "data/Fig5A_FigS7A_metadata_clonal_lines_and_nest.txt", "obiroi-meta.txt",
                "79d3ff5c5605140a70e302b82c287e118e5ec7737376552508a72283ad319d51")

# Table S1 (p. 32): the last "mean ± SD" on each compound row is the nest B column.
text = page_text(doc, 32)
body = text[text.index("Table S1. CHC compounds"):text.index("The table lists")]
rows = re.findall(r"(\d+\.\d+ ± \d+\.\d+ ){4}(\d+\.\d+) ± (\d+\.\d+)", body)
printed = [(float(a), float(b)) for _, a, b in rows]
assert len(printed) == 12, len(printed)

# Released table: R write.table layout (a row-name column ahead of the header), one row per compound.
lines = list(csv.reader(table.read_text().splitlines(), delimiter="\t"))
header, data = lines[0], lines[1:]
nests = [r[0] for r in csv.reader(meta.read_text().splitlines(), delimiter="\t") if r and r[-1] == "Nest"]
print("nest samples in the released metadata:", ", ".join(nests))
offset = len(data[0]) - len(header)
cols = {name: i + offset for i, name in enumerate(header)}

print("\n1. Table S1 'nest B' column vs the released nest samples (mean ± SD, %)")
print(f"  {'compound':34s} {'printed':>14s} {'N1-N8':>14s} {'N1-N7':>14s}")
dev8 = dev7 = 0
for row, (m, s) in zip(data, printed):
    v8 = [float(row[cols[n]]) for n in nests]
    v7 = v8[:7]
    a8, a7 = (statistics.mean(v8), statistics.stdev(v8)), (statistics.mean(v7), statistics.stdev(v7))
    dev8 = max(dev8, abs(a8[0] - m), abs(a8[1] - s))
    dev7 = max(dev7, abs(a7[0] - m), abs(a7[1] - s))
    print(f"  {row[1][:34]:34s} {m:6.2f} ± {s:5.2f} {a8[0]:6.2f} ± {a8[1]:5.2f} {a7[0]:6.2f} ± {a7[1]:5.2f}")
print(f"  largest difference from the printed values: all 8 samples {dev8:.2f}; N1-N7 only {dev7:.3f}")

print("\n2. Data files the analysis scripts read, requested from data/ at the same commit")


def exists(url):
    try:
        urllib.request.urlopen(urllib.request.Request(url, method="HEAD"), timeout=60)
        return True
    except urllib.error.HTTPError as e:
        if e.code == 404:
            return False
        raise


for script, sha in [("Fig5A_CHC_clonal_lines_and_nest_heatmap.R", "030f126c71ac627418ebe3b4ab8726f4e7be7fe67db781a68fc490babb400c6b"),
                    ("Fig4_FigS6_prop_time_spentonCHCpatch_or_hexane_.R", "4c11b7f3530f38c5e512faaf99395497a1c7b93a52d84289087e1d3c41d3656b")]:
    lines = download(RAW + "analysis_code/" + script, "obiroi-" + script, sha).read_text().splitlines()
    for n, line in enumerate(lines, 1):
        m = re.search(r'read\.table\("([^"]+)"', line)
        if m:
            print(f"  {script} line {n}: {m.group(1)} -> {'found' if exists(RAW + 'data/' + m.group(1)) else 'not in data/'}")
