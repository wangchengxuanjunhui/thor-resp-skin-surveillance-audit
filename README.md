# Measurement audit of the UK THOR specialist surveillance tables for work-related respiratory and skin disease, 2019-2025

This repository contains the analysis code, cached public data, derived panels, figures, manuscript files and pre-submission audit records for a cross-sectional measurement audit of the 19 November 2026 release of the UK Health and Occupation Reporting Network (THOR) tables published by the Health and Safety Executive (HSE): SWORD (work-related respiratory disease) and EPIDERM (occupational skin disease).

## What the study does

- Uses 29 cached public inputs (12 THOR Excel tables THORR01-THORR06 and THORS01-THORS06, four 2026 HSE statistical reports, the HSE background quality report, the HSE sources page and a 2025 PEROSH presentation), downloaded on 27 December 2026 and stored with SHA-256 hashes.
- Main window 2019-2025 with 1998/1999-2018 as background; annual diagnoses and individuals, percentage changes with Poisson log-ratio approximation 95% confidence bands, log-linear annual trends, category contributions, leave-one-category-out sensitivity, country small-cell suppression audit and a 40-item table-to-report reconciliation.
- SWORD diagnoses fell from 1,216 in 2019 to 443 in 2020 (-63.57%; 95% Poisson band -67.32 to -59.38) and were 544 in 2025 (-55.26%; -59.56 to -50.50); counts increased 22.80% from 2020. EPIDERM fell from 1,019 to 361 (-64.57%; -68.58 to -60.05) and to 273 in 2025 (-73.21%; -76.56 to -69.38); counts decreased 24.38% from 2020. Person-based changes were -54.51% and -74.51%.
- Records a retrospective November 2026 coding revision for non-malignant pleural disease (43.30% of the SWORD decline; revision size not estimable from public tables), the 2019 asthma-agent coding rule, a -22 substance-row gap in THORS06 2023-2025 (590 vs 612), and the dual reporting of engineered-stone silicosis in 2025 as 20 cases in THORR01 versus 19 in the official silicosis report, 44 versus 43 cumulatively and 40.82% versus 38.78%.
- Reports ten prespecified robustness checks and five external anchor groups, including the differences between official model trends and raw counts (asthma 2010-2025 -3.25%/yr vs -10.921%/yr; skin -9.3%/yr vs -12.257%/yr).
- This is a descriptive measurement audit. It does not estimate incidence or causal effects and does not attempt to separate reporting behaviour from occurrence.

## Repository layout

- `manuscript/` - source Markdown and submission-ready Word/PDF versions: Manuscript_en_v2_1_OEM.md and OEM_Submission_Manuscript_v2_1.docx/.pdf (v2.1 differs from v2 by one supplement-filename extension fix, .md to .pdf), Appendix_en_v2_OEM.md (+ .docx/.pdf, Tables A1-A8), STROBE_checklist_en_v2.md (+ .docx/.pdf), Cover_Letter_OEM.md (+ .docx/.pdf).
- `figures/` - 1200 dpi PNG and TIFF figures, figure source CSVs, figure source manifest and verification result.
- `data/` - seven derived Stage 2 panels, results and verification JSON, Stage 2 documents, number and reference verification results, and `cache/` with the 29 public HSE inputs.
- `scripts/` - Stage 1 analysis/verification, Stage 2 panel building/analysis/verification, Stage 3 figure/appendix/reconciliation scripts, Gate A proof builder and Gate B prompt/vendor runners. API keys are never stored in the repository; the vendor runner reads them from the local environment/credentials file at runtime.
- `gates/` - Gate A proof PDFs/DOCX and page-inspection records (v2 proof and the v2.1 Word submission version record), Gate B independent review records and raw model responses, Gate C record, writing-gate record, numbers traceability, quality gate report (PASS 100/100, 2026-12-27 16:30), target journal recommendation, innovation evaluation, self-citation verification, pre-submission checklist, handoff list, Word submission and supplementary/cover-letter build metadata.

## Data source and caveats

The source data are publicly available from HSE at https://www.hse.gov.uk/statistics/tables/ and https://www.hse.gov.uk/statistics/sources.htm. THOR counts reported cases from consultant specialists across Great Britain, not incident cases in a defined population. Reporter numbers, response rates and excess zeros affect the series; reporter-level counts by year were not available. Confidence intervals on percentage changes are Poisson-approximation bands for estimated counts, not official THOR uncertainty intervals, and trends are unadjusted. Country cells below 10 are suppressed; 2025 values are provisional; the 2019-2025 non-malignant pleural disease series is affected by a retrospective coding revision that cannot be separated from the pre-revision series. The six three-year tables cover only asthma and contact dermatitis and are not silicosis occupational tables.

## Reproducing the checks

- `python scripts/verify_numbers_en_v2_1.py` (14 checks, 0 failed; numeric token reconciliation on manuscript v2.1).
- `python scripts/verify_figures_thor_oem.py` (9 checks, 0 failed; 1200 dpi and hashes).
- `python scripts/verify_thor_stage2.py` (independent zip/XML re-verification; 9,164 assertions, 0 failed in the original directory layout; paths are machine-specific).
- `python scripts/verify_stage1_thor.py` (Stage 1 independent verification; 1,268 assertions, 0 failed in the original directory layout).
- `python scripts/analyze_thor_stage2.py` (main Stage 2 analysis; 531 internal assertions, 0 failed).

## Repository contents

Total files: 125 (excluding README.md and repo_manifest.json; including 29 cached public HSE inputs). The repository contains no individual-level data.

## License

MIT License; see LICENSE.
