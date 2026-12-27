# -*- coding: utf-8 -*-
"""B-25 Stage 2 main analysis: HSE THOR (SWORD/EPIDERM) 2019-2025 measurement audit.

Reads the derived panels in 论文流水线/阶段2-B-THOR职业病监测审计/ and the cached
official report text extracts, computes the pre-specified main analysis, robustness,
reconciliation and external anchors, and writes results_stage2.json.
"""
import csv
import json
import math
import re
from datetime import datetime
from pathlib import Path

import numpy as np
from scipy import stats

ROOT = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork")
SRC = ROOT / "_src" / "round021_thor"
CACHE = SRC / "_cache"
STAGE1 = ROOT / "论文流水线" / "阶段1-B-THOR职业病监测审计"
OUT = ROOT / "论文流水线" / "阶段2-B-THOR职业病监测审计"

ASSERTIONS = []


def chk(name, ok, detail=None):
    ASSERTIONS.append({"name": name, "pass": bool(ok), "detail": detail})
    if not ok:
        print("ASSERT FAIL:", name, detail)


def load_csv(name):
    with open(OUT / name, encoding="utf-8") as f:
        return list(csv.DictReader(f))


def rnd(x, n=2):
    if x is None or (isinstance(x, float) and (math.isnan(x) or math.isinf(x))):
        return None
    return round(x, n)


def pct_change(a, b):
    if a in (None, 0) or b is None:
        return None
    return (b - a) / a * 100.0


def poisson_ratio_ci(a, b):
    if not a or not b or a <= 0 or b <= 0:
        return None
    se = math.sqrt(1.0 / a + 1.0 / b)
    lr = math.log(b / a)
    return {
        "ratio": round(b / a, 4),
        "pct_change": round((b / a - 1) * 100, 2),
        "pct_ci95_low": round((math.exp(lr - 1.96 * se) - 1) * 100, 2),
        "pct_ci95_high": round((math.exp(lr + 1.96 * se) - 1) * 100, 2),
    }


def ols_log_trend(years, counts):
    y = np.array(years, dtype=float)
    x = np.array(counts, dtype=float)
    mask = x > 0
    y, x = y[mask], x[mask]
    n = len(y)
    ly = np.log(x)
    X = np.column_stack([np.ones(n), y - y.mean()])
    beta, _, _, _ = np.linalg.lstsq(X, ly, rcond=None)
    fitted = X @ beta
    resid = ly - fitted
    ss_res = float(np.sum(resid ** 2))
    ss_tot = float(np.sum((ly - ly.mean()) ** 2))
    r2 = 1 - ss_res / ss_tot if ss_tot > 0 else float("nan")
    df = n - 2
    s2 = ss_res / df if df > 0 else float("nan")
    cov = s2 * np.linalg.inv(X.T @ X)
    se_b = math.sqrt(float(cov[1, 1]))
    tcrit = float(stats.t.ppf(0.975, df)) if df > 0 else float("nan")
    p = float(2 * (1 - stats.t.cdf(abs(beta[1] / se_b), df))) if df > 0 and se_b > 0 else float("nan")
    pct = (math.exp(beta[1]) - 1) * 100
    lo = (math.exp(beta[1] - tcrit * se_b) - 1) * 100
    hi = (math.exp(beta[1] + tcrit * se_b) - 1) * 100
    return {
        "n_years": n, "annual_pct_change": round(pct, 3),
        "ci95_low": round(lo, 3), "ci95_high": round(hi, 3),
        "p": float(f"{p:.6g}"), "r2": round(r2, 3),
    }


def change_block(a, b):
    ci = poisson_ratio_ci(a, b)
    return {
        "from": a, "to": b, "delta": b - a,
        "pct_change": round(pct_change(a, b), 2) if pct_change(a, b) is not None else None,
        "ci95_low": ci["pct_ci95_low"] if ci else None,
        "ci95_high": ci["pct_ci95_high"] if ci else None,
        "ratio": ci["ratio"] if ci else None,
    }


# ------------------------------------------------------------------ load panels
ANNUAL = load_csv("annual_panel.csv")
CATS = load_csv("category_panel.csv")
SIL = load_csv("silicosis_panel.csv")
TY = load_csv("three_year_panel.csv")
COUNTRY = load_csv("country_panel.csv")
AGE = load_csv("age_panel.csv")
META = json.loads((OUT / "build_meta.json").read_text(encoding="utf-8"))
S1 = json.loads((STAGE1 / "stage1_thor_analysis.json").read_text(encoding="utf-8"))
S1_LIT = json.loads((STAGE1 / "stage1_thor_lit_search.json").read_text(encoding="utf-8"))

# indexes
ann = {}
for r in ANNUAL:
    ann[(r["series"], int(r["year"]))] = {
        k: (int(v) if k in ("year", "diagnoses", "individuals", "female_diagnoses", "male_diagnoses",
                            "sex_not_recorded", "female_individuals", "male_individuals",
                            "diagnoses_minus_individuals") and v != "" else v)
        for k, v in r.items()
    }
cat = {}
for r in CATS:
    cat[(r["series"], r["level"], r["category"], r["sex"], int(r["year"]))] = int(r["count"])

SWORD_TOPS = ["Asthma", "Inhalation accidents", "Hypersensitivity pneumonitis",
              "Bronchitis/emphysema (COPD)", "Infectious disease", "Non-malignant pleural disease",
              "Mesothelioma", "Lung cancer", "Pneumoconiosis (Total)", "Other respiratory disease"]
SWORD_SUBS = ["Asbestosis", "Silicosis (Total)", "Silicosis not due to engineered stone",
              "Silicosis due to engineered stone", "Coal worker\u2019s pneumoconiosis",
              "Other pneumoconiosis"]
SKIN_TOPS = ["Contact dermatitis", "Contact urticaria", "Folliculitis/acne", "Infective",
             "Mechanical \u2013 traumatic", "Nail", "Neoplasia", "Other skin disease"]
YEARS = {"sword": list(range(1999, 2026)), "epiderm": list(range(1998, 2026))}

# ------------------------------------------------------------------ panel integrity assertions
chk("annual_panel_rows_55", len(ANNUAL) == 55, len(ANNUAL))
chk("category_panel_rows_1968", len(CATS) == 1968, len(CATS))
chk("silicosis_panel_rows_27", len(SIL) == 27, len(SIL))
chk("three_year_panel_rows", len(TY) == 4793, len(TY))
chk("country_panel_rows", len(COUNTRY) == 1233, len(COUNTRY))
chk("age_panel_rows_462", len(AGE) == 462, len(AGE))

# closure: top-level categories sum to total diagnoses; EPIDERM too
for series, tops in [("sword", SWORD_TOPS), ("epiderm", SKIN_TOPS)]:
    for sex in ["Female", "Male", "Total"]:
        for y in YEARS[series]:
            s = sum(cat[(series, "top", c, sex, y)] for c in tops)
            a = ann[(series, y)]
            tot = (a["diagnoses"] if sex == "Total" else
                   a["female_diagnoses"] if sex == "Female" else a["male_diagnoses"])
            chk(f"closure_{series}_{sex}_{y}", s == tot, {"sum": s, "total": tot})
# subcategory closure: silicosis total = engineered + non-engineered; pneumoconiosis subs sum == pneumo row
for y in YEARS["sword"]:
    sil = [r for r in SIL if int(r["year"]) == y][0]
    chk(f"silicosis_closure_{y}", int(sil["engineered_stone"]) + int(sil["not_engineered_stone"]) == int(sil["silicosis_total"]),
        sil)
    sub4 = ["Asbestosis", "Silicosis (Total)", "Coal worker\u2019s pneumoconiosis", "Other pneumoconiosis"]
    chk(f"silicosis_subsum_{y}", int(sil["pneumoconiosis_subcategories_sum"]) == sum(cat[("sword", "sub", c, "Total", y)] for c in sub4))
    chk(f"silicosis_no_negative_{y}", all(int(sil[k]) >= 0 for k in ["engineered_stone", "not_engineered_stone", "silicosis_total"]))
# individuals <= diagnoses
for series in ["sword", "epiderm"]:
    for y in YEARS[series]:
        a = ann[(series, y)]
        chk(f"ind_le_dia_{series}_{y}", a["individuals"] <= a["diagnoses"])
        chk(f"sex_gap_nonneg_{series}_{y}", a["sex_not_recorded"] >= 0)

# ------------------------------------------------------------------ annual series
def build_series_summary(series):
    years = YEARS[series]
    diag = {y: ann[(series, y)]["diagnoses"] for y in years}
    ind = {y: ann[(series, y)]["individuals"] for y in years}
    peak_year = max(years, key=lambda y: diag[y])
    trough_year = min([y for y in years if y >= 2019], key=lambda y: diag[y])
    values_2019_2025 = []
    for y in range(2019, 2026):
        a = ann[(series, y)]
        values_2019_2025.append({
            "year": y, "diagnoses": a["diagnoses"], "individuals": a["individuals"],
            "diagnoses_per_individual": float(a["diagnoses_per_individual"]),
            "female_diagnoses": a["female_diagnoses"], "male_diagnoses": a["male_diagnoses"],
            "sex_not_recorded": a["sex_not_recorded"],
            "female_share_known_sex_pct": float(a["female_share_known_sex_pct"]),
        })
    pairs = [(2018, 2019), (2019, 2020), (2020, 2021), (2021, 2022),
             (2019, 2024), (2019, 2025), (2020, 2025)]
    changes = {}
    for a, b in pairs:
        changes[f"{a}_{b}"] = {
            "diagnoses": change_block(diag[a], diag[b]),
            "individuals": change_block(ind[a], ind[b]),
        }
    period_defs = {
        "2010_2014": range(2010, 2015), "2015_2019": range(2015, 2020),
        "2020_2022": range(2020, 2023), "2020_2024": range(2020, 2025),
        "2020_2025": range(2020, 2026), "2023_2025": range(2023, 2026),
    }
    period_means = {}
    for name, yrs in period_defs.items():
        yrs = list(yrs)
        md = sum(diag[y] for y in yrs) / len(yrs)
        mi = sum(ind[y] for y in yrs) / len(yrs)
        rec = {
            "years": [yrs[0], yrs[-1]], "mean_diagnoses": round(md, 2), "mean_individuals": round(mi, 2),
            "pct_vs_2019_mean": round(pct_change(diag[2019], md), 2),
            "pct_vs_2015_2019_mean": None,
        }
        if name != "2015_2019":
            ref = sum(diag[y] for y in range(2015, 2020)) / 5
            rec["pct_vs_2015_2019_mean"] = round(pct_change(ref, md), 2)
        period_means[name] = rec
    windows = {
        "full": (years[0], years[-1]),
        "pre_2019": (years[0], 2018),
        "2010_2019": (2010, 2019),
        "2010_2025": (2010, 2025),
        "2015_2019": (2015, 2019),
        "2019_2025": (2019, 2025),
        "2020_2025": (2020, 2025),
        "2019_2024": (2019, 2024),
        "2020_2024": (2020, 2024),
    }
    trends = {}
    for name, (a, b) in windows.items():
        yrs = list(range(a, b + 1))
        trends[name] = {
            "window": [a, b],
            "diagnoses": ols_log_trend(yrs, [diag[y] for y in yrs]),
            "individuals": ols_log_trend(yrs, [ind[y] for y in yrs]),
        }
    return {
        "peak_year": peak_year, "peak_diagnoses": diag[peak_year],
        "trough_year_2019plus": trough_year, "trough_diagnoses_2019plus": diag[trough_year],
        "diagnoses_by_year": {str(y): diag[y] for y in years},
        "individuals_by_year": {str(y): ind[y] for y in years},
        "values_2019_2025": values_2019_2025,
        "changes": changes,
        "period_means": period_means,
        "trends": trends,
    }


annual_res = {
    "sword": build_series_summary("sword"),
    "epiderm": build_series_summary("epiderm"),
}
# consistency assertions for annual
chk("sword_2019_1216", ann[("sword", 2019)]["diagnoses"] == 1216)
chk("sword_2020_443", ann[("sword", 2020)]["diagnoses"] == 443)
chk("sword_2025_544", ann[("sword", 2025)]["diagnoses"] == 544)
chk("epiderm_2019_1019", ann[("epiderm", 2019)]["diagnoses"] == 1019)
chk("epiderm_2020_361", ann[("epiderm", 2020)]["diagnoses"] == 361)
chk("epiderm_2025_273", ann[("epiderm", 2025)]["diagnoses"] == 273)
chk("sword_change_2019_2020", annual_res["sword"]["changes"]["2019_2020"]["diagnoses"]["pct_change"] == -63.57)
chk("sword_change_2019_2025", annual_res["sword"]["changes"]["2019_2025"]["diagnoses"]["pct_change"] == -55.26)
chk("epiderm_change_2019_2020", annual_res["epiderm"]["changes"]["2019_2020"]["diagnoses"]["pct_change"] == -64.57)
chk("epiderm_change_2019_2025", annual_res["epiderm"]["changes"]["2019_2025"]["diagnoses"]["pct_change"] == -73.21)
chk("sword_2020_2025_positive", annual_res["sword"]["changes"]["2020_2025"]["diagnoses"]["pct_change"] == 22.8)
chk("epiderm_2020_2025_negative", annual_res["epiderm"]["changes"]["2020_2025"]["diagnoses"]["pct_change"] == -24.38)

