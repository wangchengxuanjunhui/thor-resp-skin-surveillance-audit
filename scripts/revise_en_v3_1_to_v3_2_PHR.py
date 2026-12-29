# -*- coding: utf-8 -*-
"""Apply the v3.2 minor revision (Gate B v3.1 P1-I, P1-J, P1-K and low-cost P2 items)
to Manuscript_en_v3.1_PHR.md and write Manuscript_en_v3.2_PHR.md.

Every replacement is exact and asserted to occur exactly once.
Rewrites the front-matter word-count line from the measured counts using the
same word-count rules as verify_numbers_en_v3_1_PHR.py.
"""
import hashlib
import os
import re
import sys

sys.stdout.reconfigure(encoding="utf-8")
S3 = r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\阶段3-B-THOR职业病监测审计"
SRC = os.path.join(S3, "Manuscript_en_v3.1_PHR.md")
DST = os.path.join(S3, "Manuscript_en_v3.2_PHR.md")

b = open(SRC, "rb").read()
src_sha = hashlib.sha256(b).hexdigest()
doc = b.decode("utf-8").replace("\r\n", "\n")
orig = doc


def wc(t):
    return len([w for w in re.split(r"\s+", re.sub(r"\[[0-9,\-–—]+\]", " ", t).strip())
                if re.search(r"[A-Za-z0-9]", w)])


REPL = []


def rep(old, new, label):
    REPL.append((old, new, label))


# --- P1-J: Methods data sources must name the 2025 conference abstract [31] and presentation [32]
rep(
    "the data-sources page [1] and a 2025 conference abstract [32].",
    "the data-sources page [1], a 2025 conference abstract [31] and conference presentation [32].",
    "P1-J [31]/[32] data sources",
)

# --- P1-I: Limitations reporter counts wording (complete series, not annual counts)
rep(
    "no case-level microdata, annual reporter counts, catchment denominators",
    "no case-level microdata, complete annual reporter series, catchment denominators",
    "P1-I reporter series wording",
)

# --- P1-K: skin under-35 age sentence clarified (25–34 band, not 16–34 band)
rep(
    "the skin report's 30% (women) and 25% (men) under 35 match only the 25–34 band (THORS02; ages 16–34: 55% and 38%).",
    "the skin report's under-35 figures (30% women, 25% men) equal the 25–34 band, not the 16–34 band (THORS02: 55% and 38%).",
    "P1-K skin age sentence",
)

# --- P2: add SWORD 2024 count (559) to the annual series sentence
rep(
    "649 in 2023 and 544 in 2025",
    "649 in 2023, 559 in 2024 and 544 in 2025",
    "P2 SWORD 2024 559",
)

# --- P2: ascending citation order [23,25,28,30]
rep(
    "[23,25,30,28]",
    "[23,25,28,30]",
    "P2 citation order",
)

# --- P2: drop unsupported time claim "take minutes" (saves 3 words)
rep(
    "The checks take minutes and expose the measurement choices",
    "The checks expose the measurement choices",
    "P2 drop take-minutes claim",
)

# --- P2: wording "not proved changes in measurement" -> "not proven measurement changes"
rep(
    "not proved changes in measurement",
    "not proven measurement changes",
    "P2 proven wording",
)

# --- word-budget trims (no numbers, no claims changed)
rep(
    "We therefore conducted a measurement audit of the release.",
    "We therefore conducted a measurement audit.",
    "trim release word",
)
rep(
    "across all 88 checked cells",
    "across 88 checked cells",
    "trim all word",
)

for old, new, label in REPL:
    n = doc.count(old)
    if n != 1:
        print(f"REPLACEMENT FAILED [{label}]: occurrences={n}")
        print("OLD:", old[:180])
        sys.exit(1)
    print(f"delta {wc(new) - wc(old):+4d}  [{label}]")
    doc = doc.replace(old, new)

# ---------- measure word counts (same rule as verify_numbers_en_v3_1_PHR.py)
abstract = doc.split("## Abstract", 1)[1].split("**Keywords:**", 1)[0]
main = doc.split("## Introduction", 1)[1].split("## Conflict of interest", 1)[0]
main_noh = "\n".join(l for l in main.splitlines() if not l.strip().startswith("#"))
main_w = len([w for w in re.split(r"\s+", re.sub(r"\[[0-9,\-–—]+\]", " ", main_noh).strip())
              if re.search(r"[A-Za-z0-9]", w)])
abs_clean = re.sub(r"\*\*|:", " ", abstract)
abs_w = len([w for w in re.split(r"\s+", abs_clean.strip()) if re.search(r"[A-Za-z0-9]", w)])

new_line = (f"**Word count:** {main_w:,} words main text (Introduction through Conclusions, "
            f"excluding section headings, abstract, references, tables and figure legends); "
            f"abstract {abs_w} words")
doc, n_sub = re.subn(r"\*\*Word count:\*\*[^\n]*", new_line, doc, count=1)
assert n_sub == 1, "front matter word count line not found"

assert main_w <= 3000, f"main words {main_w} > 3000"
assert abs_w <= 250, f"abstract words {abs_w} > 250"
assert doc.count("\n") == orig.count("\n"), "line count changed"

out = doc.replace("\n", "\r\n").encode("utf-8")
open(DST, "wb").write(out)
dst_sha = hashlib.sha256(out).hexdigest()
print("src_sha", src_sha)
print("wrote", DST)
print("dst_sha", dst_sha)
print("bytes", len(out), "chars", len(doc), "lines", doc.count("\n") + 1)
print("main_words", main_w, "abstract_words", abs_w)
print("limits: main<=3000", main_w <= 3000, "abstract<=250", abs_w <= 250)
print("replacements applied:", len(REPL))
