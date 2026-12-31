"""Reproduce the check on Locci, Lapin, ..., Nuernberger and Parker, "Arabidopsis TIR-NB protein TN3 mediates
distal immune responsiveness", bioRxiv 10.64898/2026.12.14.773886 (v1).

1. Helper-NLR mutant: "a3n2" in the Results, "a2n3" in the Extended Data Fig. 7 caption.
2. Extended Data Fig. 7 caption labels two panels (b), so its letters run one behind the Results citations.
3. Elicitor concentrations: Extended Data Fig. 6c 1 uM (Methods) vs 0.5 uM (caption); Extended Data Fig. 6a
   flg22 0.5 uM (Methods) vs 0.1 uM (caption).
4. Hpa Noco2 growth: assessed six days after infection (Methods) vs spores counted at 7 days (Fig. 3d, Fig. 4e).
5. Petiole exudates (Fig. 5a): donor leaves inoculated at OD600 0.01 (Methods) vs 0.0005 (caption).
Run: python verify.py
"""
import pathlib
import re
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from common import fetch_url, page_text, quote  # noqa: E402

doc = fetch_url("https://www.biorxiv.org/content/10.64898/2026.12.14.773886v1.full.pdf",
                "biorxiv-2026.12.14.773886v1.pdf",
                "e466edecc8b36b94610e3dba4e9aeba953fc521600d5a6a39f29ea43f8288e56")

print("1. Helper-NLR mutant name")
quote(doc, 7, "In pad4-1 and adr1 adr1-L1 adr1-L2/nrg1.1 nrg1.2 (a3n2; helperless) mutants")
quote(doc, 7, "distal TN3 expression was strongly reduced in the a3n2 mutant (Extended Data Fig. 7f and g)")
quote(doc, 44, "(e) and (f) Induction of TN3 in 5-week-old pad4-1 and a2n3 mutant plants")
n_a3n2 = sum(page_text(doc, p).count("a3n2") for p in range(1, doc.page_count + 1))
n_a2n3 = sum(page_text(doc, p).count("a2n3") for p in range(1, doc.page_count + 1))
print(f"Whole PDF: 'a3n2' {n_a3n2} times, 'a2n3' {n_a2n3} times. Three ADR1 genes and two NRG1 genes make a3n2.\n")

print("2. Extended Data Fig. 7 panel letters")
cap = page_text(doc, 43) + " " + page_text(doc, 44)
cap = cap[cap.index("Extended Data Figure 7."):]
heads = re.findall(r"(?:^|\. )\(([a-g])\)(?: and \(([a-g])\))? ([A-Z][a-z]+)", cap)
labels = [h[0] + (" and " + h[1] if h[1] else "") + ": " + h[2] for h in heads]
print("Caption panel headings in order:", "; ".join(labels))
assert [h[0] for h in heads] == ["a", "b", "b", "c", "e"], heads
quote(doc, 44, "(c) and (d) Induction of TN3 (c) and SADR1 (d)")
quote(doc, 7, "(Fig. 4a; Extended Data Fig. 7d)")
quote(doc, 7, "SADR1 induction remained largely restricted to local tissues, consistent with its role in local "
               "pathogen resistance7 (Extended Data Fig. 7e)")
print("The Results cite 7d (TN3), 7e (SADR1) and 7f,g (pad4-1, a3n2); the caption puts them at (c), (d) and (e),(f).\n")

print("3. Elicitor concentrations, Extended Data Fig. 6")
quote(doc, 17, "For Extended Data Figure 6c, 1 µM of the respective elicitor was infiltrated")
quote(doc, 42, "mock (DMSO), flg22 or nlp20 (0.5 µM) syringe infiltration")
quote(doc, 18, "and 0.5 µM flg22 or nlp20, as described previously")
quote(doc, 42, "after treatment with mock (DMSO), flg22 (0.1 µM) or nlp20 (0.5 µM)")
print("6c: 1 uM (Methods) vs 0.5 uM (caption). ROS (6a): flg22 0.5 uM (Methods) vs 0.1 uM (caption).\n")

print("4. Day on which Hpa Noco2 growth was scored")
quote(doc, 17, "Pathogen growth was assessed six days after infection")
quote(doc, 30, "Pathogen spores on leaves were counted at 7 days after spray-inoculation")
quote(doc, 32, "Pathogen spores on leaves were counted at 7 days after spray-inoculation")
print("Methods: six days. Fig. 3d (p. 30) and Fig. 4e (p. 32) captions: 7 days.\n")

print("5. Inoculum for the petiole-exudate donors (Fig. 5a)")
quote(doc, 18, "we used Pst DC3000 AvrRps4 at OD600nm 0.01 to inoculate 4-week-old plant leaves")
quote(doc, 18, "we syringe-infiltrated Pst DC3000 AvrRps4 at OD600nm 0.0005 in the distal part of leaves")
quote(doc, 33, "collected from Col-0 and tn3-1, after mock or Pst AvrRps4 (OD600: 0.0005) treatment")
print("Methods: donors 0.01, distal challenge 0.0005. Caption: PeXs collected after 0.0005 treatment.\n")

print("Side note (needs an outside source): RBA1 locus")
quote(doc, 12, "RBA1 (AT1G47310)")
print("UniProt F4HT77 (RBA1) gives the locus At1g47370; UniProt Q9FX03 for At1g47310 is a signal peptidase I.")
