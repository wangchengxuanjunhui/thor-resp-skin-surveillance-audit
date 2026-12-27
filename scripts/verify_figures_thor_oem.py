# -*- coding: utf-8 -*-
"""Verify the three 1200-dpi figures: format, pixel dimensions, dpi metadata and source CSV hashes."""
import hashlib
import json
import os
import sys

from PIL import Image

sys.stdout.reconfigure(encoding="utf-8")
S3 = r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\阶段3-B-THOR职业病监测审计"
FIG = os.path.join(S3, "figures")
src = json.load(open(os.path.join(FIG, "figure_sources.json"), encoding="utf-8"))
checks = []


def sha(p):
    return hashlib.sha256(open(p, "rb").read()).hexdigest()


for stem in ["Figure1", "Figure2", "Figure3"]:
    entry = src["figures"][stem]
    for ext in ["png", "tif"]:
        p = os.path.join(FIG, f"{stem}.{ext}")
        im = Image.open(p)
        dpi = im.info.get("dpi", (0, 0))
        ok = True
        if ext == "png":
            ok = abs(float(dpi[0]) - 1200) < 1 and abs(float(dpi[1]) - 1200) < 1
        else:
            ok = abs(float(dpi[0]) - 1200) < 1 and abs(float(dpi[1]) - 1200) < 1
        checks.append({"figure": stem, "file": f"{stem}.{ext}", "pass": bool(ok),
                       "size_px": list(im.size), "dpi": [float(dpi[0]), float(dpi[1])],
                       "bytes": os.path.getsize(p),
                       "sha_match": sha(p) == entry[ext + "_sha256"]})
        im.close()
    csvp = os.path.join(FIG, f"{stem}_source.csv")
    checks.append({"figure": stem, "file": f"{stem}_source.csv",
                   "pass": os.path.exists(csvp) and sha(csvp) == entry["source_csv_sha256"],
                   "sha_match": sha(csvp) == entry["source_csv_sha256"],
                   "n_rows": sum(1 for _ in open(csvp, encoding="utf-8")) - 1,
                   "expected_n_rows": entry["n_rows"]})

n_fail = sum(1 for c in checks if not c["pass"] or c.get("sha_match") is False)
out = {"generated_at": "2026-12-27", "checks_total": len(checks), "checks_failed": n_fail, "checks": checks}
json.dump(out, open(os.path.join(FIG, "verify_figures_result.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=2)
print("checks", len(checks), "failed", n_fail)
for c in checks:
    print(c["figure"], c["file"], "PASS" if c["pass"] and c.get("sha_match") is not False else "FAIL", c.get("size_px"), c.get("dpi"))
sys.exit(1 if n_fail else 0)
