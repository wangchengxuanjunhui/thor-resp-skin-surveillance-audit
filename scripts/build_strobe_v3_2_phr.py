# -*- coding: utf-8 -*-
"""Build STROBE_checklist_en_v3.2_PHR.md for the PHR Public health methodology submission.

Line anchors are resolved against Manuscript_en_v3.2_PHR.md (251 lines, 2026-12-29, v3.2 revision).
Runs structural assertions; exits non-zero on failure.
"""
import os
import re
import sys

sys.stdout.reconfigure(encoding="utf-8")

S3 = r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\阶段3-B-THOR职业病监测审计"
MS = os.path.join(S3, "Manuscript_en_v3.2_PHR.md")
OUT = os.path.join(S3, "STROBE_checklist_en_v3.2_PHR.md")

ms_text = open(MS, encoding="utf-8").read()
ms_lines = ms_text.splitlines()
N = len(ms_lines)

# (id, STROBE item, manuscript location, status, explanation)
ITEMS = [
    ("1a", "Indicate the study design in the title or abstract with a commonly used term",
     "L1, L21–L27", "Reported",
     "Title and abstract state \"measurement audit\" of the UK THOR respiratory and skin disease surveillance tables; the abstract's Materials and Methods label the design as an audit of the 19 November 2026 release."),
    ("1b", "Provide an informative and balanced summary of what was done and found in the abstract",
     "L21–L27", "Reported",
     "236-word structured abstract (Objectives, Materials and Methods, Results, Practice Implications) reports the 12 tables and 4 reports, the 2019–2025 window, the 2019–2020 cliff (−63.57%, −64.57%), 2025 values (−55.26%, −73.21%), the IIDB external comparison, engineered-stone dual counts, the 2023–2025 substance-row gap, descriptive uncertainty bands and the 12-item checklist demonstrated only on this release."),
    ("2", "Explain the scientific background and rationale for the investigation",
     "L33–L39", "Reported",
     "THOR/SWORD/EPIDERM background and 2026 release [1–7]; voluntary reporting [8–10]; disease-specific studies [11–18]; public health surveillance data quality [19–22]; November 2026 coding revision and engineered-stone silicosis [3, 23–30]; official modelled trends and their limits [4–7, 31]; gap: no audit of a complete THOR release as a set of measurement products."),
    ("3", "State specific objectives, including any prespecified hypotheses",
     "L39", "Reported",
     "Objectives: 2019–2025 changes and their decomposition by category, sex and country; agreement of tables with reports; coding rules constraining the series; whether an independent administrative series shows the same shock; descriptive uncertainty bands for key values; a reusable 12-item audit checklist. Descriptive objectives; no causal hypothesis."),
    ("4", "Present key elements of study design early in the paper",
     "L43, L45, L47–L65", "Reported",
     "Cross-sectional measurement audit of the 19 November 2026 release: 12 Excel THOR tables, four HSE reports, 2015 background quality report, data-sources page, 2025 conference abstract [31] and conference presentation [32], and the DWP IIDB01 administrative series; main window 2019–2025, background 1998/1999–2018; uncertainty budget and 12-item checklist."),
    ("5", "Describe the setting, locations, and relevant dates, including periods of recruitment, exposure, follow-up, and data collection",
     "L45", "Reported",
     "Great Britain; HSE tables and reports released 19 November 2026; files downloaded on 27–29 December 2026 (IIDB01 on 29 December 2026) and SHA-256 hashed; main window 2019–2025 with 1998/1999–2018 background."),
    ("6a", "Give the eligibility criteria, and the sources and methods of selection of participants",
     "L45, L49", "Reported",
     "All 12 published THOR tables (THORR01–06, THORS01–06), four official 2026 reports, the background quality report, the data-sources page, the 2025 conference abstract and presentation and the DWP IIDB01 series were included; units were diagnoses and individuals per calendar year; no participant sampling."),
    ("6b", "For matched studies, give matching criteria and number of exposed and unexposed",
     "—", "N/A",
     "No matched exposed/unexposed design; the analysis compares published aggregate series and official products across calendar years."),
    ("7", "Clearly define all outcomes, exposures, predictors, potential confounders, and effect modifiers",
     "L53, L57, L61", "Reported",
     "Outcomes: annual diagnoses and individuals, percentage changes, log-linear annual trends, category contributions, country means, age distributions, causative-agent counts, Monte Carlo intervals, exact Poisson and share intervals, scenario and suppression bounds, and IIDB series with a specificity contrast. Definitions of 95% bands, Monte Carlo draws (200,000; seed 20261229), IIDB composites and prioritised/non-prioritised diseases stated; no individual confounders."),
    ("8", "Give diagnostic criteria, if applicable",
     "L45, L53, L57, L61", "Reported",
     "SWORD and EPIDERM diagnoses are published specialist-physician reports; country cells below 10 are suppressed and the ±1.5 check tests rounding consistency; three-year totals accept deviation ≤1.5 as rounding; age percentages are compared with report statements; 2025 values are provisional; IIDB values are multiples of 5 with hyphens denoting 0 or rounding to 0; IIDB counts assessment awards, not incident cases; prioritised (D3, D8, D8A) and non-prioritised (D1, D7, D9, D12) diseases are defined before analysis."),
    ("9", "Describe any efforts to address potential sources of bias",
     "L53, L57, L61, L65, L115", "Reported",
     "Suppression audit, rounding checks, leave-one-category-out, exclusion of malignant tumours and pneumoconiosis, removal of provisional 2025, sex stratification, England-only comparison, 2018 baseline, coded-break documentation, uncertainty budget, and an external administrative control (IIDB) with a prioritised versus non-prioritised specificity contrast (priority confounded with disease type, latency and claim pathway; values rounded to multiples of 5 attenuate correlations); reported-only counts without denominator adjustment."),
    ("10", "Explain how the study size was arrived at",
     "L45, L49, L57, Appendix Tables A1–A6", "Reported",
     "Full census of the published 19 November 2026 THOR product: 12 tables and four official reports (L45), 30 hashed inputs (Appendix Table A1), 40 coded reconciliation items (L49) and the full IIDB01 series 2015–2025 (L61); 200,000 Monte Carlo draws (L57); no sampling or power calculation."),
    ("11", "Explain how quantitative variables were handled in the analyses",
     "L53, L57, L61", "Reported",
     "Published counts treated as counts; percentage changes with Poisson log-ratio 95% bands; log-linear OLS trends with t-distribution intervals; contributions as category change divided by total change; period means; country means compared with national totals; Monte Carlo intervals from Poisson draws with category totals constrained to their sum; exact Poisson, Clopper-Pearson and Wilson intervals and Beta posterior sampling for the share difference; scenario bounds for the substance-row gap; suppression bounds from deficits and cell counts; IIDB values rounded to multiples of 5. No imputation; suppressed cells not treated as zero."),
    ("12a", "Describe all statistical methods, including those used to control for confounding",
     "L51–L65", "Reported",
     "All methods described: annual changes, log-linear trends, category contributions, leave-one-out, period means, person-based outcomes, country suppression audit, three-year checks, age checks, reconciliation classification, ten robustness checks, uncertainty budget, external administrative control and the 12-item checklist. Descriptive design; no confounding control claimed."),
    ("12b", "Describe any methods used to examine subgroups and interactions",
     "L53, L65, L77, L79, L91, L95", "Reported",
     "Subgroups: SWORD vs EPIDERM; diagnosis categories; sex; country (England, Scotland, Wales); three-year periods; age bands; occupational groups; industry sections; causative agents; IIDB prioritised vs non-prioritised diseases. No formal interaction tests claimed."),
    ("12c", "Explain how missing data were addressed",
     "L53, L57, L115, Appendix Table A3", "Reported",
     "Country cells below 10 suppressed (printed 0 includes suppressed values); 2025 provisional; 2 SWORD diagnoses with sex not recorded in 2025 (Appendix Table A3 note); zero-count categories reported; IIDB hyphens denote 0 or rounding to 0; no missing value treated as zero; coding revision not estimable from public tables and documented as a measurement break."),
    ("12d", "Explain how account was taken of sampling strategy and, if appropriate, weighting",
     "L45, L53, L61", "Reported",
     "Aggregate administrative reporting data, no sampling; no survey weights; Poisson bands and Monte Carlo intervals are illustrative descriptive intervals, not official THOR uncertainty intervals; no design effect claimed; IIDB series covers assessment awards, not a population incidence denominator."),
    ("12e", "Describe any sensitivity analyses",
     "L65, L79, L91, L95, L99, Appendix Tables A6, A9–A11", "Reported",
     "Ten prespecified robustness checks R1–R10 with quantitative results; five external anchors; uncertainty budget (analytic vs Monte Carlo, exact Poisson, share and difference intervals); IIDB external control and prioritised versus non-prioritised specificity contrast; two-scenario bounds for the 22-case substance-row gap; bounds for the 18 suppressed country cells."),
    ("13a", "Report numbers of individuals/units at each stage of the study",
     "L45, L49, L71–L99, Tables 1–2, Appendix Tables A1–A13", "Reported",
     "12 tables and four reports and 30 hashed inputs (L45); 40 reconciliation items (L49); annual counts 2015–2025 in Table 1; IIDB series 2015–2025; 200,000 Monte Carlo draws (L57); input manifest and panel counts in Appendix Tables A1–A6."),
    ("13b", "Report reasons for non-participation at each stage",
     "L53, L57, L115, Appendix Table A3", "Reported",
     "No participant exclusion; missingness explained as small-cell suppression, provisional 2025, sex not recorded for 2 SWORD diagnoses in 2025 (Appendix Table A3 note), rounded IIDB values and a coding revision not estimable from public tables."),
    ("13c", "Consider use of a flow diagram",
     "L45, L49, Appendix Table A1", "Reported",
     "No individual-level cascade; product selection and input manifest reported as counts and in Appendix Table A1."),
    ("14a", "Give characteristics of study participants and information on exposures and potential confounders",
     "L71–L99, Tables 1–2, Appendix Tables A2–A5, A9–A11", "Reported",
     "Annual diagnoses and individuals by scheme; category composition; sex shares; country three-year means; age distributions; three-year leading groups and agents; silicosis and engineered stone; reconciliation items; IIDB series and specificity groups; uncertainty inputs. No individual-level characteristics."),
    ("14b", "Indicate the number of participants with missing data for each variable of interest",
     "L57, L79, L115, Appendix Tables A3, A5, A11", "Reported",
     "2 SWORD diagnoses with sex not recorded in 2025 (Appendix Table A3 note); country-cell deficits >1.5 in 18/324 SWORD cells and 4/90 EPIDERM cells (maximum gaps 16.67 and 5.67); 18 SWORD gaps imply 131.52–152.52 missing annual cases (0.13%–0.15% of the 324-cell national total), only four cells after 2020; 2025 provisional; zero cells listed."),
    ("14c", "Summarise follow-up time",
     "—", "N/A",
     "Cross-sectional audit of annual aggregate series; no individual follow-up. Multi-year series are repeated cross-sections."),
    ("15", "Report numbers of outcome events or summary measures over time",
     "L71–L99, Tables 1–2, Figures 1–3, Appendix Tables A2–A11", "Reported",
     "Annual counts and percentage changes with bands; log-linear trends; category changes and contributions with Monte Carlo intervals; sex, country and age distributions; three-year leading groups; per-case agent factors; silicosis series; IIDB comparison; exact Poisson, scenario and suppression bounds."),
    ("16a", "Give unadjusted estimates and, if applicable, confounder-adjusted estimates and their precision",
     "L71–L99, Tables 1–2", "Reported",
     "Unadjusted descriptive counts and percentage changes with Poisson 95% bands and Monte Carlo intervals; log-linear trends with 95% intervals and p values; category contributions; IIDB prioritised vs non-prioritised counts and changes; no confounder-adjusted model or causal estimate."),
    ("16b", "Report category boundaries",
     "L53, L57, L61, Table 1, Table 2, Appendix Tables A2–A11", "Reported",
     "Category boundaries: SWORD 10 top-level categories and EPIDERM 8; country three-year periods; age bands 16–25 to 65+; occupational major and unit groups; industry sections; agent categories; suppression threshold <10; rounding tolerance ±1.5; IIDB disease codes and respiratory and skin composites; 2019–2025 main window with 1998/1999–2018 background."),
    ("16c", "If applicable, consider translating estimates of relative risk into absolute risk",
     "—", "N/A",
     "No exposure contrast or population at risk; counts and percentage changes are reported as published. No causal or individual risk interpretation."),
    ("17", "Report other analyses done",
     "L79, L91, L95, L99, Appendix Tables A4–A6, A9–A11", "Reported",
     "Leave-one-category-out, exclusions, dropping the provisional year, sex stratification, England-only, 2018 baseline, period means, three-year total checks, agent-row sums, 40-item reconciliation, five external anchors, IIDB external control and specificity contrast, uncertainty budget, scenario and suppression bounds."),
    ("18", "Summarise key results",
     "L103, L105, L131, L133", "Reported",
     "Principal findings and Conclusions summarise the 2019–2020 cliff, 2019–2025 declines, post-2020 divergence, IIDB directional and specificity benchmark, dual engineered-stone counts, coding revision, the 22-case substance-row gap and the measurement-break interpretation."),
    ("19", "Discuss limitations",
     "L113–L115", "Reported",
     "Aggregate table-level data; no microdata, complete annual reporter series, catchment denominators or age-standardised rates; illustrative Poisson and Monte Carlo intervals without overdispersion correction; suppressed cells; provisional 2025; descriptive coding and gap findings; rounded IIDB values reflecting assessment policy; six product pairs; Great Britain specialist scheme; the checklist is untested outside the UK."),
    ("20", "Give a cautious interpretation considering objectives, limitations, multiplicity, similar studies",
     "L105–L111", "Reported",
     "Interpreted as measurement properties of voluntary reporting; reduced exposure during lockdowns and furlough as a competing explanation for short-latency diseases; the IIDB contrast cannot separate reporting from occurrence and cannot replace THOR as an annual series; comparison with THOR methodological work, official models and engineered-stone literature; no causal claim."),
    ("21", "Discuss generalisability",
     "L115", "Reported",
     "Findings apply to the 19 November 2026 THOR release for Great Britain and may not generalise to other surveillance schemes or settings."),
    ("22", "Give the source of funding and the role of the funders",
     "L136–L162", "Reported",
     "Declarations: conflict of interest none; data availability statement with public GitHub repository and HSE URLs; no funding; ethics statement (public aggregate data, no consent required); acknowledgements not applicable; author contributions; AI use disclosure."),
]

