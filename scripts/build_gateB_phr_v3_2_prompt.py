# -*- coding: utf-8 -*-
"""Build Gate B v3.2 confirmation-review prompts for rejection-handling lane R-02
(PHR v3.2 revised submission manuscript, Public Health Reports, Public health methodology).

Vendors at v3.2 (at least 2, including at least 1 vendor that did NOT take part
in the v3.1 round; v3.1 used DeepSeek, ByteDance Seed and Zhipu GLM-5.3):
- deepseek (DeepSeek deepseek-v4-pro): MAIN ADVERSARIAL confirmation reviewer (v3.1 participant)
- qwen (Alibaba Qwen3.6-35B-A3B via SiliconFlow): NEW independent adversarial + verification reviewer (not in v3.1)
"""
import hashlib
import os

STAGE3 = r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\阶段3-B-THOR职业病监测审计"
MS = os.path.join(STAGE3, "Manuscript_en_v3.2_PHR.md")
OUT_DIR = STAGE3
EMAIL = "16263597@cumt.edu.cn"

COMMON_HEAD = r"""You are an external peer reviewer for Public Health Reports (PHR), the peer-reviewed journal of the Office of the U.S. Surgeon General and the U.S. Public Health Service (SAGE Publications), evaluating a manuscript submitted for the "Public health methodology" article type.

JOURNAL REQUIREMENTS (from the PHR author guidelines and journal scope, read 2026-12-29):
- Scope text: "The journal is peer-reviewed and publishes original research, reviews, and commentaries related to public health practice and methodology, public health law, and teaching at schools and programs of public health. ... The journal focuses on such topics as disease surveillance, infectious and chronic diseases, occupational disease and injury, immunization, health disparities, substance use disorders, tobacco use, and many other key and emerging public health concerns."
- Public health methodology: "Public health methodology manuscripts describe new or proposed applications of epidemiologic or other scientific methods (eg, surveillance, participatory research) to public health problems."
- Hard limits: structured abstract <= 250 words; main text (Introduction through Conclusions) <= 3,000 words; tables + figures <= 5 total; AMA Manual of Style 11th edition numbered references; STROBE checklist for observational studies; single-blind peer review; no submission or publication fee on the subscription route.
- The manuscript is a measurement audit of UK THOR respiratory (SWORD) and skin (EPIDERM) disease surveillance tables, 2019-2025. It is an aggregate-table audit and explicitly does not estimate incidence or causal effects.

GATE EVIDENCE SUPPLIED TO YOU (for verification; do not trust it blindly):
- Numeric reconciliation script verify_numbers_en_v3_2_PHR.py: 56 checks, 0 failures; main text 2,996 words; abstract 236 words; 6 keywords; 2 tables + 3 figures = 5 display items; 34 AMA references numbered 1-34 in first-appearance order, all cited; 4 PHR self-citations (refs 19-22: Andreychak 2024, Gold 2021, Khan 2023, Chehab 2026); main-text numeric tokens all matched the frozen number pool (0 unmatched).
- STROBE checklist STROBE_checklist_en_v3.2_PHR.md: 34 STROBE rows, 31 Reported and 3 marked N/A (6b no matched design, 14c no follow-up, 16c no relative-risk extrapolation); 76 line anchors checked against the v3.2 manuscript; 31/31 applicable rows reported (31/34 = 91.2% of all rows).
- Additional file 1 (Additional_file_1_PHR_v3.2.md, 64,799 bytes; Appendix_PHR_v3.2.md separate): Appendix Tables A1-A13, including A1 30 hashed inputs (29 THOR/PDF inputs downloaded 2026-12-27 plus iidb01.xlsx 409,796 bytes downloaded 2026-12-29, SHA-256 prefix 62dc59f5b3689b2d), A9 DWP IIDB external control 2015-2025, A10 Poisson Monte Carlo bands (200,000 draws, seed 20261229), A11 category contributions, A12 12-item public surveillance table audit checklist, A13 reusable audit functions.
- Gate A proof: GateA_proof_Manuscript_en_v3.2_PHR.docx/pdf, 16 pages, continuous line numbers 2-447 (446 line numbers), 2 table objects (15x5 and 12x5, 135 non-empty cells), all 16 pages visually inspected, PASS.
- writing-gate PASS (AI-rate 31.7 main text, low; no blocks, no warnings), paper_quality_gate PASS 100/100 (innovation 40, academic 30, quality 30), innovation self-assessment 37/40 (threshold for a resubmission target 36/40).
- Public repository: https://github.com/wangchengxuanjunhui/thor-resp-skin-surveillance-audit currently holds frozen v2.1 audit materials; the v3.0-v3.2 upgrade materials (IIDB control, uncertainty budget, checklist, v3.2 manuscript, supplementary appendices) are scheduled to be synced and checked by anonymous read-back immediately after this review round. Do not treat the pending sync itself as a manuscript defect; DO flag any statement in the manuscript about repository contents that is substantively inconsistent with a public repository of derived panels, scripts and outputs.

V3.2 CHANGES TO VERIFY (these were changed from v3.1 in response to the v3.1 Gate B re-review P1-I to P1-K and accepted low-cost P2 items; compare each against the v3.2 text and state VERIFIED / NOT VERIFIED / NEW ISSUE):
I. Limitations reporter-count wording: "annual reporter counts" changed to "complete annual reporter series", resolving the apparent conflict with Results reporting 339 SWORD and 100 EPIDERM reporters in 2024 against about 471 and 193 in 2015.
J. Methods data-source citation: "a 2025 conference abstract [32]" changed to "a 2025 conference abstract [31] and conference presentation [32]", so that ref 31 (Gittins, EPICOH 2025 abstract, Occup Environ Med 2025;82(Suppl 2):A109) and ref 32 (PEROSH 2025 conference presentation) are both listed with correct descriptors, matching Results use of [31] and [32,8].
K. Skin under-35 age sentence: rewritten to "the skin report's under-35 figures (30% women, 25% men) equal the 25-34 band, not the 16-34 band (THORS02: 55% and 38%)", aligning with Table 2 row 7 and Appendix Table A7 (report 30% and 25% equal the 25-34 band only; THORS02 16-34 combined is 55% and 38%).
P2 items applied in v3.2: SWORD annual series now includes 559 in 2024; citation order [23,25,30,28] changed to [23,25,28,30]; unsupported sentence "The checks take minutes" deleted; "not proved changes in measurement" changed to "not proven measurement changes"; two wording compressions with no change in numbers or meaning ("of the release" deleted; "across all 88 checked cells" changed to "across 88 checked cells") bring main text to 2,996 words.
Prior v3.1 items A-G (causal-adjacent wording and competing explanation; IIDB 10 series and priority definition; 42/542, 99,547.99, 243/268 and 4/10, 6/8 denominators; abstract scope and checklist boundary; Poisson approximation rationale; residual 1.19% decomposition; Table 2 THORR06 documented rounding residual and A7 mapping) should still be intact; spot-check them.

INSTRUCTIONS:
1. Answer the FOUR gate questions explicitly, each in 3-5 sentences:
   1. Contribution in one sentence: is it supported by the evidence actually shown?
   2. How much stronger is it than the simplest reasonable benchmark (e.g., reading the HSE annual table headline numbers directly, quoting the official modelled trend sentences, or treating the IIDB assessment series as a proxy for THOR), and does the main analysis contain the appropriate comparison?
   3. Do the conclusions exceed what the evidence supports (composition vs incidence/risk; reporting behaviour vs disease occurrence; the IIDB priority contrast; Poisson/Monte Carlo uncertainty bands; small differences such as 1 case, 22 cases, 18 suppressed cells; any causal or policy reading)? Are competing explanations handled adequately?
   4. Would Public Health Reports send it for review / accept it as Public health methodology (scope fit to disease surveillance, occupational disease and injury, public health practice and methodology; 3,000 words, 250-word abstract, 5 display items, AMA 11th, STROBE)? What would reviewers still demand?
2. Verify each v3.2 change I, J, K and the P2 items against the manuscript text and state VERIFIED / NOT VERIFIED / NEW ISSUE with the relevant sentence or number. Spot-check that prior A-G remain intact. State in one line whether v3.2 introduced any new inconsistency (word count, abstract, reference numbering, table note, percentages).
3. Check the manuscript against its own reported evidence and recompute key arithmetic yourself. Examples: 443/1,216-1 = -63.57%; 544/1,216-1 = -55.26%; 544/443-1 = +22.80%; 361/1,019-1 = -64.57%; 273/1,019-1 = -73.21%; 273/361-1 = -24.38%; 291/672 = 43.30% (367 to 76); 619/746 = 82.98% (876 to 257); 20/49 = 40.82% and 19/49 = 38.78%; 44 vs 43 cumulative; 590 vs 612 = -22 (3.6%); 326/612 = 53.27%; 4,870 to 2,970 = -39.01%; 2,265 to 2,095 = -7.51%; 1,680 to 550 = -67.26%; 590 + 22 = 612; 142.02 missing annual cases, 131.52 to 152.52, 0.13%-0.15% of 99,547.99; 42/542 with 2 unrecorded; 306/324 and 86/90; 164 vs 162 pneumoconiosis; 40 reconciliation items 27/3/2/1/7 = 40; 88 checked cells <= 0.33; word counts (2,996 main / 236 abstract); THORR06 deviations <=7 after removing Agent unknown across nine periods; 559/1,216-1 = -54.03%; 262/1,019-1 = -74.29%. Flag any number you cannot reconcile.
4. Do NOT invent literature, DOIs or numbers. If you cannot verify something from the text, say it is unverifiable rather than inventing a defect or a source.
5. List remaining problems as P0 (must fix before submission; fatal to credibility or journal acceptance), P1 (should fix; material weakness), P2 (optional improvement), each item tight and concrete with the manuscript line or number. If there is no P0, say explicitly "No P0 remains".
6. Finally give: Verdict = Accept / Minor revision / Major revision / Reject (before submission), whether "No P0 remains", and the top 3 concrete fixes (or state that no further mandatory fix is needed).

Keep the whole answer under 2000 words. Required structure:
## Answers to four gate questions
## Verification of v3.2 changes I-K and P2 items
## Problems (P0 / P1 / P2)
## Verdict
## Top 3 fixes"""

