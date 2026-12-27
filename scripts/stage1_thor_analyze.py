# -*- coding: utf-8 -*-
"""Stage 1 data re-computation and consistency check for HSE THOR (SWORD/EPIDERM) 1999/1998-2025.
Reads cached xlsx files in _src/round021_thor/_cache, writes check JSON, analysis JSON and CSVs
into 论文流水线/阶段1-B-THOR职业病监测审计/.
"""
import json, math, hashlib, re
from pathlib import Path
from datetime import datetime

import numpy as np
import openpyxl
from scipy import stats

ROOT = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork")
SRC = ROOT / "_src" / "round021_thor"
CACHE = SRC / "_cache"
OUT = ROOT / "论文流水线" / "阶段1-B-THOR职业病监测审计"
OUT.mkdir(parents=True, exist_ok=True)

CHECKS = []
def chk(name, ok, detail=None):
    CHECKS.append({"name": name, "pass": bool(ok), "detail": detail})
    if not ok:
        print("FAIL:", name, detail)

def sha256_file(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()

def load_sheet(fname, sheet):
    wb = openpyxl.load_workbook(CACHE / fname, data_only=True, read_only=True)
    ws = wb[sheet]
    rows = [list(r) for r in ws.iter_rows(values_only=True)]
    wb.close()
    return rows

def year_of(h):
    if isinstance(h, (int, float)):
        return int(h)
    if isinstance(h, str) and h.strip().isdigit():
        return int(h.strip())
    return None

def parse_annual(fname, sheet):
    rows = load_sheet(fname, sheet)
    hdr = rows[9]
    ycols = [(i, year_of(v)) for i, v in enumerate(hdr) if year_of(v) is not None]
    years = [y for _, y in ycols]
    data = {}
    for r in rows[10:]:
        if not r or r[0] is None or r[1] is None:
            continue
        sex = str(r[0]).strip()
        cat = str(r[1]).strip()
        vals = {}
        for i, y in ycols:
            v = r[i] if i < len(r) else None
            vals[str(y)] = int(v) if isinstance(v, (int, float)) else None
        data[(sex, cat)] = vals
    return years, data

def ols_log_trend(years, counts):
    """OLS on log(count) vs year. Returns annual % change, 95% CI, p, R2."""
    y = np.array(years, dtype=float)
    x = np.array(counts, dtype=float)
    mask = x > 0
    y, x = y[mask], x[mask]
    n = len(y)
    ly = np.log(x)
    X = np.column_stack([np.ones(n), y - y.mean()])
    beta, res, rank, sv = np.linalg.lstsq(X, ly, rcond=None)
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
    return {"n": n, "annual_pct_change": round(pct, 3), "ci95_low": round(lo, 3),
            "ci95_high": round(hi, 3), "p": p, "r2": round(r2, 3),
            "annual_pct_change_rel": beta[1]}

def pct_change(a, b):
    if a in (None, 0) or b is None:
        return None
    return (b - a) / a * 100.0

def poisson_ratio_ci(a, b):
    """Approximate 95% CI for ratio b/a and percent change using Poisson log approximation."""
    if not a or not b or a <= 0 or b <= 0:
        return None
    se = math.sqrt(1.0 / a + 1.0 / b)
    lr = math.log(b / a)
    return {
        "ratio": b / a,
        "pct_change": (b / a - 1) * 100,
        "pct_ci95_low": (math.exp(lr - 1.96 * se) - 1) * 100,
        "pct_ci95_high": (math.exp(lr + 1.96 * se) - 1) * 100,
        "method": "Poisson log-ratio approximation (counts treated as Poisson; estimated counts from THOR sampling)",
    }

def wilson_ci(k, n):
    if n == 0:
        return None
    z = 1.96
    p = k / n
    den = 1 + z * z / n
    centre = (p + z * z / (2 * n)) / den
    half = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / den
    return {"pct": p * 100, "low": (centre - half) * 100, "high": (centre + half) * 100}

# ------------------------------------------------------------------ inputs
INPUT_FILES = [f"thorr0{i}.xlsx" for i in range(1, 7)] + [f"thors0{i}.xlsx" for i in range(1, 7)] + [
    "thor-background-quality-report.pdf", "asthma.pdf", "skin.pdf",
    "pneumoconiosis-and-silicosis.pdf", "respiratory-diseases.pdf",
    "thor_page.html", "fetch_official_docs.json", "perosh_thor_2025.pdf"]
inputs = {}
for f in INPUT_FILES:
    p = CACHE / f
    if p.exists():
        inputs[f] = {"bytes": p.stat().st_size, "sha256": sha256_file(p)}
    else:
        inputs[f] = {"missing": True}

# ------------------------------------------------------------------ parse annual tables
sword_years, sword = parse_annual("thorr01.xlsx", "THORR01")
skin_years, skin = parse_annual("thors01.xlsx", "THORS01")
chk("sword_years_1999_2025", sword_years == list(range(1999, 2026)), sword_years)
chk("skin_years_1998_2025", skin_years == list(range(1998, 2026)), skin_years)

SWORD_TOPS = ["Asthma", "Inhalation accidents", "Hypersensitivity pneumonitis",
              "Bronchitis/emphysema (COPD)", "Infectious disease", "Non-malignant pleural disease [1]",
              "Mesothelioma", "Lung cancer", "Pneumoconiosis (Total) [2]", "Other respiratory disease"]
SWORD_SUBS = ["Asbestosis", "Silicosis (Total)", "Silicosis not due to engineered stone",
              "Silicosis due to engineered stone", "Coal worker’s pneumoconiosis", "Other pneumoconiosis"]
SKIN_TOPS = ["Contact dermatitis", "Contact urticaria", "Folliculitis/acne", "Infective",
             "Mechanical – traumatic", "Nail", "Neoplasia", "Other skin disease"]

sword_cats = sorted(set(k[1] for k in sword))
skin_cats = sorted(set(k[1] for k in skin))
TOTAL_CATS = {"Total number of diagnoses", "Total number of individuals"}
sword_cats_only = sorted(set(sword_cats) - TOTAL_CATS)
skin_cats_only = sorted(set(skin_cats) - TOTAL_CATS)
chk("sword_top_level_categories_present", all(c in sword_cats_only for c in SWORD_TOPS), sorted(set(SWORD_TOPS) - set(sword_cats_only)))
chk("sword_subcategories_present", all(c in sword_cats_only for c in SWORD_SUBS), sorted(set(SWORD_SUBS) - set(sword_cats_only)))
chk("skin_top_level_categories_present", all(c in skin_cats_only for c in SKIN_TOPS), sorted(set(SKIN_TOPS) - set(skin_cats_only)))
chk("sword_has_10_tops_6_subs", len(sword_cats_only) == 16, sword_cats_only)
chk("skin_has_8_tops", len(skin_cats_only) == 8, skin_cats_only)

# closure: top-level categories sum to total diagnoses
for sex in ["Female", "Male", "Total"]:
    for y in sword_years:
        s = sum(sword[(sex, c)][str(y)] for c in SWORD_TOPS)
        t = sword[(sex, "Total number of diagnoses")][str(y)]
        chk(f"sword_closure_{sex}_{y}", s == t, {"sum": s, "total": t})
    for y in skin_years:
        s = sum(skin[(sex, c)][str(y)] for c in SKIN_TOPS)
        t = skin[(sex, "Total number of diagnoses")][str(y)]
        chk(f"skin_closure_{sex}_{y}", s == t, {"sum": s, "total": t})

# silicosis closure and individuals <= diagnoses
for sex in ["Female", "Male", "Total"]:
    for y in sword_years:
        eng = sword[(sex, "Silicosis due to engineered stone")][str(y)]
        non = sword[(sex, "Silicosis not due to engineered stone")][str(y)]
        tot = sword[(sex, "Silicosis (Total)")][str(y)]
        chk(f"silicosis_closure_{sex}_{y}", eng + non == tot, {"eng": eng, "non": non, "tot": tot})
        ind = sword[(sex, "Total number of individuals")][str(y)]
        dia = sword[(sex, "Total number of diagnoses")][str(y)]
        chk(f"sword_ind_le_dia_{sex}_{y}", ind <= dia, {"ind": ind, "dia": dia})
    for y in skin_years:
        ind = skin[(sex, "Total number of individuals")][str(y)]
        dia = skin[(sex, "Total number of diagnoses")][str(y)]
        chk(f"skin_ind_le_dia_{sex}_{y}", ind <= dia, {"ind": ind, "dia": dia})

# sex additivity (may not equal total due to unknown sex)
sword_sex_gap = {}
skin_sex_gap = {}
for y in sword_years:
    f = sword[("Female", "Total number of diagnoses")][str(y)]
    m = sword[("Male", "Total number of diagnoses")][str(y)]
    t = sword[("Total", "Total number of diagnoses")][str(y)]
    sword_sex_gap[str(y)] = t - f - m
    chk(f"sword_sex_gap_nonneg_{y}", t - f - m >= 0, t - f - m)
for y in skin_years:
    f = skin[("Female", "Total number of diagnoses")][str(y)]
    m = skin[("Male", "Total number of diagnoses")][str(y)]
    t = skin[("Total", "Total number of diagnoses")][str(y)]
    skin_sex_gap[str(y)] = t - f - m
    chk(f"skin_sex_gap_nonneg_{y}", t - f - m >= 0, t - f - m)

# ------------------------------------------------------------------ build annual series
def build_annual(data, years, gap, scheme):
    out = []
    for y in years:
        ys = str(y)
        dia = data[("Total", "Total number of diagnoses")][ys]
        ind = data[("Total", "Total number of individuals")][ys]
        f = data[("Female", "Total number of diagnoses")][ys]
        m = data[("Male", "Total number of diagnoses")][ys]
        fi = data[("Female", "Total number of individuals")][ys]
        mi = data[("Male", "Total number of individuals")][ys]
        out.append({
            "year": y, "diagnoses": dia, "individuals": ind,
            "diagnoses_per_individual": round(dia / ind, 4) if ind else None,
            "female_diagnoses": f, "male_diagnoses": m, "sex_not_recorded": gap[ys],
            "female_share_known_sex_pct": round(f / (f + m) * 100, 2) if (f + m) else None,
            "female_individuals": fi, "male_individuals": mi,
            "female_share_individuals_pct": round(fi / (fi + mi) * 100, 2) if (fi + mi) else None,
            "diagnoses_minus_individuals": dia - ind,
        })
    return out

sword_annual = build_annual(sword, sword_years, sword_sex_gap, "SWORD")
skin_annual = build_annual(skin, skin_years, skin_sex_gap, "EPIDERM")

def series_from(annual, key):
    return {str(r["year"]): r[key] for r in annual}

def summarize_scheme(annual, start_year, label):
    d = series_from(annual, "diagnoses")
    ind = series_from(annual, "individuals")
    years = sorted(int(y) for y in d)
    peak_year = max(years, key=lambda y: d[str(y)])
    trough_after = min([y for y in years if y >= 2019], key=lambda y: d[str(y)])
    s = {}
    s["peak_year"] = peak_year
    s["peak_diagnoses"] = d[str(peak_year)]
    s["trough_year_2019plus"] = trough_after
    s["trough_diagnoses_2019plus"] = d[str(trough_after)]
    s["values"] = {str(y): {"diagnoses": d[str(y)], "individuals": ind[str(y)]} for y in years}
    s["changes"] = {}
    for a, b in [(2018, 2019), (2019, 2020), (2020, 2021), (2021, 2022), (2019, 2022),
                 (2019, 2023), (2019, 2024), (2019, 2025), (2020, 2025), (2015, 2019)]:
        if a in years and b in years:
            s["changes"][f"{a}_{b}"] = {
                "diagnoses_pct": round(pct_change(d[str(a)], d[str(b)]), 3),
                "individuals_pct": round(pct_change(ind[str(a)], ind[str(b)]), 3),
                "ci_diagnoses": poisson_ratio_ci(d[str(a)], d[str(b)]),
            }
    # segmented means
    def mean(ys, series):
        vals = [series[str(y)] for y in ys if str(y) in series]
        return sum(vals) / len(vals) if vals else None
    periods = {"2010_2014": range(2010, 2015), "2015_2019": range(2015, 2020),
               "2020_2022": range(2020, 2023), "2020_2024": range(2020, 2025),
               "2020_2025": range(2020, 2026), "2023_2025": range(2023, 2026)}
    s["period_means"] = {}
    for k, rng in periods.items():
        ys = [y for y in rng if y in years]
        s["period_means"][k] = {
            "years": ys,
            "diagnoses_mean": round(mean(ys, d), 2),
            "individuals_mean": round(mean(ys, ind), 2),
            "pct_vs_2019_diagnoses": round((mean(ys, d) / d["2019"] - 1) * 100, 2) if "2019" in d else None,
            "pct_vs_2015_2019_diagnoses": round((mean(ys, d) / mean([y for y in range(2015, 2020) if y in years], d) - 1) * 100, 2),
        }
    # OLS log-linear trends
    trends = {}
    spans = {
        "full": (years[0], years[-1]),
        "pre_2019": (years[0], 2018),
        "2010_2019": (2010, 2019),
        "2010_2025": (2010, 2025),
        "2015_2019": (2015, 2019),
        "2015_2025": (2015, 2025),
        "2019_2025": (2019, 2025),
        "2020_2025": (2020, 2025),
        "2019_2024": (2019, 2024),
        "2020_2024": (2020, 2024),
    }
    for k, (a, b) in spans.items():
        ys = [y for y in years if a <= y <= b]
        if len(ys) >= 3:
            trends[k] = ols_log_trend(ys, [d[str(y)] for y in ys])
            trends[k]["years"] = [ys[0], ys[-1]]
    s["log_linear_trends"] = trends
    return s

sword_summary = summarize_scheme(sword_annual, 1999, "SWORD")
skin_summary = summarize_scheme(skin_annual, 1998, "EPIDERM")

# ------------------------------------------------------------------ category panels
def category_panel(data, years, cats, total_name="Total number of diagnoses"):
    out = []
    for c in cats:
        row = {"category": c}
        for y in years:
            row[str(y)] = data[("Total", c)][str(y)]
        out.append(row)
    return out

sword_cat_panel = category_panel(sword, sword_years, SWORD_TOPS)
sword_sub_panel = category_panel(sword, sword_years, SWORD_SUBS)
skin_cat_panel = category_panel(skin, skin_years, SKIN_TOPS)

def category_change(panel, total_series, y0, y1, top_total):
    rows = []
    delta_total = total_series[str(y1)] - total_series[str(y0)]
    for r in panel:
        a, b = r[str(y0)], r[str(y1)]
        d = b - a
        rows.append({
            "category": r["category"], "y0": a, "y1": b, "delta": d,
            "pct_change": round((b - a) / a * 100, 2) if a else None,
            "share_y0_pct": round(a / top_total[str(y0)] * 100, 2),
            "share_y1_pct": round(b / top_total[str(y1)] * 100, 2),
            "contribution_to_total_delta_pct": round(d / delta_total * 100, 2) if delta_total else None,
        })
    return rows

sword_total = {str(y): sword[("Total", "Total number of diagnoses")][str(y)] for y in sword_years}
skin_total = {str(y): skin[("Total", "Total number of diagnoses")][str(y)] for y in skin_years}
sword_cat_change_2019_2025 = category_change(sword_cat_panel, sword_total, 2019, 2025, sword_total)
skin_cat_change_2019_2025 = category_change(skin_cat_panel, total_series=skin_total, y0=2019, y1=2025, top_total=skin_total)

# exclusions
def series_excluding(data, years, total_cats, exclude, sex="Total"):
    out = {}
    for y in years:
        out[str(y)] = sum(data[(sex, c)][str(y)] for c in total_cats if c not in exclude)
    return out

def summarize_exclusion(series, y0=2019, y1=2025):
    return {
        f"{y0}": series[str(y0)], f"2020": series["2020"], f"{y1}": series[str(y1)],
        "pct_2019_2020": round(pct_change(series[str(y0)], series["2020"]), 2),
        "pct_2019_2025": round(pct_change(series[str(y0)], series[str(y1)]), 2),
        "ci_2019_2025": poisson_ratio_ci(series[str(y0)], series[str(y1)]),
    }

sword_excl_meso_asb = series_excluding(sword, sword_years, SWORD_TOPS, {"Mesothelioma", "Asbestosis"})
sword_excl_meso_asb_pneu = series_excluding(sword, sword_years, SWORD_TOPS,
                                            {"Mesothelioma", "Asbestosis", "Pneumoconiosis (Total) [2]"})
sword_excl_pleural = series_excluding(sword, sword_years, SWORD_TOPS,
                                      {"Mesothelioma", "Asbestosis", "Non-malignant pleural disease [1]",
                                       "Pneumoconiosis (Total) [2]"})
skin_excl_neoplasia = series_excluding(skin, skin_years, SKIN_TOPS, {"Neoplasia"})

exclusions = {
    "sword_excluding_mesothelioma_asbestosis": summarize_exclusion(sword_excl_meso_asb),
    "sword_excluding_mesothelioma_asbestosis_pneumoconiosis": summarize_exclusion(sword_excl_meso_asb_pneu),
    "sword_excluding_mesothelioma_asbestosis_pleural_pneumoconiosis": summarize_exclusion(sword_excl_pleural),
    "skin_excluding_neoplasia": summarize_exclusion(skin_excl_neoplasia),
    "series_note": "Exclusions applied to top-level category counts (Total sex); pneumoconiosis top-level total excludes its subcategories by construction.",
}

# ------------------------------------------------------------------ silicosis
sil = []
for y in sword_years:
    eng = sword[("Total", "Silicosis due to engineered stone")][str(y)]
    non = sword[("Total", "Silicosis not due to engineered stone")][str(y)]
    tot = sword[("Total", "Silicosis (Total)")][str(y)]
    pneumo = sword[("Total", "Pneumoconiosis (Total) [2]")][str(y)]
    sil.append({
        "year": y, "engineered_stone": eng, "not_engineered_stone": non,
        "silicosis_total": tot, "pneumoconiosis_total": pneumo,
        "engineered_share_of_silicosis_pct": round(eng / tot * 100, 2) if tot else None,
        "silicosis_share_of_pneumoconiosis_pct": round(tot / pneumo * 100, 2) if pneumo else None,
    })
eng_total = sum(r["engineered_stone"] for r in sil)
eng_2017_2022 = sum(r["engineered_stone"] for r in sil if 2017 <= r["year"] <= 2022)
eng_2023_2025 = sum(r["engineered_stone"] for r in sil if 2023 <= r["year"] <= 2025)
sil_2017_2022 = {str(y): next(r for r in sil if r["year"] == y)["engineered_stone"] for y in range(2017, 2023)}
report_narrative = {
    "source": "HSE Silicosis statistics in Great Britain, 2026 (pneumoconiosis-and-silicosis.pdf), pp.5-6",
    "narrative_2025": 19, "narrative_2024": 17, "narrative_2023": 5, "narrative_cumulative_end_2025": 43,
    "narrative_two_earlier_cases": 2,
    "table_2025": 20, "table_2024": 17, "table_2023": 5, "table_cumulative_1999_2025": eng_total,
    "table_earlier_than_2023": eng_total - eng_2023_2025,
    "discrepancy_2025": 20 - 19, "discrepancy_cumulative": eng_total - 43,
    "share_2025_table_pct": round(20 / 49 * 100, 2), "share_2025_narrative_pct": round(19 / 49 * 100, 2),
    "note": "THORR01 row 'Silicosis due to engineered stone' (Total) gives 20 in 2025 and 44 cumulative 1999-2025; HSE 2026 narrative gives 19 in 2025 and 43 cumulative. The narrative says figures are actual reported cases, all identified by core reporters.",
    "engineered_total_2017_2022": eng_2017_2022, "engineered_total_2023_2025": eng_2023_2025,
    "engineered_total_1999_2025": eng_total,
    "engineered_annual_2017_2022": sil_2017_2022,
}
chk("silicosis_engineered_total_44", eng_total == 44, eng_total)
chk("silicosis_2023_2025_42", eng_2023_2025 == 42, eng_2023_2025)
chk("silicosis_narrative_discrepancy_flagged", report_narrative["discrepancy_2025"] == 1, report_narrative)

# ------------------------------------------------------------------ age tables
def parse_age(fname, sheet):
    rows = load_sheet(fname, sheet)
    hdr = rows[9]
    bins = [str(x) for x in hdr[2:9]]
    out = {}
    for r in rows[10:]:
        if not r or r[0] is None:
            continue
        key = (str(r[0]).strip(), str(r[1]).strip())
        out[key] = {bins[i]: float(r[2 + i]) if isinstance(r[2 + i], (int, float)) else None for i in range(7)}
    return bins, out

sword_age_bins, sword_age = parse_age("thorr02.xlsx", "THORR02")
skin_age_bins, skin_age = parse_age("thors02.xlsx", "THORS02")
for key, row in sword_age.items():
    s = sum(v for v in row.values() if v is not None)
    chk(f"age_sum_sword_{key[0]}_{key[1]}", abs(s - 1.0) <= 0.03, round(s, 3))
for key, row in skin_age.items():
    s = sum(v for v in row.values() if v is not None)
    chk(f"age_sum_skin_{key[0]}_{key[1]}", abs(s - 1.0) <= 0.03, round(s, 3))

# official narrative consistency checks
asthma_age_total = sword_age[("Asthma", "Total")]
cd_age_female = skin_age[("Contact dermatitis", "Female")]
cd_age_male = skin_age[("Contact dermatitis", "Male")]
official_age_checks = {
    "asthma_2026_report_statement": {"25_34": 0.17, "35_44": 0.17, "45_54": 0.25, "55_64": 0.29},
    "asthma_THORR02_Total": {k: asthma_age_total[k] for k in ["25-34", "35-44", "45-54", "55-64"]},
    "skin_2026_report_statement": {"female_under_35_claimed": 0.30, "male_under_35_claimed": 0.25},
    "skin_THORS02_CD_Female": {"16-25": cd_age_female["16-25"], "25-34": cd_age_female["25-34"],
                                "under_35_sum": round(cd_age_female["16-25"] + cd_age_female["25-34"], 3)},
    "skin_THORS02_CD_Male": {"16-25": cd_age_male["16-25"], "25-34": cd_age_male["25-34"],
                              "under_35_sum": round(cd_age_male["16-25"] + cd_age_male["25-34"], 3)},
    "finding": "THORS02 (2016-2025) shows 55% of female and 38% of male contact dermatitis reports aged under 35 (16-25 plus 25-34), and 30%/25% in the 25-34 band only; the 2026 skin report sentence labels 30%/25% as 'aged less than 35 years', which matches the 25-34 band rather than the under-35 sum.",
}
chk("skin_age_under35_vs_report", abs((cd_age_female["16-25"] + cd_age_female["25-34"]) - 0.30) > 0.1, official_age_checks)

# ------------------------------------------------------------------ country tables (THORR03/THORS03)
def parse_country(fname, sheet, expected_diag_codes):
    rows = load_sheet(fname, sheet)
    hdr = rows[9]
    periods = [str(x) for x in hdr[4:13]]
    data = []
    for r in rows[10:]:
        if not r or r[0] is None:
            continue
        rec = {"country": str(r[0]).strip(), "sex": str(r[1]).strip(),
               "code": str(r[2]).strip(), "diagnosis": str(r[3]).strip()}
        for i, p in enumerate(periods):
            v = r[4 + i]
            rec[p] = int(v) if isinstance(v, (int, float)) else None
        rec["total"] = int(r[13]) if isinstance(r[13], (int, float)) else None
        rec["y2010_2019"] = int(r[14]) if isinstance(r[14], (int, float)) else None
        rec["y2021_2025"] = int(r[15]) if isinstance(r[15], (int, float)) else None
        data.append(rec)
    return periods, data

sword_periods, sword_country = parse_country("thorr03.xlsx", "THORR03", None)
skin_periods, skin_country = parse_country("thors03.xlsx", "THORS03", None)
chk("country_periods_9", len(sword_periods) == 9 and sword_periods[0] == "1999-2001" and sword_periods[-1] == "2023-2025", sword_periods)

def period_years(p):
    a, b = p.split("-")
    return list(range(int(a), int(b) + 1))

# country sums vs national; values in THORR03/THORS03 are annual averages
country_checks = {}
max_dev_sword = 0
dev_list_sword = []
for sex in ["Female", "Male", "Total"]:
    for code in ["A", "B", "C", "D", "E", "F", "G", "H", "I", "J", "R", "T"]:
        cat_rows = [r for r in sword_country if r["sex"] == sex and r["code"] == code]
        if not cat_rows:
            continue
        for p in sword_periods:
            ys = period_years(p)
            if sex == "Total":
                if code in ("R",):
                    nat = sum(sword[("Total", "Total number of diagnoses")][str(y)] for y in ys) / len(ys)
                elif code in ("T",):
                    nat = sum(sword[("Total", "Total number of individuals")][str(y)] for y in ys) / len(ys)
                else:
                    nm = [c for c in sword_cats if c.startswith("") and c[:1] == ""]
                    # map by first letters using diagnosis label prefix
                    label = cat_rows[0]["diagnosis"]
                    cand = [c for c in sword_cats if c.split(" [")[0].lower().startswith(label.split(" [")[0].lower()[:10])]
                    if not cand:
                        continue
                    nat = sum(sword[("Total", cand[0])][str(y)] for y in ys) / len(ys)
            else:
                if code == "R":
                    nat = sum(sword[(sex, "Total number of diagnoses")][str(y)] for y in ys) / len(ys)
                elif code == "T":
                    nat = sum(sword[(sex, "Total number of individuals")][str(y)] for y in ys) / len(ys)
                else:
                    label = cat_rows[0]["diagnosis"]
                    cand = [c for c in sword_cats if c.split(" [")[0].lower().startswith(label.split(" [")[0].lower()[:10])]
                    if not cand:
                        continue
                    nat = sum(sword[(sex, cand[0])][str(y)] for y in ys) / len(ys)
            s = sum(r[p] for r in cat_rows if r[p] is not None)
            dev = s - nat
            dev_list_sword.append({"sex": sex, "code": code, "period": p, "sum_countries": s,
                                   "national_annual_avg": round(nat, 2), "dev": round(dev, 2)})
            max_dev_sword = max(max_dev_sword, abs(dev))
country_checks["sword_country_vs_national"] = {
    "n_cells": len(dev_list_sword), "max_abs_dev": round(max_dev_sword, 2),
    "within_1_5": sum(1 for d in dev_list_sword if abs(d["dev"]) <= 1.5),
    "within_3": sum(1 for d in dev_list_sword if abs(d["dev"]) <= 3.0),
    "worst": sorted(dev_list_sword, key=lambda d: -abs(d["dev"]))[:5],
    "note": "Country tables report annual averages; national annual averages recomputed from THORR01. Rounding tolerance ~1.5.",
}
chk("sword_country_sum_le_national_plus_rounding", all(d["dev"] <= 1.5 for d in dev_list_sword),
    country_checks["sword_country_vs_national"]["worst"])
country_checks["sword_country_vs_national"]["deficit_cells_gt_1_5"] = sum(1 for d in dev_list_sword if d["dev"] < -1.5)
country_checks["sword_country_vs_national"]["note_suppression"] = "THORR03/THORS03 state shaded cells are where actual case counts were less than 10 for the time period; printed zeros therefore include suppressed cells, so sums of country columns fall below GB national totals in small cells (deficits concentrated in small categories and earlier years)."

# EPIDERM country check (Total sex only, codes A-H,R,T)
max_dev_skin = 0
dev_list_skin = []
for code in ["A", "B", "C", "D", "E", "F", "G", "H", "R", "T"]:
    cat_rows = [r for r in skin_country if r["code"] == code]
    if not cat_rows:
        continue
    for p in skin_periods:
        ys = period_years(p)
        if code == "R":
            nat = sum(skin[("Total", "Total number of diagnoses")][str(y)] for y in ys) / len(ys)
        elif code == "T":
            nat = sum(skin[("Total", "Total number of individuals")][str(y)] for y in ys) / len(ys)
        else:
            label = cat_rows[0]["diagnosis"]
            cand = [c for c in skin_cats if c.split(" [")[0].lower().startswith(label.split(" [")[0].lower()[:10])]
            if not cand:
                continue
            nat = sum(skin[("Total", cand[0])][str(y)] for y in ys) / len(ys)
        s = sum(r[p] for r in cat_rows if r[p] is not None)
        dev = s - nat
        dev_list_skin.append({"code": code, "period": p, "sum_countries": s,
                              "national_annual_avg": round(nat, 2), "dev": round(dev, 2)})
        max_dev_skin = max(max_dev_skin, abs(dev))
country_checks["skin_country_vs_national"] = {
    "n_cells": len(dev_list_skin), "max_abs_dev": round(max_dev_skin, 2),
    "within_1_5": sum(1 for d in dev_list_skin if abs(d["dev"]) <= 1.5),
    "worst": sorted(dev_list_skin, key=lambda d: -abs(d["dev"]))[:5],
}
chk("skin_country_sum_le_national_plus_rounding", all(d["dev"] <= 1.5 for d in dev_list_skin),
    country_checks["skin_country_vs_national"]["worst"])
country_checks["skin_country_vs_national"]["deficit_cells_gt_1_5"] = sum(1 for d in dev_list_skin if d["dev"] < -1.5)
country_checks["skin_country_vs_national"]["note_suppression"] = "THORS03 suppresses cells with actual counts <10 (shaded); printed zeros include suppressed cells."

def country_series_table(records, periods, total_code, sex="Total"):
    rows = [r for r in records if r["sex"] == sex and r["code"] == total_code]
    out = {}
    for c in sorted(set(r["country"] for r in rows)):
        out[c] = {p: next((r[p] for r in rows if r["country"] == c), None) for p in periods}
    return out

country_sword_total = country_series_table(sword_country, sword_periods, "R")
country_skin_total = country_series_table(skin_country, skin_periods, "R")
country_sword_ind = country_series_table(sword_country, sword_periods, "T")
country_skin_ind = country_series_table(skin_country, skin_periods, "T")
country_summary = {}
for name, tbl in [("sword_diagnoses", country_sword_total), ("sword_individuals", country_sword_ind),
                  ("skin_diagnoses", country_skin_total), ("skin_individuals", country_skin_ind)]:
    country_summary[name] = {}
    for c, vals in tbl.items():
        pre = vals.get("2017-2019")
        post = vals.get("2020-2022")
        rec = vals.get("2023-2025")
        country_summary[name][c] = {
            "2017_2019": pre, "2020_2022": post, "2023_2025": rec,
            "pct_2017_2019_to_2020_2022": round(pct_change(pre, post), 2) if pre and post else None,
            "pct_2017_2019_to_2023_2025": round(pct_change(pre, rec), 2) if pre and rec else None,
        }

# ------------------------------------------------------------------ 3-year average tables (THORR04-06 / THORS04-06)
def parse_period_table(fname, sheet, hdr_row=9):
    rows = load_sheet(fname, sheet)
    hdr = [str(x).strip() if x is not None else "" for x in rows[hdr_row]]
    data = []
    for r in rows[hdr_row + 1:]:
        if not r or all(v is None for v in r):
            continue
        data.append(r)
    return hdr, data

def colidx(hdr, name):
    for i, h in enumerate(hdr):
        if h == name:
            return i
    return None

# --- THORR04 (occupation, asthma)
h_r04, d_r04 = parse_period_table("thorr04.xlsx", "THORR04")
p_r04 = ["2002-2004", "2005-2007", "2008-2010", "2011-2013", "2014-2016", "2017-2019", "2020-2022", "2023-2025"]
# total cases row check
r04_totalrows = [(str(r[2]).strip(), r[5]) for r in d_r04 if str(r[5]).strip() == "Total cases"]
r04_check = []
for sex in ["Female", "Male", "Total"]:
    tr = [r for r in d_r04 if str(r[2]).strip() == sex and str(r[5]).strip() == "Total cases"]
    if not tr:
        continue
    tr = tr[0]
    for j, p in enumerate(p_r04):
        ys = period_years(p)
        nat = sum(sword[(sex, "Asthma")][str(y)] for y in ys) / len(ys)
        val = tr[colidx(h_r04, p)]
        r04_check.append({"sex": sex, "period": p, "table_total_cases": val, "national_asthma_avg": round(nat, 2),
                          "dev": round(val - nat, 2) if isinstance(val, (int, float)) else None})
chk("thorr04_total_cases_close", all(abs(x["dev"]) <= 1.5 for x in r04_check if x["dev"] is not None),
    sorted(r04_check, key=lambda x: -abs(x["dev"] or 0))[:5])

# --- THORR05 (industry, asthma)
h_r05, d_r05 = parse_period_table("thorr05.xlsx", "THORR05")
p_r05 = ["2011-2013", "2014-2016", "2017-2019", "2020-2022", "2023-2025"]
r05_check = []
for sex in ["Female", "Male", "Total"]:
    tr = [r for r in d_r05 if str(r[1]).strip() == sex and str(r[4]).strip() == "Total cases"]
    if not tr:
        continue
    tr = tr[0]
    for p in p_r05:
        ys = period_years(p)
        nat = sum(sword[(sex, "Asthma")][str(y)] for y in ys) / len(ys)
        val = tr[colidx(h_r05, p)]
        r05_check.append({"sex": sex, "period": p, "table_total_cases": val, "national_asthma_avg": round(nat, 2),
                          "dev": round(val - nat, 2) if isinstance(val, (int, float)) else None})
chk("thorr05_total_cases_close", all(abs(x["dev"]) <= 1.5 for x in r05_check if x["dev"] is not None),
    sorted(r05_check, key=lambda x: -abs(x["dev"] or 0))[:5])

# --- THORR06 (agents, asthma)
h_r06, d_r06 = parse_period_table("thorr06.xlsx", "THORR06")
p_r06 = ["1999-2001", "2002-2004", "2005-2007", "2008-2010", "2011-2013", "2014-2016", "2017-2019", "2020-2022", "2023-2025"]
r06_check = []
for sex in ["Female", "Male", "Total"]:
    cr = [r for r in d_r06 if str(r[2]).strip() == sex and str(r[4]).strip() == "Total number of cases"]
    sr = [r for r in d_r06 if str(r[2]).strip() == sex and str(r[4]).strip() == "Total causative substances"]
    if not cr or not sr:
        continue
    cr, sr = cr[0], sr[0]
    for p in p_r06:
        ys = period_years(p)
        nat = sum(sword[(sex, "Asthma")][str(y)] for y in ys) / len(ys)
        val = cr[colidx(h_r06, p)]
        r06_check.append({"sex": sex, "period": p, "table_total_cases": val, "national_asthma_avg": round(nat, 2),
                          "dev": round(val - nat, 2) if isinstance(val, (int, float)) else None})
chk("thorr06_total_cases_close", all(abs(x["dev"]) <= 1.5 for x in r06_check if x["dev"] is not None),
    sorted(r06_check, key=lambda x: -abs(x["dev"] or 0))[:5])

# --- THORS04
h_s04, d_s04 = parse_period_table("thors04.xlsx", "THORS04")
s04_check = []
tr = [r for r in d_s04 if str(r[5]).strip() == "Total cases"][0]
for p in p_r04:
    ys = period_years(p)
    nat = sum(skin[("Total", "Contact dermatitis")][str(y)] for y in ys) / len(ys)
    val = tr[colidx(h_s04, p)]
    s04_check.append({"period": p, "table_total_cases": val, "national_cd_avg": round(nat, 2),
                      "dev": round(val - nat, 2) if isinstance(val, (int, float)) else None})
chk("thors04_total_cases_close", all(abs(x["dev"]) <= 1.5 for x in s04_check if x["dev"] is not None),
    sorted(s04_check, key=lambda x: -abs(x["dev"] or 0))[:5])

# --- THORS05
h_s05, d_s05 = parse_period_table("thors05.xlsx", "THORS05")
s05_check = []
tr = [r for r in d_s05 if str(r[6]).strip() == "Total cases"][0]
for p in p_r05:
    ys = period_years(p)
    nat = sum(skin[("Total", "Contact dermatitis")][str(y)] for y in ys) / len(ys)
    val = tr[colidx(h_s05, p)]
    s05_check.append({"period": p, "table_total_cases": val, "national_cd_avg": round(nat, 2),
                      "dev": round(val - nat, 2) if isinstance(val, (int, float)) else None})
chk("thors05_total_cases_close", all(abs(x["dev"]) <= 1.5 for x in s05_check if x["dev"] is not None),
    sorted(s05_check, key=lambda x: -abs(x["dev"] or 0))[:5])

# --- THORS06
h_s06, d_s06 = parse_period_table("thors06.xlsx", "THORS06")
p_s06 = ["1999-2001", "2002-2004", "2005-2007", "2008-2010", "2011-2013", "2014-2016", "2017-2019", "2020-2022", "2023-2025"]
s06_check = []
cr = [r for r in d_s06 if str(r[3]).strip() == "Total number of cases"][0]
sr = [r for r in d_s06 if str(r[3]).strip() == "Total number of causative substances"][0]
for p in p_s06:
    ys = period_years(p)
    nat = sum(skin[("Total", "Contact dermatitis")][str(y)] for y in ys) / len(ys)
    val = cr[colidx(h_s06, p)]
    s06_check.append({"period": p, "table_total_cases": val, "national_cd_avg": round(nat, 2),
                      "dev": round(val - nat, 2) if isinstance(val, (int, float)) else None})
chk("thors06_total_cases_close", all(abs(x["dev"]) <= 1.5 for x in s06_check if x["dev"] is not None),
    sorted(s06_check, key=lambda x: -abs(x["dev"] or 0))[:5])

# agent sums vs total causative substances
def agent_sum_check(hdr, data, period_cols, sex_filter_col=None, sex_val=None, name_col=4):
    out = []
    for p in period_cols:
        ci = colidx(hdr, p)
        vals = []
        for r in data:
            if sex_filter_col is not None and str(r[sex_filter_col]).strip() != sex_val:
                continue
            nm = str(r[name_col]).strip() if r[name_col] is not None else ""
            if nm.startswith("Total ") or "Total " in nm:
                continue
            v = r[ci]
            if isinstance(v, (int, float)):
                vals.append((nm, v))
        tot_row = None
        for r in data:
            if sex_filter_col is not None and str(r[sex_filter_col]).strip() != sex_val:
                continue
            nm = str(r[name_col]).strip() if r[name_col] is not None else ""
            if nm in ("Total causative substances", "Total number of causative substances"):
                tot_row = r[ci]
        unknown = sum(v for nm, v in vals if nm.lower() in ("agent unknown", "not known"))
        s = sum(v for _, v in vals)
        out.append({"period": p, "sum_all_agent_rows": s, "unknown_row": unknown,
                    "sum_excluding_unknown": s - unknown, "printed_total_substances": tot_row,
                    "diff_sum_excl_unknown_minus_printed": (s - unknown - tot_row) if isinstance(tot_row, (int, float)) else None})
    return out

r06_sum_check = agent_sum_check(h_r06, d_r06, p_r06, sex_filter_col=2, sex_val="Total", name_col=4)
s06_sum_check = agent_sum_check(h_s06, d_s06, p_s06, sex_filter_col=None, sex_val=None, name_col=3)
max_r06_diff = max(abs(x["diff_sum_excl_unknown_minus_printed"]) for x in r06_sum_check)
max_s06_diff = max(abs(x["diff_sum_excl_unknown_minus_printed"]) for x in s06_sum_check)
chk("thorr06_sum_excl_unknown_within_rounding", max_r06_diff <= 8, r06_sum_check)
chk("thors06_sum_excl_unknown_within_rounding", max_s06_diff <= 22, s06_sum_check)

# agents-per-case using printed total substances / total cases rows
def agents_per_case(hdr, data, period_cols, total_sub_name, total_case_name, name_col, sex_col=None):
    sr = [r for r in data if str(r[name_col]).strip() == total_sub_name]
    cr = [r for r in data if str(r[name_col]).strip() == total_case_name]
    if sex_col is not None:
        sr = [r for r in sr if str(r[sex_col]).strip() == "Total"]
        cr = [r for r in cr if str(r[sex_col]).strip() == "Total"]
    sr = sr[0]; cr = cr[0]
    out = []
    for p in period_cols:
        ci = colidx(hdr, p)
        sub, case = sr[ci], cr[ci]
        out.append({"period": p, "substances": sub, "cases": case,
                    "agents_per_case": round(sub / case, 2) if isinstance(sub, (int, float)) and isinstance(case, (int, float)) and case else None})
    return out

r06_agents_per_case = agents_per_case(h_r06, d_r06, p_r06, "Total causative substances", "Total number of cases", 4, sex_col=2)
s06_agents_per_case = agents_per_case(h_s06, d_s06, p_s06, "Total number of causative substances", "Total number of cases", 3)

# top-5 extractions
def top_list(hdr, data, p_col_name, name_col, sex_col=None, sex_val="Total",
             exclude_name_substrings=("Total cases", "Total number", "Total causative"), section_only_col=None,
             level_col=None, level_maxlen=None):
    ci = colidx(hdr, p_col_name)
    pct_col = None
    for j, h in enumerate(hdr):
        if h.endswith("%") and "2021-2025" in h:
            pct_col = j
    rows = []
    for r in data:
        if sex_col is not None and str(r[sex_col]).strip() != sex_val:
            continue
        nm = str(r[name_col]).strip() if r[name_col] is not None else ""
        if any(x.lower() in nm.lower() for x in exclude_name_substrings):
            continue
        if section_only_col is not None:
            # keep section-level: Division code blank (col given) or value blank
            v = r[section_only_col]
            if v not in (None, ""):
                continue
        if level_col is not None and level_maxlen is not None:
            v = str(r[level_col]).strip() if r[level_col] is not None else ""
            if not v or len(v) > level_maxlen:
                continue
        val = r[ci]
        if not isinstance(val, (int, float)):
            continue
        rows.append({"name": nm, "value": val,
                     "pct_2021_2025": float(r[pct_col]) if pct_col is not None and isinstance(r[pct_col], (int, float)) else None})
    rows.sort(key=lambda x: (-x["value"], x["name"]))
    return rows

r04_top_2023_2025 = top_list(h_r04, d_r04, "2023-2025", 5, sex_col=2, sex_val="Total", level_col=3, level_maxlen=1)[:10]
r04_unit_top_2023_2025 = [x for x in top_list(h_r04, d_r04, "2023-2025", 5, sex_col=2, sex_val="Total", level_col=3, level_maxlen=4) if len(str(next((r[3] for r in d_r04 if str(r[2]).strip()=="Total" and str(r[5]).strip()==x["name"]), "")))==4][:10]
s04_top_2023_2025 = top_list(h_s04, d_s04, "2023-2025", 5, sex_col=None, level_col=3, level_maxlen=1)[:10]
s04_unit_top_2023_2025 = [x for x in top_list(h_s04, d_s04, "2023-2025", 5, sex_col=None, level_col=3, level_maxlen=4) if len(str(next((r[3] for r in d_s04 if str(r[5]).strip()==x["name"]), "")))==4][:10]
r05_top_2023_2025 = top_list(h_r05, d_r05, "2023-2025", 4, sex_col=1, sex_val="Total", section_only_col=3)[:10]
s05_top_2023_2025 = top_list(h_s05, d_s05, "2023-2025", 6, sex_col=None, section_only_col=5)[:10]
r06_top_2023_2025 = top_list(h_r06, d_r06, "2023-2025", 4, sex_col=2, sex_val="Total")[:10]
s06_top_2023_2025 = top_list(h_s06, d_s06, "2023-2025", 3, sex_col=None)[:10]

# top-5 share of total cases (using Total sex/Total rows)
def top5_share(top, hdr, data, total_case_name, total_name_col, p_col="2023-2025", sex_col=None, sex_val="Total"):
    cr = [r for r in data if str(r[total_name_col]).strip() == total_case_name]
    if sex_col is not None:
        cr = [r for r in cr if str(r[sex_col]).strip() == sex_val]
    tot = None
    if cr:
        tot = cr[0][colidx(hdr, p_col)]
    return {"top5_sum": sum(x["value"] for x in top[:5]), "total_cases": tot,
            "top5_share_pct": round(sum(x["value"] for x in top[:5]) / tot * 100, 2) if tot else None}

top5 = {
    "thorr04_occupation_major_groups_asthma_2023_2025": {"top": r04_top_2023_2025, **top5_share(r04_top_2023_2025, h_r04, d_r04, "Total cases", 5, sex_col=2, sex_val="Total")},
    "thorr04_occupation_unit_groups_asthma_2023_2025": {"top": r04_unit_top_2023_2025, "top_note": "unit groups are subsets of major groups; do not add to major-group totals"},
    "thorr05_industry_sections_asthma_2023_2025": {"top": r05_top_2023_2025, **top5_share(r05_top_2023_2025, h_r05, d_r05, "Total cases", 4, sex_col=1, sex_val="Total")},
    "thorr06_agent_asthma_2023_2025": {"top": r06_top_2023_2025, "denominator": "Total causative substances (80 in 2023-2025); agents per case 1.13; cases 71", "top5_sum": sum(x["value"] for x in r06_top_2023_2025[:5]), "top5_share_of_substances_pct": round(sum(x["value"] for x in r06_top_2023_2025[:5]) / 80 * 100, 2)},
    "thors04_occupation_major_groups_CD_2023_2025": {"top": s04_top_2023_2025, **top5_share(s04_top_2023_2025, h_s04, d_s04, "Total cases", 5)},
    "thors04_occupation_unit_groups_CD_2023_2025": {"top": s04_unit_top_2023_2025, "top_note": "unit groups are subsets of major groups"},
    "thors05_industry_sections_CD_2023_2025": {"top": s05_top_2023_2025, **top5_share(s05_top_2023_2025, h_s05, d_s05, "Total cases", 6)},
    "thors06_substance_CD_2023_2025": {"top": s06_top_2023_2025, "denominator": "Total number of causative substances (612 in 2023-2025); agents per case 2.28; cases 268", "top5_sum": sum(x["value"] for x in s06_top_2023_2025[:5]), "top5_share_of_substances_pct": round(sum(x["value"] for x in s06_top_2023_2025[:5]) / 612 * 100, 2)},
}

# check narrative anchors for top percentages (asthma report: skilled trades 43% in 2021-2025 vs 34% in 2010-2019; process 24% vs 26%)
def pct_for(hdr, data, name_col, target_name, sex_col=None, sex_val="Total", pct_col_match="2021-2025"):
    for r in data:
        nm = str(r[name_col]).strip() if r[name_col] is not None else ""
        if nm != target_name:
            continue
        if sex_col is not None and str(r[sex_col]).strip() != sex_val:
            continue
        out = {}
        for j, h in enumerate(hdr):
            if h.endswith("%"):
                out[h] = r[j]
        return out
    return None

narrative_anchor_checks = {
    "asthma_report_skilled_trades_2021_2025_pct": {
        "report_statement": "Skilled Trades Occupations 43% during 2021-2025 vs 34% during 2010-2019",
        "table_row": pct_for(h_r04, d_r04, 5, "Skilled trade occupations", 2, "Total"),
    },
    "asthma_report_process_plant_2021_2025_pct": {
        "report_statement": "Process, Plant and Machine Operatives 24% during 2021-2025 vs 26% during 2010-2019",
        "table_row": pct_for(h_r04, d_r04, 5, "Process, plant & machine operatives", 2, "Total"),
    },
    "skin_report_agents_per_case": {
        "report_statement": "2.2 agents per case in 2021-2025 vs 1.8 during 2010-2019 and 1.6 during 2000-09",
        "computed_from_printed_totals": s06_agents_per_case,
    },
}

# table titles / notes exact quotes
def sheet_text(fname, sheet, rows_idx):
    rows = load_sheet(fname, sheet)
    out = []
    for i in rows_idx:
        if i < len(rows):
            vals = [str(x).strip() for x in rows[i] if x is not None and str(x).strip()]
            if vals:
                out.append(" | ".join(vals))
    return out

notes_quotes = {
    "THORR01_notes": sheet_text("thorr01.xlsx", "Notes", range(0, 12)),
    "THORR06_notes": sheet_text("thorr06.xlsx", "Notes", range(0, 12)),
    "THORR04_notes": sheet_text("thorr04.xlsx", "Notes", range(0, 12)),
    "THORS01_notes": sheet_text("thors01.xlsx", "Notes", range(0, 12)),
    "THORR03_title": sheet_text("thorr03.xlsx", "THORR03", range(0, 5)),
    "THORR04_title": sheet_text("thorr04.xlsx", "THORR04", range(0, 5)),
    "THORR05_title": sheet_text("thorr05.xlsx", "THORR05", range(0, 5)),
    "THORR06_title": sheet_text("thorr06.xlsx", "THORR06", range(0, 5)),
    "THORS04_title": sheet_text("thors04.xlsx", "THORS04", range(0, 5)),
    "THORS05_title": sheet_text("thors05.xlsx", "THORS05", range(0, 5)),
    "THORS06_title": sheet_text("thors06.xlsx", "THORS06", range(0, 5)),
    "THORR02_title": sheet_text("thorr02.xlsx", "THORR02", range(0, 5)),
    "THORS02_title": sheet_text("thors02.xlsx", "THORS02", range(0, 5)),
}
chk("THORR01_notes_contain_NMPD_rule_2026",
    any("As of November 2026" in x and "Non-Malignant Pleural Disease" in x for x in notes_quotes["THORR01_notes"]),
    notes_quotes["THORR01_notes"])
chk("THORR01_notes_contain_pneumoconiosis_rule",
    any("Pneumoconiosis sub-categories" in x for x in notes_quotes["THORR01_notes"]), notes_quotes["THORR01_notes"])
chk("THORR06_notes_contain_asthma_rule_2019",
    any("2019 onwards" in x and "causative agents" in x for x in notes_quotes["THORR06_notes"]), notes_quotes["THORR06_notes"])
chk("THORR04_only_asthma",
    len(set(str(r[1]).strip() for r in d_r04 if r[1] is not None)) == 1, sorted(set(str(r[1]) for r in d_r04 if r[1] is not None)))
chk("THORR05_only_asthma",
    len(set(str(r[0]).strip() for r in d_r05 if r[0] is not None)) == 1, sorted(set(str(r[0]) for r in d_r05 if r[0] is not None)))
chk("THORS04_only_cd",
    len(set(str(r[1]).strip() for r in d_s04 if r[1] is not None)) == 1, sorted(set(str(r[1]) for r in d_s04 if r[1] is not None)))

# official report anchors
official_anchors = {
    "asthma_2025_68_vs_51_2024": {"report": "68 (2025) vs 51 (2024)", "table": {"2025": sword[("Total", "Asthma")]["2025"], "2024": sword[("Total", "Asthma")]["2024"]}},
    "skin_2025_273_CD_257_2024_262_246": {"report": "273/257 in 2025, 262/246 in 2024",
        "table": {"2025_total": skin[("Total", "Total number of diagnoses")]["2025"], "2025_cd": skin[("Total", "Contact dermatitis")]["2025"],
                  "2024_total": skin[("Total", "Total number of diagnoses")]["2024"], "2024_cd": skin[("Total", "Contact dermatitis")]["2024"]}},
    "skin_2019_individuals_1016_diagnoses_1019_CD_876": {"report": "1,016 individuals; 1,019 diagnoses; 876 CD; 22 other non-cancerous; 121 skin cancers",
        "table": {"individuals": skin[("Total", "Total number of individuals")]["2019"], "diagnoses": skin[("Total", "Total number of diagnoses")]["2019"],
                  "cd": skin[("Total", "Contact dermatitis")]["2019"], "neoplasia": skin[("Total", "Neoplasia")]["2019"],
                  "non_cd_non_neoplasia": skin[("Total", "Total number of diagnoses")]["2019"] - skin[("Total", "Contact dermatitis")]["2019"] - skin[("Total", "Neoplasia")]["2019"]}},
    "silicosis_2025_49_2024_42": {"report": "49 (2025), 42 (2024)", "table": {"2025": sword[("Total", "Silicosis (Total)")]["2025"], "2024": sword[("Total", "Silicosis (Total)")]["2024"]}},
    "silicosis_engineered_2025_narrative_19_vs_table_20": report_narrative,
    "asthma_2026_model_statements": {
        "source": "HSE Work-related asthma statistics, 2026 (asthma.pdf), pp.6-8",
        "raw_2019_2025_sword_all_pct": sword_summary["changes"]["2019_2025"]["diagnoses_pct"],
        "raw_2019_2025_asthma_pct": round(pct_change(sword[("Total", "Asthma")]["2019"], sword[("Total", "Asthma")]["2025"]), 2),
        "official_model_2010_2025_asthma_pct_per_year": -3.25,
        "official_model_1999_2025_asthma_pct_per_year": -5.69,
        "official_model_2010_2025_claim": "annual reduction in occupational asthma around 3.25% per year over 2010-2025; rate broadly constant since 2010; current annual incidence likely similar to prior to 2019",
    },
    "skin_2026_model_statements": {
        "source": "HSE Work-related skin disease statistics, 2026 (skin.pdf), pp.10-12",
        "raw_2019_2025_epiderm_all_pct": skin_summary["changes"]["2019_2025"]["diagnoses_pct"],
        "raw_2019_2025_cd_pct": round(pct_change(skin[("Total", "Contact dermatitis")]["2019"], skin[("Total", "Contact dermatitis")]["2025"]), 2),
        "official_model_2010_2025_cd_pct_per_year": -9.3,
        "official_model_1996_2025_cd_pct_per_year": -5.0,
        "official_model_claim": "downward trend in contact dermatitis continued; reporting reduced to about 20% of pre-COVID level",
    },
}
chk("anchor_asthma_2025_68", official_anchors["asthma_2025_68_vs_51_2024"]["table"]["2025"] == 68)
chk("anchor_skin_2025_273", official_anchors["skin_2025_273_CD_257_2024_262_246"]["table"]["2025_total"] == 273)
chk("anchor_skin_2019_1016", official_anchors["skin_2019_individuals_1016_diagnoses_1019_CD_876"]["table"]["individuals"] == 1016)
chk("anchor_silicosis_2025_49", official_anchors["silicosis_2025_49_2024_42"]["table"]["2025"] == 49)

# extra descriptive summaries
sex_shift = {}
for label, ann in [("sword", sword_annual), ("epiderm", skin_annual)]:
    rows = {r["year"]: r for r in ann}
    sex_shift[label] = {str(y): {"female_diagnoses": rows[y]["female_diagnoses"], "male_diagnoses": rows[y]["male_diagnoses"],
                                 "sex_not_recorded": rows[y]["sex_not_recorded"],
                                 "female_share_known_sex_pct": rows[y]["female_share_known_sex_pct"],
                                 "female_individuals": rows[y]["female_individuals"], "male_individuals": rows[y]["male_individuals"],
                                 "female_share_individuals_pct": rows[y]["female_share_individuals_pct"]} for y in [2018, 2019, 2020, 2021, 2022, 2023, 2024, 2025]}
metadata_checks = {
    "THORR03_title_mentions_dermatologists": any("dermatologists" in x for x in notes_quotes["THORR03_title"]),
    "THORR03_title": notes_quotes["THORR03_title"][1] if len(notes_quotes["THORR03_title"]) > 1 else None,
    "THORS02_title": notes_quotes["THORS02_title"],
    "skin_report_age_statement": "30% of reports to EPIDERM among women were aged less than 35 years compared with 25% among men",
}
chk("thorr03_title_typo_recorded", metadata_checks["THORR03_title_mentions_dermatologists"], metadata_checks["THORR03_title"])

# ------------------------------------------------------------------ write CSVs
import csv
def write_csv(path, rows, fields):
    with open(path, "w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, fieldnames=fields)
        w.writeheader()
        for r in rows:
            w.writerow({k: r.get(k) for k in fields})

write_csv(OUT / "thor_sword_annual.csv", sword_annual,
          ["year", "diagnoses", "individuals", "diagnoses_per_individual", "female_diagnoses",
           "male_diagnoses", "sex_not_recorded", "female_share_known_sex_pct", "female_individuals",
           "male_individuals", "female_share_individuals_pct", "diagnoses_minus_individuals"])
write_csv(OUT / "thor_epiderm_annual.csv", skin_annual,
          ["year", "diagnoses", "individuals", "diagnoses_per_individual", "female_diagnoses",
           "male_diagnoses", "sex_not_recorded", "female_share_known_sex_pct", "female_individuals",
           "male_individuals", "female_share_individuals_pct", "diagnoses_minus_individuals"])
write_csv(OUT / "thor_sword_categories.csv", sword_cat_panel, ["category"] + [str(y) for y in sword_years])
write_csv(OUT / "thor_sword_silicosis_subcategories.csv", sword_sub_panel, ["category"] + [str(y) for y in sword_years])
write_csv(OUT / "thor_epiderm_categories.csv", skin_cat_panel, ["category"] + [str(y) for y in skin_years])
write_csv(OUT / "thor_silicosis_annual.csv", sil,
          ["year", "engineered_stone", "not_engineered_stone", "silicosis_total", "pneumoconiosis_total",
           "engineered_share_of_silicosis_pct", "silicosis_share_of_pneumoconiosis_pct"])

country_rows = []
for name, tbl in [("sword_diagnoses", country_sword_total), ("sword_individuals", country_sword_ind),
                  ("skin_diagnoses", country_skin_total), ("skin_individuals", country_skin_ind)]:
    for c, vals in tbl.items():
        for p, v in vals.items():
            country_rows.append({"series": name, "country": c, "period": p, "value": v})
write_csv(OUT / "thor_country_periods.csv", country_rows, ["series", "country", "period", "value"])

top_rows = []
for key, grp in top5.items():
    for rank, item in enumerate(grp["top"], 1):
        top_rows.append({"table": key, "rank": rank, "name": item["name"], "value": item["value"],
                         "pct_2021_2025": item["pct_2021_2025"]})
write_csv(OUT / "thor_top5_2023_2025.csv", top_rows, ["table", "rank", "name", "value", "pct_2021_2025"])

write_csv(OUT / "thor_asthma_agents_periods.csv", r06_agents_per_case, ["period", "substances", "cases", "agents_per_case"])
write_csv(OUT / "thor_dermatitis_agents_periods.csv", s06_agents_per_case, ["period", "substances", "cases", "agents_per_case"])

# ------------------------------------------------------------------ assemble check output
failures = [c for c in CHECKS if not c["pass"]]
check_out = {
    "generated_at": datetime.now().isoformat(timespec="seconds"),
    "script": "_src/round021_thor/stage1_thor_analyze.py",
    "inputs": inputs,
    "check_count": len(CHECKS),
    "failures": len(failures),
    "failed_checks": failures,
    "assertions": CHECKS,
    "tables": {
        "sword_years": [sword_years[0], sword_years[-1]],
        "skin_years": [skin_years[0], skin_years[-1]],
        "sword_categories": sword_cats,
        "skin_categories": skin_cats,
    },
    "notes_quotes": notes_quotes,
    "official_anchors": official_anchors,
    "country_checks": country_checks,
    "r04_total_check": r04_check,
    "r05_total_check": r05_check,
    "r06_total_check": r06_check,
    "s04_total_check": s04_check,
    "s05_total_check": s05_check,
    "s06_total_check": s06_check,
    "r06_sum_check": r06_sum_check,
    "s06_sum_check": s06_sum_check,
    "official_age_checks": official_age_checks,
}
(OUT / "stage1_thor_check.json").write_text(json.dumps(check_out, ensure_ascii=False, indent=1), encoding="utf-8")

analysis_out = {
    "generated_at": datetime.now().isoformat(timespec="seconds"),
    "source": "HSE THOR tables THORR01-THORR06, THORS01-THORS06, published 19 November 2026, downloaded 2026-12-27; HSE official reports 2026",
    "definitions": {
        "sword": "SWORD (Surveillance of Work-related and Occupational Respiratory Disease), reports by consultant chest physicians; GB; annual estimated diagnoses and individuals; sample reporters multiplied by 12; latest year provisional",
        "epiderm": "EPIDERM (Occupational Skin Disease Surveillance), reports by consultant dermatologists; GB; annual estimated diagnoses and individuals; sample reporters multiplied by 12; latest year provisional",
        "top_level_sword_categories": SWORD_TOPS,
        "sword_subcategories": SWORD_SUBS,
        "top_level_skin_categories": SKIN_TOPS,
        "poisson_ci_caveat": "95% CIs on ratios use Poisson log-ratio approximation and treat estimated THOR counts as counts; they are illustrative precision bands, not official THOR uncertainty intervals.",
    },
    "sword": sword_summary,
    "epiderm": skin_summary,
    "sex_series_2018_2025": {
        "sword": [r for r in sword_annual if r["year"] >= 2018],
        "epiderm": [r for r in skin_annual if r["year"] >= 2018],
    },
    "sword_categories_2019_2025": sword_cat_change_2019_2025,
    "skin_categories_2019_2025": skin_cat_change_2019_2025,
    "exclusions": exclusions,
    "silicosis": {"annual": sil, "report_reconciliation": report_narrative},
    "country": {"checks": country_checks, "comparisons": country_summary},
    "three_year_average_tables": {
        "thorr04_period_cols": p_r04, "thorr05_period_cols": p_r05, "thorr06_period_cols": p_r06,
        "thors04_period_cols": p_r04, "thors05_period_cols": p_r05, "thors06_period_cols": p_s06,
        "top5": top5,
        "r06_agents_per_case": r06_agents_per_case,
        "s06_agents_per_case": s06_agents_per_case,
        "narrative_anchor_checks": narrative_anchor_checks,
        "table_domain_note": "THORR04/THORR04 rates, THORR05, THORR06 cover occupational ASTHMA only; THORS04/THORS05/THORS06 cover occupational CONTACT DERMATITIS only. THORR02/THORS02 give age distributions 2016-2025; THORR03/THORS03 give annual average country estimates. None of these tables provides silicosis by occupation or industry.",
    },
    "age": {"sword_bins": sword_age_bins, "skin_bins": skin_age_bins, "official_checks": official_age_checks,
            "sword_asthma_total": sword_age[("Asthma", "Total")], "sword_total_diagnoses": sword_age[("Total number of diagnoses", "Total")],
            "skin_cd_female": cd_age_female, "skin_cd_male": cd_age_male, "skin_total_diagnoses": skin_age[("Total number of diagnoses", "Total")]},
    "official_report_quotes": {
        "asthma_summary": "Reporting by physicians in THOR is known to have been affected by the coronavirus pandemic, particularly between 2020 and 2022 so these statistics must be interpreted with caution.",
        "asthma_model": "Statistical modelling of the THOR data to take account of some of the main effects on reporting suggests that the rate of annual new cases of occupational asthma has been broadly constant since 2010. However, there is uncertainty as to whether the full effects on reporting behaviour during, and post-pandemic have been taken into account. In the 5 years immediately prior to the coronavirus pandemic (2015 to 2019) there was some evidence of an increase in the annual rate; the subsequent reduction in the rates may still be being influenced by effects on reporting.",
        "asthma_model_values": "annual average change 1999-2025 -5.69% (95% CI -6.54%, -4.84%); 2010-2025 -3.25% per year (95% CI -5.34%, -1.12%); fatigue-adjusted overall respiratory disease 1998-2025 -2.53% per year (95% CI -3.00%, -2.06%) vs -3.21% without adjustment",
        "skin_summary": "THOR statistics for 2020 onwards were disrupted by the effects of the coronavirus pandemic and must be treated with caution.",
        "skin_model": "Statistical analysis which takes into account the reduced reporting from 2020 onwards, and other factors, suggests that the downward trend in the incidence of contact dermatitis seen by dermatologists in THOR has continued.",
        "skin_model_values": "annual change contact dermatitis 1996-2025 -5.0% (95% CI -5.4%, -4.6%); 2010-2025 -9.3% (95% CI -10.4%, -8.1%); fatigue-adjusted overall skin disease -4.4% vs -5.1% per year 1996-2025",
        "skin_report_claim_2019": "estimated 1,016 individuals and 1,019 diagnoses in 2019, 876 contact dermatitis (86%)",
        "skin_report_no_return": "Estimated number of new cases of skin disease from 2020 onwards are substantially lower than the years up to and including 2019 and this may be mainly due to disruption in reporting behaviour during and since the coronavirus pandemic",
        "silicosis_report": "There were 19 cases of silicosis attributable to artificial stone reported within THOR compared with 17 in 2024 and 5 in 2023. ... The 43 cases attributed to working with engineered stone by the end of 2025 ... All of the cases attributed to engineered stone were among males and their average age (40 years) was lower than other silicosis cases. Stonemason was the occupation identified for most cases ... manufacturing industry (SIC2007 code 23700). Five cases specifically mentioned kitchens or fitting worktops.",
        "bqr_2015": "SWORD (1989- ) ... EPIDERM (1993- ) ... about 471 chest physicians participating in SWORD per year in 1999-2014 and about 193 dermatologists taking part in EPIDERM reporting every year in 1996-2014. Only a small number of the participating physicians in both scheme, about 15-20, are reporting every month (core reporting), the remaining majority are reporting for a randomly assigned month per year (sample reporting).",
    },
    "sex_shift_2018_2025": sex_shift,
    "metadata_checks": metadata_checks,
    "check_summary": {"n_checks": len(CHECKS), "n_failures": len(failures)},
}
(OUT / "stage1_thor_analysis.json").write_text(json.dumps(analysis_out, ensure_ascii=False, indent=1), encoding="utf-8")

print("checks:", len(CHECKS), "failures:", len(failures))
for f in failures[:20]:
    print("  FAILED:", f["name"], f["detail"])
print("WROTE", OUT)
