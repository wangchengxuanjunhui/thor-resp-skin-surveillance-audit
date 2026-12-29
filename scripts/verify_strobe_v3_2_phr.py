# -*- coding: utf-8 -*-
"""Independent verification of STROBE_checklist_en_v3.2_PHR.md against Manuscript_en_v3.2_PHR.md."""
import json
import os
import re
import sys

sys.stdout.reconfigure(encoding="utf-8")

S3 = r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\阶段3-B-THOR职业病监测审计"
PHR = os.path.join(S3, "PHR改投_20261229")
MS = os.path.join(S3, "Manuscript_en_v3.2_PHR.md")
ST = os.path.join(S3, "STROBE_checklist_en_v3.2_PHR.md")
OUT = os.path.join(PHR, "verify_strobe_v3_2_phr_result.json")

ms = open(MS, encoding="utf-8").read()
ms_lines = ms.splitlines()
st = open(ST, encoding="utf-8").read()
checks = []
def rec(name, ok, detail=""):
    checks.append({"name": name, "pass": bool(ok), "detail": detail})

# parse checklist table rows
rows = []
for line in st.splitlines():
    if line.startswith("| ") and not line.startswith("| #") and not line.startswith("|---"):
        parts = [p.strip() for p in line.strip().strip("|").split("|")]
        if len(parts) == 5 and re.match(r"^(1a|1b|[2-9]|1[0-9]|2[0-2])", parts[0]):
            rows.append(parts)
expected = ["1a", "1b", "2", "3", "4", "5", "6a", "6b", "7", "8", "9", "10", "11",
            "12a", "12b", "12c", "12d", "12e", "13a", "13b", "13c", "14a", "14b", "14c",
            "15", "16a", "16b", "16c", "17", "18", "19", "20", "21", "22"]
rec("row_count_34", len(rows) == 34, str(len(rows)))
rec("row_ids_order", [r[0] for r in rows] == expected, str([r[0] for r in rows]))
statuses = {}
for r in rows:
    statuses[r[3]] = statuses.get(r[3], 0) + 1
rec("status_counts", statuses == {"Reported": 31, "N/A": 3}, str(statuses))
rec("no_partial_pending", all(r[3] in ("Reported", "N/A") for r in rows))

# anchor verification
ANCHOR_RE = re.compile(r"L(\d+)(?:[–-]L?(\d+))?")
kw = {
    "1a": ["measurement audit"], "1b": ["practice implications"], "2": ["thor"],
    "3": ["we therefore conducted"], "4": ["study design"], "5": ["downloaded"],
    "7": ["poisson"], "8": ["suppressed"], "9": ["leave-one-category-out"],
    "10": ["12 excel tables", "reconciliation item"], "11": ["poisson"],
    "12a": ["statistical analysis"], "12b": ["sex, age and country"], "12c": ["suppressed"],
    "12d": ["poisson"], "12e": ["robustness checks"], "13a": ["12 excel tables"],
    "13b": ["suppressed"], "13c": ["appendix table a1"], "14a": ["category"],
    "14b": ["18 fell below", "18 sword", "18/324"], "15": ["table 1"],
    "16a": ["poisson"], "16b": ["suppressed", "sword"], "17": ["robustness", "sensitivit"],
    "18": ["principal findings", "conclusions"], "19": ["limitations"],
    "20": ["interpretation"], "21": ["generalis"], "22": ["funding", "conflict of interest"],
}
anchor_n = 0
kw_fail = []
for r in rows:
    item, loc = r[0], r[2]
    if loc == "—":
        continue
    hits = list(ANCHOR_RE.finditer(loc))
    if not hits:
        kw_fail.append(f"{item}: no anchor in '{loc}'")
        continue
    text = []
    for m in hits:
        a = int(m.group(1)); b = int(m.group(2)) if m.group(2) else a
        anchor_n += 1
        if not (1 <= a <= b <= len(ms_lines)):
            kw_fail.append(f"{item}: range {a}-{b} out of 1..{len(ms_lines)}")
            continue
        text.extend(ms_lines[a-1:b])
    blob = " ".join(text).lower()
    if item in kw:
        if not any(k in blob for k in kw[item]):
            kw_fail.append(f"{item}: keywords {kw[item]} not in anchored lines")
rec("anchors_valid", not kw_fail, "; ".join(kw_fail[:6]))
rec("anchor_count_ge_60", anchor_n >= 60, str(anchor_n))

# header counts against manuscript
m_wc = re.search(r"Word count:\*\*\s*([\d,]+) words main text.*?abstract (\d+) words", ms)
rec("ms_wordcount_line", m_wc is not None and m_wc.group(1) == "2,996" and m_wc.group(2) == "236",
    m_wc.groups() if m_wc else "")
rec("strobe_states_2996_236", "2,996 main-text words" in st and "236-word structured abstract" in st)
rec("strobe_v32_sync", "2025 conference abstract [31] and conference presentation [32]" in st and "complete annual reporter series" in st)
kw_line = [l for l in ms_lines if l.startswith("**Keywords:**")][0]
rec("keywords_6", len([k for k in kw_line.replace("**Keywords:**", "").split(";") if k.strip()]) == 6)
refs = re.findall(r"^\d+\. ", ms.split("## References")[1].split("## Tables")[0], flags=re.M)
rec("refs_34", len(refs) == 34, str(len(refs)))
rec("tables_2", len(re.findall(r"^\*\*Table \d+\.", ms, flags=re.M)) == 2)
rec("figures_3", len(re.findall(r"^\*\*Figure \d+\.", ms, flags=re.M)) == 3)
rec("strobe_no_internal", not any(k in st for k in ["Gate B", "gate B", "OEM", "oemed", "rejection", "R-02", "C:\\Users"]))
rec("strobe_summary_100pct", "31/31 = 100% of applicable" in st and "31/34 = 91.2%" in st)

failed = [c for c in checks if not c["pass"]]
json.dump({"checks": checks, "n": len(checks), "failed": len(failed)}, open(OUT, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("checks", len(checks), "failed", len(failed))
for c in failed:
    print("FAIL", c["name"], c["detail"])
if failed:
    sys.exit(1)
print("VERIFY STROBE PASS", OUT)