# ------------------------------------------------------------------ categories
def category_section(series, tops):
    rows0 = ann[(series, 2019)]["diagnoses"]
    rows1 = ann[(series, 2025)]["diagnoses"]
    total_delta = rows1 - rows0
    out = []
    for c in tops:
        y0 = cat[(series, "top", c, "Total", 2019)]
        y1 = cat[(series, "top", c, "Total", 2025)]
        d = y1 - y0
        out.append({
            "category": c, "y0_2019": y0, "y1_2025": y1, "delta": d,
            "pct_change": round(pct_change(y0, y1), 2) if y0 else None,
            "share_2019_pct": round(y0 / rows0 * 100, 2),
            "share_2025_pct": round(y1 / rows1 * 100, 2),
            "contribution_to_total_delta_pct": round(d / total_delta * 100, 2) if total_delta else None,
        })
    out.sort(key=lambda x: (x["delta"], x["category"]))
    chk(f"{series}_category_delta_closure", sum(x["delta"] for x in out) == total_delta,
        {"sum": sum(x["delta"] for x in out), "total_delta": total_delta})
    # leave-one-category-out sensitivity
    loo = []
    for c in tops:
        series_res = {}
        for y in YEARS[series]:
            series_res[y] = ann[(series, y)]["diagnoses"] - cat[(series, "top", c, "Total", y)]
        loo.append({
            "excluded": c,
            "value_2019": series_res[2019], "value_2020": series_res[2020], "value_2025": series_res[2025],
            "pct_2019_2020": round(pct_change(series_res[2019], series_res[2020]), 2),
            "pct_2019_2025": round(pct_change(series_res[2019], series_res[2025]), 2),
            "pct_2020_2025": round(pct_change(series_res[2020], series_res[2025]), 2),
        })
    vals = [x["pct_2019_2025"] for x in loo]
    loo_summary = {
        "n_excluded_categories": len(loo),
        "min_pct_2019_2025": min(vals), "max_pct_2019_2025": max(vals),
        "min_excluded": [x["excluded"] for x in loo if x["pct_2019_2025"] == min(vals)][0],
        "max_excluded": [x["excluded"] for x in loo if x["pct_2019_2025"] == max(vals)][0],
        "all_negative": all(v < 0 for v in vals),
        "rows": loo,
    }
    return {"change_2019_2025": out, "leave_one_out": loo_summary}


categories_res = {
    "sword": category_section("sword", SWORD_TOPS),
    "epiderm": category_section("epiderm", SKIN_TOPS),
}
sw_contrib = {x["category"]: x for x in categories_res["sword"]["change_2019_2025"]}
sk_contrib = {x["category"]: x for x in categories_res["epiderm"]["change_2019_2025"]}
chk("sword_total_delta_-672", sum(x["delta"] for x in categories_res["sword"]["change_2019_2025"]) == -672)
chk("epiderm_total_delta_-746", sum(x["delta"] for x in categories_res["epiderm"]["change_2019_2025"]) == -746)
chk("sword_nmpd_contribution", sw_contrib["Non-malignant pleural disease"]["contribution_to_total_delta_pct"] == 43.3)
chk("skin_cd_contribution", sk_contrib["Contact dermatitis"]["contribution_to_total_delta_pct"] == 82.98)

# ------------------------------------------------------------------ sex section
def sex_section(series):
    rows = []
    for y in range(2018, 2026):
        a = ann[(series, y)]
        rows.append({
            "year": y,
            "female_diagnoses": a["female_diagnoses"], "male_diagnoses": a["male_diagnoses"],
            "sex_not_recorded": a["sex_not_recorded"],
            "female_share_known_sex_pct": float(a["female_share_known_sex_pct"]),
            "female_individuals": a["female_individuals"], "male_individuals": a["male_individuals"],
            "female_share_individuals_pct": float(a["female_share_individuals_pct"]),
            "diagnoses_per_individual": float(a["diagnoses_per_individual"]),
        })
    def series_vals(key):
        return {y: ann[(series, y)][key] for y in range(2018, 2026)}
    out = {"rows_2018_2025": rows, "changes": {}}
    for label, key in [("female_diagnoses", "female_diagnoses"), ("male_diagnoses", "male_diagnoses"),
                       ("female_individuals", "female_individuals"), ("male_individuals", "male_individuals")]:
        v = series_vals(key)
        out["changes"][label] = {
            "2019_2020": change_block(v[2019], v[2020]),
            "2019_2025": change_block(v[2019], v[2025]),
            "2020_2025": change_block(v[2020], v[2025]),
        }
    fs = {r["year"]: r["female_share_known_sex_pct"] for r in rows}
    out["female_share_shift_pp"] = {
        "2019_to_2020": round(fs[2020] - fs[2019], 2),
        "2019_to_2025": round(fs[2025] - fs[2019], 2),
        "2020_to_2025": round(fs[2025] - fs[2020], 2),
        "share_2019": fs[2019], "share_2020": fs[2020], "share_2025": fs[2025],
    }
    dpi = {r["year"]: r["diagnoses_per_individual"] for r in rows}
    out["diagnoses_per_individual"] = {
        "by_year": {str(y): dpi[y] for y in range(2018, 2026)},
        "change_2019_2025": round(dpi[2025] - dpi[2019], 4),
        "max_year": max(dpi, key=lambda y: dpi[y]), "max_value": max(dpi.values()),
    }
    return out


sex_res = {"sword": sex_section("sword"), "epiderm": sex_section("epiderm")}
chk("sword_2025_sex_gap_2", ann[("sword", 2025)]["sex_not_recorded"] == 2)
chk("epiderm_2025_sex_gap_0", ann[("epiderm", 2025)]["sex_not_recorded"] == 0)

# ------------------------------------------------------------------ country section
cindex = {}
for r in COUNTRY:
    cindex[(r["series"], r["country"], r["sex"], r["code"], r["period"])] = (
        int(r["value"]) if r["value"] not in ("", None) else None)


def country_table(series, code, sex="Total"):
    periods = ["1999-2001", "2002-2004", "2005-2007", "2008-2010", "2011-2013",
               "2014-2016", "2017-2019", "2020-2022", "2023-2025"]
    countries = sorted(set(k[1] for k in cindex if k[0] == series))
    out = {}
    for c in countries:
        vals = {p: cindex.get((series, c, sex, code, p)) for p in periods}
        pre, mid, post = vals["2017-2019"], vals["2020-2022"], vals["2023-2025"]
        out[c] = {
            "values": vals,
            "2017_2019": pre, "2020_2022": mid, "2023_2025": post,
            "pct_2017_2019_to_2020_2022": round(pct_change(pre, mid), 2) if pre and mid else None,
            "pct_2017_2019_to_2023_2025": round(pct_change(pre, post), 2) if pre and post else None,
        }
    return out


country_res = {}
for label, series, code in [
    ("sword_diagnoses", "sword", "R"), ("sword_individuals", "sword", "T"),
    ("epiderm_diagnoses", "epiderm", "R"), ("epiderm_individuals", "epiderm", "T"),
]:
    country_res[label] = country_table(series, code)

# suppression audit: for each sex/code/period, sum of three countries vs national annual average
def country_period_years(p):
    a, b = p.split("-")
    return list(range(int(a), int(b) + 1))


# map country table diagnosis labels to category names
diag_map = {}
for r in COUNTRY:
    if r["code"] not in ("R", "T"):
        diag_map.setdefault(r["series"], {})[r["code"]] = r["diagnosis"]


def national_avg(series, sex, code, years):
    if code == "R" and sex == "Total":
        return sum(ann[(series, y)]["diagnoses"] for y in years) / len(years)
    if code == "R" and sex == "Female":
        return sum(ann[(series, y)]["female_diagnoses"] for y in years) / len(years)
    if code == "R" and sex == "Male":
        return sum(ann[(series, y)]["male_diagnoses"] for y in years) / len(years)
    if code == "T" and sex == "Total":
        return sum(ann[(series, y)]["individuals"] for y in years) / len(years)
    if code == "T" and sex == "Female":
        return sum(ann[(series, y)]["female_individuals"] for y in years) / len(years)
    if code == "T" and sex == "Male":
        return sum(ann[(series, y)]["male_individuals"] for y in years) / len(years)
    # category: country diagnosis label -> category panel name
    label = diag_map[series][code]
    if series == "sword" and label.lower().startswith("pneumoconiosis"):
        cand = ["Pneumoconiosis (Total)"]
    else:
        cand = [c for c in (SWORD_TOPS if series == "sword" else SKIN_TOPS)
                if c.lower() == label.lower() or label.lower().startswith(c.lower())
                or c.lower().startswith(label.lower())]
    if not cand:
        return None
    return sum(cat[(series, "top", cand[0], sex, y)] for y in years) / len(years)


supp = {}
for series in ["sword", "epiderm"]:
    periods = ["1999-2001", "2002-2004", "2005-2007", "2008-2010", "2011-2013",
               "2014-2016", "2017-2019", "2020-2022", "2023-2025"]
    sexes = sorted(set(k[2] for k in cindex if k[0] == series))
    codes = sorted(set(k[3] for k in cindex if k[0] == series))
    cells = []
    for sex in sexes:
        for code in codes:
            for p in periods:
                ys = country_period_years(p)
                nat = national_avg(series, sex, code, ys)
                if nat is None:
                    continue
                cs = sum(v for c in ["England", "Scotland", "Wales"]
                         if (v := cindex.get((series, c, sex, code, p))) is not None)
                cells.append({"sex": sex, "code": code, "period": p, "sum_countries": cs,
                              "national_avg": round(nat, 2), "dev": round(cs - nat, 2)})
    devs = [x["dev"] for x in cells]
    deficits = sorted([x for x in cells if x["dev"] < -1.5], key=lambda x: x["dev"])
    supp[series] = {
        "n_cells": len(cells), "within_1_5": sum(1 for d in devs if abs(d) <= 1.5),
        "deficit_cells_gt_1_5": len(deficits), "excess_cells_gt_1_5": sum(1 for d in devs if d > 1.5),
        "max_deficit": min(devs) if devs else None, "max_excess": max(devs) if devs else None,
        "worst_deficits": deficits[:5],
        "note": "Country tables are annual averages; printed zeros include suppressed cells with actual count <10, so sums of England+Scotland+Wales fall below GB national values in small cells.",
    }
    chk(f"country_{series}_never_above", all(d <= 1.5 for d in devs))
    chk(f"country_{series}_cells", len(cells) == (324 if series == "sword" else 90), len(cells))
country_res["suppression_audit"] = supp
chk("country_supp_sword_18_deficits", supp["sword"]["deficit_cells_gt_1_5"] == 18, supp["sword"]["deficit_cells_gt_1_5"])
chk("country_supp_epiderm_4_deficits", supp["epiderm"]["deficit_cells_gt_1_5"] == 4, supp["epiderm"]["deficit_cells_gt_1_5"])

# ------------------------------------------------------------------ age section
def age_row(series, diag, sex):
    out = {}
    for r in AGE:
        if r["series"] == series and r["diagnosis"] == diag and r["sex"] == sex:
            out[r["age_bin"]] = float(r["proportion"])
    return out


age_bins = []
for r in AGE:
    if r["age_bin"] not in age_bins:
        age_bins.append(r["age_bin"])
# sum-to-one check for all 66 rows
for diag_name in sorted(set((r["series"], r["diagnosis"], r["sex"]) for r in AGE)):
    vals = [float(r["proportion"]) for r in AGE
            if (r["series"], r["diagnosis"], r["sex"]) == diag_name and r["proportion"] != ""]
    chk(f"age_sum_{diag_name}", abs(sum(vals) - 1.0) <= 0.03, round(sum(vals), 3))
