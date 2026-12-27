# -*- coding: utf-8 -*-
"""B-25 Stage 2 independent verification.

Re-reads the 12 xlsx files directly from the OOXML zip containers with a
self-written zip/XML parser (no openpyxl, no pandas), rebuilds every derived
panel value and every key number in results_stage2.json, and writes
verify_stage2_result.json. Exits non-zero on any failure.
"""
import csv
import json
import math
import re
import sys
import xml.etree.ElementTree as ET
import zipfile
from datetime import datetime
from pathlib import Path

ROOT = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork")
CACHE = ROOT / "_src" / "round021_thor" / "_cache"
OUT = ROOT / "论文流水线" / "阶段2-B-THOR职业病监测审计"
RESULTS = json.loads((OUT / "results_stage2.json").read_text(encoding="utf-8"))

NS_MAIN = "{http://schemas.openxmlformats.org/spreadsheetml/2006/main}"
NS_REL = "{http://schemas.openxmlformats.org/officeDocument/2006/relationships}"
NS_PKG_REL = "{http://schemas.openxmlformats.org/package/2006/relationships}"

CHECKS = {"n": 0, "failed": 0, "by_group": {}, "failures": []}


def chk(group, name, ok, detail=None):
    CHECKS["n"] += 1
    g = CHECKS["by_group"].setdefault(group, {"total": 0, "failed": 0})
    g["total"] += 1
    if not ok:
        CHECKS["failed"] += 1
        g["failed"] += 1
        if len(CHECKS["failures"]) < 80:
            CHECKS["failures"].append({"group": group, "name": name, "detail": str(detail)[:300]})
    return bool(ok)


def col_index(ref):
    m = re.match(r"([A-Z]+)(\d+)", ref)
    letters, row = m.group(1), int(m.group(2))
    c = 0
    for ch in letters:
        c = c * 26 + (ord(ch) - 64)
    return row, c


def col_letter(c):
    s = ""
    while c:
        c, r = divmod(c - 1, 26)
        s = chr(65 + r) + s
    return s


def read_shared(z):
    if "xl/sharedStrings.xml" not in z.namelist():
        return []
    root = ET.fromstring(z.read("xl/sharedStrings.xml"))
    out = []
    for si in root.findall(NS_MAIN + "si"):
        parts = [t.text or "" for t in si.iter(NS_MAIN + "t")]
        out.append("".join(parts))
    return out


def load_book(fname):
    path = CACHE / fname
    z = zipfile.ZipFile(path)
    wb = ET.fromstring(z.read("xl/workbook.xml"))
    rels = ET.fromstring(z.read("xl/_rels/workbook.xml.rels"))
    relmap = {r.get("Id"): r.get("Target") for r in rels.findall(NS_PKG_REL + "Relationship")}
    shared = read_shared(z)
    sheets = {}
    for sh in wb.find(NS_MAIN + "sheets").findall(NS_MAIN + "sheet"):
        name = sh.get("name")
        rid = sh.get(NS_REL + "id")
        target = relmap[rid]
        if target.startswith("/"):
            target = target[1:]
        elif not target.startswith("xl/"):
            target = "xl/" + target
        root = ET.fromstring(z.read(target))
        cells = {}
        sheet_data = root.find(NS_MAIN + "sheetData")
        for row in sheet_data.findall(NS_MAIN + "row"):
            for c in row.findall(NS_MAIN + "c"):
                ref = c.get("r")
                t = c.get("t")
                v = c.find(NS_MAIN + "v")
                is_el = c.find(NS_MAIN + "is")
                if t == "s" and v is not None:
                    val = shared[int(v.text)]
                elif t == "inlineStr" and is_el is not None:
                    val = "".join(x.text or "" for x in is_el.iter(NS_MAIN + "t"))
                elif t == "b" and v is not None:
                    val = v.text == "1"
                elif v is not None and v.text is not None:
                    txt = v.text
                    try:
                        val = float(txt)
                        if val.is_integer():
                            val = int(val)
                    except ValueError:
                        val = txt
                else:
                    val = None
                if val is not None:
                    r, cidx = col_index(ref)
                    cells[(r, cidx)] = val
        sheets[name] = cells
    z.close()
    return sheets


def grid(cells):
    maxr = max(r for r, _ in cells) if cells else 0
    maxc = max(c for _, c in cells) if cells else 0
    return [[cells.get((r, c)) for c in range(1, maxc + 1)] for r in range(1, maxr + 1)]


def year_of(v):
    if isinstance(v, (int, float)):
        return int(v)
    if isinstance(v, str) and v.strip().isdigit():
        return int(v.strip())
    return None


TCRIT = {
    2: 4.302653, 3: 3.182446, 4: 2.776445, 5: 2.570582, 6: 2.446912, 7: 2.364624,
    8: 2.306004, 9: 2.262157, 10: 2.228139, 11: 2.200985, 12: 2.178813, 13: 2.160369,
    14: 2.144787, 15: 2.13145, 16: 2.119905, 17: 2.109816, 18: 2.100922, 19: 2.093024,
    20: 2.085963, 21: 2.079614, 22: 2.073873, 23: 2.068658, 24: 2.063899, 25: 2.059539,
    26: 2.055529, 27: 2.051831, 28: 2.048407,
}


