# -*- coding: utf-8 -*-
"""Build Additional_file_1_PHR_v3.2.md and Appendix_PHR_v3.2.md for the PHR submission.

Sources (frozen):
- 论文流水线/阶段2-B-THOR职业病监测审计/build_meta.json and panels
- 阶段3 root Appendix_en_v2_OEM.md (Tables A2-A8 carried unchanged)
- PHR改投_20261229/iidb_external_control_result.json
- PHR改投_20261229/uncertainty_budget_result.json
- PHR改投_20261229/public_surveillance_audit_checklist_result.json
- PHR改投_20261229/Public_surveillance_table_audit_checklist_v1.md
- STROBE_checklist_en_v3.2_PHR.md

Runs structural assertions; exits non-zero on failure.
"""
import hashlib
import json
import os
import re
import sys

sys.stdout.reconfigure(encoding="utf-8")

S2 = r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\阶段2-B-THOR职业病监测审计"
S3 = r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\阶段3-B-THOR职业病监测审计"
PHR = os.path.join(S3, "PHR改投_20261229")

OUT_AF1 = os.path.join(S3, "Additional_file_1_PHR_v3.2.md")
OUT_APP = os.path.join(S3, "Appendix_PHR_v3.2.md")
STROBE_MD = os.path.join(S3, "STROBE_checklist_en_v3.2_PHR.md")
CHECKLIST_MD = os.path.join(PHR, "Public_surveillance_table_audit_checklist_v1.md")

bm = json.load(open(os.path.join(S2, "build_meta.json"), encoding="utf-8"))
iidb = json.load(open(os.path.join(PHR, "iidb_external_control_result.json"), encoding="utf-8"))
unc = json.load(open(os.path.join(PHR, "uncertainty_budget_result.json"), encoding="utf-8"))
chk = json.load(open(os.path.join(PHR, "public_surveillance_audit_checklist_result.json"), encoding="utf-8"))

FAILS = []
def check(name, ok, detail=""):
    if not ok:
        FAILS.append(f"{name}: {detail}")

# ---------- validate frozen inputs ----------
iidb_path = os.path.join(PHR, "iidb01.xlsx")
iidb_bytes = os.path.getsize(iidb_path)
iidb_sha = hashlib.sha256(open(iidb_path, "rb").read()).hexdigest()
check("iidb_bytes", iidb_bytes == 409796, str(iidb_bytes))
check("iidb_sha_matches_json", iidb_sha == iidb["source_sha256"], iidb_sha[:16])
check("iidb_sha_prefix", iidb_sha.startswith("62dc59f5"), iidb_sha[:16])
check("unc_assertions", unc["n_assertions_failed"] == 0 and unc["n_assertions"] == 62, str(unc["n_assertions"]))
check("chk_assertions", chk["n_assertions_failed"] == 0 and chk["n_assertions"] == 60, str(chk["n_assertions"]))
check("iidb_assertions", iidb["verification"]["source_cell_assertions"] == 18, str(iidb["verification"]["source_cell_assertions"]))

def fmt_signed(v, nd=2):
    return f"{v:+.{nd}f}"

def fmt_band(b, nd=2):
    if not b:
        return "NA"
    return f"{b[0]:.{nd}f} to {b[1]:.{nd}f}"

def esc(s):
    return s.replace("|", "/")

# ---------- A1 (30 inputs) ----------
a1 = []
a1.append("| Input | Bytes | SHA-256 (first 16 hex characters) |")
a1.append("|---|---:|---|")
for name, meta in bm["inputs"].items():
    a1.append(f"| {name} | {meta['bytes']:,} | {meta['sha256'][:16]} |")
a1.append(f"| iidb01.xlsx | {iidb_bytes:,} | {iidb_sha[:16]} |")
a1.append("")
a1.append("Note. 30 cached inputs; full 64-character SHA-256 hashes are in build_meta.json (29 THOR inputs) and iidb_external_control_result.json (iidb01.xlsx). The 12 Excel tables are THORR01–THORR06 and THORS01–THORS06 published by HSE on 19 November 2026; the PDFs and text extracts are the four 2026 statistical reports, the 2015 background quality report, the 2025 PEROSH presentation and the HSE sources page. The 29 THOR inputs were downloaded on 27 December 2026; iidb01.xlsx (DWP Industrial Injuries Disablement Benefit prescribed diseases, released 19 November 2026) was downloaded from the HSE statistics tables on 29 December 2026. Year windows: SWORD 1999–2025, EPIDERM 1998–2025; IIDB 2015–2025.")
n_a1_rows = sum(1 for x in a1 if x.startswith("| ") and "Input" not in x and "---" not in x)
check("a1_rows", n_a1_rows == 30, str(n_a1_rows))

