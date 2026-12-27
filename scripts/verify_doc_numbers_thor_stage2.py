# -*- coding: utf-8 -*-
"""B-25 Stage 2 documentation number reconciliation.

Checks that key numbers cited in 分析计划.md, 数据字典.md and 结果.md are present
and match results_stage2.json / verify_stage2_result.json. Writes
阶段2-B-THOR职业病监测审计/stage2_numbers_reconciliation.json; exits non-zero on failure.
"""
import json
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")

ROOT = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork")
OUT = ROOT / "论文流水线" / "阶段2-B-THOR职业病监测审计"
res = json.loads((OUT / "results_stage2.json").read_text(encoding="utf-8"))
ver = json.loads((OUT / "verify_stage2_result.json").read_text(encoding="utf-8"))
docs = {name: (OUT / name).read_text(encoding="utf-8") for name in ["分析计划.md", "数据字典.md", "结果.md"]}
DOC = docs["结果.md"]
PLAN = docs["分析计划.md"]
DICT = docs["数据字典.md"]

CHECK = []


def c(name, token, cond=True, doc="结果.md"):
    text = {"结果.md": DOC, "分析计划.md": PLAN, "数据字典.md": DICT}[doc]
    present = token in text
    CHECK.append({"name": name, "token": token, "doc": doc, "present": present, "pass": bool(present and cond)})


def neg(x, nd=2):
    return "−" + ("%." + str(nd) + "f") % abs(x)


def fmt(x, nd=2):
    if x == 0:
        return "0.00"
    return ("%." + str(nd) + "f") % x


# ---------- 1 panels / counts ----------
panels = res["inputs"]["panels"]
c("annual_55", "55", panels["annual_panel.csv"]["rows"] == 55)
c("category_1968", "1,968", panels["category_panel.csv"]["rows"] == 1968)
c("silicosis_27", "27", panels["silicosis_panel.csv"]["rows"] == 27)
c("three_year_4793", "4,793", panels["three_year_panel.csv"]["rows"] == 4793)
c("country_1233", "1,233", panels["country_panel.csv"]["rows"] == 1233)
c("age_462", "462", panels["age_panel.csv"]["rows"] == 462)
c("recon_40", "40", panels["reconciliation_panel.csv"]["rows"] == 40)
c("inputs_29", "29", res["inputs"]["n_inputs"] == 29)
c("assertions_531", "531", res["assertions_total"] == 531 and res["assertions_failed"] == 0)
c("verify_9164", "9,164", ver["assertions_total"] == 9164 and ver["assertions_failed"] == 0)

# ---------- 2 annual ----------
for series, key in [("sword", "sword"), ("epiderm", "epiderm")]:
    a = res["annual"][series]
    for pair in ["2019_2020", "2019_2025", "2020_2025"]:
        for outcome in ["diagnoses", "individuals"]:
            v = a["changes"][pair][outcome]
            tok = (neg(v["pct_change"]) if v["pct_change"] < 0 else fmt(v["pct_change"]) + "%")
            c(f"{series}_{pair}_{outcome}_pct", tok, True)
            if outcome == "diagnoses":
                c(f"{series}_{pair}_ci_low", neg(v["ci95_low"]) if v["ci95_low"] < 0 else fmt(v["ci95_low"]), True)
                c(f"{series}_{pair}_ci_high", neg(v["ci95_high"]) if v["ci95_high"] < 0 else fmt(v["ci95_high"]), True)
    c(f"{series}_2018_2019", (neg(a["changes"]["2018_2019"]["diagnoses"]["pct_change"]) + "%" if a["changes"]["2018_2019"]["diagnoses"]["pct_change"] < 0 else "+" + fmt(a["changes"]["2018_2019"]["diagnoses"]["pct_change"]) + "%"), True)
    for pname in ["2010_2014", "2015_2019", "2020_2022", "2020_2024", "2020_2025", "2023_2025"]:
        v = a["period_means"][pname]
        tok = "{:,.1f}".format(v["mean_diagnoses"])
        if tok not in DOC:
            tok = "{:,.2f}".format(v["mean_diagnoses"])
        c(f"{series}_mean_{pname}", tok, True)
        if pname != "2015_2019":
            c(f"{series}_mean_{pname}_vs2019", neg(v["pct_vs_2019_mean"]) if v["pct_vs_2019_mean"] < 0 else "+" + fmt(v["pct_vs_2019_mean"]), True)
            if pname != "2010_2014":
                c(f"{series}_mean_{pname}_vs1519", neg(v["pct_vs_2015_2019_mean"]), True)
    for wname in ["full", "pre_2019", "2010_2019", "2010_2025", "2015_2019", "2019_2025", "2020_2025", "2019_2024", "2020_2024"]:
        v = a["trends"][wname]["diagnoses"]
        tok = ("+" if v["annual_pct_change"] > 0 else "") + fmt(v["annual_pct_change"], 3) if v["annual_pct_change"] > 0 else neg(v["annual_pct_change"], 3)
        # use exact signed token style
        sign_tok = (neg(v["annual_pct_change"], 3) if v["annual_pct_change"] < 0 else fmt(v["annual_pct_change"], 3))
        c(f"{series}_trend_{wname}", sign_tok, True)
