# What public occupational disease surveillance tables can show: a measurement audit of the UK THOR respiratory and skin disease tables, 2019–2025

**Author:** Chengxuan Wang

**Affiliation:** School of Safety Engineering, China University of Mining and Technology, Xuzhou 221116, Jiangsu, China

**Corresponding author:** Chengxuan Wang, School of Safety Engineering, China University of Mining and Technology, Xuzhou 221116, Jiangsu, China. E-mail: 16263597@cumt.edu.cn. ORCID: 0009-0002-9609-2968

**Word count:** 2,996 words main text (Introduction through Conclusions, excluding section headings, abstract, references, tables and figure legends); abstract 236 words

**Display items:** 3 figures and 2 tables

**Article type:** Public health methodology

**Target journal:** Public Health Reports

**References:** 34 (AMA Manual of Style, 11th edition)

## Abstract

**Objectives:** To audit the public surveillance tables for work-related respiratory (SWORD) and skin (EPIDERM) disease in Great Britain, present descriptive uncertainty bands and set out what they support for public health practice.

**Materials and Methods:** We audited the 12 THOR tables and 4 official reports released on 19 November 2026 for 2019–2025 (background, 1998/1999–2018), computed Poisson and Monte Carlo bands, category contributions, a country-cell suppression audit and a 40-item table-to-report reconciliation, compared the series with the Department for Work and Pensions Industrial Injuries Disablement Benefit (IIDB) assessment series, and developed a 12-item audit checklist.

**Results:** SWORD diagnoses fell from 1,216 in 2019 to 443 in 2020 (−63.57%; 95% band −67.32 to −59.38) and were 544 in 2025 (−55.26% vs 2019; +22.80% vs 2020); EPIDERM fell from 1,019 to 361 (−64.57%) and 273 in 2025 (−73.21%; −24.38% vs 2020). Non-malignant pleural disease contributed 43.30% of the SWORD decline and is affected by a November 2026 retrospective coding revision. Engineered-stone silicosis was 20 (table) or 19 (report) in 2025 and 44 or 43 cumulative. All 10 key IIDB series fell in 2020; prioritised diseases fell 7.51% against 67.26% for non-prioritised. The 2023–2025 dermatological substance rows summed to 590 against 612 printed.

**Practice Implications:** Users should read these tables with release metadata, coded breaks, dual values and uncertainty attached. A 12-item checklist (Appendix Table A12), demonstrated only on this release, offers checks to adapt for other public surveillance tables.

**Keywords:** occupational disease surveillance; data quality; public health practice; THOR; measurement audit; United Kingdom

## Introduction

Public health practitioners read aggregate surveillance tables to decide where to look, what to fund and what to tell the public. In Great Britain, the Health and Occupation Reporting Network (THOR) is the main source of physician-reported work-related respiratory and skin disease. Consultant chest physicians report to SWORD and dermatologists to EPIDERM; the Health and Safety Executive (HSE) publishes the tables with reports on asthma, skin disease, silicosis and occupational lung disease [1-7].

THOR is voluntary: counts reflect both disease occurrence and the probability that a case is recognised, reported and coded [8-10]. Studies have modelled THOR trends, described occupational asthma, metal-related and short-latency respiratory disease, contact dermatitis and inhalational accidents, and documented under-reporting [11-18]. Public health surveillance faces similar questions: state surveillance and poison-centre systems identify different occupational carbon monoxide cases [19], person-level completeness varies in case surveillance [20], aggregate systems differ in definition and operation [21], and dataset quality must meet interoperability standards [22]. These studies analyse selected diagnoses, trend models or single products; none has audited a complete THOR release as a set of measurement products.

The release of 19 November 2026 adds reasons for such an audit. A retrospective coding revision reclassifies non-malignant pleural disease and counts cases with both that diagnosis and pneumoconiosis in both categories [3]. The silicosis report describes a sharp rise in engineered-stone silicosis, now central to UK and international policy [23-30]. Official reports also present modelled trends constructed differently from raw counts [4-7,31]; post-pandemic modelling to 2024 exists only as a conference abstract [31].

We therefore conducted a measurement audit. We asked what the 2019–2025 changes are and how they decompose by category, sex and country; whether tables and reports agree; which coding rules constrain the series; whether an independent administrative series shows the same shock; and how uncertain key values are. We also developed a 12-item audit checklist for practitioners. This is an audit of aggregate tables; it does not estimate incidence or causal effects.

## Materials and Methods

### Study design, data sources and reporting

