# 门 B 对抗自审复评记录（退稿处理车道 R-02 · 改投 Public Health Reports · 英文升级稿 v3.1 复评）

- 日期：2026-12-29
- 审稿对象：`Manuscript_en_v3.1_PHR.md`（252 行，36,886 字符，37,522 字节，SHA-256 `774994050c44f28fe6bdff5fed32e4cd25bbc9c555b3fddbcc531207c7fed4cc`），Public Health Reports（SAGE，ISSN 0033-3549）Public health methodology 类型投稿主稿 v3.1。
- 依据：`00_运行手册.md` 第六节与第十节，`质量标准.md` 第七、八、九、十三节（门 B 不少于 3 家不同厂商独立作答，指定对抗角色与复核角色，分歧逐条裁决，修订稿复评至少 2 家且含至少 1 家原审未参与厂商，P0 清零，P1 尽量改完并写明理由）。
- 复评关系：v3.0 首轮门 B 由五家（DeepSeek、Moonshot Kimi-K2.6、Zhipu GLM-5.3、inclusionAI Ling-flash-2.0、Alibaba Qwen3.6-35B-A3B）独立作答，P0 清零并采信 P1-A 至 P1-G 与 P1-H 流程项（见 `对抗自审_en_v3.0_PHR_20261229.md`）。v3.1 已按 `v3.1修订记录_P1落实_20261229.md` 完成 P1-A 至 P1-G 与采信 P2 项。本轮为 v3.1 复评，三家不同厂商独立作答，含一家 v3.0 未参与厂商 ByteDance Seed-OSS-36B-Instruct。两轮合计 6 家不同厂商。

## 一、审查厂商与调用记录

| 厂商与模型 | 角色 | 与 v3.0 关系 | prompt tokens | completion tokens（含 reasoning） | max_tokens | 耗时（秒） | 回复字符 | 判定 | P0 |
|---|---|---|---:|---:|---:|---:|---:|---|---|
| DeepSeek deepseek-v4-pro | 主对抗复评 | v3.0 参与 | 13,318 | 23,372（21,925） | 32,000 | 206.7 | 6,617 | Minor revision | P0: none，No P0 remains |
| ByteDance Seed-OSS-36B-Instruct（经 SiliconFlow） | 新厂商独立对抗兼验证 | v3.0 未参与 | 15,737 | 4,807（2,893） | 16,000 | 113.8 | 7,403 | Accept | No P0 remains |
| Zhipu GLM-5.3（经 SiliconFlow） | 验证兼对抗复评 | v3.0 参与 | 13,673 | 27,203（24,159） | 32,000 | 251.2 | 10,558 | Minor revision | No P0 remains |

- 三家 prompt 在 49,650 至 49,975 字符之间（文件 50,035 至 50,360 字节），temperature 0.2，finish_reason 全部 stop，无空回复。
- 三家均独立回答四问、逐项核验 v3.1 修订项 A–G，无互相引用。DeepSeek 与 GLM-5.3 同时复算关键数字，Seed 为首次接触本稿的冷读。

## 二、四问回答要点（三家独立回答摘录）

### 问 1：贡献一句话是否被证据支持

- DeepSeek：贡献成立，是对完整公开发布包的可复现、带元数据的审计（分解、对账、外部行政对照、不确定性边界与可移植清单），不估计发生率或因果效应。
- Seed：贡献是 SWORD 与 EPIDERM 2019–2025 测量审计，含描述性不确定带、40 项表报对账、IIDB 外部验证与 12 项清单，由数字对账、蒙特卡洛与类别分解支撑。
- GLM-5.3：证据显示 2019–2020 断崖呈报告与评估中断特征、发布包存在未闭合内部不一致、12 项清单可系统化此类审计，全部可追溯到正文、表 1–2、图注或 A1–A13，独立复算吻合。

### 问 2：比最笨合理基准强多少，主表有无对照

