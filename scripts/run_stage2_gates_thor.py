# -*- coding: utf-8 -*-
"""Run writing_check, gate_text and writing-gate on the 3 Stage 2 docs and save a log."""
import json
import os
import re
import subprocess
import sys

sys.stdout.reconfigure(encoding="utf-8")

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
S2 = os.path.join(ROOT, "论文流水线", "阶段2-B-THOR职业病监测审计")
WRITING_CHECK = os.path.join(ROOT, "_ops", "scripts", "writing_check.py")
GATE_TEXT = r"C:\Users\ThinkBook\.dsh\skills\submission-gate\scripts\gate_text.py"
WRITING_GATE = r"C:\Users\ThinkBook\.dsh\tools\writing-gate\writing-gate.py"

docs = ["分析计划.md", "数据字典.md", "结果.md"]
log = {"task": "B-25", "generated": "2026-12-27", "docs": {}}
for d in docs:
    p = os.path.join(S2, d)
    entry = {}
    for name, cmd in [
        ("writing_check", [sys.executable, WRITING_CHECK, p]),
        ("gate_text", [sys.executable, GATE_TEXT, p]),
        ("writing_gate", [sys.executable, WRITING_GATE, p]),
    ]:
        r = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace")
        out = r.stdout + r.stderr
        entry[name] = {"returncode": r.returncode, "tail": out[-2000:]}
        if name == "writing_check":
            entry[name]["passed"] = "结论: 通过" in out
        elif name == "gate_text":
            m = re.search(r"FAIL (\d+) / WARN (\d+)", out)
            entry[name]["fail"] = int(m.group(1)) if m else None
            entry[name]["warn"] = int(m.group(2)) if m else None
            entry[name]["passed"] = bool(m and int(m.group(1)) == 0 and int(m.group(2)) == 0)
        elif name == "writing_gate":
            m = re.search(r"AI 率: ([\d.]+)", out)
            entry[name]["ai_rate"] = float(m.group(1)) if m else None
            entry[name]["verdict"] = "PASS" if "判定: **PASS**" in out else ("PASS_WITH_WARN" if "判定: **PASS_WITH_WARN**" in out else "FAIL")
            entry[name]["passed"] = ("判定: **PASS**" in out)
    log["docs"][d] = entry
    print(d, {k: (v.get("passed"), v.get("fail"), v.get("warn"), v.get("ai_rate"), v.get("verdict")) for k, v in entry.items()})
log["all_passed"] = all(v.get("passed") for doc in log["docs"].values() for v in doc.values())
with open(os.path.join(S2, "stage2_gates_log.json"), "w", encoding="utf-8") as f:
    json.dump(log, f, ensure_ascii=False, indent=1)
print("all passed:", log["all_passed"])
if not log["all_passed"]:
    raise SystemExit(1)
