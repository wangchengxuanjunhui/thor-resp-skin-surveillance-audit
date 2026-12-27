# 本刊自引检索与核验 · Occupational and Environmental Medicine

> 日期：2026-12-27 ｜ 目标刊：Occupational and Environmental Medicine（BMJ，ISSN 1351-0711，eISSN 1470-7926）｜ 要求：至少 3 条本刊自身文章，近 5 年优先，主题直接相关，经 DOI 核实并在正文实质引用（2026-12-27 用户令）
> 产物：`本刊自引核验.json`、`本刊自引检索与核验_OEM.md`、`_cache/crossref_oem_selfcitation_raw.json`、`_cache/crossref_oem_selfcitation_items.json`、`_cache/oem_selfcite_meta.json`

## 一、检索方式

- 2026-12-27 用 Crossref Journals API（`https://api.crossref.org/journals/1351-0711/works`，ISSN 1351-0711）检索 OEM 内与 THOR、SWORD、EPIDERM、职业性呼吸病、接触性皮炎、工程石材硅肺、监测完整性与报告行为相关的文章，限定 `from-pub-date:2021-01-01` 与 `type:journal-article`。
- 第一轮 8 组主题检索返回 114 条去重记录，第二轮 8 组定点检索返回 80 条去重记录。原始返回与逐条题名见 `_cache/crossref_oem_selfcitation_raw.json` 与 `_cache/crossref_oem_selfcitation_items.json`。
- 逐条元数据用 Crossref API `https://api.crossref.org/works/<doi>` 复核作者、题名、卷、期、页码与年份，结果存 `_cache/oem_selfcite_meta.json`（12 条，2026-12-27）。
- 核验工具：`reference_verify`（12 条批量），`retraction_check`（12 个 DOI 逐条），`paper_get`（6 条核心文献摘要复核）。
- 缺口说明：本轮只查 Crossref 与 PubMed 索引题录，未查 OpenAlex、Semantic Scholar、Google Scholar 与 Scopus，未做 OEM 全刊逐期翻阅。OEM 官网 2026-12-27 返回 Cloudflare 403，检索依赖 Crossref 记录。

## 二、入选与核验结果

12 条 OEM 自身文章全部入选，其中 2022–2026 年 11 条，2008 年 1 条（方法论历史锚点）。核心 8 条为正文必引，4 条为补充引用。

