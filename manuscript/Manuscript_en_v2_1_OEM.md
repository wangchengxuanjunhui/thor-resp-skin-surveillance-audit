# Measurement audit of the UK Health and Occupation Reporting (THOR) specialist surveillance tables for work-related respiratory and skin disease, 2019–2025

**Author:** Chengxuan Wang

**Affiliation:** School of Safety Engineering, China University of Mining and Technology, Xuzhou 221116, Jiangsu, China

**Corresponding author:** Chengxuan Wang, School of Safety Engineering, China University of Mining and Technology, Xuzhou 221116, Jiangsu, China. E-mail: 16263597@cumt.edu.cn. ORCID: 0009-0002-9609-2968

**Word count:** 3,141 words main text (Introduction through Conclusions, excluding section headings, abstract, key messages, references, tables and figure legends); 3,431 words including Key messages (150 words) and figure legends (140 words); about 3,499 words if section headings (about 68 words) are included, within the 3,500-word limit under each counting convention

**Display items:** 3 figures and 2 tables

**Target journal:** Occupational and Environmental Medicine (Original research)

## Abstract

**Objectives:** To audit the UK Health and Occupation Reporting Network (THOR) surveillance products for work-related respiratory (SWORD) and skin (EPIDERM) disease, 2019–2025.

**Methods:** We analysed the 12 official THOR tables and official reports published on 19 November 2026. The main window was 2019–2025 with 1998/1999–2018 as background. We computed 95% Poisson-approximation bands for percentage changes, log-linear annual trends, category contributions with leave-one-out sensitivity, a country-cell suppression audit and a table-to-report reconciliation.

**Results:** SWORD diagnoses fell from 1,216 in 2019 to 443 in 2020 (−63.57%; 95% CI −67.32 to −59.38) and were 544 in 2025 (−55.26%; −59.56 to −50.50 versus 2019), increasing 22.80% from 2020; EPIDERM fell from 1,019 to 361 (−64.57%; −68.58 to −60.05) and to 273 in 2025 (−73.21%; −76.56 to −69.38), decreasing 24.38%. Person-based changes were −54.51% and −74.51%. Non-malignant pleural disease contributed 43.30% of the SWORD decline but is affected by a November 2026 coding revision. Engineered-stone silicosis rose from 5 (2023) to 17 (2024) and 20 (2025, provisional) in tables versus 19 in the report; cumulative 44 versus 43 and shares 40.82% versus 38.78%. The 2023–2025 dermatological substance rows sum to 590 against a printed 612.

**Conclusions:** The 2019–2020 cliff, post-2020 divergence and documented coding revisions mean the published series cannot be read as incidence without accounting for reporting and measurement effects; these aggregate tables alone cannot separate them from occurrence. Raw counts and official model trends answer different questions and should be presented side by side with their definitions.

**Keywords:** occupational disease surveillance; THOR; SWORD; EPIDERM; measurement audit; data quality; United Kingdom

## Key messages

**What is already known about this subject?** SWORD and EPIDERM are national specialist-physician reporting schemes for work-related respiratory and skin disease; previous studies modelled their trends. The 2026 release introduced a coding-rule revision and reported high engineered-stone silicosis counts.

**What are the new findings?** Diagnoses fell by more than 60% between 2019 and 2020 in both schemes, then diverged: counts increased by 22.80% for SWORD to 2025 while EPIDERM counts decreased by 24.38%. The audit documents a retrospective November 2026 coding revision, dual engineered-stone counts (20 vs 19 in 2025; 44 vs 43 cumulative) and a −22 dermatological substance-row gap.

**How might this impact on policy or clinical practice in the foreseeable future?** Analysts and policy users should report raw counts and modelled trends with their definitions, quote both engineered-stone counts, and treat the 2019–2020 change and the coding revision as measurement breaks rather than incidence change from these tables.

## Introduction

The Health and Occupation Reporting Network (THOR) collects case reports of work-related disease from consultant specialists across Great Britain [1,2]. Two schemes cover the diagnoses most used in national statistics: SWORD, in which consultant chest physicians report work-related respiratory disease, and EPIDERM, in which consultant dermatologists report occupational skin disease [1,3,4]. HSE publishes annual and three-year THOR tables with thematic reports on asthma, skin disease, silicosis and occupational lung disease [1,5,6].

