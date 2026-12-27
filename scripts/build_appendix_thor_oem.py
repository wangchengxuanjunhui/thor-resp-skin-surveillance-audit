# -*- coding: utf-8 -*-
"""Build Appendix_en_v1_OEM.md from the frozen Stage 2 panels/results."""
import csv
import json
import os
import sys

sys.stdout.reconfigure(encoding="utf-8")
S2 = r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\阶段2-B-THOR职业病监测审计"
S3 = r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\阶段3-B-THOR职业病监测审计"
VERSION = sys.argv[1] if len(sys.argv) > 1 else "v1"
res = json.load(open(os.path.join(S2, "results_stage2.json"), encoding="utf-8"))
bm = json.load(open(os.path.join(S2, "build_meta.json"), encoding="utf-8"))

out = []
w = out.append

w("# Appendix: Measurement audit of the UK THOR specialist surveillance tables for work-related respiratory and skin disease, 2019–2025")
w("")
w("**Author:** Chengxuan Wang")
w("")
w("**Affiliation:** School of Safety Engineering, China University of Mining and Technology, Xuzhou 221116, Jiangsu, China")
w("")
w("**Corresponding author:** Chengxuan Wang; E-mail: 16263597@cumt.edu.cn; ORCID: 0009-0002-9609-2968")
w("")
w("This appendix supports the main manuscript. All values are derived from the stage 2 analysis archive (public repository, data/); every number is traceable to the source THOR tables and official HSE reports published on 19 November 2026. Percentages may not sum exactly to 100 because of rounding.")
w("")

# ---------------------------------------------------------------- A1
w("## Table A1. Input files and SHA-256 manifest")
w("")
w("| Input | Bytes | SHA-256 (first 16 hex characters) |")
w("|---|---:|---|")
for name, meta in bm["inputs"].items():
    w(f"| {name} | {meta['bytes']:,} | {meta['sha256'][:16]} |")
w("")
w(f"Note. {bm['n_inputs']} cached inputs; full 64-character SHA-256 hashes are in build_meta.json. The 12 Excel tables are THORR01–THORR06 and THORS01–THORS06 published by HSE on 19 November 2026; the PDFs and text extracts are the four 2026 statistical reports, the 2015 background quality report, the 2025 PEROSH presentation and the HSE sources page. Year windows: SWORD {bm['year_windows']['sword'][0]}–{bm['year_windows']['sword'][1]}, EPIDERM {bm['year_windows']['epiderm'][0]}–{bm['year_windows']['epiderm'][1]}.")
w("")

# ---------------------------------------------------------------- A2
cat_rows = list(csv.DictReader(open(os.path.join(S2, "category_panel.csv"), encoding="utf-8-sig")))
cats = {}
for r in cat_rows:
    if r["level"] == "top" and r["sex"] == "Total":
        cats.setdefault((r["series"], r["category"]), {})[int(r["year"])] = int(r["count"])
sword_order = res["categories"].get("sword_top_order") or None
# fall back to ordering by 2019 count from results if available
w("## Table A2. Diagnosis-category changes, 2019 to 2025")
w("")
for scheme, label in [("sword", "SWORD"), ("epiderm", "EPIDERM")]:
    entries = [(c, d) for (s, c), d in cats.items() if s == scheme and 2019 in d and 2025 in d]
    total19 = sum(d[2019] for _, d in entries)
    total25 = sum(d[2025] for _, d in entries)
    entries.sort(key=lambda x: (x[1][2019] - x[1][2025]), reverse=True)
    w(f"**{label} (total 2019: {total19:,}; 2025: {total25:,}; change: {total25 - total19:,})**")
    w("")
    w("| Category | 2019 | 2025 | Change | % change | Share 2019 (%) | Share 2025 (%) | Contribution to total change (%) |")
    w("|---|---:|---:|---:|---:|---:|---:|---:|")
    for c, d in entries:
        ch = d[2025] - d[2019]
        pct = f"{ch / d[2019] * 100:.2f}" if d[2019] else "NA"
        contrib = f"{ch / (total25 - total19) * 100:.2f}" if total25 != total19 else "NA"
        w(f"| {c} | {d[2019]:,} | {d[2025]:,} | {ch:+,} | {pct} | {d[2019]/total19*100:.2f} | {d[2025]/total25*100:.2f} | {contrib} |")
    w("")
