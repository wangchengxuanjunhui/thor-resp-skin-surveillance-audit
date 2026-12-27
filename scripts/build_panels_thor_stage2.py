# -*- coding: utf-8 -*-
"""B-25 Stage 2 panel builder for HSE THOR (SWORD/EPIDERM) 2019-2025 measurement audit.

Reads the 12 cached xlsx files from _src/round021_thor/_cache and writes derived
panels (CSV) plus build_meta.json into 论文流水线/阶段2-B-THOR职业病监测审计/.
"""
import csv
import hashlib
import json
import re
from datetime import datetime
from pathlib import Path

import openpyxl

ROOT = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork")
SRC = ROOT / "_src" / "round021_thor"
CACHE = SRC / "_cache"
STAGE1 = ROOT / "论文流水线" / "阶段1-B-THOR职业病监测审计"
OUT = ROOT / "论文流水线" / "阶段2-B-THOR职业病监测审计"
OUT.mkdir(parents=True, exist_ok=True)

XLSX_FILES = [f"thorr0{i}.xlsx" for i in range(1, 7)] + [f"thors0{i}.xlsx" for i in range(1, 7)]
DOC_FILES = [
    "asthma.pdf", "asthma.txt", "skin.pdf", "skin.txt",
    "pneumoconiosis-and-silicosis.pdf", "pneumoconiosis-and-silicosis.txt",
    "respiratory-diseases.pdf", "respiratory-diseases.txt",
    "thor-background-quality-report.pdf", "thor-background-quality-report.txt",
    "perosh_thor_2025.pdf", "perosh_thor_2025.txt",
    "thor_page.html", "HSE_stats.html", "fetch_official_docs.json",
    "probe_results.json", "round021_lit_search.json",
]


def sha256_file(p: Path) -> str:
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def load_sheet(fname: str, sheet: str):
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
            vals[y] = int(v) if isinstance(v, (int, float)) else None
        data[(sex, cat)] = vals
    return years, data


def write_csv(path: Path, rows, fields):
    with open(path, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fields)
        w.writeheader()
        for r in rows:
            w.writerow({k: r.get(k, "") for k in fields})
    return path


SWORD_TOPS_RAW = [
    "Asthma", "Inhalation accidents", "Hypersensitivity pneumonitis",
    "Bronchitis/emphysema (COPD)", "Infectious disease",
    "Non-malignant pleural disease [1]", "Mesothelioma", "Lung cancer",
    "Pneumoconiosis (Total) [2]", "Other respiratory disease",
]
SWORD_SUBS_RAW = [
    "Asbestosis", "Silicosis (Total)", "Silicosis not due to engineered stone",
    "Silicosis due to engineered stone", "Coal worker\u2019s pneumoconiosis",
    "Other pneumoconiosis",
]
SKIN_TOPS_RAW = [
    "Contact dermatitis", "Contact urticaria", "Folliculitis/acne", "Infective",
    "Mechanical \u2013 traumatic", "Nail", "Neoplasia", "Other skin disease",
]


def clean_name(s: str) -> str:
    return re.sub(r"\s*\[\d+\]\s*$", "", s).strip()


def build_annual_panel(sword_years, sword, skin_years, skin):
    rows = []
    for series, years, data in [
        ("sword", sword_years, sword),
        ("epiderm", skin_years, skin),
    ]:
        for y in years:
            dia = data[("Total", "Total number of diagnoses")][y]
            ind = data[("Total", "Total number of individuals")][y]
            f = data[("Female", "Total number of diagnoses")][y]
            m = data[("Male", "Total number of diagnoses")][y]
            fi = data[("Female", "Total number of individuals")][y]
            mi = data[("Male", "Total number of individuals")][y]
            rows.append({
                "series": series, "year": y, "diagnoses": dia, "individuals": ind,
                "diagnoses_per_individual": round(dia / ind, 4) if ind else "",
                "female_diagnoses": f, "male_diagnoses": m,
                "sex_not_recorded": dia - f - m,
                "female_share_known_sex_pct": round(f / (f + m) * 100, 2) if (f + m) else "",
                "female_individuals": fi, "male_individuals": mi,
                "female_share_individuals_pct": round(fi / (fi + mi) * 100, 2) if (fi + mi) else "",
                "diagnoses_minus_individuals": dia - ind,
            })
    fields = [
        "series", "year", "diagnoses", "individuals", "diagnoses_per_individual",
        "female_diagnoses", "male_diagnoses", "sex_not_recorded",
        "female_share_known_sex_pct", "female_individuals", "male_individuals",
        "female_share_individuals_pct", "diagnoses_minus_individuals",
    ]
    return write_csv(OUT / "annual_panel.csv", rows, fields), rows