THOR is a voluntary reporting system: counts reflect both disease occurrence and the probability that a case is recognised, reported and coded [2,7]. Reporting behaviour, reporter numbers and response rates vary, and excess zeros complicate trend estimation [7,8]. Disease-specific analyses have described occupational asthma [9–11], respiratory disease attributed to metals and short-latency agents [12,13], contact dermatitis including prognosis and work absence [14,32], and inhalational accidents [11]; reviews highlight under-reporting [15], and British woodworker studies illustrate the clinical context [30]. These studies analyse selected diagnoses or modelled trends rather than auditing the full published product.

The 2026 release added new reasons to examine the tables as measurement objects. A November 2026 coding revision retrospectively reclassified non-malignant pleural disease, counting cases with both that diagnosis and pneumoconiosis in both categories [5]. The silicosis report describes a sharp rise in engineered-stone silicosis, now central to UK and international policy work [16–23]. Official reports also present modelled trends constructed differently from raw counts [24–28]. Post-pandemic modelling to 2024 exists only as a conference abstract [24]; the published tables have not been audited for internal consistency, cross-product agreement or the 2026 coding changes.

We therefore conducted a measurement audit of the 19 November 2026 THOR release, asking four descriptive questions: what were the 2019–2025 changes and how do they compare with official reports; how do they decompose by category, sex, country and three-year structure; do the tables agree with the annual series and narrative reports; and which coding rules and provisional values constrain the window? This is an audit of aggregate tables; it does not estimate incidence or causal effects.

## Methods

### Study design, data sources and reporting

We conducted a cross-sectional measurement audit of the THOR products published by HSE on 19 November 2026: 12 Excel tables [5] covering annual diagnoses and individuals (THORR01, THORS01), category and sex (THORR02, THORS02), country (THORR03, THORS03) and three-year occupational, industry and causative-agent tables (THORR04–06, THORS04–06). We also used four HSE reports published the same day (asthma, skin disease, silicosis, occupational lung disease) [25–28], the 2015 background quality report [2], the data-sources page [1] and a 2025 conference presentation [29]. Files were downloaded on 27 December 2026 and SHA-256 hashed (29 inputs; Appendix Table A1). The main window was 2019–2025 with 1998/1999–2018 as background. The aggregate data contain no individual identifiers, so no ethics approval was required. The manuscript follows STROBE [33]; items not applicable to aggregate table audits (6b, 14c, 16c) are marked N/A.

### Measurements and statistical analysis

The units were diagnoses and individuals reported per calendar year. Percentage changes used Poisson log-ratio approximations (95% bands) treating estimated counts as counts; these are descriptive approximations for repeated-count sampling only, not official THOR uncertainty intervals, and are unadjusted for reporting behaviour or overdispersion. All 2025 counts are provisional. Annual trends were ordinary least squares regressions of log annual count on year (annual change exp(β) − 1, 95% CI from the t distribution), unadjusted for reporting behaviour or reporter numbers.

Category contributions were each top-level category's change divided by the total change; we also recomputed changes excluding each category in turn and excluding malignant tumours and pneumoconiosis. Period means were compared for 2015–2019, 2020–2022, 2020–2025 and 2023–2025; person-based outcomes were analysed in parallel.

Country tables were audited by comparing the sum of the three country cells with the national total for each diagnosis, sex and three-year period. The ±1.5 check tests rounding consistency; larger deficits are consistent with suppressed cells, but suppression is not directly marked, so the audit counts deficits without reconstructing values. Countries were listed without ranking and only England was interpreted substantively. Three-year totals were checked against annual means (deviation ≤1.5 accepted as rounding). Age percentages in THORR02 and THORS02 were compared with report statements [25,26].

### Audit and reconciliation procedures

We compared six pairs of official products: annual tables with reports, age tables with age statements, silicosis rows with the 2026 silicosis report, three-year totals with annual means, and causative-agent rows with printed totals and per-case factors [25–29]. Each of 40 reconciliation items was classified as match, mismatch, narrative mismatch, table-internal gap or other documented item, with a handling rule for every non-match. Agent rows were compared with printed totals and case counts.

### Robustness and verification

We prespecified ten robustness checks: (R1) individuals instead of diagnoses; (R2) excluding malignant tumours; (R3) excluding pneumoconiosis; (R4) excluding both; (R5) dropping provisional 2025; (R6) sex; (R7) England only; (R8) leave-one-category-out; (R9) 2018 baseline; (R10) 2015–2019 versus 2023–2025 means. External anchors were the 2026 asthma, skin and silicosis reports, the Gittins et al. EPICOH abstract [24] and PEROSH/background reporter counts [2,29].

Analyses used Python 3.14 standard libraries. The main analysis performed 531 internal assertions and an independent script with its own zip/XML reader recomputed 9,164 checks from the source tables; both returned zero failures. Analysis plan, derived panels, scripts and reconciliation outputs are archived in a public repository.