ROLE_HEAD = {
    "deepseek": """ROLE ASSIGNMENT: You are the MAIN ADVERSARIAL reviewer from DeepSeek (deepseek-v4-pro). You reviewed v3.0 and v3.1; this is the v3.2 confirmation re-review after minor fixes. Independently of any other reviewer, check whether P1-I, P1-J, P1-K and the P2 items actually landed, whether they introduced any new inconsistency or regression, and whether any fatal flaw remains in data definitions, the 2019-2020 cliff interpretation, the IIDB priority contrast, the Poisson/Monte Carlo uncertainty budget, the 22-case and 18-cell bounds, the engineered-stone dual values, reconciliation counts, or any statement that reads as causal, incidence-based or policy advocacy. Read the manuscript cold and judge it against Public Health Reports standards and the "Public health methodology" article type. Be concrete and terse; cite the manuscript line or number for every objection; do not invent literature or numbers. Respond in English.

""",
    "qwen": """ROLE ASSIGNMENT: You are the INDEPENDENT ADVERSARIAL + VERIFICATION reviewer from Alibaba (Qwen3.6-35B-A3B, called via SiliconFlow). You did NOT review v3.1 and have not seen any other reviewer's comments on it. Read this v3.2 manuscript cold. First recompute key arithmetic, percentages, table values, word counts, reference numbering and display-item counts from the text; check internal consistency among abstract, text, Tables 1-2, figure legends and supplementary pointers. Then attack the manuscript: does the measurement audit answer a question PHR readers care about; is the IIDB comparison informative or a category error; are the uncertainty bands and bounds correctly used and interpreted; is the 12-item checklist a genuine reusable contribution or a checklist of the obvious; does the manuscript meet PHR's Public health methodology definition, 3,000-word limit, 250-word abstract and 5 display-item cap; are the 4 PHR self-citations substantive. Then verify the v3.2 changes I-K and P2 items against the text. Cite the manuscript line or number for every objection; do not invent literature or numbers. Respond in English.

""",
}