We audited the 12 Excel tables released by HSE on 19 November 2026 [3]: annual diagnoses and individuals (THORR01, THORS01), category and sex (THORR02, THORS02), country (THORR03, THORS03) and three-year occupational, industry and causative-agent tables (THORR04–06, THORS04–06). We also used four HSE reports [4-7], the 2015 background quality report [8], the data-sources page [1], a 2025 conference abstract [31] and conference presentation [32]. Files were downloaded on 27–29 December 2026 and SHA-256 hashed (30 inputs including IIDB; Appendix Table A1). The main window was 2019–2025, background 1998/1999–2018. The tables contain no individual identifiers, so no ethics approval was required. The study follows STROBE [33], with non-applicable aggregate-table items marked N/A.

### Audit and reconciliation procedures

We compared six pairs of official products: annual tables with reports, age tables with age statements, silicosis rows with the silicosis report, three-year totals with annual means, and causative-agent rows with printed totals and per-case factors. Each of 40 reconciliation items was classified as match, numeric mismatch, narrative mismatch, table-internal gap or other documented item, with a handling rule for every non-match [3-7,32].

### Statistical analysis

The units were diagnoses and individuals per calendar year. Percentage changes used Poisson log-ratio approximations (95% bands) treating published counts as counts; these quantify counting noise only and are unadjusted for reporting behaviour; overdispersion would widen them, and they are descriptive, not used for inference [9,10]. Annual trends were ordinary least squares regressions of log annual count on year. Category contributions were each top-level category's change divided by the total change, with leave-one-out recomputation and exclusions of malignant tumours and pneumoconiosis. Periods compared were 2015–2019, 2020–2022 and 2023–2025. Country tables were audited by comparing the three country cells with the national total for each diagnosis, sex and period; the ±1.5 check tests rounding, larger deficits are consistent with suppression (cells below 10 are suppressed [3]), and values were not reconstructed. Three-year totals were checked against annual means (deviation ≤1.5 accepted as rounding) and age percentages against report statements [4,5].

### Uncertainty budget

We treated published counts as Poisson variables and drew 200,000 Monte Carlo samples (seed 20261229) for 16 main percentage changes and category contributions (totals constrained to their sum; Appendix Table A10). For engineered-stone dual counts we used exact Poisson intervals, Clopper-Pearson and Wilson share intervals and Beta posterior sampling. For the 2023–2025 substance-row gap we constructed two scenarios (row sum correct; printed total correct) to bound substances per case and top-category shares. For the country audit we bounded missing counts from each deficit and visible cells, and set each suppressed cell below 10.

### External administrative control

We retrieved the IIDB01 prescribed-disease assessment table, released the same day [34], for Great Britain, both sexes combined, all disablement levels, 2015–2025; values are rounded to multiples of 5 and hyphens denote 0 or rounds to 0. Two composites were defined before analysis: respiratory core (D1, D2, D3, D7, D8, D8A, D9, D10, D11, D12, D13, B6, C34) and skin (D5, C21, C25, C30, C33). IIDB01 notes record assessment priority for D3, D8 and D8A during the pandemic [34]. We compared percentage changes, year-on-year log-change correlation, direction and disease-specific patterns, contrasting these prioritised diseases with non-prioritised respiratory diseases (D1, D7, D9, D12). IIDB counts assessment awards, not incident cases; the comparison tests direction and specificity, not incidence.

### Robustness, verification and checklist

We prespecified ten robustness checks: individuals (R1), excluding malignant tumours (R2), pneumoconiosis (R3) or both (R4), dropping provisional 2025 (R5), sex (R6), England only (R7), leave-one-category-out (R8), 2018 baseline (R9) and 2015–2019 versus 2023–2025 means (R10). External anchors were the four reports, the 2025 abstract [31] and reporter numbers [8,32]. Analyses used Python 3.14 libraries. The initial audit performed 531 internal assertions and an independent script recomputed 9,164 checks from the source tables; the uncertainty, IIDB and checklist scripts added 62, 18 and 60 assertions, all with zero failures. Derived panels, scripts and outputs are in a public repository. The 12-item checklist (Appendix Table A12) covers release metadata through external benchmarks, supported by reusable functions in the repository.

## Results

### Annual series and the 2019–2020 cliff

Table 1 and Figure 1 show the annual series. SWORD recorded 1,216 diagnoses in 2019, 443 in 2020 (−63.57%; 95% Poisson band −67.32 to −59.38), 292 in 2021, 516 in 2022, 649 in 2023, 559 in 2024 and 544 in 2025 (−55.26% vs 2019; −59.56 to −50.50); counts rose 22.80% from 2020 to 2025 (8.32 to 39.21). EPIDERM recorded 1,019 in 2019, 361 in 2020 (−64.57%; −68.58 to −60.05), 221 in 2021, 369 in 2022, 330 in 2023, 262 in 2024 and 273 in 2025 (−73.21%; −76.56 to −69.38); counts fell 24.38% from 2020 to 2025 (−35.38 to −11.50). Excluding provisional 2025, 2019–2024 changes were −54.03% and −74.29%. Monte Carlo intervals agreed with analytic bands within 0.3 percentage points. Both schemes peaked in 1999 (SWORD 3,490) and 1998 (EPIDERM 2,927); full-series log-linear annual changes were −7.796% (−9.226 to −6.344) and −8.689% (−10.275 to −7.075), and post-2019 slopes were imprecise.

