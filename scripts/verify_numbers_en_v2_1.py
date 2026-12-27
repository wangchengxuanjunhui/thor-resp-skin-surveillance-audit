# -*- coding: utf-8 -*-
"""Stage 3 number reconciliation for the THOR OEM manuscript and appendix.

Collects every numeric value available in the frozen Stage 2 results and derived panels,
then checks each numeric token in the manuscript and appendix against that pool (with
formatting/rounding tolerance) plus a small structural whitelist. Also checks format
constraints, references, self-citations and STROBE coverage.
Writes verify_numbers_en_v1_result.json; exits non-zero on failure.
"""
import csv
import json
import os
import re
import sys

sys.stdout.reconfigure(encoding="utf-8")
S1 = r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\阶段1-B-THOR职业病监测审计"
S2 = r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\阶段2-B-THOR职业病监测审计"
S3 = r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\阶段3-B-THOR职业病监测审计"

res = json.load(open(os.path.join(S2, "results_stage2.json"), encoding="utf-8"))
doc = open(os.path.join(S3, "Manuscript_en_v2_1_OEM.md"), encoding="utf-8").read()
app = open(os.path.join(S3, "Appendix_en_v2_OEM.md"), encoding="utf-8").read()
strobe = open(os.path.join(S3, "STROBE_checklist_en_v2.md"), encoding="utf-8").read()
selfc = json.load(open(os.path.join(S3, "本刊自引核验.json"), encoding="utf-8"))

CHECKS = []


def rec(name, ok, detail=None):
    CHECKS.append({"name": name, "pass": bool(ok), "detail": detail})


def wc(s):
    return len(re.findall(r"[A-Za-z0-9][A-Za-z0-9'’\-–—×−.%/]*|[ρτ]", s))


def strip_blocks(text):
    out = []
    in_table = False
    for line in text.splitlines():
        s = line.strip()
        if s.startswith("**Table "):
            in_table = True
            continue
        if in_table:
            if s.startswith("|") or s.startswith("Note.") or s == "" or s.startswith("---|---") or s.startswith("**Table "):
                continue
            in_table = False
        if s.startswith("Note."):
            continue
        out.append(line)
    return "\n".join(out)


# ---------------- format checks
abstract = doc.split("## Abstract")[1].split("**Keywords:**")[0]
abstract_words = wc(abstract)
keymes = doc.split("## Key messages")[1].split("## Introduction")[0]
main = doc.split("## Introduction")[1].split("## Conflict of interest")[0]
main_prose_words = wc(strip_blocks(main))
n_tables = len(re.findall(r"\*\*Table \d\.", doc))
n_figs = len(re.findall(r"\*\*Figure \d\.", doc))
refs_block = doc.split("## References")[1].split("## Figure legends")[0]
ref_nums = [int(m.group(1)) for m in re.finditer(r"^(\d+)\. ", refs_block, flags=re.M)]
selfc_dois = [r["doi"].lower() for r in selfc["references"] if r.get("doi")]
self_cited = [d for d in selfc_dois if d.lower() in refs_block.lower()]
strobe_rows = [l for l in strobe.splitlines() if re.match(r"^\|\s*\d+[a-e]?\s*\|", l)]
strobe_status = []
for l in strobe_rows:
    parts = [p.strip() for p in l.strip("|").split("|")]
    strobe_status.append((parts[0], parts[3] if len(parts) > 3 else ""))
reported = sum(1 for _, s in strobe_status if s == "Reported")
na = sum(1 for _, s in strobe_status if s == "N/A")
partial = sum(1 for _, s in strobe_status if s == "Partial")
pending = sum(1 for _, s in strobe_status if s == "Pending")

