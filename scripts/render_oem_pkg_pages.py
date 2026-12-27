# -*- coding: utf-8 -*-
"""Render the v2.1 submission manuscript, supplementary files and cover letter at
110 dpi for Gate A visual inspection; compare v2.1 manuscript pages with the
already-inspected v2 pages."""
import hashlib
import json
import sys
from pathlib import Path

import pymupdf

sys.stdout.reconfigure(encoding="utf-8")

ROOT = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\阶段3-B-THOR职业病监测审计")
PKG = Path(__file__).resolve().parent
DPI = 110


def sha(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


def render(pdf: Path, out_dir: Path):
    out_dir.mkdir(parents=True, exist_ok=True)
    for old in out_dir.glob("page*.png"):
        old.unlink()
    d = pymupdf.open(str(pdf))
    zoom = DPI / 72.0
    mat = pymupdf.Matrix(zoom, zoom)
    items = []
    for i, pg in enumerate(d, 1):
        pix = pg.get_pixmap(matrix=mat)
        out = out_dir / f"page{i:02d}.png"
        pix.save(str(out))
        items.append({"page": i, "png": str(out), "bytes": out.stat().st_size,
                      "width": pix.width, "height": pix.height, "sha256": sha(out)})
    n = len(d)
    d.close()
    idx = {"pdf": str(pdf), "pdf_sha256": sha(pdf), "dpi": DPI, "pages": n, "items": items}
    (out_dir / "pages_index.json").write_text(json.dumps(idx, ensure_ascii=False, indent=1) + "\n",
                                             encoding="utf-8")
    return idx


def main():
    v21 = render(ROOT / "OEM_Submission_Manuscript_v2_1.pdf", ROOT / "oem_submission_pages_v2_1")
    v2 = json.loads((ROOT / "oem_submission_pages_v2" / "pages_index.json").read_text(encoding="utf-8"))
    v2_sha = {it["page"]: it["sha256"] for it in v2["items"]}
    cmp_pages = []
    for it in v21["items"]:
        same = v2_sha.get(it["page"]) == it["sha256"]
        cmp_pages.append({"page": it["page"], "identical_to_v2": same,
                          "v2_1_sha": it["sha256"][:16], "v2_sha": (v2_sha.get(it["page"]) or "")[:16]})
    app = render(ROOT / "Appendix_en_v2_OEM.pdf", ROOT / "oem_supp_pages" / "appendix")
    st = render(ROOT / "STROBE_checklist_en_v2.pdf", ROOT / "oem_supp_pages" / "strobe")
    cv = render(ROOT / "Cover_Letter_OEM.pdf", ROOT / "oem_supp_pages" / "cover")
    out = {"v2_1_pages": v21["pages"], "v2_1_page_compare": cmp_pages,
           "manuscript_pages": v21["pages"], "appendix_pages": app["pages"],
           "strobe_pages": st["pages"], "cover_pages": cv["pages"]}
    (PKG / "render_index.json").write_text(json.dumps(out, ensure_ascii=False, indent=1) + "\n",
                                           encoding="utf-8")
    print(json.dumps(out, ensure_ascii=False, indent=1))
    return 0


if __name__ == "__main__":
    sys.exit(main())