def indep_trend(years, counts):
    pts = [(float(y), math.log(c)) for y, c in zip(years, counts) if c > 0]
    n = len(pts)
    mx = sum(y for y, _ in pts) / n
    my = sum(v for _, v in pts) / n
    sxx = sum((y - mx) ** 2 for y, _ in pts)
    sxy = sum((y - mx) * (v - my) for y, v in pts)
    b1 = sxy / sxx
    b0 = my - b1 * mx
    sse = sum((v - (b0 + b1 * y)) ** 2 for y, v in pts)
    sst = sum((v - my) ** 2 for _, v in pts)
    r2 = 1 - sse / sst if sst else float("nan")
    df = n - 2
    se = math.sqrt((sse / df) / sxx)
    tc = TCRIT[df]
    return {
        "n": n,
        "annual_pct_change": round((math.exp(b1) - 1) * 100, 3),
        "ci95_low": round((math.exp(b1 - tc * se) - 1) * 100, 3),
        "ci95_high": round((math.exp(b1 + tc * se) - 1) * 100, 3),
        "r2": round(r2, 3),
    }


def pct_change(a, b):
    return round((b - a) / a * 100, 2)


def poisson_ci(a, b):
    se = math.sqrt(1.0 / a + 1.0 / b)
    lr = math.log(b / a)
    return round((math.exp(lr - 1.96 * se) - 1) * 100, 2), round((math.exp(lr + 1.96 * se) - 1) * 100, 2)


# ------------------------------------------------------------------ independent parse of 12 xlsx
BOOKS = {}
for fn in [f"thorr0{i}.xlsx" for i in range(1, 7)] + [f"thors0{i}.xlsx" for i in range(1, 7)]:
    BOOKS[fn] = load_book(fn)

chk("parse", "all_12_books_loaded", len(BOOKS) == 12)


def read_annual_xml(fname, sheet):
    rows = grid(BOOKS[fname][sheet])
    hdr = rows[9]
    ycols = [(i, year_of(v)) for i, v in enumerate(hdr) if year_of(v) is not None]
    years = [y for _, y in ycols]
    data = {}
    for r in rows[10:]:
        if not r or r[0] is None or len(r) < 2 or r[1] is None:
            continue
        sex = str(r[0]).strip()
        cat = str(r[1]).strip()
        vals = {}
        for i, y in ycols:
            v = r[i] if i < len(r) else None
            vals[y] = int(v) if isinstance(v, (int, float)) else None
        data[(sex, cat)] = vals
    return years, data


sword_years, sword = read_annual_xml("thorr01.xlsx", "THORR01")
skin_years, skin = read_annual_xml("thors01.xlsx", "THORS01")
chk("parse", "sword_years", sword_years == list(range(1999, 2026)))
chk("parse", "skin_years", skin_years == list(range(1998, 2026)))
SWORD_TOPS_RAW = ["Asthma", "Inhalation accidents", "Hypersensitivity pneumonitis",
                  "Bronchitis/emphysema (COPD)", "Infectious disease",
                  "Non-malignant pleural disease [1]", "Mesothelioma", "Lung cancer",
                  "Pneumoconiosis (Total) [2]", "Other respiratory disease"]
SWORD_SUBS_RAW = ["Asbestosis", "Silicosis (Total)", "Silicosis not due to engineered stone",
                  "Silicosis due to engineered stone", "Coal worker\u2019s pneumoconiosis",
                  "Other pneumoconiosis"]
SKIN_TOPS_RAW = ["Contact dermatitis", "Contact urticaria", "Folliculitis/acne", "Infective",
                 "Mechanical \u2013 traumatic", "Nail", "Neoplasia", "Other skin disease"]
chk("parse", "sword_categories", all((("Total", c) in sword) for c in SWORD_TOPS_RAW + SWORD_SUBS_RAW))
chk("parse", "skin_categories", all((("Total", c) in skin) for c in SKIN_TOPS_RAW))

# ------------------------------------------------------------------ compare panels to XML
annual_rows = list(csv.DictReader(open(OUT / "annual_panel.csv", encoding="utf-8")))
for r in annual_rows:
    series, y = r["series"], int(r["year"])
    data = sword if series == "sword" else skin
    exp = {
        "diagnoses": data[("Total", "Total number of diagnoses")][y],
        "individuals": data[("Total", "Total number of individuals")][y],
        "female_diagnoses": data[("Female", "Total number of diagnoses")][y],
        "male_diagnoses": data[("Male", "Total number of diagnoses")][y],
        "female_individuals": data[("Female", "Total number of individuals")][y],
        "male_individuals": data[("Male", "Total number of individuals")][y],
    }
    for k, v in exp.items():
        chk("panel_annual", f"{series}_{y}_{k}", int(r[k]) == v, (r[k], v))
    chk("panel_annual", f"{series}_{y}_sex_gap", int(r["sex_not_recorded"]) == exp["diagnoses"] - exp["female_diagnoses"] - exp["male_diagnoses"])

cat_rows = list(csv.DictReader(open(OUT / "category_panel.csv", encoding="utf-8")))
for r in cat_rows:
    series, level, cat, sex, y = r["series"], r["level"], r["category"], r["sex"], int(r["year"])
    data = sword if series == "sword" else skin
    if series == "sword":
        raw_name = {"top": SWORD_TOPS_RAW, "sub": SWORD_SUBS_RAW}[level]
        raw = [c for c in raw_name if re.sub(r"\s*\[\d+\]\s*$", "", c).strip() == cat][0]
    else:
        raw = cat
    chk("panel_category", f"{series}_{level}_{cat}_{sex}_{y}",
        int(r["count"]) == data[(sex, raw)][y], (r["count"], data[(sex, raw)][y]))