三家一致认为明显强于直接读 HSE 表头数字或引用官方模型句。DeepSeek 指出主分析含原始计数对官方模型趋势、表合计对报告陈述、THOR 方向对 IIDB 优先评估对照。Seed 列出五项超出（双口径 20 对 19、类别贡献 43.3%、泊松带、IIDB 方向性基准、可复用清单）。GLM-5.3 复算并确认对官方模型差距 5.59 与 2.96 个百分点以及对 IIDB 代理用途的明确否定（r 从 −0.032 到 0.367）。

### 问 3：结论强度是否超证据，竞争性解释是否处理

三家一致认为 v3.1 克制、无超证据。DeepSeek 指出只余措辞与内部一致性问题，无因果或政策越界。Seed 逐项确认构成对发生率、报告对发病、IIDB 对照、描述性不确定带以及 1 例与 22 例小差异均未过度解释。GLM-5.3 确认因果相邻表述已加限定、封锁与停薪期暴露下降的竞争性解释已写明、优先评估混杂已承认。

### 问 4：PHR 是否送审与收稿要求

三家一致认为 scope 契合（disease surveillance、occupational disease and injury、public health methodology），硬项全部满足（正文 2,998 词、摘要 236 词、6 关键词、5 项表图、34 条 AMA 第 11 版文献含 4 条 PHR 本刊自引、STROBE）。审稿人可能要求：DeepSeek 要澄清皮肤年龄句与局限段报告人数矛盾，并说明美国适用性。Seed 要小样本抑制不确定性与 672 例下降的关联说明、[9,10] 支撑点与清单本地化指引。GLM-5.3 要修正 [31]/[32] 引文标签、公开仓库与 Data availability 一致、正文补 SWORD 2024 的 559 并给清单适用性一句。

## 三、v3.1 修订项 A–G 核验（三家逐项回答）

- **A 因果相邻措辞与竞争性解释**：三家均 VERIFIED。DeepSeek 引 Principal findings、Interpretation 与 Conclusions 三处原文，Seed 与 GLM-5.3 同。
- **B IIDB 识别与优先评估定义**：三家均 VERIFIED。GLM-5.3 引 Methods 与 Results 两句新句。Seed 确认 10 条序列名称与 A9 指针。
- **C 分母与单位口径**：三家均 VERIFIED。GLM-5.3 复算 542+2=544、10−2=8。DeepSeek 确认 42/542、99,547.99 非病例数与 268=267.67 三处。
- **D 摘要口径与清单适用边界**：三家均 VERIFIED。GLM-5.3 核对 1–3、4–6、8 与 12、7 与 9–11 覆盖全部 12 项。DeepSeek 确认摘要与 Practice Implications 两处边界语。
- **E 泊松近似理由**：三家均 VERIFIED，均引 Methods 原句，GLM-5.3 并确认与 Table 1 表注、Limitations 一致。
- **F 类别贡献余项澄清**：三家均 VERIFIED。GLM-5.3 复算 21/672=3.12% 与 3.12−1.94≈1.19%。
- **G 表 2 分类与 THORR06 偏差标注**：三家均 VERIFIED。GLM-5.3 核对 11 行与 A7 对应与 1999–2001 至 2023–2025 九个时期。
- **是否引入新不一致**：三家一致回答无（词数 2,998/236、摘要数字、参考文献编号、表注映射、百分比均一致）。GLM-5.3 明确 [31]/[32] 标注问题为 v3.0 已存在，非 v3.1 引入。

## 四、问题清单与逐条裁决

### P0

三家全部判定无 P0（DeepSeek 写 P0: none 与 No P0 remains，Seed 写 No P0 remains，GLM-5.3 写 No P0 remains）。**门 B v3.1 复评 P0 清零成立，三家不同厂商（含 1 家 v3.0 未参与厂商）一致确认。** v3.0 采信的 P1-A 至 P1-G 共 7 组修改项经三家逐项核验全部 VERIFIED，关闭。

### 采信并在 v3.2 小修订中处理的 P1（3 项文本修改与 1 项流程项）