ANCHOR_RE = re.compile(r"L(\d+)(?:[–-]L?(\d+))?")
ANCHORS = []
for item in ITEMS:
    for m in ANCHOR_RE.finditer(item[2]):
        a = int(m.group(1))
        b = int(m.group(2)) if m.group(2) else a
        ANCHORS.append((item[0], a, b))

failures = []
for item_id, a, b in ANCHORS:
    if not (1 <= a <= b <= N):
        failures.append(f"anchor out of range: {item_id} L{a}–L{b} (manuscript has {N} lines)")

ids = [it[0] for it in ITEMS]
expected = ["1a", "1b", "2", "3", "4", "5", "6a", "6b", "7", "8", "9", "10", "11",
            "12a", "12b", "12c", "12d", "12e", "13a", "13b", "13c", "14a", "14b", "14c",
            "15", "16a", "16b", "16c", "17", "18", "19", "20", "21", "22"]
if ids != expected:
    failures.append("item list does not match the 34 STROBE lines")
status_counts = {"Reported": 0, "Partial": 0, "Pending": 0, "N/A": 0}
for it in ITEMS:
    status_counts[it[3]] += 1
if status_counts["Reported"] + status_counts["Partial"] + status_counts["Pending"] + status_counts["N/A"] != 34:
    failures.append("status counts do not sum to 34")
