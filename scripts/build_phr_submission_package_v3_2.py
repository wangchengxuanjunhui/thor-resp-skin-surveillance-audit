# -*- coding: utf-8 -*-
"""Build the Public Health Reports v3.2 submission package for THOR R-02.

Sources (read-only, SHA-256 checked before/after):
  论文流水线/阶段3-B-THOR职业病监测审计/Manuscript_en_v3.2_PHR.md
  论文流水线/阶段3-B-THOR职业病监测审计/STROBE_checklist_en_v3.2_PHR.md
  论文流水线/阶段3-B-THOR职业病监测审计/Additional_file_1_PHR_v3.2.md
  论文流水线/阶段3-B-THOR职业病监测审计/Cover_Letter_PublicHealthReports_2026-12-29.md
  论文流水线/阶段3-B-THOR职业病监测审计/figures/Figure1-3.{tif,png}

Outputs in 论文流水线/阶段3-B-THOR职业病监测审计/投稿包_PublicHealthReports_v3.2/:
  Manuscript_en_v3.2_PHR_Submission.docx
  STROBE_checklist_en_v3.2_PHR.docx
  Additional_file_1_PHR_v3.2.docx
  Cover_Letter_PublicHealthReports_2026-12-29.docx
  Figures/Figure1.tif ... Figure3.tif (+ png copies)
  UPLOAD_MANIFEST.json
Plus PDF proof copies under _src/round021_thor/phr_upgrade/phr_pkg_v3_2_pdf/ and a meta JSON.

PHR formatting followed (SAGE author instructions, read 2026-12-29):
  - Word manuscript, 12-point Times New Roman, 1.5-line spacing, 0.75-inch margins,
    page numbers, continuous line numbering.
  - Title page begins the manuscript (title, author, affiliation, corresponding author,
    word count of text exclusive of abstract/tables/references, number of tables/figures).
  - Tables and figures placed after the references, each on its own separate page in
    portrait orientation.
  - Article type Public health methodology: structured abstract, introduction, materials
    and methods, results, discussion, practice implications, references, tables/figures.
  - AMA Manual of Style 11th edition reference list.
No word, number, punctuation or table cell of the frozen Markdown is changed.
"""
import datetime
import hashlib
import json
import math
import re
import shutil
import sys
from pathlib import Path

import win32com.client as win32
from docx import Document
from docx.enum.section import WD_ORIENT, WD_SECTION
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor
import pymupdf

sys.stdout.reconfigure(encoding="utf-8")

ROOT = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\阶段3-B-THOR职业病监测审计")
HERE = Path(__file__).resolve().parent
PKG = ROOT / "投稿包_PublicHealthReports_v3.2"
PDF_DIR = HERE / "phr_pkg_v3_2_pdf"
META_JSON = HERE / "phr_submission_package_v3_2_meta.json"

SRC_MAIN = ROOT / "Manuscript_en_v3.2_PHR.md"
SRC_STROBE = ROOT / "STROBE_checklist_en_v3.2_PHR.md"
SRC_ADD = ROOT / "Additional_file_1_PHR_v3.2.md"
SRC_COVER = ROOT / "Cover_Letter_PublicHealthReports_2026-12-29.md"
FIG_DIR = ROOT / "figures"

OUT_MAIN = PKG / "Manuscript_en_v3.2_PHR_Submission.docx"
OUT_STROBE = PKG / "STROBE_checklist_en_v3.2_PHR.docx"
OUT_ADD = PKG / "Additional_file_1_PHR_v3.2.docx"
OUT_COVER = PKG / "Cover_Letter_PublicHealthReports_2026-12-29.docx"
OUT_MANIFEST = PKG / "UPLOAD_MANIFEST.json"

FONT = "Times New Roman"
BODY_PT = 12
MARGIN_CM = 1.905  # 0.75 inch
LETTER_W = 21.59
LETTER_H = 27.94


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def nows(s: str) -> str:
    return "".join(s.split())


def set_run_font(run, size=BODY_PT, bold=False, italic=False):
    run.font.name = FONT
    run.font.size = Pt(size)
    run.bold = bold
    run.italic = italic
    rPr = run._element.get_or_add_rPr()
    rFonts = rPr.find(qn("w:rFonts"))
    if rFonts is None:
        rFonts = OxmlElement("w:rFonts")
        rPr.insert(0, rFonts)
    for k in ("w:ascii", "w:hAnsi", "w:eastAsia", "w:cs"):
        rFonts.set(qn(k), FONT)


TOKEN_RE = re.compile(r"(\*\*.+?\*\*|\*[^*\n]+?\*)")


def add_rich_text(par, text, size=BODY_PT, base_bold=False, base_italic=False):
    text = text.replace("`", "")
    for tok in TOKEN_RE.split(text):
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


