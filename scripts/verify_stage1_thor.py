# -*- coding: utf-8 -*-
"""Independent validation of stage 1 THOR outputs.
Re-parses the 12 xlsx workbooks with a from-scratch zip/XML reader (no openpyxl, no pandas),
then recomputes and compares every annual value, category panel cell, silicosis series,
three-year table headline values, age rows and key JSON assertions against the saved CSVs/JSON.
"""
import csv, json, zipfile, re, hashlib
import xml.etree.ElementTree as ET
from pathlib import Path
from datetime import datetime

ROOT = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork")
SRC = ROOT / "_src" / "round021_thor"
CACHE = SRC / "_cache"
OUT = ROOT / "论文流水线" / "阶段1-B-THOR职业病监测审计"

NS = "{http://schemas.openxmlformats.org/spreadsheetml/2006/main}"
RELNS = "{http://schemas.openxmlformats.org/officeDocument/2006/relationships}"

def col_index(ref):
    letters = re.match(r"[A-Z]+", ref).group(0)
    n = 0
    for ch in letters:
        n = n * 26 + (ord(ch) - 64)
    return n - 1

def row_num(ref):
    return int(re.search(r"\d+", ref).group(0))

def read_xlsx(path):
    z = zipfile.ZipFile(path)
    shared = []
    if "xl/sharedStrings.xml" in z.namelist():
        root = ET.fromstring(z.read("xl/sharedStrings.xml"))
        for si in root.findall(NS + "si"):
            shared.append("".join(t.text or "" for t in si.iter(NS + "t")))
    wb = ET.fromstring(z.read("xl/workbook.xml"))
    rels = ET.fromstring(z.read("xl/_rels/workbook.xml.rels"))
    rid_to_target = {}
    for r in rels:
        t = r.attrib["Target"]
        if t.startswith("/"):
            t = t[1:]
        elif not t.startswith("xl/"):
            t = "xl/" + t
        rid_to_target[r.attrib["Id"]] = t
    sheets = {}
    for sh in wb.find(NS + "sheets").findall(NS + "sheet"):
        name = sh.attrib["name"]
        rid = sh.attrib[RELNS + "id"]
        root = ET.fromstring(z.read(rid_to_target[rid]))
        grid = {}
        for row in root.iter(NS + "row"):
            for c in row.findall(NS + "c"):
                ref = c.attrib["r"]
                rn, ci = row_num(ref), col_index(ref)
                t = c.attrib.get("t")
                v = c.find(NS + "v")
                if t == "s":
                    val = shared[int(v.text)] if v is not None and v.text is not None else None
                elif t == "inlineStr":
                    val = "".join(x.text or "" for x in c.iter(NS + "t"))
                else:
                    if v is None or v.text in (None, ""):
                        val = None
                    else:
                        try:
                            f = float(v.text)
                            val = int(f) if f.is_integer() else f
                        except ValueError:
                            val = v.text
                grid[(rn, ci)] = val
        sheets[name] = grid
    z.close()
    return sheets

def grid_rows(grid):
    if not grid:
        return []
    maxr = max(k[0] for k in grid)
    rows = []
    for r in range(1, maxr + 1):
        row = []
        for c in range(0, 40):
            row.append(grid.get((r, c)))
        rows.append(row)
    return rows

ASSERTS = []
def a(name, ok, detail=None):
    ASSERTS.append({"name": name, "pass": bool(ok), "detail": detail})

def sha256_file(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()

# load all workbooks independently
wb = {}
for f in [f"thorr0{i}.xlsx" for i in range(1, 7)] + [f"thors0{i}.xlsx" for i in range(1, 7)]:
    wb[f] = read_xlsx(CACHE / f)

def annual(xlsx, sheet):
    g = wb[xlsx][sheet]
    rows = grid_rows(g)
    hdr = rows[9]
    ycols = []
    for i, h in enumerate(hdr):
        if isinstance(h, (int, float)) and 1990 <= h <= 2030:
            ycols.append((i, int(h)))
        elif isinstance(h, str) and h.strip().isdigit() and 1990 <= int(h.strip()) <= 2030:
            ycols.append((i, int(h.strip())))
    years = [y for _, y in ycols]
    data = {}
    for r in rows[10:]:
        if r[0] is None or r[1] is None:
            continue
        sex, cat = str(r[0]).strip(), str(r[1]).strip()
        data[(sex, cat)] = {y: int(r[i]) if isinstance(r[i], (int, float)) else None for i, y in ycols}
    return years, data

sy, sf = annual("thorr01.xlsx", "THORR01")
ky, kf = annual("thors01.xlsx", "THORS01")
a("xml_sword_years", sy == list(range(1999, 2026)), sy)
a("xml_skin_years", ky == list(range(1998, 2026)), ky)

SWORD_TOPS = ["Asthma", "Inhalation accidents", "Hypersensitivity pneumonitis",
              "Bronchitis/emphysema (COPD)", "Infectious disease", "Non-malignant pleural disease [1]",
              "Mesothelioma", "Lung cancer", "Pneumoconiosis (Total) [2]", "Other respiratory disease"]
SWORD_SUBS = ["Asbestosis", "Silicosis (Total)", "Silicosis not due to engineered stone",
              "Silicosis due to engineered stone", "Coal worker’s pneumoconiosis", "Other pneumoconiosis"]
SKIN_TOPS = ["Contact dermatitis", "Contact urticaria", "Folliculitis/acne", "Infective",
             "Mechanical – traumatic", "Nail", "Neoplasia", "Other skin disease"]

# cell-level check of annual workbook cells vs CSV panels
def read_csv(name):
    with open(OUT / name, encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))