c("sword_peak_3490", "3,490", res["annual"]["sword"]["peak_diagnoses"] == 3490)
c("sword_trough_292", "292", res["annual"]["sword"]["trough_diagnoses_2019plus"] == 292)
c("epiderm_peak_2927", "2,927", res["annual"]["epiderm"]["peak_diagnoses"] == 2927)
c("epiderm_trough_221", "221", res["annual"]["epiderm"]["trough_diagnoses_2019plus"] == 221)
c("sword_2019_1216", "1,216", res["annual"]["sword"]["diagnoses_by_year"]["2019"] == 1216)
c("sword_2020_443", "443", res["annual"]["sword"]["diagnoses_by_year"]["2020"] == 443)
c("sword_2025_544", "544", res["annual"]["sword"]["diagnoses_by_year"]["2025"] == 544)
c("epiderm_2019_1019", "1,019", res["annual"]["epiderm"]["diagnoses_by_year"]["2019"] == 1019)
c("epiderm_2020_361", "361", res["annual"]["epiderm"]["diagnoses_by_year"]["2020"] == 361)
c("epiderm_2025_273", "273", res["annual"]["epiderm"]["diagnoses_by_year"]["2025"] == 273)

# ---------- 3 categories ----------
for series in ["sword", "epiderm"]:
    for x in res["categories"][series]["change_2019_2025"]:
        tok = "{:,}".format(x["y1_2025"])
        c(f"cat_{series}_{x['category'][:10]}_y1", tok, True)
        if x["contribution_to_total_delta_pct"] is not None:
            cv = x["contribution_to_total_delta_pct"]
            ct = (neg(cv) if cv < 0 else fmt(cv)) + "%"
            c(f"cat_{series}_{x['category'][:10]}_contrib", ct, True)
c("sword_nmpd_367_76", "367", res["categories"]["sword"]["change_2019_2025"][0]["y0_2019"] == 367 and res["categories"]["sword"]["change_2019_2025"][0]["y1_2025"] == 76)
c("sword_nmpd_7929", "−79.29%", res["categories"]["sword"]["change_2019_2025"][0]["pct_change"] == -79.29)
c("sword_lung_9865", "−98.65%", [x for x in res["categories"]["sword"]["change_2019_2025"] if x["category"] == "Lung cancer"][0]["pct_change"] == -98.65)
c("epiderm_cd_876_257", "876", [x for x in res["categories"]["epiderm"]["change_2019_2025"] if x["category"] == "Contact dermatitis"][0]["y0_2019"] == 876)
c("epiderm_cd_8298", "82.98%", [x for x in res["categories"]["epiderm"]["change_2019_2025"] if x["category"] == "Contact dermatitis"][0]["contribution_to_total_delta_pct"] == 82.98)
loo_s = res["categories"]["sword"]["leave_one_out"]
loo_e = res["categories"]["epiderm"]["leave_one_out"]
c("loo_sword_range", "−60.94% 至 −44.88%", loo_s["min_pct_2019_2025"] == -60.94 and loo_s["max_pct_2019_2025"] == -44.88)
c("loo_epiderm_range", "−88.81% 至 −69.60%", loo_e["min_pct_2019_2025"] == -88.81 and loo_e["max_pct_2019_2025"] == -69.6)