# ---------- A2-A8 carried from v2 appendix ----------
v2 = open(os.path.join(S3, "Appendix_en_v2_OEM.md"), encoding="utf-8").read()
idx = v2.index("## Table A2.")
a2_a8 = v2[idx:].rstrip() + "\n"
for t in ["## Table A2.", "## Table A3.", "## Table A4.", "## Table A5.", "## Table A6.", "## Table A7.", "## Table A8."]:
    check("carried_" + t, t in a2_a8)

# v3.1 sync: Table A7 THORR06 wording to documented rounding residual, and Table 2 mapping note
check("a7_old_row_present", a2_a8.count('| thorr06_agent_gap_max | THORR06 | Max absolute gap of agent rows excl Agent unknown vs printed total substances | 7 | 0 | 7 | within_rounding | Max absolute gap 7 across 9 periods is consistent with rounding. |') == 1, str(a2_a8.count('| thorr06_agent_gap_max | THORR06 | Max absolute gap of agent rows excl Agent unknown vs printed total substances | 7 | 0 | 7 | within_rounding | Max absolute gap 7 across 9 periods is consistent with rounding. |')))
a2_a8 = a2_a8.replace('| thorr06_agent_gap_max | THORR06 | Max absolute gap of agent rows excl Agent unknown vs printed total substances | 7 | 0 | 7 | within_rounding | Max absolute gap 7 across 9 periods is consistent with rounding. |', '| thorr06_agent_gap_max | THORR06 | Max absolute gap of agent rows excl Agent unknown vs printed total substances | 7 | 0 | 7 | documented_rounding_residual | Documented rounding residual: after removing Agent unknown, row deviations are <=7 across nine periods. |')
check("a7_new_row_present", '| thorr06_agent_gap_max | THORR06 | Max absolute gap of agent rows excl Agent unknown vs printed total substances | 7 | 0 | 7 | documented_rounding_residual | Documented rounding residual: after removing Agent unknown, row deviations are <=7 across nine periods. |' in a2_a8)
check("a7_old_note_present", a2_a8.count('Note. Summary: 40 items total; 27 match; 3 mismatch; 2 narrative mismatch; 1 internal gap; 7 other documented. All items explained or handled: yes.') == 1, str(a2_a8.count('Note. Summary: 40 items total; 27 match; 3 mismatch; 2 narrative mismatch; 1 internal gap; 7 other documented. All items explained or handled: yes.')))
a2_a8 = a2_a8.replace('Note. Summary: 40 items total; 27 match; 3 mismatch; 2 narrative mismatch; 1 internal gap; 7 other documented. All items explained or handled: yes.', 'Note. Summary: 40 items total; 27 match; 3 mismatch; 2 narrative mismatch; 1 internal gap; 7 other documented. All items explained or handled: yes. This is the full 40-item list behind main-text Table 2: rows 1-2 and 6 of Table 2 are match items, rows 3-5 the three numeric mismatches, row 7 the two narrative mismatches, row 8 the internal gap, rows 9-10 other documented items (within rounding and documented note) and row 11 a coding note from THORR02 rather than an A7 item. The THORR06 row is a documented rounding residual: after removing Agent unknown, row deviations are <=7 across nine periods.')
check("a7_new_note_present", 'Note. Summary: 40 items total; 27 match; 3 mismatch; 2 narrative mismatch; 1 internal gap; 7 other documented. All items explained or handled: yes. This is the full 40-item list behind main-text Table 2: rows 1-2 and 6 of Table 2 are match items, rows 3-5 the three numeric mismatches, row 7 the two narrative mismatches, row 8 the internal gap, rows 9-10 other documented items (within rounding and documented note) and row 11 a coding note from THORR02 rather than an A7 item. The THORR06 row is a documented rounding residual: after removing Agent unknown, row deviations are <=7 across nine periods.' in a2_a8)

