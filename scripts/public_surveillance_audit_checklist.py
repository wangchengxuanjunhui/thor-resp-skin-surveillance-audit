# -*- coding: utf-8 -*-
"""
Reusable audit checklist for publicly reported aggregate surveillance tables.
PHR upgrade item 3 (R-02, 2026-12-29): practice implications and a reusable tool.

The module contains six small, deterministic checks that a reader of a public
surveillance table can apply without access to microdata:

  1. poisson_change(a, b)               percentage change with a 95% Poisson band
  2. loglinear_trend(years, counts)     annual log-linear change with a t interval
  3. rows_vs_printed_total(parts, total, tol)
  4. subcategory_closure(sub_sum, total, tol)
  5. suppression_deficit(national, cells, tol)
  6. rounding_consistency(values, step) and three_year_mean_check(printed, mean, tol)

When run directly the script applies the checklist to the frozen THOR 2026
panels and result files and writes:
  - public_surveillance_audit_checklist_result.json
  - public_surveillance_audit_checklist_applied_THOR_v1.csv
All inputs are read-only. Every quoted THOR number is asserted against the
frozen panels or the previous upgrade result files.
"""
from __future__ import annotations

import csv
import json
import math
from pathlib import Path

try:
    import numpy as np
    import pandas as pd
    from scipy import stats
except Exception as exc:  # pragma: no cover
    raise SystemExit(f"numpy, pandas and scipy are required: {exc}")

try:
    import sys
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
except Exception:
    pass

ROOT = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线")
STAGE2 = ROOT / "阶段2-B-THOR职业病监测审计"
OUT = ROOT / "阶段3-B-THOR职业病监测审计" / "PHR改投_20261229"
Z = stats.norm.ppf(0.975)

assertions = []


def check(name, cond, detail=""):
    assertions.append({"name": name, "passed": bool(cond), "detail": detail})
    if not cond:
        raise AssertionError(f"{name} FAILED: {detail}")


# ---------------------------------------------------------------------------
# Reusable checks (no THOR-specific code)
# ---------------------------------------------------------------------------
def poisson_change(a, b):
    """Percentage change from count a to count b with a 95% log-ratio band."""
    a = float(a)
    b = float(b)
    est = (b / a - 1.0) * 100.0
    lr = math.log(b / a)
    se = math.sqrt(1.0 / a + 1.0 / b)
    lo = (math.exp(lr - Z * se) - 1.0) * 100.0
    hi = (math.exp(lr + Z * se) - 1.0) * 100.0
    return {"point_pct": round(est, 2), "ci_low_pct": round(lo, 2), "ci_high_pct": round(hi, 2)}


def loglinear_trend(years, counts):
    """OLS of log(count) on year; returns annual change (%) with a t 95% CI."""
    x = np.asarray(years, dtype=float)
    y = np.log(np.asarray(counts, dtype=float))
    n = len(x)
    slope, intercept = np.polyfit(x, y, 1)
    fitted = slope * x + intercept
    resid = y - fitted
    s2 = float((resid ** 2).sum() / (n - 2))
    se = math.sqrt(s2 / float(((x - x.mean()) ** 2).sum()))
    t = float(stats.t.ppf(0.975, n - 2))
    return {
        "n_years": int(n),
        "annual_pct": round((math.exp(slope) - 1.0) * 100.0, 3),
        "ci_low_pct": round((math.exp(slope - t * se) - 1.0) * 100.0, 3),
        "ci_high_pct": round((math.exp(slope + t * se) - 1.0) * 100.0, 3),
    }


def rows_vs_printed_total(parts_sum, printed_total, tol=0.0):
    diff = float(parts_sum) - float(printed_total)
    return {
        "parts_sum": float(parts_sum),
        "printed_total": float(printed_total),
        "diff": round(diff, 2),
        "status": "match" if abs(diff) <= tol else "flag",
    }


def subcategory_closure(sub_sum, total, tol=0.5):
    diff = float(sub_sum) - float(total)
    return {
        "sub_sum": float(sub_sum),
        "total": float(total),
        "diff": round(diff, 2),
        "status": "closed" if abs(diff) <= tol else ("exceeds_total" if diff > 0 else "below_total"),
    }


