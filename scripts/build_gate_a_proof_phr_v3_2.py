# -*- coding: utf-8 -*-
"""Gate A proof build for THOR PHR upgrade v3.2.

Source (read-only, SHA-256 checked before/after):
  论文流水线/阶段3-B-THOR职业病监测审计/Manuscript_en_v3.2_PHR.md
Outputs:
  论文流水线/阶段3-B-THOR职业病监测审计/GateA_proof_Manuscript_en_v3.2_PHR.docx
  论文流水线/阶段3-B-THOR职业病监测审计/GateA_proof_Manuscript_en_v3.2_PHR.pdf
  _src/round021_thor/phr_upgrade/gate_a_proof_phr_v3_2_meta.json

Layout: A4, 2.5 cm margins, Times New Roman 12 pt, 1.5 line spacing, continuous line
numbers, footer Page X of Y; Tables section in landscape with repeated header rows and
rows that do not split; no word, number or table cell of the source is changed.
"""
import hashlib
import json
import math
import re
import sys
from pathlib import Path

import win32com.client as win32
from docx import Document
from docx.enum.section import WD_ORIENT, WD_SECTION
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt

sys.stdout.reconfigure(encoding="utf-8")

ROOT = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\阶段3-B-THOR职业病监测审计")
HERE = Path(__file__).resolve().parent
SRC = ROOT / "Manuscript_en_v3.2_PHR.md"
OUT_DOCX = ROOT / "GateA_proof_Manuscript_en_v3.2_PHR.docx"
OUT_PDF = ROOT / "GateA_proof_Manuscript_en_v3.2_PHR.pdf"
META = HERE / "gate_a_proof_phr_v3_2_meta.json"

FONT = "Times New Roman"
BODY_PT = 12


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def set_run_font(run, size=BODY_PT, bold=False, italic=False, superscript=False):
    run.font.name = FONT
    run.font.size = Pt(size)
    run.bold = bold
    run.italic = italic
    if superscript:
        run.font.superscript = True
    rPr = run._element.get_or_add_rPr()
    rFonts = rPr.find(qn("w:rFonts"))
    if rFonts is None:
        rFonts = OxmlElement("w:rFonts")
        rPr.insert(0, rFonts)
    for k in ("w:ascii", "w:hAnsi", "w:eastAsia", "w:cs"):
        rFonts.set(qn(k), FONT)


def add_inline(par, segment, size=BODY_PT, bold=False, italic=False):
    segment = segment.replace("`", "")
    sup_re = re.compile(r"\^([^\^\n]+)\^")
    pos = 0
    for m in sup_re.finditer(segment):
        if m.start() > pos:
            r = par.add_run(segment[pos:m.start()])
            set_run_font(r, size=size, bold=bold, italic=italic)
        r = par.add_run(m.group(1))
        set_run_font(r, size=size, bold=bold, italic=italic, superscript=True)
        pos = m.end()
    if pos < len(segment):
        r = par.add_run(segment[pos:])
        set_run_font(r, size=size, bold=bold, italic=italic)


def add_rich_text(par, text, size=BODY_PT, base_bold=False, base_italic=False):
    parts = text.split("**")
    for i, seg in enumerate(parts):
        if not seg:
            continue
        add_inline(par, seg, size=size, bold=(base_bold or i % 2 == 1), italic=base_italic)


def paragraph(doc, text="", size=BODY_PT, bold=False, italic=False, align=WD_ALIGN_PARAGRAPH.LEFT,
              before=0, after=0, line=1.5, first_indent=None, left_indent=None,
              hanging=None, keep_next=False, keep_together=False,
              page_break_before=False):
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
    widths = [max(1.05, total_cm * w / s) for w in weights]
    ws = sum(widths)
    if ws > total_cm:
        widths = [w * total_cm / ws for w in widths]
    return widths


