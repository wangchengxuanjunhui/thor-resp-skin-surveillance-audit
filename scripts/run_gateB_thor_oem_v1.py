# -*- coding: utf-8 -*-
"""Launch Gate B v1 vendor calls in parallel: DeepSeek v4 Pro (adversarial), Zhipu glm-4-flash
(verification), Kimi K2.6 via SiliconFlow (third vendor, independent adversarial)."""
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
STAGE3 = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\阶段3-B-THOR职业病监测审计")
RUN = HERE / "run_gateB_vendor.py"
SPECS = [
    ("deepseek", "deepseek", "deepseek-v4-pro", "gateB_en_v1_prompt_deepseek.txt", "gateB_en_v1_deepseek_raw.json", 32000, 1500),
    ("zhipu", "zhipu", "glm-4-flash", "gateB_en_v1_prompt_zhipu.txt", "gateB_en_v1_zhipu_raw.json", 8000, 600),
    ("kimi", "siliconflow", "Pro/moonshotai/Kimi-K2.6", "gateB_en_v1_prompt_kimi.txt", "gateB_en_v1_kimi_raw.json", 16000, 1500),
]
procs = []
for key, prov, model, pf, out, mt, to in SPECS:
    log = open(STAGE3 / f"gateB_en_v1_{key}_run.log", "w", encoding="utf-8")
    err = open(STAGE3 / f"gateB_en_v1_{key}_run.log.err", "w", encoding="utf-8")
    p = subprocess.Popen([sys.executable, str(RUN), prov, model, str(HERE / pf), str(STAGE3 / out), str(mt), str(to), "0.2"],
                         stdout=log, stderr=err, cwd=str(STAGE3))
    procs.append((key, p, log, err))
    print("started", key, prov, model, flush=True)
for key, p, log, err in procs:
    rc = p.wait()
    log.close()
    err.close()
    print("done", key, "rc", rc, flush=True)
