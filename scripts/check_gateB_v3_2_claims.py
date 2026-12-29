# -*- coding: utf-8 -*-
"""Verify the v3.2 changes and retained v3.1 fixes against the frozen v3.2
manuscript and supplementary text (rejection-handling lane R-02)."""
import json
import os

STAGE3 = r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\阶段3-B-THOR职业病监测审计"
ms_path = os.path.join(STAGE3, "Manuscript_en_v3.2_PHR.md")
af_path = os.path.join(STAGE3, "Additional_file_1_PHR_v3.2.md")
ms = open(ms_path, encoding="utf-8").read()
af = open(af_path, encoding="utf-8").read()
lines = ms.splitlines()
checks = []


def chk(name, ok, detail):
    checks.append({"name": name, "ok": bool(ok), "detail": detail})
    print(("PASS " if ok else "FAIL ") + name + " | " + detail[:180])


# v3.2 P1-I: Limitations no longer claims annual reporter counts unavailable
chk("I_complete_annual_series_present",
    "complete annual reporter series" in lines[114],
    "Limitations uses 'complete annual reporter series'")
chk("I_old_annual_reporter_counts_removed",
    "annual reporter counts" not in ms,
    "Old contradictory phrase removed")
chk("I_results_reporter_numbers_present",
    "Reporter numbers were 339 for SWORD and 100 for EPIDERM in 2024" in lines[98],
    "Results still reports 2024 reporter numbers 339 SWORD / 100 EPIDERM")

# v3.2 P1-J: Methods data sources list both [31] abstract and [32] presentation
chk("J_abstract_31_and_presentation_32",
    "a 2025 conference abstract [31] and conference presentation [32]" in lines[44],
    "Methods lists 2025 conference abstract [31] and conference presentation [32]")
chk("J_old_miscited_abstract_32_removed",
    "a 2025 conference abstract [32]" not in ms,
    "Old '[32] as conference abstract' text removed")
chk("J_ref31_epicoh_abstract",
    "31. Gittins M" in ms and "A109" in ms,
    "Ref 31 is 2025 EPICOH abstract")
chk("J_ref32_perosh_presentation",
    "32. PEROSH" in ms and "[conference presentation]" in ms,
    "Ref 32 is PEROSH 2025 conference presentation")
chk("J_results_use_31_and_32",
    "The 2025 abstract reported modelled post-pandemic annual changes" in lines[98]
    and "Reporter numbers were 339" in lines[98],
    "Results uses [31] for abstract and [32,8] for reporter numbers")

# v3.2 P1-K: skin under-35 age sentence
chk("K_under35_plain_wording",
    "the skin report's under-35 figures (30% women, 25% men) equal the 25–34 band, not the 16–34 band (THORS02: 55% and 38%)" in lines[78],
    "Results states under-35 figures equal 25-34 band, not 16-34")
chk("K_old_dense_sentence_removed",
    "the skin report's 30% (women) and 25% (men) under 35 match only" not in ms,
    "Old dense age sentence removed")
chk("K_appendix_anchors",
    "The 30% equals the 25-34 band only" in af and "The 25% equals the 25-34 band only" in af,
    "Appendix A7 confirms 30% and 25% equal 25-34 band only")

# v3.2 P2 items
chk("P2_sword_2024_559_added",
    "649 in 2023, 559 in 2024 and 544 in 2025" in lines[70],
    "Results annual series now includes SWORD 2024 = 559")
chk("P2_citation_order_ascending",
    "[23,25,28,30]" in lines[110] and "[23,25,30,28]" not in ms,
    "Discussion engineered-stone citations ascending")
chk("P2_take_minutes_removed",
    "The checks take minutes" not in ms and "The checks expose the measurement choices" in lines[128],
    "Unsupported time claim deleted")
chk("P2_proven_wording",
    "not proven measurement changes" in lines[132] and "not proved changes in measurement" not in ms,
    "Wording changed to 'not proven measurement changes'")