# ---------- A9 IIDB ----------
label = {
    "IIDB_ALL": "IIDB all prescribed diseases",
    "IIDB_RESPIRATORY_CORE": "IIDB respiratory core",
    "IIDB_RESPIRATORY_WITH_UPPER": "IIDB respiratory core with upper-respiratory codes",
    "IIDB_SKIN": "IIDB skin composite",
    "IIDB_D1": "D1 Pneumoconiosis",
    "IIDB_D3": "D3 Diffuse mesothelioma",
    "IIDB_D5": "D5 Dermatitis",
    "IIDB_D7": "D7 Occupational asthma",
    "IIDB_D8": "D8 Lung cancer with asbestosis",
    "IIDB_D8A": "D8A Lung cancer with asbestos exposure",
    "IIDB_D9": "D9 Diffuse pleural thickening",
    "IIDB_D12": "D12 Chronic bronchitis and/or emphysema",
    "THOR_SWORD": "THOR SWORD diagnoses",
    "THOR_EPIDERM": "THOR EPIDERM diagnoses",
}
years = iidb["years"]
annual_cols = ["IIDB_ALL", "IIDB_RESPIRATORY_CORE", "IIDB_D1", "IIDB_D3", "IIDB_D8A", "IIDB_D9", "IIDB_D12", "IIDB_SKIN", "THOR_SWORD", "THOR_EPIDERM"]
a9 = []
a9.append("### Table A9. DWP IIDB external administrative control, 2015–2025")
a9.append("")
a9.append("**Annual counts (Great Britain, both sexes combined, all disablement levels)**")
a9.append("")
a9.append("| Year | IIDB all | IIDB respiratory core | D1 | D3 | D8A | D9 | D12 | IIDB skin | THOR SWORD | THOR EPIDERM |")
a9.append("|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|")
for y in years:
    vals = [f"{int(iidb['series'][c][y]):,}" for c in annual_cols]
    a9.append(f"| {y} | " + " | ".join(vals) + " |")
a9.append("")
a9.append("**Percentage changes from 2015–2025 counts**")
a9.append("")
a9.append("| Series | 2019 | 2020 | 2025 | 2019–2020 % (95% Poisson band) | 2019–2025 % (95% band) | 2020–2025 % (95% band) |")
a9.append("|---|---:|---:|---:|---|---|---|")
metric_order = ["IIDB_ALL", "IIDB_RESPIRATORY_CORE", "IIDB_RESPIRATORY_WITH_UPPER", "IIDB_SKIN",
                "IIDB_D1", "IIDB_D3", "IIDB_D5", "IIDB_D7", "IIDB_D8", "IIDB_D8A", "IIDB_D9", "IIDB_D12",
                "THOR_SWORD", "THOR_EPIDERM"]
for k in metric_order:
    m = iidb["metrics"][k]
    def pct_band(val_key, band_key):
        v = m.get(val_key)
        if v is None:
            return "NA"
        return f"{v:.2f} ({fmt_band(m.get(band_key))})"
    a9.append(f"| {label[k]} | {int(m['2019'])} | {int(m['2020'])} | {int(m['2025'])} | {pct_band('chg_2019_2020_pct', 'band_2019_2020_poisson95')} | {pct_band('chg_2019_2025_pct', 'band_2019_2025_poisson95')} | {pct_band('chg_2020_2025_pct', 'band_2020_2025_poisson95')} |")
a9.append("")
spec = iidb["specificity_prioritised_vs_nonprioritised_2019_2020"]
pr = spec["prioritised_D3_D8_D8A"]
np_ = spec["non_prioritised_D1_D7_D9_D12"]
a9.append("**Specificity contrast: prioritised vs non-prioritised diseases**")
a9.append("")
a9.append("| Group | 2019 | 2020 | 2025 | 2019–2020 % | 2020–2025 % |")
a9.append("|---|---:|---:|---:|---:|---:|")
a9.append(f"| Prioritised for assessment (D3, D8, D8A) | {int(pr['2019']):,} | {int(pr['2020']):,} | {int(pr['2025']):,} | {pr['chg_2019_2020_pct']:.2f} | {pr['chg_2020_2025_pct']:.2f} |")
a9.append(f"| Not prioritised (D1, D7, D9, D12) | {int(np_['2019']):,} | {int(np_['2020']):,} | {int(np_['2025']):,} | {np_['chg_2019_2020_pct']:.2f} | {np_['chg_2020_2025_pct']:.2f} |")
a9.append("")
a9.append("**Year-on-year log-change concordance with THOR**")
a9.append("")
a9.append("| Pair | Annual changes (n) | Same direction | Pearson r |")
a9.append("|---|---:|---:|---:|")
conc_labels = {
    "2015_2025_resp_vs_SWORD": "IIDB respiratory core vs SWORD, 2015–2025",
    "2019_2025_resp_vs_SWORD": "IIDB respiratory core vs SWORD, 2019–2025",
    "2015_2025_IIDB_D1_vs_SWORD": "IIDB D1 vs SWORD, 2015–2025",
    "2015_2025_IIDB_D9_vs_SWORD": "IIDB D9 vs SWORD, 2015–2025",
    "2015_2025_IIDB_D7_vs_SWORD": "IIDB D7 vs SWORD, 2015–2025",
    "2015_2025_skin_vs_EPIDERM": "IIDB skin composite vs EPIDERM, 2015–2025",
    "2015_2025_D5_vs_EPIDERM": "IIDB D5 vs EPIDERM, 2015–2025",
}
for k, c in iidb["concordance_log_annual_changes"].items():
    a9.append(f"| {conc_labels[k]} | {c['n']} | {c['same_sign']} | {c['pearson_r_log_change']:.3f} |")
