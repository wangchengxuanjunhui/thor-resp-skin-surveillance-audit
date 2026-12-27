# -*- coding: utf-8 -*-
"""THOR OEM A-lane stage 6: Word/PDF submission versions of the supplementary files
and the cover letter.

Inputs (frozen, read-only):
  Appendix_en_v2_OEM.md   -> Appendix_en_v2_OEM.docx / .pdf
  STROBE_checklist_en_v2.md -> STROBE_checklist_en_v2.docx / .pdf
  Cover_Letter_OEM.md     -> Cover_Letter_OEM.docx / .pdf

No word, number, table cell or sentence of the Markdown sources is changed; the
builders only lay them out as A4 Word documents (Times New Roman, page footer) and
convert to PDF through Word COM. A meta JSON records hashes, parity checks and page
counts for each output.
"""
import datetime
import hashlib
import json
import re
import sys
from pathlib import Path

import win32com.client as win32
from docx import Document
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor
import pymupdf

sys.stdout.reconfigure(encoding="utf-8")

ROOT = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\阶段3-B-THOR职业病监测审计")
PKG = Path(__file__).resolve().parent
FONT = "Times New Roman"

SRC_APP = ROOT / "Appendix_en_v2_OEM.md"
OUT_APP_DOCX = ROOT / "Appendix_en_v2_OEM.docx"
OUT_APP_PDF = ROOT / "Appendix_en_v2_OEM.pdf"

SRC_STROBE = ROOT / "STROBE_checklist_en_v2.md"
OUT_STROBE_DOCX = ROOT / "STROBE_checklist_en_v2.docx"
OUT_STROBE_PDF = ROOT / "STROBE_checklist_en_v2.pdf"

SRC_COVER = ROOT / "Cover_Letter_OEM.md"
OUT_COVER_DOCX = ROOT / "Cover_Letter_OEM.docx"
OUT_COVER_PDF = ROOT / "Cover_Letter_OEM.pdf"

META_JSON = PKG / "supp_and_cover_meta.json"


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def nows(s: str) -> str:
    return "".join(s.split())


def set_run_font(run, size=11, bold=False, italic=False):
    run.font.name = FONT
    run.font.size = Pt(size)
    run.bold = bold
    run.italic = italic
    rPr = run._element.get_or_add_rPr()
    rFonts = rPr.find(qn("w:rFonts"))
    if rFonts is None:
        rFonts = OxmlElement("w:rFonts")
        rPr.insert(0, rFonts)
    for attr in ("w:ascii", "w:hAnsi", "w:eastAsia", "w:cs"):
        rFonts.set(qn(attr), FONT)


def add_rich(par, text, size=11, base_bold=False, base_italic=False):
    """**bold** and *italic* inline markup; backticks are removed."""
    text = text.replace("`", "")
    tokens = re.split(r"(\*\*.+?\*\*|\*[^*]+?\*)", text)
    for tok in tokens:
        if not tok:
            continue
        if tok.startswith("**") and tok.endswith("**") and len(tok) > 4:
            r = par.add_run(tok[2:-2])
            set_run_font(r, size=size, bold=True, italic=base_italic)
        elif tok.startswith("*") and tok.endswith("*") and len(tok) > 2:
            r = par.add_run(tok[1:-1])
            set_run_font(r, size=size, bold=base_bold, italic=True)
        else:
            r = par.add_run(tok)
            set_run_font(r, size=size, bold=base_bold, italic=base_italic)
    return par


def paragraph(doc, text, size=11, bold=False, italic=False, align=WD_ALIGN_PARAGRAPH.LEFT,
              before=0, after=5, line=1.12, left_indent=None, hanging=None,
              keep_next=False, keep_together=False, page_break_before=False):
    p = doc.add_paragraph()
    p.alignment = align
    pf = p.paragraph_format
    pf.space_before = Pt(before)
    pf.space_after = Pt(after)
    pf.line_spacing = line
    if left_indent is not None:
        pf.left_indent = Cm(left_indent)
    if hanging is not None:
        pf.first_line_indent = Cm(-hanging)
    pf.keep_with_next = keep_next
    pf.keep_together = keep_together
    pf.page_break_before = page_break_before
    if text:
        add_rich(p, text, size=size, base_bold=bold, base_italic=italic)
    return p