def paragraph(doc, text="", size=BODY_PT, bold=False, italic=False,
              align=WD_ALIGN_PARAGRAPH.LEFT, before=0, after=0, line=1.5,
              first_indent=None, left_indent=None, hanging=None,
              keep_next=False, keep_together=False, page_break_before=False):
    p = doc.add_paragraph()
    p.alignment = align
    pf = p.paragraph_format
    pf.space_before = Pt(before)
    pf.space_after = Pt(after)
    pf.line_spacing = line
    if first_indent is not None:
        pf.first_line_indent = Cm(first_indent)
    if left_indent is not None:
        pf.left_indent = Cm(left_indent)
    if hanging is not None:
        pf.first_line_indent = Cm(-hanging)
    pf.keep_with_next = keep_next
    pf.keep_together = keep_together
    pf.page_break_before = page_break_before
    if text:
        add_rich_text(p, text, size=size, base_bold=bold, base_italic=italic)
    return p


def add_page_number_footer(section, size=10):
    footer = section.footer
    p = footer.paragraphs[0] if footer.paragraphs else footer.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r1 = p.add_run("Page ")
    set_run_font(r1, size=size)
    for instr in ("PAGE", "NUMPAGES"):
        f1 = OxmlElement("w:fldChar"); f1.set(qn("w:fldCharType"), "begin")
        it = OxmlElement("w:instrText"); it.set(qn("xml:space"), "preserve"); it.text = f" {instr} "
        f2 = OxmlElement("w:fldChar"); f2.set(qn("w:fldCharType"), "end")
        r = p.add_run(); set_run_font(r, size=size)
        r._r.append(f1); r._r.append(it); r._r.append(f2)
        if instr == "PAGE":
            rm = p.add_run(" of "); set_run_font(rm, size=size)


def add_line_numbering(section, count_by=1, restart="continuous", distance=360):
    sectPr = section._sectPr
    old = sectPr.find(qn("w:lnNumType"))
    if old is not None:
        sectPr.remove(old)
    ln = OxmlElement("w:lnNumType")
    ln.set(qn("w:countBy"), str(count_by))
    ln.set(qn("w:start"), "1")
    ln.set(qn("w:restart"), restart)
    ln.set(qn("w:distance"), str(distance))
    inserted = False
    for tag in ("w:pgNumType", "w:cols", "w:formProt", "w:vAlign", "w:noEndnote",
                "w:titlePg", "w:textDirection", "w:bidi", "w:rtlGutter", "w:docGrid"):
        ref = sectPr.find(qn(tag))
        if ref is not None:
            ref.addprevious(ln)
            inserted = True
            break
    if not inserted:
        sectPr.append(ln)


def set_cell_borders(cell, sz=4, color="000000"):
    tcPr = cell._tc.get_or_add_tcPr()
    tcBorders = tcPr.find(qn("w:tcBorders"))
    if tcBorders is None:
        tcBorders = OxmlElement("w:tcBorders")
        tcPr.append(tcBorders)
    for edge in ("top", "left", "bottom", "right"):
        el = tcBorders.find(qn("w:" + edge))
        if el is None:
            el = OxmlElement("w:" + edge)
            tcBorders.append(el)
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


def set_cell_margins(table, top=15, bottom=15, left=75, right=75):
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


def split_row(line):
    s = line.strip()
    if s.startswith("|") and s.endswith("|"):
        s = s[1:-1]
    return [c.strip() for c in s.split("|")]


def auto_col_widths(raw_lines, ncol, total_cm):
    maxlen = [1] * ncol
    for ri, ln in enumerate(raw_lines):
        if ri == 1:
            continue
        cells = split_row(ln)
        for j in range(ncol):
            if j < len(cells):
                maxlen[j] = max(maxlen[j], len(cells[j]))
    weights = [max(2.0, math.sqrt(m)) for m in maxlen]
    s = sum(weights)
    widths = [max(1.0, total_cm * w / s) for w in weights]
    ws = sum(widths)
    if ws > total_cm:
        widths = [w * total_cm / ws for w in widths]
    return widths


def add_table(doc, raw_lines, table_pt=9.0, total_cm=17.2, fixed_widths=None,
              margins=(20, 20, 50, 50)):
    rows_raw = [split_row(ln) for ln in raw_lines]
    header = rows_raw[0]
    aligns = parse_alignment(raw_lines[1])
    body = rows_raw[2:]
    ncol = len(header)
    for r in body:
        if len(r) != ncol:
            raise ValueError(f"column mismatch ({len(r)} != {ncol}): {r}")
    widths = fixed_widths if fixed_widths else auto_col_widths(raw_lines, ncol, total_cm)
    table = doc.add_table(rows=1 + len(body), cols=ncol)
    table.style = "Table Grid"
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    table.autofit = False
    tblPr = table._tbl.tblPr
    layout = OxmlElement("w:tblLayout"); layout.set(qn("w:type"), "fixed"); tblPr.append(layout)
    set_cell_margins(table, top=margins[0], bottom=margins[1], left=margins[2], right=margins[3])
    grid = table._tbl.tblGrid
    for j, gc in enumerate(grid.findall(qn("w:gridCol"))):
        gc.set(qn("w:w"), str(int(widths[j] * 567)))
    hdr = table.rows[0]
    set_row_header(hdr)
    set_row_cant_split(hdr)
    for j, txt in enumerate(header):
        cell = hdr.cells[j]
        cell.width = Cm(widths[j])
        cell.text = ""
        p = cell.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.space_before = Pt(0)
        p.paragraph_format.space_after = Pt(0)
        p.paragraph_format.line_spacing = 1.0
        add_rich_text(p, txt, size=table_pt, base_bold=True)
        set_cell_borders(cell)
        set_cell_shading(cell)
    for i, row_vals in enumerate(body, start=1):
        row = table.rows[i]
        set_row_cant_split(row)
        for j, txt in enumerate(row_vals):
            cell = row.cells[j]
            cell.width = Cm(widths[j])
            cell.text = ""
            p = cell.paragraphs[0]
            p.alignment = aligns[j] if j < len(aligns) else WD_ALIGN_PARAGRAPH.LEFT
            p.paragraph_format.space_before = Pt(0)
            p.paragraph_format.space_after = Pt(0)
            p.paragraph_format.line_spacing = 1.0
            add_rich_text(p, txt, size=table_pt)
            set_cell_borders(cell)
    return table