a9.append("")
a9.append("Note. IIDB01 (DWP, released 19 November 2026, downloaded 29 December 2026) counts assessment awards for prescribed diseases, not incident cases; values are rounded to multiples of 5 and hyphens denote 0 or rounding to 0. The respiratory core composites D1, D2, D3, D7, D8, D8A, D9, D10, D11, D12, D13, B6, C34; the skin composite composites D5, C21, C25, C30, C33. Prioritised diseases were D3, D8 and D8A. Percentage changes use the Poisson log-ratio approximation and are descriptive. IIDB is a benchmark of direction and specificity, not an incidence proxy or an annual substitute for THOR.")
a9.append("")
check("a9_all_fell", iidb["shock_concordance"]["all_key_series_fell_2019_2020"] is True)
check("a9_n_series_rows", sum(1 for x in a9 if x.startswith("| ") and any(x.startswith("| " + label[k] + " |") for k in metric_order)) == 14)

# ---------- A10 uncertainty: percent changes ----------
a10 = []
a10.append("### Table A10. Uncertainty budget: Poisson Monte Carlo intervals for 16 main percentage changes")
a10.append("")
a10.append("| Series | Measure | Window | Counts | Point change (%) | Analytic 95% band | Monte Carlo median (%) | Monte Carlo 95% interval |")
a10.append("|---|---|---|---:|---:|---|---:|---|")
measure_map = {"诊断数": "Diagnoses", "人数": "Individuals"}
for row in unc["percent_changes"]:
    a10.append(
        f"| {row['series'].upper()} | {measure_map.get(row['measure'], row['measure'])} | "
        f"{row['start_year']}–{row['end_year']} | {int(row['count_start']):,} to {int(row['count_end']):,} | "
        f"{fmt_signed(row['point_pct'])} | {fmt_band([row['analytic_ci_low'], row['analytic_ci_high']])} | "
        f"{fmt_signed(row['mc_median_pct'])} | {fmt_band([row['mc_ci_low'], row['mc_ci_high']])} |"
    )
a10.append("")
a10.append(f"Note. Published counts were treated as Poisson variables; {unc['mc_draws']:,} Monte Carlo samples were drawn (seed {unc['seed']}). The analytic band uses the Poisson log-ratio approximation. Intervals are descriptive and unadjusted for overdispersion or reporting behaviour.")
a10.append("")
check("a10_rows", sum(1 for x in a10 if x.startswith("| ") and "Series" not in x and "---" not in x) == 16)

# ---------- A11 bounds ----------
a11 = []
a11.append("### Table A11. Uncertainty bounds for category contributions, dual counts, the substance-row gap and suppressed country cells")
a11.append("")
a11.append("**A11.1 Category contributions, 2019–2025, with Monte Carlo 95% intervals**")
a11.append("")
a11.append("| Series | Category | 2019 | 2025 | Change | Contribution (%) | Monte Carlo median (%) | Monte Carlo 95% interval |")
a11.append("|---|---|---:|---:|---:|---:|---:|---|")
for row in unc["category_contributions"]:
    a11.append(
        f"| {row['series'].upper()} | {esc(row['category'])} | {int(row['count_2019']):,} | {int(row['count_2025']):,} | "
        f"{int(row['change']):+,} | {fmt_signed(row['contribution_pct'])} | {fmt_signed(row['mc_median_pct'])} | "
        f"{fmt_band([row['mc_ci_low'], row['mc_ci_high']])} |"
    )
