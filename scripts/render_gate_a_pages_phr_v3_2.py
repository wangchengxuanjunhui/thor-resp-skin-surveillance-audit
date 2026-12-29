# -*- coding: utf-8 -*-
"""Render Gate A proof pages for THOR PHR v3.2 at 110 dpi and build 2-page spreads."""
import os
import sys
from PIL import Image
import pymupdf

sys.stdout.reconfigure(encoding="utf-8")
S3 = r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\阶段3-B-THOR职业病监测审计"
PDF = os.path.join(S3, "GateA_proof_Manuscript_en_v3.2_PHR.pdf")
OUT = os.path.join(S3, "gate_a_pages_v3_2_PHR")
SPREAD = os.path.join(OUT, "spreads")
os.makedirs(SPREAD, exist_ok=True)

d = pymupdf.open(PDF)
files = []
for i, pg in enumerate(d, 1):
    pix = pg.get_pixmap(dpi=110)
    p = os.path.join(OUT, f"page_{i:02d}.png")
    pix.save(p)
    files.append(p)
    print(i, pg.rect.width, pg.rect.height, pix.width, pix.height)
d.close()

# two-page spreads: place pages side by side at equal height, white background
for k in range(0, len(files), 2):
    imgs = [Image.open(f).convert("RGB") for f in files[k:k + 2]]
    h = max(im.height for im in imgs)
    w = sum(im.width for im in imgs) + 20 * (len(imgs) - 1)
    canvas = Image.new("RGB", (w, h), "white")
    x = 0
    for im in imgs:
        canvas.paste(im, (x, 0))
        x += im.width + 20
    sp = os.path.join(SPREAD, f"spread_{k + 1:02d}_{min(k + 2, len(files)):02d}.png")
    canvas.save(sp)
    print("spread", sp, canvas.size)