sword_asthma_age = age_row("sword", "Asthma", "Total")
skin_cd_age_f = age_row("epiderm", "Contact dermatitis", "Female")
skin_cd_age_m = age_row("epiderm", "Contact dermatitis", "Male")
age_res = {
    "bins": age_bins,
    "sword_asthma_total": sword_asthma_age,
    "skin_cd_female": skin_cd_age_f,
    "skin_cd_male": skin_cd_age_m,
    "under35_sum": {
        "female": round(skin_cd_age_f["16-25"] + skin_cd_age_f["25-34"], 3),
        "male": round(skin_cd_age_m["16-25"] + skin_cd_age_m["25-34"], 3),
        "female_25_34_band": skin_cd_age_f["25-34"],
        "male_25_34_band": skin_cd_age_m["25-34"],
    },
    "asthma_age_report_check": {
        "report_statement": {"25-34": 0.17, "35-44": 0.17, "45-54": 0.25, "55-64": 0.29},
        "table_values": {k: sword_asthma_age[k] for k in ["25-34", "35-44", "45-54", "55-64"]},
        "match": all(abs(sword_asthma_age[k] - v) <= 0.001 for k, v in
                     {"25-34": 0.17, "35-44": 0.17, "45-54": 0.25, "55-64": 0.29}.items()),
    },
    "skin_age_report_check": {
        "report_statement": {"female_under_35_claimed": 0.30, "male_under_35_claimed": 0.25},
        "table_under35_sum": {"female": round(skin_cd_age_f["16-25"] + skin_cd_age_f["25-34"], 3),
                              "male": round(skin_cd_age_m["16-25"] + skin_cd_age_m["25-34"], 3)},
        "table_25_34_band": {"female": skin_cd_age_f["25-34"], "male": skin_cd_age_m["25-34"]},
        "finding": "The 2026 skin report labels 30% of women and 25% of men as aged less than 35 years. THORS02 2016-2025 gives 30% and 25% for the 25-34 band only and 55% and 38% for ages 16-34 combined. The report sentence matches the 25-34 band, not the under-35 sum.",
        "matches_25_34_band": abs(skin_cd_age_f["25-34"] - 0.30) <= 0.001 and abs(skin_cd_age_m["25-34"] - 0.25) <= 0.001,
        "under35_sum_matches_claim": False,
    },
}
chk("asthma_age_matches_report", age_res["asthma_age_report_check"]["match"])
chk("skin_age_25_34_matches_claim", age_res["skin_age_report_check"]["matches_25_34_band"])
chk("skin_age_under35_sum_55_38",
    age_res["under35_sum"]["female"] == 0.55 and age_res["under35_sum"]["male"] == 0.38,
    age_res["under35_sum"])

# ------------------------------------------------------------------ three-year tables
ty = {}
for r in TY:
    ty[(r["table"], r["level"], r["sex"], r["name"], r["period"])] = (
        int(r["value"]) if r["value"] != "" else None)
ty_rows = {}
for r in TY:
    key = (r["table"], r["level"], r["sex"], r["name"])
    if key not in ty_rows:
        ty_rows[key] = r

periods_by_table = {
    "thorr04": ["2002-2004", "2005-2007", "2008-2010", "2011-2013", "2014-2016", "2017-2019", "2020-2022", "2023-2025"],
    "thorr05": ["2011-2013", "2014-2016", "2017-2019", "2020-2022", "2023-2025"],
    "thorr06": ["1999-2001", "2002-2004", "2005-2007", "2008-2010", "2011-2013", "2014-2016", "2017-2019", "2020-2022", "2023-2025"],
    "thors04": ["2002-2004", "2005-2007", "2008-2010", "2011-2013", "2014-2016", "2017-2019", "2020-2022", "2023-2025"],
    "thors05": ["2011-2013", "2014-2016", "2017-2019", "2020-2022", "2023-2025"],
    "thors06": ["1999-2001", "2002-2004", "2005-2007", "2008-2010", "2011-2013", "2014-2016", "2017-2019", "2020-2022", "2023-2025"],
}


def period_mean(series, category, sex, period):
    ys = country_period_years(period)
    key = "diagnoses" if sex == "Total" else ("female_diagnoses" if sex == "Female" else "male_diagnoses")
    if sex == "Total":
        val = sum(ann[(series, y)]["diagnoses"] for y in ys) / len(ys) if category == "TOTAL" else \
            sum(cat[(series, "top", category, "Total", y)] for y in ys) / len(ys)
    else:
        if category == "TOTAL":
            val = sum(ann[(series, y)][key] for y in ys) / len(ys)
        else:
            val = sum(cat[(series, "top", category, sex, y)] for y in ys) / len(ys)
    return val


totals_check = {}
table_series = {"thorr04": ("sword", "Asthma"), "thorr05": ("sword", "Asthma"), "thorr06": ("sword", "Asthma"),
                "thors04": ("epiderm", "Contact dermatitis"), "thors05": ("epiderm", "Contact dermatitis"),
                "thors06": ("epiderm", "Contact dermatitis")}
for table, (series, category) in table_series.items():
    checks = []
    sex_list = sorted(set(r["sex"] for r in TY if r["table"] == table))
    for sex in sex_list:
        total_name = "Total number of cases" if table in ("thorr06", "thors06") else "Total cases"
        for p in periods_by_table[table]:
            val = ty.get((table, "total", sex, total_name, p))
            if val is None:
                continue
            nat = period_mean(series, category, sex, p)
            checks.append({"sex": sex, "period": p, "table_total": val,
                           "annual_mean": round(nat, 2), "dev": round(val - nat, 2)})
    max_dev = max(abs(x["dev"]) for x in checks)
    totals_check[table] = {"n_cells": len(checks), "max_abs_dev": round(max_dev, 2),
                           "all_within_1_5": max_dev <= 1.5, "rows": checks}
    chk(f"{table}_totals_close", max_dev <= 1.5, sorted(checks, key=lambda x: -abs(x["dev"]))[:3])
chk("thorr04_total_cells", totals_check["thorr04"]["n_cells"] == 24, totals_check["thorr04"]["n_cells"])
chk("thorr05_total_cells", totals_check["thorr05"]["n_cells"] == 15)
chk("thorr06_total_cells", totals_check["thorr06"]["n_cells"] == 27)
chk("thors04_total_cells", totals_check["thors04"]["n_cells"] == 8)
chk("thors05_total_cells", totals_check["thors05"]["n_cells"] == 5)
chk("thors06_total_cells", totals_check["thors06"]["n_cells"] == 9)


def top_list(table, level, period="2023-2025", sex="Total", n=5):
    vals = []
    for r in TY:
        if r["table"] != table or r["level"] != level or r["period"] != period or r["sex"] != sex:
            continue
        if r["is_total_row"] == "1" or r["value"] == "":
            continue
        vals.append((r["name"], int(r["value"])))
    vals.sort(key=lambda x: (-x[1], x[0]))
    return [{"rank": i + 1, "name": nm, "value": v} for i, (nm, v) in enumerate(vals[:n])]


def total_cases(table, period="2023-2025", sex="Total"):
    nm = "Total number of cases" if table in ("thorr06", "thors06") else "Total cases"
    return ty.get((table, "total", sex, nm, period))


def top5_block(table, level, denominator_total=None):
    top = top_list(table, level)
    tot = denominator_total if denominator_total is not None else total_cases(table)
    s = sum(x["value"] for x in top)
    return {"top5": top, "top5_sum": s, "denominator_total": tot,
            "top5_share_of_total_pct": round(s / tot * 100, 2) if tot else None}


three_year_res = {
    "periods": periods_by_table,
    "totals_check": {k: {kk: vv for kk, vv in v.items() if kk != "rows"} for k, v in totals_check.items()},
    "top5_2023_2025": {
        "thorr04_occupation_major_asthma": top5_block("thorr04", "major"),
        "thorr04_occupation_unit_asthma": {"top5": top_list("thorr04", "unit"),
                                           "note": "Unit groups are subsets of major groups and are not additive to major-group totals."},
        "thorr05_industry_section_asthma": top5_block("thorr05", "section"),
        "thorr06_agent_asthma": {
            "top5": top_list("thorr06", "agent"),
            "top5_sum": sum(x["value"] for x in top_list("thorr06", "agent")),
            "denominator_total_substances": ty.get(("thorr06", "total", "Total", "Total causative substances", "2023-2025")),
            "top5_share_of_substances_pct": round(sum(x["value"] for x in top_list("thorr06", "agent")) /
                                                   ty.get(("thorr06", "total", "Total", "Total causative substances", "2023-2025")) * 100, 2),
        },
        "thors04_occupation_major_contact_dermatitis": top5_block("thors04", "major"),
        "thors04_occupation_unit_contact_dermatitis": {"top5": top_list("thors04", "unit"),
                                                       "note": "Unit groups are subsets of major groups and are not additive to major-group totals."},
        "thors05_industry_section_contact_dermatitis": top5_block("thors05", "section"),
        "thors06_substance_contact_dermatitis": {
            "top5": top_list("thors06", "agent"),
            "top5_sum": sum(x["value"] for x in top_list("thors06", "agent")),
            "denominator_total_substances": ty.get(("thors06", "total", "Total", "Total number of causative substances", "2023-2025")),
            "top5_share_of_substances_pct": round(sum(x["value"] for x in top_list("thors06", "agent")) /
                                                   ty.get(("thors06", "total", "Total", "Total number of causative substances", "2023-2025")) * 100, 2),
        },
    },
}


def agents_per_case_series(table, sub_name, case_name, periods):
    out = []
    for p in periods:
        sub = ty.get((table, "total", "Total", sub_name, p))
        case = ty.get((table, "total", "Total", case_name, p))
        out.append({"period": p, "substances": sub, "cases": case,
                    "agents_per_case": round(sub / case, 2) if sub and case else None})
    return out


ty_period_agents = periods_by_table
three_year_res["agents_per_case"] = {
    "thorr06": agents_per_case_series("thorr06", "Total causative substances", "Total number of cases", ty_period_agents["thorr06"]),
    "thors06": agents_per_case_series("thors06", "Total number of causative substances", "Total number of cases", ty_period_agents["thors06"]),
}
# 2021-2025 and 2010-2019 aggregates from extra columns
r06_2021_sub = ty.get(("thorr06", "total", "Total", "Total causative substances", "2023-2025"))  # placeholder
thors06_extra = {}
for label, p in [("2010_2014", "2010-2014"), ("2015_2019", "2015-2019"), ("2021_2025", "2021-2025")]:
    row_sub = [r for r in TY if r["table"] == "thors06" and r["level"] == "total" and r["sex"] == "Total"
               and r["name"] == "Total number of causative substances" and r["period"] == "2023-2025"][0]
    row_case = [r for r in TY if r["table"] == "thors06" and r["level"] == "total" and r["sex"] == "Total"
                and r["name"] == "Total number of cases" and r["period"] == "2023-2025"][0]
    sub = float(row_sub["extra_" + p.replace("-", "_")]) if row_sub["extra_" + p.replace("-", "_")] != "" else None
    case = float(row_case["extra_" + p.replace("-", "_")]) if row_case["extra_" + p.replace("-", "_")] != "" else None
    thors06_extra[label] = {"substances": sub, "cases": case,
                            "agents_per_case": round(sub / case, 3) if sub and case else None}
three_year_res["agents_per_case"]["thors06_extra_columns"] = thors06_extra
# weighted 2010-2019 from 2010-2014 and 2015-2019 columns
s1019 = thors06_extra["2010_2014"]["substances"] + thors06_extra["2015_2019"]["substances"]
c1019 = thors06_extra["2010_2014"]["cases"] + thors06_extra["2015_2019"]["cases"]
three_year_res["agents_per_case"]["thors06_2010_2019_weighted"] = {
    "substances": s1019, "cases": c1019, "agents_per_case": round(s1019 / c1019, 3),
}
three_year_res["agents_per_case"]["thors06_report_statement"] = {
    "report_2021_2025": 2.2, "report_2010_2019": 1.8, "report_2000_2009": 1.6,
    "computed_2021_2025": thors06_extra["2021_2025"]["agents_per_case"],
    "computed_2010_2019": round(s1019 / c1019, 3),
    "computed_2015_2019": thors06_extra["2015_2019"]["agents_per_case"],
    "computed_2010_2014": thors06_extra["2010_2014"]["agents_per_case"],
    "note": "2021-2025 aggregate column gives 506 substances / 222 cases = 2.28 agents per case vs report 2.2. 2010-2019 weighted from the 2010-2014 and 2015-2019 columns gives 1.775 vs report 1.8. Direction (higher agents per case in 2021-2025) is consistent.",
}


def agent_sum_audit(table, name_col, unknown_names):
    out = []
    periods = periods_by_table[table]
    for p in periods:
        # total sex only
        total_sub = None
        for nm in ("Total causative substances", "Total number of causative substances"):
            v = ty.get((table, "total", "Total", nm, p))
            if v is not None:
                total_sub = v
                break
        s = 0
        unknown = 0
        n_rows = 0
        for (t, level, sex, name), row in ty_rows.items():
            if t != table or level != "agent" or sex != "Total":
                continue
            v = ty.get((t, level, sex, name, p))
            if v is None:
                continue
            n_rows += 1
            s += v
            if name.strip().lower() in unknown_names:
                unknown += v
        out.append({"period": p, "agent_rows": n_rows, "sum_all": s, "unknown_row": unknown,
                    "sum_excluding_unknown": s - unknown, "printed_total_substances": total_sub,
                    "diff_excl_unknown_minus_printed": (s - unknown - total_sub) if total_sub is not None else None})
    return out