a11.append("")
dc = unc["dual_count"]
c = dc["counts"]
a11.append("**A11.2 Engineered-stone silicosis: dual counts, exact Poisson intervals and share intervals**")
a11.append("")
a11.append("| Quantity | Table value | Report value | Difference | Interval |")
a11.append("|---|---:|---:|---|---|")
a11.append(f"| Engineered-stone silicosis, 2025 | {c['table_2025']} | {c['report_2025']} | +{c['count_difference']} | Exact Poisson 95%: {fmt_band(dc['poisson_exact_95ci']['20'])} (20) and {fmt_band(dc['poisson_exact_95ci']['19'])} (19) |")
a11.append(f"| Cumulative, 1999–2025 | {c['table_cumulative_1999_2025']} | {c['report_cumulative_1999_2025']} | +{c['cumulative_difference']} | Exact Poisson 95%: {fmt_band(dc['poisson_exact_95ci']['44'])} (44) and {fmt_band(dc['poisson_exact_95ci']['43'])} (43) |")
a11.append(f"| Share of all silicosis, 2025 | {c['table_share_pct']:.2f}% | {c['report_share_pct']:.2f}% | +{c['share_difference_pp']:.2f} pp | Clopper-Pearson 95%: {fmt_band(dc['share_ci']['20_of_49_clopper_pearson_95ci'])} (20/49) and {fmt_band(dc['share_ci']['19_of_49_clopper_pearson_95ci'])} (19/49); Wilson: {fmt_band(dc['share_ci']['20_of_49_wilson_95ci'])} and {fmt_band(dc['share_ci']['19_of_49_wilson_95ci'])} |")
a11.append(f"| Share difference (20/49 minus 19/49) | — | — | median +{dc['share_difference_mc']['median_pp']:.2f} pp | Monte Carlo 95%: {fmt_band([dc['share_difference_mc']['ci_low_pp'], dc['share_difference_mc']['ci_high_pp']])} pp; P(difference > 0) = {dc['share_difference_mc']['prob_difference_gt_0']:.4f} |")
a11.append("")
a11.append(f"Exact-count probabilities: P(X ≤ 19 when the mean is 20) = {dc['prob_poisson20_le_19']:.4f}; P(X ≤ 43 when the mean is 44) = {dc['prob_poisson44_le_43']:.4f}; probability of a count within 1 of 20 = {dc['prob_count_within_1_of_20']:.4f}. Growth 2024–2025: {dc['growth_2024_to_2025']['table_17_to_20_pct']:.2f}% (17 to 20, table) vs {dc['growth_2024_to_2025']['report_17_to_19_pct']:.2f}% (17 to 19, report). A one-case difference is within counting noise.")
a11.append("")
t = unc["thors06_gap22"]
a11.append("**A11.3 THORS06 dermatological substance-row gap, 2023–2025: scenarios and bounds**")
a11.append("")
a11.append(f"Rows: 33 substances summed to {t['rows_sum']} against a printed total of {t['printed_total']} (gap {t['gap']}, {t['gap_pct_of_printed']:.2f}% of the printed total and {t['gap_pct_of_rows']:.2f}% of the row sum); {t['cases']} cases; top five substances sum to {t['top5_sum']} (fifth-ranked value {t['fifth_rank_value']}); top three sum to {t['top3_sum']}.")
a11.append("")
a11.append("| Scenario | Total substances | Agents per case | Top-five share (%) | Top-three share (%) |")
a11.append("|---|---:|---:|---:|---:|")
sc = t["scenarios"]
a11.append(f"| Row sum correct (590) | {sc['rows_complete_total_590']['total']} | {sc['rows_complete_total_590']['agents_per_case']:.3f} | {sc['rows_complete_total_590']['top5_share_pct']:.2f} | {sc['rows_complete_total_590']['top3_share_pct']:.2f} |")
a11.append(f"| Printed total correct (612), missing outside top five | {sc['printed_total_612_missing_outside_top5']['total']} | {sc['printed_total_612_missing_outside_top5']['agents_per_case']:.3f} | {sc['printed_total_612_missing_outside_top5']['top5_share_pct']:.2f} | {sc['printed_total_612_missing_outside_top5']['top3_share_pct']:.2f} |")
a11.append(f"| Printed total correct (612), all missing in one top-five substance | {sc['printed_total_612_missing_all_in_top5']['total']} | {sc['printed_total_612_missing_all_in_top5']['agents_per_case']:.3f} | {sc['printed_total_612_missing_all_in_top5']['top5_share_pct']:.2f} | {sc['printed_total_612_missing_all_in_top5']['top3_share_pct']:.2f} |")
a11.append("")
b = t["bounds"]
a11.append(f"Bounds: substances per case {b['agents_per_case_range'][0]:.3f}–{b['agents_per_case_range'][1]:.3f}; top-five share {b['top5_share_range_pct'][0]:.2f}%–{b['top5_share_range_pct'][1]:.2f}%; top-three share {b['top3_share_range_pct'][0]:.2f}%–{b['top3_share_range_pct'][1]:.2f}%. Even if all {b['max_single_missing_substance']} missing cases belonged to one substance, it would not enter the top five (fifth value 34); top-five composition and top-three ranking are unchanged. For 2020–2022, rows summed to {b['prior_2020_2022']['rows_sum']} against a printed {b['prior_2020_2022']['printed_total']}, giving {b['prior_2020_2022']['agents_per_case_range'][0]:.3f}–{b['prior_2020_2022']['agents_per_case_range'][1]:.3f} substances per case, so the 2023–2025 increase persists.")
a11.append("")
cs = unc["country_suppression"]
a11.append("**A11.4 Suppressed country cells: bounds for the 18 SWORD cells below the national total**")
a11.append("")
a11.append(f"Of {cs['n_cells_total']} SWORD country cells, {cs['n_deficit_cells']} fell below the national three-year mean by more than 1.5. Total shortfall {cs['sum_deficit_18cells']:.2f}; bounded missing annual cases {cs['sum_lower_18cells']:.2f} to {cs['sum_upper_18cells']:.2f}; national average over all 324 cells {cs['sum_national_avg_all324cells']:,.2f}, so the lower and upper bounds are {cs['lower_share_of_all324_national_pct']:.2f}% to {cs['upper_share_of_all324_national_pct']:.2f}% of the 324-cell national total. Only {len(cs['main_window_2020_2025_cells'])} cells fall after 2020.")
a11.append("")
a11.append("| Sex | Code | Diagnosis | Period | Sum of countries | National average | Deficit | Candidates | Suppressed total (range) | Hidden share (%) |")
a11.append("|---|---|---|---|---:|---:|---:|---:|---|---|")
for r in cs["deficit_cells_detail"]:
    a11.append(f"| {r['sex']} | {r['code']} | {esc(r['diagnosis'])} | {r['period']} | {r['sum_countries']:.0f} | {r['national_avg']:.2f} | {r['deficit']:.2f} | {r['k_suppressed_candidates']} | {r['suppressed_total_lower']:.2f} to {r['suppressed_total_upper']:.2f} | {r['hidden_share_lower_pct']:.1f} to {r['hidden_share_upper_pct']:.1f} |")