sw_ann = read_csv("thor_sword_annual.csv")
ep_ann = read_csv("thor_epiderm_annual.csv")
for row in sw_ann:
    y = int(row["year"])
    for sex, field in [("Total", "diagnoses"), ("Total", "individuals"), ("Female", "female_diagnoses"),
                       ("Male", "male_diagnoses"), ("Female", "female_individuals"), ("Male", "male_individuals")]:
        a(f"val_sword_{sex}_{field}_{y}", int(row[field]) == sf[(sex, "Total number of diagnoses" if "diagnoses" in field or field.startswith("female_d") or field.startswith("male_d") else "Total number of individuals")][y], (row[field],))
for row in ep_ann:
    y = int(row["year"])
    for sex, field in [("Total", "diagnoses"), ("Total", "individuals"), ("Female", "female_diagnoses"),
                       ("Male", "male_diagnoses"), ("Female", "female_individuals"), ("Male", "male_individuals")]:
        a(f"val_skin_{sex}_{field}_{y}", int(row[field]) == kf[(sex, "Total number of diagnoses" if "diagnoses" in field or field.startswith("female_d") or field.startswith("male_d") else "Total number of individuals")][y], (row[field],))

sw_cat_csv = {r["category"]: r for r in read_csv("thor_sword_categories.csv")}
for cat in SWORD_TOPS:
    for y in sy:
        a(f"sword_cat_cell_{cat}_{y}", int(sw_cat_csv[cat][str(y)]) == sf[("Total", cat)][y])
ep_cat_csv = {r["category"]: r for r in read_csv("thor_epiderm_categories.csv")}
for cat in SKIN_TOPS:
    for y in ky:
        a(f"skin_cat_cell_{cat}_{y}", int(ep_cat_csv[cat][str(y)]) == kf[("Total", cat)][y])
sub_csv = {r["category"]: r for r in read_csv("thor_sword_silicosis_subcategories.csv")}
for cat in SWORD_SUBS:
    for y in sy:
        a(f"sword_sub_cell_{cat}_{y}", int(sub_csv[cat][str(y)]) == sf[("Total", cat)][y])

# closure recomputed with XML reader
for sex in ["Female", "Male", "Total"]:
    for y in sy:
        a(f"xml_sword_closure_{sex}_{y}", sum(sf[(sex, c)][y] for c in SWORD_TOPS) == sf[(sex, "Total number of diagnoses")][y])
    for y in ky:
        a(f"xml_skin_closure_{sex}_{y}", sum(kf[(sex, c)][y] for c in SKIN_TOPS) == kf[(sex, "Total number of diagnoses")][y])
for y in sy:
    a(f"xml_silicosis_closure_{y}",
      sf[("Total", "Silicosis due to engineered stone")][y] + sf[("Total", "Silicosis not due to engineered stone")][y] == sf[("Total", "Silicosis (Total)")][y])

an = json.loads((OUT / "stage1_thor_analysis.json").read_text(encoding="utf-8"))
ck = json.loads((OUT / "stage1_thor_check.json").read_text(encoding="utf-8"))
a("check_json_no_failures", ck["failures"] == 0 and all(x["pass"] for x in ck["assertions"]), {"n": ck["check_count"], "failures": ck["failures"]})

