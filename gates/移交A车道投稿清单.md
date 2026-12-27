# 移交 A 车道投稿清单 · 阶段3-B-THOR职业病监测审计（v2 定稿）

> 日期：2026-12-27 ｜ 路线：B 车道（研究车道）完成阶段 0 至阶段 3 全部门禁，移交 A 车道投稿 ｜ 未投稿、未上锁、未改共享台账、锁、看板、PROGRESS.md、PENDING.md、期刊登记表。
> 候选：英国 HSE THOR 专科监测（SWORD 与 EPIDERM）2019–2025 测量审计（round-021 候选 1，阶段 1 实质自评 34/40，阶段 2 判 GO）。

## 一、目标刊与备选

- 首选：Occupational and Environmental Medicine（OEM，BMJ，ISSN 1351-0711 / eISSN 1470-7926）。SCIE、MEDLINE、PubMed Central、Scopus、Embase、CINAHL；JCR 公卫 120/443 Q2，2025 IF 3.2，5 年 3.5；中科院 2025 医学 2 区（二手，待官网复核），非 Top，非预警；订阅许可 0 APC，可选 OA 3,760 英镑；接受率 13%，含外审首次决定中位 69 天。
- 备选：Safety and Health at Work（Elsevier，SCIE+SSCI，JCR Q2 120/445，IF 3.2，APC 700 美元待官网复核）。
- 保底：International Journal of Occupational Medicine and Environmental Health（Noier Institute，SCIE，Q3 246/443，IF 2.0 二手，APC 约 883 美元待核）。
- 2026-12-27 14:40 锁快照 59 条与投稿台账 1,203 行按 OEM 及相关关键词检索 0 命中（`_cache/journal_lock_check_stage3.json`）。OEM 投稿前无需作者确认版面费（订阅路线 0 APC）。

## 二、交付文件（均在 `论文流水线/阶段3-B-THOR职业病监测审计/`）

| 文件 | 状态与内容 |
|---|---|
| `Manuscript_en_v2_OEM.md` | 定稿英文稿：主文 3,205 词；含 Key messages 150 词与图注 140 词共 3,495 词；摘要 247 词（Objectives/Methods/Results/Conclusions，无引用）；6 关键词；2 表 3 图；33 条文献含 12 条 OEM 本刊自引；STROBE 项 6b/14c/16c 标 N/A。 |
| `Appendix_en_v2_OEM.md` | Tables A1–A8：输入哈希清单、类别构成、年度序列、三年段与致因对账、国家抑制审计、稳健性与外部锚点、40 项官方产品对账、朴素读表 vs 审计对照。 |
| `STROBE_checklist_en_v2.md` | 31/31 适用子项 Reported（100%），3 项 N/A。 |
| `Cover_Letter_OEM.md` | 致编辑信，含 scope 契合与贡献陈述，作者信息与通讯邮箱。 |
| `figures/` | Figure1–3 各含 1200 dpi PNG 与 TIFF、源 CSV、`figure_sources.json`、`verify_figures_result.json`（9/9 通过）。 |
| `目标刊推荐.md`、`本刊自引检索与核验_OEM.md`、`本刊自引核验.json` | 选刊依据、Aims & Scope 五维对照、12 条自引 DOI 与引用位置。 |
| `创新性评估.md` | 实质自评 34/40。 |
| `门A_逐页目检记录_en_v2_OEM.md`、`GateA_proof_Manuscript_en_v2_OEM.pdf/.docx`、`GateA_proof_Appendix_en_v2_OEM.pdf/.docx` | 19 页逐页目检 PASS（主稿 11 页 + 附录 8 页）。 |
| `对抗自审_en_v1_OEM.md`、`对抗自审_en_v2_OEM.md`、`gateB_en_v{1,2}_*_raw.json` | 门 B 记录：v1 三家厂商（DeepSeek、智谱、Kimi K2.6），v2 三家复评（DeepSeek、智谱、新厂商 ByteDance Seed）。 |
| `门C_机械检查记录_en_v2_OEM.md` | 最终文本 9 份 gate_text FAIL 0 / WARN 0。 |
| `writing_gate_记录_en_v2.md` | 主稿、附录、STROBE 均 PASS，AI 率 low。 |
| `Numbers_traceability.md`、`verify_numbers_en_v2_result.json` | 14 项数字检查 0 失败、0 未匹配数字 token。 |
| `参考文献核验_en_v1.json` | 25 条 DOI Crossref 核验、cite_batch 25/25 ok、12 条自引 retraction_check clear。 |
| `Quality_gate_report.md` | `paper_quality_gate.py` 结果（创新性、学术性、质量合计）。 |
| `投稿前检查记录_OEM.md` | Aims & Scope 逐条对应、Author Guidelines 硬项、门禁状态与风险。 |
| `public_repo_readback.json` | 公开仓库 `https://github.com/wangchengxuanjunhui/thor-resp-skin-surveillance-audit` 匿名回读一致记录。 |