def add_page_number_footer(section):
    footer = section.footer
    p = footer.paragraphs[0] if footer.paragraphs else footer.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r1 = p.add_run("Page ")
    set_run_font(r1, size=9)
    for instr in ("PAGE", "NUMPAGES"):
        f1 = OxmlElement("w:fldChar"); f1.set(qn("w:fldCharType"), "begin")
        it = OxmlElement("w:instrText"); it.set(qn("xml:space"), "preserve"); it.text = f" {instr} "
        f2 = OxmlElement("w:fldChar"); f2.set(qn("w:fldCharType"), "end")
        r = p.add_run(); set_run_font(r, size=9)
        r._r.append(f1); r._r.append(it); r._r.append(f2)
        if instr == "PAGE":
            rm = p.add_run(" of "); set_run_font(rm, size=9)


def set_cell_borders(cell, sz=4, color="000000"):
    tcPr = cell._tc.get_or_add_tcPr()
    tcB = tcPr.find(qn("w:tcBorders"))
    if tcB is None:
        tcB = OxmlElement("w:tcBorders")
        tcPr.append(tcB)
    for edge in ("top", "left", "bottom", "right"):
        el = tcB.find(qn("w:" + edge))
        if el is None:
            el = OxmlElement("w:" + edge)
            tcB.append(el)
        el.set(qn("w:val"), "single")
        el.set(qn("w:sz"), str(sz))
        el.set(qn("w:space"), "0")
        el.set(qn("w:color"), color)


def set_cell_shading(cell, fill="F2F2F2"):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:val"), "clear")
    shd.set(qn("w:color"), "auto")
    shd.set(qn("w:fill"), fill)
    tcPr.append(shd)


def set_row_cant_split(row):
    trPr = row._tr.get_or_add_trPr()
    trPr.append(OxmlElement("w:cantSplit"))


def set_row_header(row):
    trPr = row._tr.get_or_add_trPr()
    trPr.append(OxmlElement("w:tblHeader"))


def set_cell_margins(table, top=20, bottom=20, left=40, right=40):
    tblPr = table._tbl.tblPr
    mar = OxmlElement("w:tblCellMar")
    for k, v in (("top", top), ("left", left), ("bottom", bottom), ("right", right)):
        el = OxmlElement("w:" + k)
        el.set(qn("w:w"), str(v))
        el.set(qn("w:type"), "dxa")
        mar.append(el)
    tblPr.append(mar)


def parse_alignment(sep_line):
    cells = [c.strip() for c in sep_line.strip().strip("|").split("|")]
    out = []
    for c in cells:
        if c.startswith(":") and c.endswith(":"):
            out.append(WD_ALIGN_PARAGRAPH.CENTER)
        elif c.endswith(":"):
            out.append(WD_ALIGN_PARAGRAPH.RIGHT)
        else:
            out.append(WD_ALIGN_PARAGRAPH.LEFT)
    return out


def set_fixed_widths(table, widths_cm):
    table.autofit = False
    tblPr = table._tbl.tblPr
    layout = OxmlElement("w:tblLayout")
    layout.set(qn("w:type"), "fixed")
    tblPr.append(layout)
    for j, w in enumerate(widths_cm):
        col = table.columns[j]
        col.width = Cm(w)
        for cell in col.cells:
            cell.width = Cm(w)