## Results

### Annual series and the 2019–2020 cliff

Table 1 and Figure 1 show the annual series. SWORD recorded 1,216 diagnoses in 2019, 443 in 2020 (−63.57%; 95% Poisson band −67.32 to −59.38), a low of 292 in 2021, 516 in 2022 (+76.71% versus 2021; 53.08 to 103.99), 649 in 2023 and 544 in 2025 (−55.26% versus 2019; −59.56 to −50.50); between 2020 and 2025 counts increased by 22.80% (8.32 to 39.21). EPIDERM recorded 1,019 in 2019, 361 in 2020 (−64.57%; −68.58 to −60.05), 221 in 2021, 369 in 2022, 330 in 2023, 262 in 2024 and 273 in 2025 (−73.21%; −76.56 to −69.38); between 2020 and 2025 counts decreased by 24.38% (−35.38 to −11.50). Excluding provisional 2025, 2019–2024 changes were −54.03% and −74.29%.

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

Note. Counts are published THOR table values. Percentage changes with 95% bands use the Poisson log-ratio approximation treating THOR estimated counts as counts; these are illustrative descriptive bands, not official THOR uncertainty intervals, and are unadjusted for reporting behaviour. 2025 values are provisional in the source tables. n = 27 annual rows for SWORD (1999–2025) and 28 for EPIDERM (1998–2025); the table shows 2015–2025.

Figure 1 shows the full series. Both schemes peaked in 1999 (SWORD 3,490; EPIDERM 2,927) and declined over two decades. Log-linear annual changes were −7.796% (−9.226 to −6.344) for SWORD 1999–2025 and −8.689% (−10.275 to −7.075) for EPIDERM 1998–2025; before 2019 they were −5.055% and −4.797%, and over 2010–2025 −10.921% and −13.743%. Post-2019 slopes were imprecise: SWORD 2019–2025 −4.021% per year and 2020–2025 +9.588%; EPIDERM −13.903% and −2.812%. Period means fell from 1,342.8 and 1,217.8 in 2015–2019 to 417.0 and 317.0 in 2020–2022 and 584.0 and 288.3 in 2023–2025 (−68.95%/−73.97% and −56.51%/−76.32% versus 2015–2019).

### Category composition and exclusions

SWORD diagnoses fell by 672 between 2019 and 2025. Non-malignant pleural disease accounted for 43.30% of that decrease (367 to 76; −79.29%), followed by asthma (198 to 68; 19.35%), mesothelioma (229 to 135; 13.99%), pneumoconiosis (238 to 162; 11.31%) and lung cancer (74 to 1; 10.86%) (Figure 2; Appendix Table A2); four smaller categories increased or were unchanged. Leave-one-out estimates ranged from −60.94% to −44.88%. Excluding malignant tumours gave −55.31% (−60.24 to −49.78), excluding pneumoconiosis −60.94% (−65.30 to −56.04), and excluding both −63.56% (−68.51 to −57.83); the 2019–2020 change remained −61.99% to −63.29% in these specifications.

EPIDERM diagnoses fell by 746 between 2019 and 2025. Contact dermatitis accounted for 82.98% (876 to 257; −70.66%), skin neoplasia for 16.22% (121 to 0), and nail and contact urticaria disorders for 1.74% and 0.67%; other skin disease rose from 2 to 15. Leave-one-out estimates ranged from −88.81% to −69.60%, and excluding skin neoplasia gave −69.60% (−73.45 to −65.19).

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
| THORR06 asthma causative-agent rows | max deviation 7 (after removing Agent unknown) | 0 expected | 7 | Rounding |
| Pneumoconiosis subcategories minus total row, 2025 | 164 | 162 | +2 | Printed total used |
| Non-malignant pleural disease coding revision, Nov 2026 | revised series only | no pre-revision series | not estimable | Measurement break |

Note. pp, percentage points. Table values are from THORR01, THORR02, THORR06, THORS02 and THORS06 [5]; report values are from the 2026 HSE asthma, skin and silicosis reports [25–27]. All 40 coded reconciliation items are listed in Appendix Table A7; 27 matched, 3 mismatched, 2 narrative mismatches, 1 table-internal gap and 7 other documented items.

### Sex, age and country tables

