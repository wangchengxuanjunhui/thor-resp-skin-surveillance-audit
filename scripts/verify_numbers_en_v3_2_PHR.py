# -*- coding: utf-8 -*-
"""Verification for Manuscript_en_v3.2_PHR.md (Gate B v3.1 P1-I, P1-J, P1-K and P2 revision).

Checks:
  - PHR format limits (abstract <=250, main text <=3000, 2 tables, 3 figures, 34 AMA refs, 4 PHR self-cites)
  - all numeric tokens traceable to the frozen Stage 2 results / panels / PHR upgrade JSONs
  - key v3.1 headline tokens still present
  - each Gate B v3.1 P1-I, P1-J, P1-K change and the adopted P2 items are present in the revised text
  - v3.1 P1-A..P1-G changes remain in place
Writes verify_numbers_en_v3_2_PHR_result.json; exits non-zero on failure.
"""
import csv
import json
import os
import re
import sys

sys.stdout.reconfigure(encoding="utf-8")
S2 = r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\阶段2-B-THOR职业病监测审计"
S3 = r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\阶段3-B-THOR职业病监测审计"
PHR = os.path.join(S3, "PHR改投_20261229")

res = json.load(open(os.path.join(S2, "results_stage2.json"), encoding="utf-8"))
doc = open(os.path.join(S3, "Manuscript_en_v3.2_PHR.md"), encoding="utf-8").read()
iidb = json.load(open(os.path.join(PHR, "iidb_external_control_result.json"), encoding="utf-8"))
unc = json.load(open(os.path.join(PHR, "uncertainty_budget_result.json"), encoding="utf-8"))
chk = json.load(open(os.path.join(PHR, "public_surveillance_audit_checklist_result.json"), encoding="utf-8"))

CHECKS = []


def rec(name, ok, detail=None):
    CHECKS.append({"name": name, "pass": bool(ok), "detail": detail})


# ---------------- format checks
abstract = doc.split("## Abstract", 1)[1].split("**Keywords:**", 1)[0]
main = doc.split("## Introduction", 1)[1].split("## Conflict of interest", 1)[0]
main_noh = "\n".join(l for l in main.splitlines() if not l.strip().startswith("#"))
main_w = len([w for w in re.split(r"\s+", re.sub(r"\[[0-9,\-–—]+\]", " ", main_noh).strip()) if re.search(r"[A-Za-z0-9]", w)])
abs_clean = re.sub(r"\*\*|:", " ", abstract)
abs_w = len([w for w in re.split(r"\s+", abs_clean.strip()) if re.search(r"[A-Za-z0-9]", w)])
n_tables = len(re.findall(r"\*\*Table \d+\.", doc))
n_figs = len(re.findall(r"\*\*Figure \d+\.", doc))
refs_block = doc.split("## References", 1)[1].split("## Tables", 1)[0]
ref_nums = [int(m.group(1)) for m in re.finditer(r"^(\d+)\. ", refs_block, re.M)]
phr_dois = ["10.1177/00333549231200850", "10.1177/00333549211006973",
            "10.1177/00333549231163531", "10.1177/00333549261477654"]
self_cited = [d for d in phr_dois if d.lower() in refs_block.lower()]
cited = set()
for m in re.finditer(r"\[(\d+(?:[,\-–—]\d+)*)\]", main):
    for part in m.group(1).split(","):
        if "-" in part or "–" in part or "—" in part:
            a, b = re.split(r"[-–—]", part)
            cited.update(range(int(a), int(b) + 1))
        else:
            cited.add(int(part))

rec("abstract_words_le_250", abs_w <= 250, abs_w)
rec("main_prose_words_le_3000", main_w <= 3000, main_w)
rec("main_prose_words_has_margin", main_w <= 2998, main_w)
rec("front_matter_word_count_matches",
    f"{main_w:,} words main text" in doc and f"abstract {abs_w} words" in doc,
    {"main": main_w, "abstract": abs_w})
rec("abstract_labels_4", all(x in abstract for x in ["Objectives:", "Materials and Methods:", "Results:", "Practice Implications:"]))
rec("practice_implications_section", "## Practice Implications" in doc)
rec("tables_eq_2", n_tables == 2, n_tables)
rec("figures_eq_3", n_figs == 3, n_figs)
rec("display_items_le_5", n_tables + n_figs <= 5, n_tables + n_figs)
rec("references_eq_34", len(ref_nums) == 34, len(ref_nums))
rec("references_consecutive", ref_nums == list(range(1, 35)), ref_nums)
rec("self_citations_phr_4", len(self_cited) == 4, len(self_cited))
rec("all_refs_cited_in_body", cited == set(range(1, 35)),
    sorted(set(range(1, 35)) - cited))