sil_rows = list(csv.DictReader(open(OUT / "silicosis_panel.csv", encoding="utf-8")))
for r in sil_rows:
    y = int(r["year"])
    eng = sword[("Total", "Silicosis due to engineered stone")][y]
    non = sword[("Total", "Silicosis not due to engineered stone")][y]
    tot = sword[("Total", "Silicosis (Total)")][y]
    pne = sword[("Total", "Pneumoconiosis (Total) [2]")][y]
    sub4 = sum(sword[("Total", c)][y] for c in ["Asbestosis", "Silicosis (Total)",
               "Coal worker\u2019s pneumoconiosis", "Other pneumoconiosis"])
    chk("panel_silicosis", f"sil_{y}", (int(r["engineered_stone"]), int(r["not_engineered_stone"]),
        int(r["silicosis_total"]), int(r["pneumoconiosis_total"]), int(r["pneumoconiosis_subcategories_sum"]),
        int(r["subcategories_minus_total"])) == (eng, non, tot, pne, sub4, sub4 - pne),
        (r, (eng, non, tot, pne, sub4)))

# three-year panel check from raw XML
ty_rows = list(csv.DictReader(open(OUT / "three_year_panel.csv", encoding="utf-8")))
TY_SPECS = [
    ("thorr04.xlsx", "THORR04", "thorr04", 2, 5, 3),
    ("thorr05.xlsx", "THORR05", "thorr05", 1, 4, 3),
    ("thorr06.xlsx", "THORR06", "thorr06", 2, 4, 0),
    ("thors04.xlsx", "THORS04", "thors04", 2, 5, 3),
    ("thors05.xlsx", "THORS05", "thors05", 2, 6, 5),
    ("thors06.xlsx", "THORS06", "thors06", 2, 3, 0),
]
raw_ty = {}
for fname, sheet, table, sex_col, name_col, code_col in TY_SPECS:
    rows = grid(BOOKS[fname][sheet])
    hdr = [str(x).strip() if x is not None else "" for x in rows[9]]
    pcols = []
    for i, h in enumerate(hdr):
        m = re.match(r"^(\d{4})-(\d{4})$", h)
        if m and int(m.group(2)) - int(m.group(1)) == 2:
            pcols.append((i, h))
    data_rows = [r for r in rows[10:] if r and any(v is not None for v in r)]
    raw_ty[table] = {"hdr": hdr, "pcols": pcols, "rows": data_rows, "meta": (sex_col, name_col, code_col)}
    # compare every panel row
    for r in ty_rows:
        if r["table"] != table:
            continue
        pidx = [i for i, h in pcols if h == r["period"]][0]
        # locate matching raw row by sex/name/code and total flag
        match = None
        for rr in data_rows:
            nm = str(rr[name_col]).strip() if name_col < len(rr) and rr[name_col] is not None else ""
            sx = str(rr[sex_col]).strip() if sex_col < len(rr) and rr[sex_col] is not None else ""
            if nm == r["name"] and sx == r["sex"]:
                match = rr
                break
        raw_v = match[pidx] if match is not None and pidx < len(match) else None
        if r["value"] == "":
            ok = match is not None and raw_v is None
        else:
            ok = isinstance(raw_v, (int, float)) and int(raw_v) == int(r["value"])
        chk("panel_three_year", f"{table}_{r['sex']}_{r['name']}_{r['period']}", ok,
            None if ok else (r["value"], raw_v))

country_rows = list(csv.DictReader(open(OUT / "country_panel.csv", encoding="utf-8")))
raw_country = {}
for fname, sheet, series in [("thorr03.xlsx", "THORR03", "sword"), ("thors03.xlsx", "THORS03", "epiderm")]:
    rows = grid(BOOKS[fname][sheet])
    hdr = [str(x).strip() if x is not None else "" for x in rows[9]]
    pcols = [(i, h) for i, h in enumerate(hdr) if re.match(r"^\d{4}-\d{4}$", h) and int(h.split("-")[1]) - int(h.split("-")[0]) == 2]
    data_rows = [r for r in rows[10:] if r and r[0] is not None]
    raw_country[series] = {"hdr": hdr, "pcols": pcols, "rows": data_rows}
    for r in country_rows:
        if r["series"] != series:
            continue
        pidx = [i for i, h in pcols if h == r["period"]][0]
        match = None
        for rr in data_rows:
            if str(rr[0]).strip() == r["country"] and str(rr[1]).strip() == r["sex"] and str(rr[2]).strip() == r["code"]:
                match = rr
                break
        ok = match is not None and pidx < len(match) and isinstance(match[pidx], (int, float)) and int(match[pidx]) == int(r["value"])
        chk("panel_country", f"{series}_{r['country']}_{r['sex']}_{r['code']}_{r['period']}", ok,
            None if ok else (r["value"], match[pidx] if match and pidx < len(match) else None))

age_rows = list(csv.DictReader(open(OUT / "age_panel.csv", encoding="utf-8")))
raw_age = {}
for fname, sheet, series in [("thorr02.xlsx", "THORR02", "sword"), ("thors02.xlsx", "THORS02", "epiderm")]:
    rows = grid(BOOKS[fname][sheet])
    bins = [str(x).strip() for x in rows[9][2:9]]
    rec = {}
    for r in rows[10:]:
        if not r or r[0] is None:
            continue
        rec[(str(r[0]).strip(), str(r[1]).strip())] = {bins[i]: float(r[2 + i]) if isinstance(r[2 + i], (int, float)) else None for i in range(7)}
    raw_age[series] = rec
    for r in age_rows:
        if r["series"] != series:
            continue
        v = rec[(r["diagnosis"], r["sex"])][r["age_bin"]]
        chk("panel_age", f"{series}_{r['diagnosis']}_{r['sex']}_{r['age_bin']}",
            abs(float(r["proportion"]) - v) < 1e-9, (r["proportion"], v))

