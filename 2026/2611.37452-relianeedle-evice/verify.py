"""Check the EviCe / ReliaNeedle separation stated in arXiv:2611.37452v1 against the released datasets.

Run: python verify.py
"""
import collections
import json
import os
import pathlib
import re
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from common import download, fetch, quote  # noqa: E402

doc = fetch("2611.37452", "v1", "bbc1888efd8a514ae96d851eb4390985874a48a78589342bac8f5d5bd0d305d4")
HF = "https://huggingface.co/datasets/sy1998"
needle = json.loads(download(f"{HF}/ReliaNeedle/resolve/2cd9be6cbc709094c7a36c0c270806088f25261b/relianeedle.json",
                             "tgr-relianeedle-2cd9be6c.json",
                             "acd8a2aaf51d238f0b5d3c9cf807a79402f29d20f75f525319a2fcdaa2f14ffe").read_text())
evice = json.loads(download(f"{HF}/EviCe/resolve/a71101265f0d49fa8532c3676c593a803474c9b7/EviCe.json",
                            "tgr-evice-a7110126.json",
                            "abf27c605e5584d2917d023e08c30ab5d9ccb8bd76c301bb488503ea9f2080fd").read_text())
sources = json.loads(download(f"{HF}/EviCe/resolve/a71101265f0d49fa8532c3676c593a803474c9b7/video_sources.json",
                              "tgr-evice-sources-a7110126.json",
                              "9257b5342a6a897102b2efb11cc35c7113bd26e17d286433771740db5292325f").read_text())

print("1. What the paper says")
quote(doc, 18, "Needles are clips from STAR [86] and Charades [73], and haystacks are videos from Video-MME [18].")
quote(doc, 20, "no video of EviCe appears in ReliaNeedle")
quote(doc, 19, "EviCe draws on twelve public datasets (Table 7).")
print("  Table 7 (p. 21) lists LLaVA-Video-178K, E.T. Instruct, V1-33K, LongVideo-Reason, FineVideo, Ego4D, "
      "InternVid-VTime, CosMo-Cap, QVHighlights, DiDeMo, QuerYD, HiREST; Charades is not among them")

print("\n2. Sources in the released EviCe (video_sources.json)")
src = lambda sample: sources[os.path.basename(sample["videos"][0])]["source"]
counts = collections.Counter(src(s) for s in evice)
print(f"  {len(evice):,} samples; Charades: {counts['Charades']:,}")
charades = collections.defaultdict(list)
for s in evice:
    if src(s) == "Charades":
        cid = pathlib.Path(sources[os.path.basename(s["videos"][0])]["original_path"]).stem
        charades[cid].append(s)

print("\n3. ReliaNeedle needles whose Charades video is also in EviCe")
with_source = [x for x in needle if x["source"] and "charades_video_id" in x["source"]]
shared = [x for x in with_source if x["source"]["charades_video_id"] in charades]
print(f"  {len(shared)} of {len(with_source)} ReliaNeedle items with a Charades needle ({len(needle)} items in total)")


def question(sample):
    return re.search(r"Question: (.*?)\n", sample["messages"][1]["content"]).group(1).strip()


def answer_text(sample):
    options = dict(re.findall(r"\n([A-D])\. (.*)", sample["messages"][1]["content"]))
    return options[sample["answer"]]


same = []
for x in shared:
    for s in charades[x["source"]["charades_video_id"]]:
        if question(s) == x["question"].strip() and answer_text(s) == x["options"][ord(x["answer"]) - 65]:
            same.append((x, s))
print(f"  {len(same)} of them have the identical question and the same answer in EviCe:")
for x, s in same:
    a, b = x["source"]["charades_start"], x["source"]["charades_end"]
    spans = ", ".join(f"[{p:g}, {q:g}]" for p, q in s["evidence_spans"])
    print(f"    {x['id']} / {s['id']} ({x['source']['charades_video_id']}): \"{x['question']}\" -> "
          f"{answer_text(s)}  needle clip [{a:.1f}, {b:.1f}] s, EviCe evidence {spans} s")
