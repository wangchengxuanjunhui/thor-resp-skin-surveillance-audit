# -*- coding: utf-8 -*-
"""A-lane stage 6: build the BMJ-format Word submission manuscript for the THOR OEM paper.

Source (frozen, read-only): 论文流水线/阶段3-B-THOR职业病监测审计/Manuscript_en_v2_OEM.md
Output: OEM_Submission_Manuscript_v2.docx + .pdf (via Word COM for Gate A rendering)

Format follows BMJ Author Hub formatting guidance (authors.bmj.com, saved snapshot 2026-12-27):
  - Word document, order: title page, abstract, key messages, main text (BOLD CAPS level-1
    headings, bold lower-case level-2 headings), tables placed where first cited, statements
    (acknowledgements, competing interests, funding, other statements), references, figure legends
    at the end of the manuscript.
  - References numbered in text order, reference list part of the main text document.
No word, number, punctuation or table cell of the frozen Markdown is changed; only the
title-page metadata block is moved to the front page, the statement sections are ordered per
BMJ guidance, and heading case follows BMJ heading hierarchy.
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

sys.stdout.reconfigure(encoding="utf-8")

ROOT = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\阶段3-B-THOR职业病监测审计")
SRC_MAIN = ROOT / "Manuscript_en_v2_1_OEM.md"
OUT_DOCX = ROOT / "OEM_Submission_Manuscript_v2_1.docx"
OUT_PDF = ROOT / "OEM_Submission_Manuscript_v2_1.pdf"
META_JSON = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\_src\round021_thor\a_lane_stage6_20261227\oem_pkg\submission_docx_v2_1_meta.json")

FONT = "Times New Roman"
BODY_PT = 12
SMALL_PT = 8
NOTE_PT = 9
REF_PT = 10

STATEMENT_ORDER = [
    "Acknowledgements",
    "Conflict of interest",
    "Study funding",
    "Data availability statement",
    "Ethics approval",
    "Author contributions",
    "Use of AI",
]
FRONT_SECTIONS = ["Abstract", "Key messages"]
MAIN_SECTIONS = ["Introduction", "Methods", "Results", "Discussion", "Conclusions"]
BACK_SECTIONS = ["References", "Figure legends"]


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def set_run_font(run, size=BODY_PT, bold=False, italic=False, color=None):
    run.font.name = FONT
    run.font.size = Pt(size)
    run.bold = bold
    run.italic = italic
    if color is not None:
        run.font.color.rgb = RGBColor(*color)
    rPr = run._element.get_or_add_rPr()
    rFonts = rPr.find(qn("w:rFonts"))
    if rFonts is None:
        rFonts = OxmlElement("w:rFonts")
        rPr.insert(0, rFonts)
    rFonts.set(qn("w:ascii"), FONT)
    rFonts.set(qn("w:hAnsi"), FONT)
    rFonts.set(qn("w:eastAsia"), FONT)
    rFonts.set(qn("w:cs"), FONT)


def add_rich_text(par, text, size=BODY_PT, base_bold=False, base_italic=False):
    parts = text.split("**")
    for i, seg in enumerate(parts):
        if not seg:
            continue
        r = par.add_run(seg)
        set_run_font(r, size=size, bold=(base_bold or i % 2 == 1), italic=base_italic)
    return par


def paragraph(doc, text, size=BODY_PT, bold=False, italic=False, align=WD_ALIGN_PARAGRAPH.LEFT,
              before=0, after=5, line=1.15, first_indent=None, left_indent=None,
              hanging=None, keep_next=False, keep_together=False, page_break_before=False):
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


def add_page_number_footer(section):
    footer = section.footer
    p = footer.paragraphs[0] if footer.paragraphs else footer.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r1 = p.add_run("Page ")
    set_run_font(r1, size=9)
    for instr in ("PAGE", "NUMPAGES"):
        fld1 = OxmlElement("w:fldChar"); fld1.set(qn("w:fldCharType"), "begin")
        it = OxmlElement("w:instrText"); it.set(qn("xml:space"), "preserve"); it.text = f" {instr} "
        fld2 = OxmlElement("w:fldChar"); fld2.set(qn("w:fldCharType"), "end")
        r = p.add_run(); set_run_font(r, size=9)
        r._r.append(fld1); r._r.append(it); r._r.append(fld2)
        if instr == "PAGE":
            rmid = p.add_run(" of "); set_run_font(rmid, size=9)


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


def set_cell_margins(table, top=25, bottom=25, left=45, right=45):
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


def add_table(doc, raw_lines, tno, compact=False):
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
    set_cell_margins(table, top=10 if compact else 25, bottom=10 if compact else 25,
                     left=30 if compact else 45, right=30 if compact else 45)
    cell_pt = (7 if compact else SMALL_PT)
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
        r = p.add_run(txt)
        set_run_font(r, size=cell_pt, bold=True)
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
            add_rich_text(p, txt, size=cell_pt)
            set_cell_borders(cell)
    return table


def parse_source(src_utf8: str):
    """Return (title, meta_lines, sections dict name -> list of blocks).

    block shapes: ('h3', text) | ('table', [lines]) | ('refitem', text)
                  | ('bullet', text) | ('p', text)
    """
    lines = src_utf8.splitlines()
    title = None
    meta = []
    sections = {}
    current = None
    i = 0
    n = len(lines)
    while i < n:
        ln = lines[i]
        s = ln.strip()
        if not s:
            i += 1
            continue
        if s.startswith("# "):
            title = s[2:].strip()
            i += 1
            continue
        if s.startswith("## "):
            current = s[3:].strip()
            sections[current] = []
            i += 1
            continue
        if s.startswith("### "):
            sections[current].append(("h3", s[4:].strip()))
            i += 1
            continue
        if s.startswith("|"):
            tbl = []
            while i < n and lines[i].strip().startswith("|"):
                tbl.append(lines[i].strip())
                i += 1
            sections[current].append(("table", tbl))
            continue
        if s.startswith("- "):
            sections[current].append(("bullet", "• " + s[2:]))
            i += 1
            continue
        if re.match(r"^\d+\.\s", s):
            sections[current].append(("refitem", s))
            i += 1
            continue
        para_lines = [s]
        i += 1
        while i < n:
            ns = lines[i].strip()
            if not ns or ns.startswith("|") or ns.startswith("#"):
                break
            para_lines.append(ns)
            i += 1
        text = " ".join(para_lines)
        if current is None:
            meta.append(text)
        else:
            sections[current].append(("p", text))
    if title is None:
        raise ValueError("title line not found")
    return title, meta, sections


def render_blocks(doc, blocks, in_refs=False, page_break_first=False):
    counts = {"h3": 0, "p": 0, "bullet": 0, "refitem": 0, "table": 0}
    table_no = 0
    first = True
    for kind, val in blocks:
        counts[kind] += 1
        pbb = page_break_first and first
        first = False
        if kind == "h3":
            paragraph(doc, val, size=11.5, bold=True, before=8, after=3, line=1.05,
                      keep_next=True)
        elif kind == "bullet":
            paragraph(doc, val, size=BODY_PT - 1, before=0, after=3, line=1.15,
                      align=WD_ALIGN_PARAGRAPH.LEFT, left_indent=0.6, hanging=0.4)
        elif kind == "refitem":
            paragraph(doc, val, size=REF_PT, before=0, after=2, line=1.0,
                      align=WD_ALIGN_PARAGRAPH.LEFT, left_indent=0.45, hanging=0.45)
        elif kind == "p":
            txt = val
            is_note = txt.startswith("Note.")
            is_figcap = txt.startswith("**Figure ")
            is_tablecap = txt.startswith("**Table ")
            is_ref = in_refs and not txt.startswith("**")
            if is_ref:
                paragraph(doc, txt, size=REF_PT, before=0, after=2, line=1.0, left_indent=0.45,
                          hanging=0.45, align=WD_ALIGN_PARAGRAPH.LEFT)
            elif is_note:
                paragraph(doc, txt, size=NOTE_PT, before=2, after=7, line=1.05,
                          align=WD_ALIGN_PARAGRAPH.LEFT, keep_together=True)
            elif is_tablecap:
                paragraph(doc, txt, size=10.5, before=8, after=4, line=1.05,
                          align=WD_ALIGN_PARAGRAPH.LEFT, keep_next=True)
            elif is_figcap:
                paragraph(doc, txt, size=10, before=3, after=7, line=1.1,
                          align=WD_ALIGN_PARAGRAPH.LEFT, keep_together=True)
            else:
                paragraph(doc, txt, size=BODY_PT, before=0, after=5, line=1.15,
                          align=WD_ALIGN_PARAGRAPH.LEFT)
        elif kind == "table":
            table_no += 1
            add_table(doc, val, table_no)
            p = doc.add_paragraph()
            p.paragraph_format.space_before = Pt(0)
            p.paragraph_format.space_after = Pt(0)
            p.paragraph_format.line_spacing = 1.0
            r = p.add_run("")
            set_run_font(r, size=6)
    return counts


def section_heading(doc, name, page_break_before=False, first_section=False):
    """BMJ level-1 heading: BOLD CAPS."""
    return paragraph(doc, name.upper(), size=13, bold=True, before=(0 if page_break_before else 12),
                     after=5, line=1.05, keep_next=True, page_break_before=page_break_before)


def build_docx(src_md: Path, out_docx: Path):
    src_text = src_md.read_text(encoding="utf-8")
    title, meta, sections = parse_source(src_text)
    doc = Document()
    sec = doc.sections[0]
    sec.page_width = Cm(21.0)
    sec.page_height = Cm(29.7)
    sec.top_margin = Cm(2.2)
    sec.bottom_margin = Cm(2.2)
    sec.left_margin = Cm(2.2)
    sec.right_margin = Cm(2.2)
    add_page_number_footer(sec)
    style = doc.styles["Normal"]
    style.font.name = FONT
    style.font.size = Pt(BODY_PT)

    # ---- Title page
    paragraph(doc, title, size=15, bold=True, align=WD_ALIGN_PARAGRAPH.LEFT,
              before=0, after=10, line=1.05, keep_next=True)
    for m in meta:
        paragraph(doc, m, size=11, before=0, after=5, line=1.1, align=WD_ALIGN_PARAGRAPH.LEFT)

    counts = {}
    # ---- Front sections (Abstract, Key messages): first one starts a new page
    second = False
    for name in FRONT_SECTIONS:
        if name not in sections:
            raise KeyError(name)
        section_heading(doc, name, page_break_before=(not second))
        second = True
        counts[name] = render_blocks(doc, sections[name])

    # ---- Main text
    for name in MAIN_SECTIONS:
        if name not in sections:
            raise KeyError(name)
        section_heading(doc, name)
        counts[name] = render_blocks(doc, sections[name])

    # ---- Statements in BMJ order
    for name in STATEMENT_ORDER:
        if name not in sections:
            raise KeyError(name)
        section_heading(doc, name)
        counts[name] = render_blocks(doc, sections[name])

    # ---- References and figure legends
    for name in BACK_SECTIONS:
        if name not in sections:
            raise KeyError(name)
        section_heading(doc, name)
        counts[name] = render_blocks(doc, sections[name], in_refs=(name == "References"))

    expected = set(FRONT_SECTIONS + MAIN_SECTIONS + STATEMENT_ORDER + BACK_SECTIONS)
    missing = set(sections) - expected
    if missing:
        raise ValueError(f"unhandled sections: {missing}")

    doc.core_properties.title = title
    doc.core_properties.author = "Chengxuan Wang"
    doc.core_properties.subject = "Occupational and Environmental Medicine Original research submission"
    doc.core_properties.keywords = ("occupational disease surveillance; THOR; SWORD; EPIDERM; "
                                    "measurement audit; data quality; United Kingdom")
    doc.save(str(out_docx))
    return title, meta, counts, len(sections)


def convert_to_pdf(src: Path, dst: Path):
    word = win32.DispatchEx("Word.Application")
    word.Visible = False
    word.DisplayAlerts = 0
    try:
        doc = word.Documents.Open(str(src), ReadOnly=True, AddToRecentFiles=False)
        doc.ExportAsFixedFormat(str(dst), 17)
        pages = doc.ComputeStatistics(2)
        doc.Close(False)
    finally:
        word.Quit()
    return {"docx": str(src), "pdf": str(dst), "pages": int(pages)}


def nows(s: str) -> str:
    return "".join(s.split())


def main():
    import pymupdf
    src_hash = sha256(SRC_MAIN)
    title, meta, counts, n_sections = build_docx(SRC_MAIN, OUT_DOCX)
    pdf_info = convert_to_pdf(OUT_DOCX, OUT_PDF)

    src_text = SRC_MAIN.read_text(encoding="utf-8")
    d = pymupdf.open(str(OUT_PDF))
    pdf_text_raw = "\n".join(pg.get_text() for pg in d)
    # drop the visible page-number footer text so paragraphs that cross a page break
    # still compare as one contiguous string
    pdf_text = re.sub(r"Page \d+ of \d+", "", pdf_text_raw)
    n_pages = len(d)
    page_map = []
    for i, pg in enumerate(d, 1):
        txt = re.sub(r"Page \d+ of \d+", "", pg.get_text())
        txt = re.sub(r"\s+", " ", txt).strip()
        page_map.append({"page": i, "chars": len(txt), "head": txt[:130]})
    d.close()

    # ---- order check of the 16 level-1 headings
    order = FRONT_SECTIONS + MAIN_SECTIONS + STATEMENT_ORDER + BACK_SECTIONS
    positions = []
    for name in order:
        positions.append(nows(pdf_text).find(nows(name.upper())))
    order_ok = all(p >= 0 for p in positions) and positions == sorted(positions)

    # ---- key tokens that must be present in the PDF text
    keys = [
        "measurement audit", "Chengxuan Wang", "16263597@cumt.edu.cn", "0009-0002-9609-2968",
        "3,141 words", "3,431 words", "Occupational and Environmental Medicine",
        "ABSTRACT", "KEY MESSAGES", "INTRODUCTION", "METHODS", "RESULTS", "DISCUSSION",
        "CONCLUSIONS", "ACKNOWLEDGEMENTS", "CONFLICT OF INTEREST", "STUDY FUNDING",
        "DATA AVAILABILITY STATEMENT", "ETHICS APPROVAL", "AUTHOR CONTRIBUTIONS",
        "USE OF AI", "REFERENCES", "FIGURE LEGENDS",
        "Table 1.", "Table 2.", "Figure 1.", "Figure 2.", "Figure 3.",
        "1,216", "443", "544", "1,019", "361", "273", "−63.57%", "−64.57%",
        "−55.26%", "−73.21%", "22.80%", "24.38%", "−54.51%", "−74.51%",
        "43.30%", "40.82%", "38.78%", "44", "43", "590", "612", "−22",
        "20", "19", "16.67", "5.67", "STROBE",
        "thor-resp-skin-surveillance-audit", "Supplementary material",
        "1. Health and Safety Executive",
        "33. von Elm E",
    ]
    checks = [{"key": k, "present": nows(k) in nows(pdf_text)} for k in keys]
    absent = ["**", "##", "MAINWORDCOUNT", "TODO", "TBD", "PLACEHOLDER", "`", "â€”"]
    absent_checks = [{"key": k, "absent": k not in pdf_text} for k in absent]

    # ---- docx structure checks
    from docx import Document as Doc2
    dd = Doc2(str(OUT_DOCX))
    n_tables = len(dd.tables)
    table_shapes = [(len(t.rows), len(t.columns)) for t in dd.tables]
    ref_paras = [p.text for p in dd.paragraphs if re.match(r"^\d+\.\s", p.text)]
    ref_nums = [int(re.match(r"^(\d+)\.", t).group(1)) for t in ref_paras]
    # word counts on extracted docx text mirroring count_manuscript_oem.py
    def wc(s):
        return len(re.findall(r"[A-Za-z0-9][A-Za-z0-9'’\-–—×−.%/]*|[ρτ]", s))

    # reconstruct section texts from the frozen markdown for parity checks
    # and from the docx for actual rendering
    docx_paras = dd.paragraphs
    full_docx = "\n".join(p.text for p in docx_paras)

    def between_docx(start, end):
        a = full_docx.find("\n" + start + "\n")
        b = full_docx.find("\n" + end + "\n", a + 1)
        if a < 0 or b < 0:
            return ""
        return full_docx[a + len(start) + 2:b]

    abstract_block = between_docx("ABSTRACT", "KEY MESSAGES")
    abstract_docx = abstract_block.split("Keywords:")[0]
    keymes_docx = between_docx("KEY MESSAGES", "INTRODUCTION")
    main_docx = between_docx("INTRODUCTION", "ACKNOWLEDGEMENTS")
    # strip table captions / notes from main docx text for word count parity
    main_prose_lines = []
    skip = False
    for line in main_docx.splitlines():
        s = line.strip()
        if s.startswith("Table ") and "." in s[:10]:
            skip = True
            continue
        if skip:
            if s.startswith("Note.") or s == "":
                continue
            skip = False
        if s.startswith("Note."):
            continue
        main_prose_lines.append(line)
    main_prose_docx_words = wc("\n".join(main_prose_lines))
    abstract_docx_words = wc(abstract_docx)
    keymes_docx_words = wc(keymes_docx)

    # compare every substantive markdown line against PDF text (whitespace removed)
    md_lines = []
    for ln in src_text.splitlines():
        s = ln.strip()
        if not s or s.startswith("|"):
            continue
        if s.startswith("# "):
            s = s[2:]
        elif s.startswith("### "):
            s = s[4:]
        elif s.startswith("## "):
            s = s[3:].upper()
        s = s.replace("**", "")
        md_lines.append(s)
    md_missing = [s[:90] for s in md_lines if nows(s) not in nows(pdf_text)]

    # table cell parity
    src_tables = []
    tl = [ln.strip() for ln in src_text.splitlines() if ln.strip().startswith("|")]
    grp = []
    for ln in tl:
        grp.append(ln)
    # split by header rows: each table begins with a header + separator; tables separated when row count resets
    docx_cells = []
    for t in dd.tables:
        docx_cells.append([[c.text.strip() for c in row.cells] for row in t.rows])
    md_tables = []
    # parse via parse_source blocks
    _, _, secs = parse_source(src_text)
    for name, blocks in secs.items():
        for kind, val in blocks:
            if kind == "table":
                rows = []
                for ln in val:
                    x = ln.strip()
                    if x.startswith("|") and x.endswith("|"):
                        x = x[1:-1]
                    rows.append([c.strip().replace("**", "") for c in x.split("|")])
                md_tables.append((rows[0], rows[2:]))
    table_parity = True
    table_detail = []
    for idx, (header, body) in enumerate(md_tables):
        if idx >= len(docx_cells):
            table_parity = False
            break
        dc = docx_cells[idx]
        exp = [header] + body
        ok = len(dc) == len(exp) and all(len(a) == len(b) for a, b in zip(dc, exp))
        if ok:
            for a, b in zip(dc, exp):
                for x, y in zip(a, b):
                    if re.sub(r"\s+", " ", x).strip() != re.sub(r"\s+", " ", y).strip():
                        ok = False
        table_parity = table_parity and ok
        table_detail.append({"table": idx + 1, "rows": len(dc), "cols": len(dc[0]), "match": ok})

    checks_struct = [
        {"name": "heading_order", "pass": order_ok, "detail": positions},
        {"name": "tables_eq_2", "pass": n_tables == 2, "detail": n_tables},
        {"name": "table_shapes", "pass": table_shapes == [(15, 5), (12, 5)], "detail": table_shapes},
        {"name": "table_cell_parity", "pass": table_parity, "detail": table_detail},
        {"name": "refs_1_to_33", "pass": ref_nums == list(range(1, 34)), "detail": len(ref_nums)},
        {"name": "abstract_words_le_250", "pass": abstract_docx_words <= 250, "detail": abstract_docx_words},
        {"name": "main_prose_words_3000_3500", "pass": 3000 <= main_prose_docx_words <= 3500,
         "detail": main_prose_docx_words},
        {"name": "main_prose_words_match_frozen", "pass": main_prose_docx_words == 3141,
         "detail": main_prose_docx_words},
        {"name": "key_messages_words_match_frozen", "pass": keymes_docx_words == 150,
         "detail": keymes_docx_words},
        {"name": "no_markdown_residue_in_docx",
         "pass": not any(tok in full_docx for tok in ["**", "## ", "`"]), "detail": None},
    ]

    meta_out = {
        "generated": datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "source_main": str(SRC_MAIN),
        "source_main_bytes": SRC_MAIN.stat().st_size,
        "source_main_sha256": src_hash,
        "source_main_sha256_unchanged": sha256(SRC_MAIN) == src_hash,
        "output_docx": str(OUT_DOCX),
        "output_docx_bytes": OUT_DOCX.stat().st_size,
        "output_docx_sha256": sha256(OUT_DOCX),
        "output_pdf": str(OUT_PDF),
        "output_pdf_bytes": OUT_PDF.stat().st_size,
        "output_pdf_sha256": sha256(OUT_PDF),
        "pdf_pages": n_pages,
        "word_pdf": pdf_info,
        "section_order": order,
        "section_heading_positions": positions,
        "section_blocks": counts,
        "section_count": n_sections,
        "table_shapes": table_shapes,
        "ref_count": len(ref_nums),
        "word_counts_docx": {"abstract": abstract_docx_words, "main_prose": main_prose_docx_words,
                              "key_messages": keymes_docx_words},
        "pdf_text_checks": checks,
        "pdf_absent_checks": absent_checks,
        "structure_checks": checks_struct,
        "md_lines_checked": len(md_lines),
        "md_lines_missing": md_missing,
        "page_map": page_map,
        "all_text_checks_pass": all(c["present"] for c in checks) and all(c["absent"] for c in absent_checks)
                                and not md_missing,
        "all_structure_checks_pass": all(c["pass"] for c in checks_struct),
    }
    META_JSON.parent.mkdir(parents=True, exist_ok=True)
    META_JSON.write_text(json.dumps(meta_out, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")

    ok = meta_out["all_text_checks_pass"] and meta_out["all_structure_checks_pass"]
    print(json.dumps({
        "ok": ok,
        "pages": n_pages,
        "docx_bytes": meta_out["output_docx_bytes"],
        "docx_sha256": meta_out["output_docx_sha256"],
        "pdf_bytes": meta_out["output_pdf_bytes"],
        "pdf_sha256": meta_out["output_pdf_sha256"],
        "text_checks": f"{sum(1 for c in checks if c['present'])}/{len(checks)}",
        "absent_checks": f"{sum(1 for c in absent_checks if c['absent'])}/{len(absent_checks)}",
        "md_lines_missing": len(md_missing),
        "structure": [(c["name"], c["pass"], c["detail"]) for c in checks_struct],
    }, ensure_ascii=False, indent=1))
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
