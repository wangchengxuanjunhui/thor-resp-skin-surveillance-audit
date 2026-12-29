# 门 B 对抗自审复评记录（退稿处理车道 R-02 · 改投 Public Health Reports · 英文升级稿 v3.2 确认复评）

- 日期：2026-12-29
- 审稿对象：`Manuscript_en_v3.2_PHR.md`（251 行，36,905 字符，37,541 字节，SHA-256 `a02228efb5832bdc0f8ffe1aac617407d168885d7c15c1c82895eb50f62c75c3`），Public Health Reports（SAGE，ISSN 0033-3549）Public health methodology 类型投稿主稿 v3.2。
- 依据：`00_运行手册.md` 第六节与第十节，`质量标准.md` 第七、八、九、十三节。修订稿复评至少 2 家不同厂商，其中至少 1 家为上一轮未参与厂商，确认 P0 清零。
- 复评关系：v3.0 首轮门 B 五家（DeepSeek、Moonshot Kimi-K2.6、Zhipu GLM-5.3、inclusionAI Ling-flash-2.0、Alibaba Qwen3.6-35B-A3B），v3.1 复评三家（DeepSeek、ByteDance Seed-OSS-36B-Instruct、Zhipu GLM-5.3）。v3.2 为 P1-I 至 P1-K 与低代价 P2 小修订后的确认复评，两家独立作答，其中 Alibaba Qwen3.6-35B-A3B 未参与 v3.1 轮，满足至少 1 家新厂商要求。各轮合计覆盖 6 家不同厂商。

## 一、审查厂商与调用记录

| 厂商与模型 | 角色 | 与 v3.1 轮关系 | prompt tokens | completion tokens（含 reasoning） | max_tokens | 耗时（秒） | 回复字符 | 判定 | P0 |
|---|---|---|---:|---:|---:|---:|---:|---|---|
| DeepSeek deepseek-v4-pro | 主对抗确认复评 | v3.1 参与 | 13,023 | 19,279（17,807） | 32,000 | 189.8 | 5,459 | Minor revision | No P0 remains |
| Alibaba Qwen3.6-35B-A3B（经 SiliconFlow） | 新厂商独立对抗兼验证 | v3.1 未参与 | 15,482 | 5,964（4,572） | 16,000 | 76.9 | 5,941 | Minor revision | No P0 remains |

- 两家 prompt 分别为 47,878 与 48,085 字符（文件 48,263 与 48,470 字节），temperature 0.2，finish_reason 均为 stop，均返回实质意见。
- 两家均独立回答四问，逐项核验 v3.2 变更 I、J、K 与 P2 项，并抽检 v3.1 的 A 至 G 项，未互相引用。

## 二、四问回答要点（两家独立回答摘录）

### 问 1：贡献一句话是否被证据支持

- DeepSeek：稿件用真实发布包显示 2019 至 2025 年 THOR SWORD 与 EPIDERM 表中的多项测量特征，包括 2019 至 2020 断崖、2026 年 11 月非恶性胸膜疾病编码修订、2019 年致因归属规则断点、物质行合计差 22 例、工程石材双口径、抑制格与描述性泊松及蒙特卡洛区间，并可操作化为 12 项核对清单，证据由 40 项对账、类别分解、IIDB 对照与不确定性边界支撑。
- Qwen3.6：稿件给出透明可复现的测量审计方法，量化计数噪声，记录表与报告的内部不一致，并提供可复用的 12 项职业监测透明度清单，证据充分。

### 问 2：比最笨合理基准强多少，主分析有无对照

- DeepSeek：明显强于直接读 HSE 表头或把 IIDB 当代理。稿件增加六对产品比较、40 项对账、十项稳健性检验、类别贡献与留一检验、IIDB 方向与特异性对照，以及原始计数对官方模型趋势的差距对比（哮喘 5.59 个百分点、皮炎 2.96 个百分点）。
- Qwen3.6：明显强于引用表头或把 IIDB 当发生率代理。稿件分解 2019 至 2020 断崖，量化类别贡献并做留一稳健性，限定物质行差 22 例的边界，提供原始表不具备的结构化不确定性预算。

### 问 3：结论强度是否超证据，竞争性解释是否处理

- DeepSeek：未超证据。稿件反复声明不估计发生率或因果效应，将 2019 至 2020 变化称为测量断点，写明减少暴露是不可分离的竞争性解释，并把泊松与蒙特卡洛区间限定为描述性。1 例工程石材差、22 例物质行差与 18 个抑制格均做边界处理。唯一提及的是摘要中优先病种下降 7.51% 对非优先病种下降 67.26% 未重复主文关于优先评估与病种类型、潜伏期和申领路径混杂的限定，但主文处理充分。
- Qwen3.6：结论边界紧。稿件把主张限定为报告与产出中断而非发生率，明确泊松带只描述计数噪声，把 IIDB 对照定位为方向与特异性基准，竞争性解释已承认且未混淆。