w("Note. Category counts are from THORR02 and THORS02 (Total sex) and sum to the total diagnoses. Contribution is the category change divided by the total change. Non-malignant pleural disease is affected by the November 2026 coding revision and its change is not interpreted as incidence or reporting change.")
w("")

# ---------------------------------------------------------------- A3
annual = list(csv.DictReader(open(os.path.join(S2, "annual_panel.csv"), encoding="utf-8-sig")))
by = {(r["series"], int(r["year"])): r for r in annual}
w("## Table A3. Annual diagnoses, individuals and female share, 1999–2025 (SWORD) and 1998–2025 (EPIDERM)")
w("")
w("| Year | SWORD diagnoses | SWORD individuals | SWORD female diagnoses | SWORD female share (%) | EPIDERM diagnoses | EPIDERM individuals | EPIDERM female diagnoses | EPIDERM female share (%) |")
w("|---:|---:|---:|---:|---:|---:|---:|---:|---:|")
years = list(range(1998, 2026))
for y in years:
    s = by.get(("sword", y))
    e = by.get(("epiderm", y))
    cells = []
    for r in (s, e):
        if r is None:
            cells += ["—", "—", "—", "—"]
        else:
            cells += [f"{int(r['diagnoses']):,}", f"{int(r['individuals']):,}", f"{int(r['female_diagnoses']):,}", r["female_share_known_sex_pct"]]
    w(f"| {y} | " + " | ".join(cells) + " |")
w("")
w("Note. Values are from THORR01 and THORS01. Female share is the share of known-sex diagnoses; the 2025 SWORD total includes 2 diagnoses with sex not recorded. 2025 values are provisional in the source tables.")
w("")

# ---------------------------------------------------------------- A4
ty = res["three_year"]
w("## Table A4. Three-year table checks, 2023–2025 leading groups and causative-agent reconciliation")
w("")
w("### A4.1 Printed total rows versus annual means")
w("")
w("| Table | Checked cells | Maximum absolute deviation | All within ±1.5 |")
w("|---|---:|---:|---|")
for t, v in ty["totals_check"].items():
    w(f"| {t.upper()} | {v['n_cells']} | {v['max_abs_dev']} | {'Yes' if v['all_within_1_5'] else 'No'} |")
w("")
w("### A4.2 Leading groups, 2023–2025 (annual average)")
w("")
w("| Table and dimension | Top five (value) | Top-five sum | Denominator | Share (%) |")
w("|---|---|---:|---:|---:|")
for key, v in ty["top5_2023_2025"].items():
    names = "; ".join(f"{x['name']} ({x['value']})" for x in v["top5"])
    den = v.get("denominator_total", v.get("denominator_total_substances", "NA"))
    share = v.get("top5_share_of_total_pct", v.get("top5_share_of_substances_pct", "NA"))
    tsum = v.get("top5_sum", "Not additive")
    w(f"| {key} | {names} | {tsum} | {den} | {share} |")
w("")
w("Note. Unit-group rows are subsets of major groups and are not additive. THORR04–06 and THORS04–06 cover only asthma and contact dermatitis; no silicosis occupation or industry table is published in this release.")
w("")
w("### A4.3 Causative agents per case")
w("")
w("| Period | Asthma substances | Asthma cases | Agents per case | Dermatitis substances | Dermatitis cases | Agents per case |")
w("|---|---:|---:|---:|---:|---:|---:|")
for a, d in zip(ty["agents_per_case"]["thorr06"], ty["agents_per_case"]["thors06"]):
    w(f"| {a['period']} | {a['substances']} | {a['cases']} | {a['agents_per_case']:.2f} | {d['substances']} | {d['cases']} | {d['agents_per_case']:.2f} |")