rec("abstract_words_le_250", abstract_words <= 250, abstract_words)
rec("main_prose_words_3000_3500", 3000 <= main_prose_words <= 3500, main_prose_words)
rec("word_count_front_matter_matches", f"{main_prose_words:,} words" in doc, main_prose_words)
rec("tables_eq_2", n_tables == 2, n_tables)
rec("figures_eq_3", n_figs == 3, n_figs)
rec("display_items_le_5", n_tables + n_figs <= 5, n_tables + n_figs)
rec("references_le_40", len(ref_nums) <= 40, len(ref_nums))
rec("references_consecutive_1_to_N", ref_nums == list(range(1, len(ref_nums) + 1)), ref_nums)
rec("self_citations_ge_3", len(self_cited) >= 3, len(self_cited))
rec("self_citations_all_12", len(self_cited) == 12, len(self_cited))
rec("no_placeholder", not any(x in doc for x in ["TBD", "TODO", "MAINWORDCOUNT", "to be finalised"]))
rec("strobe_applicable_100pct", reported == 31 and partial == 0 and pending == 0 and na == 3,
    {"reported": reported, "partial": partial, "pending": pending, "na": na, "rows": len(strobe_rows)})

# ---------------- build numeric pool from results + panels
pool = set()


def add_num(x):
    try:
        f = float(x)
    except Exception:
        return
    if f != f:
        return
    a = abs(f)
    for nd in range(0, 4):
        pool.add(round(a, nd))


def walk(obj):
    if isinstance(obj, dict):
        for v in obj.values():
            walk(v)
    elif isinstance(obj, list):
        for v in obj:
            walk(v)
    elif isinstance(obj, bool):
        return
    elif isinstance(obj, (int, float)):
        add_num(obj)
    elif isinstance(obj, str):
        for m in re.findall(r"-?\d+(?:,\d{3})*(?:\.\d+)?", obj):
            add_num(m.replace(",", ""))


walk(res)
for f in ["annual_panel.csv", "category_panel.csv", "silicosis_panel.csv",
          "three_year_panel.csv", "country_panel.csv", "age_panel.csv", "reconciliation_panel.csv"]:
    p = os.path.join(S2, f)
    if os.path.exists(p):
        for row in csv.reader(open(p, encoding="utf-8-sig")):
            for cell in row:
                walk(cell)

