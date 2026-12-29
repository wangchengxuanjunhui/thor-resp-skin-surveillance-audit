# -*- coding: utf-8 -*-
"""Build the DWP IIDB external-control series for the THOR measurement audit (PHR upgrade, 2026-12-29).

Sources:
  - IIDB01 (HSE/DWP, published 19 November 2026), Great Britain, Total gender, "all IIDB"
  - THOR SWORD / EPIDERM annual diagnoses (stage-1 source tables, already audited)

Outputs (written next to this script's --out argument):
  - iidb_external_control_2015_2025.csv
  - iidb_external_control_result.json
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import json
import math
from pathlib import Path

import openpyxl

# Prespecified disease-code groupings (see IIDB01 "Prescribed Disease" labels).
RESPIRATORY_CODES = ["D1", "D2", "D3", "D7", "D8", "D8A", "D9", "D10", "D11", "D12", "D13", "B6", "C34"]
RESPIRATORY_UPPER_CODES = ["D4", "D6"]
SKIN_CODES = ["D5", "C21", "C25", "C30", "C33"]
KEY_CODES = ["D1", "D3", "D5", "D7", "D8", "D8A", "D9", "D12"]


def parse_num(v):
    if v is None:
        return None
    if isinstance(v, (int, float)):
        return float(v)
    s = str(v).strip()
    if s in {"", "-", "–", "—"}:
        return 0.0
    if s.upper() == "NP":
        return None
    try:
        return float(s.replace(",", ""))
    except ValueError:
        return None


def load_iidb(path: Path):
    wb = openpyxl.load_workbook(path, data_only=True)
    ws = wb["IIDB01"]
    header = [ws.cell(8, c).value for c in range(1, ws.max_column + 1)]
    col = {str(header[i]): i for i in range(len(header))}
    years = [str(y) for y in range(2015, 2026)]
    series = {}
    codes = {}
    for r in range(9, ws.max_row + 1):
        row = [ws.cell(r, c).value for c in range(1, ws.max_column + 1)]
        if row[0] != "Great Britain":
            continue
        if row[4] != "Total" or row[5] != "all IIDB":
            continue
        name = str(row[1]).strip()
        if name == "Total":
            code = "TOTAL"
        else:
            code = name.split(" ")[0]
        vals = {}
        for y in years:
            vals[y] = parse_num(row[col[y]])
        # keep first occurrence per code
        if code not in series:
            series[code] = vals
            codes[code] = name
    return series, codes


def comp_series(series, codes_list, years):
    out = {}
    for y in years:
        vals = [series[c][y] for c in codes_list if c in series and series[c][y] is not None]
        out[y] = None if not vals else sum(vals)
    return out


def pct_change(a, b):
    if a is None or b is None or a == 0:
        return None
    return (b - a) / a * 100.0


def poisson_band(a, b):
    """95% Poisson log-ratio band on percentage change, same approximation as the manuscript."""
    if a is None or b is None or a <= 0 or b <= 0:
        return None
    se = math.sqrt(1.0 / a + 1.0 / b)
    lo = (math.exp(math.log(b / a) - 1.96 * se) - 1) * 100.0
    hi = (math.exp(math.log(b / a) + 1.96 * se) - 1) * 100.0
    return [round(lo, 2), round(hi, 2)]


def load_thor(path: Path):
    out = {}
    with path.open("r", encoding="utf-8-sig", newline="") as f:
        for row in csv.DictReader(f):
            out[row["year"]] = int(row["diagnoses"])
    return out


def pearson(xs, ys):
    n = len(xs)
    if n < 3:
        return None
    mx = sum(xs) / n
    my = sum(ys) / n
    sxx = sum((x - mx) ** 2 for x in xs)
    syy = sum((y - my) ** 2 for y in ys)
    sxy = sum((x - mx) * (y - my) for x, y in zip(xs, ys))
    if sxx == 0 or syy == 0:
        return None
    return sxy / math.sqrt(sxx * syy)


def log_changes(series, y0, y1):
    keys = [str(y) for y in range(y0, y1 + 1)]
    out = []
    for a, b in zip(keys[:-1], keys[1:]):
        va, vb = series.get(a), series.get(b)
        if va and vb and va > 0 and vb > 0:
            out.append((b, math.log(vb / va) * 100.0))
        else:
            out.append((b, None))
    return out


def concordance(a, b, y0, y1):
    la = dict(log_changes(a, y0, y1))
    lb = dict(log_changes(b, y0, y1))
    pairs = [(la[k], lb[k], k) for k in la if la[k] is not None and lb[k] is not None]
    same = sum(1 for x, y, _ in pairs if (x > 0) == (y > 0))
    r = pearson([x for x, _, _ in pairs], [y for _, y, _ in pairs]) if len(pairs) >= 3 else None
    return {"n": len(pairs), "same_sign": same, "pearson_r_log_change": None if r is None else round(r, 3)}


def sha256(path: Path):
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--iidb", required=True)
    ap.add_argument("--sword", required=True)
    ap.add_argument("--epiderm", required=True)
    ap.add_argument("--out", required=True)
    args = ap.parse_args()

    iidb_path = Path(args.iidb)
    outdir = Path(args.out)
    outdir.mkdir(parents=True, exist_ok=True)
    series, codes = load_iidb(iidb_path)
    years = [str(y) for y in range(2015, 2026)]
    assert "TOTAL" in series and "D1" in series, "IIDB01 parse failed"
    for c in RESPIRATORY_CODES + RESPIRATORY_UPPER_CODES + SKIN_CODES:
        assert c in series, f"missing code {c}"

    derived = {
        "IIDB_ALL": series["TOTAL"],
        "IIDB_RESPIRATORY_CORE": comp_series(series, RESPIRATORY_CODES, years),
        "IIDB_RESPIRATORY_WITH_UPPER": comp_series(series, RESPIRATORY_CODES + RESPIRATORY_UPPER_CODES, years),
        "IIDB_SKIN": comp_series(series, SKIN_CODES, years),
    }
    for c in KEY_CODES:
        derived[f"IIDB_{c}"] = series[c]

    sword = load_thor(Path(args.sword))
    epiderm = load_thor(Path(args.epiderm))
    derived["THOR_SWORD"] = {y: float(sword[y]) for y in years}
    derived["THOR_EPIDERM"] = {y: float(epiderm[y]) for y in years}

    # -- CSV output --
    csv_path = outdir / "iidb_external_control_2015_2025.csv"
    header = ["series", "label"] + years
    labels = {k: codes.get(k.replace("IIDB_", ""), k) for k in derived}
    labels["IIDB_ALL"] = "All prescribed diseases (IIDB total)"
    labels["IIDB_RESPIRATORY_CORE"] = "Respiratory composite (D1,D2,D3,D7,D8,D8A,D9,D10,D11,D12,D13,B6,C34)"
    labels["IIDB_RESPIRATORY_WITH_UPPER"] = "Respiratory composite including D4 and D6"
    labels["IIDB_SKIN"] = "Skin composite (D5,C21,C25,C30,C33)"
    labels["THOR_SWORD"] = "THOR SWORD diagnoses (Great Britain)"
    labels["THOR_EPIDERM"] = "THOR EPIDERM diagnoses (Great Britain)"
    with csv_path.open("w", encoding="utf-8-sig", newline="") as f:
        w = csv.writer(f)
        w.writerow(header)
        for k, s in derived.items():
            w.writerow([k, labels.get(k, k)] + ["" if s[y] is None else int(round(s[y])) for y in years])

    # -- metrics --
    metrics = {}
    for k, s in derived.items():
        a19, a20, a25 = s.get("2019"), s.get("2020"), s.get("2025")
        metrics[k] = {
            "2019": a19, "2020": a20, "2025": a25,
            "chg_2019_2020_pct": None if pct_change(a19, a20) is None else round(pct_change(a19, a20), 2),
            "band_2019_2020_poisson95": poisson_band(a19, a20),
            "chg_2019_2025_pct": None if pct_change(a19, a25) is None else round(pct_change(a19, a25), 2),
            "band_2019_2025_poisson95": poisson_band(a19, a25),
            "chg_2020_2025_pct": None if pct_change(a20, a25) is None else round(pct_change(a20, a25), 2),
            "band_2020_2025_poisson95": poisson_band(a20, a25),
            "ratio_2025_to_2020": None if not a20 or a25 is None else round(a25 / a20, 3),
        }

    conc = {
        "2015_2025_resp_vs_SWORD": concordance(derived["IIDB_RESPIRATORY_CORE"], derived["THOR_SWORD"], 2015, 2025),
        "2019_2025_resp_vs_SWORD": concordance(derived["IIDB_RESPIRATORY_CORE"], derived["THOR_SWORD"], 2019, 2025),
        "2015_2025_IIDB_D1_vs_SWORD": concordance(derived["IIDB_D1"], derived["THOR_SWORD"], 2015, 2025),
        "2015_2025_IIDB_D9_vs_SWORD": concordance(derived["IIDB_D9"], derived["THOR_SWORD"], 2015, 2025),
        "2015_2025_IIDB_D7_vs_SWORD": concordance(derived["IIDB_D7"], derived["THOR_SWORD"], 2015, 2025),
        "2015_2025_skin_vs_EPIDERM": concordance(derived["IIDB_SKIN"], derived["THOR_EPIDERM"], 2015, 2025),
        "2015_2025_D5_vs_EPIDERM": concordance(derived["IIDB_D5"], derived["THOR_EPIDERM"], 2015, 2025),
    }

    # Specificity check: diseases prioritised for assessment (D3, D8, D8A) versus non-prioritised respiratory.
    prio = {y: sum(series[c][y] for c in ["D8", "D8A", "D3"] if series[c][y] is not None) for y in years}
    nonprio = {y: sum(series[c][y] for c in ["D1", "D7", "D9", "D12"] if series[c][y] is not None) for y in years}
    spec = {
        "prioritised_D3_D8_D8A": {
            "2019": prio["2019"], "2020": prio["2020"], "2025": prio["2025"],
            "chg_2019_2020_pct": round(pct_change(prio["2019"], prio["2020"]), 2),
            "chg_2020_2025_pct": round(pct_change(prio["2020"], prio["2025"]), 2),
        },
        "non_prioritised_D1_D7_D9_D12": {
            "2019": nonprio["2019"], "2020": nonprio["2020"], "2025": nonprio["2025"],
            "chg_2019_2020_pct": round(pct_change(nonprio["2019"], nonprio["2020"]), 2),
            "chg_2020_2025_pct": round(pct_change(nonprio["2020"], nonprio["2025"]), 2),
        },
    }

    # Shock concordance: direction of the 2019-2020 and 2020-2025 changes across the IIDB key series.
    shock_neg_2019_2020 = [k for k in ["IIDB_ALL", "IIDB_RESPIRATORY_CORE", "IIDB_D1", "IIDB_D3", "IIDB_D7", "IIDB_D8", "IIDB_D8A", "IIDB_D9", "IIDB_D12", "IIDB_D5"]
                           if metrics[k]["chg_2019_2020_pct"] is not None and metrics[k]["chg_2019_2020_pct"] < 0]
    shock = {
        "all_key_series_fell_2019_2020": len(shock_neg_2019_2020) == 10,
        "key_series_falling_2019_2020": shock_neg_2019_2020,
        "resp_core_vs_SWORD_2019_2020": [metrics["IIDB_RESPIRATORY_CORE"]["chg_2019_2020_pct"], metrics["THOR_SWORD"]["chg_2019_2020_pct"]],
        "resp_core_vs_SWORD_2020_2025": [metrics["IIDB_RESPIRATORY_CORE"]["chg_2020_2025_pct"], metrics["THOR_SWORD"]["chg_2020_2025_pct"]],
        "D3_vs_EPIDERM_2020_2025": [metrics["IIDB_D3"]["chg_2020_2025_pct"], metrics["THOR_EPIDERM"]["chg_2020_2025_pct"]],
    }

    # Internal verification: every IIDB value is a multiple of 5 or 0; 2019 baseline matches the source cell.
    checks = {
        ("D1", "2019"): 1060, ("D1", "2020"): 315, ("D1", "2025"): 875,
        ("D3", "2019"): 2025, ("D3", "2020"): 1910, ("D3", "2025"): 1660,
        ("D5", "2019"): 10, ("D5", "2020"): 0, ("D5", "2025"): 5,
        ("D7", "2019"): 30, ("D7", "2020"): 20, ("D7", "2025"): 40,
        ("D9", "2019"): 510, ("D9", "2020"): 185, ("D9", "2025"): 335,
        ("D12", "2019"): 80, ("D12", "2020"): 30, ("D12", "2025"): 40,
    }
    for (c, y), expected in checks.items():
        assert series[c][y] == expected, f"source cell mismatch {c} {y}: {series[c][y]} != {expected}"
    assert derived["IIDB_RESPIRATORY_CORE"]["2019"] == 3955, derived["IIDB_RESPIRATORY_CORE"]["2019"]
    non_mult5 = []
    for c, vals in series.items():
        for y, v in vals.items():
            if v is not None and round(v) % 5 != 0:
                non_mult5.append((c, y, v))

    result = {
        "source": "HSE/DWP IIDB01 (published 19 November 2026), Great Britain, Total gender, all IIDB",
        "source_file": str(iidb_path.name),
        "source_sha256": sha256(iidb_path),
        "years": years,
        "disease_labels": {c: codes[c] for c in KEY_CODES + ["TOTAL"]},
        "series": {k: {y: (None if v is None else int(round(v))) for y, v in s.items()} for k, s in derived.items()},
        "metrics": metrics,
        "concordance_log_annual_changes": conc,
        "shock_concordance": shock,
        "specificity_prioritised_vs_nonprioritised_2019_2020": spec,
        "verification": {
            "source_cell_assertions": len(checks),
            "respiratory_composite_2019_equals_3955": derived["IIDB_RESPIRATORY_CORE"]["2019"] == 3955,
            "non_multiple_of_5_cells": non_mult5,
            "iidb_note": "Values rounded to nearest 5; '-' = zero or rounded to zero; figures for 2020 affected by reduced assessments during COVID-19; D3/D8/D8A prioritised for assessment.",
        },
    }
    json_path = outdir / "iidb_external_control_result.json"
    json_path.write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding="utf-8")

    print("CSV:", csv_path)
    print("JSON:", json_path)
    print("\nKey metrics (2019 -> 2020 | 2019 -> 2025 | 2020 -> 2025):")
    for k in ["THOR_SWORD", "IIDB_RESPIRATORY_CORE", "IIDB_ALL", "IIDB_D1", "IIDB_D3", "IIDB_D7", "IIDB_D8", "IIDB_D8A", "IIDB_D9", "IIDB_D12",
              "THOR_EPIDERM", "IIDB_SKIN", "IIDB_D5"]:
        m = metrics[k]
        print(f"{k:28s} {m['2019']:>7.0f} {m['2020']:>6.0f} {m['2025']:>6.0f} | "
              f"{str(m['chg_2019_2020_pct']):>8s} {str(m['chg_2019_2025_pct']):>8s} {str(m['chg_2020_2025_pct']):>8s} | band19-20 {m['band_2019_2020_poisson95']}")
    print("\nConcordance:", json.dumps(conc, ensure_ascii=False, indent=2))
    print("\nSpecificity:", json.dumps(spec, ensure_ascii=False, indent=2))
    print("\nNon-multiple-of-5 cells:", non_mult5[:10], "count", len(non_mult5))


if __name__ == "__main__":
    main()
