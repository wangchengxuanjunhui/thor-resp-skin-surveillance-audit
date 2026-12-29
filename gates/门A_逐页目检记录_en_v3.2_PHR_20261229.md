# 门 A 逐页目检记录 · 阶段3-B-THOR职业病监测审计（PHR 改投稿 v3.2）

> 日期：2026-12-29 ｜ 稿件：`Manuscript_en_v3.2_PHR.md`（251 行）
> 校样：`GateA_proof_Manuscript_en_v3.2_PHR.docx` 与 `GateA_proof_Manuscript_en_v3.2_PHR.pdf`
> 构建脚本：`_src/round021_thor/phr_upgrade/build_gate_a_proof_phr_v3_2.py`
> 渲染脚本：`_src/round021_thor/phr_upgrade/render_gate_a_pages_phr_v3_2.py`
> 文本检查记录：`_src/round021_thor/phr_upgrade/gate_a_proof_phr_v3_2_meta.json`

## 一、产物与哈希

| 文件 | 说明 | SHA-256 |
|---|---|---:|
| `Manuscript_en_v3.2_PHR.md` | 源稿，构建前后哈希一致 | `a02228efb5832bdc0f8ffe1aac617407d168885d7c15c1c82895eb50f62c75c3` |
| `GateA_proof_Manuscript_en_v3.2_PHR.docx` | 54,114 字节，2 个表对象，135 个非空单元格 | `77a3096e3cd0007ffc2f9bcfc4f1ba63f84bf77233757015fa79be7402c1acf9` |
| `GateA_proof_Manuscript_en_v3.2_PHR.pdf` | 16 页，220,774 字节 | `524a3bd310064f281cb8eb19f5a1dcfc4d09f2509bf6fca6fcae19dd7954cae5` |

版式参数：A4，纵向页边距 2.5 cm，正文 Times New Roman 12 pt，1.5 倍行距，连续行号 2 至 447（446 个行号，无缺号无重号），页脚 Page X of 16。Tables 节横向 297×210 mm（上下 2.0 cm，左右 2.2 cm），表头重复、行不跨页，表内字号 8.5 pt。全文无数学公式，OMML 节点 0 个，表 1 为 15 行 × 5 列，表 2 为 12 行 × 5 列。

文本检查：83 个关键串 83/83 命中（新增 559 in 2024、complete annual reporter series、2025 conference abstract [31] and conference presentation [32]、not proven measurement changes、equal the 25–34 band 与 2,996 words main text），10 项模板标记与残留检查 10/10 通过，反引号、双星号、u2014、乱码、NaN、None 等均 0 命中，源稿哈希未变。

## 二、主稿逐页目检（16 页，全部 read_image 查看）