a11.append("")
a11.append("Note. Counts below 10 are suppressed in the published country tables. Bounds use the deficit and the number of candidate suppressed cells, capping each cell at below 10; suppressed cells are not reconstructed or ranked. EPIDERM country tables had 4 of 90 cells below the national mean by more than 1.5 (maximum 5.67); see Table A5.")
a11.append("")
check("a11_contrib_rows", sum(1 for x in a11 if x.startswith("| ") and (" | " + " | ") and "Category" not in x and "Series" not in x and "Quantity" not in x and "Scenario" not in x and "Sex" not in x and "---" not in x) >= 18)
check("a11_supp_rows", sum(1 for r in cs["deficit_cells_detail"] if True) == 18)
check("a11_supp_sum", abs(cs["sum_deficit_18cells"] - 142.02) < 1e-6)

# ---------- A12 checklist table (from updated checklist md) ----------
chk_md = open(CHECKLIST_MD, encoding="utf-8").read()
check("chk_items_12", chk["n_checklist_items"] == 12 and len(chk["checklist"]) == 12)
chk_rows = []
for line in chk_md.splitlines():
    s = line.strip()
    if s.startswith("| ") and not s.startswith("| #") and not s.startswith("|---"):
        chk_rows.append(s)
check("chk_md_rows", len(chk_rows) == 12, str(len(chk_rows)))
check("chk_md_item1_updated", "30 inputs" in chk_md and "IIDB01" in chk_md)
a12 = []
a12.append("### Table A12. Public Surveillance Table Audit Checklist (version 1)")
a12.append("")
a12.append("A reusable 12-item checklist for reading, quoting or reporting numbers from publicly published aggregate surveillance tables. It was developed from the 19 November 2026 THOR release and applies to any aggregate surveillance product without microdata. Work through the twelve items before quoting a number; if an item is flagged, state the flag next to the number rather than choosing one value silently. Items 3–7 change what a series can be said to mean; items 8–12 change how precisely a difference can be described.")
a12.append("")
a12.append("| # | Check | Question to ask | Red flag | Worked example (THOR 2026) | What to do as a reader |")
a12.append("|---|---|---|---|---|---|")
a12.extend(chk_rows)
a12.append("")
a12.append("Notes. (1) The checks describe measurement properties of aggregate tables and do not estimate incidence, causality or the share of a change due to reporting behaviour. (2) The ±1.5 tolerance for country-cell deficits matches the three-year averaging and rounding rule; other publications may need a different stated tolerance. (3) A companion Python script (public_surveillance_audit_checklist.py) implements the reusable checks; against the frozen THOR panels it reproduces the worked-example numbers with 60 assertions and zero failures. (4) Checklist version 1, dated 2026-12-29 (updated to 30 hashed inputs including IIDB01); it may be adapted with attribution for other surveillance releases.")
a12.append("")
check("a12_rows", len(chk_rows) == 12)