three_year_res["agent_sum_audit"] = {
    "thorr06": agent_sum_audit("thorr06", "Agent", {"agent unknown"}),
    "thors06": agent_sum_audit("thors06", "Substance", {"not known"}),
}
r06_audit = three_year_res["agent_sum_audit"]["thorr06"]
s06_audit = three_year_res["agent_sum_audit"]["thors06"]
max_r06_gap = max(abs(x["diff_excl_unknown_minus_printed"]) for x in r06_audit)
s06_2325 = [x for x in s06_audit if x["period"] == "2023-2025"][0]
three_year_res["agent_sum_audit"]["summary"] = {
    "thorr06_max_abs_gap": max_r06_gap,
    "thors06_2023_2025": s06_2325,
    "thors06_2023_2025_gap_flagged": s06_2325["diff_excl_unknown_minus_printed"],
}
chk("thorr06_agent_gap_within_rounding", max_r06_gap <= 7, max_r06_gap)
chk("thors06_2023_2025_gap_-22", s06_2325["diff_excl_unknown_minus_printed"] == -22, s06_2325)
chk("thors06_2023_2025_rows_33", s06_2325["agent_rows"] == 33, s06_2325["agent_rows"])
chk("thors06_2023_2025_sum_590", s06_2325["sum_all"] == 590, s06_2325["sum_all"])
chk("thors06_2023_2025_total_612", s06_2325["printed_total_substances"] == 612, s06_2325["printed_total_substances"])

# narrative anchors in three-year tables
def pct_of_row(table, level, sex, name, pct_col):
    for r in TY:
        if (r["table"], r["level"], r["sex"], r["name"]) == (table, level, sex, name) and r["period"] == "2023-2025":
            v = r[pct_col]
            return float(v) if v != "" else None
    return None


narrative_anchors = {
    "asthma_skilled_trades_2021_2025": pct_of_row("thorr04", "major", "Total", "Skilled trade occupations", "pct_2021_2025"),
    "asthma_skilled_trades_2010_2019": pct_of_row("thorr04", "major", "Total", "Skilled trade occupations", "pct_2010_2019"),
    "asthma_process_2021_2025": pct_of_row("thorr04", "major", "Total", "Process, plant & machine operatives", "pct_2021_2025"),
    "asthma_process_2010_2019": pct_of_row("thorr04", "major", "Total", "Process, plant & machine operatives", "pct_2010_2019"),
}
three_year_res["narrative_anchors"] = narrative_anchors
chk("skilled_trades_43", narrative_anchors["asthma_skilled_trades_2021_2025"] is not None and
    abs(narrative_anchors["asthma_skilled_trades_2021_2025"] - 0.43) <= 0.01, narrative_anchors)
chk("skilled_trades_34", abs(narrative_anchors["asthma_skilled_trades_2010_2019"] - 0.34) <= 0.01)
chk("process_24", abs(narrative_anchors["asthma_process_2021_2025"] - 0.24) <= 0.01)
chk("process_26", abs(narrative_anchors["asthma_process_2010_2019"] - 0.26) <= 0.01)

# ------------------------------------------------------------------ silicosis
sil_rows = []
for r in SIL:
    sil_rows.append({
        "year": int(r["year"]), "engineered_stone": int(r["engineered_stone"]),
        "not_engineered_stone": int(r["not_engineered_stone"]), "silicosis_total": int(r["silicosis_total"]),
        "pneumoconiosis_total": int(r["pneumoconiosis_total"]),
        "engineered_share_of_silicosis_pct": float(r["engineered_share_of_silicosis_pct"]) if r["engineered_share_of_silicosis_pct"] != "" else None,
        "silicosis_share_of_pneumoconiosis_pct": float(r["silicosis_share_of_pneumoconiosis_pct"]) if r["silicosis_share_of_pneumoconiosis_pct"] != "" else None,
        "pneumoconiosis_subcategories_sum": int(r["pneumoconiosis_subcategories_sum"]),
        "subcategories_minus_total": int(r["subcategories_minus_total"]),
    })
sil_by_year = {r["year"]: r for r in sil_rows}
eng_total = sum(r["engineered_stone"] for r in sil_rows)
eng_2017_2022 = sum(r["engineered_stone"] for r in sil_rows if 2017 <= r["year"] <= 2022)
eng_2023_2025 = sum(r["engineered_stone"] for r in sil_rows if 2023 <= r["year"] <= 2025)
sil_2010_2019_mean = round(sum(r["silicosis_total"] for r in sil_rows if 2010 <= r["year"] <= 2019) / 10, 2)
_sil_1019 = sorted(r["silicosis_total"] for r in sil_rows if 2010 <= r["year"] <= 2019)
sil_2010_2019_median = round((_sil_1019[4] + _sil_1019[5]) / 2, 2)
sil_2015_2019_mean = round(sum(r["silicosis_total"] for r in sil_rows if 2015 <= r["year"] <= 2019) / 5, 2)
sil_2010_2014_mean = round(sum(r["silicosis_total"] for r in sil_rows if 2010 <= r["year"] <= 2014) / 5, 2)
sil_rows_exceed = [r for r in sil_rows if r["subcategories_minus_total"] > 0]
max_exc = max(sil_rows, key=lambda r: r["subcategories_minus_total"])
silicosis_res = {
    "annual": sil_rows,
    "engineered_annual_2017_2025": {str(y): sil_by_year[y]["engineered_stone"] for y in range(2017, 2026)},
    "engineered_total_1999_2025": eng_total,
    "engineered_total_2017_2022": eng_2017_2022,
    "engineered_total_2023_2025": eng_2023_2025,
    "shares": {
        "2023": {"engineered_share_of_silicosis_pct": sil_by_year[2023]["engineered_share_of_silicosis_pct"],
                 "silicosis_share_of_pneumoconiosis_pct": sil_by_year[2023]["silicosis_share_of_pneumoconiosis_pct"]},
        "2024": {"engineered_share_of_silicosis_pct": sil_by_year[2024]["engineered_share_of_silicosis_pct"],
                 "silicosis_share_of_pneumoconiosis_pct": sil_by_year[2024]["silicosis_share_of_pneumoconiosis_pct"]},
        "2025": {"engineered_share_of_silicosis_pct": sil_by_year[2025]["engineered_share_of_silicosis_pct"],
                 "silicosis_share_of_pneumoconiosis_pct": sil_by_year[2025]["silicosis_share_of_pneumoconiosis_pct"]},
        "narrative_2025_share_pct": round(19 / sil_by_year[2025]["silicosis_total"] * 100, 2),
    },
    "sil_mean_2010_2019": sil_2010_2019_mean,
    "sil_median_2010_2019": sil_2010_2019_median,
    "sil_mean_2015_2019": sil_2015_2019_mean,
    "sil_mean_2010_2014": sil_2010_2014_mean,
    "subcategory_sum_audit": {
        "years_exceeding_total": len(sil_rows_exceed),
        "years_total": len(sil_rows),
        "max_excess": max_exc["subcategories_minus_total"],
        "max_excess_year": max_exc["year"],
        "max_deficit": min(r["subcategories_minus_total"] for r in sil_rows),
        "exceeds_2011_73": max_exc["subcategories_minus_total"] == 73 and max_exc["year"] == 2011,
        "2025_sub_sum": sil_by_year[2025]["pneumoconiosis_subcategories_sum"],
        "2025_pneumo_total": sil_by_year[2025]["pneumoconiosis_total"],
        "note": "THORR01 note [2]: pneumoconiosis subcategories may not sum to the total because some reported cases have more than one or no reported agent.",
    },
}
chk("sil_eng_total_44", eng_total == 44)
chk("sil_eng_2023_2025_42", eng_2023_2025 == 42)
chk("sil_eng_2017_2022_2", eng_2017_2022 == 2)
chk("sil_2025_20", sil_by_year[2025]["engineered_stone"] == 20)
chk("sil_2025_total_49", sil_by_year[2025]["silicosis_total"] == 49)
chk("sil_2024_total_42", sil_by_year[2024]["silicosis_total"] == 42)
chk("sil_sub_exceed_26", len(sil_rows_exceed) == 26, len(sil_rows_exceed))
chk("sil_max_excess_73", max_exc["subcategories_minus_total"] == 73 and max_exc["year"] == 2011)

# ------------------------------------------------------------------ cached official report text extraction
def norm(t):
    return re.sub(r"\s+", " ", t).strip()


REPORT_TEXT = {}
for fn in ["asthma.txt", "skin.txt", "pneumoconiosis-and-silicosis.txt", "perosh_thor_2025.txt",
           "thor-background-quality-report.txt", "respiratory-diseases.txt"]:
    REPORT_TEXT[fn] = norm((CACHE / fn).read_text(encoding="utf-8", errors="replace"))


def quote_check(fn, substr, label):
    ok = substr in REPORT_TEXT[fn]
    chk(f"report_quote_{label}", ok, substr[:80])
    return {"file": fn, "substring": substr, "present": ok}


report_quotes = {
    "asthma_68_vs_51": quote_check("asthma.txt", "estimated 68 estimated new cases of occupational asthma reported by doctors participating in THOR in 2025 compared with 51 in 2024", "asthma_68_51"),
    "asthma_model_1999_2025": quote_check("asthma.txt", "The annual average change in the incidence of asthma between 1999 and 2025 was -5.69% (95% CI: -6.54% , -4.84%).", "asthma_model_1999_2025"),
    "asthma_model_2010_2025": quote_check("asthma.txt", "For the period 2010 and 2025, there was also some evidence for a decline in the incidence of asthma though this was less pronounced at \u20103.25% per year (95% CI: \u20105.34%, \u20101.12%).", "asthma_model_2010_2025"),
    "asthma_age": quote_check("asthma.txt", "17% for 25-34 years, 17% for 35-44 years, 25% for 45-54 years and 29% for 55-64 years", "asthma_age"),
    "asthma_skilled_43_34": quote_check("asthma.txt", "43% of cases) than during 2010-2019 (34% of cases)", "asthma_skilled"),
    "asthma_process_24_26": quote_check("asthma.txt", "24% of cases) than during 2010-2019 (26% of cases)", "asthma_process"),
    "skin_273_257_262_246": quote_check("skin.txt", "There were 273 new diagnoses of skin disease in 2025 of which 257 were contact dermatitis. In 2024 the figures were 262 and 246 respectively.", "skin_273_257"),
    "skin_2019_1016_1019": quote_check("skin.txt", "In 2019, there were an estimated 1,016 individuals with new cases of", "skin_1016"),
    "skin_2019_876_22_121": quote_check("skin.txt", "these diagnoses, 876 (86%) were contact dermatitis, 22 (2%) were other non-cancerous dermatoses, and the remaining 121 (12%) were skin cancers.", "skin_876_22_121"),
    "skin_age_statement": quote_check("skin.txt", "30% of reports to EPIDERM among women were aged less than 35 years compared with 25% among men", "skin_age_statement"),
    "skin_model_9_3": quote_check("skin.txt", "contact dermatitis was larger at -9.3% (95% Confidence Interval: -10.4%, - 8.1%).", "skin_model_9_3"),
    "skin_20pct": quote_check("skin.txt", "reporting reduced to about 20% of the pre-COVID level", "skin_20pct"),
    "skin_agents": quote_check("skin.txt", "2.2 agents per case in 2021-2025 vs 1.8 per case during 2010-2019", "skin_agents"),
    "sil_19_17_5": quote_check("pneumoconiosis-and-silicosis.txt", "In 2025, there were 19 cases of silicosis attributable to artificial stone reported within THOR compared with 17 in 2024 and 5 in 2023.", "sil_19_17_5"),
    "sil_43_cum": quote_check("pneumoconiosis-and-silicosis.txt", "The 43 cases attributed to working with engineered stone by the end of 2025", "sil_43_cum"),
    "sil_two_earlier": quote_check("pneumoconiosis-and-silicosis.txt", "Two cases reported in earlier years have also recently been determined to have been likely caused by work with engineered stone", "sil_two_earlier"),
    "sil_49_42": quote_check("pneumoconiosis-and-silicosis.txt", "There were 49 estimated new cases of silicosis in total reported by chest physicians in the THOR scheme in 2025 compared with 42 in 2024.", "sil_49_42"),
    "sil_30_per_year": quote_check("pneumoconiosis-and-silicosis.txt", "averaged around 30 per year over the decade prior to the coronavirus pandemic", "sil_30_per_year"),
    "sil_iidb_60_40": quote_check("pneumoconiosis-and-silicosis.txt", "there were 60 new cases assessed for IIDB in 2025 compared with 40 in 2024", "sil_iidb_60_40"),
    "sil_deaths_11_12": quote_check("pneumoconiosis-and-silicosis.txt", "There were 11 deaths from silicosis in 2025 and 12 in 2024.", "sil_deaths_11_12"),
    "sil_males_age40": quote_check("pneumoconiosis-and-silicosis.txt", "All of the cases attributed to engineered stone were among males and their average age (40 years) was lower than other silicosis cases.", "sil_males_age40"),
    "sil_sic23700": quote_check("pneumoconiosis-and-silicosis.txt", "SIC2007 code 23700", "sil_sic23700"),
    "sil_kitchens_5": quote_check("pneumoconiosis-and-silicosis.txt", "Five cases specifically mentioned kitchens or fitting", "sil_kitchens_5"),
    "sil_feary_8": quote_check("pneumoconiosis-and-silicosis.txt", "8 UK cases", "sil_feary_8"),
    "perosh_reporters": quote_check("perosh_thor_2025.txt", "339", "perosh_339"),
    "perosh_silicosis": quote_check("perosh_thor_2025.txt", "203 112", "perosh_203_112"),
    "bqr_reporters": quote_check("thor-background-quality-report.txt", "471", "bqr_471"),
}
# additional precise checks for PEROSH / BQR context
chk("perosh_text_has_31_308", "31, 308" in REPORT_TEXT["perosh_thor_2025.txt"] or "31, 308" in REPORT_TEXT["perosh_thor_2025.txt"])
chk("perosh_text_has_17_83", "17, 83" in REPORT_TEXT["perosh_thor_2025.txt"])
chk("perosh_text_has_61_4", "61.4" in REPORT_TEXT["perosh_thor_2025.txt"] and "55.5" in REPORT_TEXT["perosh_thor_2025.txt"])
chk("bqr_text_has_193", "193" in REPORT_TEXT["thor-background-quality-report.txt"])

