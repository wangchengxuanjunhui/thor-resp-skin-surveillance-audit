# -*- coding: utf-8 -*-
import re
import sys
sys.stdout.reconfigure(encoding="utf-8")
p = sys.argv[1] if len(sys.argv) > 1 else r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\阶段3-B-THOR职业病监测审计\Manuscript_en_v2_OEM.md"
t = open(p, encoding="utf-8").read()

def wc(s):
    return len(re.findall(r"[A-Za-z0-9][A-Za-z0-9'’\-–—×−.%/]*|[ρτ]", s))

a = t.split("## Abstract")[1].split("**Keywords:**")[0]
print("abstract words", wc(a))
k = t.split("## Key messages")[1].split("## Introduction")[0]
print("key messages words", wc(k))

def strip_tables(block):
    out = []
    in_table = False
    for line in block.splitlines():
        s = line.strip()
        if s.startswith("**Table ") or s.startswith("**Figure "):
            in_table = True
            continue
        if in_table:
            if s.startswith("|") or s.startswith("Note.") or s == "" or s.startswith("---|---") or s.startswith("**Figure "):
                continue
            in_table = False
        if s.startswith("Note."):
            continue
        out.append(line)
    return "\n".join(out)

body_start = t.split("## Introduction")[1].split("## Conflict of interest")[0]
prose = strip_tables(body_start)
print("main prose words", wc(prose))
for sec in ["Introduction", "Methods", "Results", "Discussion", "Conclusions"]:
    s = t.split("## " + sec)[1].split("\n## ")[0]
    print(sec, "prose", wc(strip_tables(s)), "all", wc(s))
print("tables", len(re.findall(r"\*\*Table \d\.", t)), "figures", len(re.findall(r"\*\*Figure \d\.", t)))
refs = re.findall(r"^\d+\.\s+", t.split("## References")[1].split("## Figure legends")[0], flags=re.M)
print("refs", len(refs))
print("em dashes", t.count("—"), "semicolons", t.count(";"))
leg = t.split("## Figure legends")[1]
print("figure legends words", wc(leg))
print("combined main+key+legends", wc(prose) + wc(k) + wc(leg))