- **P1-I 局限段与结果段报告人数口径矛盾**（DeepSeek P1-1）：L115 Limitations 写 "no case-level microdata, annual reporter counts, catchment denominators or age-standardised rates were available"，L99 Results 写 "Reporter numbers were 339 for SWORD and 100 for EPIDERM in 2024, against about 471 and 193 in 2015 [32,8]"，Appendix A7 锚点确认 2024 年 339/100 与 1999–2014 均值约 471/193 可用（定义不同、未作分母）。裁决采信。v3.2 把 "annual reporter counts" 改为 "complete annual reporter series"（可核验、与结果不矛盾）。
- **P1-J Methods 数据来源句误标 [32] 为会议摘要并漏列 [31]**（GLM-5.3 P1-1，DeepSeek P2-3 佐证）：L45 写 "and a 2025 conference abstract [32]"，但文献 32 为 PEROSH 2025 会议报告（[conference presentation]），2025 会议摘要为文献 31（Gittins EPICOH，Occup Environ Med 2025;82(Suppl 2):A109），Results 已分别用 [31] 与 [32,8]。裁决采信。v3.2 改为同时列明 2025 会议摘要 [31] 与会议报告 [32]，并在词数预算内压缩。
- **P1-K 皮肤科 35 岁以下年龄句表述易读成自相矛盾**（DeepSeek P1-2，GLM-5.3 P2-6）：L79 写 "the skin report's 30% (women) and 25% (men) under 35 match only the 25–34 band (THORS02; ages 16–34: 55% and 38%)"，Appendix A7 两条锚点确认报告 30% 与 25% 等于 25–34 段、THORS02 16–34 合计为 55% 与 38%。裁决采信为表述澄清项。v3.2 改写为 "the skin report's under-35 figures (30% women, 25% men) equal the 25–34 band, not the 16–34 band (THORS02: 55% and 38%)"，词数不变。
- **P1-L 公开仓库 v3.1/v3.2 材料同步与 Data availability 一致**（GLM-5.3 P1-2，DeepSeek P2-1，P1-H 续）：属投稿前流程项，v3.2 定稿后同步公开仓库并匿名回读，确认 Data availability 的现在时声明成立。裁决采信，作为投稿前必做步骤，不是稿件文本缺陷。

### 经核对为误读或不单列缺陷的项

- **Seed P1 小细胞抑制不确定性未与 672 例下降明确关联**：L79 已写明 18 个缺口对应 131.52 至 152.52 年例、占 99,547.99 全国年均值和的 0.13% 至 0.15%（并注明不是病例数），且 2020 年之后仅 4 格。量级不足以改变 672 例的 2019–2025 降幅，正文已按规模限定。裁决不单列 P1，降为 P2，可在 v3.2 词数允许时补半句或保持现状。
- **GLM-5.3 指出核查清单中的 302 未在稿件出现**：经核对，"302 vs 162" 系本轮 prompt 核查示例里的笔误（沿自 v3.0 prompt），稿件各处与 Table 2 均为 164 对 162（+2），冻结证据一致（`check_gateB_v3_1_claims_result.json` 断言确认 302 不在稿件）。属 prompt 笔误，不是稿件缺陷。
- **Seed P2 三项**（[9,10] 支撑点写明、STROBE 3 项 N/A 解释、清单非英国适配指引）：可选，不阻断投稿。v3.2 可在词数预算内择机补一句或不补，理由写明。

### P2 采信与候选处理

低代价、词数中性或省词的项在 v3.2 尽量处理：
- L71 SWORD 年度序列漏 2024 年 559（GLM-5.3 P2-1）补入 "559 in 2024"（+2 词，需同步压缩他处保持 ≤3,000 词）。
- L111 引文顺序 [23,25,30,28] 改 [23,25,28,30]（词数不变，DeepSeek P2-3 与 GLM-5.3 P2-2）。
- L129 "The checks take minutes" 时间声明无实测依据（GLM-5.3 P2-7），删除可省 3 词。
- "not proved changes in measurement" 改 "not proven measurement changes"（DeepSeek P2-3，词数不变）。
- top-five 判断锚点（GLM-5.3 P2-3）与 EPIDERM 残差对称分解（P2-5）视词数预算决定，不强行加词。
- 暂不采纳：GLM-5.3 P2-8 提出 2 词余量风险，v3.2 修订将逐句核对词数并保留余量，不新增段落。美国适用性一句（DeepSeek 问 4 与 GLM-5.3 问 4）同属可选，若加须等量减词。