# ---------- A13 reusable script ----------
a13 = []
a13.append("### Table A13. Reusable surveillance audit script: functions, self-tests and demonstration outputs")
a13.append("")
a13.append("**Functions** (`public_surveillance_audit_checklist.py`, Python 3.14 standard library only)")
a13.append("")
a13.append("| Function | Purpose |")
a13.append("|---|---|")
fn_desc = {
    "poisson_change(a, b)": "Poisson log-ratio percentage change and 95% band between two counts",
    "loglinear_trend(years, counts)": "Ordinary least squares log-linear annual change with 95% interval",
    "rows_vs_printed_total(parts_sum, printed_total, tol)": "Compare the sum of rows with a printed total within a stated tolerance",
    "subcategory_closure(sub_sum, total, tol)": "Test whether subcategories close to their parent total",
    "suppression_deficit(national, cells, tol)": "Test whether sub-area cells fall below the national value by more than a tolerance",
    "rounding_consistency(values, step)": "Check that values are multiples of the stated rounding step",
    "three_year_mean_check(printed, annual_mean, tol)": "Compare a three-year printed total with the mean of annual values",
}
for fn in chk["reusable_functions"]:
    a13.append(f"| `{fn}` | {fn_desc[fn]} |")
a13.append("")
a13.append(f"Self-test: {chk['n_assertions']} assertions, {chk['n_assertions_failed']} failed. Demonstration outputs on the frozen THOR data:")
a13.append("")
a13.append("| Demo | Result |")
a13.append("|---|---|")
d1 = chk["function_demos"]["suppression_deficit"]
a13.append(f"| Suppression deficit, SWORD country cells 1999–2001 (lung cancer, male) | 3 cells summed to {d1['cells_sum']:.0f} vs national {d1['national']:.2f}; deviation {d1['deviation']:.2f}; deficit {d1['deficit']:.2f} ({d1['status']}) |")
d2 = chk["function_demos"]["subcategory_closure_2025"]
a13.append(f"| Subcategory closure, pneumoconiosis 2025 | subcategories {d2['sub_sum']:.0f} vs total {d2['total']:.0f}; difference {d2['diff']:.0f} ({d2['status']}) |")
d3 = chk["function_demos"]["asthma_specific_trend_2010_2025"]
a13.append(f"| Asthma-specific SWORD log-linear trend, 2010–2025 | {d3['n_years']} years; annual change {d3['annual_pct']:.3f}% (95% interval {d3['ci_low_pct']:.3f} to {d3['ci_high_pct']:.3f}) |")
a13.append(f"| THORS06 2023–2025 row sum vs printed total | parts {chk['thors06_2023_2025']['parts_sum']:.0f} vs printed {chk['thors06_2023_2025']['printed_total']:.0f}; difference {chk['thors06_2023_2025']['diff']:+.0f} ({chk['thors06_2023_2025']['status']}) |")
a13.append("")
a13.append("Note. The script and its result file (public_surveillance_audit_checklist_result.json, public_surveillance_audit_checklist_applied_THOR_v1.csv) are archived in the public repository with the derived panels and verification outputs.")
a13.append("")

# ---------- STROBE section ----------
strobe = open(STROBE_MD, encoding="utf-8").read()
strobe_body = strobe.split("\n", 1)[1].strip()
strobe_body = strobe_body.replace("\n## Summary", "\n### Summary")