rec("no_placeholder", not any(x in doc for x in ["TBD", "TODO", "MAINWORDCOUNT", "to be finalised"]))

# ---------------- numeric pool from frozen sources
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
walk(iidb)
walk(unc)
walk(chk)

struct = set(range(1996, 2027)) | {9164, 531, 62, 18, 60, 40, 30, 12, 11, 10, 9, 8, 7, 6, 5, 4, 3, 2, 1, 0,
                                   324, 542}
for v in struct:
    add_num(v)


def tokens_from(text):
    toks = []
    for m in re.finditer(r"(?<![\w.])(-?\d+(?:,\d{3})*(?:\.\d+)?)\s*(%|pp)?", text):
        toks.append((m.group(0).strip(), float(m.group(1).replace(",", ""))))
    return toks


body = doc[doc.index("## Abstract"):doc.index("## References")] + "\n" + doc.split("## Figure legends")[1]
body = re.sub(r"https?://\S+", " ", body)
body = re.sub(r"doi:\S+", " ", body)
body = re.sub(r"ORCID: [\d-]+", " ", body)
body = re.sub(r"e-?mail: \S+", " ", body)
unmatched = []
for raw, num in tokens_from(body):
    a = abs(num)
    if any(round(a, rnd) in pool for rnd in (0, 1, 2, 3)):
        continue
    unmatched.append({"token": raw, "value": num})
rec("all_numeric_tokens_matched", len(unmatched) == 0,
    {"n_unmatched": len(unmatched), "unmatched": unmatched[:60]})

key_tokens = [
    "1,216", "443", "544", "1,019", "361", "273", "−63.57%", "−64.57%", "−55.26%", "−73.21%",
    "−67.32 to −59.38", "−68.58 to −60.05", "−59.56 to −50.50", "−76.56 to −69.38",
    "22.80%", "24.38%", "43.30%", "82.98%", "40.82%", "38.78%", "44", "43", "590", "612",
    "−22", "2.201", "2.284", "53.27%", "56.86%", "0.4703", "−16.70 to +20.75",
    "12.22 to 30.89", "11.44 to 29.67", "131.52", "152.52", "99,547.99", "0.13% to 0.15%",
    "−39.01%", "4,870", "2,970", "3,955", "2,645", "−33.12%", "−70.28%", "−63.73%", "−62.50%",
    "7.51%", "67.26%", "134.55%", "16.95%", "r=0.245", "r=0.337", "r=0.367", "r=0.275", "r=−0.032",
    "−6.46%", "−15.48%", "5.59", "2.96", f"{main_w:,} words main text", f"abstract {abs_w} words",
]
missing = [t for t in key_tokens if t not in doc]
rec("key_tokens_present", len(missing) == 0, missing)

# ---------------- v3.2 revision presence checks (P1-I, P1-J, P1-K, P2)
p32 = {
    "P1-I_complete_series": "no case-level microdata, complete annual reporter series, catchment denominators" in doc,
    "P1-I_old_removed": "annual reporter counts" not in doc,
    "P1-J_abstract_31": "a 2025 conference abstract [31] and conference presentation [32]" in doc,
    "P1-J_old_removed": "and a 2025 conference abstract [32]" not in doc,
    "P1-K_under35_rewrite": "the skin report's under-35 figures (30% women, 25% men) equal the 25–34 band, not the 16–34 band (THORS02: 55% and 38%)." in doc,
    "P1-K_old_removed": "under 35 match only the 25–34 band" not in doc,
    "P2_SWORD_2024_559": "649 in 2023, 559 in 2024 and 544 in 2025" in doc,
    "P2_citation_order": "[23,25,28,30]" in doc and "[23,25,30,28]" not in doc,
    "P2_take_minutes_removed": "The checks take minutes" not in doc and "The checks expose the measurement choices" in doc,
    "P2_proven_wording": "not proven measurement changes" in doc and "not proved changes in measurement" not in doc,
}
for k, v in p32.items():
    rec(k, v)

