# Measurement audit of the UK THOR specialist surveillance tables for work-related respiratory and skin disease, 2019-2025

This repository contains the analysis code, cached public data, derived panels, figures, manuscript files and pre-submission audit records for a cross-sectional measurement audit of the 19 November 2026 release of the UK Health and Occupation Reporting Network (THOR) tables published by the Health and Safety Executive (HSE): SWORD (work-related respiratory disease) and EPIDERM (occupational skin disease). The current manuscript (v3.2) is prepared for Public Health Reports as a Public health methodology article and supersedes the Occupational and Environmental Medicine v2.1 submission (rejected without reviewer comments on 28 December 2026); the earlier v2.1 record files are retained under `gates/` as history.

## What the study does

- Uses 30 cached public inputs, including the 12 THOR Excel tables (THORR01-THORR06 and THORS01-THORS06), the 2026 HSE statistical reports, the HSE background quality report, the HSE sources page, a 2025 PEROSH presentation and the 19 November 2026 DWP IIDB01 prescribed-diseases statistics table; downloaded on 27-29 December 2026 and stored with SHA-256 hashes.
- Main window 2019-2025 with 1998/1999-2018 as background; annual diagnoses and individuals, percentage changes with Poisson log-ratio approximation 95% confidence bands, log-linear annual trends, category contributions, leave-one-category-out sensitivity, country small-cell suppression audit and a 40-item table-to-report reconciliation.
- SWORD diagnoses fell from 1,216 in 2019 to 443 in 2020 (-63.57%; 95% Poisson band -67.32 to -59.38) and were 544 in 2025 (-55.26%; -59.56 to -50.50); counts increased 22.80% from 2020. EPIDERM fell from 1,019 to 361 (-64.57%; -68.58 to -60.05) and to 273 in 2025 (-73.21%; -76.56 to -69.38); counts decreased 24.38% from 2020. Person-based changes were -54.51% and -74.51%.
- Records a retrospective November 2026 coding revision for non-malignant pleural disease (43.30% of the SWORD decline; revision size not estimable from public tables), the 2019 asthma-agent coding rule, a -22 substance-row gap in THORS06 2023-2025 (590 vs 612), and the dual reporting of engineered-stone silicosis in 2025 as 20 cases in THORR01 versus 19 in the official silicosis report, 44 versus 43 cumulatively and 40.82% versus 38.78%.
- Reports ten prespecified robustness checks and five external anchor groups, including the differences between official model trends and raw counts (asthma 2010-2025 -3.25%/yr vs -10.921%/yr; skin -9.3%/yr vs -12.257%/yr).
- Adds three pre-submission upgrades for the Public Health Reports submission: (i) an external administrative control using the DWP IIDB prescribed-diseases series (all 10 key series fell between 2019 and 2020; prioritised diseases fell 7.51% vs 67.26% for non-prioritised diseases; 2020-2025 non-prioritised +134.55% vs SWORD +22.80% and EPIDERM -24.38%; annual log-change correlations r=0.245 and 0.337); (ii) a 200,000-draw Poisson Monte Carlo uncertainty budget and error budget for the 16 main percentage changes, category contributions, the dual-count silicosis comparison, the 22-case THORS06 gap and the 18 suppressed country cells; (iii) a 12-item Public Surveillance Table Audit Checklist with reusable functions.
- This is a descriptive measurement audit. It does not estimate incidence or causal effects and does not attempt to separate reporting behaviour from occurrence.

## Repository layout