# key JSON values recomputed from XML
for scheme, data, years in [("sword", sf, sy), ("epiderm", kf, ky)]:
    tot = {y: data[("Total", "Total number of diagnoses")][y] for y in years}
    ind = {y: data[("Total", "Total number of individuals")][y] for y in years}
    for y in [2018, 2019, 2020, 2021, 2022, 2023, 2024, 2025]:
        a(f"json_{scheme}_dia_{y}", an[scheme]["values"][str(y)]["diagnoses"] == tot[y], (an[scheme]["values"][str(y)]["diagnoses"], tot[y]))
        a(f"json_{scheme}_ind_{y}", an[scheme]["values"][str(y)]["individuals"] == ind[y])
    a(f"json_{scheme}_pct_2019_2020", abs(an[scheme]["changes"]["2019_2020"]["diagnoses_pct"] - round((tot[2020] / tot[2019] - 1) * 100, 3)) < 1e-6)
    a(f"json_{scheme}_pct_2019_2025", abs(an[scheme]["changes"]["2019_2025"]["diagnoses_pct"] - round((tot[2025] / tot[2019] - 1) * 100, 3)) < 1e-6)
    a(f"json_{scheme}_peak", an[scheme]["peak_year"] == max(years, key=lambda y: tot[y]))

# silicosis vs official report narrative
a("silicosis_table_2025_20", sf[("Total", "Silicosis due to engineered stone")][2025] == 20)
a("silicosis_table_2024_17", sf[("Total", "Silicosis due to engineered stone")][2024] == 17)
a("silicosis_table_2023_5", sf[("Total", "Silicosis due to engineered stone")][2023] == 5)
eng_total = sum(sf[("Total", "Silicosis due to engineered stone")][y] for y in sy)
a("silicosis_table_cumulative_44", eng_total == 44, eng_total)
a("silicosis_narrative_diff_recorded", an["silicosis"]["report_reconciliation"]["narrative_2025"] == 19
  and an["silicosis"]["report_reconciliation"]["discrepancy_2025"] == 1
  and an["silicosis"]["report_reconciliation"]["narrative_cumulative_end_2025"] == 43)

# three-year tables
def get_grid_rows(f, sh):
    return grid_rows(wb[f][sh])

r04 = get_grid_rows("thorr04.xlsx", "THORR04")
r05 = get_grid_rows("thorr05.xlsx", "THORR05")
r06 = get_grid_rows("thorr06.xlsx", "THORR06")
s04 = get_grid_rows("thors04.xlsx", "THORS04")
s05 = get_grid_rows("thors05.xlsx", "THORS05")
s06 = get_grid_rows("thors06.xlsx", "THORS06")

def find_rows(rows, col, val):
    return [r for r in rows[10:] if r and str(r[col]).strip() == val]

# THORR04 total cases Total sex, 2023-2025 col index 13
tr04 = [r for r in find_rows(r04, 2, "Total") if str(r[5]).strip() == "Total cases"][0]
a("thorr04_total_2023_2025_71", tr04[13] == 71, tr04[13])
a("thorr04_total_2021_2025_60", abs(tr04[16] - 60) <= 1.5, tr04[16])
s04t = [r for r in find_rows(s04, 2, "Total") if str(r[5]).strip() == "Total cases"][0]
a("thors04_total_2023_2025_268", s04t[13] == 268, s04t[13])
r05t = [r for r in find_rows(r05, 1, "Total") if str(r[4]).strip() == "Total cases"][0]
a("thorr05_total_2023_2025_71", r05t[9] == 71, r05t[9])
s05t = [r for r in find_rows(s05, 2, "Total") if str(r[6]).strip() == "Total cases"][0]
a("thors05_total_2023_2025_268", s05t[11] == 268, s05t[11])
r06t = [r for r in r06[10:] if r and str(r[2]).strip() == "Total" and str(r[4]).strip() == "Total number of cases"][0]
s06t = [r for r in s06[10:] if r and str(r[3]).strip() == "Total number of cases"][0]
r06s = [r for r in r06[10:] if r and str(r[2]).strip() == "Total" and str(r[4]).strip() == "Total causative substances"][0]
s06s = [r for r in s06[10:] if r and str(r[3]).strip() == "Total number of causative substances"][0]
a("thorr06_cases_2023_2025_71", r06t[13] == 71, r06t[13])
a("thorr06_substances_2023_2025_80", r06s[13] == 80, r06s[13])
a("thors06_cases_2023_2025_268", s06t[12] == 268, s06t[12])
a("thors06_substances_2023_2025_612", s06s[12] == 612, s06s[12])
a("agents_per_case_asthma_2023_2025_1_13", an["three_year_average_tables"]["r06_agents_per_case"][-1]["agents_per_case"] == round(80 / 71, 2))
a("agents_per_case_cd_2023_2025_2_28", an["three_year_average_tables"]["s06_agents_per_case"][-1]["agents_per_case"] == round(612 / 268, 2))

# top values
def top_val(rows, name_col, name, sex_col=None, sexval="Total", pcol=13):
    for r in rows[10:]:
        if str(r[name_col]).strip() == name and (sex_col is None or str(r[sex_col]).strip() == sexval):
            return r[pcol]
    return None