w("")
w("### A4.4 Agent-row sums versus printed total causative substances")
w("")
w("| Scheme | Period | Sum of all agent rows | Unknown row | Sum excluding unknown | Printed total | Difference |")
w("|---|---|---:|---:|---:|---:|---:|")
for scheme, rows in ty["agent_sum_audit"].items():
    if not isinstance(rows, list):
        continue
    for r in rows:
        diff = r.get("sum_excluding_unknown", r.get("sum_all", 0)) - r["printed_total_substances"]
        w(f"| {scheme.upper()} | {r['period']} | {r['sum_all']} | {r.get('unknown_row', 'NA')} | {r.get('sum_excluding_unknown', 'NA')} | {r['printed_total_substances']} | {diff:+d} |")
w("")
w("Note. THORS06 2023–2025: the 33 substance rows sum to 590 against a printed total of 612 (difference −22, 3.6%), the only unresolved table-internal inconsistency; all other periods differ by no more than 4. THORR06 rows differ by at most 7 cases.")
w("")

# ---------------------------------------------------------------- A5
co = res["country"]
w("## Table A5. Country tables and suppression audit")
w("")
w("| Scheme and outcome | Country | 2017–2019 | 2020–2022 | 2023–2025 | Change 2017–2019 to 2020–2022 (%) | Change 2017–2019 to 2023–2025 (%) |")
w("|---|---|---:|---:|---:|---:|---:|")
for key, label in [("sword_diagnoses", "SWORD diagnoses"), ("epiderm_diagnoses", "EPIDERM diagnoses")]:
    for c in ["England", "Scotland", "Wales"]:
        v = co[key][c]
        w(f"| {label} | {c} | {v['2017_2019']} | {v['2020_2022']} | {v['2023_2025']} | {v['pct_2017_2019_to_2020_2022']} | {v['pct_2017_2019_to_2023_2025']} |")
w("")
w("| Scheme | Cells | Within ±1.5 | Deficit >1.5 | Excess >1.5 | Maximum deficit | Maximum excess |")
w("|---|---:|---:|---:|---:|---:|---:|")
for sch in ["sword", "epiderm"]:
    a = co["suppression_audit"][sch]
    w(f"| {sch.upper()} | {a['n_cells']} | {a['within_1_5']} | {a['deficit_cells_gt_1_5']} | {a['excess_cells_gt_1_5']} | {a['max_deficit']} | {a['max_excess']} |")
w("")
w("Note. Country values are listed without ranking; Scotland and Wales are small-cell sensitive. Printed zeros include cells suppressed when the actual count is below 10, so sums of country cells fall below national values in small cells. The maximum deficit for SWORD is 16.67 and for EPIDERM 5.67.")
w("")