### Category composition and exclusions

SWORD diagnoses fell by 672 between 2019 and 2025. Non-malignant pleural disease accounted for 43.30% of that decrease (367 to 76; −79.29%; Monte Carlo interval 37.80% to 49.37%), followed by asthma (19.35%; 14.99% to 23.88%), mesothelioma (13.99%; 8.86% to 18.96%), pneumoconiosis (11.31%; 5.78% to 16.48%) and lung cancer (10.86%; 8.39% to 13.62%) (Figure 2; Appendix Table A2); the residual 1.19% combines a 21-case fall in chronic bronchitis and emphysema (3.12%) with three smaller categories rising and one unchanged (net −1.94%). Leave-one-out estimates ranged from −60.94% to −44.88%; excluding malignant tumours gave −55.31%, excluding pneumoconiosis −60.94%, and excluding both −63.56% (−68.51 to −57.83), while the 2019–2020 fall remained −61.99% to −63.29%. EPIDERM diagnoses fell by 746; contact dermatitis accounted for 82.98% (876 to 257; −70.66%; 79.73% to 86.04%), skin neoplasia 16.22% (121 to 0), and other categories 1.74% or less; leave-one-out estimates ranged from −88.81% to −69.60%.

### Sex, age and country tables

Among SWORD diagnoses, women fell from 134 to 42 (−68.66%) and men from 1,082 to 500 (−53.79%); the female share fell from 11.02% to 7.75% (42 of 542 with recorded sex in 2025; 2 unrecorded). In EPIDERM, women fell from 534 to 179 (−66.48%) and men from 485 to 94 (−80.62%); the female share rose from 52.40% to 65.57%. Country tables gave SWORD England three-year annual means of 1,052 (2017–2019), 377 (2020–2022) and 493 (2023–2025), falls of 64.16% and 53.14%; EPIDERM England 911, 265 and 208 (−70.91% and −77.17%). In the suppression audit, 306 of 324 SWORD cells were within ±1.5 and 18 fell below by more than 1.5 (maximum gap 16.67); for EPIDERM, 86 of 90 were within ±1.5 and 4 below (maximum 5.67). The 18 gaps imply 131.52 to 152.52 missing annual cases, 0.13% to 0.15% of the 99,547.99 sum of national annual means across 324 cells (not a case count); only four cells fall after 2020. Age distributions matched the asthma report; the skin report's under-35 figures (30% women, 25% men) equal the 25–34 band, not the 16–34 band (THORS02: 55% and 38%).

### Three-year tables and causative agents

Printed total rows in the six three-year tables agreed with annual means within 0.33 across 88 checked cells. In 2023–2025, five occupational groups covered 68 of 71 asthma cases (95.77%) and 243 of 268 contact dermatitis cases (90.67%; 268 is the 2023–2025 annual mean, 267.67, not the 2025 count of 257). Leading asthma groups were skilled trades (28) and process, plant and machine operatives (18), with manufacturing (37) the top industry and other specified agents (22), isocyanates (7) and laboratory animals (6) the top agents. For dermatitis, skilled trades (62), caring, leisure and other services (57) and elementary occupations (52) led; soaps and cleaners (86), personal protective equipment (79) and wet work (68) led substances (326 of 612; 53.27%). Asthma agents per case were 1.18 in 2014–2016 and 1.13 in 2023–2025; 2017–2019 and 2020–2022 are mixed or transition periods because the 2019 rule changed agent attachment. Dermatitis agents per case rose from 1.41 in 1999–2001 to 2.28 in 2023–2025. In THORS06, the 33 substance rows for 2023–2025 summed to 590 against 612 printed, a gap of −22 (3.6%); other periods differed by at most 4. Under the two scenarios, substances per case range from 2.201 to 2.284 and the top-five share from 53.27% to 56.86% ((326 + 22)/612); even if all 22 missing cases belonged to one substance, it would not enter the top five, and the 2023–2025 range stays above the 2020–2022 range (2.171 to 2.178).

### Silicosis and engineered stone