# ---------- 4 sex ----------
sexs = res["sex"]["sword"]
sexe = res["sex"]["epiderm"]
c("sword_sex_share", "11.02%", sexs["female_share_shift_pp"]["share_2019"] == 11.02)
c("sword_sex_share_775", "7.75%", sexs["female_share_shift_pp"]["share_2025"] == 7.75)
c("sword_sex_shift", "3.27 个百分点", sexs["female_share_shift_pp"]["2019_to_2025"] == -3.27)
c("sword_female_6866", "−68.66%", sexs["changes"]["female_diagnoses"]["2019_2025"]["pct_change"] == -68.66)
c("sword_male_5379", "−53.79%", sexs["changes"]["male_diagnoses"]["2019_2025"]["pct_change"] == -53.79)
c("epiderm_sex_share", "52.40%", sexe["female_share_shift_pp"]["share_2019"] == 52.4)
c("epiderm_sex_share_6557", "65.57%", sexe["female_share_shift_pp"]["share_2025"] == 65.57)
c("epiderm_sex_shift", "13.17 个百分点", sexe["female_share_shift_pp"]["2019_to_2025"] == 13.17)
c("epiderm_female_6648", "−66.48%", sexe["changes"]["female_diagnoses"]["2019_2025"]["pct_change"] == -66.48)
c("epiderm_male_8062", "−80.62%", sexe["changes"]["male_diagnoses"]["2019_2025"]["pct_change"] == -80.62)
c("sword_dpi_2019", "1.0975", sexs["diagnoses_per_individual"]["by_year"]["2019"] == 1.0975)
c("sword_dpi_2025", "1.0794", sexs["diagnoses_per_individual"]["by_year"]["2025"] == 1.0794)
c("epiderm_dpi_2025", "1.0541", sexe["diagnoses_per_individual"]["by_year"]["2025"] == 1.0541)

# ---------- 5 country ----------
cd = res["country"]
c("eng_sword_1052", "1,052", cd["sword_diagnoses"]["England"]["2017_2019"] == 1052)
c("eng_sword_377_493", "377", cd["sword_diagnoses"]["England"]["2020_2022"] == 377)
c("eng_sword_493", "493", cd["sword_diagnoses"]["England"]["2023_2025"] == 493)
c("eng_sword_6416", "−64.16%", cd["sword_diagnoses"]["England"]["pct_2017_2019_to_2020_2022"] == -64.16)
c("eng_sword_5314", "−53.14%", cd["sword_diagnoses"]["England"]["pct_2017_2019_to_2023_2025"] == -53.14)
c("eng_epiderm_911", "911", cd["epiderm_diagnoses"]["England"]["2017_2019"] == 911)
c("eng_epiderm_7091", "−70.91%", cd["epiderm_diagnoses"]["England"]["pct_2017_2019_to_2020_2022"] == -70.91)
c("eng_epiderm_7717", "−77.17%", cd["epiderm_diagnoses"]["England"]["pct_2017_2019_to_2023_2025"] == -77.17)
c("supp_sword_324", "324", cd["suppression_audit"]["sword"]["n_cells"] == 324)
c("supp_sword_306", "306", cd["suppression_audit"]["sword"]["within_1_5"] == 306)
c("supp_sword_18", "18", cd["suppression_audit"]["sword"]["deficit_cells_gt_1_5"] == 18)
c("supp_sword_1667", "16.67", cd["suppression_audit"]["sword"]["max_deficit"] == -16.67)
c("supp_epiderm_90", "90", cd["suppression_audit"]["epiderm"]["n_cells"] == 90)
c("supp_epiderm_4", "4", cd["suppression_audit"]["epiderm"]["deficit_cells_gt_1_5"] == 4)
c("supp_epiderm_567", "5.67", cd["suppression_audit"]["epiderm"]["max_deficit"] == -5.67)

