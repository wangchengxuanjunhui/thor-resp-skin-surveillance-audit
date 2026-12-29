# PHR 投稿包与投稿信制作及核验记录（R-02 · v3.2 · 2026-12-29）

> 用途：退稿处理车道 R-02（英国 HSE THOR 专科监测 SWORD 与 EPIDERM 2019–2025 测量审计）改投 Public Health Reports（PHR，Public health methodology）。按第七节第 4 项下一步重建 PHR 投稿包与投稿信，并完成内容一致性、版式目检与门禁复核。
> 状态：投稿包 7 项已生成并核验通过。未改稿件正文与原始数据，未改公开仓库，未改投稿锁与投稿台账，未改 A 车道，未投稿未上锁。

## 一、依据与格式要求

PHR 为 SAGE 出版、美国公共卫生局与公共卫生总监办公室官方刊（SCIE + SSCI，JCR Q2，2025 JIF 2.3，中科院 2025 医学 3 区，订阅路线 0 APC，接受率 23.8%，首决中位 5 天，外审中位 41 天）。2026-12-29 直读 SAGE 作者指南（journals.sagepub.com/author-instructions/PHR）与期刊说明并据此排版：

- 接受 Word 主稿，12-point Times New Roman，1.5-line spacing，0.75-inch 四边页边距，页码与连续行号（continuous line numbering）。
- 文首为标题页：题名、作者、单位、通讯作者信息、正文词数（不含摘要、表与参考文献）与图/表/图件数量。本稿 2,996 词正文、236 词结构式摘要、2 表 3 图、34 条参考文献。
- 结构：Structured abstract、Introduction、Materials and Methods、Results、Discussion、Practice Implications、References、Tables/Figures。文章类型 Public health methodology，摘要四标签 Objectives、Materials and Methods、Results、Practice Implications。正文上限 3,000 词，摘要上限 250 词，表图合计不超过 5 项。
- 表格与图件置于参考文献之后，每项单独一页，纵向（portrait）排版，横向会被退回。每表每图自足可读。
- 参考文献采用 AMA Manual of Style 第 11 版数字顺序制，正文按首次出现顺序引用。本刊自引 4 条（文献 19–22）。
- 期刊单盲审（single anonymized），接受预印本。投稿入口 ScholarOne `https://mc.manuscriptcentral.com/phr`。投稿与发表不收费。

## 二、投稿包产出（`论文流水线/阶段3-B-THOR职业病监测审计/投稿包_PublicHealthReports_v3.2/`）

| 顺序 | 上传项 | 文件 | 页数/规格 | 字节 | SHA-256 前缀 |
|---|---|---|---|---|---:|---|
| 1 | Cover Letter | `Cover_Letter_PublicHealthReports_2026-12-29.docx` | 2 页 | 38,799 | `8514f69f4198623e` |
| 2 | Manuscript | `Manuscript_en_v3.2_PHR_Submission.docx` | 20 页，内嵌 3 图 2 表 | 1,850,204 | `165099da1a77f871` |
| 3 | STROBE checklist | `STROBE_checklist_en_v3.2_PHR.docx` | 4 页，34 条 + Summary | 45,061 | `40cfcdfd11792586` |
| 4 | Additional file 1 | `Additional_file_1_PHR_v3.2.docx` | 17 页（4 纵向 + 13 横向），28 表 | 86,795 | `6c43bf8886ac0fe7` |
| 5 | Figure 1 | `Figures/Figure1.tif` | 1200 dpi TIFF | 3,345,038 | `d34a3597cef2b17f` |
| 6 | Figure 2 | `Figures/Figure2.tif` | 1200 dpi TIFF | 2,485,084 | `00762acc945d0268` |
| 7 | Figure 3 | `Figures/Figure3.tif` | 1200 dpi TIFF | 3,233,188 | `30485dde89bbc0d0` |

- `UPLOAD_MANIFEST.json` 登记 7 项上传件（顺序、类型、字节、SHA-256），与目录实算一致。Figures 目录另有 Figure1–3 PNG 备份（非清单项）。
- 封面信源稿 `Cover_Letter_PublicHealthReports_2026-12-29.md`（39 行，SHA-256 `da7acda57e504846`）按 PHR scope 原文逐条写契合（Aims & Scope 引文与 Public health methodology 定义）、四项升级、前投 OEM 退稿（oemed-2026-111691，2026-12-28）与改投实质升级说明、4 条 PHR 本刊自引、声明、字数与材料清单。
- 主稿标题页保留作者、单位、通讯作者（16263597@cumt.edu.cn，ORCID 0009-0002-9609-2968）、词数（2,996 / 236）、表图数（2 表 3 图）、文章类型（Public health methodology）与 34 条 AMA 文献说明。正文、摘要、文献、2 表 3 图与补充材料行均逐行取自冻结源稿，未改一字一数。
- 主稿版式：US Letter（8.5 × 11 in），四边 0.75 in 页边距，Times New Roman 12 pt，正文 1.5 倍行距，连续行号，页脚 Page X of Y。单节纵向。表格 1 与表 2 及图 1 至图 3 均位于参考文献之后、各占独立纵向页。STROBE 独立文档同一版式。Additional file 1 前置 STROBE 纵向、Appendix 转横向以容纳 8 至 11 列表格。

## 三、内容一致性与版式机械核验

脚本 `_src/round021_thor/phr_upgrade/build_phr_submission_package_v3_2.py`（构建与内置检查）生成 `_src/round021_thor/phr_upgrade/phr_submission_package_v3_2_meta.json`。结果：