Engineered-stone silicosis cases were 1 in 2017, 1 in 2020, 5 in 2023, 17 in 2024 and 20 in 2025, cumulative 44 since 1999, with no female case (Figure 3). All silicosis diagnoses were 53 (2019), 18 (2020), 21 (2021), 37 (2022), 17 (2023), 42 (2024) and 49 (2025). Engineered stone represented 29.41%, 40.48% and 40.82% of silicosis in 2023–2025. The silicosis report states 19 cases in 2025, cumulative 43 and share 38.78%, with the same totals (49, 42) and 2023–2024 counts (5, 17); both sets are carried [6]. Exact Poisson intervals are 12.22 to 30.89 for 20 and 11.44 to 29.67 for 19; with a mean of 20 the probability of observing 19 or fewer is 0.4703, and the share difference has a 95% interval of −16.70 to +20.75 percentage points. The report's "about 30 cases per year" in 2010–2019 equals the median (30.0), not the mean (37.0).

### Reconciliation and coding rules

Of 40 reconciliation items, 27 matched, 3 were numeric mismatches (Table 2), 2 narrative mismatches, 1 the THORS06 gap and 7 other documented items. Four coding features constrain the series. The November 2026 non-malignant pleural disease revision applies retrospectively; because only the revised series is published, its size cannot be estimated and the decline is recorded as a measurement break. The 2019 asthma-agent rule creates mixed periods for 2017–2019 and 2020–2022. Pneumoconiosis subcategories exceeded the printed total in 26 of 27 years (1999–2025, including 2025; up to 73 in 2011 and 164 vs 162 in 2025), and the printed total is used. Cells below 10 are suppressed, and the THORR03 title names dermatologists instead of chest physicians, with no numeric effect.

### External comparison with the IIDB assessment series

All 10 key IIDB series (all prescribed diseases, respiratory core, D1, D3, D5, D7, D8, D8A, D9 and D12; Appendix Table A9) fell between 2019 and 2020: all prescribed diseases 4,870 to 2,970 (−39.01%; −41.73 to −36.17), respiratory core 3,955 to 2,645 (−33.12%), D1 pneumoconiosis 1,060 to 315 (−70.28%), D9 pleural thickening 510 to 185 (−63.73%) and D12 80 to 30 (−62.50%). Prioritised diseases (D3, D8, D8A) fell 7.51% (2,265 to 2,095; D3 alone −5.68%, band −11.40 to 0.41), whereas non-prioritised respiratory diseases (D1, D7, D9, D12) fell 67.26% (1,680 to 550); priority is confounded with disease type, latency and claim pathway. From 2020 to 2025, non-prioritised diseases rose 134.55% while prioritised diseases fell 16.95%, THOR SWORD rose 22.80% and EPIDERM fell 24.38%. Year-on-year log-change correlations with THOR were weak: respiratory core vs SWORD r=0.245 (same direction in 4 of 10 annual changes), skin composite vs EPIDERM r=0.337 (6 of 8; two annual changes include zero and cannot be logged); D1 r=0.367, D9 r=0.275, D7 r=−0.032. Rounding to multiples of 5 introduces steps that attenuate these correlations, which are descriptive only. IIDB is therefore a directional and specificity benchmark, not a proxy for THOR.

### Sensitivity and comparison with official models

All ten robustness checks preserved the direction of the 2019–2025 decline (Appendix Table A6). Under R4 the 2020–2025 change became −6.46% for SWORD and −15.48% for EPIDERM, so its magnitude depends on category composition. The asthma report gives a modelled annual change of −3.25% (−5.34 to −1.12) over 2010–2025, compared with −8.839% (−12.981 to −4.500) from raw asthma-specific SWORD counts (gap 5.59 percentage points); the skin report gives −9.3% (−10.4 to −8.1) against −12.257% (−15.803 to −8.561) for raw dermatitis counts (gap 2.96 points). The 2025 abstract reported modelled post-pandemic annual changes of about −8% for SWORD and −60% for EPIDERM, with excess zeros in 2021 (odds ratio 2.4) and 2022 (4.0) [31]. Reporter numbers were 339 for SWORD and 100 for EPIDERM in 2024, against about 471 and 193 in 2015 [32,8].

## Discussion

### Principal findings

This audit found a steep 2019–2020 cliff in both schemes (−63.57% and −64.57%) followed by divergence: SWORD counts rose 22.80% to 2025 while EPIDERM counts fell 24.38%. The 2019–2025 decline held in every robustness check and with individuals instead of diagnoses, whereas the 2020–2025 change depended on category composition. The cliff also appeared in all 10 IIDB series and was concentrated in diseases not prioritised for assessment, consistent with reporting and assessment disruption rather than a uniform fall in disease.

### Interpretation and relation to previous work