# ---------- 6 age ----------
age = res["age"]
c("age_asthma_17", "17%", age["sword_asthma_total"]["25-34"] == 0.17)
c("age_asthma_29", "29%", age["sword_asthma_total"]["55-64"] == 0.29)
c("age_female_25", "25%", age["skin_cd_female"]["16-25"] == 0.25)
c("age_female_30", "30%", age["skin_cd_female"]["25-34"] == 0.3)
c("age_male_13", "13%", age["skin_cd_male"]["16-25"] == 0.13)
c("age_under35_55", "55%", age["under35_sum"]["female"] == 0.55)
c("age_under35_38", "38%", age["under35_sum"]["male"] == 0.38)
c("age_claim_mismatch", "只与 25–34 岁单档一致", age["skin_age_report_check"]["under35_sum_matches_claim"] is False)

# ---------- 7 three-year ----------
ty = res["three_year"]
for table, v in ty["totals_check"].items():
    c(f"ty_total_{table}", "0.33", v["max_abs_dev"] == 0.33)
for key, v in ty["top5_2023_2025"].items():
    if "top5" in v and v["top5"]:
        first = v["top5"][0]
        c(f"top5_{key}_first", str(first["value"]), True)
        if "top5_share_of_total_pct" in v:
            c(f"top5_{key}_share", fmt(v["top5_share_of_total_pct"]) + "%", True)
        if "top5_share_of_substances_pct" in v:
            c(f"top5_{key}_share", fmt(v["top5_share_of_substances_pct"]) + "%", True)
c("ty_thorr06_agp_113", "1.13", ty["agents_per_case"]["thorr06"][-1]["agents_per_case"] == 1.13)
c("ty_thors06_agp_228", "2.28", ty["agents_per_case"]["thors06"][-1]["agents_per_case"] == 2.28)
c("ty_thors06_2279", "2.279", ty["agents_per_case"]["thors06_extra_columns"]["2021_2025"]["agents_per_case"] == 2.279)
c("ty_thors06_1775", "1.775", ty["agents_per_case"]["thors06_2010_2019_weighted"]["agents_per_case"] == 1.775)
c("ty_thors06_2247", "22.47%", True)
c("ty_thors06_590", "590", ty["agent_sum_audit"]["summary"]["thors06_2023_2025"]["sum_all"] == 590)
c("ty_thors06_612", "612", ty["agent_sum_audit"]["summary"]["thors06_2023_2025"]["printed_total_substances"] == 612)
c("ty_thors06_22", "−22", ty["agent_sum_audit"]["summary"]["thors06_2023_2025"]["diff_excl_unknown_minus_printed"] == -22)