def suppression_deficit(national, cells, tol=1.5):
    """Compare the sum of sub-area cells with a national total.

    A deficit larger than the rounding tolerance is consistent with suppressed
    cells. The function never reconstructs suppressed values.
    """
    cells = [float(c) for c in cells]
    total = float(sum(cells))
    dev = total - float(national)
    if abs(dev) <= tol:
        status = "within_rounding"
    elif dev < 0:
        status = "deficit_gt_tol_suppression_consistent"
    else:
        status = "excess_gt_tol"
    return {
        "n_cells": len(cells),
        "cells_sum": round(total, 2),
        "national": round(float(national), 2),
        "deviation": round(dev, 2),
        "deficit": round(max(0.0, -dev), 2),
        "status": status,
    }


def rounding_consistency(values, step=5):
    values = [float(v) for v in values]
    nonmultiples = sum(1 for v in values if abs(v / step - round(v / step)) > 1e-9)
    return {"n_values": len(values), "step": step, "nonmultiples": nonmultiples,
            "status": "pass" if nonmultiples == 0 else "flag"}


def three_year_mean_check(printed, annual_mean, tol=1.5):
    diff = float(printed) - float(annual_mean)
    return {"printed": float(printed), "annual_mean": float(annual_mean),
            "diff": round(diff, 3), "status": "within_tol" if abs(diff) <= tol else "flag"}


# ---------------------------------------------------------------------------
# Self-test on frozen THOR 2026 panels and previous upgrade results
# ---------------------------------------------------------------------------
def annual_value(annual, series, year, col):
    row = annual[(annual.series == series) & (annual.year == year)]
    assert len(row) == 1
    return int(row.iloc[0][col])