def parse_blocks(lines):
    blocks = []
    i, n = 0, len(lines)
    while i < n:
        s = lines[i].strip()
        if not s or s == "---":
            i += 1
            continue
        if s.startswith("|"):
            tbl = []
            while i < n and lines[i].strip().startswith("|"):
                tbl.append(lines[i].strip()); i += 1
            blocks.append(("table", tbl))
            continue
        if s.startswith("### "):
            blocks.append(("h2", s[4:].strip())); i += 1; continue
        if s.startswith("## "):
            blocks.append(("h1", s[3:].strip())); i += 1; continue
        if s.startswith("# "):
            blocks.append(("title", s[2:].strip())); i += 1; continue
        if s.startswith("> "):
            blocks.append(("quote", s[2:].strip())); i += 1; continue
        if s.startswith("- "):
            blocks.append(("bullet", "• " + s[2:].strip())); i += 1; continue
        if re.match(r"^\d+\.\s", s):
            blocks.append(("numitem", s)); i += 1; continue
        para_lines = [s]; i += 1
        while i < n:
            ns = lines[i].strip()
            if (not ns or ns == "---" or ns.startswith("|") or ns.startswith("#")
                    or ns.startswith("> ") or ns.startswith("- ") or re.match(r"^\d+\.\s", ns)):
                break
            para_lines.append(ns); i += 1
        blocks.append(("p", " ".join(para_lines)))
    return blocks


def new_letter_doc(landscape=False):
    doc = Document()
    sec = doc.sections[0]
    if landscape:
        sec.orientation = WD_ORIENT.LANDSCAPE
        sec.page_width = Cm(LETTER_H); sec.page_height = Cm(LETTER_W)
    else:
        sec.page_width = Cm(LETTER_W); sec.page_height = Cm(LETTER_H)
    sec.top_margin = sec.bottom_margin = sec.left_margin = sec.right_margin = Cm(MARGIN_CM)
    sec.header_distance = Cm(1.0); sec.footer_distance = Cm(1.0)
    st = doc.styles["Normal"]
    st.font.name = FONT
    st.font.size = Pt(BODY_PT)
    st.element.rPr.rFonts.set(qn("w:eastAsia"), FONT)
    return doc


