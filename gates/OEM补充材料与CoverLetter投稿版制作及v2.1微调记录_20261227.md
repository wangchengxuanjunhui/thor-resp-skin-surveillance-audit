# OEM 补充材料与 Cover Letter 投稿版制作及 v2.1 微调记录（2026-12-27）

> 路线：A 车道阶段 6，B-26 移交稿 阶段3-B-THOR职业病监测审计（英国 HSE THOR 专科监测 2019–2025 测量审计，首选 Occupational and Environmental Medicine，Original research）。
> 状态：补充材料（Appendix 与 STROBE 清单）与 Cover Letter 的 Word 与 PDF 投稿版已生成并核验，主稿第 12 页补充材料行的文件扩展名写法按 v2.1 单行微调处理并重建 Word 投稿版，门 A 逐页目检完成。未投稿，未上锁，未改投稿台账与在投锁，未推飞书。

## 一、主稿 v2.1 单行微调

- 源稿（冻结，未改）：`Manuscript_en_v2_OEM.md`，38,626 字节，SHA-256 `97921f17d11fbb3a39b760facef46ef9ed2bb163a23fcceee306bbe236299db5`。
- 新建 `Manuscript_en_v2_1_OEM.md`，38,628 字节，SHA-256 `d1f008e4cd51b04fdc30cd2433394af6c0e6a3cbad68131014ffd6365ad10a67`，250 行。唯一改动为最后一行 Figure legends 之后的补充材料行中两处扩展名由 `.md` 改为 `.pdf`：`(Appendix_en_v2_OEM.md)` 改为 `(Appendix_en_v2_OEM.pdf)`，`(STROBE_checklist_en_v2.md)` 改为 `(STROBE_checklist_en_v2.pdf)`。其余 249 行逐行一致，行数不变。
- 词数口径不变（`.md` 与 `.pdf` 各计 1 个 token）：摘要 246、Key messages 150、正文 3,141、图注与补充材料行 140、合计 3,431，与 v2 一致，故标题页与正文的 3,141 words 与 3,431 words 无需改动。
- 数字对账 `verify_numbers_en_v2_1.py`（由 v2 脚本改读 v2.1 主稿与独立输出名）14 项检查 0 失败、0 个未匹配数字 token，结果 `verify_numbers_en_v2_1_result.json`（2,445 字节，SHA-256 `0d806587590e780b3982bbbeb9d19d5dae7fb8bc1466cfd2d18e62a307261964`）。
- 重建 Word 投稿版 `OEM_Submission_Manuscript_v2_1.docx`（54,541 字节，SHA-256 `4c4687b0da78c534b476d6d7c36321472a0e7b5788ae0f82d2bdf9aed5104bab`）与 `OEM_Submission_Manuscript_v2_1.pdf`（12 页，206,590 字节，SHA-256 `7df6fbc7cb06083e11f7ca9ffcd01dcde51cac7ea7d736336c3709af26c2a750`），文本检查 59/59、缺席检查 8/8、源 Markdown 126 条非空非表格行 PDF 文本层缺失 0、结构检查 10/10 通过（标题顺序、2 表 15×5 与 12×5 逐格一致、文献 1 至 33 连续、摘要 246、正文 3,141、Key messages 150、无 markdown 残留）。元数据 `submission_docx_v2_1_meta.json`。
- 门 A 复核：110 dpi 渲染 12 页至 `oem_submission_pages_v2_1/`，页面 PNG 哈希与 v2 对照为第 1 至 11 页逐字节一致（v2 已在 16:21 轮逐页目检通过），第 12 页为新页面，经 read_image 目检见补充材料行已写为 `(Appendix_en_v2_OEM.pdf)` 与 `(STROBE_checklist_en_v2.pdf)`，无溢出、无裁切、无乱码。v2.1 门 A PASS。
- 门禁：gate_text 对 `OEM_Submission_Manuscript_v2_1.docx` FAIL 0 / WARN 0（37,785 字），writing-gate PASS（AI 率 20.6 low，无阻断项、无警告项）。

## 二、补充材料 Word 与 PDF 投稿版