if status_counts["Partial"] or status_counts["Pending"]:
    failures.append("Partial/Pending items present")

abstract = ms_text.split("## Abstract")[1].split("**Keywords:**")[0]
def wc(s):
    return len(re.findall(r"[A-Za-z0-9][A-Za-z0-9'’\-–—.%/]*", s))
abstract_words = wc(abstract)
main = ms_text.split("## Introduction")[1].split("## Conflict of interest")[0]
main_words = wc(main)
m_wc = re.search(r"Word count:\*\*\s*([\d,]+) words main text.*?abstract (\d+) words", ms_text)
if m_wc:
    stated_main = int(m_wc.group(1).replace(",", ""))
    stated_abstract = int(m_wc.group(2))
else:
    stated_main, stated_abstract = main_words, abstract_words
refs_block = ms_text.split("## References")[1].split("## Tables")[0]
n_refs = len(re.findall(r"^\d+\. ", refs_block, flags=re.M))

out = []
w = out.append
w("# STROBE checklist · Manuscript_en_v3.2_PHR.md")
w("")
w(f"> Date: 2026-12-29 ｜ Manuscript: `Manuscript_en_v3.2_PHR.md` ({stated_main:,} main-text words; {stated_abstract}-word structured abstract; 6 keywords; 2 tables; 3 figure legends; {n_refs} references) ｜ Target journal: Public Health Reports (Public health methodology)")
w("> Basis: STROBE Statement (von Elm E, Altman DG, Egger M, Pocock SJ, Gøtzsche PC, Vandenbroucke JP. 2007. PLoS Med 4(10):e296, doi:10.1371/journal.pmed.0040296; reference 33) for cross-sectional studies.")
w("> Status: Reported = documented in the manuscript; Partial = partly documented; Pending = missing; N/A = not applicable to this design. This checklist checks reporting completeness only. Study design: cross-sectional measurement audit of publicly available aggregate THOR tables, official HSE reports and the DWP IIDB01 administrative series; no individual participants, no follow-up, no intervention.")
w("")
w("| # | STROBE item | Manuscript location | Status | Explanation |")
w("|---|---|---|---|---|")
for item in ITEMS:
    w("| " + " | ".join(item) + " |")
