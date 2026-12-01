"""Reproduce the checks on EmbodiedExploreGym, arXiv:2611.36464v1.

Run: python verify.py
"""
import hashlib
import json
import os
import pathlib
import statistics
import sys
import urllib.request
from collections import Counter

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1]))
from common import CACHE, download, fetch, quote  # noqa: E402

doc = fetch("2611.36464", "v1", "08bac207ef7975c2eed1097e563e989618ccf864e6fa349a66e85cadeec9e414")

REPO = "NJU-LINK/EmbodiedExploreGym"
COMMIT = "e0b23b77ec674a015399d23747e1c9cbc6333c6f"
SUBTASKS_TREE = "f041e6bcd32bbacb158b50722b96fe3d66b369cf"  # git tree of subtasks/ at COMMIT


def get(url):
    headers = {"User-Agent": "Mozilla/5.0 (checkpaper-audits)"}
    if url.startswith("https://api.github.com/") and os.environ.get("GITHUB_TOKEN"):
        headers["Authorization"] = "Bearer " + os.environ["GITHUB_TOKEN"]  # optional: avoids the anonymous rate limit
    req = urllib.request.Request(url, headers=headers)
    return urllib.request.urlopen(req, timeout=120).read()


def git_sha1(kind, body):
    return hashlib.sha1(f"{kind} {len(body)}\0".encode() + body).hexdigest()


# The subtasks/ tree is content-addressed: rebuild it from the listing and check its hash,
# then check every downloaded file against its blob hash in that tree.
CACHE.mkdir(exist_ok=True)
listing_file = CACHE / f"eeg-tree-{SUBTASKS_TREE[:8]}.json"
if not listing_file.exists():
    listing_file.write_bytes(get(f"https://api.github.com/repos/{REPO}/git/trees/{SUBTASKS_TREE}"))
listing = json.loads(listing_file.read_bytes())["tree"]
tree = b"".join(f"{int(e['mode'], 8):o} {e['path']}\0".encode() + bytes.fromhex(e["sha"]) for e in listing)
if git_sha1("tree", tree) != SUBTASKS_TREE:
    sys.exit("subtasks/ listing differs from the tree checked")

folder = CACHE / f"eeg-subtasks-{SUBTASKS_TREE[:8]}"
folder.mkdir(parents=True, exist_ok=True)
units = []
for e in listing:
    path = folder / e["path"]
    if not path.exists():
        path.write_bytes(get(f"https://raw.githubusercontent.com/{REPO}/{COMMIT}/subtasks/{e['path']}"))
    body = path.read_bytes()
    if git_sha1("blob", body) != e["sha"]:
        sys.exit(f"{e['path']} differs from the file checked")
    units.append(len(json.loads(body)["milestones"]))

print("1. Subtask annotations: paper vs released subtasks/ (commit e0b23b7)")
quote(doc, 7, "307 tasks 1,448 subtasks")
quote(doc, 7, "tasks contain 2 to 11 subtasks, with an average of 4.72")
print(f"  released: {len(units)} tasks, {sum(units)} subtasks, {min(units)} to {max(units)} per task, "
      f"mean {statistics.mean(units):.2f}")
print(f"  paper's 1,448 / 307 = {1448 / 307:.2f}; difference {1448 - sum(units)} subtasks")
print("  per-task counts in the release:", dict(sorted(Counter(units).items())))

check = download(f"https://raw.githubusercontent.com/{REPO}/{COMMIT}/src/embodied_explore_bench/evaluation/check_dataset.py",
                 "eeg-check_dataset.py", "e12ac8b9b85cc88d08871ad01d32748730eca65dabeb2f9d05f6cf25b365329b")
lines = check.read_text().splitlines()
for n, line in enumerate(lines, 1):
    if "units ==" in line or "units += len(ids)" in line:
        print(f"  check_dataset.py line {n}: {line.strip()}")