def add_table(doc, raw_lines, tno, cell_pt=8, widths=None, margins=(20, 20, 40, 40)):
    rows_raw = []
    for ln in raw_lines:
        s = ln.strip()
        if s.startswith("|") and s.endswith("|"):
            s = s[1:-1]
        rows_raw.append([c.strip() for c in s.split("|")])
    header = rows_raw[0]
    aligns = parse_alignment(raw_lines[1])
    body = rows_raw[2:]
    ncol = len(header)
    for r in body:
        if len(r) != ncol:
            raise ValueError(f"table {tno}: column mismatch ({len(r)} != {ncol}): {r}")
    table = doc.add_table(rows=1 + len(body), cols=ncol)
    table.style = "Table Grid"
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    table.autofit = True
    set_cell_margins(table, top=margins[0], bottom=margins[1], left=margins[2], right=margins[3])
    if widths:
        set_fixed_widths(table, widths)
    hdr = table.rows[0]
    set_row_header(hdr)
    set_row_cant_split(hdr)
    for j, txt in enumerate(header):
        cell = hdr.cells[j]
        cell.text = ""
        p = cell.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.space_before = Pt(0)
        p.paragraph_format.space_after = Pt(0)
        p.paragraph_format.line_spacing = 1.0
        add_rich(p, txt, size=cell_pt, base_bold=True)
        set_cell_borders(cell)
        set_cell_shading(cell)
    for i, row_vals in enumerate(body, start=1):
        row = table.rows[i]
        set_row_cant_split(row)
        for j, txt in enumerate(row_vals):
            cell = row.cells[j]
            cell.text = ""
            p = cell.paragraphs[0]
            p.alignment = aligns[j] if j < len(aligns) else WD_ALIGN_PARAGRAPH.LEFT
            p.paragraph_format.space_before = Pt(0)
            p.paragraph_format.space_after = Pt(0)
            p.paragraph_format.line_spacing = 1.0
            add_rich(p, txt, size=cell_pt)
            set_cell_borders(cell)
    # spacer
    sp = doc.add_paragraph()
    sp.paragraph_format.space_before = Pt(0)
    sp.paragraph_format.space_after = Pt(0)
    sp.paragraph_format.line_spacing = 1.0
    r = sp.add_run("")
    set_run_font(r, size=6)
    return table


def parse_blocks(text: str):
    lines = text.splitlines()
    blocks = []
    i, n = 0, len(lines)
    while i < n:
        ln = lines[i]
        s = ln.strip()
        if not s:
            i += 1
            continue
        if s.startswith("|"):
            tbl = []
            while i < n and lines[i].strip().startswith("|"):
                tbl.append(lines[i].strip())
                i += 1
            blocks.append(("table", tbl))
            continue
        if s.startswith("### "):
            blocks.append(("h3", s[4:].strip())); i += 1; continue
        if s.startswith("## "):
            blocks.append(("h2", s[3:].strip())); i += 1; continue
        if s.startswith("# "):
            blocks.append(("title", s[2:].strip())); i += 1; continue
        if s.startswith("> "):
            blocks.append(("quote", s[2:].strip())); i += 1; continue
        if s.startswith("- "):
            blocks.append(("bullet", "• " + s[2:])); i += 1; continue
        if re.match(r"^\d+\.\s", s):
            blocks.append(("refitem", s)); i += 1; continue
        para_lines = [s]
        i += 1
        while i < n:
            ns = lines[i].strip()
            if not ns or ns.startswith("|") or ns.startswith("#"):
                break
            para_lines.append(ns)
            i += 1
        blocks.append(("p", " ".join(para_lines)))
    return blocks


def new_doc():
    doc = Document()
    sec = doc.sections[0]
    sec.page_width = Cm(21.0)
    sec.page_height = Cm(29.7)
    sec.top_margin = Cm(2.2)
    sec.bottom_margin = Cm(2.2)
    sec.left_margin = Cm(2.2)
    sec.right_margin = Cm(2.2)
    add_page_number_footer(sec)
    st = doc.styles["Normal"]
    st.font.name = FONT
    st.font.size = Pt(11)
    return doc


def build_appendix():
    text = SRC_APP.read_text(encoding="utf-8")
    blocks = parse_blocks(text)
    doc = new_doc()
    counts = {"title": 0, "h2": 0, "h3": 0, "p": 0, "table": 0}
    tno = 0
    for kind, val in blocks:
        counts[kind] += 1
        if kind == "title":
            paragraph(doc, val, size=14.5, bold=True, before=0, after=8, line=1.05, keep_next=True)
        elif kind == "h2":
            paragraph(doc, val, size=12.5, bold=True, before=11, after=4, line=1.05, keep_next=True)
        elif kind == "h3":
            paragraph(doc, val, size=11, bold=True, before=8, after=3, line=1.05, keep_next=True)
        elif kind == "p":
            s = val
            if s.startswith("Note."):
                paragraph(doc, s, size=9, before=2, after=7, line=1.07, keep_together=True)
            elif s.startswith("**") and s.endswith("**"):
                paragraph(doc, s, size=10.5, bold=True, before=5, after=3, line=1.08, keep_next=True)
            else:
                paragraph(doc, s, size=10.5, before=0, after=5, line=1.12)
        elif kind == "table":
            tno += 1
            add_table(doc, val, tno, cell_pt=7, margins=(10, 10, 25, 25))
    doc.core_properties.title = "Supplementary Appendix - Measurement audit of the UK THOR specialist surveillance tables (OEM submission)"
    doc.core_properties.author = "Chengxuan Wang"
    doc.save(str(OUT_APP_DOCX))
    return counts


