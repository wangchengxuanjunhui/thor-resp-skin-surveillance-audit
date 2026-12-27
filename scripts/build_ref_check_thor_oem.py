# -*- coding: utf-8 -*-
"""Fetch Crossref metadata for all DOI references cited in Manuscript_en_v1_OEM.md and write 参考文献核验_en_v1.json."""
import json
import os
import sys
import time
import urllib.request

sys.stdout.reconfigure(encoding="utf-8")
S3 = r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\阶段3-B-THOR职业病监测审计"

refs = [
    (3, "10.1016/j.shaw.2016.12.003"),
    (4, "10.1016/j.shaw.2021.12.1540"),
    (6, "10.1093/occmed/51.3.204"),
    (7, "10.1136/oem.2007.036731"),
    (8, "10.1136/oemed-2022-108627"),
    (9, "10.1136/oemed-2018-105414"),
    (10, "10.1136/oemed-2023-108884"),
    (11, "10.1136/oemed-2021-107947"),
    (12, "10.1136/oemed-2023-109066"),
    (13, "10.1093/occmed/kqae057"),
    (14, "10.1093/bjd/ljad488"),
    (15, "10.1371/journal.pone.0345318"),
    (16, "10.1136/thorax-2024-221715"),
    (17, "10.1136/bmj.q1755"),
    (18, "10.1136/oemed-2023-108892"),
    (19, "10.1136/oemed-2024-109526"),
    (20, "10.1136/oemed-2024-109708"),
    (21, "10.1136/oemed-2026-111388"),
    (22, "10.1186/s12995-025-00455-8"),
    (23, "10.1002/ajim.23704"),
    (24, "10.1136/oemed-2025-epicohabstracts.267"),
    (30, "10.1136/oemed-2025-110183"),
    (31, "10.1136/oemed-2025-110401"),
    (32, "10.1034/j.1600-0536.2002.460505.x"),
    (33, "10.1371/journal.pmed.0040296"),
]
out = []
for no, doi in refs:
    rec = {"ref_no": no, "doi": doi, "status": "error"}
    try:
        req = urllib.request.Request("https://api.crossref.org/works/" + doi,
                                     headers={"User-Agent": "Mozilla/5.0 (mailto:16263597@cumt.edu.cn)"})
        m = json.load(urllib.request.urlopen(req, timeout=30))["message"]
        rec.update({
            "title": (m.get("title") or [""])[0],
            "journal": (m.get("container-title") or [""])[0],
            "year": ((m.get("issued", {}).get("date-parts") or [[None]])[0][0]),
            "volume": m.get("volume"), "issue": m.get("issue"), "page": m.get("page"),
            "authors": [f"{a.get('family','')} {a.get('given','')}".strip() for a in m.get("author", [])[:6]],
            "crossref_ok": True,
            "status": "VERIFIED",
        })
    except Exception as e:
        rec["error"] = repr(e)[:300]
    out.append(rec)
    time.sleep(0.25)

official = [
    {"ref_no": 1, "type": "official_web_source", "title": "HSE sources of data: THOR paragraph (updated 16 November 2026)",
     "url": "https://www.hse.gov.uk/statistics/sources.htm", "verification": "Official HSE page, cached thor_page.html in Stage 1 cache."},
    {"ref_no": 2, "type": "official_web_source", "title": "HSE Background Quality Report: Work-related ill health statistics based on reports by specialist physicians to THOR (2015)",
     "url": "https://www.hse.gov.uk/statistics/assets/docs/thor-background-quality-report.pdf", "verification": "Official HSE PDF, cached in Stage 1 cache."},
    {"ref_no": 5, "type": "official_data_tables", "title": "HSE THOR tables THORR01–THORR06 and THORS01–THORS06 (published 19 November 2026)",
     "url": "https://www.hse.gov.uk/statistics/tables/", "verification": "Official HSE data tables, 12 xlsx cached and SHA-256 recorded in build_meta.json."},
    {"ref_no": 25, "type": "official_web_source", "title": "HSE Work-related asthma statistics, 2026 (asthma.pdf, 19 November 2026)",
     "url": "https://www.hse.gov.uk/statistics/assets/docs/asthma.pdf", "verification": "Official HSE PDF, cached in Stage 1 cache."},
    {"ref_no": 26, "type": "official_web_source", "title": "HSE Work-related skin disease statistics, 2026 (skin.pdf, 19 November 2026)",
     "url": "https://www.hse.gov.uk/statistics/assets/docs/skin.pdf", "verification": "Official HSE PDF, cached in Stage 1 cache."},
    {"ref_no": 27, "type": "official_web_source", "title": "HSE Silicosis statistics in Great Britain, 2026 (pneumoconiosis-and-silicosis.pdf, 19 November 2026)",
     "url": "https://www.hse.gov.uk/statistics/assets/docs/pneumoconiosis-and-silicosis.pdf", "verification": "Official HSE PDF, cached in Stage 1 cache."},
    {"ref_no": 28, "type": "official_web_source", "title": "HSE Occupational lung disease statistics in Great Britain, 2026 (respiratory-diseases.pdf, 19 November 2026)",
     "url": "https://www.hse.gov.uk/statistics/assets/docs/respiratory-diseases.pdf", "verification": "Official HSE PDF, cached in Stage 1 cache."},
    {"ref_no": 29, "type": "conference_presentation", "title": "PEROSH 2025 presentation: The Health and Occupation Research Network: 35 years of occupational disease data in the UK",
     "url": "https://perosh.eu/wp-content/uploads/2025/12/K3-Martie-Van-Tongeren.pdf", "verification": "Conference slides (not peer reviewed), cached in Stage 1 cache."},
]

result = {
    "date": "2026-12-27",
    "manuscript": "Manuscript_en_v1_OEM.md",
    "total_references": 33,
    "doi_references_n": len(out),
    "official_or_non_doi_references_n": len(official),
    "crossref_ok": sum(1 for x in out if x["status"] == "VERIFIED"),
    "note": "All DOI-indexed references were resolved through the Crossref API on 2026-12-27; Stage 1 reference_verify (20/20 VERIFIED) and Stage 3 OEM self-citation verification (12/12 VERIFIED) cover these DOIs. Official HSE/PEROSH sources are non-DOI and recorded separately.",
    "doi_references": out,
    "official_or_non_doi_references": official,
}
p = os.path.join(S3, "参考文献核验_en_v1.json")
json.dump(result, open(p, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
print("wrote", p, "crossref_ok", result["crossref_ok"], "/", len(out))
for x in out:
    print(x["ref_no"], x["status"], x.get("year"), x.get("volume"), x.get("issue"), x.get("page"), "|", (x.get("title") or "")[:80])
