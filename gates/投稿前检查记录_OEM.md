# 投稿前检查记录 · 阶段3-B-THOR职业病监测审计（OEM，v2 定稿）

> 日期：2026-12-27 ｜ 目标刊：Occupational and Environmental Medicine（OEM，BMJ Publishing Group，ISSN 1351-0711 / eISSN 1470-7926）｜ 稿件：`Manuscript_en_v2_OEM.md`（主文 3,141 词，含 Key messages 150 词与图注 140 词共 3,431 词，含节标题约 3,499 词；摘要 246 词；2 表 3 图 1200 dpi；33 条文献，含 12 条 OEM 本刊自引）
> 状态：B 车道已完成阶段 3 全部门禁并移交 A 车道，未投稿、未上锁、未改共享台账。

## 一、目标刊与在投锁复核

- 2026-12-27 14:40:24 读取 `_ops/submission-locks.json`（59 条锁，更新时间 2026-12-27T13:37:28）与 `投稿台账.md`（1,203 行），按 OEM、Occup Environ Med、oemed、oem.bmj、Safety and Health at Work、IJOMEH 检索，两处均 0 条命中，记录 `_cache/journal_lock_check_stage3.json`。
- 首选 OEM：SCIE、MEDLINE、PubMed Central、Scopus、Embase、CINAHL 收录；JCR 公卫 120/443 Q2，2025 IF 3.2，5 年 3.5；中科院 2025 医学 2 区（二手，待官网复核），新锐 2026 医学 2 区与公卫 2 区，非 Top，非预警。订阅许可 0 APC，可选 OA 3,760 英镑。接受率 13%，含外审首次决定中位 69 天。来源：`期刊登记表.md` 2026-12-27 行与官方页检索快照。
- 备选 Safety and Health at Work，保底 IJOMEH，详见 `目标刊推荐.md`。
- 官网 2026-12-27 `oem.bmj.com/pages/about` 与 `/pages/authors` 返回 Cloudflare 403，Aims & Scope 与格式口径采用 2026-12-27 检索快照并用 BMJ Author Hub 通用页交叉核对，标 A 车道投稿前官网复核。

## 二、Aims & Scope 原文逐条对应（scope 硬门槛）

OEM Aims & Scope 原文（2026-12-27 检索快照）：
> Occupational and Environmental Medicine is an international peer reviewed journal covering current developments in occupational and environmental health worldwide. Occupational and Environmental Medicine publishes high-quality research relating to the full range of chemical, physical, ergonomic, biological and psychosocial hazards in the workplace and to environmental contaminants and their health effects. The journal welcomes research aimed at improving the evidence-based practice of occupational and environmental research, including the development and application of novel biological and statistical techniques in addition to evaluation of interventions in controlling occupational and environmental risks.

| 维度 | Scope 原文条文 | 稿件对应位置 | 逐条判定 |
|---|---|---|---|
| 主题 | full range of chemical, physical, ergonomic, biological and psychosocial hazards in the workplace | Title；Introduction 第 1–2 段；Methods 数据来源段（SWORD 哮喘、粉尘与石棉相关疾病、EPIDERM 接触性皮炎与皮肤肿瘤）；Discussion 第 1 段 | 对口 |
| 研究类型 | high-quality research；improving the evidence-based practice of occupational and environmental research | Introduction 末段四问；Methods「Study design, data sources and reporting」与「Audit and reconciliation procedures」；Discussion「Implications for reporting and policy」四条建议与 Appendix Table A8 基准对照 | 对口 |
| 数据类型 | occupational and environmental health worldwide | Methods 第 1 段（12 份 THOR 表、四份 2026 报告、2015 质量报告、PEROSH 2025 幻灯，1998/1999–2025，大不列颠全国）；Results 全部小节 | 对口 |
| 方法 | development and application of novel biological and statistical techniques | Methods「Measurements and statistical analysis」（95% Poisson bands、对数线性趋势、类别贡献、留一类别、抑制审计、跨产品对账）；Results 与 Appendix Tables A2–A8 | 对口 |
| 地域 | international peer reviewed journal covering worldwide | Title 与 Methods 第 1 段（Great Britain 全国监测）；Discussion 与英国及国际工程石材证据对话 [16–23]；OEM 为国际刊且近年持续刊发 THOR/SWORD 论文 | 无地域限制，对口 |

## 三、Author Guidelines 硬项逐条核对

