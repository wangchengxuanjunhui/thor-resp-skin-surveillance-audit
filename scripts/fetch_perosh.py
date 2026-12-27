import requests, hashlib, json
from pathlib import Path
from pypdf import PdfReader
out=Path(r"_src\round021_thor\_cache")
h={"User-Agent":"Mozilla/5.0"}
u="https://perosh.eu/wp-content/uploads/2025/12/K3-Martie-Van-Tongeren.pdf"
try:
    r=requests.get(u,headers=h,timeout=60)
    print(r.status_code,len(r.content),r.headers.get("content-type"))
    if r.status_code==200 and len(r.content)>10000:
        (out/"perosh_thor_2025.pdf").write_bytes(r.content)
        rd=PdfReader(str(out/"perosh_thor_2025.pdf")); txt="\n".join((p.extract_text() or "") for p in rd.pages)
        (out/"perosh_thor_2025.txt").write_text(txt,encoding="utf-8")
        print("pages",len(rd.pages),"chars",len(txt)); print(txt[:3000])
except Exception as e:
    print("ERR",e)