# ------------------------------------------------------------------ recompute main results independently
res = RESULTS
annual = {}
for series, years, data in [("sword", sword_years, sword), ("epiderm", skin_years, skin)]:
    annual[series] = {
        "diagnoses": {y: data[("Total", "Total number of diagnoses")][y] for y in years},
        "individuals": {y: data[("Total", "Total number of individuals")][y] for y in years},
        "female": {y: data[("Female", "Total number of diagnoses")][y] for y in years},
        "male": {y: data[("Male", "Total number of diagnoses")][y] for y in years},
    }

# annual key changes
for series in ["sword", "epiderm"]:
    years = sword_years if series == "sword" else skin_years
    for a, b in [(2018, 2019), (2019, 2020), (2020, 2021), (2021, 2022), (2019, 2024), (2019, 2025), (2020, 2025)]:
        for outcome in ["diagnoses", "individuals"]:
            A = annual[series][outcome][a]
            B = annual[series][outcome][b]
            got = res["annual"][series]["changes"][f"{a}_{b}"][outcome]
            chk("annual_changes", f"{series}_{a}_{b}_{outcome}",
                got["from"] == A and got["to"] == B and got["pct_change"] == pct_change(A, B)
                and (got["ci95_low"], got["ci95_high"]) == poisson_ci(A, B),
                (got, A, B))
    # period means
    for pname, yrs in [("2010_2014", range(2010, 2015)), ("2015_2019", range(2015, 2020)),
                       ("2020_2022", range(2020, 2023)), ("2020_2024", range(2020, 2025)),
                       ("2020_2025", range(2020, 2026)), ("2023_2025", range(2023, 2026))]:
        yrs = list(yrs)
        md = round(sum(annual[series]["diagnoses"][y] for y in yrs) / len(yrs), 2)
        mi = round(sum(annual[series]["individuals"][y] for y in yrs) / len(yrs), 2)
        got = res["annual"][series]["period_means"][pname]
        chk("annual_period_means", f"{series}_{pname}", got["mean_diagnoses"] == md and got["mean_individuals"] == mi,
            (got, md, mi))
        chk("annual_period_means", f"{series}_{pname}_vs2019",
            got["pct_vs_2019_mean"] == round((md - annual[series]["diagnoses"][2019]) / annual[series]["diagnoses"][2019] * 100, 2))
    # trends
    windows = {"full": (years[0], years[-1]), "pre_2019": (years[0], 2018), "2010_2019": (2010, 2019),
               "2010_2025": (2010, 2025), "2015_2019": (2015, 2019), "2019_2025": (2019, 2025),
               "2020_2025": (2020, 2025), "2019_2024": (2019, 2024), "2020_2024": (2020, 2024)}
    for wname, (a, b) in windows.items():
        yrs = list(range(a, b + 1))
        for outcome in ["diagnoses", "individuals"]:
            got = res["annual"][series]["trends"][wname][outcome]
            exp = indep_trend(yrs, [annual[series][outcome][y] for y in yrs])
            chk("annual_trends", f"{series}_{wname}_{outcome}",
                abs(got["annual_pct_change"] - exp["annual_pct_change"]) <= 0.001
                and abs(got["ci95_low"] - exp["ci95_low"]) <= 0.002
                and abs(got["ci95_high"] - exp["ci95_high"]) <= 0.002
                and abs(got["r2"] - exp["r2"]) <= 0.001,
                (got, exp))

# category contributions
for series, tops, total_delta in [("sword", SWORD_TOPS_RAW, -672), ("epiderm", SKIN_TOPS_RAW, -746)]:
    data = sword if series == "sword" else skin
    rows0 = data[("Total", "Total number of diagnoses")][2019]
    rows1 = data[("Total", "Total number of diagnoses")][2025]
    got_rows = {x["category"]: x for x in res["categories"][series]["change_2019_2025"]}
    chk("categories", f"{series}_total_delta", rows1 - rows0 == total_delta)
    for raw in tops:
        cname = re.sub(r"\s*\[\d+\]\s*$", "", raw).strip()
        y0 = data[("Total", raw)][2019]
        y1 = data[("Total", raw)][2025]
        d = y1 - y0
        g = got_rows.get(cname)
        exp_contrib = round(d / total_delta * 100, 2)
        pct_ok = (g is not None and g["pct_change"] is None) if y0 == 0 else \
            (g is not None and g["pct_change"] is not None and abs(g["pct_change"] - round(d / y0 * 100, 2)) <= 0.01)
        ok = (g is not None and g["y0_2019"] == y0 and g["y1_2025"] == y1 and g["delta"] == d
              and pct_ok and g["contribution_to_total_delta_pct"] == exp_contrib)
        chk("categories", f"{series}_{cname}", ok, (g, y0, y1, exp_contrib))
    # leave-one-out
    for loo in res["categories"][series]["leave_one_out"]["rows"]:
        raw = [c for c in tops if re.sub(r"\s*\[\d+\]\s*$", "", c).strip() == loo["excluded"]][0]
        v19 = rows0 - data[("Total", raw)][2019]
        v20 = data[("Total", "Total number of diagnoses")][2020] - data[("Total", raw)][2020]
        v25 = rows1 - data[("Total", raw)][2025]
        chk("leave_one_out", f"{series}_{loo['excluded']}",
            loo["value_2019"] == v19 and loo["value_2020"] == v20 and loo["value_2025"] == v25
            and loo["pct_2019_2025"] == pct_change(v19, v25),
            (loo, v19, v20, v25))

# exclusions / robustness recompute
def excl_series(series, tops, exclude):
    data = sword if series == "sword" else skin
    raw_by_clean = {re.sub(r"\s*\[\d+\]\s*$", "", c).strip(): c for c in tops}
    return {y: sum(data[("Total", raw_by_clean[c])][y] for c in raw_by_clean if c not in exclude)
            for y in (sword_years if series == "sword" else skin_years)}