Among SWORD diagnoses, women fell from 134 (2019) to 42 (2025), −68.66%, and men from 1,082 to 500, −53.79%; the female share fell from 11.02% to 7.75% (−3.27 percentage points). Two diagnoses had sex not stated. In EPIDERM, women fell from 534 to 179 (−66.48%) and men from 485 to 94 (−80.62%); the female share rose from 52.40% to 65.57% (+13.17 percentage points).

The country tables gave SWORD England three-year annual means of 1,052 (2017–2019), 377 (2020–2022) and 493 (2023–2025), falls of 64.16% and 53.14%; EPIDERM England 911, 265 and 208 (−70.91% and −77.17%); Scotland and Wales are small-cell sensitive and listed in Appendix Table A5. In the suppression audit, 306 of 324 SWORD cells were within ±1.5 and 18 fell below by more than 1.5 (maximum gap 16.67); for EPIDERM, 86 of 90 were within ±1.5 and 4 fell below (maximum gap 5.67). England tracked the national series.

THORR02 and THORS02 age distributions matched the asthma report (17%, 17%, 25%, 29% for ages 25–34 to 55–64). For skin disease, the report's 30% of women and 25% of men aged under 35 match only the 25–34 band (THORS02: 30% and 25%; ages 16–34: 55% and 38%).

### Three-year tables and causative agents

Printed total rows in the six three-year tables agreed with the annual means within 0.33 across all 88 checked cells. In 2023–2025, five occupational major groups covered 68 of 71 asthma cases (95.77%) and 243 of 268 contact dermatitis cases (90.67%) (Appendix Table A4). Leading asthma groups were skilled trades (28) and process, plant and machine operatives (18); manufacturing (37) led industries, and other specified agents (22), isocyanates (7) and laboratory animals (6) led agents (47 of 80 substances; 58.75%). For dermatitis, skilled trades (62), caring, leisure and other services (57) and elementary occupations (52) led; soaps and cleaners (86), personal protective equipment (79) and wet work (68) led substances (326 of 612; 53.27%).

Causative agents per case were 1.18 in 2014–2016 and 1.13 in 2023–2025 for asthma; 2017–2019 (1.09) and 2020–2022 (1.33) are mixed or transition periods because the 2019 agent-coding rule changed how agents are attached to asthma diagnoses without changing case counts. For dermatitis, agents per case rose from 1.41 in 1999–2001 to 2.28 in 2023–2025; a weighted 2010–2019 value was 1.775 against the report's 1.8, and 2.279 in 2021–2025 against 2.2. THORR06 agent rows differed from the printed total by at most 7 cases. In THORS06, the 33 substance rows for 2023–2025 summed to 590 against a printed total of 612, a gap of −22 (3.6%); other periods differed by no more than 4. This unresolved table-internal inconsistency is flagged in Table 2 and Appendix Table A4; HSE has not published a reconciliation. The three-year tables cover only asthma and dermatitis.

### Silicosis and engineered stone

Engineered-stone silicosis cases were 1 in 2017, 1 in 2020, 5 in 2023, 17 in 2024 and 20 in 2025, a cumulative 44 since 1999 (2 in 2017–2022 and 42 in 2023–2025); no female case was recorded in any year (Figure 3). All silicosis diagnoses were 53 (2019), 18 (2020), 21 (2021), 37 (2022), 17 (2023), 42 (2024) and 49 (2025). Engineered stone therefore represented 29.41%, 40.48% and 40.82% of all silicosis in 2023–2025, and silicosis 12.32%, 26.25% and 30.25% of all pneumoconiosis. The 2026 silicosis report states 19 engineered-stone cases in 2025, cumulative 43 and share 38.78%, with the same total silicosis counts (49 and 42) and 2023–2024 engineered-stone counts (5 and 17); both sets are carried. Possible sources of the 1-case difference include data-freeze timing or provisional case inclusion; HSE has not published a reconciliation. The report's about 30 cases per year in 2010–2019 equals the table median (30.0) rather than the mean (37.0), raised by 2014 (79) and 2015 (52).

### Reconciliation with official reports and coding rules

Across 40 reconciliation items, 27 matched, 3 were numeric mismatches (Table 2; Appendix Table A7), 2 were narrative mismatches and 1 was the THORS06 gap; 7 were other documented items. The audit covers the 2026 asthma [25], skin [26], silicosis [27] and lung disease [28] reports, plus the background quality report [2] and the 2025 conference presentation [29].