- `manuscript/` - current Public Health Reports v3.2 files: `Manuscript_en_v3.2_PHR.md` (main text, 2,996 words, abstract 236 words, 2 tables and 3 figures, 34 AMA 11th-edition references including 4 Public Health Reports self-citations), `STROBE_checklist_en_v3.2_PHR.md`, `Additional_file_1_PHR_v3.2.md` (STROBE checklist and Appendix Tables A1-A13), `Appendix_PHR_v3.2.md`, and the cover letter `Cover_Letter_PublicHealthReports_2026-12-29.md`. The v2.1 OEM submission record files were removed from `manuscript/` and remain documented under `gates/`.
- `figures/` - 1200 dpi PNG and TIFF figures, figure source CSVs, figure source manifest and verification result.
- `data/` - seven derived Stage 2 panels, results and verification JSON, Stage 2 documents, number and reference verification results, DWP IIDB external control outputs, uncertainty budget outputs, surveillance checklist outputs, and `cache/` with the 30 public HSE/DWP inputs (including `iidb_source_note.md`).
- `scripts/` - Stage 1 analysis/verification, Stage 2 panel building/analysis/verification, Stage 3 figure/appendix/reconciliation scripts, the Public Health Reports upgrade scripts (IIDB external control, uncertainty budget, checklist functions, STROBE and Additional file builders, Gate A proof builder, number verification scripts) and Gate B prompt/vendor runners. API keys are never stored in the repository; the vendor runner reads them from the local environment/credentials file at runtime.
- `gates/` - Gate records for the v2.1 OEM submission (historical) and the v3.0-v3.2 Public Health Reports submission: Gate A proof PDFs/DOCX and page-inspection records, Gate B independent review records and raw model responses (v3.0 five vendors, v3.1 three vendors, v3.2 two vendors), Gate C records, writing-gate records, numbers reconciliation, quality gate report (PASS 100/100, 2026-12-29 08:50), target journal recommendation (SCI resubmission), innovation evaluation (40/40), self-citation verification, pre-submission checklists and revision/synchronisation records, the submission readiness check record (`gates/投稿前检查记录_PHR_v3.2_20261229.md`), the submission package build/verification record (`gates/投稿包_PublicHealthReports_v3.2_制作与核验记录_20261229.md`), the package manifest metadata (`gates/phr_submission_package_v3_2_meta.json`) and the package gate logs.

## Data source and caveats

The source data are publicly available from HSE at https://www.hse.gov.uk/statistics/tables/ and https://www.hse.gov.uk/statistics/sources.htm, and from the DWP IIDB statistics table IIDB01 (release 19 November 2026, obtained through the same HSE statistics tables index; see `data/iidb_source_note.md`). THOR counts reported cases from consultant specialists across Great Britain, not incident cases in a defined population. Reporter numbers, response rates and excess zeros affect the series; reporter-level counts by year were not available. Confidence intervals on percentage changes are Poisson-approximation bands for estimated counts, not official THOR uncertainty intervals, and trends are unadjusted. IIDB values are rounded to the nearest 5 and measure benefit assessments rather than new disease; they are used only as an external administrative control. Country cells below 10 are suppressed; 2025 values are provisional; the 2019-2025 non-malignant pleural disease series is affected by a retrospective coding revision that cannot be separated from the pre-revision series. The six three-year tables cover only asthma and contact dermatitis and are not silicosis occupational tables.

## Reproducing the checks

- `python scripts/verify_numbers_en_v3_2_PHR.py` (56 checks, 0 failed; numeric token reconciliation on manuscript v3.2 and Additional file 1 v3.2).
- `python scripts/verify_strobe_v3_2_phr.py` and `python scripts/verify_additional_file_v3_2_phr.py` (STROBE checklist anchors and Additional file 1 structure checks, 0 failed).
- `python scripts/build_uncertainty_budget.py` (200,000-draw Poisson Monte Carlo budget, seed 20261229, 62 input and assertion checks, 0 failed).
- `python scripts/build_iidb_external_control.py` (DWP IIDB external control, 18 source-cell assertions and the respiratory composite check, 0 failed).
- `python scripts/public_surveillance_audit_checklist.py` (reusable checklist functions, 60 assertions, 0 failed).
- `python scripts/verify_figures_thor_oem.py` (9 checks, 0 failed; 1200 dpi and hashes).
- `python scripts/verify_thor_stage2.py` (independent zip/XML re-verification; 9,164 assertions, 0 failed in the original directory layout; paths are machine-specific).
- `python scripts/verify_stage1_thor.py` (Stage 1 independent verification; 1,268 assertions, 0 failed in the original directory layout).
- `python scripts/analyze_thor_stage2.py` (main Stage 2 analysis; 531 internal assertions, 0 failed).

## Repository contents

Total files: 227 (excluding README.md and repo_manifest.json; including 30 cached public HSE/DWP inputs). The repository contains no individual-level data.

## License

MIT License; see LICENSE.
