"""Reproduce the check on DeRaad, Schedl, Pizarro et al., "The contrasting evolutionary forces of isolation and
introgression shape the evolutionary history of the enigmatic subspecies Aphelocoma californica cana",
bioRxiv 10.64898/2026.12.01.770492 (v1).

1. The Results say that in each A. californica cana individual the timing of inbreeding and introgression does not
   differ significantly; the authors' released output (vis.ROH.vs.Anc.html) gives p = 0.0161 for MVZ 94204.
2. "Contemporary timescales" means < 100 generations in the abstract and < 1000 generations in the Results.
Run: python verify.py
"""
import html
import pathlib
import re
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from common import download, fetch_url, quote  # noqa: E402

doc = fetch_url("https://www.biorxiv.org/content/10.64898/2026.12.01.770492v1.full.pdf",
                "biorxiv-2026.12.01.770492v1.pdf",
                "362d59316820a3afe3b5b1043b6f36ec9284b7da81c47f6ffc065b4beaac4d6c")
COMMIT = "9ec9dbc9cb53c25d2c2aa44d214eec2ba0c1827b"  # github.com/DevonDeRaad/eagle.mountain, 2026-12-11
page = download(f"https://raw.githubusercontent.com/DevonDeRaad/eagle.mountain/{COMMIT}/vis.ROH.vs.Anc.html",
                "eagle.mountain-vis.ROH.vs.Anc.html",
                "39c52ea873e7c1c6e4ee8003e28776e2c7652e3118c8876e0b3637ef5b92212b")

print("1. Timing of inbreeding (ROH ages) vs introgression (ancestry chunk ages)")
quote(doc, 26, "In each A. californica cana individual, we found no significant difference in")
quote(doc, 26, "the timing of inbreeding versus introgression, suggesting that these processes occurred")
text = re.sub(r"<[^>]+>", " ", re.sub(r"<script.*?</script>", "", page.read_text(errors="replace"), flags=re.S))
text = " ".join(html.unescape(text).split())
found = dict(re.findall(r"data: chunkplot\$ages and samp\.(\d+)\$age t = [-\d.]+, df = [\d.]+, p-value = ([\d.]+)", text))
for sample, p in found.items():
    print(f"vis.ROH.vs.Anc.html, Welch two-sample t-test, MVZ {sample}: p = {p}" + ("  <- below 0.05" if float(p) < 0.05 else ""))
assert found.get("94204") == "0.0161", found
print()

print("2. What counts as contemporary")
quote(doc, 2, "were inherited on contemporary timescales (i.e., < 100 generations ago)")
quote(doc, 22, "nearly all introgressed ancestry has been inherited on contemporary timescales (i.e., <1000")
quote(doc, 30, "nearly all introgressed ancestry dating to <1K generation")