- Appendix：源 `Appendix_en_v2_OEM.md`（25,022 字节，SHA-256 `6f1a3650e4267c429e6c13ca15aad0fc8b9baccc3f2971cb34d882876c7f3c00`，未改）生成 `Appendix_en_v2_OEM.docx`（57,527 字节，SHA-256 `dc0a83df79c30a84fe2660cbd6482f7a47ec626831914de87d26ed2cd522c575`）与 `Appendix_en_v2_OEM.pdf`（7 页，367,460 字节，SHA-256 `45412e29b75ef08f5109c330236e277f4377161d83d667ea505e035a81c5bbeb`）。A4 纵向，正文 Times New Roman，正文 10.5 pt、表 7 pt、表注 9 pt，页脚 Page X of 7，14 张表格带网格线、表头灰底与跨页表头重复。
- STROBE：源 `STROBE_checklist_en_v2.md`（12,856 字节，SHA-256 `d8f7f22268bdc9eb61e5895b5bb88f16a775f36baebd9da5aa4203c05db9516c`，未改）生成 `STROBE_checklist_en_v2.docx`（43,926 字节，SHA-256 `8053a12acfbb0bd44a484f57e79f6fe9e79d199c5a301125f998699cc5304e6d`）与 `STROBE_checklist_en_v2.pdf`（3 页，174,339 字节，SHA-256 `2a6123360e433c64c73452b39f337bbac4959813b9823e1a70a00678d443f8d1`）。A4 纵向，页边距 2.0 cm，5 列表固定列宽（1.0 / 4.1 / 2.7 / 1.5 / 7.7 cm，表字 7.5 pt），34 条 STROBE 条目与 Summary 汇总表，Summary 另起页。
- 核验（`build_oem_supp_and_cover.py` 内置检查，元数据 `supp_and_cover_meta.json`）：Appendix 源 Markdown 非表格行 PDF 文本层缺失 0、14 张表逐格一致 14/14、关键 token 32/32，STROBE 缺失 0、2 张表逐格一致 2/2、关键 token 16/16，无 markdown 标记残留，源稿构建前后哈希未变。
- 目检：Appendix 7 页与 STROBE 3 页 110 dpi 渲染（`oem_supp_pages/appendix/` 与 `oem_supp_pages/strobe/`）逐页 read_image 看过，跨页表头重复正常、无溢出页边、无截断重叠、无乱码，A1 至 A8 与 STROBE 34 条齐全。
- 门禁：Appendix gate_text FAIL 0 / WARN 0，writing-gate PASS（AI 率 47.9 low）。STROBE gate_text FAIL 0 / WARN 0，writing-gate PASS_WITH_WARN（AI 率 60.5，警告阈值 60，未达 75 阻断线，内容为 STROBE 官方条目原文对照与逐条定位说明，判定为非自由行文，不改稿）。

## 三、Cover Letter Word 与 PDF

- 源 `Cover_Letter_OEM.md`（3,702 字节，SHA-256 `575536659fa24d33100c6d205e37251750ed54ded80f3c24f643c728c12f6ad8`，未改）生成 `Cover_Letter_OEM.docx`（38,081 字节，SHA-256 `d9434ecb9ca03cb486c3fe290f9d19c1e758eb46cf986187f2df3a9b22eef991`）与 `Cover_Letter_OEM.pdf`（1 页，117,097 字节，SHA-256 `15fbf4018edd6a64d07a7a90694706bbed164f176cf287aa1c8fe63816054411`）。A4 单页，10.5 pt，含期刊名斜体、日期、题名、作者信息、scope 段、三项声明段与签署块。
- 核验：源 Markdown 非表格行 PDF 缺失 0、关键 token 15/15、无 markdown 残留。110 dpi 1 页 read_image 目检无溢出裁切。门禁：gate_text FAIL 0 / WARN 0（3,655 字），writing-gate PASS（AI 率 8.9 low）。

## 四、质量门禁、日志与未改动项

- `paper_quality_gate.py` 16:30 复跑 PASS 100/100（创新性 40/40、学术性 30/30、论文质量 30/30）。
- 脚本、元数据与日志存 `_src/round021_thor/a_lane_stage6_20261227/oem_pkg/`：`make_v2_1_oem.py`、`verify_numbers_en_v2_1.py`、`build_submission_docx_thor_oem_v2_1.py`、`build_oem_supp_and_cover.py`、`render_oem_pkg_pages.py`、`v2_1_meta.json`、`submission_docx_v2_1_meta.json`、`supp_and_cover_meta.json`、`render_index.json` 与 `verify_numbers_v2_1_run.txt`、`build_submission_v2_1_log.txt`、`build_supp_cover_log.txt`、`render_pages_log.txt`、`paper_quality_gate_v2_1.txt` 及四份 gate_text 与 writing_gate 日志。
- 未改 `Manuscript_en_v2_OEM.md`、`Manuscript_en_v1_OEM.md`、`Appendix_en_v2_OEM.md`、`STROBE_checklist_en_v2.md`、`Cover_Letter_OEM.md`、`OEM_Submission_Manuscript_v2.docx` 与 `.pdf`、`GateA_proof_Manuscript_en_v2_OEM.docx` 与 `.pdf`、`GateA_proof_Appendix_en_v2_OEM.docx` 与 `.pdf`、`门A_逐页目检记录_en_v2_OEM.md`、`门C_机械检查记录_en_v2_OEM.md`、`对抗自审_en_v1_OEM.md` 与 `en_v2_OEM.md`、OEM 投稿检查记录文件、`目标刊推荐.md`、`figures/`、公开仓库、`投稿台账.md` 与 `_ops/submission-locks.json`。未投稿，未上锁，未推飞书。
- 下一步：将 v2.1 主稿、补充材料 PDF 与 Cover Letter 与相应门禁记录同步公开仓库（现仓库 manuscript/ 为 v2），核对 OEM ScholarOne 投稿账号与最新在投锁与投稿台账后，按官方须知上传主稿、Appendix、STROBE 清单、3 张 1200 dpi 图与 Cover Letter 并提交，取得稿号立即上锁、记投稿台账、同步看板 T-0086 并按手册推飞书一次。OEM 官网 2026-12-27 返回 403 的指南待官网复核项继续保留。
