"""Reproduce the check on Kim & Li, "Pangenome-conserved k-mers enable accurate de novo and somatic tandem
repeat mutation calling from long reads", bioRxiv 10.64898/2026.11.23.762899 (v1), against the deposited
mutation calls (Zenodo 10.5281/zenodo.23444518, record 23444519). Run: python verify.py
"""
import collections
import csv
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from common import download, fetch_url, quote  # noqa: E402

doc = fetch_url("https://www.biorxiv.org/content/10.64898/2026.11.23.762899v1.full.pdf",
                "biorxiv-2026.11.23.762899v1.pdf",
                "7ba72dcf5c8e35e2395dc6a193443fe86466e0e2a111348854b01e806d15e17a")
FILES = {
    "CEPH1463.mutations.tsv": ("pedigree, child vs parents", "1ccd039d8d6fccb7706ed584cef3f2ff82fe4ed3335f7d48404bf57fb219be5d"),
    "cancer_matched.mutations.tsv": ("cancer, tumor vs matched normal", "1e238133b9d34a6f320b1f5667504c8962c74c4d4104e2ba9c160556c6f1e3fc"),
    "CEPH1463.mutations.pon.tsv": ("pedigree vs panel of normals", "9bb524657e25eec946842609f735cd89ce78fa00f17a41ce4cd6544789ce77a2"),
    "cancer_only.mutations.pon.tsv": ("cancer vs panel of normals", "425a8f0e6f64c6ab4235bdeb073bc4cf5a28b86affe1120fabd9145bca2c45a1"),
}

print("Paper")
quote(doc, 46, "is offset from the nearest allele in the comparison sample by at least 8 bp")
quote(doc, 36, "an allele needs only to clear the usual offset threshold (8 bp) beyond the population range")
quote(doc, 56, "Mutation calls underlying all figures are available at Zenodo, https://doi.org/10.5281/zenodo.23444518")

print("\nDeposited calls: number of calls by |offset| (bp)")
print(f"  {'file':32s} {'calls':>6s}  " + " ".join(f"{k:>5d}" for k in range(6, 15)))
for name, (what, sha) in FILES.items():
    path = download(f"https://zenodo.org/api/records/23444519/files/{name}/content", f"trumut-{name}", sha)
    rows = list(csv.DictReader(path.open(), delimiter="\t"))
    c = collections.Counter(abs(int(r["offset"])) for r in rows)
    print(f"  {name:32s} {len(rows):6d}  " + " ".join(f"{c.get(k, 0):5d}" for k in range(6, 15))
          + f"   min {min(c)}  ({what})")