for rob_key, series, tops, exclude in [
    ("R2_sword", "sword", SWORD_TOPS_RAW, {"Mesothelioma", "Lung cancer"}),
    ("R3_sword", "sword", SWORD_TOPS_RAW, {"Pneumoconiosis (Total)"}),
    ("R4_sword", "sword", SWORD_TOPS_RAW, {"Mesothelioma", "Lung cancer", "Pneumoconiosis (Total)"}),
    ("R2_epiderm", "epiderm", SKIN_TOPS_RAW, {"Neoplasia"}),
]:
    s = excl_series(series, tops, exclude)
    val = [s[2019], s[2020], s[2025]]
    p19_25 = pct_change(s[2019], s[2025])
    p19_20 = pct_change(s[2019], s[2020])
    p20_25 = pct_change(s[2020], s[2025])
    if rob_key == "R2_sword":
        got = res["robustness"]["R2_exclude_malignant_tumours"]["sword_excl_mesothelioma_lung_cancer"]
    elif rob_key == "R3_sword":
        got = res["robustness"]["R3_exclude_pneumoconiosis"]["sword_excl_pneumoconiosis_total"]
    elif rob_key == "R4_sword":
        got = res["robustness"]["R4_exclude_malignant_and_pneumoconiosis"]["sword_excl_meso_lung_pneumo"]
    else:
        got = res["robustness"]["R2_exclude_malignant_tumours"]["epiderm_excl_neoplasia"]
    chk("robustness_exclusions", rob_key,
        (got["values"]["2019"], got["values"]["2020"], got["values"]["2025"]) == tuple(val)
        and got["pct_2019_2020"] == p19_20 and got["pct_2019_2025"] == p19_25 and got["pct_2020_2025"] == p20_25,
        (got["values"], val))

# sex
for series in ["sword", "epiderm"]:
    for sexk, key in [("female", "female"), ("male", "male")]:
        A = annual[series][key][2019]
        B = annual[series][key][2025]
        got = res["sex"][series]["changes"][key + "_diagnoses"]["2019_2025"]
        chk("sex", f"{series}_{sexk}_2019_2025", got["from"] == A and got["to"] == B and got["pct_change"] == pct_change(A, B), (got, A, B))
    sh19 = round(annual[series]["female"][2019] / (annual[series]["female"][2019] + annual[series]["male"][2019]) * 100, 2)
    sh25 = round(annual[series]["female"][2025] / (annual[series]["female"][2025] + annual[series]["male"][2025]) * 100, 2)
    got = res["sex"][series]["female_share_shift_pp"]
    chk("sex", f"{series}_share_shift", got["share_2019"] == sh19 and got["share_2025"] == sh25 and got["2019_to_2025"] == round(sh25 - sh19, 2), (got, sh19, sh25))

# country recompute from raw XML
def raw_country_table(series, code, sex="Total"):
    rr = raw_country[series]
    out = {}
    for row in rr["rows"]:
        if str(row[0]).strip() not in ("England", "Scotland", "Wales"):
            continue
        if str(row[1]).strip() != sex or str(row[2]).strip() != code:
            continue
        out[str(row[0]).strip()] = {h: int(row[i]) if i < len(row) and isinstance(row[i], (int, float)) else None for i, h in rr["pcols"]}
    return out


for label, series, code in [("sword_diagnoses", "sword", "R"), ("sword_individuals", "sword", "T"),
                            ("epiderm_diagnoses", "epiderm", "R"), ("epiderm_individuals", "epiderm", "T")]:
    tbl = raw_country_table(series, code, "Total")
    for c in ["England", "Scotland", "Wales"]:
        g = res["country"][label][c]
        chk("country", f"{label}_{c}",
            g["2017_2019"] == tbl[c]["2017-2019"] and g["2020_2022"] == tbl[c]["2020-2022"]
            and g["2023_2025"] == tbl[c]["2023-2025"]
            and g["pct_2017_2019_to_2020_2022"] == pct_change(tbl[c]["2017-2019"], tbl[c]["2020-2022"])
            and g["pct_2017_2019_to_2023_2025"] == pct_change(tbl[c]["2017-2019"], tbl[c]["2023-2025"]),
            (g, tbl[c]))

# country suppression audit recompute independently (all sexes, codes, periods)
diag_map = {}
for series in ["sword", "epiderm"]:
    rr = raw_country[series]
    for row in rr["rows"]:
        code = str(row[2]).strip()
        if code not in ("R", "T"):
            diag_map.setdefault(series, {})[code] = str(row[3]).strip()


def nat_avg(series, sex, code, years):
    data = sword if series == "sword" else skin
    if code == "R":
        k = "Total number of diagnoses" if sex == "Total" else ("Female" if sex == "Female" else "Male")
        totsex = "Total number of diagnoses"
        if sex == "Total":
            return sum(data[("Total", totsex)][y] for y in years) / len(years)
        return sum(data[(sex, totsex)][y] for y in years) / len(years)
    if code == "T":
        k = "Total number of individuals"
        if sex == "Total":
            return sum(data[("Total", k)][y] for y in years) / len(years)
        return sum(data[(sex, k)][y] for y in years) / len(years)
    label = diag_map[series][code]
    if series == "sword" and label.lower().startswith("pneumoconiosis"):
        cname = "Pneumoconiosis (Total) [2]"
    else:
        pools = SWORD_TOPS_RAW if series == "sword" else SKIN_TOPS_RAW
        clean_pool = [(c, re.sub(r"\s*\[\d+\]\s*$", "", c).strip()) for c in pools]
        cname = [raw for raw, clean in clean_pool
                 if clean.lower() == label.lower() or label.lower().startswith(clean.lower())
                 or clean.lower().startswith(label.lower())][0]
    return sum(data[(sex, cname)][y] for y in years) / len(years)