# ------------------------------------------------------------------ manuscript
def build_manuscript():
    lines = SRC_MAIN.read_text(encoding="utf-8").splitlines()
    blocks = parse_blocks(lines)
    doc = new_letter_doc(False)
    sec = doc.sections[0]
    add_page_number_footer(sec)
    add_line_numbering(sec)

    counts = {}
    section = "front"
    table_idx = 0
    fig_idx = 0

    for kind, val in blocks:
        counts[kind] = counts.get(kind, 0) + 1
        if kind == "title":
            paragraph(doc, val, size=14, bold=True, align=WD_ALIGN_PARAGRAPH.CENTER,
                      before=0, after=10, line=1.3, keep_next=True)
        elif kind == "h1":
            section = val.strip()
            brk = section in ("Abstract", "References", "Tables", "Figure legends")
            paragraph(doc, val, size=BODY_PT, bold=True, before=0 if brk else 12,
                      after=6, line=1.5, keep_next=True, page_break_before=brk)
        elif kind == "h2":
            paragraph(doc, val, size=BODY_PT, bold=True, italic=True,
                      before=8, after=4, line=1.5, keep_next=True)
        elif kind == "table":
            table_idx += 1
            ncol = len(split_row(val[0]))
            tpt = 9.5 if ncol <= 5 else 8.5
            add_table(doc, val, table_pt=tpt, total_cm=17.2, margins=(20, 20, 55, 55))
            paragraph(doc, "", size=4, before=0, after=0, line=1.0)
        elif kind == "numitem":
            paragraph(doc, val, size=BODY_PT, before=0, after=4, line=1.5,
                      align=WD_ALIGN_PARAGRAPH.LEFT, left_indent=0.75, hanging=0.75)
        elif kind == "bullet":
            paragraph(doc, val, size=BODY_PT, before=0, after=4, line=1.5,
                      align=WD_ALIGN_PARAGRAPH.LEFT, left_indent=0.6, hanging=0.4)
        elif kind == "quote":
            paragraph(doc, val, size=10, before=0, after=3, line=1.2, keep_together=True)
        elif kind == "p":
            if section == "front":
                paragraph(doc, val, size=BODY_PT, before=0, after=4, line=1.5,
                          align=WD_ALIGN_PARAGRAPH.LEFT, keep_together=True)
            elif section == "Abstract":
                paragraph(doc, val, size=BODY_PT, before=0, after=8, line=1.5,
                          align=WD_ALIGN_PARAGRAPH.LEFT, keep_together=True)
            elif section == "Tables":
                if val.startswith("**Table "):
                    table_idx_hdr = int(re.search(r"\*\*Table (\d+)\.", val).group(1))
                    paragraph(doc, val, size=BODY_PT, bold=False, before=0 if table_idx_hdr == 1 else 8,
                              after=6, line=1.5, align=WD_ALIGN_PARAGRAPH.LEFT,
                              keep_next=True, keep_together=True,
                              page_break_before=(table_idx_hdr > 1))
                elif val.startswith("Note."):
                    paragraph(doc, val, size=10, before=4, after=10, line=1.15,
                              align=WD_ALIGN_PARAGRAPH.LEFT, keep_together=True)
                elif val.startswith("**Supplementary material"):
                    paragraph(doc, val, size=10.5, before=6, after=0, line=1.2,
                              align=WD_ALIGN_PARAGRAPH.LEFT, keep_together=True)
                else:
                    paragraph(doc, val, size=10.5, before=0, after=4, line=1.2,
                              align=WD_ALIGN_PARAGRAPH.LEFT, keep_together=True)
            elif section == "References":
                paragraph(doc, val, size=BODY_PT, before=0, after=4, line=1.5,
                          align=WD_ALIGN_PARAGRAPH.LEFT, left_indent=0.75, hanging=0.75)
            elif section == "Figure legends":
                m = re.match(r"^\*\*Figure (\d+)\.", val)
                if m:
                    fig_idx = int(m.group(1))
                    p_img = doc.add_paragraph()
                    p_img.alignment = WD_ALIGN_PARAGRAPH.CENTER
                    pf = p_img.paragraph_format
                    pf.space_before = Pt(0); pf.space_after = Pt(4)
                    pf.line_spacing = 1.0
                    pf.keep_with_next = True
                    pf.page_break_before = (fig_idx > 1)
                    r = p_img.add_run()
                    r.add_picture(str(FIG_DIR / f"Figure{fig_idx}.png"), width=Cm(16.8))
                    paragraph(doc, val, size=BODY_PT, before=0, after=12, line=1.5,
                              align=WD_ALIGN_PARAGRAPH.LEFT, keep_together=True)
                elif val.startswith("**Supplementary material."):
                    paragraph(doc, val, size=10.5, before=6, after=0, line=1.2,
                              align=WD_ALIGN_PARAGRAPH.LEFT, keep_together=True)
                else:
                    paragraph(doc, val, size=BODY_PT, before=0, after=8, line=1.5,
                              align=WD_ALIGN_PARAGRAPH.LEFT, keep_together=True)
            elif val.startswith("**Keywords:**"):
                paragraph(doc, val, size=BODY_PT, before=4, after=8, line=1.5,
                          align=WD_ALIGN_PARAGRAPH.LEFT, keep_together=True)
            else:
                paragraph(doc, val, size=BODY_PT, before=0, after=8, line=1.5,
                          align=WD_ALIGN_PARAGRAPH.LEFT)
    doc.core_properties.title = "Manuscript_en_v3.2_PHR (Public Health Reports submission)"
    doc.core_properties.author = "Chengxuan Wang"
    doc.core_properties.subject = "Public Health Reports - Public health methodology - v3.2"
    doc.save(str(OUT_MAIN))
    return counts


# ------------------------------------------------------------------ STROBE
def build_strobe():
    blocks = parse_blocks(SRC_STROBE.read_text(encoding="utf-8").splitlines())
    doc = new_letter_doc(False)
    add_page_number_footer(doc.sections[0])
    counts = {}
    tno = 0
    for kind, val in blocks:
        counts[kind] = counts.get(kind, 0) + 1
        if kind == "title":
            paragraph(doc, val, size=14, bold=True, before=0, after=8, line=1.1, keep_next=True)
        elif kind == "h1":
            paragraph(doc, val, size=12.5, bold=True, before=11, after=4, line=1.1,
                      keep_next=True, page_break_before=(val.strip() == "Summary"))
        elif kind == "h2":
            paragraph(doc, val, size=11.5, bold=True, before=8, after=3, line=1.1, keep_next=True)
        elif kind == "quote":
            paragraph(doc, val, size=9.5, before=0, after=4, line=1.15, keep_together=True)
        elif kind == "p":
            paragraph(doc, val, size=9.5, before=4, after=4, line=1.15)
        elif kind == "table":
            tno += 1
            if tno == 1:
                add_table(doc, val, table_pt=7.5, total_cm=17.0,
                          fixed_widths=[1.0, 4.1, 2.7, 1.5, 7.7], margins=(14, 14, 30, 30))
            else:
                add_table(doc, val, table_pt=8, total_cm=17.0,
                          fixed_widths=[4.6, 9.2, 3.2], margins=(16, 16, 34, 34))
            paragraph(doc, "", size=4, before=0, after=0, line=1.0)
    doc.core_properties.title = "STROBE checklist - Manuscript_en_v3.2_PHR.md (PHR submission)"
    doc.core_properties.author = "Chengxuan Wang"
    doc.save(str(OUT_STROBE))
    return counts