| 要求 | 口径 | 本稿落实 | 判定 |
|---|---|---|---|
| 文章类型 | Original research | 同 | 符合 |
| 正文词数 | ≤3,500 词 | 主文 3,141 词；含 Key messages 与图注 3,431 词；含节标题约 3,499 词，三种口径均 ≤3,500 | 符合 |
| 结构式摘要 | ≤250 词，Objectives、Methods、Results、Conclusions，不引文献 | 246 词，四小标题齐全，摘要内无引用 | 符合 |
| Key messages | 三标题 | What is already known about this subject? / What are the new findings? / How might this impact on policy or clinical practice in the foreseeable future? 150 词 | 符合 |
| 图表 | 表与图合计 ≤5 | 2 表 + 3 图 = 5 | 符合 |
| 图件 | 单独文件，≥300 dpi（line art 1200 dpi） | 1200 dpi PNG 与 TIFF，独立图文件，图注在正文末，verify_figures 9/9 通过 | 符合 |
| 参考文献 | Vancouver 编号制，≤40，前 3 作者 et al，附 DOI | 33 条，编号 1–33 连续且正文全部引用，25 条 DOI 经 Crossref 与 cite_batch 核验 | 符合 |
| 本刊自引 | ≥3 条 OEM 自身文章，近 5 年优先，实质引用 | 12 条 OEM 文章（2022–2026 年 11 条，2008 年 McNamee 1 条，2025 EPICOH 摘要 1 条），全部 DOI 核验并在正文实质引用 | 符合 |
| STROBE | 观察性研究必交，适用子项 Reported ≥95% | 31/31 适用子项 Reported（100%），3 项 N/A（6b、14c、16c）已在 Methods 写明 | 符合 |
| 声明 | 利益冲突、基金、数据可得性、伦理、作者贡献、AI 使用 | Conflict of interest、Study funding、Data availability statement、Ethics approval、Author contributions、Use of AI 齐备 | 符合 |
| 数据可得性 | 公开仓库匿名可回读 | GitHub 仓库 thor-resp-skin-surveillance-audit，匿名回读记录见 `public_repo_readback.json` | 符合 |
| 作者信息 | 姓名、单位、通讯邮箱、ORCID | Chengxuan Wang，中国矿业大学安全工程学院，16263597@cumt.edu.cn，ORCID 0009-0002-9609-2968 | 符合（英文投稿，不适用中文期刊署名规则） |

## 四、数字、引用与图片核验

- 数字对账：`verify_numbers_en_v2.py` 14 项检查 0 失败，正文与附录 0 个未匹配数字 token；说明见 `Numbers_traceability.md`。
- 参考文献：`参考文献核验_en_v1.json`，25 条 DOI Crossref 抓取全部可解析，`cite_batch` 25/25 ok，12 条 OEM 自引 `retraction_check` 全部 clear（clear 仅表示无注册撤稿通知，不等于证明有效）。非 DOI 的 HSE 与 PEROSH 官方来源 8 条单列并附 URL 与缓存哈希。PEROSH 幻灯与 EPICOH 摘要均在正文与文献中标注非同行评议或会议摘要性质。
- 图件：`verify_figures_thor_oem.py` 9 项检查 0 失败，三图 PNG/TIFF 均为 1200 dpi，尺寸 8567×3654、8574×3894、8574×3534，源 CSV 与清单哈希一致。
- 阶段 2 主分析 531 项断言 0 失败，独立复核 9,164 项断言 0 失败，40 项官方产品对账全部有处理说明。

## 五、门禁状态（v2 定稿）

| 门禁 | 结果 | 记录 |
|---|---|---|
| 门 A 逐页目检 | PASS，主稿 11 页 + 附录 8 页共 19 页逐页 `read_image`，无溢出乱码，文本检查 46/46 与 24/24 | `门A_逐页目检记录_en_v2_OEM.md` |
| 门 B 多厂商对抗审稿 | v1 三家（DeepSeek 对抗、智谱复核、Kimi K2.6 第三厂商）中 Kimi 提 2 项 P0；v2 已逐条修订并复评：DeepSeek v4-pro P0 none / Major revision，智谱 glm-4-flash P0 none / Accept，新厂商 ByteDance Seed P0 none / P1 none / Accept；P0_REMAINS 三家均 no | `对抗自审_en_v1_OEM.md`、`对抗自审_en_v2_OEM.md` |
| 门 C 机械检查 | PASS，最终文本 12 份 FAIL 0 / WARN 0 | `门C_机械检查记录_en_v2_OEM.md` |
| writing-gate | 主稿 PASS（AI 28.2 low），附录 PASS（47.8 low），STROBE PASS（57.9 low） | `writing_gate_记录_en_v2.md` |
| paper_quality_gate | 100/100 PASS（创新性 40、学术性 30、质量 30） | `Quality_gate_report.md` |
| 公开仓库匿名回读 | 见 `public_repo_readback.json` | 同左 |

## 六、风险与 A 车道待办

1. OEM 接受率 13%，DeepSeek v1 与 DeepSeek v2 均认为作为 Original research 贡献偏薄（borderline），Kimi v1 建议可能更适合 Short Report 或 Letter。已补 Appendix Table A8 基准对照、中性结论与 1200 dpi 图件，风险如实保留；A 车道可据备选刊规则决定是否改投 Safety and Health at Work。
2. OEM 官网 2026-12-27 Cloudflare 403，A 车道投稿前须以可访问网络复核 Aims & Scope 与 Author Guidelines（摘要词数、图表上限、参考文献上限、Key messages 三标题、图件分辨率与文件类型），如冲突先改格式再投。
3. OEM 中科院分区与 JCR 分区为登记表二手来源，A 车道投稿前按最新 JCR 与中科院表复核并补登 `期刊登记表.md`。
4. 本稿为描述性测量审计，不含因果识别；已在 Limitations 写明无病例级微数据、无报告医生数逐年序列、无人群分母与年龄标化率，且置信带为描述性泊松近似。
5. 本刊自引 12 条中 reference 24 为 EPICOH 会议摘要，正文已明确标注会议摘要；若编辑认为会议摘要不宜作自引，可由 A 车道改用其余 11 条中的任一条已有实质引用，计数仍满足 ≥3。
6. 可选：按 Kimi v1 P2 建议将公开仓库另存 Zenodo 或 Figshare 获取 DOI 并在 Data availability 补充；非投稿硬性要求。
