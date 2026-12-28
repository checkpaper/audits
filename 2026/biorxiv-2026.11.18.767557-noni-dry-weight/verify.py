"""Reproduce the check on Mittal, Messmer-Bachert, Marconcini and Benton, "Evolution of sex-specific hormesis in a
toxic niche specialist", bioRxiv 10.64898/2026.11.18.767557 (v1).

Quotes the Results sentence on body weight and the Fig. 3 legend, then reads Fig. 3B (dry weight) from the vector
drawing on p. 44: bar heights against the y-axis ticks, which dots belong to which diet (legend text colour), and
which sex each significance star sits over.
Run: python verify.py
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from common import fetch_url, quote  # noqa: E402

doc = fetch_url("https://www.biorxiv.org/content/10.64898/2026.11.18.767557v1.full.pdf",
                "biorxiv-2026.11.18.767557v1.pdf",
                "7978e96e862ed7e3619fab00e56f4a100b8e1c0351da2e4698a25b608b5d371c")

print("Results, p. 5 (manuscript lines 221-222)")
quote(doc, 5, "Rearing on noni increased both wet and dry body weight in females but not males (Figure")
print("Fig. 3 legend, p. 25")
quote(doc, 25, "(B) Dry body weight of D. sechellia 07 females and males on noni or control diet")
# the PDF interleaves manuscript line numbers, so each legend line is quoted on its own
quote(doc, 25, "Data in (A-F) were analyzed using two-way ANOVA with diet and sex as factors, followed")
quote(doc, 25, "by Šídák’s multiple-comparisons test to compare diets within each sex.")
quote(doc, 25, "Significance levels are indicated as **** P < 0.0001, *** P < 0.001, ** P < 0.01, * P < 0.05;")
quote(doc, 25, "non-significant comparisons are not labeled.")

page = doc[43]  # p. 44, Figure 3
X0, X1 = 105, 212  # panel B ("Dry weight") spans these x coordinates
words = [w for w in page.get_text("words") if X0 <= w[0] and w[2] <= X1 and 115 <= w[1] <= 295]
assert any(w[4] == "Dry" for w in words) and any(w[4] == "weight" for w in words), "panel B title not found"
groups = {w[4]: (w[0] + w[2]) / 2 for w in words if w[4] in ("Females", "Males")}
ticks = {float(w[4]): (w[1] + w[3]) / 2 for w in words if w[4] in ("0.0", "0.1", "0.2", "0.3", "0.4")}
per_unit = (ticks[0.0] - ticks[0.4]) / 0.4  # points per mg

colour = {}  # legend: the words "Noni" and "Control" are printed in their dot colour
for block in page.get_text("dict")["blocks"]:
    for line in block.get("lines", []):
        for span in line["spans"]:
            if span["text"] in ("Noni", "Control") and X0 <= span["bbox"][0] <= X1:
                c = span["color"]
                colour[span["text"]] = tuple(round(v / 255, 2) for v in ((c >> 16) & 255, (c >> 8) & 255, c & 255))


def diet_of(fill):
    """Diet whose legend colour is nearest to a dot's fill (the two differ only by rounding)."""
    return min(colour, key=lambda diet: sum((a - b) ** 2 for a, b in zip(colour[diet], fill)))


print(f"\nFig. 3B legend colours: {colour}")

drawings = [d for d in page.get_drawings() if d.get("fill") is not None
            and X0 <= d["rect"].x0 and d["rect"].x1 <= X1 and 140 <= d["rect"].y0 and d["rect"].y1 <= 281]
bars = [d["rect"] for d in drawings if tuple(round(v, 2) for v in d["fill"]) == (1.0, 1.0, 1.0)]
dots = [d for d in drawings if d["rect"].width < 5]
for bar in sorted(bars, key=lambda r: r.x0):
    inside = {diet_of(d["fill"]) for d in dots
              if bar.x0 - 2 <= d["rect"].x0 and d["rect"].x1 <= bar.x1 + 2}
    sex = min(groups, key=lambda g: abs(groups[g] - (bar.x0 + bar.x1) / 2))
    print(f"  bar under {sex:7s} dots {sorted(inside)}: mean {bar.height / per_unit:.3f} mg/fly")

for w in words:
    if set(w[4]) == {"✱"}:
        sex = min(groups, key=lambda g: abs(groups[g] - (w[0] + w[2]) / 2))
        print(f"  significance mark {w[4]} (x {w[0]:.0f}-{w[2]:.0f}) sits over {sex}")