def add_table(doc, raw_lines, table_pt=8.5, total_cm=25.3):
    rows_raw = [split_row(ln) for ln in raw_lines]
    header = rows_raw[0]
    aligns = parse_alignment(raw_lines[1])
    body = rows_raw[2:]
    ncol = len(header)
    for r in body:
        if len(r) != ncol:
            raise ValueError(f"column mismatch ({len(r)} != {ncol}): {r}")
    widths = auto_col_widths(raw_lines, ncol, total_cm)
    table = doc.add_table(rows=1 + len(body), cols=ncol)
    table.style = "Table Grid"
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    table.autofit = False
    tblPr = table._tbl.tblPr
    layout = OxmlElement("w:tblLayout"); layout.set(qn("w:type"), "fixed"); tblPr.append(layout)
    set_cell_margins(table)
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
        if s.startswith("- "):
            blocks.append(("bullet", s[2:].strip())); i += 1; continue
        if re.match(r"^\d+\.\s", s):
            blocks.append(("numitem", s)); i += 1; continue
        para_lines = [s]; i += 1
        while i < n:
            ns = lines[i].strip()
            if (not ns or ns == "---" or ns.startswith("|") or ns.startswith("#")
                    or ns.startswith("- ") or re.match(r"^\d+\.\s", ns)):
                break
            para_lines.append(ns); i += 1
        blocks.append(("p", " ".join(para_lines)))
    return blocks


def build(src_md: Path, out_docx: Path):
    lines = src_md.read_text(encoding="utf-8").splitlines()
    blocks = parse_blocks(lines)
    doc = Document()
    sec = doc.sections[0]
    sec.page_width = Cm(21.0); sec.page_height = Cm(29.7)
    sec.top_margin = sec.bottom_margin = sec.left_margin = sec.right_margin = Cm(2.5)
    sec.header_distance = Cm(1.25); sec.footer_distance = Cm(1.25)
    add_page_number_footer(sec)
    add_line_numbering(sec)
    style = doc.styles["Normal"]
    style.font.name = FONT
    style.font.size = Pt(BODY_PT)
    style.element.rPr.rFonts.set(qn("w:eastAsia"), FONT)
    counts = {}
    section = "front"
    table_idx = 0
    landscape = False
    for kind, val in blocks:
        counts[kind] = counts.get(kind, 0) + 1
        if kind == "title":
            paragraph(doc, val, size=14, bold=True, align=WD_ALIGN_PARAGRAPH.CENTER,
                      before=0, after=10, line=1.15, keep_next=True)
        elif kind == "h1":
            section = val.strip()
            if section == "Tables":
                newsec = doc.add_section(WD_SECTION.NEW_PAGE)
                newsec.orientation = WD_ORIENT.LANDSCAPE
                newsec.page_width = Cm(29.7); newsec.page_height = Cm(21.0)
                newsec.top_margin = newsec.bottom_margin = Cm(2.0)
                newsec.left_margin = newsec.right_margin = Cm(2.2)
                newsec.header_distance = Cm(1.0); newsec.footer_distance = Cm(1.0)
                add_line_numbering(newsec)
                landscape = True
            elif section == "Figure legends":
                newsec = doc.add_section(WD_SECTION.NEW_PAGE)
                newsec.orientation = WD_ORIENT.PORTRAIT
                newsec.page_width = Cm(21.0); newsec.page_height = Cm(29.7)
                newsec.top_margin = newsec.bottom_margin = newsec.left_margin = newsec.right_margin = Cm(2.5)
                newsec.header_distance = Cm(1.25); newsec.footer_distance = Cm(1.25)
                add_line_numbering(newsec)
                landscape = False
            paragraph(doc, val, size=BODY_PT, bold=True, before=12, after=4, line=1.15,
                      keep_next=True)
        elif kind == "h2":
            paragraph(doc, val, size=11.5, bold=True, before=8, after=2, line=1.15,
                      keep_next=True)
        elif kind == "table":
            ncol = len(split_row(val[0]))
            tpt = 9.0 if ncol <= 4 else (8.5 if ncol <= 6 else 8.0)
            add_table(doc, val, table_pt=tpt, total_cm=25.3 if landscape else 16.0)
            paragraph(doc, "", size=4, before=0, after=0, line=1.0)
        elif kind == "numitem":
            paragraph(doc, val, size=10.5, before=0, after=2, line=1.25,
                      align=WD_ALIGN_PARAGRAPH.LEFT, left_indent=0.75, hanging=0.75)
        elif kind == "bullet":
            paragraph(doc, val, size=11, before=0, after=2, line=1.3,
                      align=WD_ALIGN_PARAGRAPH.LEFT, left_indent=0.6, hanging=0.4)
        elif kind == "p":
            if section == "front":
                paragraph(doc, val, size=11, before=0, after=3, line=1.25,
                          align=WD_ALIGN_PARAGRAPH.LEFT, keep_together=True)
            elif section == "Abstract":
                paragraph(doc, val, size=BODY_PT, before=0, after=6, line=1.5,
                          align=WD_ALIGN_PARAGRAPH.LEFT, keep_together=True)
            elif section == "Tables":
                if val.startswith("**Table "):
                    table_idx += 1
                    paragraph(doc, val, size=11.5, bold=False, before=8, after=4, line=1.2,
                              align=WD_ALIGN_PARAGRAPH.LEFT, keep_next=True, keep_together=True,
                              page_break_before=(table_idx > 1))
                elif val.startswith("Note."):
                    paragraph(doc, val, size=8.5, before=2, after=8, line=1.15,
                              align=WD_ALIGN_PARAGRAPH.LEFT, keep_together=True)
                elif val.startswith("**Supplementary material"):
                    paragraph(doc, val, size=10, before=4, after=0, line=1.2,
                              align=WD_ALIGN_PARAGRAPH.LEFT, keep_together=True)
                else:
                    paragraph(doc, val, size=10, before=0, after=4, line=1.2,
                              align=WD_ALIGN_PARAGRAPH.LEFT, keep_together=True)
            elif section == "References":
                paragraph(doc, val, size=10.5, before=0, after=3, line=1.25,
                          align=WD_ALIGN_PARAGRAPH.LEFT, left_indent=0.75, hanging=0.75)
            elif section == "Figure legends":
                paragraph(doc, val, size=11, before=0, after=6, line=1.3,
                          align=WD_ALIGN_PARAGRAPH.LEFT, keep_together=True)
            elif val.startswith("**Keywords:**"):
                paragraph(doc, val, size=11, before=2, after=8, line=1.3,
                          align=WD_ALIGN_PARAGRAPH.LEFT, keep_together=True)
            elif val.startswith("**Supplementary material."):
                paragraph(doc, val, size=10, before=6, after=0, line=1.2,
                          align=WD_ALIGN_PARAGRAPH.LEFT, keep_together=True)
            else:
                paragraph(doc, val, size=BODY_PT, before=0, after=6, line=1.5,
                          align=WD_ALIGN_PARAGRAPH.LEFT)
    doc.core_properties.title = "Manuscript_en_v3.2_PHR (Gate A proof)"
    doc.core_properties.author = "Chengxuan Wang"
    doc.core_properties.subject = "Public Health Reports - Public health methodology - v3.2"
    doc.save(str(out_docx))
    return counts