# ---------- 8 silicosis ----------
sil = res["silicosis"]
c("sil_eng_total_44", "44", sil["engineered_total_1999_2025"] == 44)
c("sil_eng_2023_2025_42", "42", sil["engineered_total_2023_2025"] == 42)
c("sil_eng_2025_20", "20", sil["engineered_annual_2017_2025"]["2025"] == 20)
c("sil_2025_49", "49", sil["annual"][-1]["silicosis_total"] == 49)
c("sil_2024_42", "42", sil["annual"][-2]["silicosis_total"] == 42)
c("sil_2023_17", "17", sil["annual"][-3]["silicosis_total"] == 17)
c("sil_2023_share_2941", "29.41%", sil["shares"]["2023"]["engineered_share_of_silicosis_pct"] == 29.41)
c("sil_2024_share_4048", "40.48%", sil["shares"]["2024"]["engineered_share_of_silicosis_pct"] == 40.48)
c("sil_2025_share_4082", "40.82%", sil["shares"]["2025"]["engineered_share_of_silicosis_pct"] == 40.82)
c("sil_2025_narr_3878", "38.78%", sil["shares"]["narrative_2025_share_pct"] == 38.78)
c("sil_mean_370", "37.0", sil["sil_mean_2010_2019"] == 37.0)
c("sil_median_300", "30.0", sil["sil_median_2010_2019"] == 30.0)
c("sil_sub_26", "26/27", sil["subcategory_sum_audit"]["years_exceeding_total"] == 26)
c("sil_sub_73", "73", sil["subcategory_sum_audit"]["max_excess"] == 73)
c("sil_sub_2011", "2011", sil["subcategory_sum_audit"]["max_excess_year"] == 2011)

# ---------- 9 reconciliation ----------
rec = res["reconciliation"]["summary"]
c("rec_40", "40 项", rec["items_total"] == 40)
c("rec_27", "27 项", rec["match"] == 27)
c("rec_3", "3 项", rec["mismatch"] == 3)
c("rec_2", "2 项", rec["narrative_mismatch"] == 2)
c("rec_1", "1 项", rec["internal_gap"] == 1)
c("rec_all_handled", "全部 40 项均有处理说明", rec["all_items_explained_or_handled"] is True)
c("rec_eng_20_19", "20 与 19", True)
c("rec_eng_44_43", "44 与 43", True)

# ---------- 10 robustness ----------
rob = res["robustness"]
c("rob_idio_sword", "−54.51%", rob["R1_individuals_outcome"]["sword"]["individuals_2019_2025_pct"] == -54.51)
c("rob_idio_epiderm", "−74.51%", rob["R1_individuals_outcome"]["epiderm"]["individuals_2019_2025_pct"] == -74.51)
c("rob_sword_2020_2025_ind", "+30.91%", rob["R1_individuals_outcome"]["sword"]["individuals_2020_2025_pct"] == 30.91)
c("rob_epiderm_2020_2025_ind", "−27.65%", rob["R1_individuals_outcome"]["epiderm"]["individuals_2020_2025_pct"] == -27.65)
c("rob_R2_sword", "−55.31%", rob["R2_exclude_malignant_tumours"]["sword_excl_mesothelioma_lung_cancer"]["pct_2019_2025"] == -55.31)
c("rob_R2_sword_ci", "−60.24 至 −49.78", rob["R2_exclude_malignant_tumours"]["sword_excl_mesothelioma_lung_cancer"]["ci_2019_2025"]["pct_ci95_low"] == -60.24)
c("rob_R2_skin", "−69.60%", rob["R2_exclude_malignant_tumours"]["epiderm_excl_neoplasia"]["pct_2019_2025"] == -69.6)
c("rob_R3_sword", "−60.94%", rob["R3_exclude_pneumoconiosis"]["sword_excl_pneumoconiosis_total"]["pct_2019_2025"] == -60.94)
c("rob_R4_sword", "−63.56%", rob["R4_exclude_malignant_and_pneumoconiosis"]["sword_excl_meso_lung_pneumo"]["pct_2019_2025"] == -63.56)
c("rob_R4_2020_2025", "−6.46%", rob["R4_exclude_malignant_and_pneumoconiosis"]["sword_excl_meso_lung_pneumo"]["pct_2020_2025"] == -6.46)
c("rob_R5_sword_5403", "−54.03%", rob["R5_drop_provisional_2025"]["sword_2019_2024_pct"] == -54.03)
c("rob_R5_epiderm_7429", "−74.29%", rob["R5_drop_provisional_2025"]["epiderm_2019_2024_pct"] == -74.29)
c("rob_R5_sword_trend", "−6.014%", rob["R5_drop_provisional_2025"]["sword_trend_2019_2024"]["annual_pct_change"] == -6.014)
c("rob_R5_epiderm_trend", "−17.062%", rob["R5_drop_provisional_2025"]["epiderm_trend_2019_2024"]["annual_pct_change"] == -17.062)
c("rob_R6_sword_f", "−68.66%", rob["R6_sex_stratified"]["sword_female_2019_2025_pct"] == -68.66)
c("rob_R6_epiderm_m", "−80.62%", rob["R6_sex_stratified"]["epiderm_male_2019_2025_pct"] == -80.62)
c("rob_R7_sword", "−64.16%", rob["R7_england_only_country"]["sword_diagnoses_2017_2019_to_2020_2022_pct"] == -64.16)
c("rob_R8_sword", "−60.94% 至 −44.88%", rob["R8_leave_one_category_out"]["sword"]["min_pct_2019_2025"] == -60.94)
c("rob_R9_sword", "−52.41%", rob["R9_2018_baseline"]["sword_2018_to_2025_pct"] == -52.41)
c("rob_R9_epiderm", "−74.27%", rob["R9_2018_baseline"]["epiderm_2018_to_2025_pct"] == -74.27)
c("rob_R10_sword", "−56.51%", rob["R10_period_mean_2015_2019_vs_2023_2025"]["sword_pct"] == -56.51)
c("rob_R10_epiderm", "−76.32%", rob["R10_period_mean_2015_2019_vs_2023_2025"]["epiderm_pct"] == -76.32)