THOR counts reported cases, not incident cases in a defined population. The 2019–2020 fall coincided with the disrupted clinical and reporting environment of the COVID-19 pandemic, and previous work shows that reporter numbers, response rates and excess zeros affect THOR series [9,10,31]. The IIDB contrast supports that reading: a priority-protected administrative series fell 7.51% while non-prioritised diseases fell 67.26% in the same system. Both are reporting outputs, so the comparison cannot separate reporting from occurrence; it does show that a single unqualified 2019–2020 change misleads. Reduced exposure during lockdowns and furlough is a competing explanation for short-latency diseases, inseparable from reporting disruption in these tables. The external control also shows the limits of administrative data: recovery paths diverged after 2020 and year-on-year correlation with THOR was weak, so IIDB cannot replace THOR annually.

The tables also disagree with each other and with official models without flagging it. The −22 substance-row gap, pneumoconiosis subcategory non-closure and dual engineered-stone counts sit in products released the same day, while the 2026 coding revision and 2019 agent rule change how series compare across years. For engineered stone, the 1-case and 2.04-point share gaps are well within counting and proportion uncertainty, so both values must be presented together; the upward signal from 5 cases in 2023 to 17 in 2024 and 19 or 20 in 2025 is the robust finding [23,25,28,30]. This mirrors quality concerns in other public health surveillance products [19-22].

### Limitations

The audit uses public aggregate tables: no case-level microdata, complete annual reporter series, catchment denominators or age-standardised rates were available, so reporting behaviour cannot be separated from occurrence. Poisson bands and Monte Carlo intervals do not correct for overdispersion and are descriptive, not official uncertainty intervals. Country cells are suppressed, 2025 values are provisional, and the coding and gap findings are descriptive. The reconciliation covers six product pairs, THOR covers Great Britain specialist reporting, findings may not generalise elsewhere, and the checklist is untested outside the UK.

## Practice Implications

Five rules follow from this audit.

First, attach release metadata and a comparable window to every number. All 2025 values are provisional; the 2019–2020 fall appeared in both schemes and all 10 IIDB series. Treat 2019–2020 as a measurement break, report 2019 and 2020 separately and state the baseline.

Second, carry coding rules and revisions with the series. Name the revision year beside the affected series, use the printed total where subcategories do not close, and flag unresolved internal gaps such as the −22 substance-row difference.

Third, present raw counts, modelled trends and independent administrative series side by side with their definitions; IIDB series are a benchmark of direction and specificity, not an incidence proxy, and reporter counts belong next to counts.

Fourth, state dual values and uncertainty together: for engineered-stone silicosis report both counts and shares and note the difference lies within counting noise; for the 22-case gap report scenario ranges (2.20 to 2.28 substances per case; top-five share 53.3% to 56.9%).

Finally, apply the 12-item checklist (Appendix Table A12), whose items 1–3 support the first rule, 4–6 the second, 8 and 12 the third, and 7 and 9–11 the fourth. The checklist and reusable functions are supplementary material, offered for adaptation to other public surveillance tables; they were demonstrated only on this release and not validated on other products. The checks expose the measurement choices that limit what these tables support, without turning them into incidence estimates.

## Conclusions

In the 19 November 2026 THOR release, reported cases fell by more than 60% between 2019 and 2020, then diverged. The cliff appeared across THOR and the independent IIDB assessment series, with the fall concentrated in non-prioritised diseases. Coding revisions, a −22 substance-row gap, dual engineered-stone counts and small-cell suppression limit interpretation. Public health users should read raw counts, modelled trends and administrative benchmarks side by side with their definitions, and treat the 2019–2020 change and the coding revision as measurement breaks (breaks to flag when comparing years, not proven measurement changes) rather than incidence change.


## Conflict of interest

The author declares that there are no competing interests.

## Data availability statement

The source tables, derived panels, analysis code, figures and verification outputs are available in the public GitHub repository at https://github.com/wangchengxuanjunhui/thor-resp-skin-surveillance-audit. The source data are publicly available from HSE at https://www.hse.gov.uk/statistics/tables/ and https://www.hse.gov.uk/statistics/sources.htm. The repository contains no individual-level data.

## Ethics approval

This study used publicly available aggregate data with no individual identifiers; no ethics approval or consent was required.

## Funding

This research received no specific grant from any funding agency in the public, commercial or not-for-profit sectors.

## Acknowledgements

Not applicable.

## Author contributions

Chengxuan Wang conceived and designed the study, retrieved and analysed the data, wrote the manuscript and approved the final version.

## Use of AI

The author used DeepSeek Harness (an AI coding and writing assistant) to support Python analysis scripting, number reconciliation, reference formatting checks and English language editing. The study design, data interpretation, final wording and all reported numbers were checked against the frozen source data by the author, who takes full responsibility for the content.

