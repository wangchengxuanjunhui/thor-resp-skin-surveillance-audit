# 门 A 逐页目检记录 · 阶段3-B-THOR职业病监测审计（PHR 改投稿 v3.0）

> 日期：2026-12-29 ｜ 稿件：`Manuscript_en_v3.0_PHR.md`（251 行）
> 校样：`GateA_proof_Manuscript_en_v3.0_PHR.docx` 与 `GateA_proof_Manuscript_en_v3.0_PHR.pdf`
> 构建脚本：`_src/round021_thor/phr_upgrade/build_gate_a_proof_phr_v3.py`
> 渲染脚本：`_src/round021_thor/phr_upgrade/render_gate_a_pages_phr_v3.py`
> 文本检查记录：`_src/round021_thor/phr_upgrade/gate_a_proof_phr_v3_meta.json`

## 一、产物与哈希

| 文件 | 说明 | SHA-256 |
|---|---|---:|
| `Manuscript_en_v3.0_PHR.md` | 源稿，构建前后哈希一致 | `becebda088c9c02398558d0d3d47089a2d26e3cba2d8c2f1022277789aed3b1f` |
| `GateA_proof_Manuscript_en_v3.0_PHR.docx` | 53,735 字节，2 个表对象，135 个非空单元格 | `f6fde4ad5099e120aa7cfb7d5414ad51a7780b9508d53eb247a2f724346531fe` |
| `GateA_proof_Manuscript_en_v3.0_PHR.pdf` | 16 页，219,951 字节 | `e779cede65782baf7f5cdea657ed2e12dae427659212fe522ffc1ae47b362385` |

版式参数：A4，纵向页边距 2.5 cm，正文 Times New Roman 12 pt，1.5 倍行距，连续行号 2 至 443，页脚 Page X of 16。Tables 节横向 297×210 mm（上下 2.0 cm，左右 2.2 cm），表头重复、行不跨页，表内字号 8.5 pt。全文无数学公式，OMML 节点 0 个，表 1 为 15 行 × 5 列，表 2 为 12 行 × 5 列。

文本检查：78 个关键串 78/78 命中，10 项模板标记与残留检查 10/10 通过，反引号、双星号、u2014、乱码、空值串等均 0 命中，源稿哈希未变。

首版校样渲染后发现表 2 的 Difference 列数值与相邻列边框贴近，已把表格单元格左右内边距由 35 缇加到 75 缇并重建校样。重建后仍为 16 页，行号 2 至 443 连续，正文与分页未受影响，表 2 各列数值与边框间距正常。

## 二、主稿逐页目检（16 页，全部 read_image 查看）

| 页 | 内容 | 检查结果 |
|---:|---|---|
| 1 | 标题、作者、单位、通讯作者、字数行（2,988 词正文与 227 词摘要）、篇型、目标刊、文献数、摘要 Objectives 与 Materials and Methods | 标题三行完整，作者信息与 ORCID 正常，摘要四标签齐全，无溢出乱码。 |
| 2 | 摘要 Results 与 Practice Implications、关键词 6 个、Introduction 起首 | 摘要 227 词结构与标签正常，关键词一行完整，正文引用编号连续。 |
| 3 | Introduction 末段、Materials and Methods 研究设计、对账程序、统计分析起首 | 节标题层级清楚，STROBE 与知情同意说明完整。 |
| 4 | 统计分析余下、Uncertainty budget、External administrative control、Robustness 起首 | 200,000 次蒙特卡洛与种子、IIDB 复合定义与优先病种口径完整。 |
| 5 | 稳健性与清单末段、Results 年度序列与 2019–2020 断崖 | 主结果数字、泊松带与蒙特卡洛区间与对账结果一致。 |
| 6 | 类别构成、性别年龄国家、三年表与致因、硅肺起首 | 抑制审计与工程石材双口径数字齐全，无截断。 |
| 7 | 硅肺余下、对账与编码规则、IIDB 外部对照、敏感性与官方模型对比起首 | 引用编号 19–22 与 23–30 连续，负号与置信区间显示正常。 |
| 8 | 敏感性余下、Discussion 主要发现、解释与既往工作关系 | 段落衔接正常，双口径与不确定性表述无变形。 |
| 9 | Limitations、Practice Implications 五条规则 | 局限集中一段，实践含义五条规则与 12 项清单指针完整。 |
| 10 | Conclusions、利益冲突、数据可得性、伦理、基金、致谢、作者贡献、Use of AI 起首 | 数据可得性 URL 折行正常且指向公开仓库，声明八项齐全。 |
| 11 | Use of AI 末段、References 1 至 14 | 参考文献悬挂缩进正常，AMA 第 11 版格式与 DOI 未截断。 |
| 12 | References 15 至 29 | 编号连续，期刊缩写与卷期页格式统一。 |
| 13 | References 30 至 34，随后为横向 Tables 节分节留白 | 第 34 条 IIDB 来源完整，页尾留白为分节所致。 |
| 14 | Tables 标题、表 1 全部 15 行与表注（行 420 至 425） | 表 1 表头与 15 行完整，千位分隔与负号正常，表注 3 行未截断。 |
| 15 | 表 2 全部 12 行与表注（行 426 至 429） | 表 2 五列完整，双口径与差异列数值齐全，表注 2 行完整，无跨页丢行。 |
| 16 | Figure legends 1 至 3 与 Supplementary material（行 430 至 443） | 三幅图注与补充材料指针完整，行号止于 443，页脚正常。 |

## 三、判定

- 校样 16 页（正文与文献 13 页纵向、表格 2 页横向、图注 1 页纵向）已全部用 read_image 逐页看完，无溢出、无乱码、无表格跨页丢列、无模板标记残留。
- 文本检查 78/78 命中，模板标记与残留检查 10/10 通过，源稿构建前后 SHA-256 一致。
- 版式与 PHR 投稿要求一致：摘要 227 词四标签、正文 2,988 词、2 表 3 图、34 条 AMA 参考文献、4 条 PHR 本刊自引、连续行号与页码齐全。
- 结论：门 A PASS（PHR 改投稿 v3.0 校样）。