def build_strobe():
    text = SRC_STROBE.read_text(encoding="utf-8")
    blocks = parse_blocks(text)
    doc = new_doc()
    sec = doc.sections[0]
    sec.left_margin = Cm(2.0)
    sec.right_margin = Cm(2.0)
    counts = {"title": 0, "h2": 0, "quote": 0, "p": 0, "table": 0}
    tno = 0
    for kind, val in blocks:
        counts[kind] += 1
        if kind == "title":
            paragraph(doc, val, size=14, bold=True, before=0, after=8, line=1.05, keep_next=True)
        elif kind == "h2":
            paragraph(doc, val, size=12.5, bold=True, before=11, after=4, line=1.05, keep_next=True,
                      page_break_before=(val.strip() == "Summary"))
        elif kind == "quote":
            paragraph(doc, val, size=9.5, before=0, after=4, line=1.1, keep_together=True)
        elif kind == "p":
            paragraph(doc, val, size=9.5, before=4, after=4, line=1.1)
        elif kind == "table":
            tno += 1
            if tno == 1:
                widths = [1.0, 4.1, 2.7, 1.5, 7.7]
                add_table(doc, val, tno, cell_pt=7.5, widths=widths, margins=(14, 14, 30, 30))
            else:
                add_table(doc, val, tno, cell_pt=8, widths=[4.6, 9.2, 3.2], margins=(16, 16, 34, 34))
    doc.core_properties.title = "STROBE checklist - Manuscript_en_v2_OEM.md (OEM submission)"
    doc.core_properties.author = "Chengxuan Wang"
    doc.save(str(OUT_STROBE_DOCX))
    return counts


def build_cover():
    lines = SRC_COVER.read_text(encoding="utf-8").splitlines()
    doc = new_doc()
    sec = doc.sections[0]
    sec.top_margin = Cm(2.0); sec.bottom_margin = Cm(2.0)
    sec.left_margin = Cm(2.1); sec.right_margin = Cm(2.1)
    body = 10.5
    n_para = 0
    for ln in lines:
        s = ln.strip()
        if not s:
            continue
        n_para += 1
        if s.startswith("# "):
            paragraph(doc, s[2:].strip(), size=15, bold=True, before=0, after=8, line=1.05, keep_next=True)
        elif s.startswith("**") and s.endswith("**") and s.count("**") == 2:
            paragraph(doc, s, size=body, before=1, after=3, line=1.08)
        elif s == "Dear Editors,":
            paragraph(doc, s, size=body, before=6, after=4, line=1.1)
        elif s.startswith("**Why the paper fits") or s.startswith("**What the paper adds") or s.startswith("**Declarations"):
            paragraph(doc, s, size=body, before=4, after=4, line=1.1)
        elif s.startswith("Yours sincerely"):
            paragraph(doc, s, size=body, before=6, after=4, line=1.1)
        elif s.startswith("Chengxuan Wang") or s.startswith("School of Safety") or s.startswith("E-mail:") or s.startswith("ORCID:"):
            paragraph(doc, s, size=body, before=0, after=1, line=1.05)
        else:
            paragraph(doc, s, size=body, before=0, after=4.5, line=1.1)
    doc.core_properties.title = "Cover Letter - THOR surveillance measurement audit (Occupational and Environmental Medicine)"
    doc.core_properties.author = "Chengxuan Wang"
    doc.save(str(OUT_COVER_DOCX))
    return {"paragraphs": n_para}


def convert_to_pdf(src: Path, dst: Path):
    word = win32.DispatchEx("Word.Application")
    word.Visible = False
    word.DisplayAlerts = 0
    try:
        d = word.Documents.Open(str(src), ReadOnly=True, AddToRecentFiles=False)
        d.ExportAsFixedFormat(str(dst), 17)
        pages = d.ComputeStatistics(2)
        d.Close(False)
    finally:
        word.Quit()
    return int(pages)