for series in ["sword", "epiderm"]:
    rr = raw_country[series]
    periods = [h for _, h in rr["pcols"]]
    sexes = sorted(set(str(row[1]).strip() for row in rr["rows"] if row[0] is not None))
    codes = sorted(set(str(row[2]).strip() for row in rr["rows"] if row[0] is not None))
    cells = []
    for sex in sexes:
        for code in codes:
            for p in periods:
                ys = list(range(int(p.split("-")[0]), int(p.split("-")[1]) + 1))
                nat = nat_avg(series, sex, code, ys)
                s = 0
                for c in ["England", "Scotland", "Wales"]:
                    for row in rr["rows"]:
                        if str(row[0]).strip() == c and str(row[1]).strip() == sex and str(row[2]).strip() == code:
                            i = [j for j, h in rr["pcols"] if h == p][0]
                            if isinstance(row[i], (int, float)):
                                s += row[i]
                cells.append(round(s - nat, 2))
    got = res["country"]["suppression_audit"][series]
    chk("country_audit", f"{series}_cells", len(cells) == got["n_cells"], (len(cells), got["n_cells"]))
    chk("country_audit", f"{series}_deficits", sum(1 for d in cells if d < -1.5) == got["deficit_cells_gt_1_5"],
        (sum(1 for d in cells if d < -1.5), got["deficit_cells_gt_1_5"]))
    chk("country_audit", f"{series}_never_above", max(cells) <= 1.5, max(cells))
    chk("country_audit", f"{series}_max_deficit", min(cells) == got["max_deficit"], (min(cells), got["max_deficit"]))

# age recompute
ast = raw_age["sword"][("Asthma", "Total")]
cdf = raw_age["epiderm"][("Contact dermatitis", "Female")]
cdm = raw_age["epiderm"][("Contact dermatitis", "Male")]
chk("age", "asthma_bins", all(abs(ast[b] - res["age"]["sword_asthma_total"][b]) < 1e-9 for b in ast))
chk("age", "cd_female_bins", all(abs(cdf[b] - res["age"]["skin_cd_female"][b]) < 1e-9 for b in cdf))
chk("age", "cd_male_bins", all(abs(cdm[b] - res["age"]["skin_cd_male"][b]) < 1e-9 for b in cdm))
chk("age", "under35_female", round(cdf["16-25"] + cdf["25-34"], 3) == res["age"]["under35_sum"]["female"] == 0.55)
chk("age", "under35_male", round(cdm["16-25"] + cdm["25-34"], 3) == res["age"]["under35_sum"]["male"])
chk("age", "asthma_report_match", all(abs(ast[b] - v) <= 0.001 for b, v in {"25-34": 0.17, "35-44": 0.17, "45-54": 0.25, "55-64": 0.29}.items()))

# three-year recompute: totals vs annual means, top5, agents per case
GYEARS = {"sword": sword_years, "epiderm": skin_years}
for table, (fname, sheet, tabel2, sex_col, name_col, code_col) in zip(["thorr04", "thorr05", "thorr06", "thors04", "thors05", "thors06"], TY_SPECS):
    rr = raw_ty[table]
    series = "sword" if table.startswith("thorr") else "epiderm"
    catname = "Asthma" if series == "sword" else "Contact dermatitis"
    data = sword if series == "sword" else skin
    checks = []
    for row in rr["rows"]:
        nm = str(row[name_col]).strip() if name_col < len(row) and row[name_col] is not None else ""
        if nm not in ("Total cases", "Total number of cases"):
            continue
        sex = str(row[sex_col]).strip()
        cat_raw = [c for c in (SWORD_TOPS_RAW if series == "sword" else SKIN_TOPS_RAW)
                   if re.sub(r"\s*\[\d+\]\s*$", "", c).strip() == catname][0]
        for i, p in rr["pcols"]:
            if i >= len(row) or not isinstance(row[i], (int, float)):
                continue
            ys = list(range(int(p.split("-")[0]), int(p.split("-")[1]) + 1))
            if sex == "Total":
                nat = sum(data[("Total", cat_raw)][y] for y in ys) / len(ys)
            else:
                nat = sum(data[(sex, cat_raw)][y] for y in ys) / len(ys)
            checks.append(round(row[i] - nat, 2))
    got = res["three_year"]["totals_check"][table]
    chk("three_year", f"{table}_maxdev", round(max(abs(x) for x in checks), 2) == got["max_abs_dev"],
        (round(max(abs(x) for x in checks), 2), got["max_abs_dev"]))
    chk("three_year", f"{table}_ncell", len(checks) == got["n_cells"])
    chk("three_year", f"{table}_allwithin", all(abs(x) <= 1.5 for x in checks))

# top5 recompute directly from XML 2023-2025 Total rows
def xml_top(table, level, sex, period):
    fname, sheet, _, sex_col, name_col, code_col = [(s[0], s[1], s[2], s[3], s[4], s[5]) for s in TY_SPECS if s[2] == table][0]
    rr = raw_ty[table]
    hdr = rr["hdr"]
    pidx = [i for i, h in enumerate(hdr) if h == period][0]
    vals = []
    total_names = {"Total cases", "Total number of cases", "Total causative substances", "Total number of causative substances"}
    for row in rr["rows"]:
        nm = str(row[name_col]).strip() if name_col < len(row) and row[name_col] is not None else ""
        if nm in total_names:
            continue
        sx = str(row[sex_col]).strip() if sex_col < len(row) and row[sex_col] is not None else ""
        if sx != sex:
            continue
        if table in ("thorr04", "thors04"):
            code = "" if code_col >= len(row) or row[code_col] in (None, "") else str(row[code_col]).strip()
            lv = "major" if len(code) == 1 else ("unit" if len(code) == 4 else "other")
        elif table in ("thorr05", "thors05"):
            div = str(row[code_col]).strip() if code_col < len(row) and row[code_col] not in (None, "") else ""
            code = str(row[code_col - 1]).strip() if False else ""
            lv = "division" if div else "section"
        else:
            lv = "agent"
        if lv != level:
            continue
        if pidx < len(row) and isinstance(row[pidx], (int, float)):
            vals.append((nm, int(row[pidx])))
    vals.sort(key=lambda x: (-x[1], x[0]))
    return vals[:5]