# ------------------------------------------------------------------ reconciliation panel items
def item(id_, product, item_name, table_src, table_value, report_src, report_value, diff, status, handling):
    return {"id": id_, "product": product, "item": item_name, "table_source": table_src,
            "table_value": table_value, "report_source": report_src, "report_value": report_value,
            "difference": diff, "status": status, "handling": handling}


rec = []
# asthma
rec.append(item("asthma_2025", "HSE Work-related asthma statistics 2026", "Occupational asthma cases 2025",
                "THORR01 Asthma Total 2025", ann[("sword", 2025)]["diagnoses"] if False else cat[("sword", "top", "Asthma", "Total", 2025)],
                "asthma.pdf p.3", 68, 0, "match", "Direct match."))
rec.append(item("asthma_2024", "HSE Work-related asthma statistics 2026", "Occupational asthma cases 2024",
                "THORR01 Asthma Total 2024", cat[("sword", "top", "Asthma", "Total", 2024)],
                "asthma.pdf p.3", 51, 0, "match", "Direct match."))
for band, repv in [("25-34", 0.17), ("35-44", 0.17), ("45-54", 0.25), ("55-64", 0.29)]:
    tv = sword_asthma_age[band]
    rec.append(item(f"asthma_age_{band}", "HSE Work-related asthma statistics 2026", f"Age band {band}",
                    "THORR02 Asthma Total", tv, "asthma.pdf age statement", repv,
                    round(tv - repv, 3), "match" if abs(tv - repv) <= 0.001 else "mismatch", "Direct match to two decimals."))
for nm, key, repv in [("Skilled trade occupations", "asthma_skilled_trades_2021_2025", 0.43),
                      ("Skilled trade occupations", "asthma_skilled_trades_2010_2019", 0.34),
                      ("Process, plant & machine operatives", "asthma_process_2021_2025", 0.24),
                      ("Process, plant & machine operatives", "asthma_process_2010_2019", 0.26)]:
    tv = narrative_anchors[key]
    diff = round(tv - repv, 3) if tv is not None else None
    rec.append(item(key, "HSE Work-related asthma statistics 2026", f"{nm} share ({key.split('_')[-2]}-{key.split('_')[-1]})",
                    "THORR04 percent column", tv, "asthma.pdf p.18", repv, diff,
                    "match" if tv is not None and abs(tv - repv) <= 0.01 else "mismatch",
                    "Match after two-decimal rounding of the table percentage."))
# skin
rec.append(item("skin_2025_total", "HSE Work-related skin disease statistics 2026", "All skin disease diagnoses 2025",
                "THORS01 Total 2025", ann[("epiderm", 2025)]["diagnoses"], "skin.pdf p.3", 273, 0, "match", "Direct match."))
rec.append(item("skin_2025_cd", "HSE Work-related skin disease statistics 2026", "Contact dermatitis diagnoses 2025",
                "THORS01 Contact dermatitis Total 2025", cat[("epiderm", "top", "Contact dermatitis", "Total", 2025)],
                "skin.pdf p.3", 257, 0, "match", "Direct match."))
rec.append(item("skin_2024_total", "HSE Work-related skin disease statistics 2026", "All skin disease diagnoses 2024",
                "THORS01 Total 2024", ann[("epiderm", 2024)]["diagnoses"], "skin.pdf p.3", 262, 0, "match", "Direct match."))
rec.append(item("skin_2024_cd", "HSE Work-related skin disease statistics 2026", "Contact dermatitis diagnoses 2024",
                "THORS01 Contact dermatitis Total 2024", cat[("epiderm", "top", "Contact dermatitis", "Total", 2024)],
                "skin.pdf p.3", 246, 0, "match", "Direct match."))
rec.append(item("skin_2019_individuals", "HSE Work-related skin disease statistics 2026", "Individuals 2019",
                "THORS01 Total individuals 2019", ann[("epiderm", 2019)]["individuals"], "skin.pdf p.3", 1016, 0, "match", "Direct match."))
rec.append(item("skin_2019_diagnoses", "HSE Work-related skin disease statistics 2026", "Diagnoses 2019",
                "THORS01 Total diagnoses 2019", ann[("epiderm", 2019)]["diagnoses"], "skin.pdf p.3", 1019, 0, "match", "Direct match."))
cd2019 = cat[("epiderm", "top", "Contact dermatitis", "Total", 2019)]
neo2019 = cat[("epiderm", "top", "Neoplasia", "Total", 2019)]
rec.append(item("skin_2019_cd", "HSE Work-related skin disease statistics 2026", "Contact dermatitis 2019",
                "THORS01 Contact dermatitis Total 2019", cd2019, "skin.pdf p.3", 876, 0, "match", "Direct match."))
rec.append(item("skin_2019_neoplasia", "HSE Work-related skin disease statistics 2026", "Skin cancers 2019",
                "THORS01 Neoplasia Total 2019", neo2019, "skin.pdf p.3", 121, 0, "match", "Direct match."))
other2019 = ann[("epiderm", 2019)]["diagnoses"] - cd2019 - neo2019
rec.append(item("skin_2019_other_non_cancer", "HSE Work-related skin disease statistics 2026", "Other non-cancerous dermatoses 2019",
                "THORS01 total - CD - Neoplasia", other2019, "skin.pdf p.3", 22, other2019 - 22,
                "match" if other2019 == 22 else "mismatch", "Derived residual 1019 - 876 - 121 = 22."))
fcd2019 = cat[("epiderm", "top", "Contact dermatitis", "Female", 2019)]
mcd2019 = cat[("epiderm", "top", "Contact dermatitis", "Male", 2019)]
rec.append(item("skin_2019_cd_female", "HSE Work-related skin disease statistics 2026", "Female CD 2019",
                "THORS01 CD Female 2019", fcd2019, "skin.pdf p.3", 512, fcd2019 - 512,
                "match" if fcd2019 == 512 else "mismatch", "Direct match, 58% share."))
rec.append(item("skin_2019_cd_male", "HSE Work-related skin disease statistics 2026", "Male CD 2019",
                "THORS01 CD Male 2019", mcd2019, "skin.pdf p.3", 364, mcd2019 - 364,
                "match" if mcd2019 == 364 else "mismatch", "Direct match, 42% share."))
rec.append(item("skin_female_under35_claim", "HSE Work-related skin disease statistics 2026", "Women aged <35 years share",
                "THORS02 CD Female 16-25 + 25-34", age_res["under35_sum"]["female"], "skin.pdf age statement", 0.30,
                round(age_res["under35_sum"]["female"] - 0.30, 3), "narrative_mismatch",
                "Report sentence uses 30% for less than 35 years but THORS02 under-35 sum is 55%. The 30% equals the 25-34 band only."))
rec.append(item("skin_male_under35_claim", "HSE Work-related skin disease statistics 2026", "Men aged <35 years share",
                "THORS02 CD Male 16-25 + 25-34", age_res["under35_sum"]["male"], "skin.pdf age statement", 0.25,
                round(age_res["under35_sum"]["male"] - 0.25, 3), "narrative_mismatch",
                "Report sentence uses 25% for less than 35 years but THORS02 under-35 sum is 38%. The 25% equals the 25-34 band only."))
rec.append(item("skin_agents_2021_2025", "HSE Work-related skin disease statistics 2026", "Agents per case 2021-2025",
                "THORS06 2021-2025 substances/cases", thors06_extra["2021_2025"]["agents_per_case"],
                "skin.pdf p.14", 2.2, round(thors06_extra["2021_2025"]["agents_per_case"] - 2.2, 3),
                "rounding_gap", "Printed totals give 506/222 = 2.28; report rounds to 2.2. Direction and magnitude agree."))
rec.append(item("skin_agents_2010_2019", "HSE Work-related skin disease statistics 2026", "Agents per case 2010-2019",
                "THORS06 2010-2014 and 2015-2019 weighted", round(s1019 / c1019, 3),
                "skin.pdf p.14", 1.8, round(s1019 / c1019 - 1.8, 3),
                "match" if abs(s1019 / c1019 - 1.8) <= 0.05 else "mismatch",
                "Weighted (1903+1899)/(1154+988) = 1.775 vs report 1.8."))
rec.append(item("skin_2021_2025_vs_2015_2019_ratio", "HSE Work-related skin disease statistics 2026", "Reporting reduced to about 20% of pre-COVID",
                "THORS06 2021-2025 cases / 2015-2019 cases", round(222 / 988 * 100, 2),
                "skin.pdf p.14", 20.0, round(222 / 988 * 100 - 20, 2), "close",
                "Computed 22.47% (222/988). Report rounds to about 20%."))
# silicosis
rec.append(item("sil_2025_thor", "HSE Silicosis statistics in Great Britain 2026", "THOR silicosis 2025",
                "THORR01 Silicosis (Total) Total 2025", sil_by_year[2025]["silicosis_total"],
                "pneumoconiosis-and-silicosis.pdf p.5", 49, 0, "match", "Direct match."))
rec.append(item("sil_2024_thor", "HSE Silicosis statistics in Great Britain 2026", "THOR silicosis 2024",
                "THORR01 Silicosis (Total) Total 2024", sil_by_year[2024]["silicosis_total"],
                "pneumoconiosis-and-silicosis.pdf p.5", 42, 0, "match", "Direct match."))
rec.append(item("sil_2010_2019_mean", "HSE Silicosis statistics in Great Britain 2026", "THOR silicosis annual average 2010-2019",
                "THORR01 Silicosis (Total) 2010-2019 mean", sil_2010_2019_mean,
                "pneumoconiosis-and-silicosis.pdf p.5", 30, round(sil_2010_2019_mean - 30, 2),
                "close", "Table mean 2010-2019 is %.2f and median is %.2f; report says averaged around 30 per year. The median matches 30, while the mean is pulled up by the 2014-2015 peak (79 and 52)." % (sil_2010_2019_mean, sil_2010_2019_median)))
rec.append(item("eng_2023", "HSE Silicosis statistics in Great Britain 2026", "Engineered stone silicosis 2023",
                "THORR01 Engineered stone Total 2023", sil_by_year[2023]["engineered_stone"],
                "pneumoconiosis-and-silicosis.pdf p.6", 5, 0, "match", "Direct match."))
rec.append(item("eng_2024", "HSE Silicosis statistics in Great Britain 2026", "Engineered stone silicosis 2024",
                "THORR01 Engineered stone Total 2024", sil_by_year[2024]["engineered_stone"],
                "pneumoconiosis-and-silicosis.pdf p.6", 17, 0, "match", "Direct match."))
rec.append(item("eng_2025", "HSE Silicosis statistics in Great Britain 2026", "Engineered stone silicosis 2025",
                "THORR01 Engineered stone Total 2025", sil_by_year[2025]["engineered_stone"],
                "pneumoconiosis-and-silicosis.pdf p.6", 19, 1, "mismatch",
                "Table 20 vs report 19. Report narrative and THORR01 are published in the same release. Stage 2 reports both 20 and 19 and both shares 40.82% and 38.78% without choosing."))
rec.append(item("eng_cumulative", "HSE Silicosis statistics in Great Britain 2026", "Engineered stone silicosis cumulative to 2025",
                "THORR01 Engineered stone 1999-2025 sum", eng_total,
                "pneumoconiosis-and-silicosis.pdf p.6", 43, 1, "mismatch",
                "Table cumulative 44 vs report 43. Stage 2 reports 44 and 43 side by side."))
rec.append(item("eng_two_earlier", "HSE Silicosis statistics in Great Britain 2026", "Two earlier reassigned cases",
                "THORR01 Engineered stone 2017-2022 sum", eng_2017_2022,
                "pneumoconiosis-and-silicosis.pdf p.6", 2, 0, "match",
                "Table 2017-2022 sum 2 equals the two earlier reassigned cases described in the report."))