def pdf_text(pdf: Path):
    d = pymupdf.open(str(pdf))
    raw = "\n".join(pg.get_text() for pg in d)
    n = len(d)
    d.close()
    raw = re.sub(r"Page \d+ of \d+", "", raw)
    return raw, n


def md_lines_for_parity(text: str):
    out = []
    for ln in text.splitlines():
        s = ln.strip()
        if not s or s.startswith("|"):
            continue
        for pref in ("### ", "## ", "# ", "> ", "- "):
            if s.startswith(pref):
                s = s[len(pref):]
                break
        s = s.replace("**", "").replace("`", "")
        # italic stars in the cover letter only
        s = re.sub(r"\*([^*]+?)\*", r"\1", s)
        out.append(s)
    return out


def table_parity(md_text: str, docx_path: Path):
    blocks = parse_blocks(md_text)
    md_tabs = []
    for kind, val in blocks:
        if kind == "table":
            rows = []
            for ln in val:
                x = ln.strip()
                if x.startswith("|") and x.endswith("|"):
                    x = x[1:-1]
                rows.append([c.strip().replace("**", "").replace("`", "") for c in x.split("|")])
            md_tabs.append((rows[0], rows[2:]))
    dd = Document(str(docx_path))
    docx_tabs = [[[c.text.strip() for c in row.cells] for row in t.rows] for t in dd.tables]
    ok = len(md_tabs) == len(docx_tabs)
    detail = []
    for idx in range(min(len(md_tabs), len(docx_tabs))):
        header, body = md_tabs[idx]
        exp = [header] + body
        got = docx_tabs[idx]
        m = len(got) == len(exp) and all(len(a) == len(b) for a, b in zip(got, exp))
        if m:
            for a, b in zip(got, exp):
                for x, y in zip(a, b):
                    if re.sub(r"\s+", " ", x).strip() != re.sub(r"\s+", " ", y).strip():
                        m = False
        ok = ok and m
        detail.append({"table": idx + 1, "rows": len(got), "cols": len(got[0]) if got else 0, "match": m})
    return ok, detail, len(md_tabs)


def check_doc(md_path: Path, docx_path: Path, pdf_path: Path, keys, absent):
    md_text = md_path.read_text(encoding="utf-8")
    pdf_raw, pages = pdf_text(pdf_path)
    md_lines = md_lines_for_parity(md_text)
    missing = [s[:110] for s in md_lines if nows(s) not in nows(pdf_raw)]
    tab_ok, tab_detail, n_tab = table_parity(md_text, docx_path)
    dd = Document(str(docx_path))
    docx_all = "\n".join(p.text for p in dd.paragraphs) + "\n" + "\n".join(
        c.text for t in dd.tables for row in t.rows for c in row.cells)
    key_checks = [{"key": k, "present": nows(k) in nows(pdf_raw)} for k in keys]
    absent_pdf = [{"key": k, "absent": k not in pdf_raw} for k in absent]
    absent_docx = [{"key": k, "absent": k not in docx_all} for k in absent]
    return {
        "source": str(md_path), "source_bytes": md_path.stat().st_size,
        "source_sha256": sha256(md_path),
        "docx": str(docx_path), "docx_bytes": docx_path.stat().st_size,
        "docx_sha256": sha256(docx_path),
        "pdf": str(pdf_path), "pdf_bytes": pdf_path.stat().st_size,
        "pdf_sha256": sha256(pdf_path), "pdf_pages": pages,
        "md_lines": len(md_lines), "md_lines_missing": missing,
        "tables": n_tab, "table_parity": tab_ok, "table_detail": tab_detail,
        "keys": key_checks, "absent_pdf": absent_pdf, "absent_docx": absent_docx,
        "ok": (not missing) and tab_ok and all(k["present"] for k in key_checks)
              and all(k["absent"] for k in absent_pdf) and all(k["absent"] for k in absent_docx),
    }