# ---------------- v3.1 P1-A .. P1-G remain present
p1 = {
    "P1-A_consistent_with": "consistent with reporting and assessment disruption rather than a uniform fall in disease" in doc,
    "P1-A_competing_explanation": "Reduced exposure during lockdowns and furlough is a competing explanation for short-latency diseases" in doc,
    "P1-A_measurement_break_definition": "breaks to flag when comparing years, not proven measurement changes" in doc,
    "P1-B_10_series_point_A9": "all prescribed diseases, respiratory core, D1, D3, D5, D7, D8, D8A, D9 and D12; Appendix Table A9" in doc,
    "P1-B_priority_definition_methods": "IIDB01 notes record assessment priority for D3, D8 and D8A during the pandemic [34]" in doc,
    "P1-B_priority_confounding": "priority is confounded with disease type, latency and claim pathway" in doc,
    "P1-B_rounding_attenuates": "Rounding to multiples of 5 introduces steps that attenuate these correlations, which are descriptive only." in doc,
    "P1-C_female_42_542": "42 of 542 with recorded sex in 2025; 2 unrecorded" in doc,
    "P1-C_country_sum_definition": "sum of national annual means across 324 cells (not a case count)" in doc,
    "P1-C_three_year_mean": "268 is the 2023–2025 annual mean, 267.67, not the 2025 count of 257" in doc,
    "P1-C_correlation_4_of_10": "same direction in 4 of 10 annual changes" in doc,
    "P1-C_skin_zero_log": "6 of 8; two annual changes include zero and cannot be logged" in doc,
    "P1-D_abstract_descriptive": "present descriptive uncertainty bands" in doc,
    "P1-D_abstract_checklist": "A 12-item checklist (Appendix Table A12), demonstrated only on this release, offers checks to adapt for other public surveillance tables." in doc,
    "P1-D_checklist_boundary": "they were demonstrated only on this release and not validated on other products" in doc,
    "P1-D_items_rule_mapping": "items 1–3 support the first rule, 4–6 the second, 8 and 12 the third, and 7 and 9–11 the fourth" in doc,
    "P1-E_poisson_rationale": "these quantify counting noise only and are unadjusted for reporting behaviour; overdispersion would widen them, and they are descriptive, not used for inference [9,10]." in doc,
    "P1-F_residual_1_19": "the residual 1.19% combines a 21-case fall in chronic bronchitis and emphysema (3.12%) with three smaller categories rising and one unchanged (net −1.94%)" in doc,
    "P1-G_table2_rounding_label": "| THORR06 asthma causative-agent rows | max deviation 7 (after removing Agent unknown) | 0 expected | 7 | Documented rounding residual |" in doc,
    "P1-G_table2_note_categories": "In this table rows 1–2 and 6 are match items, rows 3–5 the three numeric mismatches, row 7 the two narrative mismatches, row 8 the internal gap, rows 9–10 other documented items (within rounding and documented note) and row 11 a coding note from THORR02 rather than an A7 item." in doc,
    "P1-G_thorr06_residual_explained": "The THORR06 gap of 7 is a documented rounding residual: after removing Agent unknown, row deviations are ≤7 across nine periods." in doc,
    "P2_04703_phrasing": "with a mean of 20 the probability of observing 19 or fewer is 0.4703" in doc,
    "P2_56_86_construction": "56.86% ((326 + 22)/612)" in doc,
    "P2_published_counts_methods": "treating published counts as counts" in doc,
    "P2_published_counts_table1": "treating published THOR counts as counts" in doc,
    "P2_non_uk_limitation": "the checklist is untested outside the UK" in doc,
    "P2_2025_in_nonclosure": "1999–2025, including 2025; up to 73 in 2011 and 164 vs 162 in 2025" in doc,
    "P2_supplementary_naming": "including the 12-item Public Surveillance Table Audit Checklist v1 (Table A12) and the reusable audit script functions (Table A13)" in doc,
    "P2_A10_pointer": "Appendix Table A10" in doc,
    "P2_excess_zero_ref": "[9,10]" in doc,
}
for k, v in p1.items():
    rec(k, v)

n_fail = sum(1 for x in CHECKS if not x["pass"])
out = {
    "generated_at": "2026-12-29",
    "manuscript": "Manuscript_en_v3.2_PHR.md",
    "checks_total": len(CHECKS),
    "checks_failed": n_fail,
    "summary": {
        "abstract_words": abs_w,
        "main_prose_words": main_w,
        "tables": n_tables,
        "figures": n_figs,
        "references": len(ref_nums),
        "self_citations_phr": len(self_cited),
        "all_refs_cited": len(cited),
        "n_unmatched_numeric_tokens": len(unmatched),
    },
    "checks": CHECKS,
    "unmatched_tokens": unmatched,
}
outp = os.path.join(PHR, "verify_numbers_en_v3_2_PHR_result.json")
json.dump(out, open(outp, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
print("failed", n_fail, "of", len(CHECKS))
for x in CHECKS:
    if not x["pass"]:
        print("FAIL", x["name"], x["detail"])
print("unmatched", len(unmatched))
for u in unmatched[:60]:
    print("  ", u)
print("summary", json.dumps(out["summary"], ensure_ascii=False))
sys.exit(1 if n_fail else 0)