def build_category_panel(sword_years, sword, skin_years, skin):
    rows = []
    specs = [
        ("sword", "top", sword_years, sword, SWORD_TOPS_RAW),
        ("sword", "sub", sword_years, sword, SWORD_SUBS_RAW),
        ("epiderm", "top", skin_years, skin, SKIN_TOPS_RAW),
    ]
    for series, level, years, data, cats_raw in specs:
        for sex in ["Female", "Male", "Total"]:
            for cat_raw in cats_raw:
                cat = clean_name(cat_raw)
                for y in years:
                    cnt = data[(sex, cat_raw)][y]
                    tot = data[(sex, "Total number of diagnoses")][y]
                    rows.append({
                        "series": series, "level": level, "category": cat, "sex": sex, "year": y,
                        "count": cnt, "share_of_total_diagnoses_pct": round(cnt / tot * 100, 2) if tot else "",
                    })
    fields = ["series", "level", "category", "sex", "year", "count", "share_of_total_diagnoses_pct"]
    return write_csv(OUT / "category_panel.csv", rows, fields), rows


def build_silicosis_panel(sword_years, sword):
    rows = []
    for y in sword_years:
        eng = sword[("Total", "Silicosis due to engineered stone")][y]
        non = sword[("Total", "Silicosis not due to engineered stone")][y]
        sil = sword[("Total", "Silicosis (Total)")][y]
        pne = sword[("Total", "Pneumoconiosis (Total) [2]")][y]
        # four first-level pneumoconiosis subcategories (two silicosis breakdown rows are nested within Silicosis (Total))
        sub_sum = sum(sword[("Total", c)][y] for c in
                      ["Asbestosis", "Silicosis (Total)", "Coal worker\u2019s pneumoconiosis", "Other pneumoconiosis"])
        rows.append({
            "year": y, "engineered_stone": eng, "not_engineered_stone": non,
            "silicosis_total": sil, "pneumoconiosis_total": pne,
            "engineered_share_of_silicosis_pct": round(eng / sil * 100, 2) if sil else "",
            "silicosis_share_of_pneumoconiosis_pct": round(sil / pne * 100, 2) if pne else "",
            "pneumoconiosis_subcategories_sum": sub_sum,
            "subcategories_minus_total": sub_sum - pne,
        })
    fields = [
        "year", "engineered_stone", "not_engineered_stone", "silicosis_total",
        "pneumoconiosis_total", "engineered_share_of_silicosis_pct",
        "silicosis_share_of_pneumoconiosis_pct", "pneumoconiosis_subcategories_sum",
        "subcategories_minus_total",
    ]
    return write_csv(OUT / "silicosis_panel.csv", rows, fields), rows


def period_cols(hdr):
    out = []
    for h in hdr:
        s = str(h).strip()
        m = re.match(r"^(\d{4})-(\d{4})$", s)
        if m and int(m.group(2)) - int(m.group(1)) == 2:
            out.append(s)
    return out