| 页 | 内容 | 检查结果 |
|---:|---|---|
| 1 | 标题、作者、单位、通讯作者、字数行（2,996 词正文与 236 词摘要）、篇型、目标刊、文献数、摘要 Objectives 与 Materials and Methods | 标题三行完整，作者信息与 ORCID 正常，摘要四标签齐全，字数行已更新为 2,996 与 236，无溢出乱码。 |
| 2 | 摘要 Results 与 Practice Implications、关键词 6 个、Introduction 起首 | 摘要 236 词结构与标签正常，关键词一行完整，正文引用编号从 1 至 7 起。 |
| 3 | Introduction 末段、Materials and Methods 研究设计、对账程序、统计分析起首 | 节标题层级清楚，STROBE 与知情同意说明完整，数据来源句已同时列明会议摘要 [31] 与会议报告 [32]。 |
| 4 | 统计分析末段、Uncertainty budget、External administrative control、Robustness 起首 | 泊松近似与过度离散边界、200,000 次蒙特卡洛与种子 20261229、IIDB 优先评估定义完整。 |
| 5 | 稳健性与清单末段、Results 年度序列与 2019–2020 断崖、类别构成与排除、性别年龄国家起首 | SWORD 年度序列补入 2024 年 559，主结果数字、泊松带与蒙特卡洛区间与对账结果一致，余项 1.19% 的构成分解完整。 |
| 6 | 性别年龄国家余下、三年表与致因、硅肺起首 | 皮肤 35 岁以下句改为 under-35 figures 等于 25–34 段而非 16–34 段，99,547.99 年均值口径、243/268 三年段年均值、613 例与 56.86% 分子写法、工程石材双口径数字齐全，无截断。 |
| 7 | 硅肺余下、对账与编码规则、IIDB 外部对照、敏感性与官方模型对比起首 | 10 条关键 IIDB 序列名称与优先病种混杂局限写明，年际相关 r 值、负号与区间显示正常。 |
| 8 | 敏感性与官方模型对比余下、Discussion 主要发现、解释与既往工作关系 | 短期潜伏期暴露下降竞争性解释、测量断点与报告行为解释完整，引文顺序 [23,25,28,30] 已改升序。 |
| 9 | Limitations、Practice Implications 五条规则 | 局限段改为 complete annual reporter series，消除与 Results 报告人数口径矛盾，五条规则与 12 项清单条目对应及演示边界写明，The checks take minutes 已删。 |
| 10 | Conclusions、利益冲突、数据可得性、伦理、基金、致谢、作者贡献 | Conclusions 改为 not proven measurement changes，数据可得性 URL 折行正常且指向公开仓库，声明八项齐全。 |
| 11 | Use of AI、References 1 至 12 | 参考文献悬挂缩进正常，AMA 第 11 版格式与 DOI 未截断。 |
| 12 | References 13 至 27 | 编号连续，期刊缩写与卷期页格式统一。 |
| 13 | References 28 至 34，随后为横向 Tables 节分节留白 | 第 34 条 IIDB 来源完整，页尾留白为分节所致，非内容缺失。 |
| 14 | Tables 标题、表 1 全部 15 行与表注（行 421 至 426） | 表 1 表头与 15 行完整，2024 年 SWORD 559 行显示正常，千位分隔与负号正常，表注 3 行未截断。 |
| 15 | 表 2 全部 12 行与表注（行 427 至 432） | 表 2 五列完整，THORR06 行为 Documented rounding residual，双口径与差异列数值齐全，表注完整，无跨页丢行。 |
| 16 | Figure legends 1 至 3 与 Supplementary material（行 433 至 447） | 三幅图注与补充材料指针完整，行号止于 447，页脚正常。 |

## 三、v3.2 相对 v3.1 的版面变化逐页核验

- 行号由 2 至 446 增至 2 至 447，连续无跳号无重号，页码仍为 1 至 16，总页数不变。
- 首页字数行更新为 2,996 words main text 与 abstract 236 words（v3.1 为 2,998 与 236）。
- P1-J 的会议摘要 [31] 与会议报告 [32] 见第 3 页 Materials and Methods 第 74 至 76 行。
- P1-K 的皮肤 under-35 figures 等于 25–34 段见第 6 页 Results 第 167 至 169 行，与第 15 页表 2 第 7 行一致。
- P1-I 的 complete annual reporter series 见第 9 页 Limitations 第 265 至 266 行。
- 采信 P2 的 2024 年 559 见第 5 页第 134 行与第 14 页表 1，引文顺序 [23,25,28,30] 见第 8 至 9 页第 260 至 262 行，删 The checks take minutes 见第 9 页第 288 至 290 行，not proven measurement changes 见第 10 页第 299 至 300 行，across 88 checked cells 见第 6 页第 171 行，均无错位。

## 四、同期重跑门禁

- `verify_numbers_en_v3_2_PHR.py` 56 项 0 失败，摘要 236 词，正文 2,996 词，2 表 3 图，34 条 AMA 文献含 4 条 PHR 本刊自引且全部被正文引用，数字 token 未匹配 0 个。
- `writing-gate.py` 三件均 PASS：主稿 AI 率 31.7（low），STROBE 51.4（low），Additional file 1 49.4（low），无阻断无警告。
- `writing_check.py` 三件全部通过（破折号 0，分号 0，省略号 0，AI 腔词无），`gate_text.py` 三件均 FAIL 0 / WARN 0。
- `paper_quality_gate.py` PASS：创新性 40/40、学术性 30/30、论文质量 30/30，总分 100/100，无 FAIL。

## 五、判定

- 校样 16 页（正文与文献 13 页纵向、表格 2 页横向、图注 1 页纵向）已全部用 read_image 逐页看完，无溢出、无乱码、无表格跨页丢列、无模板标记残留。
- 文本检查 83/83 命中，模板标记与残留检查 10/10 通过，源稿构建前后 SHA-256 一致。
- 版式与 PHR 投稿要求一致：摘要 236 词四标签、正文 2,996 词、2 表 3 图、34 条 AMA 参考文献、4 条 PHR 本刊自引、连续行号与页码齐全。
- 结论：门 A PASS（PHR 改投稿 v3.2 校样）。
