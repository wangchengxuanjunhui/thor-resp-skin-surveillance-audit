# 门 A 逐页目检记录 · 阶段3-B-THOR职业病监测审计（PHR 改投稿 v3.1）

> 日期：2026-12-29 ｜ 稿件：`Manuscript_en_v3.1_PHR.md`（251 行）
> 校样：`GateA_proof_Manuscript_en_v3.1_PHR.docx` 与 `GateA_proof_Manuscript_en_v3.1_PHR.pdf`
> 构建脚本：`_src/round021_thor/phr_upgrade/build_gate_a_proof_phr_v3_1.py`
> 渲染脚本：`_src/round021_thor/phr_upgrade/render_gate_a_pages_phr_v3_1.py`
> 文本检查记录：`_src/round021_thor/phr_upgrade/gate_a_proof_phr_v3_1_meta.json`

## 一、产物与哈希

| 文件 | 说明 | SHA-256 |
|---|---|---:|
| `Manuscript_en_v3.1_PHR.md` | 源稿，构建前后哈希一致 | `774994050c44f28fe6bdff5fed32e4cd25bbc9c555b3fddbcc531207c7fed4cc` |
| `GateA_proof_Manuscript_en_v3.1_PHR.docx` | 54,109 字节，2 个表对象，135 个非空单元格 | `f8c0f133d0eaad092a8cd22a4fefd33c517e44e67778ef43f5b7a06a31aa5977` |
| `GateA_proof_Manuscript_en_v3.1_PHR.pdf` | 16 页，220,687 字节 | `37dfbd2be5618e3b9103e53366a4257601d6a373a0bdcfed5d862e6d46f2c9d3` |

版式参数：A4，纵向页边距 2.5 cm，正文 Times New Roman 12 pt，1.5 倍行距，连续行号 2 至 446（445 个行号，无缺号无重号），页脚 Page X of 16。Tables 节横向 297×210 mm（上下 2.0 cm，左右 2.2 cm），表头重复、行不跨页，表内字号 8.5 pt。全文无数学公式，OMML 节点 0 个，表 1 为 15 行 × 5 列，表 2 为 12 行 × 5 列。

文本检查：78 个关键串 78/78 命中，10 项模板标记与残留检查 10/10 通过，反引号、双星号、u2014、乱码、NaN、None 等均 0 命中，源稿哈希未变。

## 二、主稿逐页目检（16 页，全部 read_image 查看）

| 页 | 内容 | 检查结果 |
|---:|---|---|
| 1 | 标题、作者、单位、通讯作者、字数行（2,998 词正文与 236 词摘要）、篇型、目标刊、文献数、摘要 Objectives 与 Materials and Methods | 标题三行完整，作者信息与 ORCID 正常，摘要四标签齐全，摘要含 descriptive uncertainty bands，无溢出乱码。 |
| 2 | 摘要 Results 与 Practice Implications、关键词 6 个、Introduction 起首 | 摘要 236 词结构与标签正常，关键词一行完整，正文引用编号从 1 至 7 起。 |
| 3 | Introduction 末段、Materials and Methods 研究设计、对账程序、统计分析起首 | 节标题层级清楚，STROBE 与知情同意说明完整，IIDB 下载时间与 SHA-256 口径正常。 |
| 4 | 统计分析末段、Uncertainty budget、External administrative control、Robustness 起首 | 泊松近似与过度离散边界、200,000 次蒙特卡洛与种子 20261229、IIDB 优先评估定义完整。 |
| 5 | 稳健性与清单末段、Results 年度序列与 2019–2020 断崖、类别构成与排除、性别年龄国家起首 | 主结果数字、泊松带与蒙特卡洛区间与对账结果一致，余项 1.19% 的构成分解完整，女性 42/542 口径写明。 |
| 6 | 性别年龄国家余下、三年表与致因、硅肺起首 | 99,547.99 年均值口径、243/268 三年段年均值、613 例与 56.86% 分子写法、工程石材双口径数字齐全，无截断。 |
| 7 | 硅肺余下、对账与编码规则、IIDB 外部对照、敏感性与官方模型对比起首 | 10 条关键 IIDB 序列名称与优先病种混杂局限写明，年际相关 r 值、负号与区间显示正常。 |
| 8 | 敏感性与官方模型对比余下、Discussion 主要发现、解释与既往工作关系 | 短期潜伏期暴露下降竞争性解释、测量断点与报告行为解释完整，双口径与不确定性表述无变形。 |
| 9 | Limitations、Practice Implications 五条规则 | 局限集中一段，五条规则与 12 项清单条目对应及演示边界写明。 |
| 10 | Conclusions、利益冲突、数据可得性、伦理、基金、致谢、作者贡献 | 数据可得性 URL 折行正常且指向公开仓库，声明八项齐全。 |
| 11 | Use of AI、References 1 至 12 | 参考文献悬挂缩进正常，AMA 第 11 版格式与 DOI 未截断。 |
| 12 | References 13 至 27 | 编号连续，期刊缩写与卷期页格式统一。 |
| 13 | References 28 至 34，随后为横向 Tables 节分节留白 | 第 34 条 IIDB 来源完整，页尾留白为分节所致，非内容缺失。 |
| 14 | Tables 标题、表 1 全部 15 行与表注（行 420 至 425） | 表 1 表头与 15 行完整，千位分隔与负号正常，表注 3 行未截断。 |
| 15 | 表 2 全部 12 行与表注（行 426 至 431） | 表 2 五列完整，THORR06 行为 Documented rounding residual，双口径与差异列数值齐全，表注完整，无跨页丢行。 |
| 16 | Figure legends 1 至 3 与 Supplementary material（行 432 至 446） | 三幅图注与补充材料指针完整，行号止于 446，页脚正常。 |