# ------------------------------------------------------------------ Additional file 1
def build_additional():
    blocks = parse_blocks(SRC_ADD.read_text(encoding="utf-8").splitlines())
    doc = new_letter_doc(False)
    add_page_number_footer(doc.sections[0])
    counts = {}
    tno = 0
    in_appendix = False
    for kind, val in blocks:
        counts[kind] = counts.get(kind, 0) + 1
        if kind == "title":
            paragraph(doc, val, size=15, bold=True, before=0, after=8, line=1.1, keep_next=True)
        elif kind == "h1":
            if val.strip() == "Appendix":
                newsec = doc.add_section(WD_SECTION.NEW_PAGE)
                newsec.orientation = WD_ORIENT.LANDSCAPE
                newsec.page_width = Cm(LETTER_H); newsec.page_height = Cm(LETTER_W)
                newsec.top_margin = newsec.bottom_margin = Cm(MARGIN_CM)
                newsec.left_margin = newsec.right_margin = Cm(MARGIN_CM)
                newsec.header_distance = Cm(1.0); newsec.footer_distance = Cm(1.0)
                in_appendix = True
                paragraph(doc, val, size=14, bold=True, before=0, after=8, line=1.1, keep_next=True)
            else:
                paragraph(doc, val, size=12.5, bold=True, before=11, after=4, line=1.1, keep_next=True)
        elif kind == "h2":
            if val.strip() == "Summary":
                paragraph(doc, val, size=11.5, bold=True, before=10, after=4, line=1.1,
                          keep_next=True, page_break_before=True)
            else:
                paragraph(doc, val, size=11 if in_appendix else 12, bold=True,
                          before=8, after=3, line=1.1, keep_next=True)
        elif kind == "quote":
            paragraph(doc, val, size=9.5, before=0, after=4, line=1.15, keep_together=True)
        elif kind == "p":
            s = val
            if s.startswith("Note."):
                paragraph(doc, s, size=9, before=2, after=7, line=1.1, keep_together=True)
            elif in_appendix:
                paragraph(doc, s, size=10, before=0, after=5, line=1.2)
            else:
                paragraph(doc, s, size=9.8, before=3, after=4, line=1.15)
        elif kind == "table":
            tno += 1
            ncol = len(split_row(val[0]))
            if not in_appendix:
                if tno == 1:
                    add_table(doc, val, table_pt=7.5, total_cm=17.0,
                              fixed_widths=[1.0, 4.1, 2.7, 1.5, 7.7], margins=(14, 14, 30, 30))
                else:
                    add_table(doc, val, table_pt=8, total_cm=17.0,
                              fixed_widths=[4.6, 9.2, 3.2], margins=(16, 16, 34, 34))
            else:
                tpt = 7.0 if ncol >= 8 else (7.5 if ncol >= 5 else 8.0)
                add_table(doc, val, table_pt=tpt, total_cm=23.2, margins=(10, 10, 25, 25))
            paragraph(doc, "", size=4, before=0, after=0, line=1.0)
    doc.core_properties.title = "Additional file 1 - Manuscript_en_v3.2_PHR.md (PHR submission)"
    doc.core_properties.author = "Chengxuan Wang"
    doc.save(str(OUT_ADD))
    return counts


# ------------------------------------------------------------------ Cover letter
def build_cover():
    lines = SRC_COVER.read_text(encoding="utf-8").splitlines()
    doc = new_letter_doc(False)
    add_page_number_footer(doc.sections[0])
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
            paragraph(doc, s, size=body, before=1, after=3, line=1.12)
        elif s == "Dear Editors,":
            paragraph(doc, s, size=body, before=6, after=4, line=1.15)
        elif s.startswith("Yours sincerely"):
            paragraph(doc, s, size=body, before=6, after=4, line=1.15)
        elif s.startswith("Chengxuan Wang") or s.startswith("School of Safety") or s.startswith("E-mail:") or s.startswith("ORCID:"):
            paragraph(doc, s, size=body, before=0, after=1, line=1.05)
        else:
            paragraph(doc, s, size=body, before=0, after=5, line=1.15)
    doc.core_properties.title = "Cover Letter - THOR surveillance measurement audit (Public Health Reports)"
    doc.core_properties.author = "Chengxuan Wang"
    doc.save(str(OUT_COVER))
    return {"paragraphs": n_para}


# ------------------------------------------------------------------ PDF conversion and checks
def convert_to_pdf(src: Path, dst: Path):
    word = win32.DispatchEx("Word.Application")
    word.Visible = False
    word.DisplayAlerts = 0
    try:
        d = word.Documents.Open(str(src), ReadOnly=True, AddToRecentFiles=False)
        d.ExportAsFixedFormat(str(dst), 17)
        pages = d.ComputeStatistics(2)
        words = d.ComputeStatistics(0)
        d.Close(False)
    finally:
        word.Quit()
    return {"pages": int(pages), "words": int(words)}