a("top_asthma_occ_skilled_28", top_val(r04, 5, "Skilled trade occupations", 2) == 28)
a("top_asthma_ind_manufacturing_37", top_val(r05, 4, "Manufacturing", 1, pcol=9) == 37)
a("top_asthma_agent_other_22", top_val(r06, 4, "Other specified agents", 2) == 22)
a("top_cd_occ_skilled_62", top_val(s04, 5, "Skilled trade occupations") == 62)
a("top_cd_ind_hhs_58", top_val(s05, 6, "Human Health And Social Work Activities", pcol=11) == 58)
a("top_cd_sub_soaps_86", top_val(s06, 3, "Soaps and cleaners", pcol=12) == 86)

# age rows
r02 = get_grid_rows("thorr02.xlsx", "THORR02")
s02 = get_grid_rows("thors02.xlsx", "THORS02")
asthma_total_age = [r for r in r02[10:] if str(r[0]).strip() == "Asthma" and str(r[1]).strip() == "Total"][0]
a("age_asthma_25_34_017", abs(asthma_total_age[3] - 0.17) < 1e-9, asthma_total_age[2:9])
a("age_asthma_sum_1", abs(sum(asthma_total_age[2:9]) - 1.0) <= 0.03, sum(asthma_total_age[2:9]))
cd_f_age = [r for r in s02[10:] if str(r[0]).strip() == "Contact dermatitis" and str(r[1]).strip() == "Female"][0]
a("age_cd_female_25_34_030", abs(cd_f_age[3] - 0.30) < 1e-9, cd_f_age[2:9])
a("age_cd_female_under35_055", abs((cd_f_age[2] + cd_f_age[3]) - 0.55) < 1e-9)
a("skin_report_age_mismatch_flagged", an["age"]["official_checks"]["skin_THORS02_CD_Female"]["under_35_sum"] == 0.55)

# metadata typo in THORR03
title = " ".join(str(x) for x in get_grid_rows("thorr03.xlsx", "THORR03")[2] if x is not None)
a("thorr03_title_typo_dermatologists", "dermatologists" in title and "SWORD" in title, title[:160])

# country table sum check recomputed one cell: THORR03 Total/Male R 2017-2019
r03 = get_grid_rows("thorr03.xlsx", "THORR03")
eng_rows = [r for r in r03[10:] if r and str(r[0]).strip() == "England" and str(r[1]).strip() == "Total" and str(r[2]).strip() == "R"]
sc_rows = [r for r in r03[10:] if r and str(r[0]).strip() == "Scotland" and str(r[1]).strip() == "Total" and str(r[2]).strip() == "R"]
wa_rows = [r for r in r03[10:] if r and str(r[0]).strip() == "Wales" and str(r[1]).strip() == "Total" and str(r[2]).strip() == "R"]
if eng_rows and sc_rows and wa_rows:
    # period 2017-2019 is column index 10 (0-based)
    nat_1719 = (1408 + 1143 + 1216) / 3
    a("country_sum_le_national_2017_2019", (eng_rows[0][10] + sc_rows[0][10] + wa_rows[0][10]) <= nat_1719 + 1.5,
      (eng_rows[0][10], sc_rows[0][10], wa_rows[0][10], nat_1719))

# verify input hashes as recorded
for f, rec in ck["inputs"].items():
    if "missing" not in rec:
        a(f"input_hash_{f}", sha256_file(CACHE / f) == rec["sha256"])

failures = [x for x in ASSERTS if not x["pass"]]
out = {
    "generated_at": datetime.now().isoformat(timespec="seconds"),
    "script": "_src/round021_thor/verify_stage1_thor.py",
    "method": "Independent from-scratch zip/XML xlsx parser (ElementTree, sharedStrings, cell refs); no openpyxl/pandas; recomputed values compared to saved CSV/JSON",
    "n_assertions": len(ASSERTS),
    "n_failures": len(failures),
    "failures": failures,
    "assertions": ASSERTS,
    "verified_outputs": {
        f: {"bytes": (OUT / f).stat().st_size, "sha256": sha256_file(OUT / f)}
        for f in ["stage1_thor_check.json", "stage1_thor_analysis.json", "thor_sword_annual.csv",
                  "thor_epiderm_annual.csv", "thor_sword_categories.csv", "thor_epiderm_categories.csv",
                  "thor_sword_silicosis_subcategories.csv", "thor_silicosis_annual.csv",
                  "thor_country_periods.csv", "thor_top5_2023_2025.csv",
                  "thor_asthma_agents_periods.csv", "thor_dermatitis_agents_periods.csv"]
        if (OUT / f).exists()
    },
}
(OUT / "stage1_thor_validation.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
print("assertions:", len(ASSERTS), "failures:", len(failures))
for x in failures[:15]:
    print("FAIL", x["name"], x["detail"])