top_checks = [
    ("thorr04", "major", "thorr04_occupation_major_asthma"),
    ("thorr05", "section", "thorr05_industry_section_asthma"),
    ("thorr06", "agent", "thorr06_agent_asthma"),
    ("thors04", "major", "thors04_occupation_major_contact_dermatitis"),
    ("thors05", "section", "thors05_industry_section_contact_dermatitis"),
    ("thors06", "agent", "thors06_substance_contact_dermatitis"),
]
for table, level, key in top_checks:
    exp = xml_top(table, level, "Total", "2023-2025")
    got = [(x["name"], x["value"]) for x in res["three_year"]["top5_2023_2025"][key]["top5"]]
    chk("three_year_top5", key, exp == got, (exp, got))

# agents per case from raw XML
for table, sub_name, case_name, key in [
    ("thorr06", "Total causative substances", "Total number of cases", "thorr06"),
    ("thors06", "Total number of causative substances", "Total number of cases", "thors06"),
]:
    rr = raw_ty[table]
    hdr = rr["hdr"]
    pidx = {h: i for i, h in enumerate(hdr) if re.match(r"^\d{4}-\d{4}$", h) and int(h.split("-")[1]) - int(h.split("-")[0]) == 2}
    sub_row = case_row = None
    for row in rr["rows"]:
        ncol = 3 if table == "thors06" else 4
        nm = str(row[ncol]).strip() if len(row) > ncol and row[ncol] is not None else ""
        sx = str(row[2]).strip() if len(row) > 2 and row[2] is not None else ""
        if sx != "Total":
            continue
        if nm == sub_name:
            sub_row = row
        if nm == case_name:
            case_row = row
    for p, i in sorted(pidx.items(), key=lambda kv: kv[0]):
        exp = round(sub_row[i] / case_row[i], 2)
        got = [x for x in res["three_year"]["agents_per_case"][key] if x["period"] == p][0]
        chk("three_year_agents", f"{key}_{p}", got["agents_per_case"] == exp and got["substances"] == sub_row[i] and got["cases"] == case_row[i],
            (got, exp))

# THORS06 2023-2025 sum gap from raw XML
rr = raw_ty["thors06"]
pidx = rr["hdr"].index("2023-2025")
tot_sub = tot_case = None
s_sum = 0
nrows = 0
for row in rr["rows"]:
    nm = str(row[3]).strip() if len(row) > 3 and row[3] is not None else ""
    if nm == "Total number of causative substances":
        tot_sub = row[pidx]
    elif nm == "Total number of cases":
        tot_case = row[pidx]
    else:
        nrows += 1
        if isinstance(row[pidx], (int, float)):
            s_sum += row[pidx]
chk("three_year_agents", "thors06_590_612", (s_sum, tot_sub, tot_sub - s_sum, nrows) == (590, 612, 22, 33),
    (s_sum, tot_sub, nrows))
got_gap = res["three_year"]["agent_sum_audit"]["summary"]["thors06_2023_2025"]
chk("three_year_agents", "thors06_gap_value", got_gap["sum_all"] == s_sum and got_gap["printed_total_substances"] == tot_sub
    and got_gap["diff_excl_unknown_minus_printed"] == s_sum - tot_sub)

# silicosis numbers / reconciliation
sil = {y: sword[("Total", "Silicosis (Total)")][y] for y in sword_years}
eng = {y: sword[("Total", "Silicosis due to engineered stone")][y] for y in sword_years}
eng_total = sum(eng.values())
chk("silicosis", "eng_total", eng_total == 44 and res["silicosis"]["engineered_total_1999_2025"] == 44)
chk("silicosis", "eng_2023_2025", sum(eng[y] for y in range(2023, 2026)) == 42)
chk("silicosis", "eng_2025_20", eng[2025] == 20 and res["silicosis"]["engineered_annual_2017_2025"]["2025"] == 20)
chk("silicosis", "sil_2025_49_2024_42", sil[2025] == 49 and sil[2024] == 42)
sub4 = {y: sum(sword[("Total", c)][y] for c in ["Asbestosis", "Silicosis (Total)",
        "Coal worker\u2019s pneumoconiosis", "Other pneumoconiosis"]) for y in sword_years}
pne = {y: sword[("Total", "Pneumoconiosis (Total) [2]")][y] for y in sword_years}
diffs = {y: sub4[y] - pne[y] for y in sword_years}
chk("silicosis", "sub_exceed_count", sum(1 for y in diffs if diffs[y] > 0) == 26,
    sum(1 for y in diffs if diffs[y] > 0))
maxy = max(diffs, key=lambda y: diffs[y])
chk("silicosis", "sub_max_73_2011", diffs[maxy] == 73 and maxy == 2011, (maxy, diffs[maxy]))
chk("silicosis", "sub_2025_2", diffs[2025] == 2)
chk("silicosis", "sil_mean_2010_2019", res["silicosis"]["sil_mean_2010_2019"] == round(sum(sil[y] for y in range(2010, 2020)) / 10, 2))