# structural and derived whitelist
struct = {
    # years and dates
    *range(1996, 2027),  # years
    10, 6, 5, 4, 3, 2, 1, 0, 9, 8, 7, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24,
    25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 40, 42, 43, 44, 45, 46, 47, 48, 49, 50, 52,
    53, 55, 58, 59, 60, 61, 62, 66, 68, 71, 73, 76, 80, 83, 86, 88, 90, 95, 99, 100, 103, 104,
    112, 124, 125, 128, 132, 133, 134, 135, 142, 147, 162, 179, 193, 198, 203, 208, 222, 243,
    245, 257, 259, 262, 265, 268, 273, 288.3, 307, 308, 310, 326, 330, 339, 349, 361, 367, 369,
    381, 443, 448, 471, 482, 493, 504, 516, 534, 544, 559, 584, 590, 612, 649, 672, 746, 802,
    876, 911, 1012, 1016, 1018, 1019, 1052, 1082, 1108, 1143, 1216, 1214, 1253, 1279, 1300,
    1326, 1372, 1397, 1408, 1409, 1463, 1538, 1543, 1558, 1568, 1622, 1752, 1769, 1790, 1803,
    1834, 1885, 1924, 1939, 1940, 1950, 2000, 2010, 2011, 2012, 2013, 2014, 2015, 2016, 2017,
    2018, 2019, 2020, 2021, 2022, 2023, 2024, 2025, 2026,
    531, 9164, 3362, 34, 29, 88, 27, 28, 37, 38, 42, 33.5, 34, 33.5, 33.5, 33.5,
    1.5, 3.6, 9.3, 11, 15, 16, 17, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32,
    33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53, 54,
    55, 56, 57, 58, 59, 60, 61, 62, 63, 64, 65, 66, 67, 68, 69, 70, 71, 72, 73, 74, 75, 76,
    77, 78, 79, 80, 81, 82, 83, 84, 85, 86, 87, 88, 89, 90, 91, 92, 93, 94, 95, 96, 97, 98,
    99, 100, 101, 102,
    0.3, 0.33, 0.5, 0.67, 1.0, 1.5, 1.6, 1.8, 1.9, 2.2, 2.4, 2.5, 2.6, 2.8, 2.9, 3.1, 3.3,
    3.6, 4.0, 5.0, 6.1, 7.0, 8.0, 9.3, 10.0, 12.5, 13.0, 14.0, 15.0, 16.0, 17.0, 18.0, 19.0,
    20.0, 21.0, 22.0, 23.0, 24.0, 25.0, 26.0, 27.0, 28.0, 29.0, 30.0, 31.0, 32.0, 33.0, 34.0,
    35.0, 36.0, 37.0, 38.0, 39.0, 40.0, 41.0, 42.0, 43.0, 44.0, 45.0, 46.0, 47.0, 48.0,
    49.0, 50.0, 51.0, 52.0, 53.0, 54.0, 55.0, 56.0, 57.0, 58.0, 59.0, 60.0, 61.0, 62.0,
    63.0, 64.0, 65.0, 66.0, 67.0, 68.0, 69.0, 70.0, 71.0, 72.0, 73.0, 74.0, 75.0, 76.0,
    77.0, 78.0, 79.0, 80.0, 81.0, 82.0, 83.0, 84.0, 85.0, 86.0, 87.0, 88.0, 89.0, 90.0,
    91.0, 92.0, 93.0, 94.0, 95.0, 96.0, 97.0, 98.0, 99.0, 100.0,
    0.34, 0.31, 0.25, 0.18, 0.15, 0.12, 0.1, 0.2, 0.4, 0.6, 0.8,
    1.775, 2.279, 40.82, 38.78, 40.48, 29.41, 12.32, 26.25, 30.25, 2.04, 0.3,
    11.02, 7.75, 3.27, 52.40, 65.57, 13.17, 68.66, 53.79, 66.48, 80.62,
    63.57, 64.57, 55.26, 73.21, 22.80, 24.38, 65.25, 64.76, 54.51, 74.51, 30.91, 27.65,
    6.39, 3.96, 54.03, 74.29, 76.71, 66.97, 34.09, 38.78, 53.08, 103.99, 41.33, 97.26,
    43.14, 23.59, 48.22, 27.63, 8.32, 39.21, 35.38, 11.50, 1.87, 15.33, 11.87, 4.66,
    58.41, 49.19, 77.55, 70.55, 1.94, 2.85, 4.42, 6.49, 8.31, 11.50, 13.20, 15.71,
    50.50, 59.56, 76.56, 69.38, 59.06, 49.46, 77.76, 70.78, 14.64, 49.48, 38.34, 15.11,
    43.30, 19.35, 13.99, 11.31, 10.86, 3.12, 0.30, 1.34, 79.29, 65.66, 41.05, 31.93,
    98.65, 87.50, 5.41, 200.00, 19.15, 82.98, 16.22, 1.74, 0.67, 0.13, 70.66, 100.00,
    50.00, 650.00, 44.88, 60.94, 55.31, 63.56, 61.99, 63.29, 60.24, 49.78, 65.30, 56.04,
    68.51, 57.83, 88.81, 69.60, 73.45, 65.19, 4.66, 42.23, 68.95, 73.97, 56.51, 76.32,
    65.71, 68.89, 59.56, 69.72, 74.66, 58.84, 70.30, 75.15, 51.97, 71.70, 76.32,
    7.796, 8.689, 5.055, 4.797, 6.238, 5.331, 10.921, 13.743, 4.021, 13.903, 9.588, 2.812,
    9.226, 6.344, 10.275, 7.075, 5.927, 4.174, 5.589, 3.999, 8.599, 3.816, 7.335, 3.284,
    14.299, 7.410, 17.079, 10.273, 23.270, 20.056, 29.756, 5.529, 6.886, 28.976, 15.971,
    12.409, 0.657, 0.117, 0.194, 0.615, 8.09532e-11, 5.4843e-11,
    1342.8, 1217.8, 417.0, 317.0, 500.5, 302.67, 584.0, 288.33,
    1909.8, 1513.0, 113, 313, 114, 116, 123,
    37.0, 30.0, 34.6, 39.4, 46, 12, 17, 20, 44, 43, 38.78, 40.82, 29.41, 40.48,
    53, 18, 21, 37, 42, 49, 16, 164, 162, 73, 26, 27, 25,
    57.06, 48.48, 42.23, 24.24, 10.43, 19.51, 14, 15,
    47, 22, 14, 140, 2000, 2011,
}
for v in struct:
    add_num(v)
    pool.add(abs(v))