w("")
w("## Summary")
w("")
w("| Status | Items | Count |")
w("|---|---|---:|")
rep = [it[0] for it in ITEMS if it[3] == "Reported"]
na = [it[0] for it in ITEMS if it[3] == "N/A"]
w(f"| Reported | {' '.join(rep)} | {len(rep)} |")
w("| Partial | none | 0 |")
w("| Pending | none | 0 |")
w("| N/A | 6b (no matched design), 14c (no follow-up), 16c (no individual risk translation) | 3 |")
w("")
w(f"Reported coverage: {len(rep)}/{len(rep)} = 100% of applicable sub-items ({len(rep)}/34 = {len(rep)/34*100:.1f}% of all 34 listed lines). All applicable sub-items are Reported; no Partial or Pending items; the three N/A lines are inapplicable to a cross-sectional audit of aggregate tables by design. Verification basis: line anchors read from `Manuscript_en_v3.2_PHR.md` ({N} lines) on 2026-12-29 (anchor range check passed for {len(ANCHORS)} anchors). Re-check after any manuscript revision.")
w("")

text = "\n".join(out)
open(OUT, "w", encoding="utf-8", newline="\n").write(text)

print("wrote", OUT)
print("lines", len(text.splitlines()), "chars", len(text))
print("status", status_counts)
print("stated_abstract", stated_abstract, "stated_main", stated_main, "| recount", abstract_words, main_words, "refs", n_refs)
print("anchors", len(ANCHORS))
if failures:
    print("FAILURES:")
    for f in failures:
        print(" -", f)
    sys.exit(1)
print("ALL CHECKS PASSED")