# ---------------------------------------------------------------- A6
w("## Table A6. Robustness analyses and external anchors")
w("")
w("| Check | Specification | SWORD result | EPIDERM result |")
w("|---|---|---|---|")
r = res["robustness"]
w(f"| R1 | Individuals instead of diagnoses, 2019–2025 | {r['R1_individuals_outcome']['sword']['individuals_2019_2025_pct']}% | {r['R1_individuals_outcome']['epiderm']['individuals_2019_2025_pct']}% |")
w(f"| R1 | Individuals instead of diagnoses, 2020–2025 | +{r['R1_individuals_outcome']['sword']['individuals_2020_2025_pct']}% | {r['R1_individuals_outcome']['epiderm']['individuals_2020_2025_pct']}% |")
sw2 = r["R2_exclude_malignant_tumours"]["sword_excl_mesothelioma_lung_cancer"]
ep2 = r["R2_exclude_malignant_tumours"]["epiderm_excl_neoplasia"]
w(f"| R2 | Exclude malignant tumours, 2019–2025 | {sw2['pct_2019_2025']}% ({sw2['ci_2019_2025']['pct_ci95_low']} to {sw2['ci_2019_2025']['pct_ci95_high']}) | {ep2['pct_2019_2025']}% ({ep2['ci_2019_2025']['pct_ci95_low']} to {ep2['ci_2019_2025']['pct_ci95_high']}) |")
sw3 = r["R3_exclude_pneumoconiosis"]["sword_excl_pneumoconiosis_total"]
w(f"| R3 | Exclude pneumoconiosis, 2019–2025 | {sw3['pct_2019_2025']}% ({sw3['ci_2019_2025']['pct_ci95_low']} to {sw3['ci_2019_2025']['pct_ci95_high']}) | Not applicable |")
sw4 = r["R4_exclude_malignant_and_pneumoconiosis"]["sword_excl_meso_lung_pneumo"]
ep4 = r["R4_exclude_malignant_and_pneumoconiosis"]["epiderm_excl_neoplasia"]
w(f"| R4 | Exclude malignant tumours and pneumoconiosis, 2019–2025 | {sw4['pct_2019_2025']}% ({sw4['ci_2019_2025']['pct_ci95_low']} to {sw4['ci_2019_2025']['pct_ci95_high']}) | Same as R2 |")
w(f"| R4 | Exclude malignant tumours and pneumoconiosis, 2020–2025 | {sw4['pct_2020_2025']}% | {ep4['pct_2020_2025']}% |")
w(f"| R5 | Drop provisional 2025, 2019–2024 | {r['R5_drop_provisional_2025']['sword_2019_2024_pct']}% | {r['R5_drop_provisional_2025']['epiderm_2019_2024_pct']}% |")
w(f"| R6 | Sex stratified, 2019–2025 (female; male) | {r['R6_sex_stratified']['sword_female_2019_2025_pct']}%; {r['R6_sex_stratified']['sword_male_2019_2025_pct']}% | {r['R6_sex_stratified']['epiderm_female_2019_2025_pct']}%; {r['R6_sex_stratified']['epiderm_male_2019_2025_pct']}% |")
w(f"| R7 | England-only country table, 2017–2019 to 2020–2022 | {r['R7_england_only_country']['sword_diagnoses_2017_2019_to_2020_2022_pct']}% | {r['R7_england_only_country']['epiderm_diagnoses_2017_2019_to_2020_2022_pct']}% |")
w(f"| R8 | Leave-one-category-out range, 2019–2025 | {r['R8_leave_one_category_out']['sword']['min_pct_2019_2025']}% to {r['R8_leave_one_category_out']['sword']['max_pct_2019_2025']}% | {r['R8_leave_one_category_out']['epiderm']['min_pct_2019_2025']}% to {r['R8_leave_one_category_out']['epiderm']['max_pct_2019_2025']}% |")
w(f"| R9 | 2018 baseline, 2018–2025 | {r['R9_2018_baseline']['sword_2018_to_2025_pct']}% | {r['R9_2018_baseline']['epiderm_2018_to_2025_pct']}% |")
w(f"| R10 | 2015–2019 versus 2023–2025 means | {r['R10_period_mean_2015_2019_vs_2023_2025']['sword_pct']}% | {r['R10_period_mean_2015_2019_vs_2023_2025']['epiderm_pct']}% |")
w("")
w("**External anchors**")
w("")
w("| Anchor | Comparison | Result |")
w("|---|---|---|")
gap = res["external_anchors"]["model_vs_raw_gap"]
w(f"| HSE asthma report 2026 | Model annual change 2010–2025 vs raw asthma-specific SWORD | {gap['sword']['model_2010_2025_annual_pct']}% ({gap['sword']['model_2010_2025_ci'][0]} to {gap['sword']['model_2010_2025_ci'][1]}) vs −8.839% (−12.981 to −4.500); gap −5.59 pp (all-SWORD −10.921% shown for reference) |")
w(f"| HSE skin report 2026 | Model annual change 2010–2025 vs raw contact dermatitis | {gap['epiderm']['model_2010_2025_annual_pct']}% ({gap['epiderm']['model_2010_2025_ci'][0]} to {gap['epiderm']['model_2010_2025_ci'][1]}) vs {gap['epiderm']['raw_cd_2010_2025_annual_pct']}%; gap {gap['epiderm']['gap_2010_2025_pp']} pp |")
w(f"| HSE skin report 2026 | 'About 20% of pre-pandemic' | 2021–2025 mean vs 2015–2019 mean = {gap['epiderm']['report_20pct_claim_computed_2021_2025_over_2015_2019_pct']}% |")
w(f"| Gittins et al. 2025 EPICOH abstract | Modelled THOR trends to 2024 | Pre-pandemic respiratory −1.8%, skin −3.4%; post-pandemic SWORD about −8%, EPIDERM about −60%; excess-zero OR 2.4 (2021) and 4.0 (2022) for EPIDERM |")
w(f"| PEROSH 2025 and HSE background quality report | Reporter counts | 2024: 339 SWORD (31 core, 308 sample) and 100 EPIDERM (17 core, 83 sample); 1999–2014 averages about 471 chest physicians and 193 dermatologists |")
w("")
w("Note. External anchors are contextual; reporter counts use different definitions and were not used as denominators. Full values are in results_stage2.json (external_anchors).")
w("")

