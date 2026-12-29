# -*- coding: utf-8 -*-
"""Render PHR v3.2 submission package PDFs at 110 dpi and build 2-page spreads."""
import os
import sys
from PIL import Image
import pymupdf

sys.stdout.reconfigure(encoding="utf-8")
BASE = r"C:\Users\ThinkBook\Desktop\MyAIWork\_src\round021_thor\phr_upgrade"
PDF_DIR = os.path.join(BASE, "phr_pkg_v3_2_pdf")
OUT = os.path.join(BASE, "phr_pkg_v3_2_pages")
os.makedirs(OUT, exist_ok=True)

docs = [
    ("manuscript", "Manuscript_en_v3.2_PHR_Submission.pdf"),
    ("cover", "Cover_Letter_PublicHealthReports_2026-12-29.pdf"),
    ("strobe", "STROBE_checklist_en_v3.2_PHR.pdf"),
    ("additional", "Additional_file_1_PHR_v3.2.pdf"),
]
for key, fname in docs:
    pdf = os.path.join(PDF_DIR, fname)
    outdir = os.path.join(OUT, key)
    spread = os.path.join(outdir, "spreads")
    os.makedirs(spread, exist_ok=True)
    d = pymupdf.open(pdf)
    files = []
    for i, pg in enumerate(d, 1):
        pix = pg.get_pixmap(dpi=110)
        p = os.path.join(outdir, f"page_{i:02d}.png")
        pix.save(p)
        files.append(p)
        print(key, i, round(pg.rect.width, 1), round(pg.rect.height, 1), pix.width, pix.height)
    d.close()
    for k in range(0, len(files), 2):
        imgs = [Image.open(f).convert("RGB") for f in files[k:k + 2]]
        h = max(im.height for im in imgs)
        w = sum(im.width for im in imgs) + 20 * (len(imgs) - 1)
        canvas = Image.new("RGB", (w, h), "white")
        x = 0
        for im in imgs:
            canvas.paste(im, (x, 0))
            x += im.width + 20
        sp = os.path.join(spread, f"spread_{k + 1:02d}_{min(k + 2, len(files)):02d}.png")
        canvas.save(sp)
        print("spread", sp, canvas.size)