def parse_period_rows(fname, sheet, table, dimension, layout):
    rows = load_sheet(fname, sheet)
    hdr = [str(x).strip() if x is not None else "" for x in rows[9]]
    periods = period_cols(hdr)
    out = []
    for r in rows[10:]:
        if not r or all(v is None for v in r):
            continue
        if layout == "r04":  # diag_code, Diagnosis, Sex, SOC2010, sort, Occupation
            sex = str(r[2]).strip()
            code = "" if r[3] in (None, "") else str(r[3]).strip()
            name = str(r[5]).strip()
            group = ""
        elif layout == "r05":  # Diagnosis, Sex, Section code, Division code, Industry
            sex = str(r[1]).strip()
            sec = str(r[2]).strip() if r[2] is not None else ""
            div = str(r[3]).strip() if r[3] is not None else ""
            code = f"{sec}-{div}" if div else sec
            name = str(r[4]).strip()
            group = ""
        elif layout == "r06":  # code, Diagnosis, Sex, Group, Agent
            sex = str(r[2]).strip()
            code = str(r[0]).strip() if r[0] is not None else ""
            name = str(r[4]).strip()
            group = str(r[3]).strip() if r[3] is not None else ""
        elif layout == "s04":  # diag_code, Diagnosis, Sex, SOC2010, sort, Occupation
            sex = str(r[2]).strip()
            code = "" if r[3] in (None, "") else str(r[3]).strip()
            name = str(r[5]).strip()
            group = ""
        elif layout == "s05":  # diag_code, Diagnosis, Sex, Section code, sort, Division code, Industry
            sex = str(r[2]).strip()
            sec = str(r[3]).strip() if r[3] is not None else ""
            div = str(r[5]).strip() if r[5] is not None else ""
            code = f"{sec}-{div}" if div else sec
            name = str(r[6]).strip()
            group = ""
        elif layout == "s06":  # diag_code, Diagnosis, Sex, Substance
            sex = str(r[2]).strip()
            code = str(r[0]).strip() if r[0] is not None else ""
            name = str(r[3]).strip()
            group = ""
        else:
            raise ValueError(layout)
        total_names = {"Total cases", "Total number of cases", "Total causative substances",
                       "Total number of causative substances"}
        is_total = name in total_names
        if is_total:
            level = "total"
        elif layout in ("r04", "s04"):
            level = "major" if len(code) == 1 else ("unit" if len(code) == 4 else "other")
        elif layout in ("r05", "s05"):
            div = code.split("-")[1] if "-" in code else ""
            level = "division" if div else ("section" if code else "other")
        else:
            level = "agent"
        for j, p in enumerate(periods):
            ci = hdr.index(p)
            v = r[ci] if ci < len(r) else None
            rec = {
                "table": table, "dimension": dimension, "level": level, "sex": sex,
                "code": code, "group": group, "name": name, "period": p,
                "value": int(v) if isinstance(v, (int, float)) else "",
                "is_total_row": 1 if is_total else 0,
                "pct_2010_2014": "", "pct_2015_2019": "", "pct_2021_2025": "",
                "pct_2010_2019": "", "extra_2010_2014": "", "extra_2015_2019": "",
                "extra_2021_2025": "",
            }
            # additional non-period value columns / percentage columns in the sheet
            meta_cols = {"diag_code", "Diagnosis", "Sex", "SOC2010", "sort", "Occupation",
                         "Group", "Agent", "Section code", "Division code", "Industry",
                         "Substance"}
            for hi, h in enumerate(hdr):
                if not h or h in periods or h in meta_cols or h.startswith("Total "):
                    continue
                if hi >= len(r) or not isinstance(r[hi], (int, float)):
                    continue
                if h.endswith("%"):
                    key = "pct_" + h[:-1].replace("-", "_")
                elif re.match(r"^\d{4}-\d{4}$", h):
                    key = "extra_" + h.replace("-", "_")
                else:
                    continue
                if key in rec:
                    rec[key] = float(r[hi])
            out.append(rec)
    return out


def build_three_year_panel():
    specs = [
        ("thorr04.xlsx", "THORR04", "thorr04", "occupation_asthma", "r04"),
        ("thorr05.xlsx", "THORR05", "thorr05", "industry_asthma", "r05"),
        ("thorr06.xlsx", "THORR06", "thorr06", "agent_asthma", "r06"),
        ("thors04.xlsx", "THORS04", "thors04", "occupation_contact_dermatitis", "s04"),
        ("thors05.xlsx", "THORS05", "thors05", "industry_contact_dermatitis", "s05"),
        ("thors06.xlsx", "THORS06", "thors06", "substance_contact_dermatitis", "s06"),
    ]
    rows = []
    for fname, sheet, table, dim, layout in specs:
        rows.extend(parse_period_rows(fname, sheet, table, dim, layout))
    fields = ["table", "dimension", "level", "sex", "code", "group", "name", "period", "value",
              "is_total_row", "pct_2010_2014", "pct_2015_2019", "pct_2021_2025", "pct_2010_2019",
              "extra_2010_2014", "extra_2015_2019", "extra_2021_2025"]
    return write_csv(OUT / "three_year_panel.csv", rows, fields), rows


def build_country_panel(sword_years, skin_years, sword, skin):
    rows = []
    for series, fname, sheet in [("sword", "thorr03.xlsx", "THORR03"), ("epiderm", "thors03.xlsx", "THORS03")]:
        rs = load_sheet(fname, sheet)
        hdr = [str(x).strip() if x is not None else "" for x in rs[9]]
        periods = period_cols(hdr)
        for r in rs[10:]:
            if not r or r[0] is None:
                continue
            country = str(r[0]).strip()
            sex = str(r[1]).strip()
            code = str(r[2]).strip()
            diag = str(r[3]).strip()
            for p in periods:
                ci = hdr.index(p)
                v = r[ci] if ci < len(r) else None
                rows.append({
                    "series": series, "country": country, "sex": sex, "code": code,
                    "diagnosis": diag, "period": p,
                    "value": int(v) if isinstance(v, (int, float)) else "",
                })
    fields = ["series", "country", "sex", "code", "diagnosis", "period", "value"]
    return write_csv(OUT / "country_panel.csv", rows, fields), rows