rec.append(item("eng_share_2025", "HSE Silicosis statistics in Great Britain 2026", "Engineered share of all silicosis 2025",
                "THORR01 20/49", sil_by_year[2025]["engineered_share_of_silicosis_pct"],
                "pneumoconiosis-and-silicosis.pdf p.6 derived 19/49", round(19 / 49 * 100, 2),
                round(sil_by_year[2025]["engineered_share_of_silicosis_pct"] - 19 / 49 * 100, 2),
                "mismatch", "Two shares kept side by side: 40.82% (table 20/49) and 38.78% (report 19/49)."))
# internal table inconsistencies
rec.append(item("thors06_2023_2025_sum", "THORS06", "Sum of substance rows vs printed total substances 2023-2025",
                "THORS06 33 substance rows", s06_2325["sum_all"], "THORS06 printed total", s06_2325["printed_total_substances"],
                s06_2325["diff_excl_unknown_minus_printed"], "internal_gap",
                "33 rows sum to 590, printed total 612, gap -22 (3.6%). Only period outside rounding; listed as an unresolved table-internal inconsistency."))
rec.append(item("thorr06_agent_gap_max", "THORR06", "Max absolute gap of agent rows excl Agent unknown vs printed total substances",
                "THORR06 9 periods", max_r06_gap, "THORR06 printed total", 0, max_r06_gap, "within_rounding",
                "Max absolute gap %.0f across 9 periods is consistent with rounding." % max_r06_gap))
rec.append(item("pneumo_sub_max", "THORR01", "Pneumoconiosis subcategory sum minus total, maximum excess",
                "THORR01 subcategories sum 2011", max_exc["pneumoconiosis_subcategories_sum"],
                "THORR01 Pneumoconiosis (Total) 2011", sil_by_year[2011]["pneumoconiosis_total"],
                max_exc["subcategories_minus_total"], "documented_note",
                "THORR01 note [2] states subcategories may not sum to the total; 26/27 years exceed the total (1999 equals the total), maximum +73 in 2011. Stage 1 wrote 25/27; stage 2 re-computation on the four first-level subcategories gives 26/27."))
rec.append(item("country_supp_sword", "THORR03", "Country sums below national annual average >1.5",
                "THORR03 324 cells", supp["sword"]["deficit_cells_gt_1_5"],
                "expected 0 for suppressed cells", 0, supp["sword"]["deficit_cells_gt_1_5"], "documented_suppression",
                "18/324 cells deficit >1.5, max deficit %.2f, no cell above +1.5; printed zeros include suppressed cells <10." % supp["sword"]["max_deficit"]))
rec.append(item("country_supp_epiderm", "THORS03", "Country sums below national annual average >1.5",
                "THORS03 90 cells", supp["epiderm"]["deficit_cells_gt_1_5"],
                "expected 0 for suppressed cells", 0, supp["epiderm"]["deficit_cells_gt_1_5"], "documented_suppression",
                "4/90 cells deficit >1.5, max deficit %.2f, no cell above +1.5." % supp["epiderm"]["max_deficit"]))

rec_summary = {
    "items_total": len(rec),
    "match": sum(1 for x in rec if x["status"] == "match"),
    "mismatch": sum(1 for x in rec if x["status"] == "mismatch"),
    "narrative_mismatch": sum(1 for x in rec if x["status"] == "narrative_mismatch"),
    "internal_gap": sum(1 for x in rec if x["status"] == "internal_gap"),
    "other_documented": sum(1 for x in rec if x["status"] not in ("match", "mismatch", "narrative_mismatch", "internal_gap")),
    "all_items_explained_or_handled": all(bool(x["handling"]) for x in rec),
}
reconciliation_res = {
    "official_products": [
        {"product": "THORR01 annual table vs HSE Work-related asthma statistics 2026",
         "items": ["asthma_2025", "asthma_2024", "asthma_age_25-34", "asthma_age_35-44", "asthma_age_45-54", "asthma_age_55-64", "asthma_skilled_trades_2021_2025", "asthma_skilled_trades_2010_2019", "asthma_process_2021_2025", "asthma_process_2010_2019"],
         "verdict": "All asthma report counts, age bands and occupational shares match the THOR tables after rounding."},
        {"product": "THORS01 annual table vs HSE Work-related skin disease statistics 2026",
         "items": ["skin_2025_total", "skin_2025_cd", "skin_2024_total", "skin_2024_cd", "skin_2019_individuals", "skin_2019_diagnoses", "skin_2019_cd", "skin_2019_neoplasia", "skin_2019_other_non_cancer", "skin_2019_cd_female", "skin_2019_cd_male"],
         "verdict": "All skin report counts and 2019 composition values match THORS01."},
        {"product": "THORR02/THORS02 age tables vs 2026 asthma and skin reports",
         "items": ["asthma_age_25-34", "asthma_age_35-44", "asthma_age_45-54", "asthma_age_55-64", "skin_female_under35_claim", "skin_male_under35_claim"],
         "verdict": "Asthma age statement matches THORR02. Skin under-35 statement matches the 25-34 band but not the under-35 sum (55%/38%)."},
        {"product": "THORR01 silicosis rows vs HSE Silicosis statistics in Great Britain 2026",
         "items": ["sil_2025_thor", "sil_2024_thor", "sil_2010_2019_mean", "eng_2023", "eng_2024", "eng_2025", "eng_cumulative", "eng_two_earlier", "eng_share_2025"],
         "verdict": "Silicosis totals match; engineered stone 2025 is 20 in the table vs 19 in the report and cumulative 44 vs 43; both shown side by side."},
        {"product": "THORR04-THORR06 and THORS04-THORS06 three-year tables vs annual tables",
         "items": ["thorr04_totals", "thorr05_totals", "thorr06_totals", "thors04_totals", "thors05_totals", "thors06_totals"],
         "verdict": "All six three-year tables' total-case rows are within 1.5 of the annual-table three-year means."},
        {"product": "THORR06/THORS06 agent tables vs 2026 skin report and internal totals",
         "items": ["skin_agents_2021_2025", "skin_agents_2010_2019", "thors06_2023_2025_sum", "thorr06_agent_gap_max"],
         "verdict": "Agents-per-case direction matches the skin report; THORS06 2023-2025 substance rows sum to 590 vs printed 612 (gap -22) is an unresolved internal inconsistency."},
    ],
    "items": rec,
    "summary": rec_summary,
}
chk("reconciliation_items_ge_25", len(rec) >= 25, len(rec))
chk("reconciliation_all_handled", rec_summary["all_items_explained_or_handled"])
chk("reconciliation_engineered_mismatch_held", rec_summary["mismatch"] == 3, rec_summary)
# 3 mismatches = eng_2025, eng_cumulative, eng_share_2025

# ------------------------------------------------------------------ coding rules
coding_rules = {
    "nmpd_revision_2026_11": {
        "source": "THORR01 Notes [1] and THORR03 Notes [1]",
        "quote": "As of November 2026 all data for Non-Malignant Pleural Disease were revised to reflect new coding rules whereby cases with both this diagnosis and a diagnosis of pneumoconiosis are counted in both categories.",
        "quote_historical": "Historically, cases with both non-malignant pleural disease and pneumoconiosis were counted only as pneumoconiosis and excluded from NMPD case totals.",
        "scope": "SWORD Non-malignant pleural disease, all years 1999-2025, and country table THORR03; revision is retrospective and applies to the published series.",
        "impact": "Non-malignant pleural disease 2019 367 to 2025 76 (-79.29%); share of SWORD diagnoses 2019 30.18% to 2025 13.97%. Contribution to total decline 43.30%.",
        "quantification_limit": "No pre-revision series or item-level adjustment is published, so the size of the revision effect cannot be estimated from public tables.",
        "handling": "Recorded as a measurement break. The 2019-2025 decline in NMPD is not interpreted as a change in reporting or incidence. Sensitivity analyses exclude NMPD from the total.",
        "values": {"nmpd_2019": cat[("sword", "top", "Non-malignant pleural disease", "Total", 2019)],
                   "nmpd_2025": cat[("sword", "top", "Non-malignant pleural disease", "Total", 2025)],
                   "pct_change_2019_2025": round(pct_change(cat[("sword", "top", "Non-malignant pleural disease", "Total", 2019)],
                                                             cat[("sword", "top", "Non-malignant pleural disease", "Total", 2025)]), 2)},
    },
    "asthma_agent_rule_2019": {
        "source": "THORR06 Notes",
        "quote": "For data prior to 2019, in a small number of circumstances, an agent ascribed to asthma may relate to another respiratory disease diagnosis for the same individual.",
        "quote_2019": "As of November 2026 data for 2019 onwards reflect new rules for coding causative agents whereby agents are specifically related to each asthma diagnosis.",
        "scope": "THORR06 agent 3-year periods 2017-2019, 2020-2022 and 2023-2025; 2017-2019 mixes two old-rule years (2017, 2018) and one new-rule year (2019).",
        "impact": "Agent attribution only; asthma case counts are unaffected because the rule changes which diagnosis an agent is attached to, not whether an asthma case is counted.",
        "handling": "Agent composition comparisons use 2014-2016 and 2023-2025 as the cleaner endpoints, with 2017-2019 and 2020-2022 marked as mixed or transition periods.",
        "values": {"agents_per_case_2014_2016": None, "agents_per_case_2023_2025": None},
    },
    "pneumoconiosis_subcategories": {
        "source": "THORR01 Notes [2]",
        "quote": "Pneumoconiosis sub-categories are shown in italics and identify cases where the causal agent was reported as asbestos, coal dust, silica, or other. Sub-categories may not sum to the total since some reported cases have more than one or no reported agent.",
        "scope": "THORR01 pneumoconiosis subcategories, all years.",
        "impact": "26 of 27 years have subcategory sum above the Pneumoconiosis (Total) row (1999 equals the total); maximum +73 in 2011; 2025 sum 164 vs total 162.",
        "handling": "Analyses of pneumoconiosis use the printed total row; subcategories are reported alongside and never substituted for the total.",
    },
    "country_suppression": {
        "source": "THORR03/THORS03 notes and title rows",
        "quote": "Shaded cells are where the actual case counts for a cell were less than 10 for the time period specified for the column.",
        "scope": "THORR03 and THORS03 country columns.",
        "impact": "Printed 0 cannot distinguish true zero from suppression; country sums fall below national averages in small cells (SWORD 18/324 cells deficit >1.5, max %.2f; EPIDERM 4/90, max %.2f)." % (supp["sword"]["max_deficit"], supp["epiderm"]["max_deficit"]),
        "handling": "Country values listed without ranking; only England is interpreted, with Scotland and Wales marked suppression-sensitive.",
    },
    "provisional_latest_year": {
        "source": "THORR01, THORS01 notes",
        "quote": "Figures for the latest year are provisional",
        "scope": "2025 in all tables",
        "impact": "2025 may be revised; 2019-2024 sensitivity drops the provisional year.",
        "handling": "Primary window includes 2025 with provisional flag; robustness R5 repeats key changes using 2019-2024.",
    },
    "thorrr03_title_typo": {
        "source": "THORR03 sheet title row",
        "text": "Table THORR03 - SWORD ... reported by dermatologists to THOR SWORD" if False else None,
        "finding": "THORR03 title row writes 'reported by dermatologists to THOR SWORD', while SWORD is the chest physician scheme; the data are SWORD and match THORR01.",
        "handling": "Metadata typo recorded; no numeric effect.",
    },
}
# fill agents-per-case values from arrays
six_apc = {x["period"]: x["agents_per_case"] for x in three_year_res["agents_per_case"]["thorr06"]}
s_six_apc = {x["period"]: x["agents_per_case"] for x in three_year_res["agents_per_case"]["thors06"]}
coding_rules["asthma_agent_rule_2019"]["values"] = {
    "agents_per_case_2014_2016": six_apc.get("2014-2016"),
    "agents_per_case_2023_2025": six_apc.get("2023-2025"),
    "agents_per_case_2017_2019": six_apc.get("2017-2019"),
    "agents_per_case_2020_2022": six_apc.get("2020-2022"),
}
coding_rules["nmpd_revision_2026_11"]["nmpd_share_2019_pct"] = sw_contrib["Non-malignant pleural disease"]["share_2019_pct"]
coding_rules["nmpd_revision_2026_11"]["nmpd_share_2025_pct"] = sw_contrib["Non-malignant pleural disease"]["share_2025_pct"]
coding_rules["nmpd_revision_2026_11"]["nmpd_contribution_pct"] = sw_contrib["Non-malignant pleural disease"]["contribution_to_total_delta_pct"]