def md_parity_lines(md_path: Path):
    out = []
    for ln in md_path.read_text(encoding="utf-8").splitlines():
        s = ln.strip()
        if not s or s == "---" or s.startswith("|"):
            continue
        for pref in ("### ", "## ", "# ", "> ", "- "):
            if s.startswith(pref):
                s = s[len(pref):]
                break
        s = s.replace("**", "").replace("`", "")
        s = re.sub(r"\*([^*]+?)\*", r"\1", s)
        out.append(s)
    return out


def md_table_rows(md_path: Path):
    blocks = parse_blocks(md_path.read_text(encoding="utf-8").splitlines())
    out = []
    for kind, val in blocks:
        if kind != "table":
            continue
        rows = []
        for ln in val:
            if re.match(r"^\|[\s:|-]+\|$", ln.strip()):
                continue
            rows.append([c.strip().replace("**", "").replace("`", "") for c in split_row(ln)])
        out.append(rows)
    return out


def docx_table_rows(docx_path: Path):
    dd = Document(str(docx_path))
    return [[[c.text.strip() for c in row.cells] for row in t.rows] for t in dd.tables]


def table_parity(md_path: Path, docx_path: Path):
    md_tabs = md_table_rows(md_path)
    dx_tabs = docx_table_rows(docx_path)
    ok = len(md_tabs) == len(dx_tabs)
    detail = []
    for idx in range(min(len(md_tabs), len(dx_tabs))):
        exp = md_tabs[idx]
        got = dx_tabs[idx]
        m = len(got) == len(exp) and all(len(a) == len(b) for a, b in zip(got, exp))
        if m:
            for a, b in zip(got, exp):
                for x, y in zip(a, b):
                    if re.sub(r"\s+", " ", x).strip() != re.sub(r"\s+", " ", y).strip():
                        m = False
        ok = ok and m
        detail.append({"table": idx + 1, "rows": len(got),
                       "cols": len(got[0]) if got else 0, "match": m})
    return ok, detail, len(md_tabs)


def pdf_text_clean(pdf_path: Path):
    d = pymupdf.open(str(pdf_path))
    pages = len(d)
    raw = "\n".join(pg.get_text() for pg in d)
    d.close()
    raw = re.sub(r"Page \d+ of \d+", "", raw)
    raw = re.sub(r"(?m)^\s*\d{1,4}\s*$", "", raw)
    return raw, pages


def check_standard_doc(md_path: Path, docx_path: Path, pdf_path: Path, keys, absent):
    pdf_raw, pages = pdf_text_clean(pdf_path)
    missing = []
    for s in md_parity_lines(md_path):
        if nows(s) not in nows(pdf_raw):
            missing.append(s[:120])
    tab_ok, tab_detail, n_tab = table_parity(md_path, docx_path)
    dd = Document(str(docx_path))
    docx_all = "\n".join(p.text for p in dd.paragraphs) + "\n" + "\n".join(
        c.text for t in dd.tables for row in t.rows for c in row.cells)
    key_checks = [{"key": k, "present": nows(k) in nows(pdf_raw)} for k in keys]
    absent_docx = [{"key": k, "absent": k not in docx_all} for k in absent]
    return {
        "source": str(md_path), "source_sha256": sha256(md_path),
        "docx": str(docx_path), "docx_bytes": docx_path.stat().st_size,
        "docx_sha256": sha256(docx_path),
        "pdf": str(pdf_path), "pdf_bytes": pdf_path.stat().st_size,
        "pdf_sha256": sha256(pdf_path), "pdf_pages": pages,
        "md_lines": len(md_parity_lines(md_path)), "md_lines_missing": missing,
        "tables": n_tab, "table_parity": tab_ok, "table_detail": tab_detail,
        "keys": key_checks, "absent_docx": absent_docx,
        "ok": (not missing) and tab_ok and all(k["present"] for k in key_checks)
              and all(k["absent"] for k in absent_docx),
    }


def check_submission_formatting(docx_path: Path):
    dd = Document(str(docx_path))
    sec = dd.sections[0]
    xml = dd.element.xml
    footer_xml = "".join(s.footer._element.xml for s in dd.sections)
    para_fonts = []
    line_spacings = []
    for p in dd.paragraphs:
        if not p.text.strip():
            continue
        for r in p.runs:
            if r.font.name:
                para_fonts.append(r.font.name)
        if p.paragraph_format.line_spacing is not None:
            line_spacings.append(float(p.paragraph_format.line_spacing))
    info = {
        "sections": len(dd.sections),
        "orientations": [str(s.orientation) for s in dd.sections],
        "page_width_in": round(sec.page_width.inches, 3),
        "page_height_in": round(sec.page_height.inches, 3),
        "margins_in": {
            "top": round(sec.top_margin.inches, 3), "bottom": round(sec.bottom_margin.inches, 3),
            "left": round(sec.left_margin.inches, 3), "right": round(sec.right_margin.inches, 3)},
        "has_linenumbering": "lnNumType" in xml,
        "footer_has_page_fields": ("PAGE" in footer_xml and "NUMPAGES" in footer_xml),
        "normal_font": dd.styles["Normal"].font.name,
        "normal_size_pt": dd.styles["Normal"].font.size.pt if dd.styles["Normal"].font.size else None,
        "paragraphs_nonempty": sum(1 for p in dd.paragraphs if p.text.strip()),
        "tables": len(dd.tables),
        "table_shape": [(len(t.rows), len(t.columns)) for t in dd.tables],
        "inline_images": len(dd.inline_shapes),
        "fonts_seen": sorted(set(para_fonts)),
        "line_spacings_seen": sorted(set(line_spacings)),
    }
    return info