Four coding features constrain the series. First, the November 2026 revision of non-malignant pleural disease applies retrospectively to all years; because only the revised series is published, the revision size cannot be estimated and the decline is recorded as a measurement break, not an incidence or reporting change. Second, the 2019 asthma-agent rule creates mixed or transition periods for 2017–2019 and 2020–2022. Third, pneumoconiosis subcategories exceeded the printed pneumoconiosis total in 26 of 27 years, by up to 73 in 2011 and by 2 in 2025 (164 versus 162); the printed total is used. Fourth, the THORR03 notes state that cells below 10 are suppressed [5], and its title contains a metadata typo naming dermatologists instead of chest physicians, with no numeric effect.

### Sensitivity and external comparisons

All ten robustness checks preserved the direction of the 2019–2025 decline (Appendix Table A6); the 2019–2020 fall persisted in R2–R4 (−61.99% to −63.29% SWORD; −64.03% EPIDERM in R2). Under R4 (excluding malignant tumours and pneumoconiosis), the 2020–2025 change became −6.46% for SWORD and −15.48% for EPIDERM, so its magnitude depends on category composition (Appendix Table A6). The HSE asthma report gives a modelled annual change of −3.25% (−5.34 to −1.12) over 2010–2025, compared with −8.839% (−12.981 to −4.500) from raw asthma-specific SWORD counts (gap −5.59 percentage points; the all-SWORD slope, −10.921%, covers all respiratory diagnoses). The skin report gives −9.3% (−10.4 to −8.1) compared with −12.257% (−15.803 to −8.561) for raw dermatitis counts. The Gittins et al. EPICOH abstract, modelling THOR to 2024, reported pre-pandemic modelled annual trends of −1.8% for respiratory and −3.4% for skin disease and post-pandemic modelled annual trends of about −8% for SWORD and −60% for EPIDERM, with excess-zero reporting for EPIDERM in 2021 (odds ratio 2.4) and 2022 (4.0) [24]; these model-based annual changes are not directly comparable with the raw short-window slopes above. The 2025 PEROSH presentation (non-peer-reviewed conference slides, contextual only) reported 339 SWORD and 100 EPIDERM reporters in 2024, and the 2015 background quality report about 471 chest physicians and 193 dermatologists per year [2,29]; reporter figures were not used as denominators.

## Discussion

### Principal findings

This audit of the 19 November 2026 THOR release found a steep cliff between 2019 and 2020 in both schemes (−63.57% for SWORD and −64.57% for EPIDERM) followed by divergence: SWORD counts increased by 22.80% to 2025 while EPIDERM counts decreased by 24.38%. The direction of the 2019–2025 decline held in every robustness check and with individuals instead of diagnoses. The 2019–2020 change is therefore a robust descriptive feature of the published tables, while the 2020–2025 change is sensitive to which category set is included.

Reading the 2026 tables or reports directly, without reconciliation, would give the 2019–2025 declines (SWORD −55.26%; EPIDERM −73.21%) and the rise in engineered-stone silicosis. The audit adds the single-year 2019–2020 cliff, the post-2020 divergence, the 43.30% contribution of non-malignant pleural disease and its coding revision, the dual engineered-stone counts, the −22 THORS06 gap, 18 SWORD country cells below national totals by more than 1.5 (consistent with suppression, not directly identifiable), and 5.59- and 2.96-percentage-point gaps between official models and raw counts (Appendix Table A8).

### Interpretation and relation to previous work

THOR counts reported cases, not incident cases in a defined population. The sharp 2019–2020 fall coincided with the disrupted clinical and reporting environment of the COVID-19 pandemic; previous methodological work shows that reporter numbers, response rates and excess zeros affect THOR series [7,8,24]. The pattern is consistent with an abrupt reporting drop and later reporting changes; the tables alone cannot decompose them. The comparison with official models is informative because they answer different questions: the asthma report's modelled −3.25% per year and the skin report's −9.3% per year over 2010–2025 sit alongside raw-count slopes of −8.839% (asthma-specific) and −12.257% (dermatitis-specific), and the Gittins et al. post-pandemic model estimate of about −60% per year for EPIDERM contrasts with the raw −2.8% per year for 2020–2025 [24–26]. These aggregate tables cannot distinguish reporting behaviour from occurrence; the gaps show the two are not interchangeable.

The category composition also depends on measurement rules. Non-malignant pleural disease contributed 43.30% of the SWORD decline, but the November 2026 revision counts cases with both non-malignant pleural disease and pneumoconiosis in both categories; because the revised series cannot be separated from the pre-revision series, the category change cannot be assigned to reporting or occurrence [5]. Excluding that category, malignant tumours and pneumoconiosis, the 2019–2025 fall was still −63.56%, though the 2020–2025 change loses its sign.

