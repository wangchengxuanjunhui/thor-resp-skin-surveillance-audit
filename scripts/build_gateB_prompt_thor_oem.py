# -*- coding: utf-8 -*-
"""Build Gate B v1 independent review prompts (DeepSeek adversarial, Zhipu verification, Kimi third vendor)."""
import hashlib
from pathlib import Path

S3 = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\阶段3-B-THOR职业病监测审计")
OUT = Path(__file__).resolve().parent
MS = S3 / "Manuscript_en_v1_OEM.md"
APPX = S3 / "Appendix_en_v1_OEM.md"
EMAIL = "16263597@cumt.edu.cn"

COMMON = """You are a peer reviewer conducting a Gate B independent review for Occupational and Environmental Medicine \
(OEM; BMJ Publishing Group; ISSN 1351-0711 / eISSN 1470-7926; SCIE, MEDLINE, PubMed Central, Scopus, Embase, CINAHL; \
JCR Public, Environmental & Occupational Health Q2 120/443, 2025 IF 3.2, 5-year 3.5; Chinese Academy of Sciences 2025 \
Medicine Zone 2 (secondary source, to be rechecked), non-Top; subscription licence with 0 APC, optional OA GBP 3,760; \
acceptance rate 13%; median first decision with external review 69 days). OEM Aims & Scope states: "Occupational and \
Environmental Medicine is an international peer reviewed journal covering current developments in occupational and \
environmental health worldwide. Occupational and Environmental Medicine publishes high-quality research relating to \
the full range of chemical, physical, ergonomic, biological and psychosocial hazards in the workplace and to \
environmental contaminants and their health effects. The journal welcomes research aimed at improving the \
evidence-based practice of occupational and environmental research, including the development and application of novel \
biological and statistical techniques in addition to evaluation of interventions in controlling occupational and \
environmental risks." OEM Original research limits (from a 2026-12-27 search snapshot; OEM website returned \
Cloudflare 403 that day and BMJ Author Hub generic pages were used for cross-check): main text no more than 3,500 \
words (excluding title page, abstract, tables, acknowledgements, contributions, references); structured abstract no \
more than 250 words (Objectives, Methods, Results, Conclusions) without references; Key messages box with three \
headings (What is already known about this subject? / What are the new findings? / How might this impact on policy or \
clinical practice in the foreseeable future?); up to 5 tables plus figures; Vancouver numbered references up to 40; \
STROBE checklist required for observational studies; figures as separate files at >=300 dpi (line art 1200 dpi; this \
manuscript prepares 600 dpi). The manuscript is a cross-sectional measurement audit of the 19 November 2026 UK HSE \
THOR specialist surveillance tables for work-related respiratory (SWORD) and skin (EPIDERM) disease, 2019-2025. It is \
descriptive and makes no causal claims. Author identity details are partly redacted for review. Be concrete, terse \
and evidence-grounded. Do not invent literature, numbers, DOIs or reviewer opinions. Respond in English.

"""
FOUR_QUESTIONS = """Answer ALL FOUR questions explicitly, each under its own heading:
Q1. In one sentence, what is the paper's contribution?
Q2. How much better is the paper than the dumbest reasonable benchmark (reading the official HSE THOR annual tables \
and the official statistical reports directly, or citing the Gittins et al. conference abstract)? Does the main table \
give the comparison? Is the stated contribution substantive or only a data-quality checklist?
Q3. Does the strength of the conclusions exceed the evidence? Point to specific sentences if yes.
Q4. Would Occupational and Environmental Medicine accept this kind of paper (scope fit, study type, data type, \
method, geography)? Give a judgement: clear fit / borderline / not fit, with reasons.

Then provide:
- A severity-classified list of issues: P0 (must fix before submission), P1 (major revision), P2 (minor). For each \
issue give a short title, the location (section/line/table), the problem, and a concrete suggested fix. If you find \
no P0, say "P0: none" explicitly.
- Your overall recommendation: Accept / Minor revision / Major revision / Reject.
- A final line exactly in this format: "P0_REMAINS: yes" or "P0_REMAINS: no".
"""

ROLE_ADV = """ROLE: ADVERSARIAL REVIEWER. Your job is to attack the manuscript's main claims, data descriptions, \
arithmetic, interpretation, journal fit and format compliance. Focus on: (1) whether the descriptive measurement \
audit is a sufficient contribution for OEM; (2) whether the 2019-2020 cliff and post-2020 divergence are interpreted \
causally or over-interpreted; (3) the Poisson log-ratio confidence bands and unadjusted log-linear trends; (4) the \
November 2026 non-malignant pleural disease coding revision and the 2019 asthma-agent rule; (5) the dual engineered \
stone counts (20 vs 19, 44 vs 43, 40.82% vs 38.78%); (6) the THORS06 sum gap (-22); (7) country suppression; \
(8) word count, abstract, Key messages, display items, references and STROBE.
"""

ROLE_VERIFY = """ROLE: VERIFICATION REVIEWER. Verify factual, arithmetic and reporting integrity: check that the \
abstract, main text, Tables 1-2, figure legends, Appendix Tables A1-A7 and STROBE checklist are mutually consistent; \
check annual counts, percentage changes and intervals, category contributions, sex/country/age values, three-year \
top-five values, per-case agent factors, THORS06 sum 590 vs 612, silicosis counts, reconciliation item counts \
(27/3/2/1/7 of 40) and reference numbering/self-citations (12 OEM references). Check OEM format compliance (main text \
<=3,500 words; abstract <=250; Key messages 3 headings; <=5 display items; <=40 references; STROBE coverage). Then \
answer the four questions and list any blocking (P0), major (P1) and minor (P2) issues you can substantiate.
"""


def main():
    ms = MS.read_text(encoding="utf-8").replace(EMAIL, "[email redacted for review]")
    app = APPX.read_text(encoding="utf-8").replace(EMAIL, "[email redacted for review]")
    for key, role in [("deepseek", ROLE_ADV), ("zhipu", ROLE_VERIFY), ("kimi", ROLE_ADV + "\nROLE: THIRD-VENDOR INDEPENDENT REVIEWER (attack and verify).\n")]:
        prompt = (COMMON + "\n" + role + "\n" + FOUR_QUESTIONS + "\n\n=== MANUSCRIPT ===\n" + ms
                  + "\n\n=== APPENDIX ===\n" + app + "\n")
        p = OUT / f"gateB_en_v1_prompt_{key}.txt"
        p.write_text(prompt, encoding="utf-8")
        print(key, len(prompt), "chars", hashlib.sha256(prompt.encode("utf-8")).hexdigest()[:16])


if __name__ == "__main__":
    main()
