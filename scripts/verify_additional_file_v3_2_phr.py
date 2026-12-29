# -*- coding: utf-8 -*-
"""Independent verification of Additional_file_1_PHR_v3.2.md and Appendix_PHR_v3.2.md."""
import json
import os
import re
import sys

sys.stdout.reconfigure(encoding="utf-8")

S2 = r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\阶段2-B-THOR职业病监测审计"
S3 = r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\阶段3-B-THOR职业病监测审计"
PHR = os.path.join(S3, "PHR改投_20261229")
AF1 = os.path.join(S3, "Additional_file_1_PHR_v3.2.md")
APP = os.path.join(S3, "Appendix_PHR_v3.2.md")
OUT = os.path.join(PHR, "verify_additional_file_v3_2_phr_result.json")

af1 = open(AF1, encoding="utf-8").read()
app = open(APP, encoding="utf-8").read()
iidb = json.load(open(os.path.join(PHR, "iidb_external_control_result.json"), encoding="utf-8"))
unc = json.load(open(os.path.join(PHR, "uncertainty_budget_result.json"), encoding="utf-8"))
chk = json.load(open(os.path.join(PHR, "public_surveillance_audit_checklist_result.json"), encoding="utf-8"))

checks = []
def rec(name, ok, detail=""):
    checks.append({"name": name, "pass": bool(ok), "detail": detail})

rec("af1_exists", os.path.getsize(AF1) > 50000, str(os.path.getsize(AF1)))
rec("appendix_exists", os.path.getsize(APP) > 40000, str(os.path.getsize(APP)))

# table headings
for name, txt, level in [("af1", af1, 3), ("app", app, 2)]:
    heads = re.findall(r"^#{2,3} Table (A\d+)\.", txt, flags=re.M)
    rec(f"{name}_tables_A1_A13", heads == [f"A{i}" for i in range(1, 14)], str(heads))

# A1
a1_block = app.split("## Table A1.")[1].split("## Table A2.")[0]
a1_rows = [l for l in a1_block.splitlines() if l.startswith("| ") and "Input" not in l and "---" not in l]
rec("a1_30_rows", len(a1_rows) == 30, str(len(a1_rows)))
rec("a1_iidb", "| iidb01.xlsx | 409,796 | 62dc59f5b3689b2d |" in a1_block)
rec("a1_note_dates", "27 December 2026" in a1_block and "29 December 2026" in a1_block and "30 cached inputs" in a1_block)

# A9 IIDB numbers from JSON
a9 = app.split("## Table A9.")[1].split("## Table A10.")[0]
expected_a9 = ["4,870", "2,970", "3,695", "-39.01", "-7.51", "-67.26", "134.55", "-16.95", "0.245", "0.337", "2,265", "2,095", "1,680", "550"]
missing = [x for x in expected_a9 if x not in a9]
rec("a9_values", not missing, str(missing))
rec("a9_annual_years", all(f"| {y} |" in a9 for y in iidb["years"]))
rec("a9_mentions_not_incidence", "not incident cases" in a9 and "not an incidence proxy" in a9)

# A10 16 rows and MC values
a10 = app.split("## Table A10.")[1].split("## Table A11.")[0]
a10_rows = [l for l in a10.splitlines() if l.startswith("| ") and not l.startswith("| Series") and "---" not in l]
rec("a10_16_rows", len(a10_rows) == 16, str(len(a10_rows)))
rec("a10_seed_draws", "200,000" in a10 and "20261229" in a10)
miss = []
for row in unc["percent_changes"]:
    s_lo = f"{row['mc_ci_low']:.2f}"
    s_hi = f"{row['mc_ci_high']:.2f}"
    if s_lo not in a10 or s_hi not in a10:
        miss.append((row["label"], s_lo, s_hi))
rec("a10_mc_bounds_present", not miss, str(miss[:3]))