# reconciliation items recomputed
rec = res["reconciliation"]["items"]
chk("reconciliation", "n_items", len(rec) == 40, len(rec))
by_id = {x["id"]: x for x in rec}
chk("reconciliation", "eng_2025_mismatch", by_id["eng_2025"]["table_value"] == 20 and by_id["eng_2025"]["report_value"] == 19 and by_id["eng_2025"]["status"] == "mismatch")
chk("reconciliation", "eng_cum_mismatch", by_id["eng_cumulative"]["table_value"] == 44 and by_id["eng_cumulative"]["report_value"] == 43 and by_id["eng_cumulative"]["status"] == "mismatch")
chk("reconciliation", "thors06_gap", by_id["thors06_2023_2025_sum"]["difference"] == -22 and by_id["thors06_2023_2025_sum"]["status"] == "internal_gap")
chk("reconciliation", "skin_under35_mismatch", by_id["skin_female_under35_claim"]["status"] == "narrative_mismatch" and by_id["skin_male_under35_claim"]["status"] == "narrative_mismatch")
chk("reconciliation", "summary", res["reconciliation"]["summary"]["items_total"] == 40 and res["reconciliation"]["summary"]["all_items_explained_or_handled"] is True)
for x in rec:
    if x["status"] == "match":
        chk("reconciliation", f"match_{x['id']}", x["table_value"] == x["report_value"] or abs((x["difference"] or 0)) <= 0.051,
            x)
    if x["status"] == "mismatch":
        chk("reconciliation", f"mismatch_{x['id']}", abs((x["table_value"] - x["report_value"]) - x["difference"]) <= 0.011, x)

# external anchors recompute / quote check
texts = {}
for fn in ["asthma.txt", "skin.txt", "pneumoconiosis-and-silicosis.txt", "perosh_thor_2025.txt",
           "thor-background-quality-report.txt", "respiratory-diseases.txt"]:
    texts[fn] = re.sub(r"\s+", " ", (CACHE / fn).read_text(encoding="utf-8", errors="replace")).strip()
for k, q in res["report_quotes"].items():
    chk("report_quotes", k, q["substring"] in texts[q["file"]] and q["present"] is True, q["substring"][:60])
chk("external", "asthma_cases", res["external_anchors"]["hse_asthma_2026_report"]["controls"]["cases_match"] is True)
chk("external", "skin_cases", res["external_anchors"]["hse_skin_2026_report"]["controls"]["total_2025"] == 273)
chk("external", "sil_cases", res["external_anchors"]["hse_silicosis_2026_report"]["controls"]["thor_2025"] == 49)
chk("external", "gittins_doi", res["external_anchors"]["gittins_2025_epicoh_abstract"]["doi"] == "10.1136/oemed-2025-epicohabstracts.267")
mv = res["external_anchors"]["model_vs_raw_gap"]
chk("external", "model_gap_sword_2010_2025", mv["sword"]["raw_2010_2025_annual_pct"] == indep_trend(list(range(2010, 2026)), [annual["sword"]["diagnoses"][y] for y in range(2010, 2026)])["annual_pct_change"])
cd = [sword[("Total", "Asthma")][y] for y in range(2010, 2026)]
chk("external", "model_gap_sword_gap_value", round(mv["sword"]["raw_2010_2025_annual_pct"] - (-3.25), 2) == mv["sword"]["gap_2010_2025_pp"])
cd_counts = [skin[("Total", "Contact dermatitis")][y] for y in range(2010, 2026)]
chk("external", "cd_trend_2010_2025", mv["epiderm"]["raw_cd_2010_2025_annual_pct"] == indep_trend(list(range(2010, 2026)), cd_counts)["annual_pct_change"])
chk("external", "cd_2019_2025", mv["epiderm"]["raw_cd_2019_2025_pct"] == pct_change(cd_counts[9], cd_counts[15]))
chk("external", "ratio_222_988", round(222 / 988 * 100, 2) == 22.47)
chk("external", "n_anchor_groups", res["external_anchors"]["n_anchor_groups"] >= 4)

# verdict / self checks
chk("verdict", "main_assertions_failed_0", res["assertions_total"] >= 500 and res["assertions_failed"] == 0,
    (res["assertions_total"], res["assertions_failed"]))
chk("verdict", "decision_GO", res["verdict"]["decision"] == "GO")
chk("verdict", "prelocked_all_pass", all(p["pass"] for p in res["verdict"]["prelocked_rules"]))
chk("verdict", "reconciliation_panel_40", len(list(csv.DictReader(open(OUT / "reconciliation_panel.csv", encoding="utf-8")))) == 40)

failed = CHECKS["failed"]
out = {
    "task": "B-25",
    "stage": 2,
    "generated_at": datetime.now().isoformat(timespec="seconds"),
    "method": "Independent re-read of the 12 cached xlsx files via a self-written OOXML zip/XML parser (zipfile + xml.etree.ElementTree; no openpyxl, no pandas), independent recomputation of panels and key results, compared against results_stage2.json.",
    "assertions_total": CHECKS["n"],
    "assertions_failed": failed,
    "assertions_by_group": CHECKS["by_group"],
    "failures": CHECKS["failures"],
    "status": "PASS" if failed == 0 else "FAIL",
    "files_checked": {
        "annual_rows": len(annual_rows), "category_rows": len(cat_rows), "silicosis_rows": len(sil_rows),
        "three_year_rows": len(ty_rows), "country_rows": len(country_rows), "age_rows": len(age_rows),
    },
}
(OUT / "verify_stage2_result.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
print("assertions:", CHECKS["n"], "failed:", failed)
print("by group:", {k: v for k, v in CHECKS["by_group"].items() if v["failed"]})
if failed:
    for f in CHECKS["failures"][:30]:
        print("FAIL:", f)
    raise SystemExit(1)