### 问 4：PHR 是否送审与收稿要求

- DeepSeek：符合 Public health methodology 与 PHR 疾病监测、职业病范围。硬项均满足，摘要 236 词、正文 2,996 词、2 表 3 图共 5 项、AMA 第 11 版文献、STROBE 已备。审稿人可能要求澄清 THORS06 分子分母单位、补 IIDB 直接来源链接，并把 2025 会议摘要标注为初步证据。
- Qwen3.6：符合 Public health methodology 范围，硬项全部满足，包括 2,996 词正文、236 词摘要、5 项表图、AMA 第 11 版与 STROBE 适用项 31/31。4 条 PHR 本刊自引（19 至 22）为实质引用，分别对应监测完整性、汇总与个体系统差异以及数据互操作。

## 三、v3.2 变更 I 至 K 与 P2 项核验（两家逐项回答）

- **I 局限段报告人数口径**：两家均 VERIFIED。Limitations 改为 “complete annual reporter series”，与 Results 的 2024 年 339 与 100、2015 年约 471 与 193 报告人数不再矛盾。
- **J Methods 数据来源 [31] 与 [32]**：两家均 VERIFIED。Methods 同时列明 “a 2025 conference abstract [31] and conference presentation [32]”，文献 31 为 Gittins EPICOH 2025 会议摘要，文献 32 为 PEROSH 2025 会议报告，与 Results 的 [31] 与 [32,8] 用法一致。
- **K 皮肤 35 岁以下年龄句**：两家均 VERIFIED。改写为 “the skin report's under-35 figures (30% women, 25% men) equal the 25–34 band, not the 16–34 band (THORS02: 55% and 38%)”，与 Table 2 第 7 行及 Appendix A7 一致。
- **P2 项**：两家均 VERIFIED。SWORD 年度序列补入 2024 年 559，引文顺序改 [23,25,28,30]，删除 “The checks take minutes”，Conclusions 改 “not proven measurement changes”，两处不改数字的压缩使正文为 2,996 词。
- **A 至 G 抽检**：两家均确认 v3.1 的因果相邻限定、IIDB 10 条序列、42/542、99,547.99、243/268、4/10 与 6/8、摘要边界、泊松近似理由、1.19% 余项分解与 THORR06 舍入残差均保持完整。
- **是否引入新不一致**：两家均回答无。词数 2,996 与摘要 236、文献编号 1 至 34、表注映射与百分比均一致。两家均独立复算主要百分比、类别贡献、工程石材双口径、IIDB 变化、抑制边界与对账计数，未发现不能对上的数字。

## 四、问题清单与逐条裁决

### P0

两家全部判定无 P0。DeepSeek 写 P0 none 与 No P0 remains，Qwen3.6 写 No P0 remains。**门 B v3.2 确认复评 P0 清零成立，两家不同厂商一致确认，其中 1 家为 v3.1 轮未参与厂商 Alibaba Qwen3.6-35B-A3B。** v3.2 的 I、J、K 与 P2 项经两家逐项核验全部 VERIFIED，v3.1 的 A 至 G 保持，未引入新不一致。

### Qwen3.6 提出三项 P1 的裁决

- **Qwen P1.1 补充材料命名**：建议把 Supplementary material 段的 “Additional file 1” 改为 “Supplementary File 1: STROBE checklist and Appendix Tables A1–A13”。裁决：降为 P2，不在 v3.2 之后再开 v3.3。理由为 PHR 投稿指南与作者须知中未检索到对正文内补充材料称谓的硬性条文，现有 “Additional file 1” 与计划上传文件名一一对应且无歧义，PHR 投稿系统会按 Supplemental Material 归类上传件，生产阶段可按编辑要求统一。另改标签需改动主稿并重新触发数字对账、STROBE、门 C、writing-gate、门 A 校样与新一轮复评，收益与成本不匹配。
- **Qwen P1.2 泊松带范围说明**：建议补一句区间只量化计数不确定性，不应与总监测不确定性混淆。裁决：已由 v3.1 落实的 Methods 第 53 行覆盖，该句明确写 “these quantify counting noise only and are unadjusted for reporting behaviour; overdispersion would widen them, and they are descriptive, not used for inference [9,10]”，无需再补。Qwen 亦承认现有表述正确。
- **Qwen P1.3 IIDB 按 5 舍入对相关的衰减**：建议量化或明说相关是保守下界。裁决：Methods 与 Results 第 95 行已写 “Rounding to multiples of 5 introduces steps that attenuate these correlations, which are descriptive only”，已说明衰减方向与描述性定位。把离散舍入下的 Pearson r 直接称为数学下界并不普遍成立，量化需新增模拟且不影响主结论，列为 P2 可选，不在 v3.2 后再改稿。

