# 门 A 逐页目检记录 · 阶段3-B-THOR职业病监测审计（v2，OEM）

> 日期：2026-12-27 ｜ 稿件：`Manuscript_en_v2_OEM.md`（11 页 Word 渲染 PDF）与 `Appendix_en_v2_OEM.md`（8 页 Word 渲染 PDF）
> 生成脚本：`_src/round021_thor/stage3/build_gate_a_proof_thor_oem_v2.py`，渲染脚本：`render_gate_a_pages_thor_oem_v2.py`
> 文本检查记录：`_src/round021_thor/stage3/gate_a_proof_v2_meta.json`（主稿 46/46 关键字命中且占位符 0 命中，附录 24/24 命中且占位符 0 命中）

## 一、产物与哈希

| 文件 | 页数 | SHA-256 |
|---|---:|---|
| `GateA_proof_Manuscript_en_v2_OEM.docx` | — | `9393ef2ea5b34172b4a7a07a781f7b7f1262635dad5fc950f3205d33e872e32c` |
| `GateA_proof_Manuscript_en_v2_OEM.pdf` | 11 | `9ad89969094fb8c3d0c481361b752ff57a9b92cc70786b05fb1adade4218ad52` |
| `GateA_proof_Appendix_en_v2_OEM.docx` | — | `14f37fea433e256fd778f2ac3483133ecf062a5ed559106b0749a608b29fe9a6` |
| `GateA_proof_Appendix_en_v2_OEM.pdf` | 8 | `dba50d20fb2b5efe2cc1a5621119ff5f2516c36f151f608be480ab59a2218713` |
| 源稿 `Manuscript_en_v2_OEM.md` | — | `97921f17d11fbb3a39b760facef46ef9ed2bb163a23fcceee306bbe236299db5` |
| 源稿 `Appendix_en_v2_OEM.md` | — | `6f1a3650e4267c429e6c13ca15aad0fc8b9baccc3f2971cb34d882876c7f3c00` |

渲染参数：A4，左右边距 2.2 cm，Times New Roman，正文 12 pt，表 8 pt，参考 10 pt，页脚 Page X of N。逐页 PNG 位于 `gate_a_pages_v2/`（110 dpi）。

## 二、主稿逐页目检（11 页，read_image 逐页查看）

| 页 | 内容 | 检查结果 |
|---:|---|---|
| 1 | 标题、作者信息、字数行（3,141 词正文 + 150 词 Key messages + 140 词图注 = 3,431 词，含节标题约 3,499 词）、结构式摘要（246 词）、关键词 | 无溢出乱码，四小标题齐全，摘要无引用，数字与正文一致。 |
| 2 | Key messages 三标题（150 词）、Introduction 四段 | 标题完整，引用编号连续，无裁切。 |
| 3 | Methods 研究设计、统计、对账、稳健性起首 | STROBE 适用性子项 N/A 说明、泊松带口径、抑制审计说明完整。 |
| 4 | 稳健性余下、Results 首节、Table 1 全表及表注、Figure 1 引用段起首 | 表格三线边框完整，表头数字列对齐，无跨页截断。 |
| 5 | Figure 1 段余下、类别构成、Table 2 全表、性别段 | Table 2 列宽合适，无挤压，Note 与正文一致。 |
| 6 | 国家/年龄、三年段与致因、硅肺起首 | 数字千位分隔正常，无长串越界。 |
| 7 | 硅肺余下、官方对账、编码规则、敏感性外部对照、Discussion 起首 | 新增哮喘 raw 对比 −8.839%（gap −5.59 pp）、R4 2020–2025 (−6.46%/−15.48%) 与 PEROSH 引用 [2,29] 正确，无 p 值残留，抑制表述为 consistent with suppression, not directly identifiable。 |
| 8 | Principal findings 基准对照段、解释、类别、工程石材、政策建议、Limitations 起首 | 无因果越界表述，双口径数值并列，段落无溢出。 |
| 9 | Conclusions、利益冲突、数据可得性、基金、伦理、致谢、作者贡献、AI 使用、References 起首 | 数据可得性 URL 与仓库名正确，结论措辞已中性化，页脚正常。 |
| 10 | References 2–23 | 参考文献 1–33 连续，悬挂缩进正常，DOI 未截断。 |
| 11 | References 24–33、Figure legends 1–3（140 词）、Supplementary material | 图注含 Appendix v2 与 STROBE v2 文件名，页面完整。 |

## 三、附录逐页目检（8 页，read_image 逐页查看）

| 页 | 内容 | 检查结果 |
|---:|---|---|
| 1 | 附录标题、作者三行、说明（stage 2 archive 英文表述）、Table A1（29 行）、Table A2 SWORD 起首 | 表头重复，SHA 列正常，无截断。 |
| 2 | Table A2 续与 EPIDERM、Table A3（1998–2025） | 表头重复，数字对齐，1998 年 SWORD 破折号符合缺年。 |
| 3 | Table A3 表注、Table A4 A4.1 与 A4.2 | 长文本换行正常，无溢出。 |
| 4 | A4.2 表注、A4.3、A4.4、Table A5 | 590 对 612 差 −22 显示正常，抑制审计算术一致。 |
| 5 | Table A6、External anchors、Table A7 起首 | 哮喘外部锚点已改为 raw asthma −8.839%、gap −5.59 pp（all-SWORD −10.921% 参考），新增 R4 2020–2025 行 −6.46%/−15.48%，表头重复。 |
| 6 | Table A7 中段（皮肤条目） | Handling 长文本换行正常。 |
| 7 | Table A7 末段、Table A8 起首 | 40 项汇总句完整，Table A8 标题已改为 Direct reading…without reconciliation，跨页表头重复。 |
| 8 | Table A8 余下（EPIDERM 至 Coding rules）与表注 | 表格完整，注文说明 Direct reading 定义与 raw asthma 斜率来源，无截断。 |

## 四、判定

- 门 A 主稿 11 页 + 附录 8 页共 19 页已逐页 `read_image` 目检，无溢出、无乱码、无表格跨页丢列、无占位符。
- 文本检查 46/46 与 24/24 全通过。
- 图件已按 1200 dpi 重出并在正文表注与图注中与 v2 稿一致。
- 结论：门 A PASS（v2 定稿版）。