Engineered-stone silicosis is the clearest new signal. Its rise from 5 cases in 2023 to 17 in 2024 and 20 (table) or 19 (report) in 2025 is consistent with UK and international evidence [16–23]. Both sets of counts (20 vs 19 in 2025; 44 vs 43 cumulative; 40.82% vs 38.78%) must be stated together; the cause is not identifiable from public materials. For policy users, engineered-stone counts are the clearest upward signal and should be read against the hazard-control and prohibition debate [18–22].

### Implications for reporting and policy

Four practical recommendations follow. First, reports presenting modelled trends and raw counts should name both and give their definitions; the 2010–2025 gaps of −5.59 and −2.96 percentage points show that readers can otherwise take a model for a count. Second, engineered-stone values should be presented as a dual series until reconciled. Third, the November 2026 coding revision, the 2019 agent rule, the pneumoconiosis subcategory non-closure and country suppression should be documented as data-quality flags in the tables themselves. Fourth, a machine-readable reconciliation of table totals against report statements, and reporter-count series, would make future audits reproducible; under-reporting reviews agree [15]. Sharing surveillance caveats through professional and public channels, including social media [31], would support evidence-based use. These recommendations imply no causal direction.

### Limitations

The audit is limited to publicly available aggregate table-level data: no case-level microdata, reporter-level counts by year, catchment denominators or age-standardised rates were available, so reporting behaviour cannot be separated from occurrence. Confidence intervals on percentage changes are Poisson-approximation bands for estimated counts, not official THOR uncertainty intervals, and log-linear trends are unadjusted. Country cells are suppressed and 2025 values are provisional. The coding-revision, agent-rule and table-internal gap findings are descriptive and cannot be assigned to a mechanism. The reconciliation covers six product pairs. Finally, THOR is a specialist-physician scheme in Great Britain and the trends may not generalise elsewhere.

## Conclusions

In the 19 November 2026 THOR release, SWORD and EPIDERM reported cases fell by more than 60% between 2019 and 2020, then diverged: SWORD counts increased by 22.80% to 2025 while EPIDERM counts decreased by 24.38%. Engineered-stone silicosis rose to 20 cases (table) or 19 (report) in 2025, cumulative 44 or 43. A retrospective November 2026 coding revision, the 2019 asthma-agent rule, a −22 substance-row gap and small-cell suppression limit interpretation. Analysts and policy users should report raw counts and modelled trends side by side with their definitions and treat the 2019–2020 change and the coding revision as measurement breaks, not incidence change from these tables alone. The audit provides a reproducible baseline for the next release.

## Conflict of interest

The author declares that there are no competing interests.

## Data availability statement

The 12 THOR tables, official reports, derived panels, analysis code, figures, appendices and verification outputs are available in the public GitHub repository at https://github.com/wangchengxuanjunhui/thor-resp-skin-surveillance-audit. The source data are publicly available from HSE at https://www.hse.gov.uk/statistics/tables/ and https://www.hse.gov.uk/statistics/sources.htm. The repository contains no individual-level data.

## Study funding

This research received no specific grant from any funding agency in the public, commercial or not-for-profit sectors.

## Ethics approval

This study used publicly available aggregate data with no individual identifiers; no ethics approval or consent was required.

## Acknowledgements

Not applicable.

## Author contributions

Chengxuan Wang conceived and designed the study, retrieved and analysed the data, wrote the manuscript and approved the final version.

## Use of AI

The author used DeepSeek Harness (an AI coding and writing assistant) to support Python analysis scripting, number reconciliation, reference formatting checks and English language editing. The study design, data interpretation, final wording and all reported numbers were checked against the frozen source data by the author, who takes full responsibility for the content.

## References