- 冻结源稿构建前后 SHA-256 未变：`Manuscript_en_v3.2_PHR.md` `a02228efb5832bdc…`、`STROBE_checklist_en_v3.2_PHR.md` `c5cb87c4e9de1fce…`、`Additional_file_1_PHR_v3.2.md` `ac01b8dac053f45f…`、`Cover_Letter_PublicHealthReports_2026-12-29.md` `da7acda57e504846…`。figures 六个文件哈希未变。
- 主稿：Markdown 非表格行 PDF 文本层缺失 0。2 张表 15×5 与 12×5 共 135 单元格逐格一致。62/62 关键串命中。模板残留标记（星号、井号、反引号、u2014 转义串、乱码、NaN、None）均 0 命中。Word 统计 5,307 词、20 页。内嵌图 3、表 2、单节纵向、连续行号存在、页脚 PAGE/NUMPAGES 字段存在、字体全部 Times New Roman、Normal 12 pt。
- STROBE：Markdown 非表格行缺失 0，2 张表逐格一致，16/16 关键串命中，4 页。
- Additional file 1：553 行 Markdown 非表格行缺失 0，28 张表全部逐格一致，25/25 关键串命中，2 节（纵向 STROBE + 横向 Appendix），17 页。
- Cover Letter：39 行缺失 0，22/22 关键串命中，2 页。writing_check 通过（破折号 0、分号 0、省略号 0、AI 腔词无）。
- 全部 7 项上传件与 `UPLOAD_MANIFEST.json` SHA-256 一致。

## 四、逐页目检（110 dpi 渲染，read_image 逐页看完）

渲染目录 `_src/round021_thor/phr_upgrade/phr_pkg_v3_2_pages/`（manuscript、cover、strobe、additional 各含两页拼图 spreads）：

- 主稿 20/20 页：P1 标题页（行号 2–15，作者块、词数、表图数、文章类型、目标刊与文献数齐全）。P2 摘要（行号 16–36，四标签与 6 关键词）与 Introduction 起。P3–P15 正文、声明与 34 条 AMA 参考文献（行号连续至 396，页脚 Page 1–15）。P16–P17 表 1 与表 2 各占独立纵向页（表格无溢出、行不跨页、表注完整，行号 397–412）。P18 图 1 与图注（行号 413–417）。P19 图 2 与图注（行号 418–422）。P20 图 3 与图注（行号 423–427）及补充材料行（428–430）。总 20 页，行号 2–430 连续，页脚 Page 1 of 20 至 Page 20 of 20。结论 PASS：无溢出、无裁切、无乱码、无表格跨页丢列、无模板残留。
- 封面信 2/2 页：抬头、期刊、日期、题名、文章类型、作者、正文八段与签署块齐全，无溢出乱码，页脚 Page 1–2 of 2。
- STROBE 4/4 页：34 条清单（52 行，5 列）与 Summary（4 行）完整，表头重复正常，无截断。
- Additional file 1 17/17 页：前 4 页纵向（题名、支持信息、STROBE 34 条与 Summary），第 5–17 页横向（Appendix 题名、Table A1–A13 共 28 张表、12 项核对清单与核对脚本表）。8 至 11 列表格均可读无溢出，跨页表头重复，表注完整。Table A2 标题与表头行位于 P5 末、表体接 P6 且 P6 重复表头，属可接受的分页，不影响内容与可读性。结论 PASS。

## 五、门禁日志

- `gate_text.py`：Cover Letter、Manuscript、STROBE、Additional file 1 四件均 FAIL 0 / WARN 0（日志 `gate_text_v3_2_pkg_*.txt`）。
- `writing-gate.py`：四件均 PASS，无阻断项、无警告项（AI 率：Cover Letter 20.8 low、Manuscript 24.4 low、STROBE 54.1 low、Additional file 1 49.8 low，日志 `writing_gate_v3_2_pkg_*.txt`）。
- `writing_check.py`：封面信通过（日志 `writing_check_v3_2_pkg_Cover_Letter.txt`）。

## 六、在投锁与投稿台账复核（2026-12-29）

- `_ops/submission-locks.json` 更新时间 2026-12-29T09:17:27，共 72 条锁（64 条有效在投）。新增 1 条为 09:17:27 的 Frontiers in Public Health（稿号 2113013，IIDB 稿件，属 A 车道）。按 Public Health Reports、0033-3549、1468-2877 检索 0 命中。本轮 THOR 稿原 OEM 锁保持 released。
- `投稿台账.md` 1,334 行，Public Health Reports、0033-3549、1468-2877 均 0 命中。oemed-2026-111691 的 6 处记录为原 OEM 投稿与 2026-12-28 退稿自动解锁记录。
- 一稿一刊状态正常，可进入投稿前检查记录与提交步骤。

## 七、未改动与下一步

- 未改 `Manuscript_en_v3.2_PHR.md`、STROBE 与 Additional file 1 的 Markdown、figures、Gate A/B/C 与数字对账记录、公开仓库、投稿锁、投稿台账、PROGRESS、A 车道。未投稿未上锁。
- 下一步：写 `投稿前检查记录_PHR_v3.2_20261229.md`（scope 逐条引文对应、本刊自引 4 条逐条核实、STROBE 31/31 适用项与 31/34、门 A/B/C、数字对账、writing-gate、paper_quality_gate、公开仓库）。将本轮新增封面信、投稿包与记录增量同步公开仓库并匿名回读。随后按 PHR ScholarOne 流程注册或登录账号、上传 7 项并提交，拿稿号立即上锁、记投稿台账、追加 PROGRESS 一行（以「退稿处理车道」开头）并同步看板 T-0086。
