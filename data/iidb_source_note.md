# DWP IIDB01 source note

- Source: UK Department of Work and Pensions (DWP) Industrial Injuries Disablement Benefit (IIDB) statistics table IIDB01, "Prescribed diseases: new cases in England, Wales and Scotland by disease", obtained from the HSE statistics tables index (https://www.hse.gov.uk/statistics/tables/) on 29 December 2026; release date 19 November 2026 (same day as the THOR 2026 release).
- File: `cache/iidb01.xlsx` (409,796 bytes, SHA-256 62dc59f5b3689b2d3a79eacc4a43dbdb623771ef88effdb278dc358a83a90254), worksheet `IIDB01`.
- Extraction: Country = Great Britain, Gender = Total, Percentage disablement = all IIDB, years 2015-2025.
- Rounding: values in the table are rounded to the nearest 5; a hyphen means 0 or rounds to 0; NP means the disease was not prescribed in that year. All extracted cells are multiples of 5 (0 exceptions).
- Table notes (Notes worksheet): the 2020 decrease in new IIDB assessments was largely due to the COVID-19 pandemic, and 2021 may still have been affected; D3 (diffuse mesothelioma), D8 and D8A (asbestos-related lung cancer) were less affected because they were prioritised for assessment.
- Role in this audit: this is an external administrative control (new benefit assessments), not incident occupational disease and not THOR specialist reporting. It is used only to describe the shared 2019-2020 shock and differences in coding and assessment scope, never as an incidence validation series.