## 三、v3.1 相对 v3.0 的版面变化逐页核验

- 行号由 2 至 443 增至 2 至 446，连续无跳号无重号，页码仍为 1 至 16，总页数不变。
- 首页字数行更新为 2,998 words main text 与 abstract 236 words（v3.0 为 2,988 与 227）。
- P1-A 的 consistent with 措辞、measurement break 定义与短期潜伏期竞争性解释见第 8 页 Discussion 第 249 至 253 行及第 9 页 Limitations 第 268 至 270 行。
- P1-B 的 10 条关键 IIDB 序列与优先评估定义见第 7 页第 209 至 216 行及第 4 页第 113 至 114 行，按 5 舍入影响与相关系数描述性限定见第 7 页第 221 至 222 行。
- P1-C 的女性 42/542 见第 5 页第 157 行，99,547.99 年均值口径见第 6 页第 165 行，243/268 的 268 为三年段年均值 267.67 见第 6 页第 172 至 173 行，年度变化同向 4/10 与皮肤 6/8 的对原因见第 7 页第 218 至 221 行。
- P1-D 的摘要 descriptive uncertainty bands 见第 1 页第 19 至 20 行，Practice Implications 改为供其他监测表改写使用且未外验见第 2 页第 35 至 37 行与第 9 页第 286 至 289 行。
- P1-E 的泊松近似只量化计数噪声与过度离散会加宽区间见第 4 页第 88 至 90 行。
- P1-F 的余项 1.19% 由慢性支气管炎与肺气肿下降 21 例（3.12%）与三类上升一类持平（净 −1.94%）构成见第 5 页第 147 至 149 行。
- P1-G 的 Table 2 THORR06 行 Handling 改 Documented rounding residual 与表注 11 行对应 A7 40 项说明见第 15 页表 2 与表注第 428 至 431 行。

## 四、同期重跑门禁

- `verify_numbers_en_v3_1_PHR.py` 45 项 0 失败，摘要 236 词，正文 2,998 词，2 表 3 图，34 条 AMA 文献含 4 条 PHR 本刊自引且全部被正文引用，数字 token 未匹配 0 个。
- `writing-gate.py` 三件均 PASS：主稿 AI 率 31.7（low），STROBE 51.4（low），Additional file 1 49.4（low），无阻断无警告。
- `writing_check.py` 三件全部通过（破折号 0，分号 0，省略号 0，AI 腔词无），`gate_text.py` 三件均 FAIL 0 / WARN 0。
- `paper_quality_gate.py` PASS：创新性 40/40、学术性 30/30、论文质量 30/30，总分 100/100，无 FAIL。

## 五、判定

- 校样 16 页（正文与文献 13 页纵向、表格 2 页横向、图注 1 页纵向）已全部用 read_image 逐页看完，无溢出、无乱码、无表格跨页丢列、无模板标记残留。
- 文本检查 78/78 命中，模板标记与残留检查 10/10 通过，源稿构建前后 SHA-256 一致。
- 版式与 PHR 投稿要求一致：摘要 236 词四标签、正文 2,998 词、2 表 3 图、34 条 AMA 参考文献、4 条 PHR 本刊自引、连续行号与页码齐全。
- 结论：门 A PASS（PHR 改投稿 v3.1 校样）。