## References

1. Health and Safety Executive. Sources of data: the Health and Occupation Reporting Network (THOR) [Internet]. Bootle: HSE; 2026 [cited 2026 Dec 27]. Available from: https://www.hse.gov.uk/statistics/sources.htm
2. Carder M, Hussey L, Money A, Gittins M, McNamee R, Stocks SJ. The Health and Occupation Research Network: an evolving surveillance system. Saf Health Work. 2017;8(3):231-236. doi:10.1016/j.shaw.2016.12.003
3. Health and Safety Executive. Work-related respiratory and skin disease in Great Britain: THORR01–THORR06 and THORS01–THORS06 [data tables] [Internet]. Bootle: HSE; 2026 Nov 19 [cited 2026 Dec 27]. Available from: https://www.hse.gov.uk/statistics/tables/
4. Health and Safety Executive. Work-related asthma statistics, 2026 [Internet]. Bootle: HSE; 2026 Nov 19 [cited 2026 Dec 27]. Available from: https://www.hse.gov.uk/statistics/assets/docs/asthma.pdf
5. Health and Safety Executive. Work-related skin disease statistics, 2026 [Internet]. Bootle: HSE; 2026 Nov 19 [cited 2026 Dec 27]. Available from: https://www.hse.gov.uk/statistics/assets/docs/skin.pdf
6. Health and Safety Executive. Silicosis statistics in Great Britain, 2026 [Internet]. Bootle: HSE; 2026 Nov 19 [cited 2026 Dec 27]. Available from: https://www.hse.gov.uk/statistics/assets/docs/pneumoconiosis-and-silicosis.pdf
7. Health and Safety Executive. Occupational lung disease statistics in Great Britain, 2026 [Internet]. Bootle: HSE; 2026 Nov 19 [cited 2026 Dec 27]. Available from: https://www.hse.gov.uk/statistics/assets/docs/respiratory-diseases.pdf
8. Health and Safety Executive. Background quality report: work-related ill health statistics based on reports by specialist physicians to THOR. Bootle: HSE; 2015.
9. McNamee R, Carder M, Chen Y, Agius R. Measurement of trends in incidence of work-related skin and respiratory diseases, UK 1996–2005. Occup Environ Med. 2008;65(12):808-814. doi:10.1136/oem.2007.036731
10. Gittins M, Carder M, Seed MJ, et al. Improving trends estimates for specific work-related ill-health conditions when excess zeros are present in a voluntary health reporting scheme. Occup Environ Med. 2023;80(5):280-286. doi:10.1136/oemed-2022-108627
11. Seed MJ, Carder M, Gittins M, et al. Emerging trends in the UK incidence of occupational asthma: should we be worried? Occup Environ Med. 2019;76(6):396-397. doi:10.1136/oemed-2018-105414
12. Fishwick D, Carder M, Iskandar I, van Tongeren M. Irritant asthma and work: cases from the UK SWORD reporting scheme from 1999 to 2018. Occup Environ Med. 2023;80(10):553-557. doi:10.1136/oemed-2023-108884
13. Fishwick D, Carder M, Iskandar IYK, Fishwick BC, van Tongeren MJA. Occupational inhalational accidents: analysis of cases from the UK SWORD reporting scheme from 1999 to 2018. Occup Environ Med. 2022;79(9):628-630. doi:10.1136/oemed-2021-107947
14. Iskandar IYK, Gawkrodger DJ, Byrne L, et al. Trends in work-related respiratory diseases attributed to nickel, chromium and cobalt in the UK: descriptive findings from The Health and Occupation Research (THOR) network 1996–2019. Occup Environ Med. 2024;81(4):220-224. doi:10.1136/oemed-2023-109066
15. Barradas A, Iskandar I, Carder M, Gittins M, Fishwick D. Trends in occupational respiratory conditions with short latency in the UK. Occup Med (Lond). 2024;74(6):430-437. doi:10.1093/occmed/kqae057
16. Iskandar IYK, Gawkrodger DJ, Gittins M, et al. Trends in occupational and work-related contact dermatitis attributed to nickel, chromium and cobalt in the UK: findings from The Health and Occupation Research network 1996–2019. Br J Dermatol. 2024;190(5):751-757. doi:10.1093/bjd/ljad488
17. Khoe LC, Fitriana SSR, Isbayuputra M, et al. Global reporting and underreporting of occupational diseases: a systematic review. PLoS One. 2026;21(3):e0345318. doi:10.1371/journal.pone.0345318
18. Adisesh A, Meyer JD, Cherry NM. Prognosis and work absence due to occupational contact dermatitis. Contact Dermatitis. 2002;46(5):273-279. doi:10.1034/j.1600-0536.2002.460505.x
19. Andreychak EM, Tomasallo CD, Idowu D, Gummin DD, Meiman JG. Occupational carbon monoxide poisoning in Wisconsin: results from a statewide electronic disease surveillance system and from the Wisconsin Poison Center, 2018-2021. Public Health Rep. 2024;139(4):443-450. doi:10.1177/00333549231200850
20. Gold JAW, DeCuir J, Coyle JP, et al. COVID-19 case surveillance: trends in person-level case data completeness, United States, April 5–September 30, 2020. Public Health Rep. 2021;136(4):466-474. doi:10.1177/00333549211006973
21. Khan D, Park M, Burkholder J, et al. Tracking COVID-19 in the United States with surveillance of aggregate cases and deaths. Public Health Rep. 2023;138(3):428-437. doi:10.1177/00333549231163531
22. Chehab C, Jaafa N, Arhin-Wiredu K, Usifoh N, Michaels M, Sorungbe T. Quality assessment of public health datasets and their alignment with the United States Core Data for Interoperability (USCDI) data elements. Public Health Rep. 2026. doi:10.1177/00333549261477654
23. Feary J, Devaraj A, Burton M, et al. Artificial stone silicosis: a UK case series. Thorax. 2024;79(10):979-981. doi:10.1136/thorax-2024-221715
24. Wise J. Doctors call for ban on cutting artificial stone after reporting first UK cases of silicosis. BMJ. 2024;386:q1755. doi:10.1136/bmj.q1755
25. Hoy RF, Dimitriadis C, Abramson M, et al. Prevalence and risk factors for silicosis among a large cohort of stone benchtop industry workers. Occup Environ Med. 2023;80(8):439-446. doi:10.1136/oemed-2023-108892
26. Tomic D, Hoy RF, Sin J, et al. Autoimmune diseases, autoantibody status and silicosis in a cohort of 1238 workers from the artificial stone benchtop industry. Occup Environ Med. 2024;81(8):388-394. doi:10.1136/oemed-2024-109526
27. Kromhout H, van Tongeren M, Cherrie JW. Should engineered stone products be banned? Occup Environ Med. 2024;81(7):329-330. doi:10.1136/oemed-2024-109708
28. Hoy RF, Glass DC, Van Tongeren M, Slater M, Kromhout H, Sim MR. Engineered stone silicosis: prohibition needed after the failure of control. Occup Environ Med. 2026. doi:10.1136/oemed-2026-111388
29. Fazio JC, Viragh K, Houlroyd J, Gandhi SA. A review of silicosis and other silica-related diseases in the engineered stone countertop processing industry. J Occup Med Toxicol. 2025;20(1):9. doi:10.1186/s12995-025-00455-8
30. Hoy RF, Tomic D, Gwini SM, et al. The rapid rise of silicosis in Victoria, Australia associated with artificial stone countertop industry work. Am J Ind Med. 2025;68(4):358-367. doi:10.1002/ajim.23704
31. Gittins M, Iheozor-Ejiofor Z, Carder M, et al. Early investigation of post COVID trends in work-related ill-health from the UK's reporting schemes. Occup Environ Med. 2025;82(Suppl 2):A109. doi:10.1136/oemed-2025-epicohabstracts.267
32. PEROSH. The Health and Occupation Research Network: 35 years of occupational disease data in the UK [conference presentation] [Internet]. 2025 [cited 2026 Dec 27]. Available from: https://perosh.eu/wp-content/uploads/2025/12/K3-Martie-Van-Tongeren.pdf
33. von Elm E, Altman DG, Egger M, et al. The Strengthening the Reporting of Observational Studies in Epidemiology (STROBE) statement: guidelines for reporting observational studies. PLoS Med. 2007;4(10):e296. doi:10.1371/journal.pmed.0040296
34. Department for Work and Pensions. Industrial Injuries Disablement Benefit: prescribed diseases, new cases in Great Britain (IIDB01) [data table] [Internet]. London: DWP; 2026 Nov 19 [cited 2026 Dec 27]. Available from: https://www.hse.gov.uk/statistics/tables/

