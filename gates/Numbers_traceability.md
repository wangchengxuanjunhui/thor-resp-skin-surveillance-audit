# Numbers traceability · Manuscript_en_v2_OEM.md / Appendix_en_v2_OEM.md

> Date: 2026-12-27 ｜ Stage 3 of B-26 (round-021 candidate 1, UK HSE THOR specialist surveillance measurement audit) ｜ Target journal: Occupational and Environmental Medicine
> Scripts: `_src/round021_thor/stage3/verify_numbers_en_v2.py`, `verify_figures_thor_oem.py` ｜ Results: `verify_numbers_en_v2_result.json`, `figures/verify_figures_result.json`

## 1. Summary

- Numeric checks: 14, failed: 0. Every numeric token in the manuscript and appendix matched the frozen Stage 2 results pool or a declared structural or derived value: 0 unmatched tokens.
- Main text (Introduction through Conclusions, tables/notes/legends excluded): 3,141 words. Key messages: 150 words. Figure legends: 140 words. Combined main + Key messages + legends: 3,431 words; about 3,499 including section headings (OEM limit 3,500). Abstract: 246 words (limit 250). Display items: 2 tables + 3 figures = 5 (limit 5). References: 33 (limit 40), numbered 1–33 and all cited in text; 12 OEM self-citations (requirement >= 3).
- STROBE checklist: 31/31 applicable sub-items Reported (100%), 3 N/A (6b, 14c, 16c).
- Figures: three 1200 dpi PNG and TIFF files (8,567×3,654; 8,574×3,894; 8,574×3,534 px), source CSVs and SHA-256 manifest verified 9/9.

## 2. Source of the numeric pool

`verify_numbers_en_v2.py` recursively collected every numeric value in `阶段2-B-THOR职业病监测审计/results_stage2.json` plus all cells of the seven Stage 2 panels (`annual_panel.csv`, `category_panel.csv`, `silicosis_panel.csv`, `three_year_panel.csv`, `country_panel.csv`, `age_panel.csv`, `reconciliation_panel.csv`). It checked each numeric token in `Manuscript_en_v2_OEM.md` (excluding author identifiers, URLs, DOIs and References) and `Appendix_en_v2_OEM.md` (excluding the SHA manifest Table A1 and front-matter identifiers) against that pool with rounding tolerance 0–3 decimals, plus a structural set (years, item counts, section/reference numbers) and eight declared derived values. Stage 2 values derive from the 12 HSE THOR Excel tables and cached official reports with SHA-256 hashes in `build_meta.json`.

## 3. Key value mappings

| Manuscript value | Source location in Stage 2 |
|---|---|
| 1,216 / 443 / 292 / 516 / 649 / 559 / 544 SWORD diagnoses 2019–2025 | `annual.sword.diagnoses_by_year` and `annual_panel.csv` |
| 1,019 / 361 / 221 / 369 / 330 / 262 / 273 EPIDERM diagnoses 2019–2025 | `annual.epiderm` and `annual_panel.csv` |
| −63.57% (−67.32 to −59.38), −64.57% (−68.58 to −60.05) | `annual.sword.changes.2019_2020.diagnoses`, `annual.epiderm.changes.2019_2020.diagnoses` |
| −55.26% (−59.56 to −50.50), −73.21% (−76.56 to −69.38) | `annual.*.changes.2019_2025.diagnoses` |
| +22.80% (8.32 to 39.21), −24.38% (−35.38 to −11.50) | `annual.*.changes.2020_2025.diagnoses` |
| −54.51%, −74.51% (individuals 2019–2025) | `robustness.R1_individuals_outcome` |
| 43.30%, 19.35%, 13.99%, 11.31%, 10.86%; 82.98%, 16.22% | `categories` contribution values; Appendix Table A2 |
| Log-linear slopes (e.g. −7.796%, −8.689%, −10.921%, −13.743%) | `annual.*.trends` |
| Raw asthma 2010–2025 −8.839% (−12.981 to −4.500) | `category_panel.csv` SWORD Asthma Total, log-linear OLS recalculated in `Numbers_traceability.md` §4 and checked in Appendix Table A8 |
| Country means 1,052 / 377 / 493; 911 / 265 / 208; 133/23/78; 70/17/13; 132/24/34; 47/28/47 | `country.sword_diagnoses.*`, `country.epiderm_diagnoses.*` |
| Suppression 306/324, 18, max 16.67; 86/90, 4, max 5.67 | `country.suppression_audit` |
| Age 17%, 17%, 25%, 29%; 55%/38% vs 30%/25% | `age.asthma_age_report_check`, `age.skin_age_report_check` |
| Three-year totals max deviation 0.33 across 88 cells | `three_year.totals_check` (24+15+27+8+5+9 = 88) |
| Top-five values (28, 18, 11, 7, 4; 37, 10, 7; 22, 7, 6; 62, 57, 52; 58, 45, 39; 86, 79, 68) | `three_year.top5_2023_2025`; Appendix Table A4.2 |
| Agents per case 1.18, 1.13, 1.09, 1.33, 1.41, 2.28 | `three_year.agents_per_case` |
| THORR06 max difference 7; THORS06 590 vs 612 (−22, 3.6%) | `three_year.agent_sum_audit` |
| Engineered stone 1, 1, 5, 17, 20; cumulative 44; shares 29.41%, 40.48%, 40.82%; silicosis 53, 18, 21, 37, 17, 42, 49 | `silicosis` and `silicosis_panel.csv` |
| 19 / 43 / 38.78% report values; median 30.0 vs mean 37.0; two reattributed cases; mean age 40; SIC2007 23700; five kitchen/benchtop cases | `silicosis` and `report_quotes` |
| 40 reconciliation items: 27 match, 3 mismatch, 2 narrative, 1 internal gap, 7 other | `reconciliation.summary` |
| External anchors: −3.25% vs −8.839% (gap −5.59 pp); −9.3% vs −12.257% (gap −2.96 pp); 22.47%; 2.4 / 4.0; 339 (31/308), 100 (17/83); 61.4→55.5; 203/112; 471/193 | `external_anchors` and `report_quotes` |
| 531 assertions, 9,164 re-checks | `assertions_total`; `verify_stage2_result.json` |

