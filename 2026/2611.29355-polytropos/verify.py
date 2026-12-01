"""Reproduce the check on Polytropos (arXiv:2611.29355v1) against its released corpus
(huggingface.co/datasets/Carolyn-Jiang/Culture-Ground-Description at 52901ff). Run: python verify.py
"""
import json
import pathlib
import re
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from common import download, fetch, quote  # noqa: E402

doc = fetch("2611.29355", "v1", "c677ebd1b109cc39fea90acf7bee09a4bf89d8dcaef3e943b3837e1d805fb58f")
REV = "52901ff485fb267f666d54f156504f57fd10cf95"
BASE = f"https://huggingface.co/datasets/Carolyn-Jiang/Culture-Ground-Description/resolve/{REV}/data/"
MODELS = {
    "claude-haiku-4-5": "e26fd8efc747e675665a1f002ce1969faf29bccad3b53b506fcb468c6602f81f",
    "deepseek_vl2": "34d6a9582b6c812ba6656ea966fff32ba093b7a0189ecd673dc1a0f91b61ea66",
    "gemini-2.5-flash-lite": "0a15abd110739de9ad0f813efd6290796fa092bb7b0c06c200da823e84050196",
    "gemini-2.5-flash": "c19a29c892cdccf50a467ca70dbae063375f3ef28e7b44bc5b6dbab2aa718abb",
    "gemini-3-flash-preview": "5fea4ba47d227dc8d35191c0f18ea20d2c9a75a5bb3081964d5636bf702705f5",
    "gpt-4.1-mini": "9468444b4e03cc8172cd3b1b97d84a895e24656a3bc318ea1e61594dc01bdc64",
    "gpt-5.4-mini": "e0586ca1e534c78101faee71ec402e3b750f7b3bd2fd722a85325204eb4fc0a8",
    "gpt-5.4": "edbd80213bdea1432ee1d32f235ae601ca9845fabbff52e336dd0d71a906c9dd",
    "idefics2-8b-local": "0c044df4ac6d6c75b06e7a90c211e0caac271d50c603f3e901000021eab310b5",
    "llama-3.2-11b-vision-instruct-local": "41e3b9a33f547359743de7234d81b480972f2c9d25ec807b1624ca94472d671d",
    "llava-onevision-1.5-8b-instruct": "23cafebfbaa951cbe5adacf1c53f50e7f6663b6af9b547e3610d31580109cbe1",
    "pixtral-12b-vllm": "d06d8e25479479d75ef008268426f78379af025d3cd41c3265b4cb2aca24e5df",
    "qwen3-vl-32b-local": "592daab1b00648fdcabdc13b9489384342fe8a7d5f9b74e20449c510229efd58",
    "qwen3-vl-flash": "a6f35d9dbf1aec83ccb104c9116fcbf82028c131b910083d6761c397e22bd692",
    "qwen3-vl-plus": "ffff0978f747b8d81db3a3dc8ee57acfb42e9b3955490748156309eafdd622f2",
}
ADMITTED = {"llava-onevision-1.5-8b-instruct", "gemini-3-flash-preview", "gpt-4.1-mini",
            "gemini-2.5-flash-lite", "gemini-2.5-flash"}

print("Paper")
quote(doc, 2, "selected from fifteen because their descriptions are well formed for more than 90% of objects")
quote(doc, 5, "Claude Haiku 4.5 [7] Anthropic 2025 88.13")
quote(doc, 12, "Table 9 compares object-specific features with the candidate descriptions (Appendix H).")
quote(doc, 36, "All seven cases are retained from the supplied manuscripts.")

# One distinctive phrase from each Appendix H passage (Case 6 is the reported excerpt).
cases = {
    1: (36, "syncretic religious practice of votive offerings"),
    2: (37, "Painted album by Wang Jian (1609"),
    3: (38, "A handscroll of poems composed by Zhao Mengjian in 1260"),
    4: (39, "The figure is shown in frontal pose wearing layered garments"),
    5: (40, "appears almost paradoxically lifelike"),
    6: (41, "Japanese text in gold"),
    7: (42, "Set of four 19th-century Chinese wall panels featuring stone paintings"),
}
corpus = {}
for m, sha in MODELS.items():
    path = download(BASE + f"description_outputs/{m}_museum_description_multimodal.json", f"polytropos-{m}.json", sha)
    corpus[m] = json.loads(path.read_text())
cohort = download(BASE + "cohorts/selected_374.jsonl", "polytropos-selected_374.jsonl",
                  "0a8135f5ea78e36a9cbdd42dc651629250afeb058f64221f1bfdb99b7ae48170")
selected = {json.loads(l)["object_id"] for l in cohort.read_text().splitlines() if l.strip()}

print(f"\nWhere each Appendix H passage occurs among all {len(MODELS)} models' descriptions")
for k, (page, phrase) in cases.items():
    quote(doc, page, phrase)
    hits = [(m, r["object_id"]) for m, rows in corpus.items() for r in rows
            if phrase in re.sub(r"\s+", " ", r.get("output_by_LLM") or "")]
    for m, obj in hits:
        print(f"  Case {k}: {m} ({'admitted' if m in ADMITTED else 'not admitted'}), object {obj!r}, "
              f"in the 374-object set: {obj in selected}")
    if not hits:
        print(f"  Case {k}: not found")