### P2 项与处理

- **Qwen P2.1 摘要背景窗口**：摘要已写明 background 1998/1999–2018，主分析窗口为 2019–2025，Methods 第 45 行说明背景用于全序列与稳健性，不阻断投稿。
- **Qwen P2.2 Figure 3 双口径解释**：图注与正文已并列 20 对 19 与累计 44 对 43，Table 2 与 Appendix A7 给出对账分类，可选补充，不阻断投稿。
- **Qwen P2.3 清单跨领域适配**：Practice Implications 末段与 Limitations 已写明清单供其他公开监测表改写使用、仅在本发布包演示且未在其他产品验证，不阻断投稿。
- **DeepSeek P2.1 THORS06 单元格单位**：正文已写 33 个物质行合计 590 对印刷合计 612，并以 268 年均值给出每人物质数，Appendix A7 有口径表，仍可在校样阶段补一句解释年均归属单位。
- **DeepSeek P2.2 多引文顺序 [32,8] 改 [8,32]**：AMA 第 11 版通常要求正文多引文按升序，属格式校样项，不阻断投稿，投稿前排版统一处理。
- **DeepSeek P2.3 2025 会议摘要标 preliminary**：Introduction 第 37 行已写明该刊后建模仅以会议摘要形式存在，Methods 与 Results 已注明数据来源类型，可选加 preliminary，不阻断投稿。
- **DeepSeek P2.4 文献 34 指向 IIDB 直接来源**：现指向 HSE 统计表入口，与脚本实际下载来源一致，属可选优化，不阻断投稿。

## 五、结论与下一步

- **门 B v3.2 确认复评结论：P0 清零成立，两家不同厂商全部无 P0，其中一家为 v3.1 轮未参与厂商 Alibaba Qwen3.6-35B-A3B。v3.2 的 I、J、K 与 P2 项 2/2 VERIFIED，v3.1 的 A 至 G 保持，未引入新不一致。两家均判 Minor revision。DeepSeek 明确 P1 无，Qwen3.6 所列三项 P1 经逐条核对为已覆盖或降为 P2，均无 P0 与阻断投稿的强制修改项。v3.2 稿可进入投稿前收尾。**
- 未采纳项已写明理由。P2 项为校样与生产阶段可选优化，不影响 P0 清零。本轮未改稿件正文、原始数据、STROBE、Additional file 1、投稿包、公开仓库、投稿锁与投稿台账、A 车道，未投稿未上锁，任务池 R-02 保持未完成。
- 下一步同步公开仓库 v3.2 并匿名回读（P1-L），重建 PHR 投稿包与投稿信，完成投稿前检查记录，按 PHR 投稿流程提交。拿稿号立即上锁、记投稿台账、追加 PROGRESS 并同步看板 T-0086。

## 六、文件与哈希

| 文件 | 说明 | SHA-256 |
|---|---|---|
| `Manuscript_en_v3.2_PHR.md` | 复评源稿，37,541 字节 | `a02228efb5832bdc0f8ffe1aac617407d168885d7c15c1c82895eb50f62c75c3` |
| `gateB_phr_v3_2_prompt_deepseek.txt` | DeepSeek prompt，48,263 字节 | `b8751443e43e17d0890c1785b96dbdfcd4ccfcd4e575631341bcd3365903d360` |
| `gateB_phr_v3_2_prompt_qwen.txt` | Qwen3.6 prompt，48,470 字节 | `cafe8f13ac6a1f0748a15f524ce3d39718967a4639b6fbc0c3197021f9b783b8` |
| `gateB_phr_v3_2_deepseek_text.txt` | DeepSeek 回复，5,459 字符 | `ee1a8f5f0cdace7f933f30d838ecd294f28283eb84231a33d786a90fc8601d5e` |
| `gateB_phr_v3_2_qwen_text.txt` | Qwen3.6 回复，5,941 字符 | `d17c04016e4ab52a69632062928bc656d74ad2def7ce72dc0d91abbc3539d4e5` |
| `gateB_phr_v3_2_meta.json` | 两家调用元数据、token 用量与文件哈希 | 见文件本体 |
| `PHR改投_20261229/check_gateB_v3_2_claims_result.json` | 34 项文本与保留项核验，0 失败 | 见文件本体 |

记录构建与核验：`_src/round021_thor/phr_upgrade/build_gateB_phr_v3_2_prompt.py`，`run_gateB_phr_v3_2_all.py`，`collect_gateB_phr_v3_2_meta.py`，`check_gateB_v3_2_claims.py`。