## 五、结论与下一步

- **门 B v3.1 复评结论：P0 清零成立（3 家不同厂商全部无 P0，含 1 家 v3.0 未参与厂商 ByteDance Seed-OSS-36B-Instruct），v3.0 首轮 P1-A 至 P1-G 共 7 组修改项 3/3 VERIFIED，未引入新不一致。三家判定为 Minor revision、Accept、Minor revision。v3.1 稿尚不投稿。**
- v3.2 小修订只需做 3 项文本 P1（P1-I 局限段报告人数口径、P1-J [31]/[32] 数据来源句、P1-K 皮肤年龄句）与低代价 P2（补 SWORD 2024 的 559、引文顺序、删 "take minutes" 时间声明、用词修正），词数中性并保持正文 ≤3,000 词、摘要 ≤250 词。修订后重跑数字对账、STROBE、Additional file 1、门 C、writing-gate、paper_quality_gate 与门 A 校样重建目检。
- 随后同步公开仓库 v3.1/v3.2 材料并匿名回读（P1-L），重建投稿包与终检，按 PHR 投稿流程提交，拿稿号立即上锁、记投稿台账、追加 PROGRESS 并同步看板 T-0086。
- 本轮未改稿件正文与原始数据、未改投稿包、公开仓库、投稿锁与投稿台账，未改 A 车道，未投稿未上锁。任务池 R-02 保持未完成。

## 六、文件与哈希

| 文件 | 说明 | SHA-256 |
|---|---|---|
| `Manuscript_en_v3.1_PHR.md` | 复评源稿，37,522 字节 | `774994050c44f28fe6bdff5fed32e4cd25bbc9c555b3fddbcc531207c7fed4cc` |
| `gateB_phr_v3_1_prompt_deepseek.txt` | DeepSeek prompt，50,120 字节 | `63641b88da283f6bf93640a2c4154946d5ab51387930ac39e98bd7d130d3fbc1` |
| `gateB_phr_v3_1_prompt_seed.txt` | Seed prompt，50,360 字节 | `0228a6539dfe7e26c3333404760a58eff41eb4928493d5c8546831385f9e7f45` |
| `gateB_phr_v3_1_prompt_glmsf.txt` | GLM-5.3 prompt，50,035 字节 | `b21a37a2fdc138f155e21c4da7752c2cd9166636a2651b60dd4a91bbb11d0ed9` |
| `gateB_phr_v3_1_deepseek_text.txt` | DeepSeek 回复，6,617 字符 | `b171ea28f6956ce331342a9ec259e3237919998991caa295e8b3f19a00e90b32` |
| `gateB_phr_v3_1_seed_text.txt` | Seed 回复，7,403 字符 | `709a86c72581248a623fadc083d80e51f2d79933e9c5c9511d8fee15d6dd09d2` |
| `gateB_phr_v3_1_glmsf_text.txt` | GLM-5.3 回复，10,558 字符 | `b605e1f156b33154def130733a75632c3351a63968a0adadb167595bf66ca93d` |
| `gateB_phr_v3_1_meta.json` | 三家调用元数据、token 用量与文件哈希 | 见文件本体 |

记录构建与核验：`_src/round021_thor/phr_upgrade/build_gateB_phr_v3_1_prompt.py`，`run_gateB_phr_v3_1_all.py`，`collect_gateB_phr_v3_1_meta.py`，`check_gateB_v3_1_claims.py`（15 项裁决断言全部通过，结果 `PHR改投_20261229/check_gateB_v3_1_claims_result.json`）。
