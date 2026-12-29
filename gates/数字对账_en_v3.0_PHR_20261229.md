# 数字对账记录 · Manuscript_en_v3.0_PHR.md 与 Additional_file_1_PHR_v3.0.md

> 日期：2026-12-29 ｜ 目标刊：Public Health Reports（Public health methodology） ｜ 稿件：Manuscript_en_v3.0_PHR.md（2,988 词）、Additional_file_1_PHR_v3.0.md、STROBE_checklist_en_v3.0_PHR.md
> 脚本：PHR改投_20261229/verify_numbers_en_v3_0_PHR.py ｜ 结果：PHR改投_20261229/verify_numbers_en_v3_0_PHR_result.json
> 逐条核验：verify_strobe_v3_phr.py 14 项 0 失败、verify_additional_file_v3_phr.py 28 项 0 失败、公开监测表核对脚本 60 项 0 失败、不确定性预算 62 项 0 失败、IIDB 外部对照 18 项源表断言通过、阶段2 断言 531 项 0 失败。

## 一、汇总

- 数字对账脚本 21 项检查，0 失败。主稿与 Additional file 1 的全部数字 token 0 未匹配。
- 主稿格式硬项：摘要 227 词（上限 250，四标签 Objectives、Materials and Methods、Results、Practice Implications），正文 Introduction 至 Conclusions 2,988 词（上限 3,000，不含标题、摘要、文献、表图注），表 2 张与图 3 幅合计 5 项（上限 5），AMA 第 11 版参考文献 34 条，编号 1 至 34 连续且 34 条全部被正文引用，PHR 本刊自引 4 条（编号 19 至 22，DOI 均经核验），STROBE 34 条中 Reported 31 条、适用项 31/31 等于 100%、N/A 3 条（6b、14c、16c）、Partial 0、Pending 0。
- 稿件文本完整，无残留标记。

## 二、数字池来源

verify_numbers_en_v3_0_PHR.py 递归收集以下来源的全部数值：阶段2 results_stage2.json 与七张面板（annual_panel.csv、category_panel.csv、silicosis_panel.csv、three_year_panel.csv、country_panel.csv、age_panel.csv、reconciliation_panel.csv），PHR改投_20261229 的 iidb_external_control_result.json、uncertainty_budget_result.json、public_surveillance_audit_checklist_result.json，以及最小结构白名单（年份 1996 至 2026、1 至 40 的计数类整数、断言计数 531 与 9,164）。主稿取 Abstract 至 References 之前加 Figure legends 段，Additional file 1 取 Table A2 之后，排除 URL、DOI、ORCID 与邮箱后逐 token 比对，允许 0 至 3 位小数舍入容差。主稿共 642 个数字 token，Additional file 1 共 2,379 个数字 token，全部命中数字池或结构白名单。

## 三、关键数值映射