MECHANISM_SENTENCE = (
    "The manuscript below is the English submission manuscript v3.2 for Public Health Reports "
    "(Article type: Public health methodology; target journal Public Health Reports; v3.2 is a minor "
    "revision of v3.1 after the Gate B re-review, implementing P1-I to P1-K and accepted P2 items; "
    "the manuscript retains the three substantive upgrades: DWP IIDB external administrative control, "
    "a 200,000-draw Poisson Monte Carlo uncertainty budget, and a reusable 12-item public surveillance "
    "table audit checklist). It has 2,996 words of main text, a 236-word structured abstract, 6 keywords, "
    "34 AMA 11th edition references (4 from PHR, refs 19-22), 2 tables and 3 figures. Author identity "
    "details are partly redacted for review. Be concrete, terse, and evidence-grounded; do not invent "
    "literature or numbers. Respond in English."
)


def build():
    ms = open(MS, encoding="utf-8").read()
    ms_bytes = open(MS, "rb").read()
    ms_prompt = ms.replace(EMAIL, "[corresponding author e-mail redacted for review]")
    print("manuscript", len(ms), "chars", len(ms_bytes), "bytes",
          "sha256", hashlib.sha256(ms_bytes).hexdigest(),
          "lines", ms.count("\n") + 1)
    print("email occurrences redacted from prompt copy:", ms.count(EMAIL))
    head = MECHANISM_SENTENCE + "\n\n" + COMMON_HEAD
    for role, role_head in ROLE_HEAD.items():
        prompt = (role_head + "\n" + head
                  + "\n\n--- MANUSCRIPT (English submission manuscript v3.2, Public Health Reports, Public health methodology) ---\n"
                  + ms_prompt)
        out = os.path.join(OUT_DIR, "gateB_phr_v3_2_prompt_%s.txt" % role)
        open(out, "w", encoding="utf-8", newline="\n").write(prompt)
        print(role, "prompt chars", len(prompt), "bytes", len(prompt.encode("utf-8")),
              "sha256", hashlib.sha256(prompt.encode("utf-8")).hexdigest(),
              "->", os.path.basename(out))


if __name__ == "__main__":
    build()