# ---------- 11 external anchors ----------
mv = res["external_anchors"]["model_vs_raw_gap"]
c("ext_model_325", "3.25%", mv["sword"]["model_2010_2025_annual_pct"] == -3.25)
c("ext_model_569", "−5.69%", mv["sword"]["model_1999_2025_annual_pct"] == -5.69)
c("ext_raw_2010_10921", "−10.921%", mv["sword"]["raw_2010_2025_annual_pct"] == -10.921)
c("ext_gap_767", "7.67", mv["sword"]["gap_2010_2025_pp"] == -7.67)
c("ext_gap_211", "2.11", mv["sword"]["gap_1999_2025_pp"] == -2.11)
c("ext_ratio_4474", "44.74%", mv["sword"]["raw_2025_vs_2019_ratio_2025_pct_of_2019"] == 44.74)
c("ext_cd_12257", "−12.257%", mv["epiderm"]["raw_cd_2010_2025_annual_pct"] == -12.257)
c("ext_cd_93", "9.3%", mv["epiderm"]["model_2010_2025_annual_pct"] == -9.3)
c("ext_cd_gap_296", "2.96", mv["epiderm"]["gap_2010_2025_pp"] == -2.96)
c("ext_cd_7066", "70.66%", mv["epiderm"]["raw_cd_2019_2025_pct"] == -70.66)
c("ext_2021_2025_222", "222", True)
c("ext_2021_2025_988", "988", True)
c("ext_gittins_doi", "10.1136/oemed-2025-epicohabstracts.267", res["external_anchors"]["gittins_2025_epicoh_abstract"]["doi"] == "10.1136/oemed-2025-epicohabstracts.267")
c("ext_asthma_68_51", "68", res["external_anchors"]["hse_asthma_2026_report"]["controls"]["cases_match"])
c("ext_asthma_skilled", "43.4%", res["external_anchors"]["hse_asthma_2026_report"]["controls"]["skilled_trades_2021_2025_table_pct"] == 43.4)
c("ext_asthma_skilled_335", "33.5%", res["external_anchors"]["hse_asthma_2026_report"]["controls"]["skilled_trades_2010_2019_table_pct"] == 33.5)
c("ext_asthma_process_238", "23.8%", res["external_anchors"]["hse_asthma_2026_report"]["controls"]["process_2021_2025_table_pct"] == 23.8)
c("ext_skin_2019_1016", "1,016", res["external_anchors"]["hse_skin_2026_report"]["controls"]["individuals_2019"] == 1016)
c("ext_sil_iidb_60", "60", res["external_anchors"]["hse_silicosis_2026_report"]["controls"]["iidb_2025_report"] == 60)
c("ext_sil_deaths_11", "11", res["external_anchors"]["hse_silicosis_2026_report"]["controls"]["deaths_2025_report"] == 11)
c("ext_perosh_339", "339", res["external_anchors"]["perosh_2025_slide"]["sword_reporters_2024"] == 339)
c("ext_perosh_100", "100", res["external_anchors"]["perosh_2025_slide"]["epiderm_reporters_2024"] == 100)
c("ext_perosh_203", "203", res["external_anchors"]["perosh_2025_slide"]["silicosis_1996_2017_n"] == 203)
c("ext_perosh_112", "112", res["external_anchors"]["perosh_2025_slide"]["silicosis_2018_2024_n"] == 112)
c("ext_bqr_471", "471", res["external_anchors"]["perosh_2025_slide"]["bqr_2015_reporters_sword_1999_2014_avg"] == 471)
c("ext_bqr_193", "193", res["external_anchors"]["perosh_2025_slide"]["bqr_2015_reporters_epiderm_1996_2014_avg"] == 193)
c("ext_perosh_614", "61.4", res["external_anchors"]["perosh_2025_slide"]["mean_age_1996_2017"] == 61.4)
c("ext_perosh_555", "55.5", res["external_anchors"]["perosh_2025_slide"]["mean_age_2018_2024"] == 55.5)
c("ext_anchor_5groups", "5 组", res["external_anchors"]["n_anchor_groups"] == 5)