## Tables

**Table 1. SWORD and EPIDERM diagnoses, 2015–2025, and key percentage changes**

| Year | SWORD diagnoses | SWORD individuals | EPIDERM diagnoses | EPIDERM individuals |
|---:|---:|---:|---:|---:|
| 2015 | 1,538 | 1,463 | 1,568 | 1,507 |
| 2016 | 1,409 | 1,299 | 1,252 | 1,198 |
| 2017 | 1,408 | 1,303 | 1,189 | 1,150 |
| 2018 | 1,143 | 1,069 | 1,061 | 1,035 |
| 2019 | 1,216 | 1,108 | 1,019 | 1,016 |
| 2020 | 443 | 385 | 361 | 358 |
| 2021 | 292 | 256 | 221 | 217 |
| 2022 | 516 | 449 | 369 | 368 |
| 2023 | 649 | 582 | 330 | 329 |
| 2024 | 559 | 482 | 262 | 261 |
| 2025 (provisional) | 544 | 504 | 273 | 259 |
| **Change 2019–2020** | **−63.57% (−67.32 to −59.38)** | **−65.25%** | **−64.57% (−68.58 to −60.05)** | **−64.76%** |
| **Change 2019–2025** | **−55.26% (−59.56 to −50.50)** | **−54.51%** | **−73.21% (−76.56 to −69.38)** | **−74.51%** |
| **Change 2020–2025** | **+22.80% (8.32 to 39.21)** | **+30.91%** | **−24.38% (−35.38 to −11.50)** | **−27.65%** |