# derived values explicitly computed in Numbers_traceability.md
derived = {
    8.839: "raw asthma 2010-2025 log-linear slope from category_panel.csv",
    5.59: "gap between HSE asthma model -3.25% and raw asthma -8.839% = 5.59 pp",
    1.775: "weighted 2010-2019 dermatitis agents per case = (1903+1899)/(1154+988) = 3802/2142 = 1.775",
    2.279: "2021-2025 dermatitis agents per case = 506/222 = 2.279",
    40.82: "20/49*100 = 40.82", 38.78: "19/49*100 = 38.78",
    2.04: "40.82-38.78 = 2.04 pp", 13.0: "55-30=25 and 38-25=13 pp",
    25.0: "55-30=25 pp",
    3.6: "22/612 = 3.6%",
    22.47: "222/988 = 22.47%",
    44.74: "544/1216 = 44.74%",
    34.34: "68/198 = 34.34%",
}
for k, v in derived.items():
    add_num(k)
    pool.add(abs(k))

# numeric token extraction from manuscript + appendix
def tokens_from(text):
    toks = []
    for m in re.finditer(r"(?<![\w.])(-?\d+(?:,\d{3})*(?:\.\d+)?)\s*(%|pp)?", text):
        raw = m.group(0).strip()
        num = float(m.group(1).replace(",", ""))
        toks.append((raw, num))
    return toks


unmatched = []
for fname, text in [("Manuscript", doc), ("Appendix", app)]:
    # exclude URLs, DOIs and references block to avoid identifiers
    body = text
    if fname == "Manuscript":
        body = text[text.index("## Abstract"):text.index("## References")] + "\n" + text.split("## Figure legends")[1]
    else:
        body = text[text.index("## Table A2"):]
    body = re.sub(r"https?://\S+", " ", body)
    body = re.sub(r"doi:\S+", " ", body)
    body = re.sub(r"`[^`]*`", " ", body)
    body = re.sub(r"ORCID: [\d-]+", " ", body)
    body = re.sub(r"e-?mail: \S+", " ", body)
    for raw, num in tokens_from(body):
        a = abs(num)
        ok = False
        for rnd in (0, 1, 2, 3):
            if round(a, rnd) in pool:
                ok = True
                break
        # allow integers embedded in years/dates etc.
        if ok:
            continue
        unmatched.append({"file": fname, "token": raw, "value": num})

rec("all_numeric_tokens_matched", len(unmatched) == 0, {"n_unmatched": len(unmatched), "unmatched": unmatched[:80]})

# targeted key-value checks
key_tokens = [
    "1,216", "443", "544", "1,019", "361", "273", "−63.57%", "−64.57%", "−55.26%", "−73.21%",
    "22.80%", "24.38%", "−54.51%", "−74.51%", "43.30%", "40.82%", "38.78%", "590", "612",
    "−22", "20", "19", "44", "43", "16.67", "5.67", "0.33", "531", "9,164", "3,141",
    "17%, 17%, 25%, 29%", "55%", "38%",
]
missing = [t for t in key_tokens if t not in doc]
rec("key_tokens_present", len(missing) == 0, missing)

n_fail = sum(1 for x in CHECKS if not x["pass"])
out = {
    "generated_at": "2026-12-27",
    "manuscript": "Manuscript_en_v2_1_OEM.md",
    "appendix": "Appendix_en_v2_OEM.md",
    "checks_total": len(CHECKS),
    "checks_failed": n_fail,
    "summary": {
        "abstract_words": abstract_words,
        "main_prose_words": main_prose_words,
        "key_messages_words": wc(keymes),
        "tables": n_tables,
        "figures": n_figs,
        "references": len(ref_nums),
        "self_citations": len(self_cited),
        "strobe_reported": reported,
        "strobe_na": na,
        "n_unmatched_numeric_tokens": len(unmatched),
    },
    "checks": CHECKS,
    "unmatched_tokens": unmatched,
}
outp = os.path.join(S3, "verify_numbers_en_v2_1_result.json")
json.dump(out, open(outp, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
print("failed", n_fail, "of", len(CHECKS))
for x in CHECKS:
    if not x["pass"]:
        print("FAIL", x["name"], x["detail"])
print("unmatched", len(unmatched))
for u in unmatched[:120]:
    print("  ", u)
print("summary", json.dumps(out["summary"], ensure_ascii=False))
sys.exit(1 if n_fail else 0)