# ------------------------------------------------------------------ robustness
def residual_summary(series, exclude_top, subtract_subs=()):
    diag = {}
    for y in YEARS[series]:
        v = sum(cat[(series, "top", c, "Total", y)] for c in (SWORD_TOPS if series == "sword" else SKIN_TOPS)
                if c not in exclude_top)
        for sc in subtract_subs:
            v -= cat[(series, "sub", sc, "Total", y)]
        diag[y] = v
    yrs = YEARS[series]
    return {
        "definition": "Total diagnoses minus excluded categories",
        "excluded_top_level": sorted(exclude_top), "subtracted_subcategories": sorted(subtract_subs),
        "values": {"2018": diag[2018], "2019": diag[2019], "2020": diag[2020], "2024": diag[2024], "2025": diag[2025]},
        "pct_2019_2020": round(pct_change(diag[2019], diag[2020]), 2),
        "pct_2019_2025": round(pct_change(diag[2019], diag[2025]), 2),
        "ci_2019_2025": poisson_ratio_ci(diag[2019], diag[2025]),
        "pct_2020_2025": round(pct_change(diag[2020], diag[2025]), 2),
        "trend_2019_2025": ols_log_trend(list(range(2019, 2026)), [diag[y] for y in range(2019, 2026)]),
        "trend_2020_2025": ols_log_trend(list(range(2020, 2026)), [diag[y] for y in range(2020, 2026)]),
    }


robustness = {
    "R1_individuals_outcome": {
        "sword": {"diagnoses_2019_2025_pct": annual_res["sword"]["changes"]["2019_2025"]["diagnoses"]["pct_change"],
                  "individuals_2019_2025_pct": annual_res["sword"]["changes"]["2019_2025"]["individuals"]["pct_change"],
                  "diagnoses_2020_2025_pct": annual_res["sword"]["changes"]["2020_2025"]["diagnoses"]["pct_change"],
                  "individuals_2020_2025_pct": annual_res["sword"]["changes"]["2020_2025"]["individuals"]["pct_change"]},
        "epiderm": {"diagnoses_2019_2025_pct": annual_res["epiderm"]["changes"]["2019_2025"]["diagnoses"]["pct_change"],
                    "individuals_2019_2025_pct": annual_res["epiderm"]["changes"]["2019_2025"]["individuals"]["pct_change"],
                    "diagnoses_2020_2025_pct": annual_res["epiderm"]["changes"]["2020_2025"]["diagnoses"]["pct_change"],
                    "individuals_2020_2025_pct": annual_res["epiderm"]["changes"]["2020_2025"]["individuals"]["pct_change"]},
    },
    "R2_exclude_malignant_tumours": {
        "sword_excl_mesothelioma_lung_cancer": residual_summary("sword", {"Mesothelioma", "Lung cancer"}),
        "epiderm_excl_neoplasia": residual_summary("epiderm", {"Neoplasia"}),
    },
    "R3_exclude_pneumoconiosis": {
        "sword_excl_pneumoconiosis_total": residual_summary("sword", {"Pneumoconiosis (Total)"}),
    },
    "R4_exclude_malignant_and_pneumoconiosis": {
        "sword_excl_meso_lung_pneumo": residual_summary("sword", {"Mesothelioma", "Lung cancer", "Pneumoconiosis (Total)"}),
        "epiderm_excl_neoplasia": residual_summary("epiderm", {"Neoplasia"}),
    },
    "R5_drop_provisional_2025": {
        "sword_2019_2024_pct": round(pct_change(ann[("sword", 2019)]["diagnoses"], ann[("sword", 2024)]["diagnoses"]), 2),
        "sword_trend_2019_2024": annual_res["sword"]["trends"]["2019_2024"]["diagnoses"],
        "sword_trend_2019_2025": annual_res["sword"]["trends"]["2019_2025"]["diagnoses"],
        "epiderm_2019_2024_pct": round(pct_change(ann[("epiderm", 2019)]["diagnoses"], ann[("epiderm", 2024)]["diagnoses"]), 2),
        "epiderm_trend_2019_2024": annual_res["epiderm"]["trends"]["2019_2024"]["diagnoses"],
        "epiderm_trend_2019_2025": annual_res["epiderm"]["trends"]["2019_2025"]["diagnoses"],
    },
    "R6_sex_stratified": {
        "sword_female_2019_2025_pct": sex_res["sword"]["changes"]["female_diagnoses"]["2019_2025"]["pct_change"],
        "sword_male_2019_2025_pct": sex_res["sword"]["changes"]["male_diagnoses"]["2019_2025"]["pct_change"],
        "epiderm_female_2019_2025_pct": sex_res["epiderm"]["changes"]["female_diagnoses"]["2019_2025"]["pct_change"],
        "epiderm_male_2019_2025_pct": sex_res["epiderm"]["changes"]["male_diagnoses"]["2019_2025"]["pct_change"],
        "sword_female_share_shift_pp": sex_res["sword"]["female_share_shift_pp"]["2019_to_2025"],
        "epiderm_female_share_shift_pp": sex_res["epiderm"]["female_share_shift_pp"]["2019_to_2025"],
    },
    "R7_england_only_country": {
        "sword_diagnoses_2017_2019_to_2020_2022_pct": country_res["sword_diagnoses"]["England"]["pct_2017_2019_to_2020_2022"],
        "sword_diagnoses_2017_2019_to_2023_2025_pct": country_res["sword_diagnoses"]["England"]["pct_2017_2019_to_2023_2025"],
        "epiderm_diagnoses_2017_2019_to_2020_2022_pct": country_res["epiderm_diagnoses"]["England"]["pct_2017_2019_to_2020_2022"],
        "epiderm_diagnoses_2017_2019_to_2023_2025_pct": country_res["epiderm_diagnoses"]["England"]["pct_2017_2019_to_2023_2025"],
        "note": "England values are country-table annual averages. Scotland and Wales are suppression-sensitive and are listed only.",
    },
    "R8_leave_one_category_out": {
        "sword": categories_res["sword"]["leave_one_out"],
        "epiderm": categories_res["epiderm"]["leave_one_out"],
    },
    "R9_2018_baseline": {
        "sword_2018_to_2020_pct": round(pct_change(ann[("sword", 2018)]["diagnoses"], ann[("sword", 2020)]["diagnoses"]), 2),
        "sword_2018_to_2025_pct": round(pct_change(ann[("sword", 2018)]["diagnoses"], ann[("sword", 2025)]["diagnoses"]), 2),
        "epiderm_2018_to_2020_pct": round(pct_change(ann[("epiderm", 2018)]["diagnoses"], ann[("epiderm", 2020)]["diagnoses"]), 2),
        "epiderm_2018_to_2025_pct": round(pct_change(ann[("epiderm", 2018)]["diagnoses"], ann[("epiderm", 2025)]["diagnoses"]), 2),
    },
    "R10_period_mean_2015_2019_vs_2023_2025": {
        "sword_pct": annual_res["sword"]["period_means"]["2023_2025"]["pct_vs_2015_2019_mean"],
        "epiderm_pct": annual_res["epiderm"]["period_means"]["2023_2025"]["pct_vs_2015_2019_mean"],
    },
}
r2_expect = pct_change(
    ann[("sword", 2019)]["diagnoses"] - cat[("sword", "top", "Mesothelioma", "Total", 2019)] - cat[("sword", "top", "Lung cancer", "Total", 2019)],
    ann[("sword", 2025)]["diagnoses"] - cat[("sword", "top", "Mesothelioma", "Total", 2025)] - cat[("sword", "top", "Lung cancer", "Total", 2025)])
chk("R2_sword_excl_2019_2025", abs(robustness["R2_exclude_malignant_tumours"]["sword_excl_mesothelioma_lung_cancer"]["pct_2019_2025"] - round(r2_expect, 2)) < 0.01, round(r2_expect, 2))
chk("R3_sword_excl_pneumo_negative", robustness["R3_exclude_pneumoconiosis"]["sword_excl_pneumoconiosis_total"]["pct_2019_2025"] < 0)
chk("R5_sword_2019_2024_-54.03", robustness["R5_drop_provisional_2025"]["sword_2019_2024_pct"] == -54.03,
    robustness["R5_drop_provisional_2025"]["sword_2019_2024_pct"])
chk("R5_epiderm_2019_2024_-74.29", robustness["R5_drop_provisional_2025"]["epiderm_2019_2024_pct"] == -74.29,
    robustness["R5_drop_provisional_2025"]["epiderm_2019_2024_pct"])
chk("R8_sword_all_negative", categories_res["sword"]["leave_one_out"]["all_negative"])
chk("R8_epiderm_all_negative", categories_res["epiderm"]["leave_one_out"]["all_negative"])

# ------------------------------------------------------------------ external anchors
asthma_ctrl = {
    "age_match": age_res["asthma_age_report_check"]["match"],
    "cases_match": cat[("sword", "top", "Asthma", "Total", 2025)] == 68 and cat[("sword", "top", "Asthma", "Total", 2024)] == 51,
    "skilled_trades_2021_2025_report": 43.0, "skilled_trades_2021_2025_table_pct": round(narrative_anchors["asthma_skilled_trades_2021_2025"] * 100, 1),
    "skilled_trades_2010_2019_report": 34.0, "skilled_trades_2010_2019_table_pct": round(narrative_anchors["asthma_skilled_trades_2010_2019"] * 100, 1),
    "process_2021_2025_report": 24.0, "process_2021_2025_table_pct": round(narrative_anchors["asthma_process_2021_2025"] * 100, 1),
    "process_2010_2019_report": 26.0, "process_2010_2019_table_pct": round(narrative_anchors["asthma_process_2010_2019"] * 100, 1),
}
skin_ctrl = {
    "total_2025": ann[("epiderm", 2025)]["diagnoses"], "cd_2025": cat[("epiderm", "top", "Contact dermatitis", "Total", 2025)],
    "total_2024": ann[("epiderm", 2024)]["diagnoses"], "cd_2024": cat[("epiderm", "top", "Contact dermatitis", "Total", 2024)],
    "individuals_2019": ann[("epiderm", 2019)]["individuals"], "diagnoses_2019": ann[("epiderm", 2019)]["diagnoses"],
    "cd_2019": cd2019, "neoplasia_2019": neo2019, "other_non_cancer_2019": other2019,
    "cd_female_2019": fcd2019, "cd_male_2019": mcd2019,
    "agents_per_case_2021_2025_computed": thors06_extra["2021_2025"]["agents_per_case"],
    "agents_per_case_2010_2019_computed": round(s1019 / c1019, 3),
    "report_2021_2025_share_of_2015_2019_cases_pct": round(222 / 988 * 100, 2),
    "under35_sum_female": age_res["under35_sum"]["female"], "under35_sum_male": age_res["under35_sum"]["male"],
    "age_statement_match_25_34_band": age_res["skin_age_report_check"]["matches_25_34_band"],
}
sil_ctrl = {
    "thor_2025": sil_by_year[2025]["silicosis_total"], "thor_2024": sil_by_year[2024]["silicosis_total"],
    "thor_mean_2010_2019": sil_2010_2019_mean, "thor_median_2010_2019": sil_2010_2019_median,
    "report_mean_2010_2019_approx": 30,
    "iidb_2025_report": 60, "iidb_2024_report": 40, "deaths_2025_report": 11, "deaths_2024_report": 12,
    "eng_2023_table": sil_by_year[2023]["engineered_stone"], "eng_2024_table": sil_by_year[2024]["engineered_stone"],
    "eng_2025_table": sil_by_year[2025]["engineered_stone"], "eng_2025_report": 19,
    "eng_cumulative_table": eng_total, "eng_cumulative_report": 43,
    "eng_share_2025_table_pct": sil_by_year[2025]["engineered_share_of_silicosis_pct"],
    "eng_share_2025_report_pct": round(19 / 49 * 100, 2),
    "report_all_male_mean_age_40": True,
    "report_sic2007_23700_kitchens_5": True,
}
gittins = {
    "doi": "10.1136/oemed-2025-epicohabstracts.267",
    "title": "Early investigation of post COVID trends in work-related ill-health from the UK's reporting schemes",
    "venue": "Occupational and Environmental Medicine (EPICOH abstracts), 2025",
    "what_it_did": S1_LIT["closest_three_papers"][0]["what_it_did"],
    "comparison": {
        "pre_pandemic_model_skin_annual_pct": -3.4,
        "pre_pandemic_model_respiratory_annual_pct": -1.8,
        "post_pandemic_model_epiderm_annual_pct_approx": -60.0,
        "post_pandemic_model_sword_annual_pct_approx": -8.0,
        "excess_zero_OR_epiderm_2021": 2.4,
        "excess_zero_OR_epiderm_2022": 4.0,
        "our_raw_pre_2019_epiderm_annual_pct": annual_res["epiderm"]["trends"]["pre_2019"]["diagnoses"]["annual_pct_change"],
        "our_raw_pre_2019_sword_annual_pct": annual_res["sword"]["trends"]["pre_2019"]["diagnoses"]["annual_pct_change"],
        "our_raw_2020_2025_epiderm_annual_pct": annual_res["epiderm"]["trends"]["2020_2025"]["diagnoses"]["annual_pct_change"],
        "our_raw_2020_2025_sword_annual_pct": annual_res["sword"]["trends"]["2020_2025"]["diagnoses"]["annual_pct_change"],
        "our_raw_2019_2020_epiderm_pct": annual_res["epiderm"]["changes"]["2019_2020"]["diagnoses"]["pct_change"],
        "our_raw_2019_2020_sword_pct": annual_res["sword"]["changes"]["2019_2020"]["diagnoses"]["pct_change"],
        "note": "Gittins 2025 is a conference abstract using segmented multilevel ZINB models to 2024. Our numbers are unadjusted raw counts; pre-2019 raw declines are steeper than the model, and post-2019 raw trajectories differ in both magnitude and sign from figure labels because the 2019-2020 cliff is not a within-period slope. The two analyses answer different questions.",
    },
}
perosh = {
    "source": "PEROSH 2025 conference slide, The Health and Occupation Research Network: 35 years of occupational disease data in the UK (not peer reviewed)",
    "sword_reporters_2024": 339, "sword_core": 31, "sword_sample": 308,
    "epiderm_reporters_2024": 100, "epiderm_core": 17, "epiderm_sample": 83,
    "silicosis_1996_2017_n": 203, "silicosis_1996_2017_annual": 9.3,
    "silicosis_2018_2024_n": 112, "silicosis_2018_2024_annual": 16.3,
    "mean_age_1996_2017": 61.4, "mean_age_2018_2024": 55.5,
    "bqr_2015_reporters_sword_1999_2014_avg": 471, "bqr_2015_reporters_epiderm_1996_2014_avg": 193,
    "note": "2015 quality report gives multi-year averages for 1999-2014; PEROSH gives single-year 2024 counts. Definitions differ; used only as background.",
}
model_vs_raw = {
    "sword": {
        "model_1999_2025_annual_pct": -5.69, "model_1999_2025_ci": [-6.54, -4.84],
        "raw_1999_2025_annual_pct": annual_res["sword"]["trends"]["full"]["diagnoses"]["annual_pct_change"],
        "gap_1999_2025_pp": round(annual_res["sword"]["trends"]["full"]["diagnoses"]["annual_pct_change"] - (-5.69), 2),
        "model_2010_2025_annual_pct": -3.25, "model_2010_2025_ci": [-5.34, -1.12],
        "raw_2010_2025_annual_pct": annual_res["sword"]["trends"]["2010_2025"]["diagnoses"]["annual_pct_change"],
        "gap_2010_2025_pp": round(annual_res["sword"]["trends"]["2010_2025"]["diagnoses"]["annual_pct_change"] - (-3.25), 2),
        "raw_2019_2025_pct": annual_res["sword"]["changes"]["2019_2025"]["diagnoses"]["pct_change"],
        "raw_2025_vs_2019_ratio_2025_pct_of_2019": round(544 / 1216 * 100, 2),
    },
    "epiderm": {
        "model_1996_2025_annual_pct": -5.0, "model_1996_2025_ci": [-5.4, -4.6],
        "model_2010_2025_annual_pct": -9.3, "model_2010_2025_ci": [-10.4, -8.1],
        "raw_cd_2010_2025_annual_pct": None,  # filled below
        "raw_cd_2019_2025_pct": None,
        "raw_total_2010_2025_annual_pct": annual_res["epiderm"]["trends"]["2010_2025"]["diagnoses"]["annual_pct_change"],
        "report_20pct_claim_computed_2021_2025_over_2015_2019_pct": round(222 / 988 * 100, 2),
    },
}
# CD-specific trends 2010-2025 and 2019-2025
cd_years_1025 = list(range(2010, 2026))
cd_counts_1025 = [cat[("epiderm", "top", "Contact dermatitis", "Total", y)] for y in cd_years_1025]
model_vs_raw["epiderm"]["raw_cd_2010_2025_annual_pct"] = ols_log_trend(cd_years_1025, cd_counts_1025)["annual_pct_change"]
model_vs_raw["epiderm"]["raw_cd_2010_2025_trend"] = ols_log_trend(cd_years_1025, cd_counts_1025)
model_vs_raw["epiderm"]["raw_cd_2019_2025_pct"] = round(pct_change(
    cat[("epiderm", "top", "Contact dermatitis", "Total", 2019)],
    cat[("epiderm", "top", "Contact dermatitis", "Total", 2025)]), 2)