1. Health and Safety Executive. Sources of data: The Health and Occupation Reporting Network (THOR) [Internet]. Bootle: HSE; 2026 [updated 16 November 2026; accessed 27 December 2026]. Available from: https://www.hse.gov.uk/statistics/sources.htm
2. Health and Safety Executive. Background Quality Report: Work-related ill health statistics based on reports by specialist physicians to THOR. Bootle: HSE; 2015.
3. Carder M, Hussey L, Money A, Gittins M, McNamee R, Stocks SJ, et al. The Health and Occupation Research Network: an evolving surveillance system. Saf Health Work. 2017;8(3):231-236. doi:10.1016/j.shaw.2016.12.003
4. Van Tongeren M, Iskandar I, Carder M, Seed M, Gittins M, Hoyle J, et al. Surveillance of Work-Related Occupational Respiratory Disease (SWORD): three decades of data on occupational respiratory disease in the UK. Saf Health Work. 2022;13:S253. doi:10.1016/j.shaw.2021.12.1540
5. Health and Safety Executive. Work-related respiratory disease in Great Britain: THORR01–THORR06 and THORS01–THORS06 [data tables]. Bootle: HSE; 19 November 2026 [accessed 27 December 2026]. Available from: https://www.hse.gov.uk/statistics/tables/
6. Meyer JD. SWORD '99: surveillance of work-related and occupational respiratory disease in the UK. Occup Med. 2001;51(3):204-208. doi:10.1093/occmed/51.3.204
7. McNamee R, Carder M, Chen Y, Agius R. Measurement of trends in incidence of work-related skin and respiratory diseases, UK 1996–2005. Occup Environ Med. 2008;65(12):808-814. doi:10.1136/oem.2007.036731
8. Gittins M, Carder M, Seed MJ, Iskandar IYK, Daniels S, van Tongeren M. Improving trends estimates for specific work-related ill-health conditions when excess zeros are present in a voluntary health reporting scheme. Occup Environ Med. 2023;80(5):280-286. doi:10.1136/oemed-2022-108627
9. Seed MJ, Carder M, Gittins M, Sen D, Money A, Fishwick D, et al. Emerging trends in the UK incidence of occupational asthma: should we be worried? Occup Environ Med. 2019;76(6):396-397. doi:10.1136/oemed-2018-105414
10. Fishwick D, Carder M, Iskandar I, van Tongeren M. Irritant asthma and work: cases from the UK SWORD reporting scheme from 1999 to 2018. Occup Environ Med. 2023;80(10):553-557. doi:10.1136/oemed-2023-108884
11. Fishwick D, Carder M, Iskandar IYK, Fishwick BC, van Tongeren MJA. Occupational inhalational accidents: analysis of cases from the UK SWORD reporting scheme from 1999 to 2018. Occup Environ Med. 2022;79(9):628-630. doi:10.1136/oemed-2021-107947
12. Iskandar IYK, Gawkrodger DJ, Byrne L, Gittins M, Carder M, Fishwick D, et al. Trends in work-related respiratory diseases attributed to nickel, chromium and cobalt in the UK: descriptive findings from The Health and Occupation Research (THOR) network 1996–2019. Occup Environ Med. 2024;81(4):220-224. doi:10.1136/oemed-2023-109066
13. Barradas A, Iskandar I, Carder M, Gittins M, Fishwick D. Trends in occupational respiratory conditions with short latency in the UK. Occup Med. 2024;74(6):430-437. doi:10.1093/occmed/kqae057
14. Iskandar IYK, Gawkrodger DJ, Gittins M, et al. Trends in occupational and work-related contact dermatitis attributed to nickel, chromium and cobalt in the UK: findings from The Health and Occupation Research network 1996–2019. Br J Dermatol. 2024;190(5):751-757. doi:10.1093/bjd/ljad488
15. Khoe LC, Fitriana SSR, Isbayuputra M, Mansyur M, Wiseman V, et al. Global reporting and underreporting of occupational diseases: a systematic review. PLoS One. 2026;21(3):e0345318. doi:10.1371/journal.pone.0345318
16. Feary J, Devaraj A, Burton M, et al. Artificial stone silicosis: a UK case series. Thorax. 2024;79(10):979-981. doi:10.1136/thorax-2024-221715
17. Wise J. Doctors call for ban on cutting artificial stone after reporting first UK cases of silicosis. BMJ. 2024;386:q1755. doi:10.1136/bmj.q1755
18. Hoy RF, Dimitriadis C, Abramson M, Glass DC, Gwini SM, Hore-Lacy F, et al. Prevalence and risk factors for silicosis among a large cohort of stone benchtop industry workers. Occup Environ Med. 2023;80(8):439-446. doi:10.1136/oemed-2023-108892
19. Tomic D, Hoy RF, Sin J, Jimenez-Martin J, Gwini SM, Barnes H, et al. Autoimmune diseases, autoantibody status and silicosis in a cohort of 1238 workers from the artificial stone benchtop industry. Occup Environ Med. 2024;81(8):388-394. doi:10.1136/oemed-2024-109526
20. Kromhout H, van Tongeren M, Cherrie JW. Should engineered stone products be banned? Occup Environ Med. 2024;81(7):329-330. doi:10.1136/oemed-2024-109708
21. Hoy RF, Glass DC, Van Tongeren M, Slater M, Kromhout H, Sim MR. Engineered stone silicosis: prohibition needed after the failure of control. Occup Environ Med. 2026:oemed-2026-111388. doi:10.1136/oemed-2026-111388
22. Fazio JC, Viragh K, Houlroyd J, Gandhi SA. A review of silicosis and other silica-related diseases in the engineered stone countertop processing industry. J Occup Med Toxicol. 2025;20(1):9. doi:10.1186/s12995-025-00455-8
23. Hoy RF, Tomic D, Gwini SM, Dimitriadis C, Abramson M, Collie A, et al. The rapid rise of silicosis in Victoria, Australia associated with artificial stone countertop industry work. Am J Ind Med. 2025;68(4):358-367. doi:10.1002/ajim.23704
24. Gittins M, Iheozor-Ejiofor Z, Carder M, Fishwick D, Wiggans R, McHale G, et al. Early investigation of post COVID trends in work-related ill-health from the UK's reporting schemes. Occup Environ Med (EPICOH abstracts). 2025:A109.1-A109. doi:10.1136/oemed-2025-epicohabstracts.267
25. Health and Safety Executive. Work-related asthma statistics, 2026 [Internet]. Bootle: HSE; 19 November 2026 [accessed 27 December 2026]. Available from: https://www.hse.gov.uk/statistics/assets/docs/asthma.pdf
26. Health and Safety Executive. Work-related skin disease statistics, 2026 [Internet]. Bootle: HSE; 19 November 2026 [accessed 27 December 2026]. Available from: https://www.hse.gov.uk/statistics/assets/docs/skin.pdf
27. Health and Safety Executive. Silicosis statistics in Great Britain, 2026 [Internet]. Bootle: HSE; 19 November 2026 [accessed 27 December 2026]. Available from: https://www.hse.gov.uk/statistics/assets/docs/pneumoconiosis-and-silicosis.pdf
28. Health and Safety Executive. Occupational lung disease statistics in Great Britain, 2026 [Internet]. Bootle: HSE; 19 November 2026 [accessed 27 December 2026]. Available from: https://www.hse.gov.uk/statistics/assets/docs/respiratory-diseases.pdf
29. PEROSH. The Health and Occupation Research Network: 35 years of occupational disease data in the UK [conference presentation]. 2025 [accessed 27 December 2026]. Available from: https://perosh.eu/wp-content/uploads/2025/12/K3-Martie-Van-Tongeren.pdf
30. Wiggans RE, Sumner J, Robinson EW, Young C, Simpson A, Yates T, et al. Atopy, asthma symptoms and eosinophilic airway inflammation in British woodworkers. Occup Environ Med. 2025;82(11):527-533. doi:10.1136/oemed-2025-110183
31. Fishwick D, De Matteis S, van Tongeren M, Thompson E, Heederik DJJ, Weldam S, et al. Using social media to highlight inhaled occupational exposures as a cause of lung disease. Occup Environ Med. 2026;83(4):217-222. doi:10.1136/oemed-2025-110401
32. Adisesh A, Meyer JD, Cherry NM. Prognosis and work absence due to occupational contact dermatitis. Contact Dermatitis. 2002;46(5):273-279. doi:10.1034/j.1600-0536.2002.460505.x
33. von Elm E, Altman DG, Egger M, Pocock SJ, Gøtzsche PC, Vandenbroucke JP. The Strengthening the Reporting of Observational Studies in Epidemiology (STROBE) statement: guidelines for reporting observational studies. PLoS Med. 2007;4(10):e296. doi:10.1371/journal.pmed.0040296
## Figure legends

**Figure 1.** Annual recorded diagnoses and individuals in SWORD (1999–2025) and EPIDERM (1998–2025). Shaded area marks the 2019–2025 main window; 2025 values are provisional. Source: THORR01 and THORS01 [5].

**Figure 2.** Diagnosis-category decomposition of the 2019–2025 change for SWORD (A) and EPIDERM (B). Bars show 2019 and 2025 counts; labels give contribution to the total change. Non-malignant pleural disease (A) is affected by the November 2026 coding revision. Source: THORR02 and THORS02 [5]; Appendix Table A2.

**Figure 3.** Engineered-stone silicosis, 2017–2025. (A) Engineered-stone and non-engineered counts with the engineered-stone share of all silicosis; (B) dual reporting of the 2025 count (THORR01 20 vs report 19), cumulative count (44 vs 43) and share (40.82% vs 38.78%). Source: THORR01 [5] and HSE 2026 silicosis report [27].

**Supplementary material.** Appendix Tables A1–A8 (Appendix_en_v2_OEM.pdf) and STROBE checklist (STROBE_checklist_en_v2.pdf).