| 稿件数值 | 来源 |
|---|---|
| SWORD 1,216、443、544，EPIDERM 1,019、361、273 | 阶段2 annual 与 annual_panel.csv |
| −63.57%（−67.32 至 −59.38）、−64.57%（−68.58 至 −60.05）、−55.26%（−59.56 至 −50.50）、−73.21%（−76.56 至 −69.38）、+22.80%（8.32 至 39.21）、−24.38%（−35.38 至 −11.50） | 阶段2 annual changes |
| 类别贡献 43.30%（37.80 至 49.37）、19.35%（14.99 至 23.88）、82.98%（79.73 至 86.04）等 | 阶段2 categories 与 uncertainty_budget_result.json category_contributions |
| 2019 至 2025 年蒙特卡洛区间 −59.63 至 −50.58 与 −76.68 至 −69.50，16 个主变化区间与解析带差不超过 0.3 个百分点 | uncertainty_budget_result.json percent_changes（200,000 次抽样，seed 20261229） |
| 工程石材 20 对 19、累计 44 对 43、份额 40.82% 对 38.78%、差 2.04 pp、份额差区间 −16.70 至 +20.75 pp、P(X≤19 均值 20)=0.4703、精确泊松区间 12.22 至 30.89 与 11.44 至 29.67 | uncertainty_budget_result.json dual_count |
| 590 对 612（差 −22，3.6%）、每例物质 2.201 至 2.284、前五份额 53.27% 至 56.86%、前五和 326、2020 至 2022 年 2.171 至 2.178 | uncertainty_budget_result.json thors06_gap22 与阶段2 three_year |
| 306/324、18 格、最大 16.67，86/90、4 格、最大 5.67，缺口 131.52 至 152.52 年均例、占 99,547.99 的 0.13% 至 0.15%、2020 年后仅 4 格 | 阶段2 country.suppression_audit 与 uncertainty_budget_result.json country_suppression |
| 年龄分布 17%、17%、25%、29%，皮肤 55%/38%（16 至 34 岁）对报告 30%/25% | 阶段2 age |
| 三年表合计差不超过 0.33（88 格），哮喘 68/71（95.77%）、皮炎 243/268（90.67%），每例 1.18 与 1.13、1.41 至 2.28 | 阶段2 three_year |
| 硅肺 53、18、21、37、17、42、49，工程石材 1、1、5、17、20，合计 44，占比 29.41%、40.48%、40.82%，报告 19、43、38.78%，中位 30.0 对均值 37.0 | 阶段2 silicosis 与 report_quotes |
| 对账 40 项（27 匹配、3 数字不符、2 叙述不符、1 表内缺口、7 其他），26/27 年，最多 73（2011），164 对 162（2025） | 阶段2 reconciliation 与 coding_rules |
| IIDB 全处方病 4,870 至 2,970（−39.01%，−41.73 至 −36.17）、呼吸核心 3,955 至 2,645（−33.12%）、D1 1,060 至 315（−70.28%）、D9 510 至 185（−63.73%）、D12 80 至 30（−62.50%），优先病种 7.51%（2,265 至 2,095，D3 −5.68% 带 −11.40 至 0.41）、非优先 67.26%（1,680 至 550），2020 至 2025 年 +134.55% 对 −16.95%，r=0.245（4/10）、r=0.337（6/8）、r=0.367、0.275、−0.032 | iidb_external_control_result.json |
| 稳健性 R4 −6.46% 与 −15.48%，哮喘模型 −3.25%（−5.34 至 −1.12）对原始 −8.839%（−12.981 至 −4.500），差 5.59 pp，皮肤 −9.3%（−10.4 至 −8.1）对 −12.257%（−15.803 至 −8.561），差 2.96 pp，2025 摘要 −8% 与 −60%，OR 2.4 与 4.0，报告人数 339/100 对 471/193 | 阶段2 robustness 与 external_anchors |
| 断言计数 531、9,164、62、18、60 | results_stage2.json assertions_total、verify_stage2_result.json、uncertainty_budget_result.json、iidb_external_control_result.json、public_surveillance_audit_checklist_result.json |

## 四、派生值

| 数值 | 算法 |
|---|---|
| 2.04 pp | 40.82 − 38.78 |
| 3.6% | 22 / 612 = 3.59% |
| 29.41%、40.48%、40.82%、38.78% | 5/17、17/42、20/49、19/49 |
| 0.13% 至 0.15% | 131.52 与 152.52 除以 99,547.99 |
| 5.59 pp 与 2.96 pp | 官方模型与原始计数年变化之差 |

## 五、附带核验

- 四标签摘要、Practice Implications 一节、无 Key messages 块、无 v2.1 与 OEM 残留：verify_en_v3_PHR.py 58 项 0 失败。
- 门 C 机械检查（gate_text.py）：主稿、STROBE 清单、Additional file 1 三件均 FAIL 0、WARN 0。
- writing-gate：主稿 PASS（AI 率 31.8，low）、STROBE 清单 PASS（51.4，low）、Additional file 1 PASS（49.5，low），三件均无阻断项、无警告项。
- writing_check：三件通过（引号 0、破折号 0、分号 0、省略号 0、AI 腔词无）。

## 六、结论

英文 v3.0 主稿与 Additional file 1 的数字与冻结阶段2 数据、三项升级分析结果完全可回查，数字对账 0 失败，门 C 与写作门禁全过，可进入门 A 校样与门 B 多厂商对抗复评。