## 三、门禁汇总

| 门禁 | 结果 |
|---|---|
| 创新性 | 实质自评 34/40（阶段 1，已复制到阶段 3） |
| 阶段 2 数据 | 7 面板、主分析 531 项断言 0 失败、独立复核 9,164 项断言 0 失败、40 项对账全处理、10 项稳健性、5 组外部对照 |
| 门 A | PASS，19 页逐页 read_image |
| 门 B | v1 三家（DeepSeek 对抗、智谱复核、Kimi K2.6 第三厂商）；Kimi 提 2 项 P0，DeepSeek 与智谱 P0 none；v2 已逐条修订，DeepSeek 复审、智谱复核、新厂商 ByteDance Seed 复评：见 `对抗自审_en_v2_OEM.md` |
| 门 C | FAIL 0 / WARN 0 |
| writing-gate | 主稿、附录、STROBE 均 PASS（AI 率 low） |
| STROBE | 31/31 适用子项 100% |
| 数字对账 | 14/14 通过，0 未匹配数字 token |
| 图件 | 3 图 1200 dpi PNG/TIFF，9/9 验证通过 |
| 公开仓库 | 匿名 codeload 回读全文件 SHA-256 一致 |
| paper_quality_gate | 见 `Quality_gate_report.md` |

## 四、A 车道投稿前必做

1. 2026-12-27 OEM 官网 Cloudflare 403，投稿前用可访问网络复核 `oem.bmj.com/pages/about` 与 `/pages/authors` 的 Aims & Scope 与 Author Guidelines（主文 3,500 词口径、摘要 250 词、Key messages 三标题、图表上限 5、文献上限 40、图件 1200 dpi、Data availability、AI 声明），如有冲突先改格式再投。
2. 复核最新 JCR 与中科院分区，并在 `期刊登记表.md` 补登 OEM 2026-12-27 复核记录（B 车道按边界未改共享登记表）。
3. 将 Markdown 稿按 BMJ 投稿系统转 Word（顺序：Title page、Abstract、Key messages、Main text、Acknowledgements、Competing interests、Funding、References、Figure legends），上传三张 1200 dpi 图件（PNG/TIFF）与 STROBE、Cover Letter。
4. 可选：按 Kimi v1 P2 建议，将公开仓库在 Zenodo/Figshare 另存获取 DOI 并在 Data availability 补充。
5. 确认作者信息仅 Chengxuan Wang，单位、通讯邮箱 16263597@cumt.edu.cn、ORCID 0009-0002-9609-2968；英文投稿不适用中文期刊署名规则；无基金、无利益冲突。
6. 投稿拿到回执后按 `_ops/scripts/submission_lock.py add` 上锁并登记 `投稿台账.md`；B 车道不代做。
7. 若 OEM 退稿：按退稿改投规则先定备选刊 Safety and Health at Work，按其最新 Aims & Scope 与 Guide for Authors 实质升级后再投，不沿用本稿口径盲投。

## 五、未决与风险

- OEM 接受率 13%，DeepSeek v1 与 Kimi v1 均认为作为 Original research 贡献偏薄，建议数据 note 或短报告；已补 A8 基准对照与中性结论，但风险如实保留，是否改投备选刊由 A 车道按选刊规则与作者意愿决定。
- 本刊自引 12 条中 reference 24 为 EPICOH 会议摘要，正文已标会议摘要；若编辑不接受，可由 A 车道改用其余 11 条中的任一条，自引计数仍 ≥3。
- 非 DOI 官方来源 8 条（HSE 网页、报告、数据表、PEROSH 幻灯）按官网来源列，不适用 Crossref 核验；已在 `参考文献核验_en_v1.json` 单列并附 URL 与缓存哈希。
- 本次未投稿、未上锁、未记账、未推飞书。本轮运行结束，后续由 A 车道接管。
