# 门 B 对抗自审记录 · 阶段3-B-THOR职业病监测审计（v1，OEM）

> 日期：2026-12-27 ｜ 稿件：`Manuscript_en_v1_OEM.md`（v1，3,409 词正文，245 词摘要，182 词 Key messages，33 条文献，2 表 3 图 600 dpi）
> 目标刊：Occupational and Environmental Medicine（OEM）｜ 三家不同厂商独立作答，未互相引用或合并
> 提示词与原始回复：`_src/round021_thor/stage3/gateB_en_v1_prompt_*.txt` 与 `gateB_en_v1_{deepseek,zhipu,kimi}_raw.json`

## 一、三家厂商与角色

| 厂商 | 模型 | 角色 | 耗时 | 总体建议 | P0_REMAINS |
|---|---|---|---:|---|---|
| DeepSeek | deepseek-v4-pro | 对抗审稿（找漏洞、质疑贡献与口径） | 176.9 s | Reject | no |
| 智谱 | glm-4-flash | 复核审稿（核对数字、对账与引用） | 13.1 s | Accept | no |
| Moonshot（经 SiliconFlow） | Pro/moonshotai/Kimi-K2.6 | 第三厂商独立对抗审稿 | 420.2 s | Major revision | **yes** |

## 二、四问回答摘要

### DeepSeek（对抗）
- Q1 贡献：对 2026-11-19 UK HSE THOR 公开表（SWORD 与 EPIDERM）2019–2025 描述性测量审计，量化计数下降并记录编码修订、工程石材双口径与 THORS06 −22 等不一致，不估计发生率或因果。
- Q2 基准：仅略优于最笨基准；Table 1 多为公开计数转抄，审计内容在 Table 2 与 Appendix A4–A7，缺少「官方说法 vs 朴素读表 vs 审计结果」并列对照，更接近数据质量清单。
- Q3 结论强度：有超出之处，点名「Reporting behaviour, not disease incidence, generates these gaps」等三处。
- Q4 目标刊：当前形式 borderline to not fit，建议数据 note 或 short report。

### 智谱（复核）
- Q1 贡献：THOR 呼吸与皮肤监测表的综合测量审计，突出数据不一致。
- Q2 基准：比官方报告与 Gittins 摘要更系统，主表未直接对照但分析更细，贡献实质。
- Q3 结论强度：未超出证据。
- Q4 目标刊：Accept，scope、研究类型、数据类型、方法与地域均合适。

### Kimi K2.6（第三厂商）
- Q1 贡献：可复现的 2026-11-19 THOR 汇总表测量审计，量化疫情后计数背离、内部不一致与编码断点，建议并列报告原始计数与模型趋势。
- Q2 基准：Appendix A7 的 40 项对账与类别分解有增量，但 Table 1 仍是公开计数；对 OEM 13% 接受率而言原创研究贡献偏薄。
- Q3 结论强度：有超出；点名词汇「recovered / fell further」以及泊松置信带、OLS p 值暗示过强精度。
- Q4 目标刊：borderline；可能更适合 Short Report 或 Letter。

## 三、问题清单与逐条裁决

