# -*- coding: utf-8 -*-
"""THOR OEM A-lane stage 6: v2.1 micro-edit.

Source (frozen, read-only): 论文流水线/阶段3-B-THOR职业病监测审计/Manuscript_en_v2_OEM.md
Output: Manuscript_en_v2_1_OEM.md

Single-line change only: the Supplementary material line at the end of the figure
legends block names the two supplementary files with their source-Markdown
extensions (.md). For submission those files are supplied as PDF, so the two
extensions become .pdf. Token counts are unchanged (.md and .pdf each count as one
word token under the manuscript word-count rule), so all reported word counts
(abstract 246, Key messages 150, main text 3,141, combined 3,431) stay valid.
Nothing else changes: no number, table cell, reference or sentence.

Also computes a metadata JSON with hashes, the exact diff and word-count parity.
"""
import difflib
import hashlib
import json
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")

ROOT = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\阶段3-B-THOR职业病监测审计")
SRC = ROOT / "Manuscript_en_v2_OEM.md"
OUT = ROOT / "Manuscript_en_v2_1_OEM.md"
META = Path(__file__).resolve().parent / "v2_1_meta.json"

OLD_LINE = ("**Supplementary material.** Appendix Tables A1–A8 (Appendix_en_v2_OEM.md) "
            "and STROBE checklist (STROBE_checklist_en_v2.md).")
NEW_LINE = ("**Supplementary material.** Appendix Tables A1–A8 (Appendix_en_v2_OEM.pdf) "
            "and STROBE checklist (STROBE_checklist_en_v2.pdf).")


def sha(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


def wc(s: str) -> int:
    import re
    return len(re.findall(r"[A-Za-z0-9][A-Za-z0-9'’\-–—×−.%/]*|[ρτ]", s))


def counts(text: str):
    abstract = text.split("## Abstract")[1].split("**Keywords:**")[0]
    keymes = text.split("## Key messages")[1].split("## Introduction")[0]
    main = text.split("## Introduction")[1].split("## Conflict of interest")[0]
    out = []
    in_table = False
    for line in main.splitlines():
        s = line.strip()
        if s.startswith("**Table "):
            in_table = True
            continue
        if in_table:
            if s.startswith("|") or s.startswith("Note.") or s == "" or s.startswith("---|---") or s.startswith("**Table "):
                continue
            in_table = False
        if s.startswith("Note."):
            continue
        out.append(line)
    main_prose = "\n".join(out)
    legends = text.split("## Figure legends")[1]
    return {
        "abstract": wc(abstract),
        "key_messages": wc(keymes),
        "main_prose": wc(main_prose),
        "figure_legends": wc(legends),
        "main_plus_key_plus_legends": wc(main_prose) + wc(keymes) + wc(legends),
    }


def main():
    src_text = SRC.read_text(encoding="utf-8")
    n_lines = src_text.count("\n") + 1
    occurrences = src_text.count(OLD_LINE)
    if occurrences != 1:
        raise SystemExit(f"expected exactly 1 occurrence of OLD_LINE, got {occurrences}")
    new_text = src_text.replace(OLD_LINE, NEW_LINE)
    OUT.write_text(new_text, encoding="utf-8", newline="\n")

    diff = list(difflib.unified_diff(
        src_text.splitlines(), new_text.splitlines(),
        fromfile="Manuscript_en_v2_OEM.md", tofile="Manuscript_en_v2_1_OEM.md", lineterm=""))
    changed_lines = [i for i, l in enumerate(diff) if l.startswith(("+", "-")) and not l.startswith(("+++", "---"))]
    c_src, c_new = counts(src_text), counts(new_text)
    meta = {
        "source": str(SRC),
        "source_bytes": SRC.stat().st_size,
        "source_sha256": sha(SRC),
        "output": str(OUT),
        "output_bytes": OUT.stat().st_size,
        "output_sha256": sha(OUT),
        "source_lines": src_text.count("\n") + 1,
        "output_lines": new_text.count("\n") + 1,
        "diff": diff,
        "diff_changed_line_count": len(changed_lines),
        "counts_v2": c_src,
        "counts_v2_1": c_new,
        "word_counts_identical": c_src == c_new,
        "source_unchanged": sha(SRC) == "97921f17d11fbb3a39b760facef46ef9ed2bb163a23fcceee306bbe236299db5",
        "only_line_changed": sum(1 for a, b in zip(src_text.splitlines(), new_text.splitlines()) if a != b) == 1,
    }
    META.write_text(json.dumps(meta, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(json.dumps(meta, ensure_ascii=False, indent=1))
    ok = (meta["source_unchanged"] and meta["word_counts_identical"] and meta["only_line_changed"]
          and meta["source_lines"] == meta["output_lines"] and c_new == c_src)
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
