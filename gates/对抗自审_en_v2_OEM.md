# 门 B 对抗自审记录 · 阶段3-B-THOR职业病监测审计（v2 复评，OEM）

> 日期：2026-12-27 ｜ 稿件：`Manuscript_en_v2_OEM.md`（定稿：主文 3,141 词，Key messages 150 词，图注 140 词，合计 3,431 词，含节标题约 3,499 词，摘要 246 词，2 表 3 图 1200 dpi，33 条文献，12 条 OEM 自引）
> 复评三家不同厂商：DeepSeek（复审，v1 原审）、智谱（复核，v1 原审）、ByteDance Seed（新厂商，首次参与）
> 提示词与原始回复：`_src/round021_thor/stage3/gateB_en_v2_prompt_*.txt` 与 `gateB_en_v2_{deepseek,zhipu,seed}_raw.json`

## 一、三家复评结果

| 厂商 | 模型 | 角色 | 耗时 | 总体建议 | P0_REMAINS | P0/P1/P2 |
|---|---|---|---:|---|---|---|
| DeepSeek | deepseek-v4-pro | 对抗复审 | 197.4 s | Major revision | no | P0 0，P1 5，P2 5 |
| 智谱 | glm-4-flash | 复核审校 | 18.0 s | Accept | no | P0 0，P1 1，P2 1 |
| ByteDance（经 SiliconFlow） | Seed-OSS-36B-Instruct | 新厂商独立审稿 | 40.7 s | Accept | no | P0 0，P1 0，P2 1 |

四问摘要：
- DeepSeek：Q1 可复现的 2026-11-19 THOR 表数据质量审计，Q2 仅略优于直接读表，但 Appendix Table A8 给出显式对照，增量在 40 项对账、类别分解、编码规则标记、双口径与表内差异，主要是数据质量清单而非新流行病学发现，Q3 基本不过度，主要指 18 个「suppressed」表述过强，Q4 borderline。
- 智谱：Q1 综合审计并突出不一致与限制，Q2 显著优于最笨基准，Table 1 与 A8 给出直接对照，贡献实质，Q3 不过度，Q4 clear fit，Accept。
- Seed（新厂商）：Q1 量化 2019–2025 SWORD/EPIDERM 计数并识别工程石材、编码修订、抑制与外部模型差距，Q2 超过最笨基准，A8 提供直接对照，贡献实质，Q3 不过度，双口径与模型差距措辞审慎，Q4 clear fit，Accept，仅 P2 建议把 STROBE N/A 写得更完整。

## 二、v1 关键问题的解决核验