# ---------------------------------------------------------------- A7
items = res["reconciliation"]["items"]
w("## Table A7. Reconciliation of 40 official-product items")
w("")
w("| ID | Product | Item | Table value | Report value | Difference | Status | Handling |")
w("|---|---|---|---|---|---|---|---|")
for it in items:
    def clean(x):
        return str(x).replace("|", "/").replace("\n", " ")
    w(f"| {clean(it['id'])} | {clean(it.get('product', ''))} | {clean(it.get('item', ''))} | {clean(it.get('table_value', ''))} | {clean(it.get('report_value', ''))} | {clean(it.get('difference', ''))} | {clean(it.get('status', ''))} | {clean(it.get('handling', ''))} |")
w("")
s = res["reconciliation"]["summary"]
w(f"Note. Summary: {s['items_total']} items total; {s['match']} match; {s['mismatch']} mismatch; {s['narrative_mismatch']} narrative mismatch; {s['internal_gap']} internal gap; {s['other_documented']} other documented. All items explained or handled: {'yes' if s['all_items_explained_or_handled'] else 'no'}.")
w("")

if VERSION == "v2":
    w("## Table A8. Direct reading of the 2026 release without reconciliation versus audited results")
    w("")
    w("| Item | Direct reading (tables or reports alone, without reconciliation) | Audited result (this study) |")
    w("|---|---|---|")
    w("| SWORD 2019–2025 | 1,216 to 544, −55.26% | −55.26% (95% CI −59.56 to −50.50); single-year 2019–2020 fall −63.57% (−67.32 to −59.38); 2020–2025 +22.80% |")
    w("| EPIDERM 2019–2025 | 1,019 to 273, −73.21% | −73.21% (−76.56 to −69.38); 2019–2020 −64.57%; 2020–2025 −24.38% |")
    w("| SWORD category composition | Non-malignant pleural disease visible as the largest category | 43.30% of the decline; category affected by the retrospective November 2026 coding revision |")
    w("| Engineered-stone silicosis 2025 | 19 cases, cumulative 43, share 38.78% (silicosis report) or 20, 44, 40.82% (THORR01) | Both sets carried side by side; difference 1 case in 2025 and cumulative |")
    w("| Dermatitis causative substances 2023–2025 | Printed total 612 | 33 substance rows sum to 590; −22 (3.6%), unresolved |")
    w("| Country tables | Three-country values listed | 18/324 SWORD and 4/90 EPIDERM cells below the national total by more than 1.5 (maximum 16.67 and 5.67); England tracks the national series |")
    w("| Model versus raw trend 2010–2025 | Asthma model −3.25% per year; skin model −9.3% per year | Raw asthma −8.839% per year (gap −5.59 pp); raw dermatitis −12.257% per year (gap −2.96 pp) |")
    w("| Coding rules | Not flagged in tables | November 2026 non-malignant pleural disease revision; 2019 asthma-agent rule; pneumoconiosis subcategory non-closure (26 of 27 years, maximum +73); country suppression |")
    w("")
    w("Note. Direct reading means reading the 2026 tables or official reports without the reconciliation, not an assumption that official reports omit all caveats. pp, percentage points. All audited values are traceable to results_stage2.json and the Stage 2 panels; the raw asthma slope is the log-linear trend of the Asthma category in category_panel.csv (2010–2025).")
    w("")

path = os.path.join(S3, f"Appendix_en_{VERSION}_OEM.md")
open(path, "w", encoding="utf-8", newline="\n").write("\n".join(out) + "\n")
print("wrote", path, len("\n".join(out)), "chars", len(out), "lines")