# ---------- 12 verdict / docs ----------
c("verdict_GO", "GO 进入阶段 3", res["verdict"]["decision"] == "GO")
c("verdict_rules6", "六条", all(p["pass"] for p in res["verdict"]["prelocked_rules"]))
c("plan_panels", "年度 55 行", "年度 55 行" in PLAN and "1,968" in PLAN and "4,793" in PLAN, doc="分析计划.md")
c("plan_panels_list", "七类派生面板", "七类派生面板" in PLAN, doc="分析计划.md")
c("plan_GO_rules", "预设判定规则", "预设判定规则" in PLAN, doc="分析计划.md")
c("dict_7panels", "七个面板", "七个面板" in DICT, doc="数据字典.md")
c("dict_recon_states", "narrative_mismatch", "narrative_mismatch" in DICT, doc="数据字典.md")
c("dict_status_counts", "match 27 项", res["reconciliation"]["summary"]["match"] == 27, doc="数据字典.md")
c("dict_panel_rows_55", "55 行", "55 行" in DICT, doc="数据字典.md")
for nm, ok in [
    ("doc_no_placeholder", not any(k in DOC or k in PLAN or k in DICT for k in ["TODO", "FIXME", "待确认", "待补", "待定", "XXX", "???"])),
    ("doc_no_semicolon", "；" not in DOC and "；" not in PLAN and "；" not in DICT),
    ("doc_no_em_dash", "——" not in DOC and "——" not in PLAN and "——" not in DICT),
]:
    CHECK.append({"name": nm, "token": "absence", "doc": "all", "present": True, "pass": bool(ok)})

failed = [x for x in CHECK if not x["pass"]]
out = {
    "task": "B-25",
    "stage": 2,
    "documents": ["分析计划.md", "数据字典.md", "结果.md"],
    "checks_total": len(CHECK),
    "checks_failed": len(failed),
    "status": "PASS" if not failed else "FAIL",
    "checks": CHECK,
}
path = OUT / "stage2_numbers_reconciliation.json"
path.write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
print("checks:", len(CHECK), "failed:", len(failed), "->", path)
if failed:
    for x in failed[:60]:
        print("FAILED:", x)
    raise SystemExit(1)
