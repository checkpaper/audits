"""Reproduce the check on Khanal, Hardenbrook, Gansereit, Reutzel, Wiggenhorn and Wan,
"Molecular Architecture and Pleomorphism of Intact Measles Virus Particles", bioRxiv 10.64898/2026.12.12.773584 (v1).

1. The post-fusion F STA map is 16.6 A in the Results (PDF p. 7) and 16.1 A in Supplementary Table 2 (PDF p. 25).
2. Supplementary Table 2 prints the coated NC particle count as "27.438".
3. The Fig 5 caption (PDF p. 23) fits PDB 8UFT for post-fusion F. The Methods (PDF p. 14) use EMD-42539 for post-fusion F,
   whose model is PDB 8UTF; 8UFT is a nitric oxide synthase structure. This step queries the RCSB PDB API.
Run: python verify.py
"""
import json
import pathlib
import sys
import urllib.request

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from common import fetch_url, page_text, quote  # noqa: E402

doc = fetch_url("https://www.biorxiv.org/content/10.64898/2026.12.12.773584v1.full.pdf",
                "biorxiv-2026.12.12.773584v1.pdf",
                "51b0249c9146b3a3006116d7b15b9f28065ce40ac21919991323be559b286e62")

print("1. Post-fusion F resolution")
quote(doc, 7, "This resulted in 18.1 Å and 16.6 Å STA maps for pre- and post-fusion F, respectively")
lines = [s.strip() for s in doc[24].get_text().splitlines() if s.strip()]
cols = lines[:5]
counts = lines[lines.index("Number of Particles") + 1:][:5]
res = lines[lines.index("Resolution") + 1:][:5]
print("Supplementary Table 2 (PDF p. 25):")
for c, n, r in zip(cols, counts, res):
    print(f"  {c:<13} particles {n:<8} resolution {r}")
table = dict(zip(cols, res))
print(f"Pre-fusion F:  text 18.1, table {table['Prefusion F']}  -> {'agree' if table['Prefusion F'] == '18.1' else 'DIFFER'}")
print(f"Post-fusion F: text 16.6, table {table['Postfusion F']}  -> {'agree' if table['Postfusion F'] == '16.6' else 'DIFFER'}")
print("Fig S11B (PDF p. 37, an image) marks the FSC = 0.143 crossing as 16.6 Å.\n")

print("2. Particle count")
coated = dict(zip(cols, counts))["Coated NC"]
print(f"Coated NC particle count printed as {coated!r}; the other counts use a comma for thousands "
      f"({', '.join(n for n in counts if n != coated)}).\n")

print("3. PDB ID in the Fig 5 caption")
quote(doc, 23, "(PDB 9COE and 8UFT, respectively)")
quote(doc, 14, "post-fusion (EMD 42539)")
for pdb in ("8UFT", "8UTF"):
    try:
        req = urllib.request.Request(f"https://data.rcsb.org/rest/v1/core/entry/{pdb}",
                                     headers={"User-Agent": "checkpaper-audits"})
        entry = json.load(urllib.request.urlopen(req, timeout=60))
        emdb = [r["db_id"] for r in entry.get("pdbx_database_related") or [] if r.get("db_name") == "EMDB"]
        print(f"  {pdb}: {entry['struct']['title']} (EMDB: {', '.join(emdb) or 'none'})")
    except OSError as e:
        print(f"  {pdb}: RCSB lookup failed ({e}); see https://www.rcsb.org/structure/{pdb}")