# A11 contributions + bounds
a11 = app.split("## Table A11.")[1].split("## Table A12.")[0]
contrib_rows = [l for l in a11.split("**A11.1")[1].split("**A11.2")[0].splitlines() if l.startswith("| ") and "Series" not in l and "---" not in l]
rec("a11_contrib_18", len(contrib_rows) == 18, str(len(contrib_rows)))
expected_a11 = ["43.30", "37.80", "49.37", "82.98", "79.73", "86.04", "12.22", "30.89", "11.44", "29.67",
                "0.4703", "-16.70", "20.75", "2.201", "2.284", "53.27", "56.86", "38.07", "41.67",
                "131.52", "152.52", "0.13", "0.15", "142.02"]
missing = [x for x in expected_a11 if x not in a11]
rec("a11_values", not missing, str(missing))
supp_rows = [l for l in a11.split("**A11.4")[1].splitlines() if l.startswith("| ") and "Sex" not in l and "---" not in l]
rec("a11_supp_18_rows", len(supp_rows) == 18, str(len(supp_rows)))

# A12 checklist
a12 = app.split("## Table A12.")[1].split("## Table A13.")[0]
chk_rows = [l for l in a12.splitlines() if l.startswith("| ") and not l.startswith("| #") and "---" not in l]
rec("a12_12_rows", len(chk_rows) == 12, str(len(chk_rows)))
rec("a12_item1_30_inputs", "30 inputs SHA-256 hashed" in a12 and "IIDB01" in a12)
chk_md = open(os.path.join(PHR, "Public_surveillance_table_audit_checklist_v1.md"), encoding="utf-8").read()
md_names = []
for line in chk_md.splitlines():
    s = line.strip()
    if s.startswith("| ") and not s.startswith("| #") and not s.startswith("|---"):
        parts = [p.strip() for p in s.strip("|").split("|")]
        md_names.append(parts[1])
rec("a12_names_from_md", len(md_names) == 12 and all(n in a12 for n in md_names), str(len(md_names)))
rec("a12_60_assertions", "60 assertions" in a12)

# A13 script
a13 = app.split("## Table A13.")[1]
rec("a13_7_functions", all(fn in a13 for fn in chk["reusable_functions"]))
rec("a13_60_assertions", "60 assertions, 0 failed" in a13)
expected_demo = ["-16.67", "164", "162", "-8.839", "-12.981", "-4.500", "590", "612"]
missing = [x for x in expected_demo if x not in a13]
rec("a13_demo_values", not missing, str(missing))

# STROBE embedded in AF1
af1_strobe_sec = af1.split("## STROBE checklist")[1].split("## Appendix")[0]
rec("af1_strobe_34_rows", len(re.findall(r"^\| (?:1a|1b|[2-9]|1[0-9]|2[0-2])[a-e]? \|", af1_strobe_sec, flags=re.M)) == 34)
rec("af1_strobe_coverage", "31/31 = 100% of applicable" in af1)
rec("af1_no_internal_markers", not any(k in af1 for k in ["Gate B", "gate B", "rejection", "R-02", "C:\\Users", "OEM", "oemed-2026", "内部"]))
rec("app_no_internal_markers", not any(k in app for k in ["Gate B", "gate B", "rejection", "R-02", "C:\\Users", "OEM", "oemed-2026", "内部"]))
rec("af1_has_contents", "Appendix Tables A1–A13" in af1)
rec("af1_strobe_v32", "Manuscript: `Manuscript_en_v3.2_PHR.md`" in af1 and "236-word structured abstract" in af1 and "2,996 main-text words" in af1)
rec("af1_v32_sync", "2025 conference abstract [31] and conference presentation [32]" in af1 and "complete annual reporter series" in af1)
rec("a7_rounding_residual", "Documented rounding residual" in app and "Documented rounding residual" in af1)
rec("a7_table2_mapping", "rows 1-2 and 6 of Table 2 are match items" in app)

failed = [c for c in checks if not c["pass"]]
json.dump({"checks": checks, "n": len(checks), "failed": len(failed)}, open(OUT, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("checks", len(checks), "failed", len(failed))
for c in failed:
    print("FAIL", c["name"], c["detail"])
if failed:
    sys.exit(1)
print("VERIFY ADDITIONAL FILE PASS", OUT)