def main():
    PKG.mkdir(parents=True, exist_ok=True)
    (PKG / "Figures").mkdir(exist_ok=True)
    PDF_DIR.mkdir(parents=True, exist_ok=True)

    src_files = [SRC_MAIN, SRC_STROBE, SRC_ADD, SRC_COVER]
    src_hashes_before = {p.name: sha256(p) for p in src_files}
    fig_hashes_before = {}
    for i in (1, 2, 3):
        for ext in ("tif", "png"):
            fp = FIG_DIR / f"Figure{i}.{ext}"
            fig_hashes_before[fp.name] = sha256(fp)

    c_main = build_manuscript()
    c_strobe = build_strobe()
    c_add = build_additional()
    c_cover = build_cover()

    # copy figures into package
    for i in (1, 2, 3):
        for ext in ("tif", "png"):
            shutil.copy2(FIG_DIR / f"Figure{i}.{ext}", PKG / "Figures" / f"Figure{i}.{ext}")

    # convert to PDF for proof and parity checks
    pdf_main = PDF_DIR / "Manuscript_en_v3.2_PHR_Submission.pdf"
    pdf_strobe = PDF_DIR / "STROBE_checklist_en_v3.2_PHR.pdf"
    pdf_add = PDF_DIR / "Additional_file_1_PHR_v3.2.pdf"
    pdf_cover = PDF_DIR / "Cover_Letter_PublicHealthReports_2026-12-29.pdf"
    p_main = convert_to_pdf(OUT_MAIN, pdf_main)
    p_strobe = convert_to_pdf(OUT_STROBE, pdf_strobe)
    p_add = convert_to_pdf(OUT_ADD, pdf_add)
    p_cover = convert_to_pdf(OUT_COVER, pdf_cover)

    absent = ["**", "## ", "TODO", "TBD", "PLACEHOLDER", "`", "u2014", "â€”", "\ufffd", "NaN"]
    main_keys = [
        "What public occupational disease surveillance tables can show",
        "Chengxuan Wang", "16263597@cumt.edu.cn", "0009-0002-9609-2968",
        "2,996 words main text", "abstract 236 words",
        "Abstract", "Objectives", "Materials and Methods", "Results", "Practice Implications",
        "Introduction", "Discussion", "Conclusions",
        "Table 1.", "Table 2.", "Figure 1.", "Figure 2.", "Figure 3.",
        "1,216", "443", "544", "1,019", "361", "273",
        "−63.57%", "−64.57%", "−55.26%", "−73.21%", "22.80%", "24.38%",
        "43.30%", "82.98%", "40.82%", "38.78%", "590", "612", "−22",
        "0.4703", "−16.70 to +20.75", "12.22 to 30.89", "11.44 to 29.67",
        "7.51%", "67.26%", "134.55%", "16.95%", "r=0.245", "r=0.337",
        "STROBE", "Conflict of interest", "Data availability statement", "Ethics approval",
        "Funding", "Acknowledgements", "Author contributions", "Use of AI",
        "Public Health Reports", "34", "AMA Manual of Style",
        "https://github.com/wangchengxuanjunhui/thor-resp-skin-surveillance-audit",
        "Table A1", "Appendix Tables A1–A13",
    ]
    strobe_keys = ["STROBE checklist", "Manuscript_en_v3.2_PHR.md", "1a", "6b", "12e", "14c", "16c",
                   "22", "Reported", "Partial", "Pending", "N/A", "31/31 = 100%", "31/34 = 91.2%",
                   "von Elm", "Summary"]
    add_keys = ["Additional file 1", "Table A1", "Table A2", "Table A9", "Table A10", "Table A11",
                "Table A12", "Table A13", "STROBE checklist", "Public Surveillance Table Audit Checklist",
                "1,216", "443", "544", "1,019", "361", "273", "40.82", "38.78", "590", "612",
                "IIDB", "200,000", "Chengxuan Wang", "16263597@cumt.edu.cn", "0009-0002-9609-2968"]
    cover_keys = ["Cover Letter", "The Editors", "Public Health Reports", "29 December 2026",
                  "What public occupational disease surveillance tables can show",
                  "Public health methodology", "Dear Editors",
                  "Why the paper fits the journal's scope", "What the paper adds",
                  "Published work in Public Health Reports", "Declarations",
                  "STROBE checklist", "oemed-2026-111691",
                  "2,996 words", "236 words", "6 keywords", "2 tables", "3 figures", "34 references",
                  "Chengxuan Wang", "16263597@cumt.edu.cn", "0009-0002-9609-2968"]

    main_chk = check_standard_doc(SRC_MAIN, OUT_MAIN, pdf_main, main_keys, absent + ["None"])
    strobe_chk = check_standard_doc(SRC_STROBE, OUT_STROBE, pdf_strobe, strobe_keys, absent + ["None"])
    add_chk = check_standard_doc(SRC_ADD, OUT_ADD, pdf_add, add_keys, absent + ["None"])
    cover_chk = check_standard_doc(SRC_COVER, OUT_COVER, pdf_cover, cover_keys, absent)
    fmt = check_submission_formatting(OUT_MAIN)
    add_fmt = check_submission_formatting(OUT_ADD)

    # manifest
    upload_items = [
        {"order": 1, "item": "Cover Letter", "file": OUT_COVER.name, "type": "DOCX"},
        {"order": 2, "item": "Manuscript (main text, title page, references, tables, figures)",
         "file": OUT_MAIN.name, "type": "DOCX"},
        {"order": 3, "item": "STROBE checklist", "file": OUT_STROBE.name, "type": "DOCX"},
        {"order": 4, "item": "Additional file 1 (STROBE checklist and Appendix Tables A1-A13)",
         "file": OUT_ADD.name, "type": "DOCX"},
    ]
    for i in (1, 2, 3):
        rel = f"Figures/Figure{i}.tif"
        upload_items.append({"order": 4 + i, "item": f"Figure {i}", "file": rel,
                             "type": "TIFF 1200 dpi"})
    for it in upload_items:
        fp = PKG / it["file"]
        it["sha256"] = sha256(fp)
        it["bytes"] = fp.stat().st_size
    manifest = {
        "journal": "Public Health Reports",
        "issn": "0033-3549",
        "eissn": "1468-2877",
        "article_type": "Public health methodology",
        "system": "https://mc.manuscriptcentral.com/phr",
        "manuscript_version": "v3.2",
        "generated": datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "upload_items": upload_items,
    }
    OUT_MANIFEST.write_text(json.dumps(manifest, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")

    src_hashes_after = {p.name: sha256(p) for p in src_files}
    fig_hashes_after = {}
    for i in (1, 2, 3):
        for ext in ("tif", "png"):
            fp = FIG_DIR / f"Figure{i}.{ext}"
            fig_hashes_after[fp.name] = sha256(fp)

    meta = {
        "generated": datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "package_dir": str(PKG),
        "source_hashes_unchanged": src_hashes_before == src_hashes_after,
        "figure_hashes_unchanged": fig_hashes_before == fig_hashes_after,
        "sources": {k: {"sha256": v} for k, v in src_hashes_before.items()},
        "manuscript": dict(main_chk, pages_from_word=p_main["pages"], words_from_word=p_main["words"],
                           blocks=c_main, formatting=fmt),
        "strobe": dict(strobe_chk, pages_from_word=p_strobe["pages"],
                       words_from_word=p_strobe["words"], blocks=c_strobe),
        "additional_file_1": dict(add_chk, pages_from_word=p_add["pages"],
                                  words_from_word=p_add["words"], blocks=c_add, formatting=add_fmt),
        "cover_letter": dict(cover_chk, pages_from_word=p_cover["pages"],
                             words_from_word=p_cover["words"], blocks=c_cover),
        "manifest": manifest,
    }
    meta["all_ok"] = (
        meta["source_hashes_unchanged"] and meta["figure_hashes_unchanged"]
        and main_chk["ok"] and strobe_chk["ok"] and add_chk["ok"] and cover_chk["ok"]
        and fmt["has_linenumbering"] and fmt["footer_has_page_fields"]
        and fmt["inline_images"] == 3 and fmt["tables"] == 2
        and fmt["sections"] == 1 and all("PORTRAIT" in o for o in fmt["orientations"])
    )
    META_JSON.write_text(json.dumps(meta, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")

    summary = {
        "all_ok": meta["all_ok"],
        "manuscript": {"pages": p_main["pages"], "words": p_main["words"],
                       "md_lines_missing": len(main_chk["md_lines_missing"]),
                       "tables_match": main_chk["table_parity"],
                       "keys": f"{sum(1 for k in main_chk['keys'] if k['present'])}/{len(main_chk['keys'])}",
                       "absent_ok": all(a["absent"] for a in main_chk["absent_docx"]),
                       "fmt": fmt},
        "strobe": {"pages": p_strobe["pages"],
                   "md_lines_missing": len(strobe_chk["md_lines_missing"]),
                   "tables_match": strobe_chk["table_parity"],
                   "keys": f"{sum(1 for k in strobe_chk['keys'] if k['present'])}/{len(strobe_chk['keys'])}"},
        "additional": {"pages": p_add["pages"],
                       "md_lines_missing": len(add_chk["md_lines_missing"]),
                       "tables_match": add_chk["table_parity"],
                       "tables": add_chk["tables"],
                       "keys": f"{sum(1 for k in add_chk['keys'] if k['present'])}/{len(add_chk['keys'])}",
                       "sections": add_fmt["sections"], "orientations": add_fmt["orientations"]},
        "cover": {"pages": p_cover["pages"],
                  "md_lines_missing": len(cover_chk["md_lines_missing"]),
                  "keys": f"{sum(1 for k in cover_chk['keys'] if k['present'])}/{len(cover_chk['keys'])}"},
        "sources_unchanged": meta["source_hashes_unchanged"],
        "figures_unchanged": meta["figure_hashes_unchanged"],
        "manifest_items": len(upload_items),
    }
    print(json.dumps(summary, ensure_ascii=False, indent=1))
    return 0 if meta["all_ok"] else 1


if __name__ == "__main__":
    sys.exit(main())