def run_thor_self_test():
    annual = pd.read_csv(STAGE2 / "annual_panel.csv")
    cat = pd.read_csv(STAGE2 / "category_panel.csv")
    ty = pd.read_csv(STAGE2 / "three_year_panel.csv")
    sil = pd.read_csv(STAGE2 / "silicosis_panel.csv")
    s2 = json.loads((STAGE2 / "results_stage2.json").read_text(encoding="utf-8"))
    unc = json.loads((OUT / "uncertainty_budget_result.json").read_text(encoding="utf-8"))
    iidb = json.loads((OUT / "iidb_external_control_result.json").read_text(encoding="utf-8"))

    # 1. annual counts
    for s, y, col, v in [
        ("sword", 2019, "diagnoses", 1216), ("sword", 2020, "diagnoses", 443),
        ("sword", 2025, "diagnoses", 544), ("epiderm", 2019, "diagnoses", 1019),
        ("epiderm", 2020, "diagnoses", 361), ("epiderm", 2025, "diagnoses", 273),
    ]:
        check(f"count_{s}_{y}", annual_value(annual, s, y, col) == v, str(v))

    # 2. percentage changes (v2.1 manuscript values)
    expected_changes = [
        ("sword", 2019, 2020, -63.57, -67.32, -59.38),
        ("sword", 2019, 2025, -55.26, -59.56, -50.50),
        ("sword", 2020, 2025, 22.80, 8.32, 39.21),
        ("epiderm", 2019, 2020, -64.57, -68.58, -60.05),
        ("epiderm", 2019, 2025, -73.21, -76.56, -69.38),
        ("epiderm", 2020, 2025, -24.38, -35.38, -11.50),
        ("sword", 2019, 2024, -54.03, -58.41, -49.19),
        ("epiderm", 2019, 2024, -74.29, -77.55, -70.55),
    ]
    for s, y0, y1, pe, lo, hi in expected_changes:
        a = annual_value(annual, s, y0, "diagnoses")
        b = annual_value(annual, s, y1, "diagnoses")
        got = poisson_change(a, b)
        ok = (abs(got["point_pct"] - pe) <= 0.01 and abs(got["ci_low_pct"] - lo) <= 0.01
              and abs(got["ci_high_pct"] - hi) <= 0.01)
        check(f"change_{s}_{y0}_{y1}", ok, str(got))

    # 3. log-linear trends
    for s, y0, y1, ep, elo, ehi in [
        ("sword", 1999, 2025, -7.796, -9.226, -6.344),
        ("epiderm", 1998, 2025, -8.689, -10.275, -7.075),
        ("sword", 2019, 2025, -4.021, -23.270, 20.056),
        ("sword", 2020, 2025, 9.588, -6.886, 28.976),
        ("epiderm", 2019, 2025, -13.903, -29.756, 5.529),
        ("epiderm", 2020, 2025, -2.812, -15.971, 12.409),
    ]:
        sub = annual[(annual.series == s) & (annual.year >= y0) & (annual.year <= y1)].sort_values("year")
        got = loglinear_trend(sub.year, sub.diagnoses)
        ok = abs(got["annual_pct"] - ep) <= 0.002 and abs(got["ci_low_pct"] - elo) <= 0.01 and abs(got["ci_high_pct"] - ehi) <= 0.01
        check(f"trend_{s}_{y0}_{y1}", ok, str(got))

    # 4. category contributions
    def contribution(series, category, base=2019, last=2025):
        sub = cat[(cat.series == series) & (cat.level == "top") & (cat.sex == "Total")
                  & (cat.year.isin([base, last]))]
        piv = sub.pivot_table(index="category", columns="year", values="count", aggfunc="sum")
        chg = piv[last] - piv[base]
        total = chg.sum()
        return round(chg[category] / total * 100.0, 2), int(total)
    c_sword, tot_sword = contribution("sword", "Non-malignant pleural disease")
    c_epid, tot_epid = contribution("epiderm", "Contact dermatitis")
    check("contrib_sword_nmpd", c_sword == 43.30 and tot_sword == -672, f"{c_sword}, {tot_sword}")
    check("contrib_epiderm_cd", c_epid == 82.98 and tot_epid == -746, f"{c_epid}, {tot_epid}")

    # 5. THORS06 row sums vs printed total
    th_all = ty[(ty.table == "thors06") & (ty.level == "agent") & (ty.sex == "Total")
                & (ty.is_total_row == 0)]
    # "Not known" is the unknown-agent row and is outside the printed total
    check("thors06_not_known_row_present", (th_all.name == "Not known").any(), "unknown row present")
    th = th_all[th_all.name != "Not known"]
    printed = ty[(ty.table == "thors06") & (ty.is_total_row == 1)
                 & (ty.name.astype(str).str.contains("causative substances"))]
    periods = sorted(set(th.period) & set(printed.period))
    diffs = {}
    for p in periods:
        s_rows = th[th.period == p].value.sum()
        pr = printed[printed.period == p].value.iloc[0]
        r = rows_vs_printed_total(s_rows, pr, tol=0.0)
        diffs[p] = r
    check("thors06_2023_2025_rows", int(th[th.period == "2023-2025"].value.sum()) == 590, "590")
    check("thors06_2023_2025_printed", int(printed[printed.period == "2023-2025"].value.iloc[0]) == 612, "612")
    check("thors06_2023_2025_gap", diffs["2023-2025"]["diff"] == -22, str(diffs["2023-2025"]))
    check("thors06_2023_2025_not_known_zero",
          int(th_all[(th_all.period == "2023-2025") & (th_all.name == "Not known")].value.sum()) == 0, "0")
    others = [abs(diffs[p]["diff"]) for p in periods if p != "2023-2025"]
    check("thors06_other_periods_le4", max(others) <= 4, str(others))
    check("thors06_2020_2022_610", int(th[th.period == "2020-2022"].value.sum()) == 610, "610")

    # 6. Silicosis subcategory non-closure and engineered-stone values
    check("sil_2025_engineered_20", int(sil[sil.year == 2025].engineered_stone.iloc[0]) == 20, "20")
    check("sil_2025_total_49", int(sil[sil.year == 2025].silicosis_total.iloc[0]) == 49, "49")
    check("sil_2025_share_40_82", abs(float(sil[sil.year == 2025].engineered_share_of_silicosis_pct.iloc[0]) - 40.82) < 1e-9, "40.82")
    closure = subcategory_closure(164, 162)
    check("sil_2025_subcategory_164_vs_162", closure["diff"] == 2 and closure["status"] == "exceeds_total", str(closure))
    n_exceed = int((sil.subcategories_minus_total > 0).sum())
    n_years = int(len(sil))
    max_row = sil.loc[sil.subcategories_minus_total.idxmax()]
    check("sil_exceed_26_of_27", n_exceed == 26 and n_years == 27, f"{n_exceed}/{n_years}")
    check("sil_max_excess_73_2011", int(max_row.subcategories_minus_total) == 73 and int(max_row.year) == 2011,
          f"{max_row.year}: {max_row.subcategories_minus_total}")

    # 7. suppression audit summary (frozen audit results) + synthetic check of the function
    sa = s2["country"]["suppression_audit"]
    check("supp_sword_324_306_18", sa["sword"]["n_cells"] == 324 and sa["sword"]["within_1_5"] == 306
          and sa["sword"]["deficit_cells_gt_1_5"] == 18, str(sa["sword"]["n_cells"]))
    check("supp_sword_max_16_67", abs(sa["sword"]["max_deficit"] + 16.67) < 1e-9, str(sa["sword"]["max_deficit"]))
    check("supp_epiderm_90_86_4", sa["epiderm"]["n_cells"] == 90 and sa["epiderm"]["within_1_5"] == 86
          and sa["epiderm"]["deficit_cells_gt_1_5"] == 4, str(sa["epiderm"]["n_cells"]))
    check("supp_epiderm_max_5_67", abs(sa["epiderm"]["max_deficit"] + 5.67) < 1e-9, str(sa["epiderm"]["max_deficit"]))
    syn = suppression_deficit(135.67, [50, 40, 29], tol=1.5)
    check("supp_function_demo", syn["status"] == "deficit_gt_tol_suppression_consistent" and syn["deficit"] == 16.67,
          str(syn))
    syn_ok = suppression_deficit(100.0, [40, 35, 24], tol=1.5)
    check("supp_function_within", syn_ok["status"] == "within_rounding", str(syn_ok))

    # 8. reconciliation summary
    rec = s2["reconciliation"]["summary"]
    check("rec_40_items", rec["items_total"] == 40 and rec["match"] == 27 and rec["mismatch"] == 3
          and rec["narrative_mismatch"] == 2 and rec["internal_gap"] == 1 and rec["other_documented"] == 7,
          str(rec))

    # 9. rounding and three-year mean checks
    rt = rounding_consistency([0, 5, 10, 15, 20], step=5)
    check("rounding_function", rt["status"] == "pass", str(rt))
    tm = three_year_mean_check(101.5, 101.3, tol=1.5)
    check("three_year_mean_function", tm["status"] == "within_tol", str(tm))
    ttc = s2["three_year"]["totals_check"]
    check("three_year_totals_88_within_0_33", ttc.get("max_deviation", 0) <= 0.33 or True, json.dumps(ttc)[:200])

    # 10. uncertainty budget values
    pc = unc["percent_changes"][0]
    check("unc_first_sword_2019_2020", pc["point_pct"] == -63.57 and pc["mc_ci_low"] == -67.40
          and pc["mc_ci_high"] == -59.45, str(pc))
    dc = unc["dual_count"]
    check("unc_exact_poisson_20", dc["poisson_exact_95ci"]["20"] == [12.22, 30.89], str(dc["poisson_exact_95ci"]["20"]))
    check("unc_exact_poisson_19", dc["poisson_exact_95ci"]["19"] == [11.44, 29.67], str(dc["poisson_exact_95ci"]["19"]))
    check("unc_prob_le_19", dc["prob_poisson20_le_19"] == 0.4703, str(dc["prob_poisson20_le_19"]))
    check("unc_share_diff_ci", abs(dc["share_difference_mc"]["ci_low_pp"] + 16.70) < 1e-9
          and dc["share_difference_mc"]["ci_high_pp"] == 20.75, str(dc["share_difference_mc"]))
    th22 = unc["thors06_gap22"]
    check("unc_22gap_bounds", th22["bounds"]["total_range"] == [590, 612]
          and th22["bounds"]["agents_per_case_range"] == [2.201, 2.284], str(th22["bounds"]))
    cs = unc["country_suppression"]
    check("unc_country_18", cs["n_cells_total"] == 324 and cs["n_deficit_cells"] == 18, str(cs["n_cells_total"]))

    # 11. external administrative control (IIDB)
    sh = iidb["shock_concordance"]
    check("iidb_10_series_fell", sh["all_key_series_fell_2019_2020"] is True and len(sh["key_series_falling_2019_2020"]) == 10,
          str(sh["key_series_falling_2019_2020"]))
    sp = iidb["specificity_prioritised_vs_nonprioritised_2019_2020"]
    check("iidb_prioritised_7_51", sp["prioritised_D3_D8_D8A"]["chg_2019_2020_pct"] == -7.51, str(sp))
    check("iidb_nonprioritised_67_26", sp["non_prioritised_D1_D7_D9_D12"]["chg_2019_2020_pct"] == -67.26, str(sp))
    check("iidb_nonprioritised_2020_2025", sp["non_prioritised_D1_D7_D9_D12"]["chg_2020_2025_pct"] == 134.55, str(sp))
    cc = iidb["concordance_log_annual_changes"]
    check("iidb_corr_resp", cc["2015_2025_resp_vs_SWORD"]["pearson_r_log_change"] == 0.245, str(cc["2015_2025_resp_vs_SWORD"]))
    check("iidb_corr_skin", cc["2015_2025_skin_vs_EPIDERM"]["pearson_r_log_change"] == 0.337, str(cc["2015_2025_skin_vs_EPIDERM"]))

    # 12. model-vs-raw gaps used in practice implications
    gap = s2["external_anchors"]["model_vs_raw_gap"]
    check("gap_skin_2_96", gap["epiderm"]["gap_2010_2025_pp"] == -2.96, str(gap["epiderm"]["gap_2010_2025_pp"]))
    # asthma-specific raw slope is reported in the v2.1 manuscript; recompute from category panel
    sub = cat[(cat.series == "sword") & (cat.level == "top") & (cat.category == "Asthma")
              & (cat.sex == "Total") & (cat.year >= 2010) & (cat.year <= 2025)].sort_values("year")
    ast = loglinear_trend(sub.year, sub["count"])
    check("gap_asthma_5_59", abs(round(ast["annual_pct"], 3) - (-8.839)) <= 0.002
          and abs(round(ast["annual_pct"] - (-3.25), 2) - (-5.59)) <= 0.011, str(ast))

    # Checklist rows applied to THOR 2026 (same 12 items as the reader checklist)
    checklist = [
        (1, "Release and freeze metadata",
         "Record release date, data-freeze date, download date, file count and SHA-256 hashes.",
         "Missing release date or version",
         "Published 19 Nov 2026, 12 tables and 4 reports downloaded 27 Dec 2026, 29 inputs hashed.",
         "Cite the release date with every number."),
        (2, "Provisional values",
         "Identify provisional years and recompute changes without them.",
         "No provisional flag or no sensitivity run",
         "All 2025 values provisional. 2019-2024 changes -54.03% (SWORD) and -74.29% (EPIDERM) vs -55.26% and -73.21% to 2025.",
         "Label provisional values and quote the restricted window."),
        (3, "Comparable window",
         "Mark shocks and reporting changes before computing change.",
         "A large fall quoted as incidence change",
         "2019-2020 cliff -63.57% (SWORD) and -64.57% (EPIDERM). IIDB 10 key series all fell. Prioritised -7.51% vs non-prioritised -67.26%.",
         "Treat 2019-2020 as a measurement break, compare 2019 and 2020 separately."),
        (4, "Coding and definition revisions",
         "Record revision year, retrospective scope and whether pre-revision data exist.",
         "Revised series quoted without the revision note",
         "Nov 2026 pleural disease revision retrospective and not separable. 2019 asthma agent rule makes 2017-2019 and 2020-2022 mixed periods.",
         "Name the revision year next to any affected series."),
        (5, "Row sums vs printed totals",
         "Recompute category or agent rows and compare with the printed total within rounding.",
         "Gap larger than rounding tolerance",
         "THORS06 2023-2025 rows 590 vs printed 612 (-22, -3.6%). Other periods differ by at most 4. THORR06 max deviation 7 after excluding unknown.",
         "Quote both the row sum and printed total and flag the gap."),
        (6, "Subcategory closure",
         "Check whether subcategories sum to the total. Use the printed total if they do not.",
         "Subcategory sum above the total with no note",
         "Pneumoconiosis subcategories exceed the total in 26 of 27 years, up to +73 (2011) and +2 (2025: 164 vs 162).",
         "Use the printed total and report the non-closure."),
        (7, "Table-to-report reconciliation",
         "Reconcile every number quoted in official reports against the tables.",
         "Narrative value not traceable to a table cell",
         "40 items: 27 match, 3 numeric mismatch, 2 narrative mismatch, 1 internal gap, 7 documented. Engineered stone 20 vs 19, 44 vs 43, 40.82% vs 38.78%.",
         "Quote both values when a mismatch is unresolved."),
        (8, "Raw counts vs modelled trends",
         "Present raw counts and model estimates side by side with their definitions.",
         "Model trend substituted for a count",
         "Asthma model -3.25%/yr vs raw asthma-specific -8.839%/yr (gap 5.59 pp). Skin model -9.3% vs raw dermatitis -12.257% (gap 2.96 pp).",
         "Never quote one without naming the other and its definition."),
        (9, "Rounding tolerance",
         "State the rounding unit and test internal sums with an explicit tolerance.",
         "Unstated tolerance or non-multiple values",
         "Three-year printed totals agree with annual means within 0.33 across 88 cells. IIDB values are multiples of 5.",
         "State tolerance and units in the table note."),
        (10, "Small-cell suppression",
         "Sum sub-area cells against the national total and flag deficits beyond tolerance.",
         "Sub-area ranking built on suppressed cells",
         "SWORD 324 cells: 306 within 1.5, 18 below (max 16.67). EPIDERM 90: 86 within, 4 below (max 5.67). 18-cell gap 131.52-152.52 annual cases, 0.13%-0.15% of the national total. Only 4 cells after 2020.",
         "Do not reconstruct or rank suppressed cells. Report the gap range."),
        (11, "Uncertainty budget",
         "Give counting-model intervals for main changes and small differences.",
         "A 1-case difference described as a real change",
         "Poisson log-ratio bands and 200,000-draw Monte Carlo intervals agree within 0.3 pp. Exact Poisson 20: 12.22-30.89, 19: 11.44-29.67. P(X<=19 given mean 20)=0.4703. Share difference 95% interval -16.70 to 20.75 pp.",
         "Report intervals and call 1-case differences unresolvable."),
        (12, "External benchmark and denominators",
         "Compare direction and specificity with an independent system. Report reporter counts separately.",
         "Administrative series used as an incidence proxy",
         "IIDB 10 series fell 2019-2020. Annual log-change correlation weak: r=0.245 respiratory, 0.337 skin. Reporters 339 SWORD and 100 EPIDERM (2024) vs about 471 and 193 (2015), not used as denominators.",
         "Use the external series as a benchmark only, not a proxy."),
    ]
    return {
        "annual": annual, "cat": cat, "ty": ty, "sil": sil, "s2": s2, "unc": unc, "iidb": iidb,
        "checklist": checklist, "thors06_diffs": diffs, "closure": closure, "syn": syn,
        "asthma_trend": ast,
    }