# ---------- assemble Appendix standalone ----------
def appendix_body(level):
    global a2_a8
    body = []
    body.append(f"{'#' * level} Table A1. Input files and SHA-256 manifest")
    body.append("")
    body.extend(a1)
    body.append("")
    # downgrade carried A2-A8 from '## ' to level
    carried = a2_a8
    for i in range(2, 9):
        carried = carried.replace(f"\n## Table A{i}.", f"\n{'#' * level} Table A{i}.")
    if level == 2:
        carried = carried.lstrip()  # starts with ## Table A2.
    else:
        carried = carried.lstrip()
    body.append(carried.rstrip())
    body.append("")
    suffix = "#" * level
    for block in (a9, a10, a11, a12, a13):
        for line in block:
            if line.startswith("### "):
                body.append(f"{suffix} {line[4:]}")
            else:
                body.append(line)
    return "\n".join(body).strip()

APP_HEADER = """# Appendix: Measurement audit of the UK THOR specialist surveillance tables for work-related respiratory and skin disease, 2019–2025

**Author:** Chengxuan Wang

**Affiliation:** School of Safety Engineering, China University of Mining and Technology, Xuzhou 221116, Jiangsu, China

**Corresponding author:** Chengxuan Wang; E-mail: 16263597@cumt.edu.cn; ORCID: 0009-0002-9609-2968

This appendix supports the main manuscript. All values are derived from the stage 2 analysis archive and the 2026-12-29 upgrade outputs (public repository, data/); every number is traceable to the source THOR tables and official HSE reports published on 19 November 2026, the DWP IIDB01 table released the same day, and the frozen analysis outputs. Percentages may not sum exactly to 100 because of rounding.
"""

app_text = APP_HEADER + "\n" + appendix_body(2) + "\n"
open(OUT_APP, "w", encoding="utf-8", newline="\n").write(app_text)

# ---------- assemble Additional file 1 ----------
AF1_HEADER = """# Additional file 1

**Supporting information for:** What public occupational disease surveillance tables can show: a measurement audit of the UK THOR respiratory and skin disease tables, 2019–2025

**Author:** Chengxuan Wang

**Affiliation:** School of Safety Engineering, China University of Mining and Technology, Xuzhou 221116, Jiangsu, China

**Corresponding author:** Chengxuan Wang; E-mail: 16263597@cumt.edu.cn; ORCID: 0009-0002-9609-2968

**Contents:** STROBE checklist; Appendix Tables A1–A13 (input manifest, category and annual panels, three-year and country checks, robustness and external anchors, 40-item reconciliation, direct versus audited readings, DWP IIDB external control, uncertainty budget, uncertainty bounds, the 12-item surveillance table audit checklist and the reusable audit script).

---

## STROBE checklist
"""

af1_text = AF1_HEADER + "\n" + strobe_body + "\n\n---\n\n## Appendix\n\n" + appendix_body(3) + "\n"
open(OUT_AF1, "w", encoding="utf-8", newline="\n").write(af1_text)

# ---------- structural checks ----------
for out_name, txt in [("af1", af1_text), ("app", app_text)]:
    for i in range(1, 14):
        check(f"{out_name}_has_A{i}", re.search(r"^#{2,3} Table A%d\." % i, txt, flags=re.M) is not None)

check("af1_has_strobe", "STROBE checklist" in af1_text and "1a" in af1_text)
check("af1_no_internal_markers", not any(k in af1_text for k in ["Gate B", "gate B", "rejection", "R-02", "C:\\Users", "内部", "OEM", "oemed-2026"]), "internal marker found")
check("af1_rows_total", sum(1 for l in af1_text.splitlines() if l.startswith("| ")) > 250)
check("app_has_13", app_text.count("## Table A") == 13, str(app_text.count("## Table A")))
check("af1_strobe_v32_header", "Manuscript: `Manuscript_en_v3.2_PHR.md`" in af1_text)
check("af1_strobe_236_abstract", "236-word structured abstract" in af1_text)
check("af1_strobe_2996_main", "2,996 main-text words" in af1_text)
check("app_a7_rounding_residual", "Documented rounding residual" in app_text)
check("af1_a7_rounding_residual", "Documented rounding residual" in af1_text)
check("app_a7_table2_mapping", "rows 1-2 and 6 of Table 2 are match items" in app_text)
check("af1_strobe_v32_sync", "2025 conference abstract [31] and conference presentation [32]" in af1_text and "complete annual reporter series" in af1_text)


print("wrote", OUT_AF1, len(af1_text), "chars", len(af1_text.splitlines()), "lines")
print("wrote", OUT_APP, len(app_text), "chars", len(app_text.splitlines()), "lines")
print("A1 rows", n_a1_rows, "A2-A8 carried", True)
if FAILS:
    print("FAILURES:")
    for f in FAILS:
        print(" -", f)
    sys.exit(1)
print("ALL CHECKS PASSED")