## 4. Derived values requiring a computation

| Value | Derivation |
|---|---|
| 3.6% THORS06 gap | 22 / 612 = 3.59% |
| 40.82% / 38.78% share | 20 / 49 and 19 / 49 of all silicosis in 2025 |
| +2.04 pp share difference | 40.82 − 38.78 |
| 22.47% "about 20%" check | 2021–2025 mean 222 / 2015–2019 mean 988 |
| 44.74% SWORD 2025 as % of 2019 | 544 / 1,216 |
| 34.34% asthma 2025 as % of 2019 | 68 / 198 |
| 1.775 dermatitis agents per case 2010–2019 | (1,903 + 1,899) / (1,154 + 988) = 3,802 / 2,142 |
| 2.279 dermatitis agents per case 2021–2025 | 506 / 222 |
| −8.839% raw asthma 2010–2025 annual change | OLS of ln(Asthma count) on year, 2010–2025, SWORD category panel (values 205 to 68), 95% CI −12.981 to −4.500 |
| −5.59 pp asthma model–raw gap | −3.25 − (−8.839) = 5.59 |
| 25 and 13 pp under-35 narrative differences | 55 − 30 and 38 − 25 |
| 3,431 combined word count | 3,141 main text + 150 Key messages + 140 figure legends; about 3,499 with section headings (about 68) |

## 5. Corrections made during Stage 3

- References checked against Crossref metadata on 2026-12-27 and corrected where the draft differed (volume/issue/pages for references 4, 9, 13, 14, 16, 21, 22, 23, 24; author lists for 3, 4, 9, 13, 15, 16, 22; subtitle for 14).
- Duplicate table reference merged; references renumbered 1–33; every reference cited.
- v1 → v2 changes from Gate B v1: asthma comparator changed from all-SWORD −10.921% to raw asthma-specific −8.839% (gap −5.59 pp); Poisson intervals relabelled as bands; p-values removed; directional wording neutralised; PEROSH age trend removed; reference [2,30] corrected to [2,29]; Appendix Table A8 added; figures regenerated at 1200 dpi; word count restated as 3,141 main / 3,431 combined (about 3,499 with section headings).
- Appendix Table A7 summary printed as "All items explained or handled: yes" instead of raw boolean; no numeric change.

## 6. Reproduction

```
python _src/round021_thor/stage3/verify_numbers_en_v2.py
python _src/round021_thor/stage3/verify_figures_thor_oem.py
```

Both exit 0 with `checks_failed = 0`. Study-level pre-specification, panels and independent verification are in `阶段2-B-THOR职业病监测审计/`.