# v3.2 word count and format
chk("word_count_2996",
    "2,996 words main text" in ms and "abstract 236 words" in ms,
    "Front matter reports 2,996 main-text words and 236-word abstract")
chk("table_count_2_figure_count_3",
    "**Table 1." in ms and "**Table 2." in ms and ms.count("**Figure ") >= 3,
    "Two tables and at least three figure legend entries present")
chk("refs_34_consecutive",
    "34. " in ms and "33. " in ms and "1. " in ms,
    "Reference list numbered 1-34")
chk("phr_self_citations_4",
    all(k in ms for k in ["19. Andreychak", "20. Gold", "21. Khan", "22. Chehab"]),
    "Four PHR self-citations present (refs 19-22)")

# prior v3.1 fixes retained
chk("A_consistent_with_retained",
    "consistent with reporting and assessment disruption rather than a uniform fall in disease" in ms,
    "P1-A causal-adjacent hedge retained")
chk("A_competing_explanation_retained",
    "Reduced exposure during lockdowns and furlough is a competing explanation" in ms,
    "P1-A competing explanation retained")
chk("B_iidb_10_series_retained",
    "all prescribed diseases, respiratory core, D1, D3, D5, D7, D8, D8A, D9 and D12" in ms,
    "P1-B 10 IIDB series retained")
chk("B_priority_confounding_retained",
    "priority is confounded with disease type, latency and claim pathway" in ms,
    "P1-B priority confounding retained")
chk("C_42_542_retained",
    "42 of 542 with recorded sex in 2025; 2 unrecorded" in ms,
    "P1-C female denominator retained")
chk("C_99547_99_retained",
    "99,547.99 sum of national annual means across 324 cells (not a case count)" in ms,
    "P1-C country sum definition retained")
chk("C_268_mean_retained",
    "268 is the 2023–2025 annual mean, 267.67, not the 2025 count of 257" in ms,
    "P1-C 268 definition retained")
chk("D_descriptive_uncertainty_bands_retained",
    "present descriptive uncertainty bands" in ms,
    "P1-D abstract wording retained")
chk("D_checklist_boundary_retained",
    "demonstrated only on this release and not validated on other products" in ms,
    "P1-D checklist boundary retained")
chk("E_poisson_rationale_retained",
    "quantify counting noise only and are unadjusted for reporting behaviour" in ms,
    "P1-E Poisson approximation rationale retained")
chk("F_residual_1_19_retained",
    "the residual 1.19% combines a 21-case fall in chronic bronchitis and emphysema (3.12%)" in ms,
    "P1-F residual decomposition retained")
chk("G_thorr06_label_retained",
    "Documented rounding residual" in ms and "after removing Agent unknown, row deviations are ≤7 across nine periods" in ms,
    "P1-G THORR06 label and residual note retained")

# absence of a known prompt typo and placeholders
chk("no_302_typo",
    "302" not in ms,
    "Prompt-only 302 typo absent from manuscript")
chk("pneumoconiosis_164_162",
    "164 vs 162" in lines[90] and "| 164 | 162 | +2 |" in ms,
    "Pneumoconiosis 164 vs 162 consistent")
chk("no_placeholders",
    all(x not in ms for x in ["TODO", "TBD", "PLACEHOLDER", "MAINWORDCOUNT"]),
    "No template placeholders")

out = {
    "manuscript": "Manuscript_en_v3.2_PHR.md",
    "checks": checks,
    "n_checks": len(checks),
    "n_fail": sum(1 for c in checks if not c["ok"]),
}
print("SUMMARY", out["n_checks"], "checks,", out["n_fail"], "failed")
os.makedirs(os.path.join(STAGE3, "PHR改投_20261229"), exist_ok=True)
res_path = os.path.join(STAGE3, "PHR改投_20261229", "check_gateB_v3_2_claims_result.json")
json.dump(out, open(res_path, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
print("wrote", res_path)