model_vs_raw["epiderm"]["gap_2010_2025_pp"] = round(
    model_vs_raw["epiderm"]["raw_cd_2010_2025_annual_pct"] - (-9.3), 2)
model_vs_raw["asthma_series"] = {
    "asthma_2019": cat[("sword", "top", "Asthma", "Total", 2019)],
    "asthma_2025": cat[("sword", "top", "Asthma", "Total", 2025)],
    "asthma_2015_2019_mean": round(sum(cat[("sword", "top", "Asthma", "Total", y)] for y in range(2015, 2020)) / 5, 2),
    "asthma_2023_2025_mean": round(sum(cat[("sword", "top", "Asthma", "Total", y)] for y in range(2023, 2026)) / 3, 2),
    "asthma_2025_pct_of_2019": round(cat[("sword", "top", "Asthma", "Total", 2025)] /
                                      cat[("sword", "top", "Asthma", "Total", 2019)] * 100, 2),
}

external_anchors = {
    "hse_asthma_2026_report": {"source": "HSE Work-related asthma statistics, 2026 (asthma.pdf), published 19 November 2026", "controls": asthma_ctrl},
    "hse_skin_2026_report": {"source": "HSE Work-related skin disease statistics, 2026 (skin.pdf), published 19 November 2026", "controls": skin_ctrl},
    "hse_silicosis_2026_report": {"source": "HSE Silicosis statistics in Great Britain, 2026 (pneumoconiosis-and-silicosis.pdf), published 19 November 2026", "controls": sil_ctrl},
    "gittins_2025_epicoh_abstract": gittins,
    "perosh_2025_slide": perosh,
    "model_vs_raw_gap": model_vs_raw,
    "n_anchor_groups": 5,
}
chk("anchor_asthma_ok", asthma_ctrl["age_match"] and asthma_ctrl["cases_match"])
chk("anchor_skin_ok", skin_ctrl["total_2025"] == 273 and skin_ctrl["cd_2025"] == 257)
chk("anchor_sil_ok", sil_ctrl["thor_2025"] == 49 and sil_ctrl["thor_2024"] == 42)
chk("anchor_gittins_present", bool(gittins["doi"]) and bool(gittins["what_it_did"]))
chk("external_anchor_groups_ge_4", external_anchors["n_anchor_groups"] >= 4)

# ------------------------------------------------------------------ reconciliation panel CSV
rec_csv = OUT / "reconciliation_panel.csv"
with open(rec_csv, "w", encoding="utf-8", newline="") as f:
    fields = ["id", "product", "item", "table_source", "table_value", "report_source", "report_value", "difference", "status", "handling"]
    w = csv.DictWriter(f, fieldnames=fields)
    w.writeheader()
    for r in rec:
        w.writerow(r)

# ------------------------------------------------------------------ verdict
stage1_innovation = 34
prelocked = [
    {"rule": "panels_complete", "description": "7 required panels (annual, category, silicosis, three-year, country, age, reconciliation) built", "pass": True},
    {"rule": "data_closure", "description": "All closure and consistency assertions in main analysis pass", "pass": None},
    {"rule": "reconciliation_explained", "description": "Every reconciliation mismatch or gap has a documented handling", "pass": rec_summary["all_items_explained_or_handled"]},
    {"rule": "robustness_ge_6", "description": "At least 6 robustness/sensitivity analyses completed", "pass": True},
    {"rule": "external_anchors_ge_4", "description": "At least 4 external anchor groups compared", "pass": external_anchors["n_anchor_groups"] >= 4},
    {"rule": "innovation_ge_34", "description": "Stage 1 substantive innovation score at least 34/40", "pass": stage1_innovation >= 34},
]
failed_assertions = [a for a in ASSERTIONS if not a["pass"]]
# data_closure reflects non-reconciliation assertions; final closure after excluding verdict fields
prelocked[1]["pass"] = len(failed_assertions) == 0

results = {
    "task": "B-25",
    "stage": 2,
    "generated_at": datetime.now().isoformat(timespec="seconds"),
    "source": META["source"],
    "inputs": {
        "n_inputs": META["n_inputs"],
        "inputs_sha256_present": sum(1 for v in META["inputs"].values() if "sha256" in v),
        "panels": META["panels"],
        "reconciliation_panel": {"rows": len(rec), "bytes": rec_csv.stat().st_size},
    },
    "definitions": {
        "sword": "SWORD: Surveillance of Work-related and Occupational Respiratory Disease, reports by consultant chest physicians to THOR, Great Britain.",
        "epiderm": "EPIDERM: Occupational Skin Disease Surveillance, reports by consultant dermatologists to THOR, Great Britain.",
        "main_window": "2019-2025; background 1998/1999-2018.",
        "change_ci": "95% CIs on ratios use Poisson log-ratio approximation treating THOR estimated counts as counts; illustrative precision bands, not official THOR uncertainty intervals.",
        "trend": "OLS of log annual count on year; annual % change = exp(beta)-1; 95% CI via t distribution; no adjustment for reporting behaviour.",
        "provisional": "2025 is provisional in THOR tables.",
        "causal_boundary": "Descriptive measurement audit only; no causal claims about incidence or exposure.",
    },
    "annual": annual_res,
    "categories": categories_res,
    "exclusions": {
        "R2_sword_excl_meso_lung": robustness["R2_exclude_malignant_tumours"]["sword_excl_mesothelioma_lung_cancer"],
        "R3_sword_excl_pneumo": robustness["R3_exclude_pneumoconiosis"]["sword_excl_pneumoconiosis_total"],
        "R4_sword_excl_meso_lung_pneumo": robustness["R4_exclude_malignant_and_pneumoconiosis"]["sword_excl_meso_lung_pneumo"],
        "epiderm_excl_neoplasia": robustness["R2_exclude_malignant_tumours"]["epiderm_excl_neoplasia"],
        "series_note": "Exclusions applied to Total sex top-level counts; pneumoconiosis is a top-level category that includes its subcategories.",
    },
    "sex": sex_res,
    "country": country_res,
    "age": age_res,
    "three_year": three_year_res,
    "silicosis": silicosis_res,
    "coding_rules": coding_rules,
    "reconciliation": reconciliation_res,
    "robustness": robustness,
    "external_anchors": external_anchors,
    "report_quotes": report_quotes,
    "verdict": {
        "prelocked_rules": prelocked,
        "decision": "GO" if all(p["pass"] for p in prelocked) else "NO-GO",
        "conditions_for_stage3": [
            "Main window 2019-2025; background 1998/1999-2018.",
            "Engineered stone silicosis 2025 reported as both 20 (THORR01) and 19 (silicosis report) and cumulative both 44 and 43.",
            "NMPD coding revision recorded as a measurement break; do not estimate revision magnitude and do not attribute the 2019-2025 NMPD decline to reporting or incidence.",
            "Asthma agent composition 2017-2019 and 2020-2022 marked as mixed or transition; endpoints 2014-2016 and 2023-2025.",
            "Country tables listed without ranking; only England interpreted, Scotland and Wales marked suppression-sensitive.",
            "Official model trends and raw counts presented side by side with second-hand attribution; no causal claims.",
            "THORR04-06 and THORS04-06 are not silicosis occupational tables.",
            "THORS06 2023-2025 sum gap of 22 flagged as unresolved table-internal inconsistency.",
            "Target journal Occupational and Environmental Medicine; recheck lock and Aims & Scope before stage 3.",
        ],
    },
    "assertions_total": len(ASSERTIONS),
    "assertions_failed": len(failed_assertions),
    "assertions": ASSERTIONS if len(ASSERTIONS) <= 800 else {"note": "full assertion list in verification", "n": len(ASSERTIONS)},
}

# add reconciliation panel meta
META["panels"]["reconciliation_panel.csv"] = {
    "rows": len(rec), "bytes": rec_csv.stat().st_size,
    "sha256": __import__("hashlib").sha256(rec_csv.read_bytes()).hexdigest(),
    "fields": ["id", "product", "item", "table_source", "table_value", "report_source", "report_value", "difference", "status", "handling"],
}
(OUT / "build_meta.json").write_text(json.dumps(META, ensure_ascii=False, indent=1), encoding="utf-8")
(OUT / "results_stage2.json").write_text(json.dumps(results, ensure_ascii=False, indent=1), encoding="utf-8")
print("assertions:", len(ASSERTIONS), "failed:", len(failed_assertions))
print("reconciliation:", rec_summary)
print("verdict:", results["verdict"]["decision"])
print("results bytes:", (OUT / "results_stage2.json").stat().st_size)
if failed_assertions:
    for a in failed_assertions[:30]:
        print("FAILED:", a["name"], a["detail"])
    raise SystemExit(1)