| 编号 | 来源 | 级别 | 问题 | 裁决与处理 |
|---|---|---|---|---|
| 1 | Kimi | P0 | 图件 600 dpi 低于 line art 1200 dpi 要求 | 采纳。三图按 1200 dpi 重出 PNG 与 TIFF，verify_figures 9/9 通过。 |
| 2 | Kimi | P0 | 正文词数若把 Key messages 与图注计入可能超 3,500 | 采纳最严口径。正文 3,205 词，Key messages 150 词，图注 140 词，合计 3,495 词，并在字数行写明。 |
| 3 | DeepSeek | P1 | 缺基准对照，贡献偏薄 | 采纳。新增 Appendix Table A8「朴素读表 vs 审计结果」与 Discussion 基准段。 |
| 4 | DeepSeek | P1 | 哮喘模型 −3.25% 与全 SWORD 原始 −10.921% 口径不对等 | 采纳。改用 raw asthma-specific 2010–2025 趋势 −8.839%（−12.981 至 −4.500），gap −5.59 pp；全 SWORD 值标为非主对照。 |
| 5 | DeepSeek | P1 | 因果化措辞 | 采纳。改为「aggregate tables cannot distinguish reporting behaviour from occurrence」，删除「Reporting behaviour, not disease incidence, generates these gaps」。 |
| 6 | DeepSeek | P1 | Gittins 摘要后疫情趋势未说明尺度和可比性 | 采纳。标注 modelled annual trends，并写明与原始短窗斜率不可直接比较。 |
| 7 | DeepSeek | P1 | 称十项稳健性都保持 2019–2020 下降但附表只列 2019–2025 与 2020–2025 | 采纳。限制为「十项均保持 2019–2025 方向」，2019–2020 下降只写 R2–R4 实测值。 |
| 8 | DeepSeek | P1 | 用非同行评议 PEROSH 幻灯中的平均年龄作为实质证据 | 采纳。年龄趋势从 Results 与 Discussion 删除，PEROSH 明确标注 non-peer-reviewed conference slides, contextual only。 |
| 9 | Kimi | P1 | 泊松置信带暗示精确度 | 采纳。全文改称 95% Poisson bands，说明仅用于重复计数抽样的描述性近似，未校正报告行为或过度离散；摘要与表注同步改写。 |
| 10 | Kimi | P1 | 未校正 OLS p 值暗示推断 | 采纳。删除正文全部 p 值，只保留描述性年变化。 |
| 11 | Kimi | P1 | recovered / fell further 方向性语言 | 采纳。改为中性 counts increased / decreased，摘要、Key messages、Discussion、Conclusions 同步。 |
| 12 | Kimi | P1 | 未说明 STROBE 对汇总表审计部分子项不适用 | 采纳。Methods 写明明细项 6b、14c、16c 标 N/A；STROBE v2 保持 31/31 适用子项 100%。 |
| 13 | Kimi | P1 | 工程石材 20 对 19 无机制说明 | 采纳。加入可能来源（数据冻结时点或临时性病例纳入），并写明 HSE 未发布对账。 |
| 14 | Kimi | P1 | THORS06 −22 无报告行动 | 采纳。写明已标记为未解表内不一致、HSE 未发布对账。 |
| 15 | Kimi | P1 | ±1.5 阈值混淆舍入与抑制 | 采纳。Methods 说明 ±1.5 只检验舍入一致性，更大缺口提示受抑制单元格，不重建抑制值。 |
| 16 | 智谱 | P1 | 工程石材双口径造成混淆 | 部分采纳。原稿已并列双值并说明不可判定；v2 在 Discussion 进一步强调两套计数必须同时报告。 |
| 17 | DeepSeek | P2 | 报告医生数引用 [2,30] 与 PEROSH 不对应 | 采纳。改为 [2,29]（经重编号后 PEROSH 为 29）。 |
| 18 | DeepSeek | P2 | 2025 临时值未处处标注 | 采纳。Methods 全局写 All 2025 counts are provisional，摘要标 (2025, provisional)，表注保留。 |
| 19 | DeepSeek | P2 | 600 dpi 不满足 line art 要求 | 与第 1 项合并处理。 |
| 20 | 智谱 | P2 | 称 PEROSH 缺参考文献 | 驳回（审稿人误读）。v1 参考文献 29 即 PEROSH，正文已引。 |
| 21 | Kimi | P2 | GitHub 非持久存档 | 记为 A 车道投稿前可选事项（可另存 Zenodo/Figshare DOI），不阻塞投稿。 |
| 22 | Kimi | P2 | Key messages 过长 | 采纳。拆为每标题 2–3 句，降至 150 词。 |

## 四、分歧裁决与结论

- DeepSeek 与 Kimi 认为贡献偏薄、对 OEM 风险高，智谱认为可接受。裁决：不改研究定位（测量审计为本车道阶段 1/2 已锁定设计），但按 DeepSeek 与 Kimi 意见补足基准对照（A8）、校正哮喘对照口径、压缩词数并中性化结论；目标刊风险如实写入 `投稿前检查记录_OEM.md` 与 `移交A车道投稿清单.md`，A 车道可据备选刊规则决定是否改投。
- P0：DeepSeek no、智谱 no、Kimi yes（2 项）。两项均已按最严口径修订并重出图件，v2 交三家复评（DeepSeek 复审、智谱复核、新厂商 ByteDance Seed），见 `对抗自审_en_v2_OEM.md`。
- v1 不投、不锁、不记账。