| 序号 | 文献 | 年 | 卷 | 期 | 页 | DOI | reference_verify | retraction_check | 正文引用角色 |
|---|---|---:|---|---:|---|---|---|---|---|
| 1 | Gittins M, Carder M, Seed MJ, et al. Improving trends estimates for specific work-related ill-health conditions when excess zeros are present in a voluntary health reporting scheme | 2023 | 80 | 5 | 280-286 | 10.1136/oemed-2022-108627 | VERIFIED | clear | Methods 与 Discussion：THOR 自愿报告、过量零值与加权负二项趋势估计，支撑将原始计数与模型趋势分开报告 |
| 2 | Fishwick D, Carder M, Iskandar IYK, et al. Occupational inhalational accidents: analysis of cases from the UK SWORD reporting scheme from 1999 to 2018 | 2022 | 79 | 9 | 628-630 | 10.1136/oemed-2021-107947 | VERIFIED | clear | Introduction 与 Discussion：SWORD 吸入事故 1999–2018 年病例分析与报告调整率，属既有 SWORD 疾病专题研究 |
| 3 | Fishwick D, Carder M, Iskandar IYK, et al. Irritant asthma and work: cases from the UK SWORD reporting scheme from 1999 to 2018 | 2023 | 80 | 10 | 553-557 | 10.1136/oemed-2023-108884 | VERIFIED | clear | Introduction 与 Discussion：SWORD 刺激性哮喘 1999–2018 年病例分析，支撑 SWORD 哮喘序列与报告行为背景 |
| 4 | Iskandar IYK, Gawkrodger DJ, Byrne L, et al. Trends in work-related respiratory diseases attributed to nickel, chromium and cobalt in the UK: descriptive findings from The Health and Occupation Research (THOR) network 1996–2019 | 2024 | 81 | 4 | 220-224 | 10.1136/oemed-2023-109066 | VERIFIED（题名已按全称更正） | clear | Introduction：THOR 与 SWORD 趋势分析先例，使用 ONS 就业数据计算报告调整率 |
| 5 | Tomic D, Hoy RF, Sin J, et al. Autoimmune diseases, autoantibody status and silicosis in a cohort of 1238 workers from the artificial stone benchtop industry | 2024 | 81 | 8 | 388-394 | 10.1136/oemed-2024-109526 | VERIFIED | clear | Discussion：工程石材台面行业 1,238 名工人队列与硅肺国际背景 |
| 6 | Hoy RF, Dimitriadis C, Abramson MJ, et al. Prevalence and risk factors for silicosis among a large cohort of stone benchtop industry workers | 2023 | 80 | 8 | 439-446 | 10.1136/oemed-2023-108892 | VERIFIED | clear | Introduction 与 Discussion：石材台面工人硅肺患病率与工程石材危害的国际证据 |
| 7 | Kromhout H, van Tongeren M, Cherrie JW. Should engineered stone products be banned? | 2024 | 81 | 7 | 329-330 | 10.1136/oemed-2024-109708 | VERIFIED | clear | Discussion：工程石材禁令争论与政策讨论 |
| 8 | Hoy RF, Glass DC, Van Tongeren M, et al. Engineered stone silicosis: prohibition needed after the failure of control | 2026 | 在线先发 | 无 | oemed-2026-111388 | 10.1136/oemed-2026-111388 | VERIFIED | clear | Discussion：工程石材硅肺控制失败与禁令主张，2026 年最新 OEM 观点 |
| 9 | Wiggans RE, Sumner J, Robinson EW, et al. Atopy, asthma symptoms and eosinophilic airway inflammation in British woodworkers | 2025 | 82 | 11 | 527-533 | 10.1136/oemed-2025-110183 | VERIFIED | clear | Discussion：英国木工哮喘症状与呼吸监测补充背景 |
| 10 | Gittins M, Iheozor-Ejiofor Z, Carder M, et al. Early investigation of post COVID trends in work-related ill-health from the UK's reporting schemes | 2025 | 82 | Suppl 2 | A109 | 10.1136/oemed-2025-epicohabstracts.267 | VERIFIED | clear | Discussion：疫情后 THOR 趋势会议摘要，正文明确标注为会议摘要，仅作二手对照 |
| 11 | Fishwick D, De Matteis S, van Tongeren M, et al. Using social media to highlight inhaled occupational exposures as a cause of lung disease | 2026 | 83 | 4 | 217-222 | 10.1136/oemed-2025-110401 | VERIFIED | clear | Discussion：职业吸入暴露传播与监测可见度，可选背景 |
| 12 | McNamee R, Carder M, Chen Y, Agius R. Measurement of trends in incidence of work-related skin and respiratory diseases, UK 1996–2005 | 2008 | 65 | 12 | 808-814 | 10.1136/oem.2007.036731 | VERIFIED | clear | Introduction 与 Discussion：OEM 早期 THOR 趋势方法论文，报告行为与非应答影响趋势估计 |

## 三、核验工具原始结论

- `reference_verify`（12 条）：11 条 VERIFIED，1 条 CHECK，0 条 not found。CHECK 为第 4 条，输入用了题名简称，记录全称为 “Trends in work-related respiratory diseases attributed to nickel, chromium and cobalt in the UK: descriptive findings from The Health and Occupation Research (THOR) network 1996–2019”，已按全称更正并保留 DOI 10.1136/oemed-2023-109066。
- `retraction_check`（逐条 12 次）：12/12 clear。工具提示 clear 仅表示 Crossref 未登记更新通知，不等同于论文有效性的证明。
- `paper_get`（6 条核心文献）：6/6 命中 OEM，返回题名、作者、卷期页、PMID 与摘要全文，摘要用于确认正文引用角色与主题相关性。
- 计数：入选 12 条，其中 2022–2026 年 11 条，2008 年 1 条。核心必引 8 条，远超“至少 3 条”硬性要求。

## 四、正文引用安排

- 正文采用温哥华编号制（BMJ 通用格式，方括号编号，前 3 位作者后加 et al，附 DOI 或 PMID），本刊自引随全部参考文献按首次引用顺序统一编号，不单独重排。
- 核心 8 条在正文承担明确论点：THOR 趋势方法与过量零值（第 1 条），SWORD 既有疾病专题（第 2 条与第 3 条），THOR 趋势与报告调整率先例（第 4 条），工程石材硅肺国际证据（第 5 条与第 6 条），工程石材禁令政策讨论（第 7 条与第 8 条）。历史方法锚点第 12 条在 Introduction 说明 THOR 趋势估计受报告行为影响。
- 补充 4 条（第 9 至第 12 条）只在对应背景句引用，不承担核心论证。第 10 条为会议摘要，正文与参考文献标注 `conference abstract`，不作为同行评议全文证据。
- 任何新增或替换文献须重跑 `reference_verify` 与 `retraction_check` 并更新 `本刊自引核验.json`。
- 核验时间：2026-12-27。
