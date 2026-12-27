# -*- coding: utf-8 -*-
import os
import sys
import pymupdf

sys.stdout.reconfigure(encoding="utf-8")
S3 = r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\阶段3-B-THOR职业病监测审计"
OUT = os.path.join(S3, "gate_a_pages")
os.makedirs(OUT, exist_ok=True)
for label, pdf in [("Manuscript", "GateA_proof_Manuscript_en_v1_OEM.pdf"),
                   ("Appendix", "GateA_proof_Appendix_en_v1_OEM.pdf")]:
    d = pymupdf.open(os.path.join(S3, pdf))
    for i, pg in enumerate(d, 1):
        pix = pg.get_pixmap(dpi=110)
        p = os.path.join(OUT, f"{label}_page_{i:02d}.png")
        pix.save(p)
    print(label, len(d), "pages")
    d.close()