Note. Counts are published THOR table values. Percentage changes with 95% bands use the Poisson log-ratio approximation treating published THOR counts as counts; these are illustrative descriptive bands, not official THOR uncertainty intervals, and are unadjusted for reporting behaviour. 2025 values are provisional in the source tables. n = 27 annual rows for SWORD (1999–2025) and 28 for EPIDERM (1998–2025); the table shows 2015–2025.

**Table 2. Reconciliation of the 2026 THOR tables with the official reports and coding notes**

| Item | Table value | Report or note value | Difference | Handling |
|---|---:|---:|---|---|
| SWORD silicosis, 2025 | 49 | 49 | 0 | Match |
| SWORD silicosis, 2024 | 42 | 42 | 0 | Match |
| Engineered-stone silicosis, 2025 | 20 | 19 | +1 | Both values stated |
| Engineered-stone silicosis, cumulative 1999–2025 | 44 | 43 | +1 | Both values stated |
| Engineered-stone share of silicosis, 2025 | 40.82% | 38.78% | +2.04 pp | Both values stated |
| Asthma age distribution (25–34 to 55–64 years) | 17%, 17%, 25%, 29% | 17%, 17%, 25%, 29% | 0 | Match |
| Skin disease aged <35 years, women; men | 55%; 38% (16–34 years) | 30%; 25% | −25; −13 pp | Report sentence matches 25–34 band only |
| Dermatitis substance rows, 2023–2025 | 590 (33 rows) | 612 printed total | −22 | Flagged unresolved |
| THORR06 asthma causative-agent rows | max deviation 7 (after removing Agent unknown) | 0 expected | 7 | Documented rounding residual |
| Pneumoconiosis subcategories minus total row, 2025 | 164 | 162 | +2 | Printed total used |
| Non-malignant pleural disease coding revision, Nov 2026 | revised series only | no pre-revision series | not estimable | Measurement break |

Note. pp, percentage points. Table values are from THORR01, THORR02, THORR06, THORS02 and THORS06 [3]; report values are from the 2026 HSE asthma, skin and silicosis reports [4-6]. The 40 coded reconciliation items are listed in Appendix Table A7 (27 matched, 3 numeric mismatches, 2 narrative mismatches, 1 table-internal gap, 7 other documented). In this table rows 1–2 and 6 are match items, rows 3–5 the three numeric mismatches, row 7 the two narrative mismatches, row 8 the internal gap, rows 9–10 other documented items (within rounding and documented note) and row 11 a coding note from THORR02 rather than an A7 item. The THORR06 gap of 7 is a documented rounding residual: after removing Agent unknown, row deviations are ≤7 across nine periods.

## Figure legends

**Figure 1.** Annual recorded diagnoses and individuals in SWORD (1999–2025) and EPIDERM (1998–2025). Shaded area marks the 2019–2025 main window; 2025 values are provisional. Source: THORR01 and THORS01.

**Figure 2.** Diagnosis-category decomposition of the 2019–2025 change for SWORD (A) and EPIDERM (B). Bars show 2019 and 2025 counts; labels give contribution to the total change. Non-malignant pleural disease (A) is affected by the November 2026 coding revision. Source: THORR02 and THORS02; Appendix Table A2.

**Figure 3.** Engineered-stone silicosis, 2017–2025. (A) Engineered-stone and non-engineered counts with the engineered-stone share of all silicosis; (B) dual reporting of the 2025 count (THORR01 20 vs report 19), cumulative count (44 vs 43) and share (40.82% vs 38.78%). Source: THORR01 and HSE 2026 silicosis report.

**Supplementary material.** Additional file 1 contains the STROBE checklist and Appendix Tables A1–A13, including the 12-item Public Surveillance Table Audit Checklist v1 (Table A12) and the reusable audit script functions (Table A13).