| v1 问题 | 来源 | v2 处理 | 复评核验 |
|---|---|---|---|
| 600 dpi 低于 line art 1200 dpi（P0） | Kimi | 三图 1200 dpi 重出，verify_figures 9/9 通过 | 智谱、Seed 确认格式合规，DeepSeek 无异议 |
| 词数可能超过 3,500（P0） | Kimi | 主文 3,141，含 Key messages 与图注 3,431，含节标题约 3,499 词，并在字数行写明 | Seed 确认 3,495（初版）<3,500，智谱要求字数行更清晰，已在定稿改为三种口径并列 |
| 缺基准对照（P1） | DeepSeek | 新增 Appendix Table A8 与 Discussion 基准段 | DeepSeek 与 Seed 均认可 A8，DeepSeek 建议把「naive」改为「direct reading…without reconciliation」，已采纳 |
| 哮喘模型 vs 全 SWORD 原始口径不对等（P1） | DeepSeek | 改为 raw asthma-specific −8.839%（gap −5.59 pp），全 SWORD −10.921% 标为非主对照 | DeepSeek 复核通过，Appendix A6 同步更新 |
| 因果化措辞（P1） | DeepSeek | 删除「Reporting behaviour, not disease incidence, generates these gaps」，改为汇总结论无法区分报告行为与发生 | DeepSeek 认可已移除 |
| Gittins 尺度与可比性（P1） | DeepSeek | 标 modelled annual trends 且不可与短窗斜率直接比较 | 已改 |
| 稳健性 2019–2020 未在附表（P1） | DeepSeek | 限制为 2019–2025 方向，2019–2020 只写 R2–R4 实测值 | 已改，v2 DeepSeek 指出 R4 2020–2025 未在 A6，已在定稿 A6 增加 −6.46%/−15.48% 行 |
| PEROSH 非同行评议年龄趋势（P1） | DeepSeek | 从 Results 与 Discussion 删除，PEROSH 标注 non-peer-reviewed conference slides, contextual only | 已改 |
| 泊松置信带（P1） | Kimi | 改称 95% Poisson bands，描述性说明，摘要同步 | 智谱、Seed 无异议，DeepSeek P2 指摘要与正文术语不统一，定稿摘要已改「95% Poisson-approximation bands」 |
| OLS p 值（P1） | Kimi | 全部删除 | 已改 |
| 方向性语言（P1） | Kimi | 改为 counts increased/decreased | 已改 |
| STROBE 不适用子项（P1） | Kimi | Methods 写明 6b、14c、16c 标 N/A | Seed 确认，仅 P2 建议措辞更完整 |
| 工程石材差异机制（P1） | Kimi | 写入可能来源（data-freeze timing 或 provisional case inclusion），HSE 未发布对账 | 已改 |
| THORS06 −22 报告行动（P1） | Kimi | 写明 HSE 未发布对账 | 已改 |
| ±1.5 阈值与抑制（P1） | Kimi | 写明 ±1.5 是舍入一致性检验，更大缺口 consistent with suppression，DeepSeek v2 指仍称「suppressed」过强，定稿改为「consistent with suppression, not directly identifiable」 | 已改 |
| PEROSH 引用 [2,30]（P2） | DeepSeek | 改为 [2,29] | 已改 |
| 2025 临时值标注（P2） | DeepSeek | Methods 全局 + 摘要 provisional | 已改 |
| PEROSH 缺文献（P2） | 智谱 v1 与 v2 重复提出 | 审稿误读：参考文献 29 即 PEROSH，正文 [29] 实质引用 | 驳回，不改稿 |
| GitHub 非持久存档（P2） | Kimi | 记为 A 车道可选 Zenodo/Figshare DOI 事项 | 不阻塞 |
| Key messages 过长（P2） | Kimi | 压至 150 词 | 已改 |
| 英文附录中文路径（P1） | DeepSeek v2 | 改为 stage 2 analysis archive (public repository, data/) | 已改 |
| 参考文献核验（P1） | DeepSeek v2 | 25 条 DOI Crossref 与 cite_batch 25/25 ok，12 条 OEM 自引 retraction_check clear，8 条官方来源单列 URL 与缓存哈希 | 已核，无需删改 |
| 社媒引用孤立（P2） | DeepSeek v2 | 改为 surveillance caveats 沟通建议的一部分 | 已改 |
| 节标题计入词数（P2） | DeepSeek v2 | 字数行并列三口径，含节标题约 3,499 词 | 已改 |

## 三、分歧与最终裁决

- 对 OEM 适配度：DeepSeek 持 borderline，智谱与 Seed 持 clear fit / Accept。裁决：按 OEM 实际刊发 THOR 方法与监测论文的先例，本稿为 Original research 可投，但接受率 13% 与贡献偏薄的争议如实写入 `投稿前检查记录_OEM.md` 第 6 节，A 车道可保留备选刊 Safety and Health at Work。
- P0：v1 阶段 Kimi 报 2 项 P0，v2 复评三家（含新厂商 Seed）均 P0_REMAINS: no、P0 none。P1 全部回应并改毕，或在 v2 复评后被定稿采纳（DeepSeek v2 的 5 项 P1 中 1 项 suppression 表述、1 项 R4 附表行、1 项 benchmark 措辞、1 项附录路径、1 项引用核验已全部落实，Zhipu 的 1 项字数行歧义已改为三口径并列）。
- 门 B 结论：P0 清零，P1 改毕，记录完整。v2 定稿不再改结构，只做了上述文字级修订并重建 Gate A 证明与数字对账。