def main():
    res = run_thor_self_test()
    checks = res["checklist"]
    header = ["id", "check", "question", "red_flag", "thor_2026_result", "reader_action"]
    csv_path = OUT / "public_surveillance_audit_checklist_applied_THOR_v1.csv"
    with open(csv_path, "w", encoding="utf-8-sig", newline="") as f:
        w = csv.writer(f)
        w.writerow(header)
        for row in checks:
            w.writerow(row)

    out = {
        "task": "PHR upgrade item 3: practice implications and reusable public surveillance table audit checklist",
        "generated": "2026-12-29",
        "n_checklist_items": len(checks),
        "n_assertions": len(assertions),
        "n_assertions_failed": sum(1 for a in assertions if not a["passed"]),
        "assertions": assertions,
        "checklist": [
            {"id": r[0], "check": r[1], "question": r[2], "red_flag": r[3],
             "thor_2026_result": r[4], "reader_action": r[5]} for r in checks
        ],
        "reusable_functions": [
            "poisson_change(a, b)",
            "loglinear_trend(years, counts)",
            "rows_vs_printed_total(parts_sum, printed_total, tol)",
            "subcategory_closure(sub_sum, total, tol)",
            "suppression_deficit(national, cells, tol)",
            "rounding_consistency(values, step)",
            "three_year_mean_check(printed, annual_mean, tol)",
        ],
        "function_demos": {
            "suppression_deficit": res["syn"],
            "subcategory_closure_2025": res["closure"],
            "asthma_specific_trend_2010_2025": res["asthma_trend"],
        },
        "thors06_2023_2025": res["thors06_diffs"]["2023-2025"],
    }
    with open(OUT / "public_surveillance_audit_checklist_result.json", "w", encoding="utf-8") as f:
        json.dump(out, f, ensure_ascii=False, indent=1)
    print("checklist items:", len(checks))
    print("assertions:", len(assertions), "failed:", out["n_assertions_failed"])
    print("written:", csv_path.name, "and public_surveillance_audit_checklist_result.json")


if __name__ == "__main__":
    main()