def build_age_panel():
    rows = []
    for series, fname, sheet in [("sword", "thorr02.xlsx", "THORR02"), ("epiderm", "thors02.xlsx", "THORS02")]:
        rs = load_sheet(fname, sheet)
        hdr = rs[9]
        bins = [str(x).strip() for x in hdr[2:9]]
        for r in rs[10:]:
            if not r or r[0] is None:
                continue
            diag = str(r[0]).strip()
            sex = str(r[1]).strip()
            for i, b in enumerate(bins):
                v = r[2 + i] if 2 + i < len(r) else None
                rows.append({
                    "series": series, "diagnosis": diag, "sex": sex, "age_bin": b,
                    "proportion": float(v) if isinstance(v, (int, float)) else "",
                })
    fields = ["series", "diagnosis", "sex", "age_bin", "proportion"]
    return write_csv(OUT / "age_panel.csv", rows, fields), rows


def main():
    sword_years, sword = parse_annual("thorr01.xlsx", "THORR01")
    skin_years, skin = parse_annual("thors01.xlsx", "THORS01")

    p_annual, rows_annual = build_annual_panel(sword_years, sword, skin_years, skin)
    p_cat, rows_cat = build_category_panel(sword_years, sword, skin_years, skin)
    p_sil, rows_sil = build_silicosis_panel(sword_years, sword)
    p_3y, rows_3y = build_three_year_panel()
    p_country, rows_country = build_country_panel(sword_years, skin_years, sword, skin)
    p_age, rows_age = build_age_panel()

    panels = {
        "annual_panel.csv": rows_annual,
        "category_panel.csv": rows_cat,
        "silicosis_panel.csv": rows_sil,
        "three_year_panel.csv": rows_3y,
        "country_panel.csv": rows_country,
        "age_panel.csv": rows_age,
    }

    inputs = {}
    for f in XLSX_FILES + DOC_FILES:
        p = CACHE / f
        inputs[f] = {"bytes": p.stat().st_size, "sha256": sha256_file(p)} if p.exists() else {"missing": True}

    # cross-check against stage1 recorded input hashes
    s1 = json.loads((STAGE1 / "stage1_thor_check.json").read_text(encoding="utf-8"))
    stage1_inputs = s1.get("inputs", {}) if isinstance(s1, dict) else {}

    panel_meta = {}
    for name, rows in panels.items():
        p = OUT / name
        panel_meta[name] = {
            "rows": len(rows), "bytes": p.stat().st_size, "sha256": sha256_file(p),
            "fields": list(rows[0].keys()) if rows else [],
        }

    meta = {
        "task": "B-25",
        "generated_at": datetime.now().isoformat(timespec="seconds"),
        "source": "HSE THOR tables THORR01-THORR06 and THORS01-THORS06, published 19 November 2026; HSE official reports published 19 November 2026; cached 2026-12-27.",
        "year_windows": {"sword": [min(sword_years), max(sword_years)], "epiderm": [min(skin_years), max(skin_years)]},
        "inputs": inputs,
        "n_inputs": len(inputs),
        "stage1_inputs_present": bool(stage1_inputs),
        "panels": panel_meta,
        "panel_notes": {
            "annual_panel.csv": "One row per series-year; diagnoses/individuals are THOR estimated counts; sex_not_recorded = diagnoses - female - male.",
            "category_panel.csv": "SWORD top-level 10 categories + 6 pneumoconiosis subcategories, EPIDERM 8 top-level categories, by sex (Female/Male/Total) and year; share = category count / total diagnoses (same sex) in that year.",
            "silicosis_panel.csv": "SWORD Total sex; pneumoconiosis_subcategories_sum sums the four first-level subcategories (Asbestosis, Silicosis (Total), Coal worker's pneumoconiosis, Other pneumoconiosis) and subcategories_minus_total compares it with the Pneumoconiosis (Total) row.",
            "three_year_panel.csv": "Long format of THORR04-06 and THORS04-06 annual average estimates by 3-year period; is_total_row=1 for printed Total rows.",
            "country_panel.csv": "THORR03/THORS03 annual average estimates by 3-year period for England, Scotland, Wales; printed zeros include suppressed cells (actual count <10).",
            "age_panel.csv": "THORR02/THORS02 percentage age distribution 2016-2025 by diagnosis and sex.",
        },
    }
    (OUT / "build_meta.json").write_text(json.dumps(meta, ensure_ascii=False, indent=1), encoding="utf-8")
    print("panels:", {k: v["rows"] for k, v in panel_meta.items()})
    print("build_meta bytes:", (OUT / "build_meta.json").stat().st_size)


if __name__ == "__main__":
    main()