def main():
    src_hashes_before = {p.name: sha256(p) for p in (SRC_APP, SRC_STROBE, SRC_COVER)}
    c_app = build_appendix()
    p_app = convert_to_pdf(OUT_APP_DOCX, OUT_APP_PDF)
    c_st = build_strobe()
    p_st = convert_to_pdf(OUT_STROBE_DOCX, OUT_STROBE_PDF)
    c_cv = build_cover()
    p_cv = convert_to_pdf(OUT_COVER_DOCX, OUT_COVER_PDF)

    absent_common = ["**", "## ", "TODO", "TBD", "PLACEHOLDER", "`", "â€”", "\ufffd"]
    app = check_doc(SRC_APP, OUT_APP_DOCX, OUT_APP_PDF,
                    keys=["Table A1", "Table A2", "Table A3", "Table A4", "Table A5", "Table A6",
                          "Table A7", "Table A8", "A4.1", "A4.2", "A4.3", "A4.4", "External anchors",
                          "results_stage2.json", "1,216", "443", "544", "1,019", "361", "273",
                          "40.82", "38.78", "590", "612", "16.67", "5.67", "THORS06",
                          "Non-malignant pleural disease", "Contact dermatitis", "Chengxuan Wang",
                          "16263597@cumt.edu.cn", "0009-0002-9609-2968"],
                    absent=absent_common)
    st = check_doc(SRC_STROBE, OUT_STROBE_DOCX, OUT_STROBE_PDF,
                   keys=["STROBE checklist", "Manuscript_en_v2_OEM.md", "1a", "6b", "12e",
                         "14c", "16c", "22", "Reported", "Partial", "Pending", "N/A",
                         "31/31 = 100%", "31/34 = 91.2%", "von Elm", "Summary"],
                   absent=absent_common + ["NaN"])
    cv = check_doc(SRC_COVER, OUT_COVER_DOCX, OUT_COVER_PDF,
                   keys=["Cover Letter", "The Editors", "Occupational and Environmental Medicine",
                         "27 December 2026",
                         "Measurement audit of the UK Health and Occupation Reporting (THOR) specialist surveillance tables",
                         "Article type", "Original research", "Dear Editors", "Why the paper fits",
                         "What the paper adds", "Declarations", "STROBE checklist",
                         "Chengxuan Wang", "16263597@cumt.edu.cn", "0009-0002-9609-2968"],
                   absent=absent_common)
    hashes_after = {p.name: sha256(p) for p in (SRC_APP, SRC_STROBE, SRC_COVER)}
    meta = {
        "generated": datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "source_hashes_unchanged": src_hashes_before == hashes_after,
        "appendix": dict(app, pages_from_word=p_app, blocks=c_app),
        "strobe": dict(st, pages_from_word=p_st, blocks=c_st),
        "cover_letter": dict(cv, pages_from_word=p_cv, blocks=c_cv),
        "all_ok": app["ok"] and st["ok"] and cv["ok"] and src_hashes_before == hashes_after,
    }
    META_JSON.write_text(json.dumps(meta, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    summary = {
        "all_ok": meta["all_ok"],
        "appendix": {"pages": p_app, "docx": app["docx_sha256"][:16], "pdf": app["pdf_sha256"][:16],
                     "md_lines_missing": len(app["md_lines_missing"]), "tables": app["tables"],
                     "table_parity": app["table_parity"],
                     "keys": f"{sum(1 for k in app['keys'] if k['present'])}/{len(app['keys'])}"},
        "strobe": {"pages": p_st, "docx": st["docx_sha256"][:16], "pdf": st["pdf_sha256"][:16],
                   "md_lines_missing": len(st["md_lines_missing"]), "tables": st["tables"],
                   "table_parity": st["table_parity"],
                   "keys": f"{sum(1 for k in st['keys'] if k['present'])}/{len(st['keys'])}"},
        "cover": {"pages": p_cv, "docx": cv["docx_sha256"][:16], "pdf": cv["pdf_sha256"][:16],
                  "md_lines_missing": len(cv["md_lines_missing"]),
                  "keys": f"{sum(1 for k in cv['keys'] if k['present'])}/{len(cv['keys'])}"},
        "sources_unchanged": src_hashes_before == hashes_after,
    }
    print(json.dumps(summary, ensure_ascii=False, indent=1))
    return 0 if meta["all_ok"] else 1


if __name__ == "__main__":
    sys.exit(main())
