"""Reproduce the check on Peterson, Genecin, in 't Zandt, Ivan, Schneider and Sanes,
"A cortical basis for ultrasonic call-and-response in gerbils", bioRxiv 10.64898/2026.12.16.774703 (v1).

1. Wireless auditory cortex recordings: six animals in the Results (p. 5), the Methods summary (p. 8) and
   Supplemental Figure 6 (p. 29), but "4 gerbils (2M, 2F)" implanted in the Methods (p. 12).
2. Two in-text citations carry a year that differs from the reference list: Carruthers et al., 2015 (list: 2013)
   and Ryan, 1979 (list: 1976).
Run: python verify.py
"""
import pathlib
import re
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from common import fetch_url, page_text, quote  # noqa: E402

doc = fetch_url("https://www.biorxiv.org/content/10.64898/2026.12.16.774703v1.full.pdf",
                "biorxiv-2026.12.16.774703v1.pdf",
                "8218f84906d979c04977abfe62bc2fc1f8890dd019508c09c85912cc55ead87e")

print("1. Number of animals with wireless auditory cortex recordings")
quote(doc, 5, "gerbils were implanted with 64-channel silicon probes and wireless recordings (n=6)")
quote(doc, 8, "Neural analyses included 22 sessions across six animals")
quote(doc, 29, "trained separately for six gerbils")
quote(doc, 12, "4 gerbils (2M, 2F) between the ages of P65–P125 were chronically implanted in core left AC")
print("Results, Methods summary and Fig. S6: 6 animals. Implantation paragraph: 4 animals (2 male + 2 female).\n")

print("2. Citation years")
body = " ".join(page_text(doc, n) for n in range(2, 14))
refs = " ".join(page_text(doc, n) for n in range(14, 20))
for name, cited in (("Carruthers", r"Carruthers et al\., (\d{4})"), ("Ryan", r"Ryan, (\d{4})")):
    in_text = sorted(set(re.findall(cited, body)))
    listed = re.findall(name + r", [A-Z][^()]{0,60}?\(?(\d{4})\)?[.,]", refs)
    print(f"{name}: cited in the text as {in_text}; reference list entries: {listed}")