def convert_to_pdf(src: Path, dst: Path):
    word = win32.DispatchEx("Word.Application")
    word.Visible = False
    word.DisplayAlerts = 0
    try:
        doc = word.Documents.Open(str(src), ReadOnly=True, AddToRecentFiles=False)
        doc.ExportAsFixedFormat(str(dst), 17)
        pages = doc.ComputeStatistics(2)
        words = doc.ComputeStatistics(0)
        doc.Close(False)
    finally:
        word.Quit()
    return {"pages": int(pages), "words": int(words)}


def main():
    src_before = sha256(SRC)
    counts = build(SRC, OUT_DOCX)
    info = convert_to_pdf(OUT_DOCX, OUT_PDF)
    src_after = sha256(SRC)
    assert src_before == src_after, "source changed during build"
    d = Document(OUT_DOCX)
    paras = [p.text for p in d.paragraphs if p.text.strip()]
    tables = d.tables
    xml = d.element.xml

    import pymupdf
    pdf = pymupdf.open(str(OUT_PDF))
    npages = len(pdf)
    page_texts = [pg.get_text() for pg in pdf]
    full_text = "\n".join(page_texts)
    page_map = []
    for i, pg in enumerate(pdf, 1):
        txt = re.sub(r"\s+", " ", pg.get_text()).strip()
        page_map.append({"page": i, "chars": len(txt), "head": txt[:140]})
    pdf.close()

    def nows(s):
        return "".join(s.split())

    keys = [
        "What public occupational disease surveillance tables can show",
        "Abstract", "Objectives", "Materials and Methods", "Results", "Practice Implications",
        "Introduction", "Discussion", "Conclusions",
        "Table 1.", "Table 2.", "Figure 1.", "Figure 2.", "Figure 3.",
        "1,216", "443", "544", "1,019", "361", "273",
        "−63.57%", "−64.57%", "−55.26%", "−73.21%", "22.80%", "24.38%",
        "43.30%", "82.98%", "40.82%", "38.78%", "590", "612", "−22",
        "0.4703", "−16.70 to +20.75", "12.22 to 30.89", "11.44 to 29.67",
        "131.52", "152.52", "99,547.99", "0.13% to 0.15%",
        "−39.01%", "4,870", "2,970", "3,955", "2,645", "−70.28%", "−63.73%", "−62.50%",
        "7.51%", "67.26%", "134.55%", "16.95%", "r=0.245", "r=0.337", "r=0.367", "r=0.275", "r=−0.032",
        "−6.46%", "−15.48%", "5.59", "2.96",
        "2,996 words main text", "abstract 236 words",
        "559 in 2024", "complete annual reporter series",
        "2025 conference abstract [31] and conference presentation [32]",
        "not proven measurement changes", "equal the 25–34 band",
        "STROBE", "Conflict of interest", "Data availability statement", "Ethics approval",
        "Funding", "Acknowledgements", "Author contributions", "Use of AI",
        "Public Health Reports", "34", "AMA Manual of Style",
        "https://github.com/wangchengxuanjunhui/thor-resp-skin-surveillance-audit",
        "Table A1", "Appendix Tables A1–A13",
    ]
    absent = ["TODO", "TBD", "PLACEHOLDER", "MAINWORDCOUNT", "`", "**", "u2014", "â€”", "NaN", "None"]
    # drop standalone line-number lines before matching so wrapped URLs and phrases stay contiguous
    full_for_checks = re.sub(r"(?m)^\s*\d{1,4}\s*$", "", full_text)
    text_checks = [{"key": k, "present": nows(k) in nows(full_for_checks)} for k in keys]
    absent_checks = [{"key": k, "absent": k not in full_text} for k in absent]
    line_nums = re.findall(r"^\s*(\d{1,4})\s*$", full_text, re.M)

    meta = {
        "generated": __import__("datetime").datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "source": str(SRC), "source_sha256": src_before,
        "docx": str(OUT_DOCX), "docx_bytes": OUT_DOCX.stat().st_size,
        "docx_sha256": sha256(OUT_DOCX),
        "pdf": str(OUT_PDF), "pdf_bytes": OUT_PDF.stat().st_size,
        "pdf_sha256": sha256(OUT_PDF),
        "pages": info["pages"], "words": info["words"],
        "pymupdf_pages": npages,
        "counts": counts,
        "docx_paragraphs_nonempty": len(paras),
        "docx_tables": len(tables),
        "table_rows": [len(t.rows) for t in tables],
        "table_cols": [len(t.columns) for t in tables],
        "table_cells_nonempty": sum(
            1 for t in tables for row in t.rows for c in row.cells if c.text.strip()),
        "omml_nodes": xml.count("oMath"),
        "has_linenumbering": "lnNumType" in xml,
        "manual_page_breaks": xml.count('w:type="page"'),
        "page_map": page_map,
        "text_checks_total": len(text_checks),
        "text_checks_pass": sum(1 for c in text_checks if c["present"]),
        "text_checks_missing": [c["key"] for c in text_checks if not c["present"]],
        "absent_checks_total": len(absent_checks),
        "absent_checks_pass": sum(1 for c in absent_checks if c["absent"]),
        "absent_checks_failed": [c["key"] for c in absent_checks if not c["absent"]],
        "all_text_checks_pass": (all(c["present"] for c in text_checks)
                                 and all(c["absent"] for c in absent_checks)),
        "source_unchanged": src_before == src_after,
    }
    META.write_text(json.dumps(meta, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({k: v for k, v in meta.items() if k != "page_map"}, ensure_ascii=False, indent=2))
    print("PAGE MAP")
    for row in page_map:
        print(row["page"], row["chars"], row["head"][:110])
    return 0 if meta["all_text_checks_pass"] and meta["source_unchanged"] else 1


if __name__ == "__main__":
    sys.exit(main())
